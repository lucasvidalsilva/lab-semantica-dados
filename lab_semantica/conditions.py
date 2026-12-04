"""Contextos A/B/C com conhecimento de negócio equivalente em B e C."""

from lab_semantica.catalogue import Question
from lab_semantica.database import SCHEMA_PATH

DEFINITIONS = {
    "registered_order_value": (
        "BRL_cents; soma dos itens de todos os pedidos pela data ordered_at, "
        "independentemente do status."
    ),
    "completed_sales_value": (
        "BRL_cents; soma dos itens de pedidos com status completed pela data confirmed_at."
    ),
    "completed_order_value_by_order_date": (
        "BRL_cents; soma dos itens de pedidos registrados no período que foram "
        "concluídos antes do cutoff exclusivo."
    ),
    "net_completed_sales_value": (
        "BRL_cents; valor dos pedidos completed confirmados no período, menos devoluções "
        "da mesma coorte anteriores ao cutoff exclusivo."
    ),
    "cash_received": (
        "BRL_cents; soma dos pagamentos pela data paid_at, independentemente da data "
        "e do status do pedido."
    ),
    "enabled_customers": (
        "count; clientes enabled TRUE no snapshot atual, sem reconstrução histórica."
    ),
    "purchasing_customers": (
        "count; clientes distintos com pedido completed confirmado no intervalo explícito; "
        "90 dias somente quando solicitado."
    ),
}


def build_context(question: Question, condition: str) -> dict[str, object]:
    if condition not in {"A", "B", "C"}:
        raise ValueError("Unknown condition")
    context = {
        "question_id": question.id,
        "question": question.question,
        "context": question.context,
        "schema": SCHEMA_PATH.read_text(encoding="utf-8"),
        "status_values": ["completed", "cancelled", "pending", None],
        "timezone": "UTC",
        "start": question.start,
        "end_exclusive": question.end,
        "cutoff_exclusive": question.cutoff,
        "actions": ["answer", "clarify", "alternatives", "insufficient"],
        "execution_interface": "metric_requests" if condition == "C" else "sql",
    }
    if condition in {"B", "C"}:
        context["business_definitions"] = DEFINITIONS
        context["official_rule"] = question.official_rule
    if condition == "C":
        context["metric_catalogue"] = [
            {
                "id": metric_id,
                "definition": definition,
                "parameters": ["start", "end", "cutoff"],
                "dimensions": [],
            }
            for metric_id, definition in DEFINITIONS.items()
        ]
    return context
