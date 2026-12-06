"""Scientific reference model construction (spec section 7).

The reference model represents a paper as a small set of scientific
communication units (claims), each grounded in source evidence, with
profile-specific importance/depth requirements and comprehension questions.

This module builds a *candidate* reference. A human must review and freeze it
before it is treated as ground truth (see review.py).
"""

from __future__ import annotations

import re
from typing import Any, Optional

from pydantic import BaseModel, Field, field_validator

from ..models import ModelClient
from ..schemas import (
    Claim,
    ClaimType,
    EvidenceRole,
    EvidenceSourceType,
    EvidenceUnit,
    Fact,
    ProfileRequirements,
    Question,
    QuestionType,
    Reference,
    ReviewStatus,
)

PROMPT_VERSION = "claims-0.1.0"

# ---------------------------------------------------------------------------
# LLM output contracts
# ---------------------------------------------------------------------------

class ExtractedFact(BaseModel):
    model_config = {"extra": "forbid"}
    metric: Optional[str] = None
    value: Optional[float | str] = None
    unit: Optional[str] = None
    baseline: Optional[str] = None
    conditions: Optional[str] = None
    direction: Optional[str] = None


class ExtractedClaim(BaseModel):
    model_config = {"extra": "forbid"}
    type: ClaimType
    canonical_claim: str
    core_proposition: str
    global_importance: int = Field(ge=0, le=3)
    qualifications: list[str] = Field(default_factory=list)
    facts: list[ExtractedFact] = Field(default_factory=list)
    source_page: int = Field(ge=1)
    source_excerpt: str = ""


class ExtractedClaims(BaseModel):
    model_config = {"extra": "forbid"}
    claims: list[ExtractedClaim]


class ExtractedQuestion(BaseModel):
    model_config = {"extra": "forbid"}
    type: QuestionType
    question: str
    answer_key: str
    required_answer_elements: list[str] = Field(default_factory=list)
    claim_ids: list[str] = Field(default_factory=list)
    profile_ids: list[str] = Field(default_factory=list)

    @field_validator("type", mode="before")
    @classmethod
    def _coerce_type(cls, v: object) -> object:
        allowed = {t.value for t in QuestionType}
        if isinstance(v, str):
            norm = v.strip().lower().replace(" ", "_").replace("-", "_")
            if norm in allowed:
                return norm
            for t in QuestionType:
                if t.value.startswith(norm) or norm in t.value:
                    return t.value
            return "reasoning"
        return v


class ExtractedQuestions(BaseModel):
    model_config = {"extra": "forbid"}
    questions: list[ExtractedQuestion]


# ---------------------------------------------------------------------------
# Prompts
# ---------------------------------------------------------------------------

SYSTEM_CLAIMS = (
    "You are a scientific document analyst. Read a research paper and extract its "
    "scientific communication units. A communication unit is a semantically coherent, "
    "independently assessable scientific idea (not necessarily a literal sentence). "
    "Distinguish the paper's own findings from cited prior work. Do not invent claims; "
    "every claim must be supported by the paper text. Quote the source passage verbatim "
    "and give its page number."
)

CLAIMS_PROMPT = """\
Extract 12-20 scientific communication units from the paper below.

Cover, as applicable: the problem, research gap, contributions, method/mechanism,
assumptions, primary and secondary findings (with baselines, metrics, direction and
conditions), limitations, implications, and important implementation details.

For each unit, produce a JSON object with:
- "type": one of problem, gap, contribution, method, primary_finding,
  secondary_finding, assumption, limitation, implication, implementation_detail
- "canonical_claim": a precise statement of the claim, including any specific numbers,
  comparators, units and conditions when they are part of the claim.
- "core_proposition": a short, qualification-free version of the core idea.
- "global_importance": 3 if omitting it would change understanding of the contribution,
  results or scope; 2 if it substantially helps explain or justify the work; 1 if it is
  useful supporting detail; 0 if it is minor.
- "qualifications": list of qualifications/caveats the paper attaches to the claim.
- "facts": list of atomic checkable facts; each with metric, value, unit, baseline,
  conditions, direction (only the fields that apply).
- "source_page": the 1-based PDF page number where the claim is best supported.
- "source_excerpt": a short verbatim quote from that page supporting the claim.

Return ONLY a JSON object of the form {"claims": [ ... ]}. Do not use Markdown fences.
The paper text uses "PAGE n:" markers to indicate page numbers.

PAPER:
{paper_text}
"""

SYSTEM_QUESTIONS = (
    "You are a scientific comprehension question writer. Write source-grounded "
    "questions that test whether a reader understood the paper from its slides. "
    "Every answer must be grounded in the paper. Questions must not be answerable "
    "from background knowledge alone."
)

