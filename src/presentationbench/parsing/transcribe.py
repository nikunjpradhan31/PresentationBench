"""Raster-slide transcription (spec 6.2).

For decks whose PDF has no text layer (e.g. DECKBench's rendered-image decks),
transcribe the visible content of each slide with a multimodal model. Always
supply rendered images for judgments involving charts/tables/equations; text
alone is insufficient.
"""

from __future__ import annotations

from pathlib import Path

from ..models import ModelClient

TRANSCRIBE_PROMPT = (
    "Transcribe the visible text content of this slide. List all visible headings, "
    "bullet points, and numbers in order. Preserve exact numbers, units, and "
    "terminology. Include a brief bracketed note like [figure: ...] or [table: ...] "
    "for any chart, diagram, table, or equation you see. Do not interpret or "
    "summarize. If nothing is legible, reply with exactly: (empty)"
)


def transcribe_slide(
    image_path: str | Path,
    client: ModelClient,
    *,
    model: str | None = None,
) -> str:
    msg = client.image_message(TRANSCRIBE_PROMPT, [str(image_path)])
    return client.complete_text([msg], model=model, max_tokens=2000).strip()


def transcribe_deck(
    slides: list,  # list[SlideRecord]
    client: ModelClient,
    *,
    model: str | None = None,
) -> None:
    """Populate visible_text for raster-only (empty) slides in place."""
    for slide in slides:
        if slide.visible_text or not slide.image_path:
            continue
        try:
            text = transcribe_slide(slide.image_path, client, model=model)
            slide.visible_text = text if text != "(empty)" else ""
            slide.provenance["transcribed"] = True
        except Exception as e:  # noqa: BLE001 - log and leave empty
            slide.provenance["transcription_error"] = str(e)
