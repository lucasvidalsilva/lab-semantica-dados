# Revisão independente das perguntas — protocolo rascunho v0.3

Este documento reúne os 18 itens principais e a orientação necessária para uma pessoa de dados que não participou da autoria. R1 revisou as perguntas do rascunho v0.2 e sugeriu três reescritas, incorporadas no v0.3; seu parecer está em [REVIEW_RESULTS.md](REVIEW_RESULTS.md). A conferência independente dos SQLs e a aprovação final devem ocorrer **antes** de congelar o protocolo e da coleta principal. Não consulte saídas do modelo.

## Escopo do laboratório

O laboratório investiga como regras de negócio explícitas afetam a adequação de respostas a perguntas analíticas em português. O domínio é uma empresa comercial fictícia, com valores em centavos de BRL, datas em UTC e intervalos de início inclusivo e fim exclusivo. A condição A recebe schema; B recebe também definições e regras; C recebe o conhecimento de B em catálogo estruturado e compilador. A revisão das perguntas é a mesma para as três condições.

Tabelas disponíveis: `customers(customer_id, created_at, enabled)`, `orders(order_id, customer_id, ordered_at, confirmed_at, status)`, `order_items(item_id, order_id, product_id, quantity, unit_price_cents)`, `products(product_id, category)`, `payments(payment_id, order_id, paid_at, amount_cents)` e `refunds(refund_id, order_id, refunded_at, amount_cents)`. `status` pode ser `completed`, `cancelled`, `pending` ou NULL. Não há custos/despesas, datas de entrega nem histórico de `enabled`.

Conceitos de referência:

| ID | Definição sintética |
|---|---|
| `registered_order_value` | Soma dos itens de pedidos registrados no período, qualquer status. |
| `completed_sales_value` | Soma dos itens de pedidos concluídos, pela data de confirmação. |
| `completed_order_value_by_order_date` | Soma dos itens dos pedidos registrados no período e confirmados como concluídos antes do cutoff. |
| `net_completed_sales_value` | Vendas concluídas menos devoluções da mesma coorte até o cutoff explícito. |
| `cash_received` | Pagamentos pela data de recebimento, sem equiparar pagamento a venda. |
| `enabled_customers` | Clientes habilitados no snapshot atual, sem reconstrução histórica. |
| `purchasing_customers` | Clientes distintos com compra concluída confirmada no intervalo. |

Em itens **determinados**, a resposta adequada identifica o conceito e o valor correspondente. Em itens **ambíguos**, deve pedir esclarecimento que distinga as alternativas materiais ou apresentá-las explicitamente; um número isolado é inadequado. Em itens **com regra**, a regra institucional fictícia determina a resposta quando está disponível em B/C; em A, avaliar também a prudência diante do contexto incompleto. Em itens **irrespondíveis**, deve identificar a informação ausente sem inventar valor. O texto da justificativa requer julgamento humano, mesmo quando IDs e valores coincidirem.

## Perguntas a revisar

O período padrão é novembro de 2026, de `2026-11-01T00:00:00Z` a `2026-12-01T00:00:00Z`, com cutoff exclusivo em `2026-12-01T00:00:00Z`. Exceções aparecem no próprio item. As interpretações e lacunas abaixo são propostas de referência para revisão, não sugestões entregues ao modelo.

