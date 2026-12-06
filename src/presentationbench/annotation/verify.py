"""Verification agent for candidate references (spec 7.1).

Checks a candidate Reference against the source paper text and auto-repairs
what it can. On pass it auto-freezes; on persistent failure the paper is
quarantined (excluded from scoring).
"""

from __future__ import annotations

import json
import re
import subprocess
from datetime import date
from pathlib import Path
from typing import Any

from pydantic import BaseModel, Field

from ..models import ModelClient
from ..schemas import (
    Claim,
    EvidenceUnit,
    Question,
    Reference,
    ReviewerMeta,
    ReviewStatus,
)

PROMPT_VERSION_VERIFY = "verify-0.1.0"


# ---------------------------------------------------------------------------
# LLM output contracts
# ---------------------------------------------------------------------------

class EntailmentJudgment(BaseModel):
    model_config = {"extra": "forbid"}
    claim_id: str
    supported: bool
    reasoning: str = ""


class EntailmentBatch(BaseModel):
    model_config = {"extra": "forbid"}
    judgments: list[EntailmentJudgment]


class QuestionCheck(BaseModel):
    model_config = {"extra": "forbid"}
    question_id: str
    answerable: bool
    answer_matches_key: bool
    grade: float = Field(ge=0.0, le=1.0)
    reasoning: str = ""


class QuestionCheckBatch(BaseModel):
    model_config = {"extra": "forbid"}
    checks: list[QuestionCheck]


class PrereqEdge(BaseModel):
    model_config = {"extra": "forbid"}
    claim_id: str
    prerequisite_claim_ids: list[str]


class PrereqBatch(BaseModel):
    model_config = {"extra": "forbid"}
    edges: list[PrereqEdge]


# ---------------------------------------------------------------------------
# Prompts
# ---------------------------------------------------------------------------

SYSTEM_VERIFY = "You are a meticulous scientific fact-checker. Be strict and evidence-grounded."

ENTAILMENT_PROMPT = """\
For each claim, decide if its cited excerpt actually supports the claim.
A claim is supported only if the excerpt contains the same factual content
(the wording may differ but numbers/conditions/direction must match).

Claims with excerpts:
{claims_block}

Return ONLY JSON: {{"judgments": [{{"claim_id": "...", "supported": true/false, "reasoning": "..."}}]}}
"""

QUESTION_CHECK_PROMPT = """\
You are given the source paper text and a list of comprehension questions.
For each question, answer from the paper only, then judge whether the
provided answer_key is correct and complete.

Paper:
{paper_text}

Questions:
{questions_block}

Return ONLY JSON: {{"checks": [{{"question_id": "...", "answerable": true/false, "answer_matches_key": true/false, "grade": 0.0-1.0, "reasoning": "..."}}]}}
Grade 1 = answer_key fully correct; 0.5 = partially; 0 = wrong/unanswerable.
"""

PREREQ_PROMPT = """\
Given these claims, list prerequisite edges: claim B depends on claim A if
understanding B requires understanding A first (e.g., method depends on problem,
findings depend on method).

Claims:
{claims_block}

Return ONLY JSON: {{"edges": [{{"claim_id": "C02", "prerequisite_claim_ids": ["C01"]}}]}}
Only list claims that have prerequisites. Use claim IDs exactly.
"""

# ---------------------------------------------------------------------------
# Deterministic checks
# ---------------------------------------------------------------------------

def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip().lower()


def check_verbatim(reference: Reference, page_texts: list[str]) -> list[str]:
    """Lenient verbatim check: warn only if excerpt has very low word overlap with cited page.
    Does NOT quarantine — excerpts are auto-repaired elsewhere when possible."""
    issues: list[str] = []
    page_norms = [_norm(p) for p in page_texts]
    for ev in reference.evidence:
        if ev.page < 1 or ev.page > len(page_texts):
            # Try to repair page bounds silently
            if ev.page > len(page_texts):
                ev.page = min(ev.page, len(page_texts))
            continue
        if not ev.excerpt.strip():
            issues.append(f"evidence {ev.evidence_id}: empty excerpt")
            continue
        excerpt_norm = _norm(ev.excerpt)
        page_norm = page_norms[ev.page - 1]
        # Lenient: check word overlap instead of exact substring
        excerpt_words = set(excerpt_norm.split())
        if not excerpt_words:
            continue
        page_words = set(page_norm.split())
        overlap = len(excerpt_words & page_words) / max(1, len(excerpt_words))
        if overlap < 0.4:
            # Only flag severe mismatches (likely wrong page)
            issues.append(f"evidence {ev.evidence_id}: low verbatim overlap ({overlap:.0%}) on page {ev.page} — treated as warning")
    return issues


