import json
from pathlib import Path

from lab_semantica.check_response import check_response


def test_user_response_check_keeps_human_review_and_provenance(tmp_path):
    result = check_response(
        "TIME-04",
        "C",
        Path("examples/time04-response.json"),
        tmp_path / "check",
    )
    assert result["kind"] == "user_supplied_response_check"
    assert result["results"] == {"completed_order_value_by_order_date": 196000}
    assert result["status"] == "pending_review"
    assert result["judgment"]["review_required"] is True
    assert result["model_id"] is None
    assert result["cost"] is None
    assert json.loads((tmp_path / "check" / "check.json").read_text(encoding="utf-8")) == result


def test_user_sql_stays_blocked_without_explicit_container(tmp_path):
    response = tmp_path / "sql.json"
    response.write_text(
        json.dumps(
            {
                "action": "answer",
                "interpretation_ids": ["completed_sales_value"],
                "explanation": "Consulta fornecida para teste.",
                "sql": "SELECT 1",
            }
        ),
        encoding="utf-8",
    )
    result = check_response("MET-01", "A", response, tmp_path / "blocked")
    assert result["status"] == "blocked"
    assert result["executed_queries"] == []
