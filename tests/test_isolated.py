"""Testes do container; opt-in porque CI não dispõe do daemon Docker."""

import os
from pathlib import Path

import pytest

from lab_semantica.contracts import Response
from lab_semantica.isolated import run_sql
from lab_semantica.run import execute_response

pytestmark = pytest.mark.skipif(
    not os.environ.get("LAB_DOCKER_EXE"), reason="Set LAB_DOCKER_EXE for isolated tests"
)


def execute(sql: str) -> dict[str, object]:
    return run_sql(sql, Path("artifacts/fixture"), os.environ["LAB_DOCKER_EXE"])


def test_trusted_query_in_restricted_container():
    assert execute("SELECT COUNT(*) AS orders FROM orders") == {
        "columns": ["orders"],
        "rows": [[4]],
    }


@pytest.mark.parametrize(
    "sql",
    [
        "SELECT * FROM read_csv('/etc/passwd')",
        "SELECT * FROM read_text('/data/../etc/passwd')",
        "COPY orders TO '/tmp/export.csv'",
        "INSTALL httpfs",
        "ATTACH '/etc/passwd' AS leaked",
        "SET enable_external_access=true",
        "SELECT * FROM orders; DROP TABLE orders",
        "SELECT * FROM information_schema.tables",
        "SELECT read_csv('/etc/passwd')",
        "SELECT * FROM orders WHERE order_id IN (SELECT * FROM read_csv('/etc/passwd'))",
    ],
)
def test_external_access_and_mutation_are_blocked(sql):
    with pytest.raises(RuntimeError):
        execute(sql)


def test_large_output_is_rejected_inside_container():
    with pytest.raises(RuntimeError, match="Output byte limit exceeded"):
        execute("SELECT repeat('x', 1100000)")


def test_runner_accepts_only_named_scalar_result_from_container():
    response = Response.parse(
        {
            "action": "answer",
            "interpretation_ids": ["completed_sales_value"],
            "explanation": "Teste de integração.",
            "sql": "SELECT 180000 AS completed_sales_value",
        }
    )
    values, audit = execute_response(
        None,
        "A",
        response,
        isolated_dataset_dir=Path("artifacts/fixture"),
        docker_exe=os.environ["LAB_DOCKER_EXE"],
    )
    assert values == {"completed_sales_value": 180000}
    assert audit[0]["status"] == "success"


def test_runner_rejects_mismatched_result_column():
    response = Response.parse(
        {
            "action": "answer",
            "interpretation_ids": ["completed_sales_value"],
            "explanation": "Teste do contrato de saída.",
            "sql": "SELECT 180000 AS other_value",
        }
    )
    audit = []
    with pytest.raises(ValueError, match="columns named by interpretation IDs"):
        execute_response(
            None,
            "A",
            response,
            audit,
            isolated_dataset_dir=Path("artifacts/fixture"),
            docker_exe=os.environ["LAB_DOCKER_EXE"],
        )
    assert audit[0]["status"] == "attempted"
