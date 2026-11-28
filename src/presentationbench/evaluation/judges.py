"""LLM judges for claim coverage, evidence grounding, and faithfulness.

Each judge is narrow, rubric-anchored, returns typed JSON, and is asked to cite
slide IDs / source evidence. Blind to generator names and human/AI provenance.
"""

from __future__ import annotations

from typing import Any, Sequence

from pydantic import BaseModel, Field, field_validator

from ..models import ModelClient
from ..schemas import (
    AssertionVerification,
    Claim,
    ClaimJudgment,
    CoverageVerdict,
    EvidenceJudgment,
    FaithfulnessVerdict,
    SlideRecord,
)

# ---------------------------------------------------------------------------
# LLM output contracts
# ---------------------------------------------------------------------------

class ClaimJudgmentLLM(BaseModel):
    model_config = {"extra": "forbid"}
    verdict: CoverageVerdict
    coverage_score: float = Field(ge=0.0, le=1.0)
    observed_depth: int = Field(ge=0, le=4)
    slide_ids: list[int] = Field(default_factory=list)
    rationale: str = ""
    missing_elements: list[str] = Field(default_factory=list)
    critical_error: bool = False


class AssertionLLM(BaseModel):
    model_config = {"extra": "forbid"}
    assertion: str
    slide_id: int

    @field_validator("slide_id", mode="before")
    @classmethod
    def _coerce_slide_id(cls, v: Any) -> Any:
        if isinstance(v, str):
            digits = "".join(ch for ch in v if ch.isdigit())
            if digits:
                return int(digits)
        return v


class AssertionsLLM(BaseModel):
    model_config = {"extra": "forbid"}
    assertions: list[AssertionLLM]


class AssertionVerdictLLM(BaseModel):
    model_config = {"extra": "forbid"}
    verdict: FaithfulnessVerdict
    score: float = Field(ge=0.0, le=1.0)
    source_evidence_ids: list[str] = Field(default_factory=list)
    critical_error: bool = False
    error_category: str | None = None
    rationale: str = ""


class EvidenceJudgmentLLM(BaseModel):
    model_config = {"extra": "forbid"}
    presence: float = Field(ge=0.0, le=1.0)
    relevance: float = Field(ge=0.0, le=1.0)
    accuracy: float = Field(ge=0.0, le=1.0)
    interpretation: float = Field(ge=0.0, le=1.0)
    slide_ids: list[int] = Field(default_factory=list)
    rationale: str = ""


# ---------------------------------------------------------------------------
# Formatting helpers
# ---------------------------------------------------------------------------

def format_deck(slides: Sequence[SlideRecord]) -> str:
    parts = []
    for s in slides:
        parts.append(f"SLIDE {s.page_number}:\n{s.visible_text or '(no text)'}")
    return "\n\n".join(parts)


def _claim_brief(claim: Claim) -> str:
    lines = [
        f"Claim: {claim.canonical_claim}",
        f"Core proposition: {claim.core_proposition}",
    ]
    if claim.facts:
        lines.append("Facts: " + "; ".join(
            f"{f.metric or ''}={f.value} {f.unit or ''} (baseline={f.baseline}, "
            f"conditions={f.conditions})" for f in claim.facts
        ))
    if claim.qualifications:
        lines.append("Qualifications: " + "; ".join(claim.qualifications))
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Claim coverage
# ---------------------------------------------------------------------------

SYSTEM_COVERAGE = (
    "You are a strict scientific-communication evaluator. Judge whether a single "
    "claim from a paper is correctly communicated in a slide deck's visible content "
    "only. Ignore what is not visible. A truthful simplification may receive full "
    "credit; a missing qualification that materially changes meaning is a "
    "misrepresentation, not harmless compression. Be skeptical of fabrication."
)

COVERAGE_PROMPT = """\
Judge the claim below against the visible slide content.

{claim_brief}

Profile requirements for this evaluation:
- acceptable depth range: [{depth_min}, {depth_max}]
- evidence required: {evidence_required}

Verdict definitions:
- complete: the core claim and mandatory meaning are correctly communicated (score 1.0).
- partial: the core idea is partially communicated without material contradiction, but a
  mandatory element is missing (score 0.5).
- missing: absent (score 0.0).
- misrepresented: materially incorrect or a missing qualifier changes the meaning (score 0.0).
- unknown: cannot judge (e.g. unreadable content).

"observed_depth" uses this scale:
- 0 absent; 1 conceptual description; 2 mechanism/causal intuition; 3 technical or
  quantitative explanation; 4 formal derivation or implementation-level detail.

Return JSON with: verdict, coverage_score, observed_depth, slide_ids (list of slide
numbers that support your judgment), rationale, missing_elements (list), critical_error (bool).

DECK CONTENT:
{deck_text}
"""


def judge_claim_coverage(
    client: ModelClient,
    *,
    paper_id: str,
    deck_id: str,
    profile_id: str,
    claim: Claim,
    deck_text: str,
) -> ClaimJudgment:
    pr = claim.profiles.get(profile_id)
    depth_min = pr.depth_min if pr else 1
    depth_max = pr.depth_max if pr else 3
    evidence_required = pr.evidence_required if pr else False

    prompt = COVERAGE_PROMPT.replace("{claim_brief}", _claim_brief(claim)).replace(
        "{depth_min}", str(depth_min)
    ).replace("{depth_max}", str(depth_max)).replace(
        "{evidence_required}", str(evidence_required)
    ).replace("{deck_text}", deck_text)

    out = client.complete_json(
        [
            {"role": "system", "content": SYSTEM_COVERAGE},
            {"role": "user", "content": prompt},
        ],
        ClaimJudgmentLLM,
        max_tokens=32000,
    )
    return ClaimJudgment(
        paper_id=paper_id,
        deck_id=deck_id,
        profile_id=profile_id,
        claim_id=claim.claim_id,
        verdict=out.verdict,
        coverage_score=out.coverage_score,
        slide_ids=out.slide_ids,
        source_evidence_ids=list(claim.source_evidence_ids),
        observed_depth=out.observed_depth,
        rationale=out.rationale,
        missing_elements=out.missing_elements,
        critical_error=out.critical_error,
        status="ok",
    )


