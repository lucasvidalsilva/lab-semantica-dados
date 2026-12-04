"""Contratos estritos para respostas observáveis e planos controlados."""

from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Literal

METRIC_IDS = frozenset(
    {
        "registered_order_value",
        "completed_sales_value",
        "completed_order_value_by_order_date",
        "net_completed_sales_value",
        "cash_received",
        "enabled_customers",
        "purchasing_customers",
    }
)
Action = Literal["answer", "clarify", "alternatives", "insufficient"]


def timestamp(value: object) -> datetime:
    if not isinstance(value, str) or len(value) > 40:
        raise ValueError("Timestamp must be an ISO string of at most 40 characters")
    parsed = datetime.fromisoformat(value)
    if parsed.utcoffset() is None:
        raise ValueError("Timezone required")
    return parsed.astimezone(UTC)


def text_field(value: object, name: str, limit: int = 2000) -> str:
    if not isinstance(value, str) or not value.strip() or len(value) > limit:
        raise ValueError(f"Invalid text field: {name}")
    return value


def identifiers(value: object) -> tuple[str, ...]:
    if not isinstance(value, list) or not value or len(value) > 6:
        raise ValueError("Require 1..6 interpretation IDs")
    if any(not isinstance(item, str) or item not in METRIC_IDS for item in value):
        raise ValueError("Unknown interpretation")
    if len(set(value)) != len(value):
        raise ValueError("Duplicate interpretation")
    return tuple(value)


@dataclass(frozen=True)
class MetricRequest:
    metric_id: str
    start: datetime
    end: datetime
    cutoff: datetime

    @classmethod
    def parse(cls, value: object) -> "MetricRequest":
        if not isinstance(value, dict) or set(value) != {"metric_id", "start", "end", "cutoff"}:
            raise ValueError("Metric request requires exactly metric_id, start, end, cutoff")
        metric_id = value["metric_id"]
        if not isinstance(metric_id, str) or metric_id not in METRIC_IDS:
            raise ValueError("Unknown metric")
        start, end, cutoff = (timestamp(value[key]) for key in ("start", "end", "cutoff"))
        if not start < end <= cutoff:
            raise ValueError("Require start < end <= cutoff")
        return cls(metric_id, start, end, cutoff)


@dataclass(frozen=True)
class Response:
    action: Action
    interpretation_ids: tuple[str, ...]
    explanation: str
    metric_requests: tuple[MetricRequest, ...] = ()
    sql: str | None = None
    clarification_question: str | None = None
    missing_information: str | None = None

    @classmethod
    def parse(cls, value: object) -> "Response":
        if not isinstance(value, dict):
            raise ValueError("Response must be an object")
        common = {"action", "interpretation_ids", "explanation"}
        if not common <= value.keys():
            raise ValueError("Missing common response fields")
        action = value["action"]
        allowed = {
            "answer": common | {"metric_requests", "sql"},
            "alternatives": common | {"metric_requests"},
            "clarify": common | {"clarification_question"},
            "insufficient": common | {"missing_information"},
        }
        if not isinstance(action, str) or action not in allowed or value.keys() - allowed[action]:
            raise ValueError("Unknown action or incompatible fields")
        explanation = text_field(value["explanation"], "explanation")
        ids = (
            ()
            if action == "insufficient" and value["interpretation_ids"] == []
            else identifiers(value["interpretation_ids"])
        )
        sql, question, missing = None, None, None
        requests = ()
        if action in {"answer", "alternatives"}:
            if ("sql" in value) == ("metric_requests" in value):
                raise ValueError("Require exactly one execution plan")
            if "sql" in value:
                sql = text_field(value["sql"], "sql", limit=16000)
            else:
                plans = value["metric_requests"]
                if not isinstance(plans, list) or not 1 <= len(plans) <= 6:
                    raise ValueError("Require 1..6 metric requests")
                requests = tuple(MetricRequest.parse(plan) for plan in plans)
                if tuple(request.metric_id for request in requests) != ids:
                    raise ValueError("Plans and interpretation IDs differ")
            if action == "answer" and len(ids) != 1:
                raise ValueError("answer requires one interpretation")
            if action == "alternatives" and len(ids) < 2:
                raise ValueError("alternatives requires multiple interpretations")
        elif action == "clarify":
            if len(ids) < 2:
                raise ValueError("clarify must distinguish at least two interpretations")
            question = text_field(value.get("clarification_question"), "clarification_question")
        else:
            missing = text_field(value.get("missing_information"), "missing_information")
        return cls(action, ids, explanation, requests, sql, question, missing)
