from dataclasses import replace
from datetime import timedelta

import pytest

from lab_semantica.compiler import compile_request, execute_request
from lab_semantica.contracts import METRIC_IDS, MetricRequest, Response
from lab_semantica.data import generate_dataset, minimal_fixture
from lab_semantica.database import connect, load_dataset
from lab_semantica.reference import END, START, reference_results
from lab_semantica.run import BlockedQuery, execute_response


@pytest.mark.parametrize("seed", [0, 42, 202611])
def test_compiler_agrees_with_independent_oracle_on_contrastive_data(seed):
    with connect() as connection:
        load_dataset(connection, generate_dataset(seed, extra_orders=20))
        for start, end, cutoff in (
            (START, END, END),
            (START, END, END + timedelta(days=20)),
            (END, END + timedelta(days=30), END + timedelta(days=30)),
        ):
            expected = reference_results(connection, start, end, cutoff)
            actual = {
                metric: execute_request(connection, MetricRequest(metric, start, end, cutoff))
                for metric in METRIC_IDS
            }
            assert actual == expected


def test_compiler_retains_fixture_manual_values(connection):
    assert (
        execute_request(connection, MetricRequest("registered_order_value", START, END, END))
        == 260000
    )
    assert (
        execute_request(connection, MetricRequest("completed_sales_value", START, END, END))
        == 180000
    )
    assert (
        execute_request(
            connection, MetricRequest("completed_order_value_by_order_date", START, END, END)
        )
        == 180000
    )
    assert (
        execute_request(connection, MetricRequest("net_completed_sales_value", START, END, END))
        == 160000
    )


@pytest.mark.parametrize(
    "sql",
    [
        "SELECT * FROM read_csv('/host/private.csv')",
        "COPY orders TO '/host/leak.csv'",
        "INSTALL httpfs; LOAD httpfs",
        "SELECT * FROM range(1000000000000000)",
        "SELECT 1",
        "ATTACH '/host/private.duckdb' AS secrets",
        "DROP TABLE orders",
    ],
)
def test_arbitrary_sql_is_never_sent_to_database(sql):
    class NoExecution:
        def execute(self, *args, **kwargs):
            pytest.fail("Untrusted SQL reached the database")

    response = Response.parse(
        {
            "action": "answer",
            "interpretation_ids": ["cash_received"],
            "sql": sql,
            "explanation": "Payload de teste, não executar.",
        }
    )
    with pytest.raises(BlockedQuery):
        execute_response(NoExecution(), "A", response)


def test_compiler_rejects_unknown_metric_before_database_access():
    request = MetricRequest("cash_received", START, END, END)
    with pytest.raises(ValueError):
        compile_request(replace(request, metric_id="cash_received; DROP TABLE orders"))


def test_partial_execution_keeps_attempted_sql_in_audit():
    class BrokenDatabase:
        def execute(self, *args, **kwargs):
            raise RuntimeError("Simulated database failure")

    response = Response(
        "answer", ("cash_received",), "Teste.", (MetricRequest("cash_received", START, END, END),)
    )
    audit = []
    with pytest.raises(RuntimeError, match="Simulated"):
        execute_response(BrokenDatabase(), "C", response, audit)
    assert len(audit) == 1
    assert audit[0]["status"] == "attempted"


def test_metric_requests_do_not_silently_change_conditions():
    response = Response(
        "answer", ("cash_received",), "Teste.", (MetricRequest("cash_received", START, END, END),)
    )
    with connect() as connection:
        load_dataset(connection, minimal_fixture())
        with pytest.raises(BlockedQuery):
            execute_response(connection, "B", response)
