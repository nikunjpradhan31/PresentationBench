"""Comprehension Answerability (CA) QA runner."""

from __future__ import annotations

import json
import logging
import math
from typing import Literal, Sequence

from pydantic import BaseModel, Field, field_validator

from ..schemas import QARecord, Question, Reference, SlideRecord

logger = logging.getLogger(__name__)

Condition = Literal["question_only", "deck", "source_paper"]


# ---------------------------------------------------------------------------
# Pydantic contracts
# ---------------------------------------------------------------------------

class QAAnswer(BaseModel):
    model_config = {"extra": "ignore"}
    answer: str = ""
    cited_slide_ids: list[int] = Field(default_factory=list)
    question_id: str | None = None

    @field_validator("cited_slide_ids", mode="before")
    @classmethod
    def _coerce_ids(cls, v):
        if v is None:
            return []
        if isinstance(v, list):
            out = []
            for x in v:
                if isinstance(x, int):
                    out.append(x)
                elif isinstance(x, str):
                    digits = "".join(ch for ch in x if ch.isdigit())
                    if digits:
                        out.append(int(digits))
            return out
        if isinstance(v, (int, str)):
            s = str(v)
            digits = "".join(ch for ch in s if ch.isdigit())
            return [int(digits)] if digits else []
        return []


class QAGrade(BaseModel):
    model_config = {"extra": "forbid"}
    grade: float = Field(ge=0.0, le=1.0)
    slide_grounded: bool = False
    rationale: str = ""

    @field_validator("grade", mode="before")
    @classmethod
    def _coerce_grade(cls, v):
        try:
            fv = float(v)
        except Exception:
            # map strings
            s = str(v).lower().strip()
            if s in ("1", "1.0", "full", "complete", "correct"):
                return 1.0
            if s in ("0.5", "partial", "half"):
                return 0.5
            if s in ("0", "0.0", "incorrect", "missing", "wrong"):
                return 0.0
            return 0.0
        # snap to 0/0.5/1
        if fv >= 0.75:
            return 1.0
        if fv >= 0.25:
            return 0.5
        return 0.0


# LLM batch wrappers

class _QAAnswersLLM(BaseModel):
    model_config = {"extra": "ignore"}
    answers: list[QAAnswer]


class _QAGradeLLM(BaseModel):
    model_config = {"extra": "ignore"}
    grade: float = 0.0
    slide_grounded: bool = False
    rationale: str = ""

    @field_validator("grade", mode="before")
    @classmethod
    def _cg(cls, v):
        return QAGrade._coerce_grade(v)  # type: ignore

    @field_validator("slide_grounded", mode="before")
    @classmethod
    def _cs(cls, v):
        if v is None:
            return False
        return bool(v)


class _QAGradesLLM(BaseModel):
    model_config = {"extra": "ignore"}
    grades: list[_QAGradeLLM]


# ---------------------------------------------------------------------------
# Prompts
# ---------------------------------------------------------------------------

SYSTEM_QA = (
    "You are a helpful assistant answering comprehension questions. "
    "Be concise and grounded. Cite slide numbers when required."
)

SYSTEM_GRADER = (
    "You are a strict grader for comprehension questions. "
    "Compare the model's answer to the answer key and required elements. "
    "Grade 1.0 = all required elements present and correct, "
    "0.5 = partially correct, 0.0 = incorrect or missing. "
    "For deck condition, full credit (1.0) requires valid slide citation(s); "
    "without citation the max grade is 0.5 even if textually correct."
)

