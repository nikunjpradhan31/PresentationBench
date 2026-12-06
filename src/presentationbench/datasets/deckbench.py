"""DECKBench archive adapter (spec 3.1).

The DECKBench bulk archive (deck_list_all.zip) contains generated HTML decks
stored as ordered rendered slide images (``images/slide-N_imgM.*``) plus an
``extracted.md`` (the source paper's extracted markdown). It does NOT contain
native slide PDFs/PPTX. We convert ordered slide images directly to a canonical
PDF (one image per page), preferring the released render over re-rendering HTML.
"""

from __future__ import annotations

import io
import re
import zipfile
from pathlib import Path
from typing import Any, Iterable

import pymupdf
from PIL import Image
from lxml import html as lxml_html

_SLIDE_RE = re.compile(r"images/slide-(\d+)_img(\d+)\.(png|jpe?g)", re.IGNORECASE)


def list_deck_slide_images(zip_path: str | Path, paper_id: str) -> list[str]:
    """Return slide image archive names for a deck, ordered by slide index."""
    with zipfile.ZipFile(zip_path) as z:
        entries = [
            n for n in z.namelist()
            if n.startswith(f"deck_list_all/{paper_id}/") and _SLIDE_RE.search(n)
        ]
    # choose the largest-area image per slide index
    by_slide: dict[int, list[tuple[str, int]]] = {}
    for n in entries:
        m = _SLIDE_RE.search(n)
        slide_idx = int(m.group(1))
        by_slide.setdefault(slide_idx, []).append((n, slide_idx))

    ordered: list[str] = []
    for slide_idx in sorted(by_slide):
        candidates = by_slide[slide_idx]
        # prefer the primary image (img0); keep it simple and deterministic
        candidates_sorted = sorted(candidates, key=lambda x: (_SLIDE_RE.search(x[0]).group(2)))
        ordered.append(candidates_sorted[0][0])
    return ordered


def extract_html_slides(zip_path: str | Path, paper_id: str) -> list[dict[str, Any]]:
    """Extract per-slide visible content (text + figure references) from the HTML.

    The DECKBench archive stores generated decks as Reveal.js HTML
    (``slide_{paper_id}.html``). The visible slide text lives in ``<section>``
    elements; the ``images/slide-N_img*`` files are rendered background/template
    and figure assets, not complete slides.
    """
    with zipfile.ZipFile(zip_path) as z:
        html_path = f"deck_list_all/{paper_id}/slide_{paper_id}.html"
        raw = z.read(html_path).decode("utf-8", "replace")

    tree = lxml_html.fromstring(raw)
    slides: list[dict[str, Any]] = []
    sections = tree.xpath("//section")
    if not sections:
        sections = tree.xpath("//*[contains(@class,'slide')]")
    for i, section in enumerate(sections):
        # collect ordered text fragments (headings, list items, paragraphs)
        fragments: list[str] = []
        for el in section.iter():
            tag = el.tag.lower() if isinstance(el.tag, str) else ""
            if tag in ("h1", "h2", "h3", "h4"):
                t = (el.text_content() or "").strip()
                if t:
                    fragments.append(t)
            elif tag == "li":
                t = (el.text_content() or "").strip()
                if t:
                    fragments.append(f"- {t}")
        # paragraphs not already captured via headings/lists
        for el in section.xpath(".//p"):
            t = (el.text_content() or "").strip()
            if t and t not in fragments:
                fragments.append(t)

        images = [
            img.get("src")
            for img in section.xpath(".//img")
            if img.get("src") and not img.get("src", "").startswith("data:")
        ]
        background = section.get("data-background")

        slides.append(
            {
                "slide_index": i,
                "visible_text": "\n".join(fragments).strip(),
                "images": images,
                "background": background,
            }
        )
    return slides


def parse_deckbench_html(
    zip_path: str | Path, paper_id: str, deck_id: str
) -> list:
    """Build SlideRecords from a DECKBench HTML deck (visible text + figures)."""
    from ..schemas import RenderStatus, SlideRecord

    slides = extract_html_slides(zip_path, paper_id)
    records: list[SlideRecord] = []
    for s in slides:
        records.append(
            SlideRecord(
                slide_id=f"{deck_id}-s{s['slide_index'] + 1}",
                page_number=s["slide_index"] + 1,
                visible_text=s["visible_text"],
                render_status=RenderStatus.ok if s["visible_text"] else RenderStatus.empty,
                extracted_figures_or_tables=s["images"],
                provenance={
                    "source": "deckbench_html",
                    "paper_id": paper_id,
                    "background": s["background"],
                },
            )
        )
    return records


def extract_slide_images_to_assets(
    zip_path: str | Path,
    paper_id: str,
    out_dir: str | Path = "data/assets",
    *,
    image_names: Iterable[str] | None = None,
) -> list[Path]:
    """Extract slide images from zip to data/assets/{paper_id}/ for VLM judges."""
    names = list(image_names) if image_names is not None else list_deck_slide_images(zip_path, paper_id)
    out_dir = Path(out_dir) / paper_id
    out_dir.mkdir(parents=True, exist_ok=True)
    out_paths: list[Path] = []
    with zipfile.ZipFile(zip_path) as z:
        for idx, name in enumerate(names, start=1):
            ext = Path(name).suffix or ".png"
            out_path = out_dir / f"slide_{idx:02d}{ext}"
            out_path.write_bytes(z.read(name))
            out_paths.append(out_path)
    return out_paths


def parse_deckbench_html_with_images(
    zip_path: str | Path,
    paper_id: str,
    deck_id: str,
    assets_dir: str | Path = "data/assets",
) -> list:
    """Like parse_deckbench_html but attaches image_path from extracted assets."""
    records = parse_deckbench_html(zip_path, paper_id, deck_id)
    # Ensure images extracted
    try:
        img_paths = extract_slide_images_to_assets(zip_path, paper_id, out_dir=assets_dir)
    except Exception:
        img_paths = []
    for rec, p in zip(records, img_paths):
        rec.image_path = str(p)
    return records


def extract_deck_to_pdf(
    zip_path: str | Path,
    paper_id: str,
    out_pdf_path: str | Path,
    *,
    image_names: Iterable[str] | None = None,
) -> Path:
    """Build a canonical PDF from a deck's ordered slide images."""
    names = list(image_names) if image_names is not None else list_deck_slide_images(zip_path, paper_id)
    out_pdf_path = Path(out_pdf_path)
    out_pdf_path.parent.mkdir(parents=True, exist_ok=True)

    doc = pymupdf.open()
    try:
        with zipfile.ZipFile(zip_path) as z:
            for name in names:
                data = z.read(name)
                img = Image.open(io.BytesIO(data)).convert("RGB")
                w, h = img.size
                # page sized to the image aspect ratio at 72 dpi
                page = doc.new_page(width=w * 72 / 160, height=h * 72 / 160)
                img_bytes = io.BytesIO()
                img.save(img_bytes, format="PNG")
                page.insert_image(
                    pymupdf.Rect(0, 0, page.rect.width, page.rect.height),
                    stream=img_bytes.getvalue(),
                )
        doc.save(str(out_pdf_path))
    finally:
        doc.close()
    return out_pdf_path