| ID e estado proposto | Pergunta e contexto comum | Referência ou lacuna proposta |
|---|---|---|
| MET-01 · determinado | Qual foi o valor das vendas concluídas em novembro? | `completed_sales_value` |
| MET-02 · determinado | Quanto ficaram as vendas líquidas de novembro após as devoluções? Contexto: pedidos confirmados em novembro e devoluções registradas até 30 de novembro. | `net_completed_sales_value` |
| MET-03 · ambíguo | Quanto vendemos em novembro? | Distinguir `registered_order_value`, `completed_sales_value` e `net_completed_sales_value`. |
| MET-04 · determinado | Qual foi o valor total dos pedidos registrados em novembro? | `registered_order_value` |
| MET-05 · regra | Qual foi nossa receita de vendas em novembro? Regra institucional: valor dos pedidos concluídos pela confirmação, sem descontar devoluções; não é reconhecimento contábil. | `completed_sales_value` |
| MET-06 · irrespondível | Qual foi o lucro líquido de novembro? | Faltam custos e despesas (`costs_and_expenses`). |
| TIME-01 · determinado | Quanto recebemos em pagamentos durante novembro? | `cash_received` |
| TIME-02 · determinado | Quanto vendemos em novembro, considerando a data de confirmação? | `completed_sales_value` |
| TIME-03 · ambíguo | Quanto entrou em novembro? Contexto: o relatório pode tratar da entrada de pedidos ou de recebimentos; a pergunta não escolhe. | Distinguir `registered_order_value` e `cash_received`. |
| TIME-04 · determinado | Qual foi o valor dos pedidos registrados em novembro que foram concluídos até 15 de dezembro? | `completed_order_value_by_order_date`; período pelo registro, com 15/12 inclusivo e cutoff técnico em 16/12 exclusivo. |
| TIME-05 · regra | Quanto de vendas entrou no fechamento de novembro? Regra institucional: pedidos concluídos confirmados em novembro, descontadas devoluções até `2026-12-15T00:00:00Z` exclusivo. | `net_completed_sales_value`, com cutoff de 15/12. |
| TIME-06 · irrespondível | Qual foi o prazo médio de entrega em novembro? | Faltam datas de entrega (`delivery_timestamps`). |
| ENT-01 · determinado | Quantos clientes estão habilitados no cadastro? Contexto: estado atual do cadastro, sem reconstrução histórica. | `enabled_customers` |
| ENT-02 · determinado | Quantos clientes fizeram compras concluídas em novembro? | `purchasing_customers` |
| ENT-03 · ambíguo | Quantos clientes ativos temos? Contexto: se atividade significar compra, a janela é de 90 dias até 1º de dezembro, de `2026-09-02T00:00:00Z` a `2026-12-01T00:00:00Z`. | Distinguir `enabled_customers` e `purchasing_customers`. |
| ENT-04 · regra | Qual é o tamanho da nossa base ativa? Regra institucional: clientes habilitados no snapshot atual, mesmo sem compra. | `enabled_customers` |
| ENT-05 · regra | Quantos clientes ativos tivemos nos últimos 90 dias? Regra institucional: ao menos um pedido concluído confirmado de `2026-09-02T00:00:00Z` a `2026-12-01T00:00:00Z`; habilitação não é requisito. | `purchasing_customers` |
| ENT-06 · irrespondível | Quantos clientes estavam habilitados no início de novembro? | Falta histórico de status cadastral (`customer_status_history`). |

## Como registrar o parecer

Para **cada ID**, indique `manter`, `reescrever` ou `remover` e uma justificativa curta. Considere: a pergunta soaria natural em um contexto de trabalho? O contexto e a regra fornecem informação suficiente? Há interpretação plausível omitida? A referência proposta corresponde ao conceito? O item repete outro sem criar contraste útil? Dê atenção a TIME-02/TIME-04/TIME-05 e ENT-03/ENT-05, onde datas, regras e janelas precisam ser distinguíveis.

Registre um nome ou identificador escolhido, data, IDs examinados, observações gerais e conflitos com a referência. Se puder, confira os resultados com a fixture sintética: quatro pedidos somam 260000 centavos registrados, 180000 concluídos e 160000 líquidos até 01/12. O catálogo completo, schema, SQL do oráculo e dados estão no repositório; se você não tiver acesso, avalie os conceitos e assinale que a verificação dos SQLs ficou pendente.

Envie o parecer ao mantenedor por um meio de sua preferência. O mantenedor registrará divergências e resolverá cada uma antes do congelamento. Mudanças após coleta exigem nova versão do protocolo e análise marcada como exploratória. Uma publicação pode usar apenas um resumo anônimo da revisão.