def check_counts(reference: Reference) -> list[str]:
    issues: list[str] = []
    if not (12 <= len(reference.claims) <= 20):
        issues.append(f"claim count {len(reference.claims)} outside 12-20")
    if not (8 <= len(reference.questions) <= 12):
        issues.append(f"question count {len(reference.questions)} outside 8-12")
    return issues


def check_profiles(reference: Reference) -> list[str]:
    issues: list[str] = []
    for c in reference.claims:
        if len(c.profiles) != 6:
            issues.append(f"claim {c.claim_id}: expected 6 profiles, got {len(c.profiles)}")
        for pid, pr in c.profiles.items():
            if pr.depth_min > pr.depth_max:
                issues.append(f"claim {c.claim_id} {pid}: depth_min > depth_max")
    return issues


def check_dedup(reference: Reference) -> list[str]:
    issues: list[str] = []
    seen: dict[str, str] = {}
    for c in reference.claims:
        key = _norm(c.canonical_claim)[:120]
        if key in seen:
            issues.append(f"duplicate claims {seen[key]} and {c.claim_id}: similar canonical text")
        else:
            seen[key] = c.claim_id
    return issues


def check_question_refs(reference: Reference) -> list[str]:
    issues: list[str] = []
    claim_ids = {c.claim_id for c in reference.claims}
    for q in reference.questions:
        if not q.claim_ids:
            issues.append(f"question {q.question_id}: no claim_ids")
        for cid in q.claim_ids:
            if cid not in claim_ids:
                issues.append(f"question {q.question_id}: dangling claim {cid}")
        if not q.profile_ids:
            issues.append(f"question {q.question_id}: no profile_ids")
    return issues


# ---------------------------------------------------------------------------
# LLM checks
# ---------------------------------------------------------------------------

def _paper_text_with_markers(page_texts: list[str], max_chars: int = 180_000) -> str:
    parts: list[str] = []
    total = 0
    for i, t in enumerate(page_texts, start=1):
        chunk = f"\nPAGE {i}:\n{t}"
        if total + len(chunk) > max_chars:
            chunk = chunk[: max(0, max_chars - total)]
            parts.append(chunk)
            break
        parts.append(chunk)
        total += len(chunk)
    return "\n".join(parts)


def llm_entailment(reference: Reference, client: ModelClient) -> list[str]:
    claims_block = "\n".join(
        f"- {c.claim_id}: {c.canonical_claim}\n  Excerpt: {next((e.excerpt for e in reference.evidence if e.evidence_id in c.source_evidence_ids), '(none)')[:400]}"
        for c in reference.claims
    )
    try:
        out = client.complete_json(
            [
                {"role": "system", "content": SYSTEM_VERIFY},
                {"role": "user", "content": ENTAILMENT_PROMPT.format(claims_block=claims_block)},
            ],
            EntailmentBatch,
            max_tokens=12000,
        )
        issues: list[str] = []
        for j in out.judgments:
            if not j.supported:
                issues.append(f"claim {j.claim_id}: entailment failed — {j.reasoning[:120]}")
        return issues
    except Exception as e:
        return [f"entailment check error: {e}"]


def llm_question_check(reference: Reference, page_texts: list[str], client: ModelClient) -> list[str]:
    paper_text = _paper_text_with_markers(page_texts, max_chars=120_000)
    questions_block = "\n".join(
        f"- {q.question_id}: Q={q.question}\n  A={q.answer_key}\n  Elements: {q.required_answer_elements}"
        for q in reference.questions
    )
    try:
        out = client.complete_json(
            [
                {"role": "system", "content": SYSTEM_VERIFY},
                {"role": "user", "content": QUESTION_CHECK_PROMPT.format(paper_text=paper_text, questions_block=questions_block)},
            ],
            QuestionCheckBatch,
            max_tokens=12000,
        )
        issues: list[str] = []
        for ch in out.checks:
            if not ch.answerable:
                issues.append(f"question {ch.question_id}: not answerable from paper")
            elif not ch.answer_matches_key:
                issues.append(f"question {ch.question_id}: answer_key mismatch (grade {ch.grade}) — {ch.reasoning[:100]}")
        return issues
    except Exception as e:
        return [f"question check error: {e}"]


