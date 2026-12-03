from dataclasses import replace
from datetime import timedelta

import duckdb
import pytest

from lab_semantica.data import ANCHOR, Item, Refund, minimal_fixture
from lab_semantica.database import connect, load_dataset, validate_integrity


@pytest.mark.parametrize(
    "mutation",
    [
        lambda d: replace(d, customers=d.customers + (d.customers[0],)),
        lambda d: replace(d, orders=(d.orders[0]._replace(customer_id="missing"),) + d.orders[1:]),
        lambda d: replace(
            d, order_items=(d.order_items[0]._replace(product_id="missing"),) + d.order_items[1:]
        ),
        lambda d: replace(
            d, order_items=(d.order_items[0]._replace(order_id="missing"),) + d.order_items[1:]
        ),
        lambda d: replace(
            d, order_items=(d.order_items[0]._replace(quantity=0),) + d.order_items[1:]
        ),
        lambda d: replace(
            d, order_items=(d.order_items[0]._replace(unit_price_cents=-1),) + d.order_items[1:]
        ),
        lambda d: replace(d, orders=(d.orders[0]._replace(status="unknown"),) + d.orders[1:]),
        lambda d: replace(d, orders=(d.orders[0]._replace(confirmed_at=None),) + d.orders[1:]),
        lambda d: replace(
            d,
            orders=(d.orders[0]._replace(confirmed_at=ANCHOR - timedelta(days=1)),) + d.orders[1:],
        ),
        lambda d: replace(d, payments=(d.payments[0]._replace(amount_cents=-1),) + d.payments[1:]),
        lambda d: replace(d, refunds=(d.refunds[0]._replace(amount_cents=-1),)),
        lambda d: replace(d, refunds=(d.refunds[0]._replace(order_id="missing"),)),
        lambda d: replace(
            d, payments=(d.payments[0]._replace(order_id="missing"),) + d.payments[1:]
        ),
    ],
)
def test_schema_rejects_invalid_rows_and_rolls_back(mutation):
    with connect() as database:
        with pytest.raises(duckdb.ConstraintException):
            load_dataset(database, mutation(minimal_fixture()))
        assert database.execute("SHOW TABLES").fetchall() == []


@pytest.mark.parametrize(
    "mutation, reason",
    [
        (lambda d: replace(d, order_items=d.order_items[1:]), "order_without_items"),
        (
            lambda d: replace(
                d,
                refunds=d.refunds + (Refund("EXCESS", "003", ANCHOR + timedelta(days=26), 60001),),
            ),
            "excess_refunds",
        ),
        (
            lambda d: replace(
                d,
                customers=(d.customers[0]._replace(created_at=ANCHOR + timedelta(days=1)),)
                + d.customers[1:],
            ),
            "order_before_customer",
        ),
        (
            lambda d: replace(
                d,
                payments=(d.payments[0]._replace(paid_at=ANCHOR - timedelta(days=1)),)
                + d.payments[1:],
            ),
            "payment_before_order",
        ),
        (
            lambda d: replace(d, refunds=(d.refunds[0]._replace(refunded_at=ANCHOR),)),
            "refund_before_order",
        ),
    ],
)
def test_cross_table_validation_and_rollback(mutation, reason):
    with connect() as database:
        with pytest.raises(ValueError, match=reason):
            load_dataset(database, mutation(minimal_fixture()))
        assert database.execute("SHOW TABLES").fetchall() == []


def test_equal_refunds_and_zero_prices_are_valid():
    base = minimal_fixture()
    dataset = replace(
        base,
        refunds=(base.refunds[0]._replace(amount_cents=80000),),
        order_items=base.order_items + (Item("FREE", "001", "P01", 1, 0),),
    )
    with connect() as database:
        load_dataset(database, dataset)
        validate_integrity(database)


def test_null_status_and_boolean_are_preserved(connection):
    assert connection.execute("SELECT status FROM orders WHERE order_id = '004'").fetchone() == (
        None,
    )
    assert connection.execute(
        "SELECT enabled FROM customers WHERE customer_id = 'C03'"
    ).fetchone() == (None,)


def test_integer_arithmetic_does_not_overflow_bigint_intermediate():
    base = minimal_fixture()
    dataset = replace(
        base, order_items=(Item("I001", "001", "P01", 2, 2**62),) + base.order_items[1:]
    )
    from lab_semantica.reference import reference_results

    with connect() as database:
        load_dataset(database, dataset)
        assert reference_results(database)["registered_order_value"] == 2**63 + 160000
