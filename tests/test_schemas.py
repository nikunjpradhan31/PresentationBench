"""Tests for reference schema validation (spec 7.4 / 14.1)."""

import pytest

from presentationbench.schemas import (
    Claim,
    ClaimType,
    EvidenceRole,
    EvidenceSourceType,
    EvidenceUnit,
    Fact,
    ProfileRequirements,
    Reference,
)


def _min_claim(**kw) -> Claim:
    base = dict(
        claim_id="C1",
        type=ClaimType.method,
        canonical_claim="c",
        core_proposition="c",
        global_importance=3,
    )
    base.update(kw)
    return Claim(**base)


def test_valid_reference_computes_hash():
    ref = Reference(
        paper_id="P1",
        source_sha256="abc",
        claims=[_min_claim()],
    )
    assert len(ref.compute_content_hash()) == 64


def test_dangling_evidence_id_rejected():
    with pytest.raises(ValueError):
        Reference(
            paper_id="P1",
            source_sha256="abc",
            claims=[_min_claim(source_evidence_ids=["E_MISSING"])],
        )


def test_dangling_prerequisite_rejected():
    with pytest.raises(ValueError):
        Reference(
            paper_id="P1",
            source_sha256="abc",
            claims=[_min_claim(prerequisite_claim_ids=["C_MISSING"])],
        )


def test_dangling_question_claim_rejected():
    from presentationbench.schemas import Question, QuestionType

    with pytest.raises(ValueError):
        Reference(
            paper_id="P1",
            source_sha256="abc",
            claims=[_min_claim()],
            questions=[
                Question(
                    question_id="Q1",
                    type=QuestionType.conceptual,
                    question="q",
                    answer_key="a",
                    claim_ids=["C_MISSING"],
                )
            ],
        )


def test_duplicate_claim_id_rejected():
    with pytest.raises(ValueError):
        Reference(
            paper_id="P1",
            source_sha256="abc",
            claims=[_min_claim(), _min_claim()],
        )


def test_depth_interval_invalid_rejected():
    with pytest.raises(ValueError):
        ProfileRequirements(
            required=True, weight=2, depth_min=3, depth_max=1
        )


def test_full_reference_roundtrip():
    claim = Claim(
        claim_id="C04",
        type=ClaimType.primary_finding,
        canonical_claim="Method reduces latency 35% vs baseline B at batch 16.",
        core_proposition="Method reduces latency vs baseline B.",
        global_importance=3,
        facts=[Fact(fact_id="F1", metric="latency", value=35, unit="%", baseline="B")],
        source_evidence_ids=["E12"],
        profiles={
            "RES10": ProfileRequirements(
                required=True,
                weight=3,
                depth_min=3,
                depth_max=4,
                evidence_required=True,
                required_core_fact_ids=["F1"],
            )
        },
    )
    evidence = EvidenceUnit(
        evidence_id="E12",
        source_type=EvidenceSourceType.table,
        page=7,
        excerpt="table 2 cells",
        role=EvidenceRole.supports_quantitative_comparison,
    )
    ref = Reference(paper_id="P1", source_sha256="abc", claims=[claim], evidence=[evidence])
    ref.content_hash = ref.compute_content_hash()
    reloaded = Reference.model_validate_json(ref.model_dump_json())
    assert reloaded.claims[0].claim_id == "C04"
    assert reloaded.content_hash == ref.content_hash
