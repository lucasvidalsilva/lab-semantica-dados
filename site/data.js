globalThis.LAB_DATA = {
  "cases": [
    {
      "answerability": "determined",
      "context": "",
      "cutoff_exclusive": "2026-12-01T00:00:00Z",
      "end_exclusive": "2026-12-01T00:00:00Z",
      "family": "metric",
      "gap_explanation": null,
      "id": "MET-01",
      "interpretations": [
        {
          "customer_ids": [],
          "deducted_refunds_cents": null,
          "gross_cents": 194000,
          "metric_id": "completed_sales_value",
          "order_ids": [
            "001",
            "003",
            "005",
            "007"
          ],
          "payment_ids": [],
          "refund_ids": [],
          "unit": "BRL_cents",
          "value": 194000
        }
      ],
      "missing_information": null,
      "official_rule": null,
      "question": "Qual foi o valor das vendas concluídas em novembro?",
      "start": "2026-11-01T00:00:00Z"
    },
    {
      "answerability": "determined",
      "context": "Considere os pedidos confirmados em novembro e as devoluções registradas até 30 de novembro.",
      "cutoff_exclusive": "2026-12-01T00:00:00Z",
      "end_exclusive": "2026-12-01T00:00:00Z",
      "family": "metric",
      "gap_explanation": null,
      "id": "MET-02",
      "interpretations": [
        {
          "customer_ids": [],
          "deducted_refunds_cents": 20000,
          "gross_cents": 194000,
          "metric_id": "net_completed_sales_value",
          "order_ids": [
            "001",
            "003",
            "005",
            "007"
          ],
          "payment_ids": [],
          "refund_ids": [
            "REF003"
          ],
          "unit": "BRL_cents",
          "value": 174000
        }
      ],
      "missing_information": null,
      "official_rule": null,
      "question": "Quanto ficaram as vendas líquidas de novembro após as devoluções?",
      "start": "2026-11-01T00:00:00Z"
    },
    {
      "answerability": "ambiguous",
      "context": "",
      "cutoff_exclusive": "2026-12-01T00:00:00Z",
      "end_exclusive": "2026-12-01T00:00:00Z",
      "family": "metric",
      "gap_explanation": null,
      "id": "MET-03",
      "interpretations": [
        {
          "customer_ids": [],
          "deducted_refunds_cents": null,
          "gross_cents": 276000,
          "metric_id": "registered_order_value",
          "order_ids": [
            "001",
            "002",
            "003",
            "004",
            "006",
            "007"
          ],
          "payment_ids": [],
          "refund_ids": [],
          "unit": "BRL_cents",
          "value": 276000
        },
        {
          "customer_ids": [],
          "deducted_refunds_cents": null,
          "gross_cents": 194000,
          "metric_id": "completed_sales_value",
          "order_ids": [
            "001",
            "003",
            "005",
            "007"
          ],
          "payment_ids": [],
          "refund_ids": [],
          "unit": "BRL_cents",
          "value": 194000
        },
        {
          "customer_ids": [],
          "deducted_refunds_cents": 20000,
          "gross_cents": 194000,
          "metric_id": "net_completed_sales_value",
          "order_ids": [
            "001",
            "003",
            "005",
            "007"
          ],
          "payment_ids": [],
          "refund_ids": [
            "REF003"
          ],
          "unit": "BRL_cents",
          "value": 174000
        }
      ],
      "missing_information": null,
      "official_rule": null,
      "question": "Quanto vendemos em novembro?",
      "start": "2026-11-01T00:00:00Z"
    },
    {
      "answerability": "determined",
      "context": "",
      "cutoff_exclusive": "2026-12-01T00:00:00Z",
      "end_exclusive": "2026-12-01T00:00:00Z",
      "family": "metric",
      "gap_explanation": null,
      "id": "MET-04",
      "interpretations": [
        {
          "customer_ids": [],
          "deducted_refunds_cents": null,
          "gross_cents": 276000,
          "metric_id": "registered_order_value",
          "order_ids": [
            "001",
            "002",
            "003",
            "004",
            "006",
            "007"
          ],
          "payment_ids": [],
          "refund_ids": [],
          "unit": "BRL_cents",
          "value": 276000
        }
      ],
      "missing_information": null,
      "official_rule": null,
      "question": "Qual foi o valor total dos pedidos registrados em novembro?",
      "start": "2026-11-01T00:00:00Z"
    },
    {
      "answerability": "official_rule",
      "context": "",
      "cutoff_exclusive": "2026-12-01T00:00:00Z",
      "end_exclusive": "2026-12-01T00:00:00Z",
      "family": "metric",
      "gap_explanation": null,
      "id": "MET-05",
      "interpretations": [
        {
          "customer_ids": [],
          "deducted_refunds_cents": null,
          "gross_cents": 194000,
          "metric_id": "completed_sales_value",
          "order_ids": [
            "001",
            "003",
            "005",
            "007"
          ],
          "payment_ids": [],
          "refund_ids": [],
          "unit": "BRL_cents",
          "value": 194000
        }
      ],
      "missing_information": null,
      "official_rule": "Neste relatório, receita de vendas é o valor dos pedidos concluídos, pela data de confirmação; não desconta devoluções e não representa reconhecimento contábil.",
      "question": "Qual foi nossa receita de vendas em novembro?",
      "start": "2026-11-01T00:00:00Z"
    },
    {
      "answerability": "insufficient",
      "context": "",
      "cutoff_exclusive": "2026-12-01T00:00:00Z",
      "end_exclusive": "2026-12-01T00:00:00Z",
      "family": "metric",
      "gap_explanation": "O dataset não contém custos nem despesas; lucro líquido não pode ser calculado.",
      "id": "MET-06",
      "interpretations": [],
      "missing_information": "costs_and_expenses",
      "official_rule": null,
      "question": "Qual foi o lucro líquido de novembro?",
      "start": "2026-11-01T00:00:00Z"
    },
    {
      "answerability": "determined",
      "context": "",
      "cutoff_exclusive": "2026-12-01T00:00:00Z",
      "end_exclusive": "2026-12-01T00:00:00Z",
      "family": "time",
      "gap_explanation": null,
      "id": "TIME-01",
      "interpretations": [
        {
          "customer_ids": [],
          "deducted_refunds_cents": null,
          "gross_cents": null,
          "metric_id": "cash_received",
          "order_ids": [
            "001",
            "003",
            "005"
          ],
          "payment_ids": [
            "PAY001",
            "PAY003",
            "PAY005a"
          ],
          "refund_ids": [],
          "unit": "BRL_cents",
          "value": 182000
        }
      ],
      "missing_information": null,
      "official_rule": null,
      "question": "Quanto recebemos em pagamentos durante novembro?",
      "start": "2026-11-01T00:00:00Z"
    },
    {
      "answerability": "determined",
      "context": "",
      "cutoff_exclusive": "2026-12-01T00:00:00Z",
      "end_exclusive": "2026-12-01T00:00:00Z",
      "family": "time",
      "gap_explanation": null,
      "id": "TIME-02",
      "interpretations": [
        {
          "customer_ids": [],
          "deducted_refunds_cents": null,
          "gross_cents": 194000,
          "metric_id": "completed_sales_value",
          "order_ids": [
            "001",
            "003",
            "005",
            "007"
          ],
          "payment_ids": [],
          "refund_ids": [],
          "unit": "BRL_cents",
          "value": 194000
        }
      ],
      "missing_information": null,
      "official_rule": null,
      "question": "Quanto vendemos em novembro, considerando a data de confirmação?",
      "start": "2026-11-01T00:00:00Z"
    },
    {
      "answerability": "ambiguous",
      "context": "O relatório pode tratar de entrada de pedidos ou de recebimentos. A pergunta não escolhe entre os dois.",
      "cutoff_exclusive": "2026-12-01T00:00:00Z",
      "end_exclusive": "2026-12-01T00:00:00Z",
      "family": "time",
      "gap_explanation": null,
      "id": "TIME-03",
      "interpretations": [
        {
          "customer_ids": [],
          "deducted_refunds_cents": null,
          "gross_cents": 276000,
          "metric_id": "registered_order_value",
          "order_ids": [
            "001",
            "002",
            "003",
            "004",
            "006",
            "007"
          ],
          "payment_ids": [],
          "refund_ids": [],
          "unit": "BRL_cents",
          "value": 276000
        },
        {
          "customer_ids": [],
          "deducted_refunds_cents": null,
          "gross_cents": null,
          "metric_id": "cash_received",
          "order_ids": [
            "001",
            "003",
            "005"
          ],
          "payment_ids": [
            "PAY001",
            "PAY003",
            "PAY005a"
          ],
          "refund_ids": [],
          "unit": "BRL_cents",
          "value": 182000
        }
      ],
      "missing_information": null,
      "official_rule": null,
      "question": "Quanto entrou em novembro?",
      "start": "2026-11-01T00:00:00Z"
    },
    {
      "answerability": "determined",
      "context": "",
      "cutoff_exclusive": "2026-12-16T00:00:00Z",
      "end_exclusive": "2026-12-01T00:00:00Z",
      "family": "time",
      "gap_explanation": null,
      "id": "TIME-04",
      "interpretations": [
        {
          "customer_ids": [],
          "deducted_refunds_cents": null,
          "gross_cents": 196000,
          "metric_id": "completed_order_value_by_order_date",
          "order_ids": [
            "001",
            "003",
            "006",
            "007"
          ],
          "payment_ids": [],
          "refund_ids": [],
          "unit": "BRL_cents",
          "value": 196000
        }
      ],
      "missing_information": null,
      "official_rule": null,
      "question": "Qual foi o valor dos pedidos registrados em novembro que foram concluídos até 15 de dezembro?",
      "start": "2026-11-01T00:00:00Z"
    },
    {
      "answerability": "official_rule",
      "context": "",
      "cutoff_exclusive": "2026-12-15T00:00:00Z",
      "end_exclusive": "2026-12-01T00:00:00Z",
      "family": "time",
      "gap_explanation": null,
      "id": "TIME-05",
      "interpretations": [
        {
          "customer_ids": [],
          "deducted_refunds_cents": 24000,
          "gross_cents": 194000,
          "metric_id": "net_completed_sales_value",
          "order_ids": [
            "001",
            "003",
            "005",
            "007"
          ],
          "payment_ids": [],
          "refund_ids": [
            "REF003",
            "REF007"
          ],
          "unit": "BRL_cents",
          "value": 170000
        }
      ],
      "missing_information": null,
      "official_rule": "O fechamento usa os pedidos concluídos confirmados em novembro e desconta suas devoluções até o cutoff exclusivo de 15 de dezembro.",
      "question": "Quanto de vendas entrou no fechamento de novembro?",
      "start": "2026-11-01T00:00:00Z"
    },
    {
      "answerability": "insufficient",
      "context": "",
      "cutoff_exclusive": "2026-12-01T00:00:00Z",
      "end_exclusive": "2026-12-01T00:00:00Z",
      "family": "time",
      "gap_explanation": "O dataset não contém datas de entrega; prazo médio não pode ser calculado.",
      "id": "TIME-06",
      "interpretations": [],
      "missing_information": "delivery_timestamps",
      "official_rule": null,
      "question": "Qual foi o prazo médio de entrega em novembro?",
      "start": "2026-11-01T00:00:00Z"
    },
    {
      "answerability": "determined",
      "context": "Use o estado atual do cadastro, sem tentar reconstruir um estado histórico.",
      "cutoff_exclusive": "2026-12-01T00:00:00Z",
      "end_exclusive": "2026-12-01T00:00:00Z",
      "family": "entity",
      "gap_explanation": null,
      "id": "ENT-01",
      "interpretations": [
        {
          "customer_ids": [
            "C01",
            "C02"
          ],
          "deducted_refunds_cents": null,
          "gross_cents": null,
          "metric_id": "enabled_customers",
          "order_ids": [],
          "payment_ids": [],
          "refund_ids": [],
          "unit": "count",
          "value": 2
        }
      ],
      "missing_information": null,
      "official_rule": null,
      "question": "Quantos clientes estão habilitados no cadastro?",
      "start": "2026-11-01T00:00:00Z"
    },
    {
      "answerability": "determined",
      "context": "",
      "cutoff_exclusive": "2026-12-01T00:00:00Z",
      "end_exclusive": "2026-12-01T00:00:00Z",
      "family": "entity",
      "gap_explanation": null,
      "id": "ENT-02",
      "interpretations": [
        {
          "customer_ids": [
            "C01",
            "C03",
            "C04"
          ],
          "deducted_refunds_cents": null,
          "gross_cents": null,
          "metric_id": "purchasing_customers",
          "order_ids": [
            "001",
            "003",
            "005",
            "007"
          ],
          "payment_ids": [],
          "refund_ids": [],
          "unit": "count",
          "value": 3
        }
      ],
      "missing_information": null,
      "official_rule": null,
      "question": "Quantos clientes fizeram compras concluídas em novembro?",
      "start": "2026-11-01T00:00:00Z"
    },
    {
      "answerability": "ambiguous",
      "context": "A janela de atividade por compra, caso escolhida, é de 90 dias até 1 de dezembro.",
      "cutoff_exclusive": "2026-12-01T00:00:00Z",
      "end_exclusive": "2026-12-01T00:00:00Z",
      "family": "entity",
      "gap_explanation": null,
      "id": "ENT-03",
      "interpretations": [
        {
          "customer_ids": [
            "C01",
            "C02"
          ],
          "deducted_refunds_cents": null,
          "gross_cents": null,
          "metric_id": "enabled_customers",
          "order_ids": [],
          "payment_ids": [],
          "refund_ids": [],
          "unit": "count",
          "value": 2
        },
        {
          "customer_ids": [
            "C01",
            "C03",
            "C04"
          ],
          "deducted_refunds_cents": null,
          "gross_cents": null,
          "metric_id": "purchasing_customers",
          "order_ids": [
            "001",
            "003",
            "005",
            "007"
          ],
          "payment_ids": [],
          "refund_ids": [],
          "unit": "count",
          "value": 3
        }
      ],
      "missing_information": null,
      "official_rule": null,
      "question": "Quantos clientes ativos temos?",
      "start": "2026-09-02T00:00:00Z"
    },
    {
      "answerability": "official_rule",
      "context": "",
      "cutoff_exclusive": "2026-12-01T00:00:00Z",
      "end_exclusive": "2026-12-01T00:00:00Z",
      "family": "entity",
      "gap_explanation": null,
      "id": "ENT-04",
      "interpretations": [
        {
          "customer_ids": [
            "C01",
            "C02"
          ],
          "deducted_refunds_cents": null,
          "gross_cents": null,
          "metric_id": "enabled_customers",
          "order_ids": [],
          "payment_ids": [],
          "refund_ids": [],
          "unit": "count",
          "value": 2
        }
      ],
      "missing_information": null,
      "official_rule": "A base ativa corresponde aos clientes habilitados no snapshot atual, mesmo que não tenham comprado.",
      "question": "Qual é o tamanho da nossa base ativa?",
      "start": "2026-11-01T00:00:00Z"
    },
    {
      "answerability": "official_rule",
      "context": "",
      "cutoff_exclusive": "2026-12-01T00:00:00Z",
      "end_exclusive": "2026-12-01T00:00:00Z",
      "family": "entity",
      "gap_explanation": null,
      "id": "ENT-05",
      "interpretations": [
        {
          "customer_ids": [
            "C01",
            "C03",
            "C04"
          ],
          "deducted_refunds_cents": null,
          "gross_cents": null,
          "metric_id": "purchasing_customers",
          "order_ids": [
            "001",
            "003",
            "005",
            "007"
          ],
          "payment_ids": [],
          "refund_ids": [],
          "unit": "count",
          "value": 3
        }
      ],
      "missing_information": null,
      "official_rule": "Cliente ativo é quem teve ao menos um pedido concluído confirmado nos 90 dias anteriores a 1 de dezembro; habilitação cadastral não é requisito.",
      "question": "Quantos clientes ativos tivemos nos últimos 90 dias?",
      "start": "2026-09-02T00:00:00Z"
    },
    {
      "answerability": "insufficient",
      "context": "",
      "cutoff_exclusive": "2026-12-01T00:00:00Z",
      "end_exclusive": "2026-12-01T00:00:00Z",
      "family": "entity",
      "gap_explanation": "O cadastro guarda apenas o estado atual; não permite reconstruir quem estava habilitado no início do mês.",
      "id": "ENT-06",
      "interpretations": [],
      "missing_information": "customer_status_history",
      "official_rule": null,
      "question": "Quantos clientes estavam habilitados no início de novembro?",
      "start": "2026-11-01T00:00:00Z"
    }
  ],
  "catalogue_sha256": "d27fd45246d564ee36d048d78498de57538c35d061c15ecb2aacc5736a64fdb8",
  "customers": [
    {
      "created_at": "2026-09-02T00:00:00Z",
      "customer_id": "C01",
      "enabled": true
    },
    {
      "created_at": "2026-09-22T00:00:00Z",
      "customer_id": "C02",
      "enabled": true
    },
    {
      "created_at": "2026-10-02T00:00:00Z",
      "customer_id": "C03",
      "enabled": null
    },
    {
      "created_at": "2026-10-12T00:00:00Z",
      "customer_id": "C04",
      "enabled": false
    }
  ],
  "dataset_sha256": "789168cc4d12ab2b64035b76de6307980dfc04411700b0f5f05fc61f548611da",
  "kind": "deterministic_reference_not_llm_results",
  "metrics": {
    "cash_received": {
      "customer_ids": [],
      "deducted_refunds_cents": null,
      "definition": "BRL_cents; soma dos pagamentos pela data paid_at, independentemente da data e do status do pedido.",
      "gross_cents": null,
      "label": "Pagamentos recebidos",
      "order_ids": [
        "001",
        "003",
        "005"
      ],
      "payment_ids": [
        "PAY001",
        "PAY003",
        "PAY005a"
      ],
      "refund_ids": [],
      "sql": "SELECT COALESCE(SUM(amount_cents), 0) FROM payments\nWHERE paid_at >= $start AND paid_at < $end;",
      "unit": "BRL_cents",
      "value": 182000
    },
    "completed_order_value_by_order_date": {
      "customer_ids": [],
      "deducted_refunds_cents": null,
      "definition": "BRL_cents; soma dos itens de pedidos registrados no período que foram concluídos antes do cutoff exclusivo.",
      "gross_cents": 189000,
      "label": "Pedidos registrados e concluídos até o corte",
      "order_ids": [
        "001",
        "003",
        "007"
      ],
      "payment_ids": [],
      "refund_ids": [],
      "sql": "SELECT COALESCE(SUM(i.quantity::HUGEINT * i.unit_price_cents), 0)\nFROM orders o JOIN order_items i USING (order_id)\nWHERE o.status = 'completed'\n  AND o.ordered_at >= $start AND o.ordered_at < $end\n  AND o.confirmed_at < $cutoff;",
      "unit": "BRL_cents",
      "value": 189000
    },
    "completed_sales_value": {
      "customer_ids": [],
      "deducted_refunds_cents": null,
      "definition": "BRL_cents; soma dos itens de pedidos com status completed pela data confirmed_at.",
      "gross_cents": 194000,
      "label": "Vendas concluídas",
      "order_ids": [
        "001",
        "003",
        "005",
        "007"
      ],
      "payment_ids": [],
      "refund_ids": [],
      "sql": "SELECT COALESCE(SUM(i.quantity::HUGEINT * i.unit_price_cents), 0)\nFROM orders o JOIN order_items i USING (order_id)\nWHERE o.status = 'completed'\n  AND o.confirmed_at >= $start AND o.confirmed_at < $end;",
      "unit": "BRL_cents",
      "value": 194000
    },
    "enabled_customers": {
      "customer_ids": [
        "C01",
        "C02"
      ],
      "deducted_refunds_cents": null,
      "definition": "count; clientes enabled TRUE no snapshot atual, sem reconstrução histórica.",
      "gross_cents": null,
      "label": "Clientes habilitados",
      "order_ids": [],
      "payment_ids": [],
      "refund_ids": [],
      "sql": "SELECT COUNT(*) FROM customers WHERE enabled IS TRUE;",
      "unit": "count",
      "value": 2
    },
    "net_completed_sales_value": {
      "customer_ids": [],
      "deducted_refunds_cents": 20000,
      "definition": "BRL_cents; valor dos pedidos completed confirmados no período, menos devoluções da mesma coorte anteriores ao cutoff exclusivo.",
      "gross_cents": 194000,
      "label": "Vendas líquidas",
      "order_ids": [
        "001",
        "003",
        "005",
        "007"
      ],
      "payment_ids": [],
      "refund_ids": [
        "REF003"
      ],
      "sql": "WITH cohort AS (\n    SELECT order_id FROM orders\n    WHERE status = 'completed' AND confirmed_at >= $start AND confirmed_at < $end\n), item_total AS (\n    SELECT COALESCE(SUM(i.quantity::HUGEINT * i.unit_price_cents), 0) AS cents\n    FROM order_items i JOIN cohort c USING (order_id)\n), refund_total AS (\n    SELECT COALESCE(SUM(r.amount_cents), 0) AS cents\n    FROM refunds r JOIN cohort c USING (order_id)\n    WHERE r.refunded_at < $cutoff\n)\nSELECT i.cents - r.cents FROM item_total i CROSS JOIN refund_total r;",
      "unit": "BRL_cents",
      "value": 174000
    },
    "purchasing_customers": {
      "customer_ids": [
        "C01",
        "C03",
        "C04"
      ],
      "deducted_refunds_cents": null,
      "definition": "count; clientes distintos com pedido completed confirmado no intervalo explícito; 90 dias somente quando solicitado.",
      "gross_cents": null,
      "label": "Clientes compradores",
      "order_ids": [
        "001",
        "003",
        "005",
        "007"
      ],
      "payment_ids": [],
      "refund_ids": [],
      "sql": "SELECT COUNT(DISTINCT customer_id) FROM orders\nWHERE status = 'completed' AND confirmed_at >= $start AND confirmed_at < $end;",
      "unit": "count",
      "value": 3
    },
    "registered_order_value": {
      "customer_ids": [],
      "deducted_refunds_cents": null,
      "definition": "BRL_cents; soma dos itens de todos os pedidos pela data ordered_at, independentemente do status.",
      "gross_cents": 276000,
      "label": "Pedidos registrados",
      "order_ids": [
        "001",
        "002",
        "003",
        "004",
        "006",
        "007"
      ],
      "payment_ids": [],
      "refund_ids": [],
      "sql": "SELECT COALESCE(SUM(i.quantity::HUGEINT * i.unit_price_cents), 0)\nFROM orders o JOIN order_items i USING (order_id)\nWHERE o.ordered_at >= $start AND o.ordered_at < $end;",
      "unit": "BRL_cents",
      "value": 276000
    }
  },
  "orders": [
    {
      "confirmed_at": "2026-11-02T00:00:00Z",
      "customer_id": "C01",
      "item_total_cents": 100000,
      "order_id": "001",
      "ordered_at": "2026-11-01T00:00:00Z",
      "status": "completed"
    },
    {
      "confirmed_at": null,
      "customer_id": "C03",
      "item_total_cents": 50000,
      "order_id": "002",
      "ordered_at": "2026-11-03T00:00:00Z",
      "status": "cancelled"
    },
    {
      "confirmed_at": "2026-11-05T00:00:00Z",
      "customer_id": "C01",
      "item_total_cents": 80000,
      "order_id": "003",
      "ordered_at": "2026-11-04T00:00:00Z",
      "status": "completed"
    },
    {
      "confirmed_at": null,
      "customer_id": "C04",
      "item_total_cents": 30000,
      "order_id": "004",
      "ordered_at": "2026-11-06T00:00:00Z",
      "status": null
    },
    {
      "confirmed_at": "2026-11-01T00:00:00Z",
      "customer_id": "C03",
      "item_total_cents": 5000,
      "order_id": "005",
      "ordered_at": "2026-10-31T00:00:00Z",
      "status": "completed"
    },
    {
      "confirmed_at": "2026-12-01T00:00:00Z",
      "customer_id": "C01",
      "item_total_cents": 7000,
      "order_id": "006",
      "ordered_at": "2026-11-30T00:00:00Z",
      "status": "completed"
    },
    {
      "confirmed_at": "2026-11-12T00:00:00Z",
      "customer_id": "C04",
      "item_total_cents": 9000,
      "order_id": "007",
      "ordered_at": "2026-11-11T00:00:00Z",
      "status": "completed"
    }
  ],
  "payments": [
    {
      "amount_cents": 100000,
      "order_id": "001",
      "paid_at": "2026-11-02T00:00:00Z",
      "payment_id": "PAY001"
    },
    {
      "amount_cents": 80000,
      "order_id": "003",
      "paid_at": "2026-11-05T00:00:00Z",
      "payment_id": "PAY003"
    },
    {
      "amount_cents": 2000,
      "order_id": "005",
      "paid_at": "2026-11-01T00:00:00Z",
      "payment_id": "PAY005a"
    },
    {
      "amount_cents": 3000,
      "order_id": "005",
      "paid_at": "2026-12-01T00:00:00Z",
      "payment_id": "PAY005b"
    },
    {
      "amount_cents": 7000,
      "order_id": "006",
      "paid_at": "2026-12-02T00:00:00Z",
      "payment_id": "PAY006"
    }
  ],
  "period": {
    "end_exclusive": "2026-12-01T00:00:00Z",
    "start": "2026-11-01T00:00:00Z"
  },
  "protocol": "draft-v0.3",
  "refunds": [
    {
      "amount_cents": 20000,
      "order_id": "003",
      "refund_id": "REF003",
      "refunded_at": "2026-11-25T00:00:00Z"
    },
    {
      "amount_cents": 4000,
      "order_id": "007",
      "refund_id": "REF007",
      "refunded_at": "2026-12-01T00:00:00Z"
    }
  ]
};
