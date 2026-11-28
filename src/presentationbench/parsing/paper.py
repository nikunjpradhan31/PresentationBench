"""Source paper parsing (spec 6.1).

Extract text blocks, page numbers, bounding boxes and page images from a paper
PDF using PyMuPDF. The original PDF is authoritative; assign stable passage IDs.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pymupdf

from ..schemas import TextBlock


@dataclass
class ParsedPaper:
    paper_id: str
    pdf_path: Path
    page_count: int
    text_blocks: list[TextBlock] = field(default_factory=list)
    pages: list[str] = field(default_factory=list)  # full text per page (1-based)
    metadata: dict[str, Any] = field(default_factory=dict)

    def page_text(self, page_number: int) -> str:
        return self.pages[page_number - 1] if 1 <= page_number <= len(self.pages) else ""


def load_parsed_paper(path: str | Path) -> ParsedPaper:
    """Reload a parsed paper JSON written by parse_paper/pipeline."""
    data = json.loads(Path(path).read_text())
    return ParsedPaper(
        paper_id=data["paper_id"],
        pdf_path=Path(data["pdf_path"]),
        page_count=data["page_count"],
        text_blocks=[TextBlock.model_validate(b) for b in data["text_blocks"]],
        pages=data["pages"],
        metadata=data.get("metadata", {}),
    )


def parse_paper(paper_id: str, pdf_path: str | Path) -> ParsedPaper:
    pdf_path = Path(pdf_path)
    doc = pymupdf.open(str(pdf_path))
    try:
        text_blocks: list[TextBlock] = []
        pages: list[str] = []
        for i in range(doc.page_count):
            page = doc[i]
            pages.append(page.get_text())
            for j, block in enumerate(page.get_text("dict")["blocks"]):
                if block.get("type") != 0:  # text blocks only
                    continue
                text = " ".join(
                    span["text"]
                    for line in block.get("lines", [])
                    for span in line.get("spans", [])
                ).strip()
                if not text:
                    continue
                text_blocks.append(
                    TextBlock(
                        block_id=f"{paper_id}-p{i + 1}-b{j}",
                        text=text,
                        bbox=list(block["bbox"]),
                        page_number=i + 1,
                    )
                )
        metadata = {k: v for k, v in doc.metadata.items() if v}
        return ParsedPaper(
            paper_id=paper_id,
            pdf_path=pdf_path,
            page_count=doc.page_count,
            text_blocks=text_blocks,
            pages=pages,
            metadata=metadata,
        )
    finally:
        doc.close()
