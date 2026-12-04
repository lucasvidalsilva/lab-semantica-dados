"""O site publica apenas números reproduzidos do oráculo, nunca métricas de LLM."""

from pathlib import Path

from lab_semantica.artifacts import canonical_json
from lab_semantica.site_data import build_site_data


def test_site_reference_artifact_is_current_and_contrastive():
    data = build_site_data()
    assert data["kind"] == "synthetic_reference_not_model_results"
    assert data["order_count"] == 7
    cases = {case["id"]: case for case in data["cases"]}
    assert len(cases) == 18
    assert {item["metric_id"]: item["value"] for item in cases["MET-03"]["interpretations"]} == {
        "registered_order_value": 276000,
        "completed_sales_value": 194000,
        "net_completed_sales_value": 174000,
    }
    assert cases["TIME-04"]["interpretations"] == [
        {"metric_id": "completed_order_value_by_order_date", "value": 196000}
    ]
    assert Path("site/data.json").read_text(encoding="utf-8") == canonical_json(data)
