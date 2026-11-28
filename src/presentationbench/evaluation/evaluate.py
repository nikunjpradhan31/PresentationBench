"""End-to-end deck evaluation (spec 5.1).

Runs the LLM judges for claim coverage, evidence grounding, and faithfulness,
then aggregates into the deterministic scorecard.
"""

from __future__ import annotations

from typing import Any, Sequence

from ..models import ModelClient
from ..schemas import Reference, SlideRecord
from .aggregate import build_scorecard
from .judges import (
    extract_assertions,
    format_deck,
    judge_claim_coverage,
    judge_evidence,
    verify_assertions,
)


def evaluate_deck(
    reference: Reference,
    slides: Sequence[SlideRecord],
    profile_id: str,
    paper_text: str,
    client: ModelClient,
    *,
    deck_id: str,
    max_slides: int,
) -> dict[str, Any]:
    deck_text = format_deck(slides)
    paper_id = reference.paper_id

    claim_judgments = []
    for claim in reference.claims:
        pr = claim.profiles.get(profile_id)
        if not pr or not pr.required or pr.weight <= 0:
            continue
        claim_judgments.append(
            judge_claim_coverage(
                client,
                paper_id=paper_id,
                deck_id=deck_id,
                profile_id=profile_id,
                claim=claim,
                deck_text=deck_text,
            )
        )

    evidence_judgments = []
    for claim in reference.claims:
        pr = claim.profiles.get(profile_id)
        if not pr or not pr.required or not pr.evidence_required:
            continue
        evidence_judgments.append(
            judge_evidence(
                client,
                paper_id=paper_id,
                deck_id=deck_id,
                claim=claim,
                deck_text=deck_text,
            )
        )

    assertions = extract_assertions(client, deck_id=deck_id, deck_text=deck_text)
    assertion_verifications = verify_assertions(
        client,
        paper_id=paper_id,
        deck_id=deck_id,
        assertions=assertions,
        paper_text=paper_text,
    )

    scorecard = build_scorecard(
        reference,
        profile_id,
        claim_judgments=claim_judgments,
        evidence_judgments=evidence_judgments,
        assertion_verifications=assertion_verifications,
        actual_slides=len(slides),
        max_slides=max_slides,
    )

    return {
        "paper_id": paper_id,
        "deck_id": deck_id,
        "profile_id": profile_id,
        "scorecard": scorecard,
        "claim_judgments": [j.model_dump(mode="json") for j in claim_judgments],
        "evidence_judgments": [e.model_dump(mode="json") for e in evidence_judgments],
        "assertion_verifications": [a.model_dump(mode="json") for a in assertion_verifications],
    }
