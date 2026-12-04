"""Oráculo de desenvolvimento: executa somente arquivos SQL confiáveis.

Não é compilador da condição C nem executor de entradas de modelos.
"""

from datetime import datetime, timedelta
from pathlib import Path

import duckdb

from lab_semantica.data import ANCHOR

ORACLE_DIR = Path(__file__).with_name("oracle")
EXP001_METRICS = (
    "registered_order_value",
    "completed_sales_value",
    "net_completed_sales_value",
    "cash_received",
    "enabled_customers",
    "purchasing_customers",
)
METRICS = EXP001_METRICS + ("completed_order_value_by_order_date",)
START = ANCHOR
END = ANCHOR + timedelta(days=30)


def reference_results(
    connection: duckdb.DuckDBPyConnection,
    start: datetime = START,
    end: datetime = END,
    cutoff: datetime = END,
) -> dict[str, int]:
    if any(value.tzinfo is None or value.utcoffset() is None for value in (start, end, cutoff)):
        raise ValueError("Timezone-aware timestamps required")
    if start >= end or cutoff < end:
        raise ValueError("Require start < end <= cutoff for a complete cohort")
    results = {}
    for metric in METRICS:
        sql = (ORACLE_DIR / f"{metric}.sql").read_text(encoding="utf-8")
        params = {} if metric == "enabled_customers" else {"start": start, "end": end}
        if metric in {"net_completed_sales_value", "completed_order_value_by_order_date"}:
            params["cutoff"] = cutoff
        results[metric] = int(connection.execute(sql, params).fetchone()[0])
    return results
