"""Carregamento transacional de dados sintéticos e validações de integridade."""

from dataclasses import fields
from pathlib import Path

import duckdb

from lab_semantica.data import Dataset

SCHEMA_PATH = Path(__file__).with_name("schema.sql")

# Apenas nomes internos fixos; nenhuma entrada externa é interpolada em SQL.
TABLES = ("customers", "products", "orders", "order_items", "payments", "refunds")


def connect(path: str = ":memory:") -> duckdb.DuckDBPyConnection:
    connection = duckdb.connect(path, config={"enable_external_access": "false"})
    connection.execute("SET TimeZone = 'UTC'")
    return connection


def validate_integrity(connection: duckdb.DuckDBPyConnection) -> None:
    """Complementa PK/FK/CHECK com regras que atravessam tabelas."""
    checks = {
        "order_without_items": """
            SELECT order_id FROM orders
            WHERE order_id NOT IN (SELECT order_id FROM order_items)
        """,
        "excess_refunds": """
            SELECT r.order_id FROM
              (SELECT order_id, SUM(amount_cents) AS amount FROM refunds GROUP BY order_id) r
            JOIN
              (SELECT order_id, SUM(quantity::HUGEINT * unit_price_cents) AS amount
               FROM order_items GROUP BY order_id) i USING (order_id)
            WHERE r.amount > i.amount
        """,
        "order_before_customer": """
            SELECT o.order_id FROM orders o JOIN customers c USING (customer_id)
            WHERE o.ordered_at < c.created_at
        """,
        "payment_before_order": """
            SELECT p.payment_id FROM payments p JOIN orders o USING (order_id)
            WHERE p.paid_at < o.ordered_at
        """,
        "refund_before_order": """
            SELECT r.refund_id FROM refunds r JOIN orders o USING (order_id)
            WHERE r.refunded_at < o.ordered_at
        """,
    }
    violations = {name: connection.execute(sql).fetchall() for name, sql in checks.items()}
    violations = {name: rows for name, rows in violations.items() if rows}
    if violations:
        raise ValueError(f"Dataset integrity violations: {violations}")


def load_dataset(connection: duckdb.DuckDBPyConnection, dataset: Dataset) -> None:
    """Cria um banco vazio; falhas revertem inclusive o DDL."""
    if tuple(field.name for field in fields(dataset)) != TABLES:
        raise ValueError("Dataset tables differ from schema")
    connection.execute("BEGIN TRANSACTION")
    try:
        connection.execute(SCHEMA_PATH.read_text(encoding="utf-8"))
        for table in TABLES:
            rows = getattr(dataset, table)
            if rows:
                placeholders = ", ".join("?" for _ in rows[0])
                connection.executemany(f"INSERT INTO {table} VALUES ({placeholders})", rows)
        validate_integrity(connection)
        connection.execute("COMMIT")
    except Exception:
        connection.execute("ROLLBACK")
        raise
