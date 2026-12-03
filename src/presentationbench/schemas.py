"""Typed data contracts for PresentationBench.

All evaluation inputs and outputs are Pydantic models. Reference records
(section 7) are validated for resolvable cross-references: a real reference
must not contain dangling claim/evidence/fact/question IDs.
"""

from __future__ import annotations

import hashlib
import json
from enum import Enum
from typing import Any, Literal, Optional

from pydantic import BaseModel, ConfigDict, Field, model_validator

SCHEMA_VERSION = "1.0"

# Profile IDs used throughout the project. Kept configurable in spirit; the
# reference schema does not hard-restrict keys so new profiles can be added,
# but the canonical four are declared here.
CANONICAL_PROFILE_IDS = ("UG10", "UG30", "GRAD10", "GRAD30", "RES10", "RES30")


# ---------------------------------------------------------------------------
# Enums
# ---------------------------------------------------------------------------

class CoverageVerdict(str, Enum):
    """Claim coverage verdicts (spec 8.1)."""
    complete = "complete"
    partial = "partial"
    missing = "missing"
    misrepresented = "misrepresented"
    unknown = "unknown"


class FaithfulnessVerdict(str, Enum):
    """Atomic assertion verification verdicts (spec 8.3)."""
    supported = "supported"
    partial = "partial"
    contradicted = "contradicted"
    unsupported = "unsupported"
    unknown = "unknown"
    external_context = "external_context"


class ReviewStatus(str, Enum):
    verified = "verified"
    provisional = "provisional"
    unreviewed = "unreviewed"


class EvidenceSourceType(str, Enum):
    text = "text"
    table = "table"
    figure = "figure"
    equation = "equation"
    section = "section"


class ProfileProvenance(str, Enum):
    controlled = "controlled"
    original = "original"
    hypothetical = "hypothetical"
    unknown = "unknown"


class DeckSourceType(str, Enum):
    generated = "generated"
    human_authored = "human_authored"
    existing_ai = "existing_ai"
    unknown = "unknown"


class RenderStatus(str, Enum):
    ok = "ok"
    empty = "empty"
    unreadable = "unreadable"
    failed = "failed"


class ClaimType(str, Enum):
    problem = "problem"
    gap = "gap"
    contribution = "contribution"
    method = "method"
    primary_finding = "primary_finding"
    secondary_finding = "secondary_finding"
    assumption = "assumption"
    limitation = "limitation"
    implication = "implication"
    implementation_detail = "implementation_detail"


class QuestionType(str, Enum):
    evidence_interpretation = "evidence_interpretation"
    conceptual = "conceptual"
    quantitative = "quantitative"
    reasoning = "reasoning"


class EvidenceRole(str, Enum):
    supports_quantitative_comparison = "supports_quantitative_comparison"
    supports_method = "supports_method"
    supports_claim = "supports_claim"
    context = "context"


# ---------------------------------------------------------------------------
# Scientific reference model (spec 7)
# ---------------------------------------------------------------------------

class Fact(BaseModel):
    """A machine-checkable atomic fact within a claim."""
    model_config = ConfigDict(extra="forbid")

    fact_id: str
    metric: Optional[str] = None
    value: Optional[float | str] = None
    unit: Optional[str] = None
    baseline: Optional[str] = None
    conditions: Optional[str] = None
    direction: Optional[str] = None  # e.g. "increases", "decreases", "matches"


class ProfileRequirements(BaseModel):
    """Per-profile claim requirements (spec 7.2 / 7.4)."""
    model_config = ConfigDict(extra="forbid")

    required: bool
    weight: int = Field(ge=0, le=3)
    depth_min: int = Field(ge=0, le=4)
    depth_max: int = Field(ge=0, le=4)
    evidence_required: bool = False
    required_core_fact_ids: list[str] = Field(default_factory=list)
    evidence_requirements: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def _check_depth_interval(self) -> "ProfileRequirements":
        if self.depth_min > self.depth_max:
            raise ValueError("depth_min must be <= depth_max")
        return self


class Claim(BaseModel):
    """A scientific communication unit grounded in the source paper."""
    model_config = ConfigDict(extra="forbid")

    claim_id: str
    type: ClaimType
    canonical_claim: str
    core_proposition: str
    global_importance: int = Field(ge=0, le=3)
    facts: list[Fact] = Field(default_factory=list)
    qualifications: list[str] = Field(default_factory=list)
    source_evidence_ids: list[str] = Field(default_factory=list)
    depth_levels: dict[int, list[str]] = Field(default_factory=dict)
    prerequisite_claim_ids: list[str] = Field(default_factory=list)
    profiles: dict[str, ProfileRequirements] = Field(default_factory=dict)


