"""Testes do container; opt-in porque CI não dispõe do daemon Docker."""

import os
from pathlib import Path

import pytest

from lab_semantica.isolated import run_sql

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
    ],
)
def test_external_access_and_mutation_are_blocked(sql):
    with pytest.raises(RuntimeError):
        execute(sql)


def test_large_output_is_rejected_inside_container():
    with pytest.raises(RuntimeError, match="Output byte limit exceeded"):
        execute("SELECT repeat('x', 1100000)")
