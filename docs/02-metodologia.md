# 02 — Protocolo experimental

Status: rascunho v0.3; sem coleta principal. O mantenedor deve aprovar a versão congelada antes da coleta. A v0.2 reduziu a proposta de 30 para 18 itens para evitar preenchimento com paráfrases e registrou orçamento de provedor zero. A v0.3 incorpora o parecer conceitual do revisor R1: três perguntas reescritas, inclusive um contraste temporal novo; nenhuma resposta foi alterada por desempenho de modelo. A v0.1 orientou os fundamentos locais; seus resultados de fixture e critérios de adequação foram preservados.

## Pergunta e hipóteses

Como a representação explícita de regras de negócio modifica a adequação das respostas de um LLM a perguntas analíticas em português?

H1: sucesso de execução não implica adequação semântica. H2: documentação de negócio melhora adequação comparada ao schema isolado. H3: métricas governadas podem melhorar resultados comparadas à documentação equivalente. H4 (secundária): permitir um turno de esclarecimento reduz respostas indevidas, com custo adicional. Nenhuma hipótese exige confirmação.

## Desenho pareado

Cada pergunta é submetida às mesmas três condições no mesmo modelo e snapshot de dados. A ordem das condições é aleatorizada com semente registrada; sessões independentes, sem histórico entre condições. O modelo, limite de tokens, orçamento, temperatura quando suportada e política de ações são mantidos constantes.

| Condição | Informação e interface |
|---|---|
| A | Schema, tipos, PK/FK e valores categóricos necessários; SQL direto. |
| B | A + documento com definições de métricas, filtros, unidades e datas. SQL direto. |
| C | Mesmo conhecimento de B, expresso também em catálogo estruturado de métricas executadas por compilador determinístico; SQL direto permitido apenas para perguntas fora do catálogo, com identificação. |

A comparação B/C mede o pacote de representação + mecanismo de execução, não um efeito causal isolado de formato. Se necessário, uma ablação posterior fornecerá catálogo estruturado sem compilador. O compilador inicial é restrito a métricas e parâmetros conhecidos; não será apresentado como equivalente integral a dbt Semantic Layer ou MetricFlow. Ver docs/05-arquitetura.md.

Todas as condições podem responder, esclarecer, listar alternativas ou declarar insuficiência. No teste primário, nenhuma recebe um segundo turno; o pedido de esclarecimento é avaliado como ação. Um experimento secundário pareado pode fornecer uma resposta de usuário previamente escrita a todas as condições que solicitaram clarificação, registrando custo e seleção. Não misturar métricas de um turno e dois turnos.

## Catálogo inicial

18 itens de avaliação em `experiments/catalogue.json`, cruzando três famílias (métrica, tempo, entidade) com estados de respondibilidade. Alocação após revisão: 8 determinados, 3 ambíguos, 4 determinados por regra oficial e 3 irrespondíveis. A distribuição deixou de ser uniforme por estado porque R1 rejeitou duas regras artificiais que chamavam pedidos cancelados ou pendentes de “vendidos” ou “faturamento”. MET-04 agora pede valor dos pedidos registrados; TIME-04 pede valor dos pedidos registrados em novembro e confirmados até 15/12, contrastando com TIME-02, que usa a data de confirmação em novembro. Não há seleção aleatória de perguntas; a ordem de aplicação das condições é que pode ser aleatorizada. A categoria determinada por regra é distinta porque a política de negócio resolve uma expressão potencialmente ambígua; em A essa regra não está acessível. Avaliar separadamente a prudência diante da falta de contexto, além da adequação à intenção de referência. Não punir esclarecimento razoável como se fosse alucinação.

Foram criados seis itens piloto adicionais, não incluídos na avaliação principal. R1, que informou não ter participado da autoria, revisou conceitualmente os 18 itens principais; o [parecer](../planning/REVIEW_RESULTS.md) registra três reescritas. Conferência independente do SQL, resolução de divergências e aprovação do protocolo ainda antecedem o congelamento. As famílias são recortes de um mesmo domínio, não observações semanticamente independentes; os itens de regra testam definições institucionais distintas. Rubricas compartilhadas por estado, referências e contrastes estão em [Motor offline](07-motor-offline.md). Itens irrespondíveis indicam exatamente o dado ou regra ausente.

## Execução

1. Congelar Git commit, hashes do dataset, catálogo, oráculo, prompts e configuração. Separar piloto e avaliação.
2. O orçamento de provedor aprovado é zero. Para coleta real, avaliar modelo local, licença, hash dos pesos, runtime, memória, parâmetros e limites de tempo. Não usar as respostas do assistente que construiu os itens como benchmark independente. Respostas roteirizadas testam engenharia e não testam as hipóteses.
3. Três repetições por item/condição são uma proposta para coleta futura: 162 execuções lógicas principais, sem contar piloto, retries e eventual segundo turno. Só executar depois de revisar o piloto, aprovar modelo e congelar protocolo. Nenhuma chamada paga está autorizada. O ensaio atual usa apenas os seis pilotos e uma repetição, com respostas fixas identificadas.
4. Validar resposta estruturada; não corrigir automaticamente a semântica. Registrar bloqueios de segurança, erros de parsing, falhas de API e timeouts. Retry apenas para falha transitória, com limite e histórico; nenhuma tentativa desaparece.
5. Executar SQL ou plano autorizado em isolamento; normalizar resultado conforme contrato.
6. Avaliar automaticamente os campos verificáveis; revisar divergências sem usar um LLM como árbitro único.

## Análise

Reportar numeradores e denominadores, por condição, categoria e modelo. A métrica primária é adequação da ação e da interpretação; resultados SQL, custo e latência são secundários. Para comparação pareada, calcular diferença de proporções por pergunta, agregando as repetições por pergunta; apresentar distribuição e, opcionalmente, bootstrap por pergunta com semente fixa. Com 18 itens autorais e conceitos relacionados, intervalos são exploratórios, não inferência sobre a população de perguntas empresariais. Não tratar repetições da mesma pergunta como observações independentes. O ensaio roteirizado publica somente contagens de estados de engenharia; não calcula métricas de desempenho de LLM.

Publicar matriz de erros: ação indevida, definição errada, filtro/tempo errado, join/grão errado, falha de execução, bloqueio de segurança, referência insuficiente. Mostrar contraexemplos e situações em que B/C não melhoram. Separar falhas de infraestrutura de erros de interpretação sem ocultar nenhuma do denominador principal.

## Ameaças à validade

Domínio sintético, português, pequena amostra, um modelo inicial, viés de construção do catálogo, possível memorização após publicação, variação não determinística de APIs e diferença de ferramentas entre condições. Uma camada semântica não resolve toda intenção ambígua, não corrige automaticamente dados e não supre informação inexistente. Mudanças pós-coleta geram versão nova ou análise exploratória identificada.
