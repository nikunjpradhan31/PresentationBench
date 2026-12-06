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


# ---------------------------------------------------------------------------
# Information density
# ---------------------------------------------------------------------------

def _density_target(max_slides: int) -> float:
    """Target words-per-slide heuristic.

    150 w/s for 10-slide decks, 120 w/s for 25-slide decks, linear
    interpolation in between, clamped outside.
    """
    if max_slides <= 10:
        return 150.0
    if max_slides >= 25:
        return 120.0
    # linear interpolation: 150 -> 120 over 10 -> 25
    return 150.0 - (max_slides - 10) * (30.0 / 15.0)


def information_density(
    actual_slides: int,
    deck_text: str | None,
    max_slides: int,
) -> dict[str, float]:
    """Deterministic information-density metric.

    words_per_slide = len(words) / actual_slides
    density_score   = 1 - min(1, abs(wps - target) / target)
    where target is derived from max_slides via _density_target.

    Returns dict with ``words_per_slide``, ``density_score``, ``target_wps``.
    """
    if actual_slides <= 0:
        raise ValueError("actual_slides must be positive")
    text = deck_text or ""
    words = text.split()
    wps = len(words) / actual_slides if actual_slides else 0.0
    target = _density_target(max_slides)
    density_score = 1.0 - min(1.0, abs(wps - target) / target) if target else 0.0
    return {
        "words_per_slide": float(wps),
        "density_score": float(density_score),
        "target_wps": float(target),
        "word_count": float(len(words)),
    }


# ---------------------------------------------------------------------------
# Redundancy detection (n-gram overlap across slides)
# ---------------------------------------------------------------------------

def _normalize_tokens(text: str) -> list[str]:
    return text.lower().split()


def _ngrams(tokens: list[str], n: int = 5) -> set[tuple[str, ...]]:
    if len(tokens) < n:
        return set()
    return {tuple(tokens[i : i + n]) for i in range(len(tokens) - n + 1)}


def compute_redundancy(
    slides_text_list: Sequence[str] | None,
    n: int = 5,
) -> float:
    """N-gram overlap redundancy across slides.

    Computes 5-gram sets per slide, then:
      total = sum(len(set_i))
      repeated = sum(freq - 1 for each ngram with freq > 1)
      redundancy_ratio = repeated / total

    Returns 0.0 when no n-grams exist, NaN for empty input is avoided
    (returns 0.0 for empty/None).
    """
    if not slides_text_list:
        return 0.0
    per_slide_sets: list[set[tuple[str, ...]]] = []
    for t in slides_text_list:
        if not t:
            per_slide_sets.append(set())
            continue
        toks = _normalize_tokens(t)
        per_slide_sets.append(_ngrams(toks, n))

    total = sum(len(s) for s in per_slide_sets)
    if total == 0:
        return 0.0

    from collections import Counter

    freq: Counter = Counter()
    for s in per_slide_sets:
        freq.update(s)

    repeated = sum(c - 1 for c in freq.values() if c > 1)
    return repeated / total
