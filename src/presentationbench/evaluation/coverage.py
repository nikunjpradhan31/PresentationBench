"""Importance-weighted claim coverage (P0, spec 8.1).

Deterministic aggregation over claim-level coverage scores. LLM judges produce
the per-claim coverage scores and verdicts; this module combines them.
"""

from __future__ import annotations

from typing import Sequence

from ..schemas import CoverageVerdict

# coverage_score -> numeric mapping already yields 1 / 0.5 / 0.


def importance_weighted_claim_coverage(
    weights: Sequence[float], scores: Sequence[float]
) -> float:
    """IWCC = sum(w_i * c_i) / sum(w_i) over required claims (weight > 0)."""
    if len(weights) != len(scores):
        raise ValueError("weights and scores must have equal length")
    numerator = 0.0
    denominator = 0.0
    for w, c in zip(weights, scores):
        if w > 0:
            numerator += w * c
            denominator += w
    if denominator == 0:
        return float("nan")  # no applicable required claims -> not applicable
    return numerator / denominator


def essential_claim_recall(
    weights: Sequence[float],
    scores: Sequence[float],
    *,
    essential_weight: float = 3.0,
    full_score: float = 1.0,
) -> float:
    """Fraction of required weight-3 claims fully communicated (score == 1)."""
    ess = [c for w, c in zip(weights, scores) if w == essential_weight]
    if not ess:
        return float("nan")
    return sum(1 for c in ess if c >= full_score) / len(ess)


def unweighted_required_coverage(scores: Sequence[float]) -> float:
    if not scores:
        return float("nan")
    return sum(scores) / len(scores)


VERDICT_SCORE = {
    CoverageVerdict.complete: 1.0,
    CoverageVerdict.partial: 0.5,
    CoverageVerdict.missing: 0.0,
    CoverageVerdict.misrepresented: 0.0,
    CoverageVerdict.unknown: None,  # handled separately; excluded from aggregates
}
