"""Metric aggregation unit tests (spec 14.1 exact fixtures)."""

from presentationbench.evaluation.audience import depth_penalty, depth_fit
from presentationbench.evaluation.coverage import (
    essential_claim_recall,
    importance_weighted_claim_coverage,
)
from presentationbench.evaluation.efficiency import budget_compliance
from presentationbench.evaluation.faithfulness import scientific_faithfulness
from presentationbench.evaluation.grounding import (
    evidence_grounding,
    gated_evidence_score,
)
from presentationbench.schemas import FaithfulnessVerdict


def test_iwcc_fixture():
    # weights [3,3,2,2], scores [1,1,0.5,0] -> 0.7
    assert importance_weighted_claim_coverage([3, 3, 2, 2], [1, 1, 0.5, 0]) == 0.7


def test_iwcc_ignores_zero_weight():
    # zero-weight optional claim does not change the denominator
    assert importance_weighted_claim_coverage([3, 3, 2, 2, 0], [1, 1, 0.5, 0, 1]) == 0.7


def test_essential_recall_counts_weight3():
    assert essential_claim_recall([3, 3, 2, 2], [1, 0.5, 1, 1]) == 0.5


def test_eg_gating():
    # P, R, A, I binary indicators
    assert gated_evidence_score([0], [1], [1], [1])[0] == 0.0   # absent
    assert gated_evidence_score([1], [0], [1], [1])[0] == 0.0   # irrelevant
    assert gated_evidence_score([1], [1], [0], [1])[0] == 0.0   # inaccurate
    assert gated_evidence_score([1], [1], [1], [0])[0] == 0.5   # no interpretation
    assert gated_evidence_score([1], [1], [1], [1])[0] == 1.0   # complete


def test_eg_weighted():
    # weights [3,3], evidence scores [1.0, 0.5] -> (3*1 + 3*0.5)/6 = 0.75
    assert evidence_grounding([3, 3], [1.0, 0.5]) == 0.75


def test_sf_fixture():
    vs = [
        FaithfulnessVerdict.supported,
        FaithfulnessVerdict.partial,
        FaithfulnessVerdict.contradicted,
        FaithfulnessVerdict.unsupported,
    ]
    assert scientific_faithfulness(vs) == 0.375


def test_sf_duplicates_and_unknown_do_not_inflate_denominator():
    vs = [
        FaithfulnessVerdict.supported,
        FaithfulnessVerdict.supported,  # duplicate assertion (deduped upstream)
        FaithfulnessVerdict.unknown,     # excluded
        FaithfulnessVerdict.contradicted,
    ]
    # scored set: [1.0, 1.0, 0.0] -> 2/3
    assert scientific_faithfulness(vs) == 2 / 3


def test_depth_fixture():
    assert depth_penalty(2, 1, 2) == 1.0   # within [1,2]
    assert depth_penalty(4, 1, 2) == 0.5   # over by 2 -> 1 - 2/4
    assert depth_penalty(0, 1, 2) == 0.75  # under by 1 -> 1 - 1/4


def test_depth_fit_weighted():
    # one within-range (D=1) w=3, one over-range (D=0.5) w=1 -> (3*1+1*0.5)/4
    assert depth_fit([2, 4], [1, 1], [2, 2], [3, 1]) == (3 * 1 + 1 * 0.5) / 4


def test_budget_fixture():
    assert budget_compliance(10, 20) == 0.5
    assert budget_compliance(10, 8) == 1.0
