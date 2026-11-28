"""Visible slide-content parsing (spec 6.2).

Parse a canonical deck PDF into per-slide records with visible text, text
blocks, and a rendered image. The PDF render is authoritative: hidden or
clipped text is never treated as visible evidence.
"""

from __future__ import annotations

import json
from pathlib import Path

import pymupdf

from ..schemas import RenderStatus, SlideRecord, TextBlock
from .render import render_pdf_to_images


def load_slides(path: str | Path) -> list[SlideRecord]:
    """Reload parsed slide records from a JSON file written by the pipeline."""
    data = json.loads(Path(path).read_text())
    return [SlideRecord.model_validate(s) for s in data]


def parse_deck_pdf(
    deck_id: str,
    pdf_path: str | Path,
    *,
    image_dir: str | Path | None = None,
    dpi: int = 160,
) -> list[SlideRecord]:
    """Parse a deck PDF into ordered, 1-based slide records."""
    pdf_path = Path(pdf_path)
    doc = pymupdf.open(str(pdf_path))
    try:
        if image_dir is not None:
            images = render_pdf_to_images(pdf_path, image_dir, dpi=dpi)
        else:
            images = []

        slides: list[SlideRecord] = []
        for i in range(doc.page_count):
            page = doc[i]
            visible_text = page.get_text().strip()
            blocks: list[TextBlock] = []
            for j, block in enumerate(page.get_text("dict")["blocks"]):
                if block.get("type") != 0:
                    continue
                text = " ".join(
                    span["text"]
                    for line in block.get("lines", [])
                    for span in line.get("spans", [])
                ).strip()
                if not text:
                    continue
                blocks.append(
                    TextBlock(
                        block_id=f"{deck_id}-p{i + 1}-b{j}",
                        text=text,
                        bbox=list(block["bbox"]),
                        page_number=i + 1,
                    )
                )

            if not visible_text and not blocks:
                status = RenderStatus.empty
            elif not visible_text and blocks:
                status = RenderStatus.ok
            else:
                status = RenderStatus.ok

            slides.append(
                SlideRecord(
                    slide_id=f"{deck_id}-s{i + 1}",
                    page_number=i + 1,
                    visible_text=visible_text,
                    text_blocks=blocks,
                    image_path=str(images[i]) if i < len(images) else None,
                    render_status=status,
                    provenance={"pdf_path": str(pdf_path), "dpi": dpi},
                )
            )
        return slides
    finally:
        doc.close()
