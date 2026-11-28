"""End-to-end pipeline orchestration (spec 5).

Generation and evaluation are kept isolated. Parsing normalizes source papers
and decks to canonical PDFs and visible slide content.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .config import PROJECT_ROOT
from .datasets.manifest import load_manifest
from .parsing.deck import parse_deck_pdf
from .parsing.paper import parse_paper
from .parsing.transcribe import transcribe_deck


def _paper_to_dict(parsed: Any) -> dict[str, Any]:
    return {
        "paper_id": parsed.paper_id,
        "pdf_path": str(parsed.pdf_path),
        "page_count": parsed.page_count,
        "text_blocks": [b.model_dump() for b in parsed.text_blocks],
        "pages": parsed.pages,
        "metadata": parsed.metadata,
    }


def run_parse(
    manifest_path: str | Path,
    *,
    parsed_root: str | Path | None = None,
    transcribe: bool = False,
    client: Any | None = None,
) -> dict[str, Any]:
    """Normalize all papers and decks in the manifest to parsed records."""
    manifest_path = Path(manifest_path)
    parsed_root = Path(parsed_root) if parsed_root else PROJECT_ROOT / "data" / "parsed"
    assets_root = PROJECT_ROOT / "data" / "assets"

    records = load_manifest(manifest_path)
    summary: dict[str, Any] = {"papers": [], "decks": []}

    for paper in records:
        if paper.source_pdf and Path(paper.source_pdf).exists():
            parsed = parse_paper(paper.paper_id, paper.source_pdf)
            out = parsed_root / "papers" / f"{paper.paper_id}.json"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(json.dumps(_paper_to_dict(parsed), indent=2))
            summary["papers"].append(
                {"paper_id": paper.paper_id, "page_count": parsed.page_count,
                 "text_blocks": len(parsed.text_blocks)}
            )

        for deck in paper.decks:
            if deck.format == "html" and deck.generator == "DeckBench":
                from .datasets.deckbench import parse_deckbench_html

                archive = PROJECT_ROOT / "data" / "raw" / "deck_list_all.zip"
                if not archive.exists():
                    summary["decks"].append({"deck_id": deck.deck_id, "error": "archive missing"})
                    continue
                slides = parse_deckbench_html(archive, paper.paper_id, deck.deck_id)
            elif deck.pdf_path and Path(deck.pdf_path).exists():
                img_dir = assets_root / deck.deck_id
                slides = parse_deck_pdf(deck.deck_id, deck.pdf_path, image_dir=img_dir)
                if transcribe and client is not None:
                    transcribe_deck(slides, client)
            else:
                continue

            out = parsed_root / "decks" / f"{deck.deck_id}.json"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(json.dumps([s.model_dump() for s in slides], indent=2))
            summary["decks"].append(
                {"deck_id": deck.deck_id, "slides": len(slides),
                 "statuses": sorted({s.render_status.value for s in slides})}
            )

    return summary
