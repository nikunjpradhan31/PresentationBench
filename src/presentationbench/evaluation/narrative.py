"""Narrative coherence: prerequisite ordering (deterministic)."""

from __future__ import annotations

from typing import Sequence

from ..schemas import ClaimJudgment, Reference


def build_claim_slide_map(claim_judgments: Sequence[ClaimJudgment]) -> dict[str, int]:
    """Map claim_id -> first slide index where it appears (min slide_ids)."""
    m: dict[str, int] = {}
    for j in claim_judgments:
        if j.slide_ids:
            m[j.claim_id] = min(j.slide_ids)
    return m


def prerequisite_ordering_score(
    reference: Reference,
    claim_slide_map: dict[str, int],
) -> float:
    """Score satisfied prerequisite edges.

    For each edge A->B (A in prerequisite_claim_ids of B), check if
    first_appearance(A) < first_appearance(B). Edges where either endpoint
    is missing from claim_slide_map are skipped (claim not covered/missing).
    Returns NaN if no applicable edges.
    """
    total = 0
    satisfied = 0
    for claim in reference.claims:
        for prereq_id in claim.prerequisite_claim_ids:
            a_pos = claim_slide_map.get(prereq_id)
            b_pos = claim_slide_map.get(claim.claim_id)
            if a_pos is None or b_pos is None:
                continue
            total += 1
            if a_pos < b_pos:
                satisfied += 1
    if total == 0:
        return float("nan")
    return satisfied / total


def prerequisite_ordering_details(
    reference: Reference,
    claim_slide_map: dict[str, int],
) -> dict:
    total = 0
    satisfied = 0
    violations: list[dict] = []
    for claim in reference.claims:
        for prereq_id in claim.prerequisite_claim_ids:
            a_pos = claim_slide_map.get(prereq_id)
            b_pos = claim_slide_map.get(claim.claim_id)
            if a_pos is None or b_pos is None:
                continue
            total += 1
            ok = a_pos < b_pos
            if ok:
                satisfied += 1
            else:
                violations.append({
                    "prereq": prereq_id,
                    "claim": claim.claim_id,
                    "prereq_slide": a_pos,
                    "claim_slide": b_pos,
                })
    score = satisfied / total if total else float("nan")
    return {"score": score, "total": total, "satisfied": satisfied, "violations": violations}
