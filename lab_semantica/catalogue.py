"""Catálogo autoral em rascunho; rubricas nunca entram no contexto do modelo."""

import json
from dataclasses import dataclass
from pathlib import Path

from lab_semantica.contracts import METRIC_IDS, timestamp

CATALOGUE_PATH = Path(__file__).parent.parent / "experiments" / "catalogue.json"


@dataclass(frozen=True)
class Question:
    id: str
    split: str
    family: str
    answerability: str
    question: str
    start: str
    end: str
    cutoff: str
    context: str
    official_rule: str | None
    interpretations: tuple[str, ...]
    missing_information: str | None


def load_catalogue(path: Path = CATALOGUE_PATH) -> tuple[Question, ...]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if payload["protocol_version"] != "draft-v0.3":
        raise ValueError("Unexpected protocol version")
    questions = []
    seen = set()
    for item in payload["questions"]:
        question = Question(**{**item, "interpretations": tuple(item["interpretations"])})
        if question.id in seen:
            raise ValueError("Duplicate question ID")
        seen.add(question.id)
        if question.split not in {"pilot", "evaluation"}:
            raise ValueError("Unknown split")
        if question.family not in {"metric", "time", "entity"}:
            raise ValueError("Unknown family")
        if question.answerability not in {
            "determined",
            "ambiguous",
            "official_rule",
            "insufficient",
        }:
            raise ValueError("Unknown answerability")
        if len(set(question.interpretations)) != len(question.interpretations):
            raise ValueError("Duplicate interpretation")
        if set(question.interpretations) - METRIC_IDS:
            raise ValueError("Unknown reference metric")
        if (
            question.answerability in {"determined", "official_rule"}
            and len(question.interpretations) != 1
        ):
            raise ValueError("Determined item requires one interpretation")
        if question.answerability == "ambiguous" and len(question.interpretations) < 2:
            raise ValueError("Ambiguous item requires alternatives")
        if (question.answerability == "official_rule") != (question.official_rule is not None):
            raise ValueError("Official rule mismatch")
        if question.answerability == "insufficient":
            if not question.missing_information or question.interpretations:
                raise ValueError("Insufficient item requires a gap, without a numeric reference")
        elif question.missing_information is not None:
            raise ValueError("Unexpected missing information")
        if not timestamp(question.start) < timestamp(question.end) <= timestamp(question.cutoff):
            raise ValueError("Invalid reference interval")
        questions.append(question)
    return tuple(questions)