QUESTIONS_PROMPT = """\
Write 8-12 comprehension questions spanning the problem, contribution, mechanism,
quantitative evidence, limitations and reasoning of the paper below.

For each question, produce a JSON object with:
- "type": one of evidence_interpretation, conceptual, quantitative, reasoning
- "question": the question text.
- "answer_key": the verified answer.
- "required_answer_elements": list of elements an answer must contain to be correct.
- "claim_ids": the claim IDs this question tests (choose from the provided list).
- "profile_ids": which of these profiles the question applies to: UG10, UG30, GRAD10, GRAD30, RES10, RES30.

Available claim IDs and their statements:
{claims_summary}

Return ONLY a JSON object of the form {"questions": [ ... ]}. No Markdown fences.

PAPER:
{paper_text}
"""

# ---------------------------------------------------------------------------
# Deterministic profile-requirement defaults (provisional; human-reviewed)
# ---------------------------------------------------------------------------

# Default depth ranges by claim type and profile. GRAD = intermediate (between UG and RES);
# RES = peer expert (maximum technical depth). Heuristic; a human may override.
_DEPTH_RANGES: dict[ClaimType, dict[str, tuple[int, int]]] = {
    ClaimType.problem: {"UG10": (1, 1), "UG30": (1, 2), "GRAD10": (1, 2), "GRAD30": (1, 2), "RES10": (1, 2), "RES30": (1, 2)},
    ClaimType.gap: {"UG10": (1, 1), "UG30": (1, 2), "GRAD10": (1, 2), "GRAD30": (1, 2), "RES10": (1, 2), "RES30": (1, 2)},
    ClaimType.contribution: {"UG10": (1, 2), "UG30": (1, 2), "GRAD10": (1, 2), "GRAD30": (2, 3), "RES10": (2, 3), "RES30": (2, 3)},
    ClaimType.method: {"UG10": (1, 2), "UG30": (2, 3), "GRAD10": (2, 3), "GRAD30": (3, 4), "RES10": (3, 4), "RES30": (4, 4)},
    ClaimType.primary_finding: {"UG10": (1, 2), "UG30": (2, 3), "GRAD10": (2, 3), "GRAD30": (3, 4), "RES10": (3, 4), "RES30": (3, 4)},
    ClaimType.secondary_finding: {"UG10": (1, 2), "UG30": (1, 3), "GRAD10": (2, 3), "GRAD30": (2, 4), "RES10": (2, 4), "RES30": (3, 4)},
    ClaimType.assumption: {"UG10": (1, 1), "UG30": (1, 2), "GRAD10": (1, 2), "GRAD30": (2, 3), "RES10": (2, 3), "RES30": (3, 4)},
    ClaimType.limitation: {"UG10": (1, 1), "UG30": (1, 2), "GRAD10": (1, 2), "GRAD30": (2, 3), "RES10": (2, 3), "RES30": (3, 4)},
    ClaimType.implication: {"UG10": (1, 1), "UG30": (1, 2), "GRAD10": (1, 1), "GRAD30": (1, 2), "RES10": (1, 1), "RES30": (1, 2)},
    ClaimType.implementation_detail: {"UG10": (0, 0), "UG30": (1, 2), "GRAD10": (1, 3), "GRAD30": (2, 4), "RES10": (2, 4), "RES30": (3, 4)},
}


CYCLE_PROFILES = ("UG10", "UG30", "GRAD10", "GRAD30", "RES10", "RES30")


def _default_profiles(claim_type: ClaimType, importance: int) -> dict[str, ProfileRequirements]:
    """Profile requirements derived from type and global importance.
    GRAD = intermediate depth; RES = peer expert (requires limitations/assumptions at lower importance)."""
    profiles: dict[str, ProfileRequirements] = {}
    for profile_id in CYCLE_PROFILES:
        lo, hi = _DEPTH_RANGES[claim_type][profile_id]
        # RES requires limitations/assumptions at importance >= 1; others at >= 2
        if profile_id.startswith("RES") and claim_type in (ClaimType.limitation, ClaimType.assumption):
            required = importance >= 1
        else:
            required = importance >= 2
        evidence_required = claim_type in (
            ClaimType.primary_finding,
            ClaimType.secondary_finding,
        )
        profiles[profile_id] = ProfileRequirements(
            required=required,
            weight=importance,
            depth_min=lo,
            depth_max=hi,
            evidence_required=evidence_required,
            required_core_fact_ids=[],
            evidence_requirements=[],
        )
    return profiles


# ---------------------------------------------------------------------------
# Paper text assembly
# ---------------------------------------------------------------------------

