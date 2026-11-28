"""Human review workflow (spec 7.1).

Export a human-readable worksheet for the candidate reference, validate a
reference, and freeze it into a verified gold reference with a content hash.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from ..schemas import Reference, ReviewerMeta, ReviewStatus


def export_review_markdown(reference: Reference, out_path: str | Path) -> None:
    """Write a human-readable review worksheet."""
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        f"# Reference Review Worksheet — {reference.paper_id}",
        "",
        f"- review_status: {reference.review_status.value}",
        f"- source_sha256: {reference.source_sha256}",
        f"- claims: {len(reference.claims)} | evidence: {len(reference.evidence)} "
        f"| questions: {len(reference.questions)}",
        "",
        "## Claims",
        "",
    ]
    for c in reference.claims:
        lines.append(f"### {c.claim_id} — {c.type.value} (importance {c.global_importance})")
        lines.append(f"- canonical: {c.canonical_claim}")
        lines.append(f"- core: {c.core_proposition}")
        if c.qualifications:
            lines.append("- qualifications: " + "; ".join(c.qualifications))
        if c.facts:
            lines.append("- facts:")
            for f in c.facts:
                lines.append(
                    f"  - {f.fact_id}: metric={f.metric} value={f.value} unit={f.unit} "
                    f"baseline={f.baseline} conditions={f.conditions} direction={f.direction}"
                )
        lines.append(f"- evidence: {', '.join(c.source_evidence_ids) or '(none)'}")
        for pid, pr in c.profiles.items():
            lines.append(
                f"  - {pid}: required={pr.required} weight={pr.weight} depth=[{pr.depth_min},{pr.depth_max}] "
                f"evidence_required={pr.evidence_required}"
            )
        lines.append("")

    lines.append("## Evidence")
    lines.append("")
    for e in reference.evidence:
        lines.append(f"- {e.evidence_id}: page {e.page} ({e.source_type.value}) — {_snip(e.excerpt)}")
    lines.append("")

    lines.append("## Questions")
    lines.append("")
    for q in reference.questions:
        lines.append(f"### {q.question_id} — {q.type.value}")
        lines.append(f"- Q: {q.question}")
        lines.append(f"- A: {q.answer_key}")
        if q.required_answer_elements:
            lines.append("- elements: " + "; ".join(q.required_answer_elements))
        lines.append(f"- claims: {', '.join(q.claim_ids) or '(none)'} | profiles: {', '.join(q.profile_ids)}")
        lines.append("")

    out_path.write_text("\n".join(lines))


def validate_reference(reference: Reference) -> list[str]:
    """Re-validate a reference and return a list of issues (empty means valid)."""
    issues: list[str] = []
    try:
        Reference.model_validate(reference.model_dump())
    except Exception as e:  # pydantic ValidationError / ValueError
        issues.append(str(e))
    return issues


def freeze_reference(
    reference: Reference,
    *,
    reviewer_id: str,
    review_date: str,
    out_path: str | Path,
    notes: str = "",
) -> Reference:
    """Validate, mark verified, hash, and persist a gold reference."""
    issues = validate_reference(reference)
    if issues:
        raise ValueError("reference is invalid: " + "; ".join(issues))

    reference.review_status = ReviewStatus.verified
    reference.reviewer = ReviewerMeta(
        reviewer_id=reviewer_id, review_date=review_date, notes=notes
    )
    reference.content_hash = reference.compute_content_hash()

    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(reference.model_dump_json(indent=2))
    return reference


def load_reference(path: str | Path) -> Reference:
    return Reference.model_validate_json(Path(path).read_text())


def _snip(text: str, n: int = 160) -> str:
    import re

    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= n else text[: n - 3] + "..."


def reference_to_dict(reference: Reference) -> dict[str, Any]:
    return json.loads(reference.model_dump_json())
