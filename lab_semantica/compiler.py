"""Templates controlados, escritos sem importar os SQLs do oráculo."""

from dataclasses import dataclass
from datetime import datetime

import duckdb

from lab_semantica.contracts import MetricRequest

TEMPLATES = {
    "registered_order_value": """
        SELECT COALESCE(SUM(total), 0) FROM
          (SELECT order_id, SUM(unit_price_cents::HUGEINT * quantity) total
           FROM order_items GROUP BY order_id) totals
        WHERE order_id IN
          (SELECT order_id FROM orders WHERE ordered_at >= $start AND ordered_at < $end)
    """,
    "completed_sales_value": """
        SELECT COALESCE(SUM(unit_price_cents::HUGEINT * quantity), 0) FROM order_items
        WHERE order_id IN (SELECT order_id FROM orders WHERE status = 'completed'
                           AND confirmed_at >= $start AND confirmed_at < $end)
    """,
    "completed_order_value_by_order_date": """
        SELECT COALESCE(SUM(unit_price_cents::HUGEINT * quantity), 0) FROM order_items
        WHERE order_id IN (
          SELECT order_id FROM orders WHERE status = 'completed'
          AND ordered_at >= $start AND ordered_at < $end AND confirmed_at < $cutoff
        )
    """,
    "net_completed_sales_value": """
        WITH cohort AS (
          SELECT order_id FROM orders WHERE status = 'completed'
          AND confirmed_at >= $start AND confirmed_at < $end
        ), movements AS (
          SELECT unit_price_cents::HUGEINT * quantity AS cents FROM order_items
          WHERE order_id IN (SELECT order_id FROM cohort)
          UNION ALL
          SELECT -amount_cents::HUGEINT AS cents FROM refunds
          WHERE order_id IN (SELECT order_id FROM cohort) AND refunded_at < $cutoff
        ) SELECT COALESCE(SUM(cents), 0) FROM movements
    """,
    "cash_received": """
        SELECT COALESCE(SUM(amount_cents::HUGEINT), 0) FROM payments
        WHERE paid_at < $end AND paid_at >= $start
    """,
    "enabled_customers": "SELECT COUNT(customer_id) FROM customers WHERE enabled = TRUE",
    "purchasing_customers": """
        SELECT COUNT(*) FROM
          (SELECT customer_id FROM orders WHERE status = 'completed'
           AND confirmed_at >= $start AND confirmed_at < $end GROUP BY customer_id) buyers
    """,
}


@dataclass(frozen=True)
class CompiledQuery:
    sql: str
    parameters: dict[str, datetime]


def compile_request(request: MetricRequest) -> CompiledQuery:
    if request.metric_id not in TEMPLATES or not request.start < request.end <= request.cutoff:
        raise ValueError("Unsupported metric request")
    if any(value.utcoffset() is None for value in (request.start, request.end, request.cutoff)):
        raise ValueError("Timezone required")
    parameters = (
        {}
        if request.metric_id == "enabled_customers"
        else {
            "start": request.start,
            "end": request.end,
        }
    )
    if request.metric_id in {"net_completed_sales_value", "completed_order_value_by_order_date"}:
        parameters["cutoff"] = request.cutoff
    return CompiledQuery(TEMPLATES[request.metric_id], parameters)


def execute_request(connection: duckdb.DuckDBPyConnection, request: MetricRequest) -> int:
    compiled = compile_request(request)
    return int(connection.execute(compiled.sql, compiled.parameters).fetchone()[0])
