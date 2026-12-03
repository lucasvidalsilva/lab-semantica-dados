from copy import deepcopy

import pytest

from lab_semantica.contracts import MetricRequest, Response

PLAN = {
    "metric_id": "completed_sales_value",
    "start": "2026-11-01T00:00:00Z",
    "end": "2026-12-01T00:00:00Z",
    "cutoff": "2026-12-01T00:00:00Z",
}
ANSWER = {
    "action": "answer",
    "interpretation_ids": ["completed_sales_value"],
    "metric_requests": [PLAN],
    "explanation": "Pedidos concluídos no período.",
}


@pytest.mark.parametrize(
    "changes",
    [
        {"metric_id": "completed_sales_value; COPY x TO 'host'"},
        {"start": "2026-11-01"},
        {"end": "2026-10-01T00:00:00Z"},
        {"cutoff": "2026-11-01T00:00:00Z"},
        {"extra_sql": "DROP TABLE orders"},
        {"start": True},
        {"metric_id": []},
        {"end": "x" * 1000},
    ],
)
def test_metric_request_rejects_invalid_or_injected_fields(changes):
    with pytest.raises(ValueError):
        MetricRequest.parse({**PLAN, **changes})


@pytest.mark.parametrize(
    "changes",
    [
        {"action": "run_shell"},
        {"action": []},
        {"interpretation_ids": []},
        {"interpretation_ids": ["cash_received"]},
        {"sql": "SELECT 1"},
        {"explanation": ""},
        {"clarification_question": "Extraneous field"},
        {"metric_requests": []},
        {"metric_requests": [True]},
    ],
)
def test_response_rejects_invalid_action_plan_or_fields(changes):
    with pytest.raises(ValueError):
        Response.parse({**deepcopy(ANSWER), **changes})


def test_valid_actions_and_timezone_normalization():
    assert Response.parse(ANSWER).action == "answer"
    plan = MetricRequest.parse({**PLAN, "start": "2026-10-31T20:00:00-04:00"})
    assert plan.start == MetricRequest.parse(PLAN).start
    assert (
        Response.parse(
            {
                "action": "insufficient",
                "interpretation_ids": [],
                "explanation": "Não há custos.",
                "missing_information": "costs_and_expenses",
            }
        ).sql
        is None
    )


def test_alternatives_require_distinct_identified_plans():
    second = {**PLAN, "metric_id": "cash_received"}
    response = Response.parse(
        {
            **ANSWER,
            "action": "alternatives",
            "interpretation_ids": ["completed_sales_value", "cash_received"],
            "metric_requests": [PLAN, second],
        }
    )
    assert len(response.metric_requests) == 2
    with pytest.raises(ValueError):
        Response.parse({**ANSWER, "action": "alternatives"})
    with pytest.raises(ValueError):
        Response.parse(
            {
                **ANSWER,
                "action": "clarify",
                "metric_requests": [],
                "clarification_question": "Qual definição?",
            }
        )