class EvidenceUnit(BaseModel):
    """A resolvable source evidence location (spec 7.4)."""
    model_config = ConfigDict(extra="forbid")

    evidence_id: str
    source_type: EvidenceSourceType
    source_label: Optional[str] = None
    page: int = Field(ge=1)
    excerpt: str = ""
    bbox: Optional[list[float]] = None
    asset_path: Optional[str] = None
    role: EvidenceRole = EvidenceRole.supports_claim


class Question(BaseModel):
    """A source-grounded comprehension question (spec 8.8)."""
    model_config = ConfigDict(extra="forbid")

    question_id: str
    claim_ids: list[str] = Field(default_factory=list)
    type: QuestionType
    question: str
    answer_key: str
    required_answer_elements: list[str] = Field(default_factory=list)
    source_evidence_ids: list[str] = Field(default_factory=list)
    profile_ids: list[str] = Field(default_factory=list)


class ReviewerMeta(BaseModel):
    """Human review metadata (spec 7.1)."""
    model_config = ConfigDict(extra="forbid")

    reviewer_id: str
    review_date: str
    decision: Literal["approved", "revised", "rejected"] = "approved"
    notes: str = ""


class Reference(BaseModel):
    """Root scientific reference model (spec 7.4)."""
    model_config = ConfigDict(extra="forbid")

    schema_version: str = SCHEMA_VERSION
    paper_id: str
    review_status: ReviewStatus = ReviewStatus.unreviewed
    source_sha256: str
    claims: list[Claim] = Field(default_factory=list)
    evidence: list[EvidenceUnit] = Field(default_factory=list)
    questions: list[Question] = Field(default_factory=list)
    reviewer: Optional[ReviewerMeta] = None
    content_hash: Optional[str] = None

    @model_validator(mode="after")
    def _validate_cross_references(self) -> "Reference":
        claim_ids = {c.claim_id for c in self.claims}
        evidence_ids = {e.evidence_id for e in self.evidence}
        fact_ids = {f.fact_id for c in self.claims for f in c.facts}

        if len(claim_ids) != len(self.claims):
            raise ValueError("duplicate claim_id in reference")
        if len(evidence_ids) != len(self.evidence):
            raise ValueError("duplicate evidence_id in reference")
        if len(fact_ids) != sum(len(c.facts) for c in self.claims):
            raise ValueError("duplicate fact_id in reference")

        for claim in self.claims:
            missing = [e for e in claim.source_evidence_ids if e not in evidence_ids]
            if missing:
                raise ValueError(
                    f"claim {claim.claim_id} references missing evidence {missing}"
                )
            dangling_pre = [
                p for p in claim.prerequisite_claim_ids if p not in claim_ids
            ]
            if dangling_pre:
                raise ValueError(
                    f"claim {claim.claim_id} references missing prerequisite {dangling_pre}"
                )
            dangling_facts = [
                f for f in claim.facts
                if f.fact_id in fact_ids
                and any(
                    f.fact_id == g.fact_id
                    for c2 in self.claims
                    if c2.claim_id != claim.claim_id
                    for g in c2.facts
                )
            ]
            if dangling_facts:
                raise ValueError("fact_id reused across claims")

        q_ids = {q.question_id for q in self.questions}
        if len(q_ids) != len(self.questions):
            raise ValueError("duplicate question_id in reference")
        for q in self.questions:
            missing = [c for c in q.claim_ids if c not in claim_ids]
            if missing:
                raise ValueError(
                    f"question {q.question_id} references missing claim {missing}"
                )
            missing = [e for e in q.source_evidence_ids if e not in evidence_ids]
            if missing:
                raise ValueError(
                    f"question {q.question_id} references missing evidence {missing}"
                )
        return self

    def compute_content_hash(self) -> str:
        """Deterministic SHA-256 over the annotation content (excluding hash)."""
        payload = {
            "claims": [c.model_dump(exclude_none=True) for c in self.claims],
            "evidence": [e.model_dump(exclude_none=True) for e in self.evidence],
            "questions": [q.model_dump(exclude_none=True) for q in self.questions],
        }
        canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------------------
# Profiles (spec 7.3)
# ---------------------------------------------------------------------------

class ProfileSpec(BaseModel):
    """A public audience-duration profile."""
    model_config = ConfigDict(extra="forbid")

    profile_id: str
    audience_id: str
    audience_label: str
    prior_knowledge: list[str] = Field(default_factory=list)
    learning_objectives: list[str] = Field(default_factory=list)
    nominal_duration_minutes: int
    max_slides: int = Field(ge=1)
    required_prerequisites: list[str] = Field(default_factory=list)


