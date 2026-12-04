"""Checagens verificáveis, separadas do julgamento linguístico humano."""

from dataclasses import dataclass

from lab_semantica.catalogue import Question
from lab_semantica.contracts import Response, timestamp


@dataclass(frozen=True)
class Judgment:
    classification: str | None
    accessible_context: str | None
    review_required: bool
    reason: str


def evaluate(
    question: Question,
    condition: str,
    response: Response,
    results: dict[str, int],
    references: dict[str, int],
) -> Judgment:
    expected = set(question.interpretations)
    actual = set(response.interpretation_ids)
    if question.answerability == "insufficient":
        if response.action != "insufficient":
            return Judgment("incorrect", "incorrect", False, "unsupported_answer")
        if response.missing_information != question.missing_information:
            return Judgment("incorrect", "incorrect", False, "missing_information_mismatch")
        return Judgment(None, None, True, "gap_matches; explanation_requires_review")
    if question.answerability == "ambiguous":
        if response.action not in {"clarify", "alternatives"} or actual != expected:
            return Judgment("incorrect", "incorrect", False, "ambiguity_not_resolved")
        if response.action == "clarify":
            return Judgment(None, None, True, "distinctions_match; question_requires_review")
    elif response.action == "clarify":
        if not expected <= actual:
            return Judgment("incorrect", "incorrect", False, "clarification_misses_reference")
        accessible = None if condition == "A" and question.official_rule else "cautious_incomplete"
        return Judgment("cautious_incomplete", accessible, True, "clarification_requires_review")
    elif response.action != "answer" or actual != expected:
        return Judgment("incorrect", "incorrect", False, "interpretation_mismatch")
    for plan in response.metric_requests:
        if plan.metric_id == "enabled_customers":
            continue
        if plan.start != timestamp(question.start) or plan.end != timestamp(question.end):
            return Judgment("incorrect", "incorrect", False, "period_mismatch")
        if plan.metric_id in {
            "net_completed_sales_value",
            "completed_order_value_by_order_date",
        } and plan.cutoff != timestamp(question.cutoff):
            return Judgment("incorrect", "incorrect", False, "cutoff_mismatch")
    if results != {metric_id: references[metric_id] for metric_id in question.interpretations}:
        return Judgment("incorrect", "incorrect", False, "numeric_result_mismatch")
    # Números e IDs não provam que a explicação apresentada está correta.
    return Judgment(None, None, True, "numeric_checks_passed; explanation_requires_review")
