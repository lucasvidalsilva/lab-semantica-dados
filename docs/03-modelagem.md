# 03 — Modelagem do domínio e dataset

## Escopo e grão

Empresa comercial fictícia; BRL, timestamps UTC e calendário de negócio UTC no MVP (não representar legislação fiscal ou contabilidade formal). Períodos usam intervalo fechado à esquerda e aberto à direita. Valores em centavos inteiros na geração; conversão explícita na apresentação. Nenhuma informação pessoal real.

| Tabela | Grão e campos essenciais |
|---|---|
| customers | customer_id, created_at, enabled (boolean nullable) |
| orders | order_id, customer_id, ordered_at, confirmed_at nullable, status nullable |
| order_items | item_id, order_id, product_id, quantity, unit_price_cents |
| products | product_id, category |
| payments | payment_id, order_id, paid_at, amount_cents |
| refunds | refund_id, order_id, refunded_at, amount_cents |

FKs válidas, IDs únicos, quantidades positivas, valores não negativos, status em `completed`, `cancelled`, `pending` ou NULL; confirmação obrigatória para `completed`. Não somar itens e pagamentos em um join de muitos-para-muitos: pré-agregar no grão correto. Não inferir status de NULL. Na fase 1, o total de devoluções por pedido não pode exceder o valor dos itens. Cada pedido precisa de ao menos um item. Confirmação não antecede registro; registro não antecede cadastro do cliente; pagamentos e devoluções não antecedem registro do pedido. Pagamentos não precisam coincidir com o valor dos itens, e devolução não determina status. São convenções sintéticas, sujeitas à revisão antes do congelamento.

## Glossário inicial (convenções fictícias)

- registered_order_value: soma dos itens de pedidos registrados no período, independentemente do status.
- completed_sales_value: soma dos itens dos pedidos concluídos, agrupados por confirmed_at no período.
- completed_order_value_by_order_date: soma dos itens dos pedidos registrados no período que foram concluídos antes do cutoff exclusivo; difere de agrupar pela data de confirmação.
- net_completed_sales_value: valor dos pedidos concluídos menos devoluções registradas até cutoff explícito, para a coorte confirmada no período; não é receita contábil reconhecida. Uma devolução posterior ao período pode modificar a coorte se o cutoff mudar.
- cash_received: pagamentos registrados no período, independentemente da data do pedido; não equivale a venda.
- enabled_customers: clientes com enabled TRUE no snapshot (não reconstruir estado histórico sem histórico).
- purchasing_customers: clientes distintos com pedido concluído confirmado no intervalo definido; janela de 90 dias quando explicitamente solicitada.

O termo genérico vendas não possui definição oficial no item ambíguo. Em itens determinados por regra, a regra institucional deve estar explícita no contexto B/C, nunca ser suposta retrospectivamente.

## Fixture mínima

Pedidos 001 (100000 centavos, concluído), 002 (50000, cancelado), 003 (80000, concluído, devolução 20000), 004 (30000, status NULL). Todos registrados em novembro de 2026; 001 e 003 confirmados nesse mês; devolução em 25/11, anterior ao cutoff exclusivo de 01/12/2026 UTC. Referências aritméticas: 260000, 180000 e 160000 centavos, verificadas localmente pelo oráculo SQL e pelos testes. Evidência em [fixture-reference.json](../experiments/exp-001/fixture-reference.json). Datas e demais linhas em `lab_semantica/data.py`.

## Geração e contraste

A fixture pequena é legível e validada. O gerador maior usa semente, versão e data âncora fixas; inclui compras e pagamentos em meses diferentes, devoluções posteriores, múltiplos pagamentos e itens, status desconhecidos e clientes habilitados sem compras. Os testes contrastivos e metamórficos verificam, entre outras relações, que adicionar pedido cancelado altera a soma registrada sem alterar vendas concluídas. A expansão padrão tem 107 pedidos: quatro da fixture, três contrastes fixos e cem pseudoaleatórios. Detalhes em [Reprodução](06-reproducao.md).

Exportar Parquet com schema explícito se houver utilidade; registrar hashes e versões. A comparação de hashes de arquivos não substitui validação lógica (metadados de formato podem variar). O oráculo SQL deve ser escrito e revisado independentemente do compilador da condição C. Não fornecer referências de avaliação aos modelos.
