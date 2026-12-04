from pathlib import Path

from lab_semantica.artifacts import canonical_json
from lab_semantica.findings import build_findings


def test_fixed_contrasts_and_row_membership() -> None:
    study = build_findings()
    metrics = study["metrics"]
    assert len(study["orders"]) == 7
    assert metrics["registered_order_value"]["value"] == 276000
    assert metrics["registered_order_value"]["order_ids"] == [
        "001",
        "002",
        "003",
        "004",
        "006",
        "007",
    ]
    assert metrics["completed_sales_value"]["value"] == 194000
    assert metrics["completed_sales_value"]["order_ids"] == ["001", "003", "005", "007"]
    assert metrics["net_completed_sales_value"]["value"] == 174000
    assert metrics["net_completed_sales_value"]["refund_ids"] == ["REF003"]
    assert metrics["cash_received"]["value"] == 182000
    assert metrics["enabled_customers"]["customer_ids"] == ["C01", "C02"]
    assert metrics["purchasing_customers"]["customer_ids"] == ["C01", "C03", "C04"]


def test_temporal_and_missing_information_cases() -> None:
    cases = {case["id"]: case for case in build_findings()["cases"]}
    assert len(cases) == 18
    assert cases["TIME-04"]["interpretations"][0]["value"] == 196000
    assert cases["TIME-04"]["interpretations"][0]["order_ids"] == ["001", "003", "006", "007"]
    assert cases["TIME-05"]["interpretations"][0]["value"] == 170000
    assert cases["TIME-05"]["interpretations"][0]["refund_ids"] == ["REF003", "REF007"]
    assert {item["value"] for item in cases["ENT-03"]["interpretations"]} == {2, 3}
    for case_id in ("MET-06", "TIME-06", "ENT-06"):
        assert cases[case_id]["answerability"] == "insufficient"
        assert cases[case_id]["interpretations"] == []
        assert cases[case_id]["gap_explanation"]


def test_published_data_matches_calculation() -> None:
    content = canonical_json(build_findings())
    assert Path("site/data.json").read_text(encoding="utf-8") == content
    assert Path("site/data.js").read_text(encoding="utf-8") == (
        f"globalThis.LAB_DATA = {content.rstrip()};\n"
    )
