# 05 — Arquitetura, reprodução e segurança

## Fronteiras mínimas

Dataset/oráculo → catálogo de perguntas → runner → estratégia/model adapter → validação de saída → executor isolado ou compilador de métricas → avaliação → relatório. Interface futura lê artefatos publicados; não recebe SQL arbitrário nem chama APIs de modelos.

Python 3.12.15 + uv, DuckDB, pytest e Ruff foram validados na fase 1; versões resolvidas em uv.lock, gerado pela ferramenta [R10]. JSON canônico para snapshots e manifestos locais. YAML para especificações humanas, contratos de saída validados e JSONL para eventos permanecem opções de fases futuras. Parquet somente se necessário. Sem banco remoto, orquestrador, serviço de filas ou framework de agentes no MVP.

A condição C usa um catálogo pequeno de métricas com IDs, grão, filtros, dimensões permitidas e parâmetros temporais tipados. O compilador recebe somente IDs e valores validados, utiliza templates controlados com parâmetros vinculados, sem interpolação de fragmentos fornecidos pelo modelo. O catálogo e o oráculo têm responsabilidades distintas. Avaliar dbt/MetricFlow em ADR somente se houver benefício concreto.

## SQL não confiável

DuckDB documenta que SQL arbitrário pode acessar recursos além de tabelas; modo read-only não é sandbox [R09]. Tratar AST allowlist de SELECT/CTE, uma instrução, proibição de funções externas, extensões, ATTACH, COPY, PRAGMA e escrita como defesa adicional, não fronteira suficiente. Não usar regex como único filtro. Validar identificadores contra schema autorizado. Configurar bloqueio de acesso externo e extensões quando suportado e verificar com testes.

Executar em processo/container descartável com usuário sem privilégios, rede desabilitada, filesystem mínimo sem segredos, dataset somente leitura, limites de memória/CPU/tempo/saída, sem mounts do host além dos artefatos indispensáveis e sem socket Docker. Revisar opções reais do runtime. Se o isolamento não puder ser garantido, não executar SQL gerado; permitir somente consultas de referência confiáveis e planos compilados controlados. Testes negativos de leitura externa, escrita, carga de extensão e consumo excessivo em ambiente isolado. Não prometer segurança absoluta.

## Reprodução e CI

Fixar runtime e dependências, modelo e versão quando disponíveis, snapshot dos dados, seed, timezone, prompts, configuração, catálogo e protocolo. APIs podem não oferecer determinismo nem snapshots permanentes; reprodução exata de respostas externas não é garantida. Reexecução de avaliação a partir de registros congelados deve ser determinística. CI executa testes sem credenciais, adapters falsos claramente rotulados, lint e validação de schemas. GitHub Actions com menor privilégio e referências a commits completos verificadas [R11].

## Distribuição dos artefatos

Resultados imutáveis por run_id com manifesto e hashes; scripts de relatório consomem resultados, não números digitados à mão. Logs brutos podem conter dados inesperados: revisar antes de publicar. Interface estática após evidências reais, com referência para run e protocolo. Publicação no LinkedIn permanece em standby.
