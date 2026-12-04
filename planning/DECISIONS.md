# Registro de decisões

| ID | Decisão | Justificativa | Estado |
|---|---|---|---|
| D01 | lab-semantica-dados | Nome preciso, sem alegar paradoxo científico | Adotada como nome de trabalho |
| D02 | Domínio comercial sintético | Controle de variáveis e ausência de dados privados | Implementada na fase 1; congelamento pendente |
| D03 | DuckDB local | Reprodução com infraestrutura mínima | Validada localmente na fase 1 |
| D04 | A/B/C com política de ações comum | Evitar confundir disponibilidade de diálogo com representação de contexto | Proposta a congelar |
| D05 | Catálogo compilado restrito em C | Isolar escopo e evitar dependência prematura de plataforma semântica | Proposta |
| D06 | Interface após coleta | Produto público sustentado por evidência, sem custo de API ao visitante | Proposta |
| D07 | MIT | Licença confirmada pelo mantenedor para código original | Adotada; texto em LICENSE |

Para decisões novas, registrar contexto, alternativas, escolha, trade-offs, evidência e condição de revisão. Não transformar sugestões em fatos já implementados.

## Revisão de consistência — 02/12/2026

Foram lidos AGENTS.md, README.md, START_HERE.md, roadmap, decisões, os cinco documentos de fundação, referências e EXP-001. A pergunta de pesquisa, as quatro ações admissíveis, a comparação pareada A/B/C e a avaliação que separa execução de adequação são compatíveis entre os documentos. Os critérios de pesquisa e as expectativas manuais foram preservados. A fase 1 verifica o oráculo; não testa H2/H3/H4 nem implementa julgamento linguístico.

| ID | Divergência ou lacuna | Resolução e evidência | Estado / revisão |
|---|---|---|---|
| D08 | Status permitido não enumerado; devoluções excedentes só propostas | `completed`, `cancelled`, `pending` ou NULL; soma de devoluções limitada ao total dos itens por pedido. Alternativa seria permitir ajuste negativo, sem necessidade demonstrada. Schema e testes de integridade verificam a escolha. | Adotada na fase 1; revisar antes de congelar |
| D09 | Fixture sem datas completas, clientes, produtos ou pagamentos explícitos | Linhas em `data.py`, âncora novembro/2026 UTC, cutoff exclusivo em 01/12. Mantidos 260000/180000/160000 centavos; pagamentos independentes. Alternativa: fixture externa em outro formato, descartada para evitar dois schemas. | Implementada e testada |
| D10 | Aceite abrevia EXP-001-Q01; JSON identifica DEV-EXP-001-Q01 | Preservar ID canônico com prefixo DEV e split development; testes leem o mesmo JSON, período e cutoff. Não incorporar silenciosamente ao catálogo principal. | Resolvida sem mudar rubrica |
| D11 | Arquitetura menciona YAML, JSONL e contratos futuros; exemplo existente usa JSON | JSON atual suficiente para item, snapshots e manifestos; não adicionar YAML/JSON Schema sem consumidor. Parquet e compilador C ficam adiados. Trade-off: contratos de respostas de modelos continuam sem implementação. | Adotada apenas para fase 1 |
| D12 | Temporalidade e integridade entre tabelas incompletamente especificadas | Pedido precisa de item; cliente precede pedido; confirmação, pagamento e devolução não precedem registro. Oráculo líquido exige cutoff >= fim do período para coorte completa. Não inferir status por confirmação, pagamento ou devolução. | Implementada; revisar convenções antes da coleta |
| D13 | Documentos afirmavam pré-implementação e referências não executadas | Atualizados somente estado da fase 1 e referência local; expectativas, protocolo rascunho e gates humanos preservados. Evidências em EXP-001 e VALIDATION.md. | Resolvida |
| D14 | Reprodução deveria identificar commit, mas a pasta não tem `.git` | Manifestos registram hashes dos dados, SQL, código e configuração; validação limpa por cópia explícita. Não inicializar Git nem inventar commit. Alternativa futura: registrar commit após mantenedor versionar a entrega. | Limitação declarada |
| D15 | Hipóteses sobre camadas semânticas poderiam sugerir efeito puro de representação | Metodologia já explicita que B/C mede representação + mecanismo. Manter ressalva; H3 não demonstra causalidade isolada. Não adicionar ablação ou tecnologia nesta fase. | Sem alteração; decisão de ablação futura |

### Decisões humanas ainda necessárias

1. Aprovar o protocolo após revisão de itens/rubricas, convenções de dados e vieses de autoria; não foi congelado.
2. Ler e conferir fontes integrais, autoria, URLs, métodos e licenças. O registro inicial de verificação bibliográfica é uma declaração herdada; esta revisão documental não a valida novamente nem endossa resultados citados. Fontes não foram usadas como evidência de desempenho local.
3. Licença MIT posteriormente confirmada pelo mantenedor e incluída em LICENSE. Conferir termos de materiais de terceiros separadamente antes de redistribuir.
4. Antes de qualquer execução de modelos: aprovar modelo, orçamento, retenção e isolamento. O catálogo de 30 itens, seis pilotos, compilador, runner e avaliação de respostas pertencem à fase 2 ou posterior.

As decisões de implementação acima precedem qualquer coleta principal; mudanças futuras de critérios após observar resultados exigem nova versão conforme AGENTS.md. Não houve acesso a dados privados, envio a provedores, chamadas pagas, recursos remotos ou publicação.

## Orientação confirmada pelo mantenedor — continuidade