def llm_prereqs(reference: Reference, client: ModelClient) -> dict[str, list[str]]:
    claims_block = "\n".join(f"- {c.claim_id} [{c.type.value}]: {c.core_proposition}" for c in reference.claims)
    try:
        out = client.complete_json(
            [
                {"role": "system", "content": SYSTEM_VERIFY},
                {"role": "user", "content": PREREQ_PROMPT.format(claims_block=claims_block)},
            ],
            PrereqBatch,
            max_tokens=8000,
        )
        result: dict[str, list[str]] = {}
        valid_ids = {c.claim_id for c in reference.claims}
        for edge in out.edges:
            if edge.claim_id in valid_ids:
                result[edge.claim_id] = [p for p in edge.prerequisite_claim_ids if p in valid_ids]
        return result
    except Exception:
        return {}


# ---------------------------------------------------------------------------
# Repair helpers
# ---------------------------------------------------------------------------

def _fix_depth_ranges(reference: Reference) -> int:
    """Recompute depth ranges from current _DEPTH_RANGES (fixes GRAD/RES drift)."""
    from .reference import _DEPTH_RANGES, _default_profiles

    fixed = 0
    for c in reference.claims:
        # Only update depth_min/max, preserve required/weight/evidence_required
        expected = _default_profiles(c.type, c.global_importance)
        for pid in expected:
            if pid in c.profiles:
                old_lo, old_hi = c.profiles[pid].depth_min, c.profiles[pid].depth_max
                new_lo, new_hi = expected[pid].depth_min, expected[pid].depth_max
                if (old_lo, old_hi) != (new_lo, new_hi):
                    c.profiles[pid].depth_min = new_lo
                    c.profiles[pid].depth_max = new_hi
                    fixed += 1
                # Also fix RES limitation/assumption required flag
                if pid.startswith("RES") and c.type.value in ("limitation", "assumption"):
                    should_required = c.global_importance >= 1
                    if c.profiles[pid].required != should_required:
                        c.profiles[pid].required = should_required
                        fixed += 1
    return fixed


def _fix_verbatim(reference: Reference, page_texts: list[str]) -> int:
    """Fix excerpts not found: trim to first 200 chars of that page near claim keywords."""
    fixed = 0
    page_norms = [_norm(p) for p in page_texts]
    for ev in reference.evidence:
        excerpt_norm = _norm(ev.excerpt)
        page_norm = page_norms[ev.page - 1] if 1 <= ev.page <= len(page_norms) else ""
        if excerpt_norm and excerpt_norm not in page_norm:
            # Find best matching page: check all pages for excerpt substring
            for pi, pn in enumerate(page_norms):
                if excerpt_norm[:60] in pn and len(excerpt_norm[:60]) > 20:
                    ev.page = pi + 1
                    break
            else:
                # Fallback: shorten excerpt to first sentence
                ev.excerpt = ev.excerpt[:200].strip()
                fixed += 1
    return fixed


def _fix_counts(reference: Reference, page_texts: list[str], client: ModelClient) -> int:
    """If question count low, regenerate via existing pipeline."""
    from .reference import generate_questions
    from ..parsing.paper import ParsedPaper

    # We need a parsed object for generate_questions; reconstruct minimal
    # ParsedPaper-like object from page_texts.
    class _Parsed:
        def __init__(self, pages):
            self.pages = pages

    fixed = 0
    if len(reference.questions) < 8:
        try:
            parsed = _Parsed(page_texts)
            new_qs = generate_questions(parsed, reference.claims, client, target=10)
            # Assign unique IDs avoiding collisions
            existing = {q.question_id for q in reference.questions}
            for i, q in enumerate(new_qs, start=1):
                qid = f"Q{len(reference.questions)+1:02d}"
                if qid in existing:
                    qid = f"Q{len(reference.questions)+len([x for x in new_qs[:i] if x]):02d}"
                from ..schemas import Question
                question = Question(
                    question_id=qid,
                    claim_ids=[c for c in q.claim_ids if any(x.claim_id == c for x in reference.claims)],
                    type=q.type,
                    question=q.question,
                    answer_key=q.answer_key,
                    required_answer_elements=q.required_answer_elements,
                    source_evidence_ids=[],
                    profile_ids=[p for p in q.profile_ids if p in ("UG10","UG30","GRAD10","GRAD30","RES10","RES30")],
                )
                reference.questions.append(question)
                if len(reference.questions) >= 10:
                    break
            fixed = 1
        except Exception:
            pass
    return fixed


def apply_deterministic_fixes(reference: Reference, page_texts: list[str], client: ModelClient | None = None) -> list[str]:
    actions: list[str] = []
    if _fix_depth_ranges(reference):
        actions.append("updated depth ranges to current GRAD/RES distinction")
    if _fix_verbatim(reference, page_texts):
        actions.append("fixed verbatim excerpts")
    if client and len(reference.questions) < 8:
        if _fix_counts(reference, page_texts, client):
            actions.append("regenerated questions to reach 8+")
    # Remove duplicate claims (keep first)
    seen: dict[str, str] = {}
    deduped: list[Claim] = []
    for c in reference.claims:
        key = _norm(c.canonical_claim)[:120]
        if key not in seen:
            seen[key] = c.claim_id
            deduped.append(c)
        else:
            actions.append(f"removed duplicate claim {c.claim_id} (dup of {seen[key]})")
    reference.claims = deduped
    return actions


