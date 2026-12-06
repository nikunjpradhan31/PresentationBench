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
    judge_claims_batch,
    judge_evidence_batch,
    verify_assertions_batch,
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

    req_claims = [
        c for c in reference.claims
        if (pr := c.profiles.get(profile_id)) and pr.required and pr.weight > 0
    ]
    claim_judgments = judge_claims_batch(
        client,
        paper_id=paper_id,
        deck_id=deck_id,
        profile_id=profile_id,
        claims=req_claims,
        deck_text=deck_text,
    )

    ev_claims = [
        c for c in req_claims
        if c.profiles[profile_id].evidence_required
    ]
    evidence_judgments = judge_evidence_batch(
        client,
        paper_id=paper_id,
        deck_id=deck_id,
        claims=ev_claims,
        deck_text=deck_text,
    )

    assertions = extract_assertions(client, deck_id=deck_id, deck_text=deck_text)
    assertion_verifications = verify_assertions_batch(
        client,
        paper_id=paper_id,
        deck_id=deck_id,
        assertions=assertions,
        paper_text=paper_text,
    )

    # Resolve profile spec for AA judges (optional)
    profile_spec = None
    required_prerequisites: list[str] | None = None
    try:
        from ..config import get_profile

        _prof = get_profile(profile_id)
        # Wrap dict as object with attributes for aggregate.py compatibility
        class _P:  # simple namespace
            pass
        profile_spec = _P()
        for k, v in _prof.items():
            setattr(profile_spec, k, v)
        required_prerequisites = list(getattr(profile_spec, "required_prerequisites", []) or [])
    except Exception:
        pass

    scorecard = build_scorecard(
        reference,
        profile_id,
        claim_judgments=claim_judgments,
        evidence_judgments=evidence_judgments,
        assertion_verifications=assertion_verifications,
        actual_slides=len(slides),
        max_slides=max_slides,
        client=client,
        deck_text=deck_text,
        paper_text=paper_text,
        slides=slides,
        profile_spec=profile_spec,
        required_prerequisites=required_prerequisites,
    )

    # Comprehension QA
    try:
        from .qa import run_comprehension_qa

        qa_result = run_comprehension_qa(
            reference, slides, paper_text, deck_text, client, paper_id, deck_id
        )
    except Exception:
        qa_result = {
            "qa_records": [],
            "ca": float("nan"),
            "ca_deck": float("nan"),
            "ca_paper": float("nan"),
            "ca_question_only": float("nan"),
            "ca_delta": float("nan"),
            "ca_scores": {},
        }

    # merge QA metrics into scorecard
    scorecard["ca"] = qa_result.get("ca", float("nan"))
    scorecard["ca_deck"] = qa_result.get("ca_deck", float("nan"))
    scorecard["ca_paper"] = qa_result.get("ca_paper", float("nan"))
    scorecard["ca_question_only"] = qa_result.get("ca_question_only", float("nan"))
    scorecard["ca_delta"] = qa_result.get("ca_delta", float("nan"))
    scorecard["qa_records"] = [r.model_dump(mode="json") if hasattr(r, "model_dump") else r for r in qa_result.get("qa_records", [])]

    # Provenance stamp
    import datetime
    import subprocess
    try:
        git_sha = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], text=True, timeout=5).strip()
    except Exception:
        git_sha = "unknown"
    try:
        from ..config import models_config
        _mcfg = models_config()
        model_roles = {k: v.get("model", "") for k, v in _mcfg.get("roles", {}).items()}
    except Exception:
        model_roles = {"verification": getattr(client, "model", "unknown") if client else "unknown"}
    # Prompt versions
    try:
        from ..annotation.reference import PROMPT_VERSION as _ref_pv
    except Exception:
        _ref_pv = "unknown"
    try:
        from ..annotation.verify import PROMPT_VERSION_VERIFY as _ver_pv
    except Exception:
        _ver_pv = "unknown"
    provenance = {
        "git_sha": git_sha,
        "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
        "model_roles": model_roles,
        "primary_model": getattr(client, "model", "unknown") if client else "unknown",
        "prompt_versions": {"reference_extraction": _ref_pv, "verification": _ver_pv},
        "reference_content_hash": reference.content_hash,
        "reference_reviewer": reference.reviewer.model_dump(mode="json") if reference.reviewer else None,
        "reference_review_status": reference.review_status.value if reference.review_status else "unknown",
        "deck_id": deck_id,
        "profile_id": profile_id,
    }

    return {
        "paper_id": paper_id,
        "deck_id": deck_id,
        "profile_id": profile_id,
        "scorecard": scorecard,
        "claim_judgments": [j.model_dump(mode="json") for j in claim_judgments],
        "evidence_judgments": [e.model_dump(mode="json") for e in evidence_judgments],
        "assertion_verifications": [a.model_dump(mode="json") for a in assertion_verifications],
        "qa_records": [r.model_dump(mode="json") if hasattr(r, "model_dump") else r for r in qa_result.get("qa_records", [])],
        "provenance": provenance,
    }
