"""Scientific faithfulness (P0, spec 8.3).

Atomic-assertion verification (FActScore-inspired). Distinct scientific
assertions extracted from visible slides are verified against the source paper.
"""

from __future__ import annotations

from typing import Sequence

from ..schemas import FaithfulnessVerdict

# Verdict -> score. "unknown" and "external_context" are excluded from the
# denominator, not scored.
VERDICT_SCORE = {
    FaithfulnessVerdict.supported: 1.0,
    FaithfulnessVerdict.partial: 0.5,
    FaithfulnessVerdict.contradicted: 0.0,
    FaithfulnessVerdict.unsupported: 0.0,
    FaithfulnessVerdict.unknown: None,
    FaithfulnessVerdict.external_context: None,
}

CRITICAL_CATEGORIES = (
    "fabrication",
    "reversed_result",
    "wrong_comparator",
    "scope_expansion",
    "unsupported_causality",
    "method_misrepresentation",
    "omitted_qualifier",
)


def scientific_faithfulness(
    verdicts: Sequence[FaithfulnessVerdict],
) -> float:
    """SF = sum(f_j) / (number of distinct scored assertions)."""
    scored = [VERDICT_SCORE[v] for v in verdicts if VERDICT_SCORE[v] is not None]
    if not scored:
        return float("nan")
    return sum(scored) / len(scored)


def count_verdicts(verdicts: Sequence[FaithfulnessVerdict]) -> dict[str, int]:
    from collections import Counter

    return dict(Counter(v.value for v in verdicts))


def is_critical(category: str | None) -> bool:
    return category in CRITICAL_CATEGORIES
