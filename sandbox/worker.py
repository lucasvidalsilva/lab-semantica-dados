"""Worker executado apenas dentro do container restrito."""

import json
import sys

import duckdb
import sqlglot
from sqlglot import exp

TABLES = {"customers", "orders", "order_items", "products", "payments", "refunds"}
FUNCTIONS = {
    "SUM",
    "COUNT",
    "COALESCE",
    "MIN",
    "MAX",
    "AVG",
    "CAST",
    "DATE_TRUNC",
    "EXTRACT",
    "REPEAT",
}


def validate_sql(sql: str) -> None:
    statements = sqlglot.parse(sql, read="duckdb")
    if len(statements) != 1 or not isinstance(statements[0], (exp.Select, exp.Union)):
        raise ValueError("Only one SELECT or CTE query is allowed")
    tree = statements[0]
    ctes = {cte.alias_or_name.lower() for cte in tree.find_all(exp.CTE)}
    for table in tree.find_all(exp.Table):
        if table.db or table.catalog or table.name.lower() not in TABLES | ctes:
            raise ValueError(f"Table not allowed: {table.name}")
    for function in tree.find_all(exp.Func):
        if function.sql_name().upper() not in FUNCTIONS:
            raise ValueError(f"Function not allowed: {function.sql_name()}")
    for node in tree.walk():
        if isinstance(
            node,
            (
                exp.Command,
                exp.Copy,
                exp.Insert,
                exp.Update,
                exp.Delete,
                exp.Create,
                exp.Drop,
                exp.Set,
                exp.Attach,
                exp.Pragma,
            ),
        ):
            raise ValueError("Mutation or command is not allowed")


def main() -> None:
    request = json.load(sys.stdin)
    sql = request["sql"]
    if not isinstance(sql, str) or len(sql) > 16000:
        raise ValueError("Invalid SQL")
    validate_sql(sql)
    connection = duckdb.connect(
        "/data/dataset.duckdb",
        read_only=True,
        config={"enable_external_access": "false", "autoinstall_known_extensions": "false"},
    )
    connection.execute("SET TimeZone = 'UTC'")
    cursor = connection.execute(sql)
    rows = cursor.fetchmany(101)
    if len(rows) > 100:
        raise ValueError("Output row limit exceeded")
    output = {"columns": [column[0] for column in cursor.description], "rows": rows}
    serialized = json.dumps(output, ensure_ascii=False, default=str)
    if len(serialized.encode("utf-8")) > 1_000_000:
        raise ValueError("Output byte limit exceeded")
    print(serialized)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(json.dumps({"error": f"{type(exc).__name__}: {exc}"}), file=sys.stderr)
        sys.exit(1)