# ---------------------------------------------------------------------------
# Dataset manifest (spec 4.1)
# ---------------------------------------------------------------------------

class DeckRecord(BaseModel):
    model_config = ConfigDict(extra="forbid")

    deck_id: str
    source_type: DeckSourceType
    generator: Optional[str] = None
    generator_revision: Optional[str] = None
    pdf_path: Optional[str] = None
    profile_id: Optional[str] = None
    profile_provenance: ProfileProvenance = ProfileProvenance.unknown
    source_url: Optional[str] = None
    sha256: Optional[str] = None
    format: Optional[str] = None
    rendering_method: Optional[str] = None
    license_status: Optional[str] = None
    availability_issue: Optional[str] = None


class PaperRecord(BaseModel):
    model_config = ConfigDict(extra="forbid")

    paper_id: str
    title: str
    domain: Optional[str] = None
    source_url: Optional[str] = None
    source_pdf: Optional[str] = None
    source_sha256: Optional[str] = None
    revision: Optional[str] = None
    split: Literal["development", "evaluation", "held_out"] = "development"
    reference_path: Optional[str] = None
    reference_review_status: Optional[ReviewStatus] = None
    decks: list[DeckRecord] = Field(default_factory=list)


# ---------------------------------------------------------------------------
# Parsed slide content (spec 6.2)
# ---------------------------------------------------------------------------

class TextBlock(BaseModel):
    model_config = ConfigDict(extra="forbid")

    block_id: str
    text: str
    bbox: list[float]
    page_number: int = Field(ge=1)


class SlideRecord(BaseModel):
    model_config = ConfigDict(extra="forbid")

    slide_id: str
    page_number: int = Field(ge=1)
    visible_text: str = ""
    text_blocks: list[TextBlock] = Field(default_factory=list)
    image_path: Optional[str] = None
    render_status: RenderStatus = RenderStatus.ok
    extracted_figures_or_tables: list[str] = Field(default_factory=list)
    provenance: dict[str, Any] = Field(default_factory=dict)


# ---------------------------------------------------------------------------
# Judge outputs (spec 9)
# ---------------------------------------------------------------------------

class ClaimJudgment(BaseModel):
    model_config = ConfigDict(extra="forbid")

    paper_id: str
    deck_id: str
    profile_id: str
    claim_id: str
    verdict: CoverageVerdict
    coverage_score: float = Field(ge=0.0, le=1.0)
    slide_ids: list[int] = Field(default_factory=list)
    source_evidence_ids: list[str] = Field(default_factory=list)
    observed_depth: int = Field(ge=0, le=4)
    rationale: str = ""
    missing_elements: list[str] = Field(default_factory=list)
    critical_error: bool = False
    status: Literal["ok", "unknown", "error"] = "ok"


class EvidenceJudgment(BaseModel):
    """Per-claim evidence grounding (spec 8.2)."""
    model_config = ConfigDict(extra="forbid")

    paper_id: str
    deck_id: str
    claim_id: str
    presence: float = Field(ge=0.0, le=1.0)          # P
    relevance: float = Field(ge=0.0, le=1.0)          # R
    accuracy: float = Field(ge=0.0, le=1.0)           # A
    interpretation: float = Field(ge=0.0, le=1.0)     # I
    evidence_score: float = Field(ge=0.0, le=1.0)     # gated e_i
    slide_ids: list[int] = Field(default_factory=list)
    rationale: str = ""
    status: Literal["ok", "unknown", "error"] = "ok"


class AssertionVerification(BaseModel):
    """Atomic assertion faithfulness (spec 8.3)."""
    model_config = ConfigDict(extra="forbid")

    paper_id: str
    deck_id: str
    assertion_id: str
    assertion: str
    verdict: FaithfulnessVerdict
    score: float = Field(ge=0.0, le=1.0)
    slide_ids: list[int] = Field(default_factory=list)
    source_evidence_ids: list[str] = Field(default_factory=list)
    critical_error: bool = False
    error_category: Optional[str] = None
    rationale: str = ""
    status: Literal["ok", "unknown", "error"] = "ok"


class QARecord(BaseModel):
    """Comprehension answerability record (spec 8.8)."""
    model_config = ConfigDict(extra="forbid")

    paper_id: str
    deck_id: str
    question_id: str
    condition: Literal["question_only", "deck", "source_paper"]
    answer: str
    grade: float = Field(ge=0.0, le=1.0)          # 1 / 0.5 / 0
    slide_grounded: Optional[bool] = None
    cited_slide_ids: list[int] = Field(default_factory=list)
    judge_rationale: str = ""
    status: Literal["ok", "unknown", "error"] = "ok"