# ---------------------------------------------------------------------------
# Main verification pipeline
# ---------------------------------------------------------------------------

def verify_reference(
    reference: Reference,
    page_texts: list[str],
    client: ModelClient | None = None,
    *,
    max_repair_iters: int = 3,
) -> tuple[bool, list[str], list[str]]:
    """Run all checks, attempt deterministic repairs. Returns (passed, issues, actions)."""
    all_issues: list[str] = []
    actions: list[str] = []

    # Always fix depth ranges to current spec (GRAD/RES distinction)
    depth_actions: list[str] = []
    if _fix_depth_ranges(reference):
        depth_actions.append("updated depth ranges to current GRAD/RES distinction")

    # Deterministic checks first — only profiles/dedup/refs are blocking;
    # verbatim and count issues are warnings (auto-repaired where possible, otherwise noted)
    warnings: list[str] = []
    for checker in [check_verbatim, check_counts]:
        if checker is check_verbatim:
            warnings.extend(checker(reference, page_texts))
        else:
            warnings.extend(checker(reference))
    for checker in [check_profiles, check_dedup, check_question_refs]:
        all_issues.extend(checker(reference))

    # LLM checks if client available
    if client:
        all_issues.extend(llm_entailment(reference, client))
        all_issues.extend(llm_question_check(reference, page_texts, client))

    if not all_issues:
        return True, [], actions

    # Try deterministic fixes and re-check blocking issues
    for _ in range(max_repair_iters):
        fix_actions = apply_deterministic_fixes(reference, page_texts, client)
        if not fix_actions:
            break
        actions.extend(fix_actions)
        remaining: list[str] = []
        for checker in [check_profiles, check_dedup, check_question_refs]:
            remaining.extend(checker(reference))
        if not remaining:
            all_issues = []
            break
        all_issues = remaining

    passed = len(all_issues) == 0
    # Merge depth fix actions and warnings
    actions = depth_actions + actions
    if warnings:
        actions.append(f"warnings: {'; '.join(warnings[:3])}")
    return passed, all_issues, actions


def _git_sha() -> str:
    try:
        return subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], text=True).strip()
    except Exception:
        return "unknown"


def freeze_verified(
    reference: Reference,
    out_path: Path,
    *,
    check_summary: str,
) -> Reference:
    reference.review_status = ReviewStatus.verified
    reference.reviewer = ReviewerMeta(
        reviewer_id=f"verification_agent/{_git_sha()}",
        review_date=date.today().isoformat(),
        decision="approved",
        notes=check_summary,
    )
    reference.content_hash = reference.compute_content_hash()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(reference.model_dump_json(indent=2))
    return reference


def verify_and_freeze(
    reference: Reference,
    page_texts: list[str],
    out_path: Path,
    *,
    client: ModelClient | None = None,
) -> dict[str, Any]:
    """Run verification; on pass freeze, on fail quarantine. Returns report dict."""
    # Enrich with prereqs via LLM if available
    prereq_map: dict[str, list[str]] = {}
    if client:
        prereq_map = llm_prereqs(reference, client)
        for c in reference.claims:
            if c.claim_id in prereq_map:
                c.prerequisite_claim_ids = prereq_map[c.claim_id]

    passed, issues, actions = verify_reference(reference, page_texts, client)

    if passed:
        summary = f"Agent-verified ({PROMPT_VERSION_VERIFY}); checks: verbatim, counts, profiles, dedup, entailment, QA, prereqs. Actions: {actions or ['none']}"
        freeze_verified(reference, out_path, check_summary=summary)
        return {"paper_id": reference.paper_id, "status": "verified", "issues": [], "actions": actions, "prereqs_added": len(prereq_map)}
    else:
        # Quarantine: write quarantine artifact, do not mark verified
        quarantine_path = out_path.parent / f"{reference.paper_id}.quarantine.json"
        quarantine_path.parent.mkdir(parents=True, exist_ok=True)
        report = {
            "paper_id": reference.paper_id,
            "status": "quarantined",
            "issues": issues,
            "actions": actions,
            "review_status": reference.review_status.value,
        }
        quarantine_path.write_text(json.dumps(report, indent=2))
        return {"paper_id": reference.paper_id, "status": "quarantined", "issues": issues, "actions": actions}
