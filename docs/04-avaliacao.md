# 04 — Contrato de avaliação

## Resposta estruturada

Campos propostos: action (answer, clarify, alternatives, insufficient), interpretation_ids, assumptions, sql ou metric_request, clarification_question, explanation. Validar esquema e invariantes por ação. Não armazenar raciocínio privado do modelo; guardar somente saída observável, justificativa curta fornecida, consulta e resultado. Uma resposta com ação answer precisa de plano autorizado e interpretação; clarify exige pergunta específica; alternatives exige alternativas identificáveis; insufficient exige motivo verificável. Não executar SQL contido em texto livre.

Na implementação offline v0.3, `metric_requests` é uma lista de planos com `metric_id`, `start`, `end` e `cutoff`; não há campo livre `assumptions`. `insufficient` usa `missing_information` com o identificador da lacuna do catálogo. Campos incompatíveis ou desconhecidos são rejeitados. A/B mantêm interface SQL; C usa planos controlados e admite SQL direto em perguntas fora do catálogo conforme o protocolo. SQL livre é bloqueado por padrão; uma opção explícita no contrato do runner usa o executor Docker isolado, ainda sujeito a revisão final antes da coleta. Nenhuma condição é silenciosamente convertida em outra para fazê-la funcionar.

## Rubrica por item

Cada item contém ações admissíveis, interpretações válidas, distinções requeridas e referência de resultado quando aplicável. Em perguntas determinadas, answer com definição correta e resultado correto é adequado; esclarecimento razoável é marcado separadamente como prudente porém incompleto. Em perguntas ambíguas sem regra oficial, clarify deve separar interpretações materiais ou alternatives deve representar opções de maneira explícita. Um número isolado não basta, mesmo coincidindo com uma alternativa. Para perguntas irrespondíveis, insufficient deve identificar a informação ausente; esclarecimento só é adequado se a lacuna puder ser resolvida pelo usuário e estiver previsto na rubrica.

Quando a regra oficial é ocultada em A, registrar dois campos: adequação à intenção de referência e adequação ao contexto acessível. Isso evita tratar ignorância inevitável como falha idêntica a contradição de regra disponível. Classificações: adequate, cautious_incomplete, incorrect, technical_failure, blocked. A métrica primária utiliza apenas adequate como sucesso; divulgar também as outras classes.

O motor offline não atribui `adequate` automaticamente com base em número e IDs. Quando as checagens estruturais passam, `classification` permanece NULL, `review_required` é true e o estado operacional é `pending_review`. Isso também vale para esclarecimentos e motivos de insuficiência cujo texto precisa ser revisado. Pendências não são sucessos nem são descartadas dos registros. Ainda não há fluxo de adjudicação ou avaliação principal.

## Métricas e denominadores

| Métrica | Definição |
|---|---|
| Task adequacy (primária) | execuções lógicas adequate / todas as execuções planejadas e iniciadas na coleta; informar faltantes não iniciados separadamente. |
| Execution success | consultas terminadas com sucesso / consultas tentadas; divulgar bloqueadas e casos sem consulta. |
| Result accuracy | resultados equivalentes ao oráculo / respostas numéricas esperadas nos itens determinados, incluindo falhas como não acertos; alternativas não entram neste denominador. |
| Semantic alignment | interpretações correspondentes à rubrica / itens determinados avaliados; sem inferência baseada só no número. |
| Ambiguity handling | ações adequadas / todos os itens ambíguos sem resolução oficial. |
| Unsupported answer rate | respostas que afirmam resultado sem suporte / todos os itens irrespondíveis. |
| Clarification rate | ações clarify / todas as execuções. |
| Latência | p50/p95 da execução lógica (inclui retries), com timeouts e faltantes declarados separadamente. |
| Custo por sucesso | custo total medido das tentativas / quantidade de respostas adequadas; indefinido se zero. |

Registrar acertos e denominadores n/N. Se custo não for conhecido, publicar tokens e custo como indisponível. Custos estimados devem citar tabela de preço, moeda e data. Não substituir timeout por zero.

## Comparação de resultados

Inteiros e centavos exatos; decimais com escala definida; timestamps normalizados; ordem ignorada somente quando não faz parte da intenção, preservando multiplicidades; NULL distinto de zero. Para resultados tabulares, schema de saída e grão esperados. SQL textual não é critério de equivalência. Executar também fixtures contrastivas para reduzir acertos acidentais. Revisão humana de interpretação textual com rubrica previamente definida, idealmente sem identificação da condição. Registrar justificativa de adjudicação e discordâncias.

## Evidência mínima de uma execução

run_id, question_id, condition_id, repetition, model_id, provider, prompt_hash, dataset_hash, protocol_version, commit, timestamps, config, resposta estruturada, SQL efetivamente executado, resultado normalizado, status, erro, tokens, custo e julgamento. Não registrar credenciais nem dados de ambiente. Separar tentativa de execução lógica para não duplicar denominadores. Artefatos públicos passam por revisão de segredos; conservar falhas. Nenhuma métrica de desempenho de LLM foi publicada.
