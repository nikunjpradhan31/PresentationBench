"""Visual quality: deterministic checks + VLM rubric judge."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Sequence

from pydantic import BaseModel, Field

from ..models import ModelClient
from ..schemas import SlideRecord
from .judges import format_deck

# ~10 item checklist
DEFAULT_VISUAL_ITEMS = [
    "font_size_legible",
    "contrast",
    "no_overflow_clipping",
    "alignment",
    "consistent_template",
    "figure_legibility",
    "label_completeness",
    "density_sane",
    "color_consistency",
    "whitespace_balance",
]

SYSTEM_VISUAL = (
    "You are a strict presentation visual-quality evaluator. Judge visual design "
    "from slide text and images (if provided). Be practical: flag only clear issues."
)

VISUAL_PROMPT = """\
Checklist items to judge (each pass = true if adequately present):
{items_json}

Definitions:
- font_size_legible: body text appears legible (not tiny), headings distinct.
- contrast: text/background contrast is sufficient, no washed-out text.
- no_overflow_clipping: no visible truncation, overflow, or clipped content.
- alignment: elements appear aligned on a grid, not haphazard.
- consistent_template: colors, fonts, headers/footers are consistent across slides.
- figure_legibility: figures/tables are readable, not blurry or pixelated.
- label_completeness: axes, legends, captions, and labels are present where needed.
- density_sane: slides are not overcrowded; reasonable amount of content per slide.
- color_consistency: color palette is coherent, not jarring or random.
- whitespace_balance: adequate whitespace/margins, not cramped.

Return JSON {{"items": [...]}} where each entry has item (string matching input), passed (bool), rationale (string).

DECK CONTENT:
{deck_text}
"""

# Deterministic overflow: words per slide
DENSITY_WORD_THRESHOLD = 250


def deterministic_visual_checks(
    slides: Sequence[SlideRecord | str],
    word_threshold: int = DENSITY_WORD_THRESHOLD,
) -> dict:
    """Deterministic text-length overflow detection."""
    texts: list[str] = []
    for s in slides:
        if isinstance(s, str):
            texts.append(s)
        else:
            texts.append(getattr(s, "visible_text", "") or "")
    per_slide_words = [len(t.split()) for t in texts]
    overflow_flags = [w > word_threshold for w in per_slide_words]
    overflow_count = sum(overflow_flags)
    total = len(texts) if texts else 0
    overflow_ratio = overflow_count / total if total else 0.0
    # density sane passes if no overflow slide
    density_sane = overflow_count == 0
    return {
        "per_slide_words": per_slide_words,
        "overflow_flags": overflow_flags,
        "overflow_count": overflow_count,
        "overflow_ratio": overflow_ratio,
        "density_sane": density_sane,
        "word_threshold": word_threshold,
    }


class VisualItemLLM(BaseModel):
    model_config = {"extra": "forbid"}
    item: str
    passed: bool
    rationale: str = ""


class VisualQualityLLM(BaseModel):
    model_config = {"extra": "forbid"}
    items: list[VisualItemLLM]


def judge_visual_quality(
    client: ModelClient,
    deck_text: str | None = None,
    slides: Sequence[SlideRecord] | None = None,
    checklist_items: Sequence[str] | None = None,
    image_paths: Sequence[str | Path] | None = None,
) -> VisualQualityLLM:
    items = list(checklist_items) if checklist_items is not None else DEFAULT_VISUAL_ITEMS
    if deck_text is None and slides is not None:
        deck_text = format_deck(slides)  # type: ignore[arg-type]
    deck_text = deck_text or ""
    prompt = VISUAL_PROMPT.format(
        items_json=json.dumps(items, indent=1),
        deck_text=deck_text,
    )
    # If images available, send as VLM message
    if image_paths:
        valid = [str(p) for p in image_paths if p and Path(p).exists()]
        if valid:
            # Use vision helper: single user message with images
            msg = ModelClient.image_message(prompt, valid)
            return client.complete_json(
                [{"role": "system", "content": SYSTEM_VISUAL}, msg],
                VisualQualityLLM,
                max_tokens=8000,
            )
    return client.complete_json(
        [{"role": "system", "content": SYSTEM_VISUAL}, {"role": "user", "content": prompt}],
        VisualQualityLLM,
        max_tokens=8000,
    )


def visual_quality_score(result: VisualQualityLLM) -> float:
    if not result.items:
        return float("nan")
    return sum(1 for i in result.items if i.passed) / len(result.items)