| ID | Escolha e contexto | Consequência e condição de revisão |
|---|---|---|
| D16 | Comunicação para profissionais de tecnologia, acessível a outros públicos | Perguntas e apresentação em português claro; detalhes técnicos disponíveis na documentação, sem exigir conhecimento de SQL para compreender os casos. Interface continua posterior às evidências. |
| D17 | Manter perguntas naturais; reduzir quantidade se necessário | Catálogo reduzido de 30 para 18 itens principais: seis por família, com seis determinados, três ambíguos, seis de regra e três irrespondíveis. Mantidos seis pilotos separados. Evita adicionar variações repetitivas para cumprir contagem. Revisão registrada em protocolo rascunho v0.2 antes de qualquer coleta. |
| D18 | Nenhum orçamento para provedor | Sem API paga. Avaliar modelo local depois de revisar piloto, licença e requisitos. Respostas fixas só verificam engenharia; não produzem resultados de LLM. Usar o assistente que construiu o catálogo como respondente não é comparação independente. |
| D19 | Autoria pública pelo usuário GitHub e licença MIT aprovada | README e LICENSE usam `lucasvidalsilva`. Informações pessoais e detalhes do computador não são necessários nos artefatos públicos. Revisão editorial final pode consolidar notas internas, preservando método, referências e evidências necessárias. |
| D20 | Repositório informado: `https://github.com/lucasvidalsilva/lab-semantica-dados` | Git local e origin configurados. Após liberação do mantenedor, commit inicial `2a8d6e5` enviado a `main`; repositório privado e CI Linux/Windows confirmados. Histórico corresponde ao estado real, sem commits artificiais. |
| D21 | Executor isolado indisponível | SQL livre de A/B e fallback de C são bloqueados antes de qualquer chamada ao banco. C executa apenas seis templates controlados com parâmetros tipados. Sem comparação empírica entre condições até resolver isolamento e coleta. |
| D22 | IDs e números corretos não bastam para julgar explicações | Sucesso estrutural gera pendência humana, não `adequate` automático. Manter contagens de pendências e falhas, sem publicar métricas de desempenho para o ensaio roteirizado. Adjudicação permanece pendente. |

As respostas do mantenedor confirmam público, orçamento, autoria e licença; não substituem revisão integral das fontes nem congelamento do protocolo. Sem novo orçamento explícito, custo de provedor continua proibido.

## Verificação bibliográfica e revisão externa — continuação

| ID | Divergência ou lacuna | Resolução e evidência | Estado / revisão |
|---|---|---|---|
| D23 | R01 apontava ao resumo SIGMOD 1979, enquanto a fundamentação usa a exposição extensa do mesmo tema. | Referência corrigida para o artigo completo de Codd em *ACM Transactions on Database Systems*, 4(4), 397–434, DOI 10.1145/320107.320109; o resumo SIGMOD permanece identificado. Metadados conferidos em registros bibliográficos e cópia do artigo. | Corrigida; leitura crítica integral das fontes ainda pendente. |
| D24 | Revisão independente foi aceita pelo mantenedor, mas o repositório está privado. | Preparado [documento único](REVIEW_PACKET.md), com 18 perguntas, contexto e referências propostas. R1 revisou conceitualmente os itens em conversa; o parecer foi registrado separadamente. | Etapa conceitual concluída; conferência independente de SQL pendente. |

## Revisão conceitual recebida — 03/12/2026

| ID | Decisão | Justificativa e evidência | Estado |
|---|---|---|---|
| D25 | Incorporar o parecer de R1 no rascunho v0.3 | R1 declarou não ter participado da autoria. Manteve 15 itens e pediu três reescritas. MET-02 ganhou redação natural e cutoff explícito em contexto. MET-04 deixou de chamar pedidos cancelados/pendentes de “faturamento”. TIME-04 deixou de chamá-los de “vendido” e agora contrasta data de registro com data de confirmação, usando cutoff 15/12 aprovado por R1. Referência e template C foram implementados separadamente e testados. | Revisão conceitual concluída; SQL e protocolo final ainda pendentes. |
| D26 | Aceitar distribuição 8 determinados, 3 ambíguos, 4 por regra e 3 irrespondíveis | Preservar plausibilidade dos itens teve prioridade sobre simetria da grade 6/3/6/3. Nenhum item foi removido e as três famílias mantêm seis perguntas cada. | Rascunho v0.3; congelamento pendente. |
| D27 | Interpretar “até 15 de dezembro” de TIME-04 como dia 15 inclusivo | O limite técnico UTC é 16/12/2026 às 00:00 exclusivo. Um teste contrastivo inclui confirmação em 15/12 e exclui a de 16/12. TIME-05 mantém seu cutoff diferente, 15/12 exclusivo. | Implementada no rascunho v0.3; validar na revisão final. |

## Escopo de demonstração — orientação do mantenedor

| ID | Decisão | Justificativa e evidência | Estado |
|---|---|---|---|
| D28 | Entregar um laboratório técnico explorável sem depender de coleta LLM | O mantenedor priorizou um repositório claro para profissionais de tecnologia e uma página interativa que mostre dados, regras, consultas e reprodução. Modelo e comparação A/B/C tornam-se extensão opcional. Não transformar referências sintéticas em resultados de LLM. | Adotada; página local e exportação implementadas. |
| D29 | Permitir teste com respostas JSON fornecidas por qualquer pessoa | CLI local valida o contrato, executa plano C ou SQL em Docker opt-in, compara com oráculo e mantém explicação pendente de revisão humana. Nenhum modelo ou API é requerido. | Implementada; ver exemplo em examples/. |
