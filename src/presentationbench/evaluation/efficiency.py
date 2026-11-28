"""Length and information efficiency (P1, spec 8.5).

Static slide budgets only; actual duration cannot be inferred from slides.
"""

from __future__ import annotations

from typing import Sequence


def budget_compliance(max_slides: int, actual_slides: int) -> float:
    """min(1, max_slides / actual_slides), actual_slides > 0."""
    if actual_slides <= 0:
        raise ValueError("actual_slides must be positive")
    return min(1.0, max_slides / actual_slides)


def redundancy_ratio(
    repeated_occurrences: int, total_occurrences: int
) -> float:
    """unnecessary_repeated_content_occurrences / total_content_occurrences."""
    if total_occurrences <= 0:
        return float("nan")
    return repeated_occurrences / total_occurrences


def weighted_claim_efficiency(
    weights: Sequence[float], scores: Sequence[float], actual_slides: int
) -> float:
    """sum(w_i * c_i) / actual_slides (unbounded diagnostic, weighted units/slide)."""
    if actual_slides <= 0:
        raise ValueError("actual_slides must be positive")
    return sum(w * c for w, c in zip(weights, scores)) / actual_slides