def _build_qa_prompt(questions: Sequence[Question], condition: str, deck_text: str | None, paper_text: str | None) -> str:
    qjson = json.dumps([{"question_id": q.question_id, "question": q.question} for q in questions], indent=1)
    parts = [f"Answer EACH question below. Return JSON {{\"answers\":[...]}} with keys answer, cited_slide_ids (list of slide numbers)."]
    parts.append(f"Questions (JSON):\n{qjson}")
    if condition == "question_only":
        parts.append(
            "Condition: question_only — no deck or paper context is provided. "
            "Answer from general knowledge only. If you cannot answer, say 'I don't know'. "
            "Leave cited_slide_ids empty."
        )
    elif condition == "deck":
        parts.append(
            "Condition: deck — use ONLY the deck content below. "
            "You MUST cite slide number(s) that support your answer in cited_slide_ids. "
            "If the deck does not contain the answer, say 'Not in deck' and leave citations empty. "
            "Full credit requires valid citation(s)."
        )
        parts.append(f"DECK CONTENT:\n{deck_text or ''}")
    elif condition == "source_paper":
        parts.append(
            "Condition: source_paper — use the paper content below to answer. "
            "Leave cited_slide_ids empty (paper condition does not use slide citations)."
        )
        parts.append(f"PAPER:\n{paper_text or ''}")
    return "\n\n".join(parts)


def _build_grade_prompt(questions: Sequence[Question], answers: Sequence[QAAnswer], deck_text: str | None) -> str:
    items = []
    for q, a in zip(questions, answers):
        items.append({
            "question_id": q.question_id,
            "question": q.question,
            "answer_key": q.answer_key,
            "required_answer_elements": q.required_answer_elements,
            "model_answer": a.answer,
            "cited_slide_ids": a.cited_slide_ids,
        })
    deck_snippet = deck_text[:8000] if deck_text else ""
    return (
        "Grade EACH answer below against its answer_key and required_answer_elements.\n"
        "Rules:\n"
        "- grade: 1.0 all required elements correct, 0.5 partial, 0.0 incorrect.\n"
        "- slide_grounded: true if cited_slide_ids are non-empty and appear to support the answer "
        "(for deck condition, check against deck content). For non-deck conditions set false.\n"
        "- For deck condition, if citation is missing/empty, grade must not be 1.0 (cap at 0.5).\n"
        "Return JSON {\"grades\":[...]} with keys grade, slide_grounded, rationale, one per input in order.\n\n"
        f"Items (JSON):\n{json.dumps(items, indent=1)}\n\n"
        f"DECK (for grounding check, may be empty):\n{deck_snippet}"
    )


# ---------------------------------------------------------------------------
# Public functions
# ---------------------------------------------------------------------------

def answer_questions(
    questions: Sequence[Question],
    deck_text: str | None,
    paper_text: str | None,
    client,
    condition: Condition,
) -> list[QAAnswer]:
    if not questions:
        return []
    if client is None:
        return [QAAnswer(answer="", cited_slide_ids=[]) for _ in questions]
    prompt = _build_qa_prompt(questions, condition, deck_text, paper_text)
    try:
        out = client.complete_json(
            [
                {"role": "system", "content": SYSTEM_QA},
                {"role": "user", "content": prompt},
            ],
            _QAAnswersLLM,
            max_tokens=16000,
        )
        answers = list(out.answers)
        # pad/truncate to match
        if len(answers) < len(questions):
            answers.extend([QAAnswer(answer="", cited_slide_ids=[]) for _ in range(len(questions) - len(answers))])
        return answers[: len(questions)]
    except Exception as e:
        logger.warning("answer_questions failed (%s): %s", condition, e)
        return [QAAnswer(answer="", cited_slide_ids=[]) for _ in questions]


def grade_answers(
    questions: Sequence[Question],
    answers: Sequence[QAAnswer],
    deck_text: str | None,
    client,
) -> list[QAGrade]:
    if not questions:
        return []
    if client is None:
        return [QAGrade(grade=0.0, slide_grounded=False, rationale="no client") for _ in questions]
    prompt = _build_grade_prompt(questions, answers, deck_text)
    try:
        out = client.complete_json(
            [
                {"role": "system", "content": SYSTEM_GRADER},
                {"role": "user", "content": prompt},
            ],
            _QAGradesLLM,
            max_tokens=16000,
        )
        grades = []
        for g in out.grades[: len(questions)]:
            grades.append(QAGrade(grade=g.grade, slide_grounded=bool(g.slide_grounded), rationale=g.rationale))
        while len(grades) < len(questions):
            grades.append(QAGrade(grade=0.0, slide_grounded=False, rationale="missing grade"))
        # enforce deck citation cap: if cited empty, cap at 0.5
        for q, a, gr in zip(questions, answers, grades):
            if not a.cited_slide_ids and gr.grade == 1.0:
                # only enforce if we have deck_text (i.e. deck condition); but we don't know condition here
                # we apply generic cap: if no citations, grade cannot be 1.0 when deck_text present?
                # Simpler: if deck_text provided and no citations, cap.
                if deck_text:
                    gr.grade = 0.5
        return grades
    except Exception as e:
        logger.warning("grade_answers failed: %s", e)
        return [QAGrade(grade=0.0, slide_grounded=False, rationale=f"grading failed: {e}") for _ in questions]


