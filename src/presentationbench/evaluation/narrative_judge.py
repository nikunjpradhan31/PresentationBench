"""LLM narrative-flow judge: binary checklist rubric."""

from __future__ import annotations

import json
from typing import Sequence

from pydantic import BaseModel, Field

from ..models import ModelClient
from ..schemas import SlideRecord
from .judges import format_deck

DEFAULT_NARRATIVE_ITEMS = [
    "agenda_roadmap",
    "logical_arc_problem_method_results_limitations",
    "transitions",
    "consistent_framing",
    "signposting",
]

SYSTEM_NARRATIVE = (
    "You are a strict presentation narrative-flow evaluator. Judge whether the slide deck "
    "has coherent narrative structure. Be skeptical; do not credit vague mentions."
)

NARRATIVE_PROMPT = """\
Checklist items to judge (each pass = true if adequately present):
{items_json}

Definitions:
- agenda_roadmap: deck has an agenda/outline/roadmap slide near the start.
- logical_arc_problem_method_results_limitations: content follows a logical arc from problem/motivation through method/approach to results/findings and acknowledges limitations/future work where appropriate.
- transitions: slides have transitional cues that connect sections (titles, bridging sentences, visual continuity).
- consistent_framing: terminology, narrative voice, and framing are consistent throughout.
- signposting: section headers or progress indicators help orient the viewer.

Return JSON {{"items": [...]}} where each entry has item (string matching input), passed (bool), rationale (string).

DECK CONTENT:
{deck_text}
"""


class NarrativeItemLLM(BaseModel):
    model_config = {"extra": "forbid"}
    item: str
    passed: bool
    rationale: str = ""


class NarrativeFlowLLM(BaseModel):
    model_config = {"extra": "forbid"}
    items: list[NarrativeItemLLM]


def judge_narrative_flow(
    client: ModelClient,
    deck_text: str | None = None,
    slides: Sequence[SlideRecord] | None = None,
    checklist_items: Sequence[str] | None = None,
) -> NarrativeFlowLLM:
    items = list(checklist_items) if checklist_items is not None else DEFAULT_NARRATIVE_ITEMS
    if deck_text is None and slides is not None:
        deck_text = format_deck(slides)  # type: ignore[arg-type]
    deck_text = deck_text or ""
    prompt = NARRATIVE_PROMPT.format(
        items_json=json.dumps(items, indent=1),
        deck_text=deck_text,
    )
    return client.complete_json(
        [{"role": "system", "content": SYSTEM_NARRATIVE}, {"role": "user", "content": prompt}],
        NarrativeFlowLLM,
        max_tokens=8000,
    )


def narrative_flow_score(result: NarrativeFlowLLM) -> float:
    if not result.items:
        return float("nan")
    return sum(1 for i in result.items if i.passed) / len(result.items)