# ---------------------------------------------------------------------------
# Faithfulness (assertion extraction + verification)
# ---------------------------------------------------------------------------

SYSTEM_ASSERTIONS = (
    "You extract distinct scientific assertions from visible slide content. An "
    "assertion is a claim about the work, its methods, or its results. Deduplicate "
    "semantically identical assertions. Include plot values, captions and diagrams "
    "described in text. Do not add interpretation."
)

ASSERTIONS_PROMPT = """\
List the distinct scientific assertions in the slide content below. For each, give the
assertion text and the integer slide_id (the slide number, e.g. 11) it appears on.
Return JSON {"assertions":[...]}.

DECK CONTENT:
{deck_text}
"""

SYSTEM_VERIFY = (
    "You verify whether a slide assertion is supported by the source paper. Distinguish "
    "unsupported from contradicted. For quantities, check value, unit, comparator, "
    "direction and conditions. Correct audience-oriented background that is not a "
    "paper-specific finding should be labeled external_context."
)

VERIFY_PROMPT = """\
Verify this assertion against the source paper.

ASSERTION: {assertion}

Verdicts:
- supported (score 1.0): fully supported by the paper.
- partial (0.5): roughly right but missing a qualifier or condition.
- contradicted (0.0): conflicts with the paper.
- unsupported (0.0): not stated in the paper.
- unknown: cannot resolve (technical uncertainty).
- external_context: correct background not specific to this paper's findings.

Return JSON with: verdict, score, source_evidence_ids (list), critical_error (bool),
error_category (one of: fabrication, reversed_result, wrong_comparator,
scope_expansion, unsupported_causality, method_misrepresentation, omitted_qualifier,
or null), rationale.

PAPER:
{paper_text}
"""


def extract_assertions(
    client: ModelClient, *, deck_id: str, deck_text: str
) -> list[AssertionLLM]:
    out = client.complete_json(
        [
            {"role": "system", "content": SYSTEM_ASSERTIONS},
            {"role": "user", "content": ASSERTIONS_PROMPT.replace("{deck_text}", deck_text)},
        ],
        AssertionsLLM,
        max_tokens=32000,
    )
    return out.assertions


def verify_assertions(
    client: ModelClient,
    *,
    paper_id: str,
    deck_id: str,
    assertions: Sequence[AssertionLLM],
    paper_text: str,
) -> list[AssertionVerification]:
    records: list[AssertionVerification] = []
    for a in assertions:
        prompt = VERIFY_PROMPT.replace("{assertion}", a.assertion).replace(
            "{paper_text}", paper_text
        )
        out = client.complete_json(
            [
                {"role": "system", "content": SYSTEM_VERIFY},
                {"role": "user", "content": prompt},
            ],
            AssertionVerdictLLM,
            max_tokens=16000,
        )
        records.append(
            AssertionVerification(
                paper_id=paper_id,
                deck_id=deck_id,
                assertion_id=f"A{len(records) + 1:03d}",
                assertion=a.assertion,
                verdict=out.verdict,
                score=out.score,
                slide_ids=[a.slide_id],
                source_evidence_ids=out.source_evidence_ids,
                critical_error=out.critical_error,
                error_category=out.error_category,
                rationale=out.rationale,
                status="ok",
            )
        )
    return records


# ---------------------------------------------------------------------------
# Evidence grounding
# ---------------------------------------------------------------------------

SYSTEM_EVIDENCE = (
    "You judge whether a slide deck communicates supporting evidence for a claim. "
    "A source citation alone is not evidence. A single diagram may support a method "
    "claim but not an empirical performance claim."
)

EVIDENCE_PROMPT = """\
Claim: {claim_brief}

Judge the deck below on four independent 0/1 indicators:
- presence: a meaningful piece of supporting evidence for THIS claim is present.
- relevance: that evidence is relevant to this specific claim.
- accuracy: the data, labels, conditions and meaning are accurate.
- interpretation: the evidence is linked to the claim (contextualized/explained).

Return JSON with: presence, relevance, accuracy, interpretation, slide_ids, rationale.

DECK CONTENT:
{deck_text}
"""


def judge_evidence(
    client: ModelClient,
    *,
    paper_id: str,
    deck_id: str,
    claim: Claim,
    deck_text: str,
) -> EvidenceJudgment:
    prompt = (
        EVIDENCE_PROMPT.replace("{claim_brief}", _claim_brief(claim))
        .replace("{deck_text}", deck_text)
    )
    out = client.complete_json(
        [
            {"role": "system", "content": SYSTEM_EVIDENCE},
            {"role": "user", "content": prompt},
        ],
        EvidenceJudgmentLLM,
        max_tokens=16000,
    )
    e = out.presence * out.relevance * out.accuracy * (0.5 + 0.5 * out.interpretation)
    return EvidenceJudgment(
        paper_id=paper_id,
        deck_id=deck_id,
        claim_id=claim.claim_id,
        presence=out.presence,
        relevance=out.relevance,
        accuracy=out.accuracy,
        interpretation=out.interpretation,
        evidence_score=e,
        slide_ids=out.slide_ids,
        rationale=out.rationale,
        status="ok",
    )
