from html.parser import HTMLParser
from pathlib import Path

from lab_semantica.data import generate_dataset
from lab_semantica.database import connect, load_dataset
from lab_semantica.reference import reference_results


class MetricPanels(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.values: dict[str, int] = {}
        self.text: dict[str, str] = {}
        self.current_metric: str | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag != "article":
            return
        attributes = dict(attrs)
        if "data-metric" in attributes and "data-cents" in attributes:
            self.current_metric = str(attributes["data-metric"])
            self.values[self.current_metric] = int(str(attributes["data-cents"]))
            self.text[self.current_metric] = ""

    def handle_data(self, data: str) -> None:
        if self.current_metric is not None:
            self.text[self.current_metric] += data

    def handle_endtag(self, tag: str) -> None:
        if tag == "article":
            self.current_metric = None


def test_html_contrast_matches_fixed_dataset_oracle() -> None:
    parser = MetricPanels()
    parser.feed(Path("examples/contrast.html").read_text(encoding="utf-8"))
    with connect() as database:
        load_dataset(database, generate_dataset(extra_orders=0))
        expected = reference_results(database)
    assert parser.values == {
        metric: expected[metric]
        for metric in (
            "registered_order_value",
            "completed_sales_value",
            "net_completed_sales_value",
        )
    }
    for metric, cents in parser.values.items():
        amount = f"R$ {cents // 100:,}".replace(",", ".")
        assert amount in parser.text[metric]
