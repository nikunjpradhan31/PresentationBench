"""Deterministic scorecard aggregation (spec 8).

Combines item-level judge outputs into the normalized [0,1] scorecard. No
LLM-generated overall score; everything is deterministic Python.
"""

from __future__ import annotations

from typing import Any, Sequence

from ..schemas import (
    AssertionVerification,
    Claim,
    ClaimJudgment,
    EvidenceJudgment,
    Reference,
)
from .audience import audience_adaptation, depth_fit
from .coverage import (
    essential_claim_recall,
    importance_weighted_claim_coverage,
    unweighted_required_coverage,
)
from .efficiency import budget_compliance
from .faithfulness import scientific_faithfulness
from .grounding import evidence_grounding


def _required_claims(reference: Reference, profile_id: str) -> list[Claim]:
    out = []
    for c in reference.claims:
        pr = c.profiles.get(profile_id)
        if pr and pr.required and pr.weight > 0:
            out.append(c)
    return out


def build_scorecard(
    reference: Reference,
    profile_id: str,
    *,
    claim_judgments: Sequence[ClaimJudgment],
    evidence_judgments: Sequence[EvidenceJudgment],
    assertion_verifications: Sequence[AssertionVerification],
    actual_slides: int,
    max_slides: int,
) -> dict[str, Any]:
    claims = _required_claims(reference, profile_id)

    # Map claim_id -> weight and judgment
    jmap = {j.claim_id: j for j in claim_judgments}
    weights = [c.profiles[profile_id].weight for c in claims]
    coverage_scores = [
        jmap[c.claim_id].coverage_score
        if c.claim_id in jmap and jmap[c.claim_id].status == "ok"
        else 0.0
        for c in claims
    ]

    iwcc = importance_weighted_claim_coverage(weights, coverage_scores)
    essential_recall = essential_claim_recall(weights, coverage_scores)
    unweighted = unweighted_required_coverage(coverage_scores)

    # Evidence grounding
    ev_claims = [c for c in claims if c.profiles[profile_id].evidence_required]
    emap = {e.claim_id: e for e in evidence_judgments}
    ev_weights = [c.profiles[profile_id].weight for c in ev_claims]
    ev_scores = [
        emap[c.claim_id].evidence_score if c.claim_id in emap else 0.0
        for c in ev_claims
    ]
    eg = evidence_grounding(ev_weights, ev_scores)

    # Faithfulness
    verdicts = [a.verdict for a in assertion_verifications if a.status == "ok"]
    sf = scientific_faithfulness(verdicts)
    critical_errors = [a for a in assertion_verifications if a.critical_error]

    # Depth fit (eligible = accurately communicated required claims)
    eligible = [
        (c, jmap[c.claim_id])
        for c in claims
        if c.claim_id in jmap
        and jmap[c.claim_id].status == "ok"
        and jmap[c.claim_id].verdict.value in ("complete", "partial")
    ]
    if eligible:
        d_weights = [c.profiles[profile_id].weight for c, _ in eligible]
        d_obs = [j.observed_depth for _, j in eligible]
        d_lo = [c.profiles[profile_id].depth_min for c, _ in eligible]
        d_hi = [c.profiles[profile_id].depth_max for c, _ in eligible]
        depth = depth_fit(d_obs, d_lo, d_hi, d_weights)
    else:
        depth = float("nan")

    # Budget
    budget = budget_compliance(max_slides, actual_slides)

    # Placeholder audience submetrics (implemented in M7)
    aa = audience_adaptation({"depth": depth})

    return {
        "iwcc": iwcc,
        "essential_recall": essential_recall,
        "unweighted_required_coverage": unweighted,
        "eg": eg,
        "sf": sf,
        "critical_error_count": len(critical_errors),
        "critical_error_categories": sorted({a.error_category for a in critical_errors if a.error_category}),
        "depth_fit": depth,
        "audience_adaptation": aa,
        "budget_compliance": budget,
        "actual_slides": actual_slides,
        "max_slides": max_slides,
        "required_claim_count": len(claims),
        "evidence_claim_count": len(ev_claims),
        "assertion_count": len(verdicts),
    }
