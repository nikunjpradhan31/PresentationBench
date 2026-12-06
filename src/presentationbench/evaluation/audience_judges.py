"""LLM judges for audience adaptation submetrics: PK, CR, LA.

Each judge is rubric-anchored, returns typed JSON with booleans, grounded
in the deck text. Uses ModelClient.complete_json pattern from judges.py.
"""

from __future__ import annotations

import json
from typing import Sequence

from pydantic import BaseModel, Field

from ..models import ModelClient
from .judges import format_deck

# ---------------------------------------------------------------------------
# Output contracts (extra=forbid)
# ---------------------------------------------------------------------------


class PrerequisiteItemLLM(BaseModel):
    model_config = {"extra": "forbid"}
    prerequisite: str
    passed: bool
    rationale: str = ""
    slide_ids: list[int] = Field(default_factory=list)


class PrerequisiteCoverageLLM(BaseModel):
    model_config = {"extra": "forbid"}
    prerequisites: list[PrerequisiteItemLLM]


class SlideRelevanceItemLLM(BaseModel):
    model_config = {"extra": "forbid"}
    slide_id: int
    relevant: bool
    rationale: str = ""


class ContentRelevanceLLM(BaseModel):
    model_config = {"extra": "forbid"}
    slides: list[SlideRelevanceItemLLM]


class ChecklistItemLLM(BaseModel):
    model_config = {"extra": "forbid"}
    item: str
    passed: bool
    rationale: str = ""


class LanguageAccessibilityLLM(BaseModel):
    model_config = {"extra": "forbid"}
    checklist: list[ChecklistItemLLM]


# ---------------------------------------------------------------------------
# Default LA checklist per audience (can be overridden)
# ---------------------------------------------------------------------------

DEFAULT_LA_CHECKLIST = [
    "jargon_level_appropriate",
    "acronyms_expanded_or_known",
    "readability_appropriate",
    "math_density_appropriate",
]

# Map audience_id -> checklist items (currently uniform; profiles.yaml
# does not specify custom checklists, so we use the default for all).
LA_CHECKLIST_BY_AUDIENCE: dict[str, list[str]] = {
    "undergraduate_cs": DEFAULT_LA_CHECKLIST,
    "graduate_phd": DEFAULT_LA_CHECKLIST,
    "domain_researcher": DEFAULT_LA_CHECKLIST,
}

# ---------------------------------------------------------------------------
# System prompts
# ---------------------------------------------------------------------------

SYSTEM_PK = (
    "You are a strict audience-adaptation evaluator. For each required "
    "prerequisite concept listed, judge whether the slide deck adequately "
    "explains or correctly assumes it for the stated audience. A prerequisite "
    "is considered covered if the deck either (a) briefly defines/explains it "
    "when the audience is unfamiliar, or (b) correctly assumes prior knowledge "
    "when the audience already knows it. Be skeptical; do not credit vague mentions."
)

SYSTEM_CR = (
    "You are a strict scientific-communication evaluator. Judge whether each "
    "substantive slide's content is relevant to the paper's scientific claims "
    "versus off-topic, generic filler, or tangential padding. A slide is relevant "
    "if its content connects to the paper's problem, methods, results, or "
    "implications. Generic motivational fluff with no scientific tie is not relevant."
)

SYSTEM_LA = (
    "You are a strict audience-adaptation evaluator. Judge language accessibility "
    "for the stated audience: jargon level, acronym expansion, readability, and "
    "math density must be appropriate. For an undergraduate audience, unexplained "
    "advanced jargon or dense math is inappropriate; for a domain researcher, "
    "concise technical language is appropriate."
)

PK_PROMPT = """\
Prerequisites required for audience "{audience_label}" (profile {profile_id}):
{prerequisites_json}

Judge each prerequisite: does the deck adequately explain or correctly assume it?
Return JSON {{"prerequisites": [...]}} where each entry has prerequisite (string
matching input), passed (bool), rationale (string), slide_ids (list of slide numbers supporting judgment).

DECK CONTENT:
{deck_text}
"""

