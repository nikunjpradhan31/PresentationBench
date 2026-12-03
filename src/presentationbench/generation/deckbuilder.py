"""Minimal local slide generator (PPTAgent fallback).

Why this exists: PPTAgent v0.2.0 requires an isolated Python 3.11 env with
numpy<2.0 (no cp313 wheel), the MinerU extraction service, and a full vision
pipeline; these could not be stood up in this environment. This module builds a
clean PPTX from the parsed paper text using the LLM (title/content slides) and
rasters it to PDF via headless LibreOffice. The result is a legitimate generated
deck for benchmarking, clearly labelled as NOT a PPTAgent output.
"""

from __future__ import annotations

import json
import re
import subprocess
import textwrap
from pathlib import Path
from typing import Any

from pydantic import BaseModel, Field

from ..models import ModelClient

PROMPT_VERSION = "outline-0.1.0"

OUTLINE_SYSTEM = (
    "You are a scientific presenter. Create a single, faithful slide-deck outline "
    "for the paper below, for a specific audience. Every slide must carry the paper's "
    "actual claims and numbers; do not invent results. Keep bullets tight and visual. "
    "Return ONLY a JSON object; no Markdown fences."
)

OUTLINE_PROMPT = """\
Paper (text extracted page by page):
{paper_text}

Audience profile: {profile_desc}
Target: {num_slides} slides total (first is a title slide, last is a short summary).

Return JSON with this shape:
{{
  "title_slide": {{"title": "<paper title>", "subtitle": "<one-line summary incl. venue/year if known>", "bullets": []}},
  "slides": [
    {{"title": "...", "bullets": ["...", "..."]}},
    ...
  ]
}}

Rules:
- 8-12 content slides max.
- Bullets are short, specific, and include key quantitative results where applicable.
- Include a Conclusion slide as the last content slide.
"""


class Slide(BaseModel):
    model_config = {"extra": "ignore"}
    title: str
    bullets: list[str] = Field(default_factory=list)


class TitleSlide(BaseModel):
    model_config = {"extra": "ignore"}
    title: str
    subtitle: str = ""
    bullets: list[str] = Field(default_factory=list)


class Outline(BaseModel):
    model_config = {"extra": "ignore"}
    title_slide: TitleSlide
    slides: list[Slide]


def _paper_text(path: str | Path, max_chars: int = 90_000) -> str:
    import json as _json

    data = _json.loads(Path(path).read_text())
    out, total = [], 0
    for i, page in enumerate(data.get("pages", []), start=1):
        pg = f"PAGE {i}:\n{page}\n"
        if total + len(pg) > max_chars:
            pg = pg[: max(0, max_chars - total)]
            out.append(pg)
            break
        out.append(pg)
        total += len(pg)
    return "".join(out)


def generate_outline(
    paper_text: str,
    profile_description: str,
    num_slides: int,
    client: ModelClient,
) -> Outline:
    prompt = OUTLINE_PROMPT.replace("{paper_text}", paper_text).replace(
        "{profile_desc}", profile_description
    ).replace("{num_slides}", str(num_slides))
    return client.complete_json(
        [
            {"role": "system", "content": OUTLINE_SYSTEM},
            {"role": "user", "content": prompt},
        ],
        Outline,
        max_tokens=8000,
    )


def _wrap(text: str, width: int = 95) -> str:
    return "\n".join(textwrap.wrap(text, width))


def render_pptx(outline: Outline, out_pptx: Path) -> None:
    from pptx import Presentation
    from pptx.dml.color import RGBColor
    from pptx.util import Inches, Pt

    ACCENT = RGBColor(0x1F, 0x4E, 0x79)  # dark blue
    TEXT = RGBColor(0x20, 0x20, 0x20)

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # --- title slide ---
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    slide.shapes.title.text_frame.text = outline.title_slide.title
    for p in slide.shapes.title.text_frame.paragraphs:
        p.font.size = Pt(28)
        p.font.bold = True
        p.font.color.rgb = ACCENT
    if len(slide.placeholders) >= 2:
        ph = slide.placeholders[1]
        ph.text = outline.title_slide.subtitle or ""
        for p in ph.text_frame.paragraphs:
            p.font.size = Pt(16)
            p.font.color.rgb = TEXT

    # --- content slides ---
    for sd in outline.slides:
        slide = prs.slides.add_slide(prs.slide_layouts[1])
        tf = slide.shapes.title.text_frame
        tf.text = sd.title
        for p in tf.paragraphs:
            p.font.size = Pt(24)
            p.font.bold = True
            p.font.color.rgb = ACCENT

        body = slide.placeholders[1].text_frame
        body.clear()
        for i, bullet in enumerate(sd.bullets):
            para = body.paragraphs[0] if i == 0 else body.add_paragraph()
            para.text = _wrap(bullet, 100)
            para.font.size = Pt(16)
            para.font.color.rgb = TEXT
            para.space_after = Pt(6)

    out_pptx.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(out_pptx))


def pptx_to_pdf(pptx_path: Path, out_dir: Path) -> Path:
    subprocess.run(
        [
            "soffice", "--headless", "--convert-to", "pdf",
            str(pptx_path), "--outdir", str(out_dir),
        ],
        check=True,
        capture_output=True,
        timeout=180,
    )
    pdf = out_dir / (pptx_path.stem + ".pdf")
    return pdf


def generate_deck(paper_parsed_json: str | Path, profile_description: str,
                  num_slides: int, out_dir: str | Path, tag: str,
                  client: ModelClient) -> dict[str, Any]:
    text = _paper_text(paper_parsed_json)
    outline = generate_outline(text, profile_description, num_slides, client)

    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    pptx_path = out_dir / f"{tag}.pptx"
    render_pptx(outline, pptx_path)
    pdf_path = pptx_to_pdf(pptx_path, out_dir)

    return {"outline": outline.model_dump(), "pptx": str(pptx_path), "pdf": str(pdf_path)}
