"""PDF rendering utilities (spec 6.2).

Render PDF pages to images at a consistent DPI for visual inspection. Rendered
images are the authoritative visual evidence for judgments involving charts,
tables, equations, readability, or layout.
"""

from __future__ import annotations

from pathlib import Path

import pymupdf


def render_pdf_to_images(
    pdf_path: str | Path,
    out_dir: str | Path,
    *,
    dpi: int = 160,
    page_range: tuple[int, int] | None = None,
) -> list[Path]:
    """Render each page of a PDF to a PNG file, returning image paths (1-based)."""
    pdf_path = Path(pdf_path)
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    doc = pymupdf.open(str(pdf_path))
    try:
        start = (page_range[0] if page_range else 1) - 1
        end = (page_range[1] if page_range else doc.page_count) - 1
        images: list[Path] = []
        for i in range(start, end + 1):
            page = doc[i]
            pix = page.get_pixmap(dpi=dpi)
            out = out_dir / f"page_{i + 1:04d}.png"
            pix.save(str(out))
            images.append(out)
        return images
    finally:
        doc.close()
