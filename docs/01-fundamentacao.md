# 01 — Fundamentação conceitual

## 1. Delimitação

Uma pergunta em linguagem natural é uma expressão de uma intenção, não a especificação completa de uma operação analítica. Para responder, é preciso associar termos a entidades, métricas, filtros, períodos e unidades. Chamamos de **ambiguidade semântica na interpretação de dados** a existência de mais de uma interpretação materialmente distinta e plausível para uma expressão no contexto disponível. A expressão é descritiva, não o nome de um teorema ou uma descoberta original.

Distinguimos ambiguidade de erro de sintaxe, dado incompleto e impossibilidade de resposta. Podem coexistir, mas não são equivalentes. Uma definição institucional explícita pode resolver uma ambiguidade; um dado ausente pode continuar desconhecido mesmo com uma definição perfeita.

## 2. Antecedentes

Codd (1979) investigou extensões ao modelo relacional para incorporar significado [R01]. É antecedente histórico de modelagem semântica, não uma investigação de LLMs. O trabalho reforça a importância de representar o domínio, além de armazenar valores.

AmbiQT (2023) oferece mais de 3 mil casos de perguntas com duas traduções SQL plausíveis devido a ambiguidades lexicais ou estruturais [R02]. Isso justifica representar alternativas em vez de impor uma consulta única a toda pergunta.

PRACTIQ (2025) trata perguntas ambíguas e irrespondíveis em situações conversacionais, incluindo esclarecimentos e respostas úteis que consideram alternativas [R03]. Adotamos três ações explícitas: responder, esclarecer e declarar insuficiência; acrescentamos alternativas estruturadas como uma quarta opção.

CLARITY (2026) amplia a investigação para ambiguidades multifacetadas e comportamentos variados em interações [R04]. TIDE-Bench (2026) explora esclarecimentos encadeados e mudanças de intenção [R05]. São referências para evolução; o MVP não pretende reproduzir esses benchmarks.

O benchmark da dbt Labs de 2026 compara Text-to-SQL e camada semântica em condições específicas [R06]. É evidência industrial relevante, mas a autoria ligada à tecnologia exige cautela na extrapolação. Não adotaremos seus percentuais como resultados esperados.

VET (2026) investiga rastros verificáveis de execução para tornar a geração de SQL mais inspecionável [R07]. Inspirará o registro de evidências, sem replicar seu algoritmo. Estudos empresariais recentes de recuperação de schema e conhecimento [R08] motivam a separação entre estrutura e contexto; não justificam introduzir RAG no MVP.

## 3. Modelo conceitual do laboratório

Intenção → pergunta → interpretação → plano computacional → execução → resposta.

A avaliação distingue cinco aspectos, propostos aqui como organização prática (não framework acadêmico validado):

| Aspecto | Questão |
|---|---|
| Sintaxe | A consulta pode ser interpretada pelo motor? |
| Execução | O cálculo termina dentro das restrições? |
| Integridade | Os dados satisfazem as condições assumidas? |
| Semântica | A operação corresponde à definição pretendida? |
| Pragmática | A ação ou resposta atende à necessidade do usuário? |

Um resultado numérico coincidente não prova equivalência semântica. Dois SQLs diferentes podem implementar a mesma definição; uma mesma consulta pode produzir resultados corretos por coincidência em dados pouco discriminantes. Por isso combinamos referência numérica, identificação da métrica e fixtures contrastivas.

## 4. Taxonomia operacional

- Métrica: receita bruta, vendas concluídas ou valor líquido.
- Tempo: registro do pedido, confirmação, recebimento ou devolução.
- Entidade: cliente cadastrado habilitado ou cliente com compra recente.
- Granularidade: pedido, item, pagamento ou cliente.
- Conhecimento incompleto: status NULL não significa automaticamente não cancelado.
- Irrespondibilidade: lucro líquido sem dados suficientes sobre custos e despesas.

As três primeiras categorias são candidatas ao MVP. As demais entram como casos de controle ou backlog, não novos experimentos obrigatórios.

## 5. Contribuição pretendida

Um conjunto original, pequeno e auditável de exemplos em português, contextualizado em um domínio comercial sintético, com intervenção explícita sobre a representação do significado e avaliação reproduzível. Originalidade científica não estabelecida. Não se trata de revisão sistemática da literatura; fontes foram verificadas inicialmente por páginas bibliográficas e resumos, e a leitura integral fica como gate anterior ao congelamento.

Consulte [referências](referencias.md).
