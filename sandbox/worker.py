"""Worker executado apenas dentro do container restrito."""

import json
import sys

import duckdb


def main() -> None:
    request = json.load(sys.stdin)
    sql = request["sql"]
    if not isinstance(sql, str) or len(sql) > 16000:
        raise ValueError("Invalid SQL")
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
