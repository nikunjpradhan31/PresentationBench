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

    json_path = out_dir / f"{deck_id}.report.json"
    json_path.write_text(json.dumps(result, indent=2))

    md_path = out_dir / f"{deck_id}.report.md"
    md_path.write_text(_render_markdown(result))

    return json_path


def _render_markdown(result: dict[str, Any]) -> str:
    sc = result["scorecard"]
    lines = [
        f"# Evaluation Report — {result['deck_id']}",
        "",
        f"- paper_id: {result['paper_id']}",
        f"- profile_id: {result['profile_id']}",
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
        f"| Audience adaptation (provisional) | {_fmt(sc['audience_adaptation'])} |",
        f"| Budget compliance | {_fmt(sc['budget_compliance'])} |",
        "",
        f"- required claims: {sc['required_claim_count']} | evidence claims: {sc['evidence_claim_count']} "
        f"| assertions: {sc['assertion_count']}",
        f"- slides: {sc['actual_slides']} (max {sc['max_slides']})",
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

    lines.append("")
    return "\n".join(lines)
