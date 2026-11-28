"""Claim-evidence grounding (P0, spec 8.2).

Gated evidence score: e_i = P_i * R_i * A_i * (0.5 + 0.5 * I_i). Relevance and
accuracy are necessary (multiplied), not averaged, so irrelevant or false
evidence cannot receive credit.
"""

from __future__ import annotations

from typing import Sequence


def gated_evidence_score(
    presence: Sequence[float],
    relevance: Sequence[float],
    accuracy: Sequence[float],
    interpretation: Sequence[float],
) -> list[float]:
    """Per-claim evidence score e_i for binary indicators P, R, A, I."""
    n = len(presence)
    assert len(relevance) == len(accuracy) == len(interpretation) == n
    out = []
    for p, r, a, i in zip(presence, relevance, accuracy, interpretation):
        out.append(p * r * a * (0.5 + 0.5 * i))
    return out


def evidence_grounding(
    weights: Sequence[float],
    evidence_scores: Sequence[float],
) -> float:
    """EG = sum(w_i * e_i) / sum(w_i) over claims with evidence_required."""
    numerator = 0.0
    denominator = 0.0
    for w, e in zip(weights, evidence_scores):
        if w > 0:
            numerator += w * e
            denominator += w
    if denominator == 0:
        return float("nan")
    return numerator / denominator
