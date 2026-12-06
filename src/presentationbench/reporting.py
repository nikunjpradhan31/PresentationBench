"""Report generation (spec 13).

Writes report.json (full item-level records + scorecard) and a human-readable
report.md. No overall single score by default.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def _fmt(v: float) -> str:
    if v != v:  # NaN
        return "n/a"
    return f"{v:.3f}"


def write_report(result: dict[str, Any], out_dir: str | Path) -> Path:
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    deck_id = result["deck_id"]
    profile_id = result.get("profile_id", "")

    # Store per-profile to avoid overwriting across profiles
    if profile_id:
        json_path = out_dir / profile_id / f"{deck_id}.report.json"
        json_path.parent.mkdir(parents=True, exist_ok=True)
        md_path = out_dir / profile_id / f"{deck_id}.report.md"
    else:
        json_path = out_dir / f"{deck_id}.report.json"
        md_path = out_dir / f"{deck_id}.report.md"

    json_path.write_text(json.dumps(result, indent=2))
    md_path.write_text(_render_markdown(result))

    # Also write a flat symlink/copy for latest (optional, skip)
    return json_path


def _render_markdown(result: dict[str, Any]) -> str:
    sc = result["scorecard"]
    prov = result.get("provenance", {})
    lines = [
        f"# Evaluation Report — {result['deck_id']}",
        "",
        f"- paper_id: {result['paper_id']}",
        f"- profile_id: {result['profile_id']}",
    ]
    if prov:
        lines.append(f"- git_sha: {prov.get('git_sha', 'unknown')} | timestamp: {prov.get('timestamp', '')}")
        lines.append(f"- model: {prov.get('primary_model', 'n/a')} | reference_hash: {(prov.get('reference_content_hash') or '')[:12]}")
        lines.append(f"- reference_status: {prov.get('reference_review_status', 'n/a')} | reviewer: {(prov.get('reference_reviewer') or {}).get('reviewer_id', 'n/a')}")
    lines += [
        "",
        "## Scientific scorecard",
        "",
        "| Metric | Value |",
        "|---|---|",
        f"| IWCC (importance-weighted claim coverage) | {_fmt(sc['iwcc'])} |",
        f"| Essential claim recall | {_fmt(sc['essential_recall'])} |",
        f"| Unweighted required coverage | {_fmt(sc['unweighted_required_coverage'])} |",
        f"| EG (evidence grounding, gated) | {_fmt(sc['eg'])} |",
        f"| SF (scientific faithfulness) | {_fmt(sc['sf'])} |",
        f"| Critical errors | {sc['critical_error_count']} |",
        f"| Depth fit | {_fmt(sc['depth_fit'])} |",
        f"| PK (prerequisite coverage) | {_fmt(sc.get('pk', float('nan')))} |",
        f"| CR (content relevance) | {_fmt(sc.get('cr', float('nan')))} |",
        f"| LA (language accessibility) | {_fmt(sc.get('la', float('nan')))} |",
        f"| Audience adaptation | {_fmt(sc['audience_adaptation'])} |",
        f"| Budget compliance | {_fmt(sc['budget_compliance'])} |",
        f"| Weighted claim efficiency (w/slide) | {_fmt(sc.get('weighted_claim_efficiency', float('nan')))} |",
        f"| Redundancy ratio (5-gram overlap) | {_fmt(sc.get('redundancy_ratio', float('nan')))} |",
        f"| Information density | {_fmt(sc.get('information_density', sc.get('density_score', float('nan'))))} |",
        f"| Words / slide | {_fmt(sc.get('words_per_slide', float('nan')))} |",
        f"| Prerequisite ordering | {_fmt(sc.get('prerequisite_ordering', float('nan')))} |",
        f"| Narrative flow | {_fmt(sc.get('narrative_flow', float('nan')))} |",
        f"| Visual quality | {_fmt(sc.get('visual_quality', float('nan')))} |",
        f"| CA (comprehension answerability) | {_fmt(sc.get('ca', float('nan')))} |",
        f"| CA delta (deck - prior) | {_fmt(sc.get('ca_delta', float('nan')))} |",
        "",
        f"- required claims: {sc['required_claim_count']} | evidence claims: {sc['evidence_claim_count']} "
        f"| assertions: {sc['assertion_count']}",
        f"- slides: {sc['actual_slides']} (max {sc['max_slides']})",
        f"- target w/s: {sc.get('target_wps', 'n/a')} | word_count: {sc.get('word_count', 'n/a')}",
        "",
        "## Claim diagnostics",
        "",
    ]
    for j in result["claim_judgments"]:
        lines.append(
            f"- {j['claim_id']}: verdict={j['verdict']} score={j['coverage_score']} "
            f"depth={j['observed_depth']} slides={j['slide_ids']} critical={j['critical_error']}"
        )
        if j["missing_elements"]:
            lines.append(f"  - missing: {', '.join(j['missing_elements'])}")

    lines += ["", "## Evidence diagnostics", ""]
    for e in result["evidence_judgments"]:
        lines.append(
            f"- {e['claim_id']}: P={e['presence']} R={e['relevance']} A={e['accuracy']} "
            f"I={e['interpretation']} -> e={e['evidence_score']:.2f} slides={e['slide_ids']}"
        )

    lines += ["", "## Faithfulness diagnostics", ""]
    for a in result["assertion_verifications"]:
        mark = "CRITICAL" if a["critical_error"] else a["verdict"]
        lines.append(f"- [{mark}] {a['assertion'][:120]}")
        if a["error_category"]:
            lines.append(f"  - category: {a['error_category']}")

    # CA section if present
    qa_recs = result.get("qa_records", [])
    if qa_recs:
        lines += ["", "## Comprehension QA", ""]
        for r in qa_recs[:12]:
            lines.append(f"- [{r.get('condition','')}] {r.get('question_id','')}: grade={r.get('grade','')} grounded={r.get('slide_grounded','')}")

    lines.append("")
    return "\n".join(lines)