CR_PROMPT = """\
Judge each slide below for relevance to the paper's scientific claims.

Paper claims / scientific content:
{paper_text}

Return JSON {{"slides": [...]}} where each entry has slide_id (int matching input slide number), relevant (bool), rationale (string).

DECK CONTENT:
{deck_text}
"""

LA_PROMPT = """\
Audience: {audience_label} (profile {profile_id}, audience_id {audience_id})
Assumed prior knowledge: {prior_knowledge}
Checklist items to judge:
{checklist_json}

For each checklist item, decide if the deck passes (appropriate for this audience).
Return JSON {{"checklist": [...]}} where each entry has item (string matching input), passed (bool), rationale (string).

DECK CONTENT:
{deck_text}
"""


# ---------------------------------------------------------------------------
# Judge functions
# ---------------------------------------------------------------------------


def judge_prerequisite_coverage(
    client: ModelClient,
    *,
    profile_id: str,
    audience_label: str,
    prerequisites: Sequence[str],
    deck_text: str,
) -> PrerequisiteCoverageLLM:
    """PK judge: booleans per required prerequisite."""
    if not prerequisites:
        return PrerequisiteCoverageLLM(prerequisites=[])
    prompt = PK_PROMPT.format(
        audience_label=audience_label,
        profile_id=profile_id,
        prerequisites_json=json.dumps(list(prerequisites), indent=1),
        deck_text=deck_text,
    )
    return client.complete_json(
        [
            {"role": "system", "content": SYSTEM_PK},
            {"role": "user", "content": prompt},
        ],
        PrerequisiteCoverageLLM,
        max_tokens=16000,
    )


def judge_content_relevance(
    client: ModelClient,
    *,
    paper_text: str,
    deck_text: str,
    slide_ids: Sequence[int] | None = None,
) -> ContentRelevanceLLM:
    """CR judge: booleans per substantive slide."""
    # slide_ids hints which slides to judge; deck_text already contains them.
    # If provided, mention them in prompt for grounding.
    prompt = CR_PROMPT.format(
        paper_text=paper_text,
        deck_text=deck_text,
    )
    return client.complete_json(
        [
            {"role": "system", "content": SYSTEM_CR},
            {"role": "user", "content": prompt},
        ],
        ContentRelevanceLLM,
        max_tokens=16000,
    )


def judge_language_accessibility(
    client: ModelClient,
    *,
    profile_id: str,
    audience_id: str,
    audience_label: str,
    prior_knowledge: Sequence[str],
    deck_text: str,
    checklist_items: Sequence[str] | None = None,
) -> LanguageAccessibilityLLM:
    """LA judge: booleans per checklist item."""
    items = list(checklist_items) if checklist_items is not None else LA_CHECKLIST_BY_AUDIENCE.get(audience_id, DEFAULT_LA_CHECKLIST)
    prompt = LA_PROMPT.format(
        audience_label=audience_label,
        profile_id=profile_id,
        audience_id=audience_id,
        prior_knowledge=json.dumps(list(prior_knowledge), indent=1),
        checklist_json=json.dumps(items, indent=1),
        deck_text=deck_text,
    )
    return client.complete_json(
        [
            {"role": "system", "content": SYSTEM_LA},
            {"role": "user", "content": prompt},
        ],
        LanguageAccessibilityLLM,
        max_tokens=16000,
    )


# Convenience: extract boolean lists for pure metric functions
def prereq_passed_flags(result: PrerequisiteCoverageLLM) -> list[bool]:
    return [p.passed for p in result.prerequisites]


def relevance_flags(result: ContentRelevanceLLM) -> list[bool]:
    return [s.relevant for s in result.slides]


def la_passed_flags(result: LanguageAccessibilityLLM) -> list[bool]:
    return [c.passed for c in result.checklist]
