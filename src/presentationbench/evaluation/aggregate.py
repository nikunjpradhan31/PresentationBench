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
from .audience import (
    audience_adaptation,
    content_relevance,
    depth_fit,
    language_accessibility,
    prerequisite_coverage,
)
from .coverage import (
    essential_claim_recall,
    importance_weighted_claim_coverage,
    unweighted_required_coverage,
)
from .efficiency import (
    budget_compliance,
    compute_redundancy,
    information_density,
    weighted_claim_efficiency,
)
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
    # AA submetrics: optional direct boolean inputs (preferred for testing)
    prereq_passed: Sequence[bool] | None = None,
    relevant_flags: Sequence[bool] | None = None,
    la_passed: Sequence[bool] | None = None,
    # AA LLM judges: if client + context provided, run judges automatically
    client: Any | None = None,
    deck_text: str | None = None,
    paper_text: str | None = None,
    slides: Sequence[Any] | None = None,
    profile_spec: Any | None = None,
    required_prerequisites: Sequence[str] | None = None,
) -> dict[str, Any]:
    claims = _required_claims(reference, profile_id)

    # Map claim_id -> weight and judgment
    jmap = {j.claim_id: j for j in claim_judgments}
    n_unknown_claims = 0
    weights = []
    coverage_scores = []
    for c in claims:
        j = jmap.get(c.claim_id)
        if j is None or j.status != "ok":
            n_unknown_claims += 1
            continue
        weights.append(c.profiles[profile_id].weight)
        coverage_scores.append(j.coverage_score)

    iwcc = importance_weighted_claim_coverage(weights, coverage_scores) if weights else float("nan")
    essential_recall = essential_claim_recall(weights, coverage_scores)
    unweighted = unweighted_required_coverage(coverage_scores)

    # Evidence grounding
    ev_claims = [c for c in claims if c.profiles[profile_id].evidence_required]
    emap = {e.claim_id: e for e in evidence_judgments}
    n_unknown_evidence = 0
    ev_weights = []
    ev_scores = []
    for c in ev_claims:
        e = emap.get(c.claim_id)
        if e is None or e.status != "ok":
            n_unknown_evidence += 1
            continue
        ev_weights.append(c.profiles[profile_id].weight)
        ev_scores.append(e.evidence_score)
    eg = evidence_grounding(ev_weights, ev_scores) if ev_weights else float("nan")

    # Faithfulness
    verdicts = [a.verdict for a in assertion_verifications if a.status == "ok"]
    sf = scientific_faithfulness(verdicts)
    n_unknown_assertions = sum(1 for a in assertion_verifications if a.status != "ok")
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

    # Weighted claim efficiency (diagnostic, unbounded)
    try:
        wce = weighted_claim_efficiency(weights, coverage_scores, actual_slides)
    except ValueError:
        wce = float("nan")

    # Redundancy: derive slides_text_list from slides or deck_text
    slides_text_list: list[str] | None = None
    if slides is not None:
        slides_text_list = []
        for s in slides:
            if isinstance(s, str):
                slides_text_list.append(s)
            else:
                # SlideRecord or dict-like
                txt = getattr(s, "visible_text", None)
                if txt is None and isinstance(s, dict):
                    txt = s.get("visible_text", "")
                slides_text_list.append(txt or "")
    elif deck_text is not None:
        # fallback: treat whole deck as single entry -> no cross-slide redundancy
        slides_text_list = []

    redundancy = compute_redundancy(slides_text_list) if slides_text_list is not None else 0.0

    # Information density
    # ensure deck_text resolved (from slides if needed)
    _deck_text = deck_text
    if _deck_text is None and slides is not None:
        _deck_text = "\n".join(slides_text_list or [])
    info = information_density(actual_slides, _deck_text or "", max_slides)

    # Audience adaptation submetrics (PK, CR, LA) — conditional on client/context
    pk: float = float("nan")
    cr: float = float("nan")
    la: float = float("nan")

    # If direct boolean inputs provided, use them
    if prereq_passed is not None:
        pk = prerequisite_coverage(prereq_passed)
    if relevant_flags is not None:
        cr = content_relevance(relevant_flags)
    if la_passed is not None:
        la = language_accessibility(la_passed)

    # If client provided and flags not already set, run LLM judges
    if client is not None:
        # Lazy import to avoid circular
        from .audience_judges import (
            judge_content_relevance,
            judge_language_accessibility,
            judge_prerequisite_coverage,
        )

        # Resolve profile spec if available for labels
        audience_label = profile_id
        audience_id = profile_id
        prior_knowledge: list[str] = []
        checklist_items = None
        prereqs = list(required_prerequisites) if required_prerequisites is not None else []
        if profile_spec is not None:
            audience_label = getattr(profile_spec, "audience_label", audience_label)
            audience_id = getattr(profile_spec, "audience_id", audience_id)
            prior_knowledge = list(getattr(profile_spec, "prior_knowledge", []) or [])
            prereqs = list(getattr(profile_spec, "required_prerequisites", prereqs) or prereqs)
        # Also try to infer deck_text from slides if not provided
        if deck_text is None and slides is not None:
            from .judges import format_deck as _format_deck

            deck_text = _format_deck(slides)  # type: ignore[arg-type]

        if deck_text is not None:
            if prereq_passed is None and prereqs:
                try:
                    res = judge_prerequisite_coverage(
                        client,
                        profile_id=profile_id,
                        audience_label=audience_label,
                        prerequisites=prereqs,
                        deck_text=deck_text,
                    )
                    pk = prerequisite_coverage([p.passed for p in res.prerequisites])
                except Exception:
                    pass
            if relevant_flags is None and paper_text is not None:
                try:
                    res = judge_content_relevance(
                        client, paper_text=paper_text, deck_text=deck_text
                    )
                    cr = content_relevance([s.relevant for s in res.slides])
                except Exception:
                    pass
            if la_passed is None:
                try:
                    res = judge_language_accessibility(
                        client,
                        profile_id=profile_id,
                        audience_id=audience_id,
                        audience_label=audience_label,
                        prior_knowledge=prior_knowledge,
                        deck_text=deck_text,
                        checklist_items=checklist_items,
                    )
                    la = language_accessibility([c.passed for c in res.checklist])
                except Exception:
                    pass

    aa = audience_adaptation({"depth": depth, "pk": pk, "cr": cr, "la": la})

    # Narrative: prerequisite ordering (deterministic)
    prereq_ordering = float("nan")
    try:
        from .narrative import build_claim_slide_map, prerequisite_ordering_score
        cmap = build_claim_slide_map(claim_judgments)  # type: ignore[arg-type]
        prereq_ordering = prerequisite_ordering_score(reference, cmap)
    except Exception:
        pass

    # Narrative flow & visual quality via LLM (if client provided)
    narrative_flow = float("nan")
    visual_quality = float("nan")
    narrative_items = None
    visual_items = None
    # deterministic visual overflow
    visual_overflow = None
    try:
        from .visual import deterministic_visual_checks
        visual_overflow = deterministic_visual_checks(slides if slides is not None else [])
    except Exception:
        pass

    if client is not None:
        # narrative flow judge
        try:
            from .narrative_judge import judge_narrative_flow, narrative_flow_score
            nf_res = judge_narrative_flow(client, deck_text=deck_text, slides=slides)  # type: ignore[arg-type]
            narrative_flow = narrative_flow_score(nf_res)
            narrative_items = [i.model_dump() for i in nf_res.items]
        except Exception:
            pass
        # visual quality judge (pass image paths if available)
        try:
            from .visual import judge_visual_quality, visual_quality_score
            img_paths = []
            if slides is not None:
                for s in slides:
                    p = getattr(s, "image_path", None)
                    if p:
                        img_paths.append(p)
            v_res = judge_visual_quality(client, deck_text=deck_text, slides=slides, image_paths=img_paths or None)  # type: ignore[arg-type]
            visual_quality = visual_quality_score(v_res)
            visual_items = [i.model_dump() for i in v_res.items]
            # Optionally override density_sane with deterministic if LLM missing
            if visual_overflow and not visual_overflow["density_sane"]:
                # if deterministic flags density, but LLM passed it, we keep LLM score but note overflow
                pass
        except Exception:
            pass
        # Fallback: if visual_quality still NaN but deterministic density available, use it partially
        # (keep NaN for no client case above; here we have client but VLM failed, use deterministic)
        if visual_quality != visual_quality:  # NaN check
            if visual_overflow is not None:
                # simple fallback: pass if no overflow
                visual_quality = 1.0 if visual_overflow.get("density_sane") else 0.5

    return {
        "iwcc": iwcc,
        "essential_recall": essential_recall,
        "unweighted_required_coverage": unweighted,
        "eg": eg,
        "sf": sf,
        "critical_error_count": len(critical_errors),
        "critical_error_categories": sorted({a.error_category for a in critical_errors if a.error_category}),
        "depth_fit": depth,
        "pk": pk,
        "cr": cr,
        "la": la,
        "audience_adaptation": aa,
        "budget_compliance": budget,
        "weighted_claim_efficiency": wce,
        "redundancy_ratio": redundancy,
        "information_density": info["density_score"],
        "words_per_slide": info["words_per_slide"],
        "density_score": info["density_score"],
        "target_wps": info["target_wps"],
        "word_count": info["word_count"],
        "actual_slides": actual_slides,
        "max_slides": max_slides,
        "required_claim_count": len(claims),
        "evidence_claim_count": len(ev_claims),
        "assertion_count": len(verdicts),
        "claim_unknown_count": n_unknown_claims,
        "evidence_unknown_count": n_unknown_evidence,
        "assertion_unknown_count": n_unknown_assertions,
        "prerequisite_ordering": prereq_ordering,
        "narrative_flow": narrative_flow,
        "narrative_flow_items": narrative_items,
        "visual_quality": visual_quality,
        "visual_quality_items": visual_items,
        "visual_overflow": visual_overflow,
    }