def _paper_text_with_page_markers(parsed: Any, max_chars: int = 200_000) -> str:
    parts: list[str] = []
    total = 0
    for i, page_text in enumerate(parsed.pages, start=1):
        chunk = f"\nPAGE {i}:\n{page_text}"
        if total + len(chunk) > max_chars:
            chunk = chunk[: max(0, max_chars - total)]
            parts.append(chunk)
            break
        parts.append(chunk)
        total += len(chunk)
    return "\n".join(parts)


def _snip(text: str, n: int = 200) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= n else text[: n - 3] + "..."


# ---------------------------------------------------------------------------
# Reference building
# ---------------------------------------------------------------------------

def extract_claims(parsed: Any, client: ModelClient) -> list[ExtractedClaim]:
    paper_text = _paper_text_with_page_markers(parsed)
    out = client.complete_json(
        [
            {"role": "system", "content": SYSTEM_CLAIMS},
            {"role": "user", "content": CLAIMS_PROMPT.replace("{paper_text}", paper_text)},
        ],
        ExtractedClaims,
        model=None,
        max_tokens=24000,
    )
    return out.claims


def generate_questions(
    parsed: Any,
    claims: list[Claim],
    client: ModelClient,
    target: int = 10,
) -> list[ExtractedQuestion]:
    claims_summary = "\n".join(
        f"- {c.claim_id}: {_snip(c.core_proposition)}" for c in claims
    )
    paper_text = _paper_text_with_page_markers(parsed)
    out = client.complete_json(
        [
            {"role": "system", "content": SYSTEM_QUESTIONS},
            {
                "role": "user",
                "content": QUESTIONS_PROMPT.replace("{paper_text}", paper_text).replace(
                    "{claims_summary}", claims_summary
                ),
            },
        ],
        ExtractedQuestions,
        model=None,
        max_tokens=16000,
    )
    return out.questions


def build_candidate_reference(
    paper_id: str,
    parsed: Any,
    client: ModelClient,
    source_sha256: str,
    *,
    generate_qs: bool = True,
) -> Reference:
    """Build a candidate (unverified) reference from a parsed paper."""
    extracted = extract_claims(parsed, client)

    claims: list[Claim] = []
    evidence: list[EvidenceUnit] = []
    evidence_index: dict[tuple[int, str], str] = {}

    for i, ec in enumerate(extracted, start=1):
        claim_id = f"C{i:02d}"

        facts: list[Fact] = []
        for j, f in enumerate(ec.facts, start=1):
            facts.append(
                Fact(
                    fact_id=f"{claim_id}F{j}",
                    metric=f.metric,
                    value=f.value,
                    unit=f.unit,
                    baseline=f.baseline,
                    conditions=f.conditions,
                    direction=f.direction,
                )
            )

        # Deduplicate evidence by (page, excerpt).
        excerpt_key = (ec.source_page, _snip(ec.source_excerpt, 80))
        if excerpt_key not in evidence_index:
            eid = f"E{len(evidence) + 1:02d}"
            evidence_index[excerpt_key] = eid
            evidence.append(
                EvidenceUnit(
                    evidence_id=eid,
                    source_type=EvidenceSourceType.text,
                    source_label=f"page {ec.source_page}",
                    page=ec.source_page,
                    excerpt=ec.source_excerpt,
                    role=EvidenceRole.supports_claim,
                )
            )
        source_evidence_ids = [evidence_index[excerpt_key]]

        profiles = _default_profiles(ec.type, ec.global_importance)
        claims.append(
            Claim(
                claim_id=claim_id,
                type=ec.type,
                canonical_claim=ec.canonical_claim,
                core_proposition=ec.core_proposition,
                global_importance=ec.global_importance,
                facts=facts,
                qualifications=ec.qualifications,
                source_evidence_ids=source_evidence_ids,
                depth_levels={},
                prerequisite_claim_ids=[],
                profiles=profiles,
            )
        )

    questions: list[Question] = []
    if generate_qs:
        qs = generate_questions(parsed, claims, client)
        for i, q in enumerate(qs, start=1):
            questions.append(
                Question(
                    question_id=f"Q{i:02d}",
                    claim_ids=[c for c in q.claim_ids if any(x.claim_id == c for x in claims)],
                    type=q.type,
                    question=q.question,
                    answer_key=q.answer_key,
                    required_answer_elements=q.required_answer_elements,
                    source_evidence_ids=[],
                    profile_ids=[p for p in q.profile_ids if p in CYCLE_PROFILES],
                )
            )

    ref = Reference(
        paper_id=paper_id,
        review_status=ReviewStatus.unreviewed,
        source_sha256=source_sha256,
        claims=claims,
        evidence=evidence,
        questions=questions,
    )
    return ref
