"""Linhas tipadas e geração determinística, independente do SQL de referência."""

from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from random import Random
from typing import NamedTuple

GENERATOR_VERSION = "1"
DEFAULT_SEED = 202611
ANCHOR = datetime(2026, 11, 1, tzinfo=UTC)


class Customer(NamedTuple):
    customer_id: str
    created_at: datetime
    enabled: bool | None


class Product(NamedTuple):
    product_id: str
    category: str


class Order(NamedTuple):
    order_id: str
    customer_id: str
    ordered_at: datetime
    confirmed_at: datetime | None
    status: str | None


class Item(NamedTuple):
    item_id: str
    order_id: str
    product_id: str
    quantity: int
    unit_price_cents: int


class Payment(NamedTuple):
    payment_id: str
    order_id: str
    paid_at: datetime
    amount_cents: int


class Refund(NamedTuple):
    refund_id: str
    order_id: str
    refunded_at: datetime
    amount_cents: int


@dataclass(frozen=True)
class Dataset:
    customers: tuple[Customer, ...]
    products: tuple[Product, ...]
    orders: tuple[Order, ...]
    order_items: tuple[Item, ...]
    payments: tuple[Payment, ...]
    refunds: tuple[Refund, ...]


def minimal_fixture() -> Dataset:
    """Expectativas manuais de EXP-001: 260000, 180000 e 160000 centavos."""
    return Dataset(
        customers=(
            Customer("C01", ANCHOR - timedelta(days=60), True),
            Customer("C02", ANCHOR - timedelta(days=40), True),
            Customer("C03", ANCHOR - timedelta(days=30), None),
            Customer("C04", ANCHOR - timedelta(days=20), False),
        ),
        products=(Product("P01", "hardware"), Product("P02", "accessories")),
        orders=(
            Order("001", "C01", ANCHOR, ANCHOR + timedelta(days=1), "completed"),
            Order("002", "C03", ANCHOR + timedelta(days=2), None, "cancelled"),
            Order(
                "003", "C01", ANCHOR + timedelta(days=3), ANCHOR + timedelta(days=4), "completed"
            ),
            Order("004", "C04", ANCHOR + timedelta(days=5), None, None),
        ),
        order_items=(
            Item("I001", "001", "P01", 1, 100000),
            Item("I002", "002", "P01", 1, 50000),
            Item("I003", "003", "P02", 1, 80000),
            Item("I004", "004", "P02", 1, 30000),
        ),
        payments=(
            Payment("PAY001", "001", ANCHOR + timedelta(days=1), 100000),
            Payment("PAY003", "003", ANCHOR + timedelta(days=4), 80000),
        ),
        refunds=(Refund("REF003", "003", ANCHOR + timedelta(days=24), 20000),),
    )


def generate_dataset(seed: int = DEFAULT_SEED, extra_orders: int = 100) -> Dataset:
    """Fixture + três contrastes fixos + extra_orders pedidos pseudoaleatórios."""
    if extra_orders < 0:
        raise ValueError("extra_orders must be non-negative")
    base = minimal_fixture()
    orders = list(base.orders)
    items = list(base.order_items)
    payments = list(base.payments)
    refunds = list(base.refunds)
    # Registro fora da coorte; confirmação dentro; dois itens e dois pagamentos.
    orders.append(Order("005", "C03", ANCHOR - timedelta(days=1), ANCHOR, "completed"))
    items.extend((Item("I005a", "005", "P01", 2, 1000), Item("I005b", "005", "P02", 1, 3000)))
    payments.extend(
        (
            Payment("PAY005a", "005", ANCHOR, 2000),
            Payment("PAY005b", "005", ANCHOR + timedelta(days=30), 3000),
        )
    )
    # Registro dentro; confirmação exatamente no limite superior.
    orders.append(
        Order("006", "C01", ANCHOR + timedelta(days=29), ANCHOR + timedelta(days=30), "completed")
    )
    items.append(Item("I006", "006", "P01", 1, 7000))
    payments.append(Payment("PAY006", "006", ANCHOR + timedelta(days=31), 7000))
    # Devolução exatamente no cutoff inicial: só afeta cutoffs posteriores.
    orders.append(
        Order("007", "C04", ANCHOR + timedelta(days=10), ANCHOR + timedelta(days=11), "completed")
    )
    items.append(Item("I007", "007", "P02", 1, 9000))
    refunds.append(Refund("REF007", "007", ANCHOR + timedelta(days=30), 4000))
    rng = Random(seed)
    for index in range(8, 8 + extra_orders):
        order_id = f"{index:03d}"
        ordered_at = ANCHOR + timedelta(days=rng.randrange(-20, 50))
        status = ("completed", "cancelled", "pending", None)[rng.randrange(4)]
        confirmed_at = (
            ordered_at + timedelta(days=rng.randrange(4)) if status == "completed" else None
        )
        orders.append(
            Order(
                order_id, ("C01", "C03", "C04")[rng.randrange(3)], ordered_at, confirmed_at, status
            )
        )
        total = 0
        for item_index in range(1, rng.randrange(2, 5)):
            quantity, price = rng.randrange(1, 5), rng.randrange(0, 50001)
            items.append(
                Item(
                    f"I{order_id}-{item_index}",
                    order_id,
                    ("P01", "P02")[rng.randrange(2)],
                    quantity,
                    price,
                )
            )
            total += quantity * price
        if confirmed_at is not None:
            first = total // 2
            payments.extend(
                (
                    Payment(f"PAY{order_id}a", order_id, confirmed_at, first),
                    Payment(
                        f"PAY{order_id}b",
                        order_id,
                        confirmed_at + timedelta(days=15),
                        total - first,
                    ),
                )
            )
            refunds.append(
                Refund(
                    f"REF{order_id}",
                    order_id,
                    confirmed_at + timedelta(days=20),
                    rng.randrange(total + 1),
                )
            )
    return Dataset(
        base.customers, base.products, tuple(orders), tuple(items), tuple(payments), tuple(refunds)
    )
