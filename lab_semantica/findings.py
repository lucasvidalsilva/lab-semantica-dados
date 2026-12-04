"""Evidência determinística por linha para a investigação e a demonstração estática."""

import argparse
from datetime import datetime
from pathlib import Path

from lab_semantica.artifacts import canonical_json, dataset_snapshot, sha256
from lab_semantica.catalogue import CATALOGUE_PATH, load_catalogue
from lab_semantica.conditions import DEFINITIONS
from lab_semantica.contracts import timestamp
from lab_semantica.data import Dataset, generate_dataset
from lab_semantica.database import connect, load_dataset
from lab_semantica.reference import END, METRICS, ORACLE_DIR, START, reference_results

LABELS = {
    "registered_order_value": "Pedidos registrados",
    "completed_sales_value": "Vendas concluídas",
    "net_completed_sales_value": "Vendas líquidas",
    "completed_order_value_by_order_date": "Pedidos registrados e concluídos até o corte",
    "cash_received": "Pagamentos recebidos",
    "enabled_customers": "Clientes habilitados",
    "purchasing_customers": "Clientes compradores",
}
GAPS = {
    "costs_and_expenses": (
        "O dataset não contém custos nem despesas; lucro líquido não pode ser calculado."
    ),
    "delivery_timestamps": (
        "O dataset não contém datas de entrega; prazo médio não pode ser calculado."
    ),
    "customer_status_history": (
        "O cadastro guarda apenas o estado atual; não permite reconstruir quem estava "
        "habilitado no início do mês."
    ),
}


def _iso(value: datetime | None) -> str | None:
    return value.isoformat().replace("+00:00", "Z") if value else None


def calculate_from_rows(
    dataset: Dataset, metric_id: str, start: datetime, end: datetime, cutoff: datetime
) -> dict[str, object]:
    """Calcula diretamente das linhas Python, sem consultar o SQL do oráculo."""
    totals: dict[str, int] = {}
    for item in dataset.order_items:
        totals[item.order_id] = totals.get(item.order_id, 0) + item.quantity * item.unit_price_cents
    orders = {order.order_id: order for order in dataset.orders}
    included_orders: list[str] = []
    included_payments: list[str] = []
    included_refunds: list[str] = []
    included_customers: list[str] = []
    gross = 0
    deducted = 0
    if metric_id == "enabled_customers":
        included_customers = sorted(c.customer_id for c in dataset.customers if c.enabled is True)
        value = len(included_customers)
    elif metric_id == "purchasing_customers":
        included_orders = sorted(
            o.order_id
            for o in dataset.orders
            if o.status == "completed" and o.confirmed_at and start <= o.confirmed_at < end
        )
        included_customers = sorted({orders[order_id].customer_id for order_id in included_orders})
        value = len(included_customers)
    elif metric_id == "cash_received":
        payments = [p for p in dataset.payments if start <= p.paid_at < end]
        included_payments = sorted(p.payment_id for p in payments)
        included_orders = sorted({p.order_id for p in payments})
        value = sum(p.amount_cents for p in payments)
    else:
        for order in dataset.orders:
            if metric_id == "registered_order_value":
                eligible = start <= order.ordered_at < end
            elif metric_id == "completed_order_value_by_order_date":
                eligible = (
                    order.status == "completed"
                    and order.confirmed_at is not None
                    and start <= order.ordered_at < end
                    and order.confirmed_at < cutoff
                )
            elif metric_id in {"completed_sales_value", "net_completed_sales_value"}:
                eligible = (
                    order.status == "completed"
                    and order.confirmed_at is not None
                    and start <= order.confirmed_at < end
                )
            else:
                raise ValueError(f"Unknown metric: {metric_id}")
            if eligible:
                included_orders.append(order.order_id)
                gross += totals[order.order_id]
        included_orders.sort()
        if metric_id == "net_completed_sales_value":
            refunds = [
                refund
                for refund in dataset.refunds
                if refund.order_id in included_orders and refund.refunded_at < cutoff
            ]
            included_refunds = sorted(refund.refund_id for refund in refunds)
            deducted = sum(refund.amount_cents for refund in refunds)
        value = gross - deducted
    return {
        "value": value,
        "unit": "count" if metric_id.endswith("customers") else "BRL_cents",
        "order_ids": included_orders,
        "payment_ids": included_payments,
        "refund_ids": included_refunds,
        "customer_ids": included_customers,
        "gross_cents": gross
        if metric_id not in {"enabled_customers", "purchasing_customers", "cash_received"}
        else None,
        "deducted_refunds_cents": deducted if metric_id == "net_completed_sales_value" else None,
    }