def _mean(xs: list[float]) -> float:
    if not xs:
        return float("nan")
    return sum(xs) / len(xs)


def run_comprehension_qa(
    reference: Reference,
    slides: Sequence[SlideRecord],
    paper_text: str | None,
    deck_text: str | None,
    client,
    paper_id: str,
    deck_id: str,
) -> dict:
    questions = list(reference.questions) if reference.questions else []

    if not questions:
        return {
            "qa_records": [],
            "ca": float("nan"),
            "ca_deck": float("nan"),
            "ca_paper": float("nan"),
            "ca_question_only": float("nan"),
            "ca_delta": float("nan"),
            "ca_scores": {},
        }

    # Resolve deck_text if not provided
    if deck_text is None and slides is not None:
        try:
            from .judges import format_deck
            deck_text = format_deck(slides)  # type: ignore[arg-type]
        except Exception:
            deck_text = ""

    conditions: list[Condition] = ["question_only", "deck", "source_paper"]
    all_records: list[QARecord] = []
    scores: dict[str, float] = {}

    # Cache answers/grades per condition
    for cond in conditions:
        try:
            # answer
            if cond == "question_only":
                answers = answer_questions(questions, None, None, client, cond)
                grades = grade_answers(questions, answers, None, client)
            elif cond == "deck":
                answers = answer_questions(questions, deck_text, None, client, cond)
                grades = grade_answers(questions, answers, deck_text, client)
            else:  # source_paper
                answers = answer_questions(questions, None, paper_text, client, cond)
                grades = grade_answers(questions, answers, None, client)

            # If LLM failed, answer_questions returns empty answers -> grades will be 0
            # Detect failure: if client raised, we already returned defaults
            for q, ans, gr in zip(questions, answers, grades):
                rec = QARecord(
                    paper_id=paper_id,
                    deck_id=deck_id,
                    question_id=q.question_id,
                    condition=cond,
                    answer=ans.answer,
                    grade=gr.grade,
                    slide_grounded=gr.slide_grounded if cond == "deck" else False,
                    cited_slide_ids=list(ans.cited_slide_ids),
                    judge_rationale=gr.rationale,
                    status="ok",
                )
                all_records.append(rec)

            # mean grade per condition
            cond_grades = [gr.grade for gr in grades]
            scores[cond] = _mean(cond_grades)

        except Exception as e:
            logger.warning("run_comprehension_qa condition %s failed: %s", cond, e)
            scores[cond] = float("nan")
            for q in questions:
                all_records.append(
                    QARecord(
                        paper_id=paper_id,
                        deck_id=deck_id,
                        question_id=q.question_id,
                        condition=cond,
                        answer="",
                        grade=0.0,
                        slide_grounded=False,
                        cited_slide_ids=[],
                        judge_rationale=f"error: {e}",
                        status="error",
                    )
                )

    ca_q = scores.get("question_only", float("nan"))
    ca_d = scores.get("deck", float("nan"))
    ca_p = scores.get("source_paper", float("nan"))

    # delta = deck - question_only
    try:
        if math.isnan(ca_d) or math.isnan(ca_q):
            delta = float("nan")
        else:
            delta = ca_d - ca_q
    except Exception:
        delta = float("nan")

    return {
        "qa_records": all_records,
        "ca": ca_d,
        "ca_deck": ca_d,
        "ca_paper": ca_p,
        "ca_question_only": ca_q,
        "ca_delta": delta,
        "ca_scores": scores,
    }
