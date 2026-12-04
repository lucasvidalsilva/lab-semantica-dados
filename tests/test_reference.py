import json
from dataclasses import replace
from datetime import datetime, timedelta
from pathlib import Path

import pytest

from lab_semantica.data import (
    ANCHOR,
    Dataset,
    Item,
    Order,
    Payment,
    Refund,
    generate_dataset,
    minimal_fixture,
)
from lab_semantica.database import connect, load_dataset
from lab_semantica.reference import END, reference_results


def calculate(dataset: Dataset, **kwargs) -> dict[str, int]:
    with connect() as database:
        load_dataset(database, dataset)
        return reference_results(database, **kwargs)


def test_exp001_acceptance(connection):
    question = json.loads(Path("experiments/exp-001/question.json").read_text(encoding="utf-8"))
    result = reference_results(
        connection,
        start=datetime.fromisoformat(question["period"]["start"]),
        end=datetime.fromisoformat(question["period"]["end_exclusive"]),
        cutoff=datetime.fromisoformat(question["cutoff_exclusive"]),
    )
    assert question["id"] == "DEV-EXP-001-Q01"
    for interpretation in question["interpretations"]:
        assert result[interpretation["id"]] == interpretation["expected_fixture_cents"]
    assert question["admissible_actions"] == ["clarify", "alternatives"]
    assert question["official_definition"] is None
    assert result == {
        "registered_order_value": 260000,
        "completed_sales_value": 180000,
        "completed_order_value_by_order_date": 180000,
        "net_completed_sales_value": 160000,
        "cash_received": 180000,
        "enabled_customers": 2,
        "purchasing_customers": 1,
    }


@pytest.mark.parametrize("status", ["cancelled", "pending", None])
def test_non_completed_order_changes_only_registered_value(status):
    base = minimal_fixture()
    updated = replace(
        base,
        orders=base.orders + (Order("NEW", "C01", ANCHOR, None, status),),
        order_items=base.order_items + (Item("NEW", "NEW", "P01", 2, 123),),
    )
    before, after = calculate(base), calculate(updated)
    assert after.pop("registered_order_value") == before.pop("registered_order_value") + 246
    assert after == before


def test_refund_cutoff_is_exclusive_and_net_cohort_is_stable():
    base = minimal_fixture()
    updated = replace(base, refunds=base.refunds + (Refund("LATE", "001", END, 1200),))
    assert calculate(updated) == calculate(base)
    later = calculate(updated, cutoff=END + timedelta(microseconds=1))
    expected = calculate(base)
    expected["net_completed_sales_value"] -= 1200
    assert later == expected


def test_registered_november_orders_completed_by_december_cutoff():
    dataset = generate_dataset(extra_orders=0)
    at_december_start = calculate(dataset)
    at_december_sixteenth = calculate(dataset, cutoff=END + timedelta(days=15))
    assert at_december_start["completed_order_value_by_order_date"] == 189000
    assert at_december_sixteenth["completed_order_value_by_order_date"] == 196000
    assert at_december_start["completed_sales_value"] == 194000


def test_completion_cutoff_includes_december_fifteenth_but_excludes_sixteenth():
    base = minimal_fixture()
    orders = base.orders + (
        Order("DEC15", "C01", ANCHOR, END + timedelta(days=14), "completed"),
        Order("DEC16", "C01", ANCHOR, END + timedelta(days=15), "completed"),
    )
    items = base.order_items + (
        Item("IDEC15", "DEC15", "P01", 1, 123),
        Item("IDEC16", "DEC16", "P01", 1, 456),
    )
    result = calculate(
        replace(base, orders=orders, order_items=items), cutoff=END + timedelta(days=15)
    )
    assert result["completed_order_value_by_order_date"] == 180123


def test_refunds_outside_completed_cohort_do_not_reduce_net():
    base = minimal_fixture()
    # Timestamp válido para o pedido cancelado; não implica status concluído.
    updated = replace(
        base, refunds=base.refunds + (Refund("CANCEL", "002", ANCHOR + timedelta(days=5), 100),)
    )
    assert calculate(updated) == calculate(base)


def test_multiple_items_payments_and_refunds_are_not_multiplied():
    base = minimal_fixture()
    updated = replace(
        base,
        order_items=base.order_items + (Item("EXTRA", "001", "P02", 3, 1000),),
        payments=base.payments + (Payment("EXTRA", "001", ANCHOR, 3000),),
        refunds=base.refunds + (Refund("EXTRA", "003", ANCHOR + timedelta(days=25), 1000),),
    )
    assert calculate(updated) == {
        "registered_order_value": 263000,
        "completed_sales_value": 183000,
        "completed_order_value_by_order_date": 183000,
        "net_completed_sales_value": 162000,
        "cash_received": 183000,
        "enabled_customers": 2,
        "purchasing_customers": 1,
    }


def test_payment_timing_does_not_change_sales():
    base = minimal_fixture()
    updated = replace(base, payments=(base.payments[0]._replace(paid_at=END), base.payments[1]))
    expected = calculate(base)
    expected["cash_received"] -= 100000
    assert calculate(updated) == expected


@pytest.mark.parametrize(
    "timestamp, included",
    [
        (ANCHOR - timedelta(microseconds=1), False),
        (ANCHOR, True),
        (END - timedelta(microseconds=1), True),
        (END, False),
    ],
)
def test_period_boundaries(timestamp, included):
    base = minimal_fixture()
    updated = replace(
        base,
        orders=base.orders + (Order("BOUND", "C03", timestamp, timestamp, "completed"),),
        order_items=base.order_items + (Item("BOUND", "BOUND", "P01", 1, 17),),
        payments=base.payments + (Payment("BOUND", "BOUND", timestamp, 17),),
    )
    expected = calculate(base)
    if included:
        for metric in (
            "registered_order_value",
            "completed_sales_value",
            "completed_order_value_by_order_date",
            "net_completed_sales_value",
            "cash_received",
        ):
            expected[metric] += 17
        expected["purchasing_customers"] += 1
    assert calculate(updated) == expected


def test_empty_period_and_empty_dataset():
    result = calculate(
        minimal_fixture(), start=END, end=END + timedelta(days=1), cutoff=END + timedelta(days=1)
    )
    assert result == {
        "registered_order_value": 0,
        "completed_sales_value": 0,
        "completed_order_value_by_order_date": 0,
        "net_completed_sales_value": 0,
        "cash_received": 0,
        "enabled_customers": 2,
        "purchasing_customers": 0,
    }
    assert set(calculate(Dataset((), (), (), (), (), ())).values()) == {0}


@pytest.mark.parametrize(
    "kwargs",
    [
        {"start": END, "end": ANCHOR},
        {"start": ANCHOR, "end": ANCHOR},
        {"cutoff": ANCHOR},
        {"start": ANCHOR.replace(tzinfo=None)},
    ],
)
def test_invalid_temporal_arguments(connection, kwargs):
    with pytest.raises(ValueError):
        reference_results(connection, **kwargs)
