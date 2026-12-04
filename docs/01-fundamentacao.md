# Fundamentação conceitual

## Delimitação

Uma pergunta em linguagem natural expressa uma intenção, não uma operação analítica completa. Para respondê-la, é preciso associar termos a entidades, métricas, filtros, períodos e unidades. Chamamos **ambiguidade semântica na interpretação de dados** a existência de mais de uma leitura materialmente distinta e plausível no contexto disponível. É uma descrição do fenômeno, não um teorema ou descoberta original.

Ambiguidade difere de erro de sintaxe e de dado ausente. Uma regra institucional explícita pode resolver a primeira; não pode criar custos ou datas de entrega que o dataset não contém.

## Antecedentes

Codd (1979) investigou como representar mais significado no modelo relacional [R01]. É antecedente de modelagem semântica, não uma investigação de LLMs ou Text-to-SQL.

AmbiQT (2023) reúne mais de 3 mil perguntas ambíguas, cada uma com duas traduções SQL plausíveis [R02]. PRACTIQ (2025) inclui perguntas ambíguas e irrespondíveis em situações conversacionais [R03]. Essas fontes motivam distinguir resposta, esclarecimento, alternativas e insuficiência. Não fornecem resultados sobre o desempenho de modelos neste laboratório.

## Modelo conceitual

Intenção → pergunta → interpretação → regra de negócio → SQL → resultado → resposta.

| Aspecto | Questão |
|---|---|
| Sintaxe | A consulta pode ser interpretada pelo motor? |
| Execução | O cálculo termina dentro das restrições? |
| Integridade | Os dados satisfazem as condições assumidas? |
| Semântica | A operação corresponde à definição pretendida? |
| Pragmática | A resposta atende à necessidade do usuário? |

Um resultado numérico coincidente não prova equivalência semântica. Dois SQLs distintos podem implementar a mesma definição; uma consulta inadequada pode acertar por coincidência. Por isso combinamos referência numérica, identificação da métrica e casos contrastivos.

## Taxonomia aplicada

- **Métrica:** pedidos registrados, vendas concluídas ou vendas líquidas.
- **Tempo:** criação, confirmação, pagamento ou corte de devolução.
- **Entidade:** cliente habilitado no cadastro ou comprador recente.
- **Grão:** pedido, item, pagamento ou cliente.
- **Conhecimento incompleto:** status NULL não significa cancelado nem concluído.
- **Irrespondibilidade:** lucro líquido sem custos e despesas.

O [resultado determinístico](08-resultados.md) cobre esses contrastes no comércio sintético. A [comparação A/B/C com LLM](02-metodologia.md) permanece uma extensão experimental sem coleta principal. Não há alegação de originalidade científica nem revisão sistemática da literatura.

Consulte as [fontes primárias](referencias.md).
