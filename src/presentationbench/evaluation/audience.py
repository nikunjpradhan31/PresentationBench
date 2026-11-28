"""Audience adaptation (P0, spec 8.4).

Four subdimensions: depth fit, prerequisite coverage (PK), content relevance
(CR), and language accessibility (LA). Each is reported independently; the
equal-weight AA aggregation is optional and provisional.
"""

from __future__ import annotations

from typing import Sequence


def depth_penalty(observed: int, lo: int, hi: int, *, scale: int = 4) -> float:
    """delta_i = max(0, lo - d_i, d_i - hi); D_i = 1 - delta_i / scale."""
    delta = max(0, lo - observed, observed - hi)
    return 1.0 - delta / scale


def depth_fit(
    observed_depths: Sequence[int],
    lower_bounds: Sequence[int],
    upper_bounds: Sequence[int],
    weights: Sequence[float],
    *,
    scale: int = 4,
) -> float:
    """Weighted mean of D_i over eligible claims (missing/misrepresented excluded)."""
    if not (len(observed_depths) == len(lower_bounds) == len(upper_bounds) == len(weights)):
        raise ValueError("mismatched input lengths")
    numerator = 0.0
    denominator = 0.0
    for d, lo, hi, w in zip(observed_depths, lower_bounds, upper_bounds, weights):
        if w > 0:
            numerator += w * depth_penalty(d, lo, hi, scale=scale)
            denominator += w
    if denominator == 0:
        return float("nan")
    return numerator / denominator


def prerequisite_coverage(passed: Sequence[bool]) -> float:
    """Fraction of applicable required prerequisites adequately explained."""
    if not passed:
        return float("nan")
    return sum(1 for p in passed if p) / len(passed)


def content_relevance(relevant: Sequence[bool]) -> float:
    """Relevant substantive units / all substantive units."""
    if not relevant:
        return float("nan")
    return sum(1 for r in relevant if r) / len(relevant)


def language_accessibility(passed: Sequence[bool]) -> float:
    """Passed applicable checklist items / applicable items."""
    if not passed:
        return float("nan")
    return sum(1 for p in passed if p) / len(passed)


def audience_adaptation(submetrics: dict[str, float]) -> float:
    """Equal-weight mean of non-null submetrics (optional/provisional)."""
    vals = [v for v in submetrics.values() if v == v]  # exclude NaN
    if not vals:
        return float("nan")
    return sum(vals) / len(vals)