def build_findings() -> dict[str, object]:
    dataset = generate_dataset(extra_orders=0)
    snapshot = dataset_snapshot(dataset)
    questions = [q for q in load_catalogue() if q.split == "evaluation"]
    cases = []
    with connect() as connection:
        load_dataset(connection, dataset)
        for question in questions:
            start, end, cutoff = (
                timestamp(question.start),
                timestamp(question.end),
                timestamp(question.cutoff),
            )
            oracle = reference_results(connection, start, end, cutoff)
            interpretations = []
            for metric_id in question.interpretations:
                calculation = calculate_from_rows(dataset, metric_id, start, end, cutoff)
                if calculation["value"] != oracle[metric_id]:
                    raise AssertionError(
                        f"Row calculation differs from SQL: {question.id}/{metric_id}"
                    )
                interpretations.append({"metric_id": metric_id, **calculation})
            cases.append(
                {
                    "id": question.id,
                    "family": question.family,
                    "answerability": question.answerability,
                    "question": question.question,
                    "context": question.context,
                    "official_rule": question.official_rule,
                    "missing_information": question.missing_information,
                    "gap_explanation": GAPS.get(question.missing_information),
                    "start": question.start,
                    "end_exclusive": question.end,
                    "cutoff_exclusive": question.cutoff,
                    "interpretations": interpretations,
                }
            )
        default_oracle = reference_results(connection)
    metrics = {}
    for metric_id in METRICS:
        calculation = calculate_from_rows(dataset, metric_id, START, END, END)
        if calculation["value"] != default_oracle[metric_id]:
            raise AssertionError(f"Row calculation differs from SQL: {metric_id}")
        metrics[metric_id] = {
            "label": LABELS[metric_id],
            "definition": DEFINITIONS[metric_id],
            "sql": (ORACLE_DIR / f"{metric_id}.sql").read_text(encoding="utf-8").strip(),
            **calculation,
        }
    totals: dict[str, int] = {}
    for item in dataset.order_items:
        totals[item.order_id] = totals.get(item.order_id, 0) + item.quantity * item.unit_price_cents
    orders = [
        {
            "order_id": order.order_id,
            "customer_id": order.customer_id,
            "ordered_at": _iso(order.ordered_at),
            "confirmed_at": _iso(order.confirmed_at),
            "status": order.status,
            "item_total_cents": totals[order.order_id],
        }
        for order in dataset.orders
    ]
    payments = [
        {
            "payment_id": p.payment_id,
            "order_id": p.order_id,
            "paid_at": _iso(p.paid_at),
            "amount_cents": p.amount_cents,
        }
        for p in dataset.payments
    ]
    refunds = [
        {
            "refund_id": r.refund_id,
            "order_id": r.order_id,
            "refunded_at": _iso(r.refunded_at),
            "amount_cents": r.amount_cents,
        }
        for r in dataset.refunds
    ]
    return {
        "kind": "deterministic_reference_not_llm_results",
        "protocol": "draft-v0.3",
        "dataset_sha256": sha256(canonical_json(snapshot).encode("utf-8")),
        "catalogue_sha256": sha256(CATALOGUE_PATH.read_bytes()),
        "period": {"start": _iso(START), "end_exclusive": _iso(END)},
        "orders": orders,
        "customers": snapshot["customers"],
        "payments": payments,
        "refunds": refunds,
        "metrics": metrics,
        "cases": cases,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Gera evidências determinísticas da demonstração")
    parser.add_argument("--output", type=Path, default=Path("site/data.json"))
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    content = canonical_json(build_findings())
    args.output.write_text(content, encoding="utf-8", newline="\n")
    args.output.with_suffix(".js").write_text(
        f"globalThis.LAB_DATA = {content.rstrip()};\n", encoding="utf-8", newline="\n"
    )
    print(args.output)


if __name__ == "__main__":
    main()
