"""Guarda a consistência dos números publicados com o artefato calculado."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC_URL = "https://lucasvidalsilva.github.io/lab-semantica-dados/"


def _money(cents: int) -> str:
    return f"R$ {cents // 100:,}".replace(",", ".")


def test_main_values_and_links_match_published_artifact() -> None:
    data = json.loads((ROOT / "site/data.json").read_text(encoding="utf-8"))
    texts = [
        (ROOT / "README.md").read_text(encoding="utf-8"),
        (ROOT / "carousel/index.html").read_text(encoding="utf-8"),
        (ROOT / "carousel/post.md").read_text(encoding="utf-8"),
    ]
    assert len(texts[0]) > 1000
    for text in texts:
        assert PUBLIC_URL.removeprefix("https://") in text or PUBLIC_URL in text
        for metric_id in (
            "registered_order_value",
            "completed_sales_value",
            "net_completed_sales_value",
        ):
            assert _money(data["metrics"][metric_id]["value"]) in text


def test_proportional_bars_match_the_three_values() -> None:
    data = json.loads((ROOT / "site/data.json").read_text(encoding="utf-8"))
    html = (ROOT / "carousel/index.html").read_text(encoding="utf-8")
    widths = [float(value) for value in re.findall(r'style="width:([\d.]+)%"', html)]
    values = [
        data["metrics"][metric_id]["value"]
        for metric_id in (
            "registered_order_value",
            "completed_sales_value",
            "net_completed_sales_value",
        )
    ]
    assert widths == [round(value / values[0] * 100, 2) for value in values]


def test_temporal_and_refund_contrasts_match_catalogue() -> None:
    data = json.loads((ROOT / "site/data.json").read_text(encoding="utf-8"))
    cases = {item["id"]: item for item in data["cases"]}
    html = (ROOT / "carousel/index.html").read_text(encoding="utf-8")
    assert _money(cases["TIME-04"]["interpretations"][0]["value"]) in html
    assert _money(cases["TIME-05"]["interpretations"][0]["value"]) in html
    assert cases["TIME-05"]["interpretations"][0]["refund_ids"] == ["REF003", "REF007"]
    assert "nenhuma comparação empírica com LLM" in html
