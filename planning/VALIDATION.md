# Validação da fase 1 — 02/12/2026

Escopo: dados sintéticos, referências SQL confiáveis e testes locais. Protocolo rascunho v0.1; nenhuma chamada de modelo, custo de API ou métrica de adequação. Execução em Windows x86-64, Python 3.12.15, uv 0.12.22, DuckDB 1.5.6, pytest 9.2.0 e Ruff 0.17.6. Não foi medida cobertura de código.

## Comandos e resultados reais

Variáveis PowerShell usadas antes dos comandos na raiz:

```powershell
$env:UV_CACHE_DIR = Join-Path $PWD '.cache/uv'
$env:UV_PYTHON_INSTALL_DIR = Join-Path $PWD '.python'
```

| Comando | Resultado |
|---|---|
| `uv python install 3.12` | Instalou CPython 3.12.15 local; avisos de permissão para atalho global e registro, sem impedir uso pelo uv |
| `uv lock` | Lockfile gerado pela ferramenta; nove entradas, incluindo o projeto |
| `uv sync --locked` | Ambiente criado; oito dependências instaladas |
| `uv run --locked pytest -q` (primeira suíte da fixture) | 17 passed; confirmou as expectativas manuais antes da execução do dataset ampliado |
| `uv run --locked pytest` (suíte final) | **49 passed in 14.29s** |
| `uv run --locked ruff check .` | **All checks passed!** |
| `uv run --locked ruff format --check .` | Nenhuma alteração necessária |
| `uv run --locked python -m lab_semantica --dataset fixture --output artifacts/fixture` | Banco, snapshot, referências e manifesto gerados |
| `uv run --locked python -m lab_semantica --dataset generated --output artifacts/generated` | 107 pedidos, 209 itens, 39 pagamentos, 19 devoluções, quatro clientes e dois produtos |

Na suíte final acima, `UV_OFFLINE=1` estava definido. A suíte inclui teste de subprocessos com seeds de hash diferentes, persistência/reabertura do banco, recusa de sobrescrita, rollback, integridade, casos monetários grandes, limites temporais e metamorfismos. Não se trata de avaliação de respostas de LLM.

## Reprodução limpa e offline

A origem não tem `.git`: `git status --short` retornou “not a git repository”. Não foi possível validar um checkout Git ou registrar commit. Foi usada uma cópia explícita dos arquivos do projeto em `.cache/clean-check`, sem copiar `.venv`, runtime local ou artefatos de saída. O cache de pacotes e o runtime já provisionado foram compartilhados, como permitido pelo aceite após instalar dependências.

Preparação realizada na raiz (a pasta de destino era nova):

```powershell
New-Item -ItemType Directory -Path .cache/clean-check | Out-Null
Copy-Item -LiteralPath @('lab_semantica', 'tests', 'docs', 'experiments', 'planning', 'pyproject.toml', 'uv.lock', '.python-version', '.gitignore', '.gitattributes', 'AGENTS.md', 'README.md', 'START_HERE.md') -Destination .cache/clean-check -Recurse
$env:UV_OFFLINE = '1'
Push-Location .cache/clean-check
uv sync --locked
uv run --locked pytest
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked python -m lab_semantica --dataset fixture --output artifacts/fixture
uv run --locked python -m lab_semantica --dataset generated --output artifacts/generated
Pop-Location
```

Resultados: novo `.venv` criado offline com oito dependências; **49 passed in 17.50s**; lint e formatação aprovados; ambos os datasets regenerados com os mesmos hashes e resultados. Modo offline do uv não representa bloqueio de rede pelo sistema operacional; o código desta fase não contém chamadas de rede. Não houve teste em outros sistemas operacionais.

## Referências e fingerprints

Para novembro/2026 UTC e cutoff exclusivo de 01/12/2026:

| Interpretação | Fixture (centavos) | Dataset ampliado padrão (centavos) |
|---|---:|---:|
| registered_order_value | 260000 | 6714976 |
| completed_sales_value | 180000 | 758942 |
| net_completed_sales_value | 160000 | 606561 |
| cash_received | 180000 | 824325 |

A fixture tem dois clientes habilitados e um cliente comprador no período; o ampliado tem dois e três, respectivamente. A pergunta continua ambígua: a coincidência de um número com a referência não torna `answer` uma ação admissível para DEV-EXP-001-Q01.

SHA-256 do snapshot lógico canônico:

- Fixture: `a1de18f6bb5a54f8d69263f5bfe5f0c9a122f114c8b19436e584c16f57b792c9`.
- Ampliado (seed 202611, cem pedidos adicionais): `7999396fd5dd29a893369a2e2e9be8c5ed35778898435dad3fcb56313f865a26`.

Manifestos e valores preservados em [fixture-reference.json](../experiments/exp-001/fixture-reference.json) e [generated-reference.json](../experiments/exp-001/generated-reference.json). O segundo é evidência de regressão, sem validação aritmética humana independente de todos os registros. As expectativas manuais do primeiro e dos contrastes fixos não dependem dos resultados do gerador.

## Ocorrências e limitações

- O primeiro lint com correção percorreu indevidamente o cache e o runtime locais: a pasta não tinha Git para ajudar a descoberta a ignorá-los. Foram adicionadas exclusões explícitas para `.cache`, `.python`, `.venv` e `artifacts`. Cache, runtime e ambiente virtual afetados foram removidos dentro do workspace e reinstalados antes da suíte final. A formatação final se restringe ao projeto.
- Uma tentativa de execução com diretório de trabalho diretamente na cópia limpa recebeu erro de acesso ao arquivo interno `.git` do cache uv compartilhado. A reprodução foi concluída iniciando o PowerShell na raiz autorizada e usando `Push-Location`, sem ampliar permissões.
- Leitura integral e conferência das fontes, revisão humana do protocolo/dataset, licenciamento e revisão do isolamento continuam pendentes. Nada foi congelado para coleta principal ou publicado.
- Somente SQL de referência confiável foi executado. O bloqueio de acesso externo do DuckDB é defesa adicional, não isolamento para SQL arbitrário. Não foram executados testes negativos de SQL malicioso no host.
- A busca local por padrões comuns de credenciais não encontrou chaves nos arquivos do projeto; isso não é certificação de ausência de segredos. Não há credenciais necessárias a esta fase.

## Continuidade — motor offline e decisões do mantenedor

A fase 1 acima permanece como registro histórico. Nesta continuação foram adicionados catálogo autoral de 18 perguntas principais e seis pilotos, contratos estritos, contextos A/B/C, compilador independente, checagens de julgamento, ledger e relatório de engenharia. O protocolo foi revisado para rascunho v0.2 antes de qualquer coleta. MIT e autoria `lucasvidalsilva` foram confirmadas e aplicadas. Não houve instalação de modelo, chamada de provedor, interface ou publicação.

Com `UV_CACHE_DIR`, `UV_PYTHON_INSTALL_DIR` locais e `UV_OFFLINE=1`:

| Comando | Resultado real |
|---|---|
| `uv sync --locked` | Nove entradas resolvidas, oito dependências verificadas; lockfile preservado |
| `uv run --locked ruff check .` | All checks passed! |
| `uv run --locked ruff format --check .` | Nenhuma alteração necessária |
| `uv run --locked pytest -o cache_dir=.cache/phase2-pytest-final --basetemp=.cache/phase2-tests-final` | **91 passed in 22.03s** |
| `uv run --locked python -m lab_semantica.run --output artifacts/offline-rehearsal-final-v02` | 18 previstas/iniciadas, zero não iniciadas, seis bloqueadas e 12 pendentes de revisão; `simulation=true`, `llm_metrics=null` |

Os novos testes verificam contratos inválidos/injeção, todas as referências do catálogo em contraste pequeno com totais manuais, equivalência compilador/oráculo em várias seeds e cutoffs, ausência de rubrica nos contextos, distinção de regra oculta, coincidência numérica com período errado, falhas preservadas no denominador e SQL tentado conservado na trilha de auditoria. Os payloads SQL negativos são interceptados antes da chamada ao banco, sem executá-los no host.

O primeiro teste da continuação obteve 86 aprovações e quatro erros de preparação por permissão no diretório temporário padrão do Windows, sem falhas de asserção. Cache e temporários foram redirecionados para diretórios novos dentro do workspace; a suíte final de 91 testes passou. A CI preparada utiliza os comandos padrão em ambientes novos, ainda sem execução remota.

Git local foi inicializado com branch main e origin `https://github.com/lucasvidalsilva/lab-semantica-dados.git`, sem commit ou push. A diferença de propriedade entre usuário do workspace e usuário de execução exigiu `git -c safe.directory=C:/.workspace/lab-semantica-dados ...`, aplicado por comando, sem alterar configuração global. Após criação de `.git`, o executor restrito passou a falhar na atualização do ambiente; os comandos de validação foram executados com a alternativa autorizada de permissões, mantendo uv offline e dados sintéticos. A conexão GitHub retornou 404 na consulta ao repositório: existência ou acesso remoto ainda precisam ser confirmados.

O workflow local usa `contents: read`, checkout sem persistência de credencial, uv fixo e nenhuma credencial de provedor. SHAs verificados na API oficial do GitHub: checkout v4 aponta ao commit `11d5960a326750d5838078e36cf38b85af677262`; setup-uv v6 é uma tag anotada `d0d8abe699bfb85fec6de9f7adb5ae17292296ff` cujo objeto é o commit `d0cc045d04ccac9d8b7881df0226f9e82c39688e`. O workflow fixa os commits, não a tag mutável. Não foi executado no GitHub nem validado localmente em Linux.

Permanecem pendentes: revisão independente de perguntas e fontes, adjudicação, executor realmente isolado, piloto com modelo local, congelamento e coleta principal. Bloqueios de A/B no ensaio não sustentam comparação com C. Não há métricas de adequação de LLM nem alegação de projeto de pesquisa concluído.

## Git e CI — continuidade

Após liberação explícita do mantenedor, o commit inicial `2a8d6e550f420e0421f3852c09682cb9152da81d` foi enviado para `main` em `lucasvidalsilva/lab-semantica-dados`. A autoria usa o usuário GitHub e email `noreply`; o repositório está privado. `git ls-remote` confirmou que `origin/main` aponta para o mesmo SHA e a árvore local estava limpa após o envio. Não foi criada história artificial.

A [execução 47006766512](https://github.com/lucasvidalsilva/lab-semantica-dados/actions/runs/47006766512) terminou com sucesso em Ubuntu e Windows: instalação, 91 testes, lint, formatação e ensaio roteirizado. O GitHub avisou que checkout v4 e setup-uv v6 usam Node 20 depreciado, embora tenham executado em Node 24 forçado. A atualização seguinte fixa checkout v5 no commit `fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09` e setup-uv v7.6.0 no commit `37802adc94f370d6bfd71619e3f0bf239e1f3b78`; os arquivos `action.yml` desses commits declaram Node 24. A nova CI ainda precisa ser observada.

A [execução 47007036851](https://github.com/lucasvidalsilva/lab-semantica-dados/actions/runs/47007036851) passou em Ubuntu e Windows após a atualização das ações. Ambos os jobs concluíram instalação, testes, lint, formatação e ensaio. A consulta não exibiu o aviso anterior. O commit correspondente é `2112af2`.

## Sondagem local de modelo — após autorização do mantenedor

O mantenedor autorizou instalar e testar um modelo local, mantendo orçamento de provedor zero. O pacote oficial Ollama 0.40.19 foi consultado pelo winget; o instalador baixado do release oficial teve SHA-256 `8b5714e2516809bd8b95d136d42846df2d98b87df514cd5508eb69b5e5f43143`, igual ao publicado pelo winget. O serviço foi iniciado em `127.0.0.1:11434`. Os pesos foram guardados em `artifacts/model-setup/models`, ignorado pelo Git. O modelo `qwen3:4b-instruct-2507-q4_K_M` foi baixado pelo Ollama e verificado por ele; ID local `0edcdef34593`, arquivo de 2,5 GB. O runtime informou 3,2 GB em uso, 100% GPU e contexto de 4096 tokens na RTX 3050 6 GB.

Uma única pergunta de sondagem, fora da coleta principal, usou temperatura 0, limite de 180 tokens e saída JSON: “Quanto vendemos em novembro de 2026?”. A instrução mencionava as três definições plausíveis e pedia ação, interpretações e explicação, sem fornecer números nem permitir SQL. O modelo retornou `action: "clarification"`, omitiu `interpretation_ids` e `explanation`, e perguntou pelas três definições. Acrescentou a alegação incorreta de que novembro de 2026 ainda não havia ocorrido. O contrato exige `clarify` e campos comuns; portanto, a saída **não passou na validação**. A API informou 97 tokens de prompt, 76 tokens gerados e duração total de 61,36 s. Esses números são uma sondagem técnica única, não desempenho do modelo nem métrica de avaliação. Nenhum SQL do modelo foi executado.

Antes de repetir o piloto, fixar prompt e formato de saída previamente, registrar respostas brutas com hash e medir estabilidade. A falha não autoriza mudar a rubrica ou a referência para acomodar o modelo. O catálogo ainda exige revisão humana independente e o isolamento de SQL livre continua pendente.

## Protótipo Docker para SQL não confiável

O mantenedor confirmou a comparação A/B/C, disponibilidade de um revisor independente e instalação do Docker Desktop. Docker Desktop 4.101.0 foi instalado no modo por usuário, com backend WSL 2; o instalador oficial teve SHA-256 `a0b3689ecab384bd17db0d34c1ae4c9ff84e3923a309473d42e1d4c7b930a492`, igual ao publicado pelo winget. O usuário concluiu a etapa interativa do aplicativo. Docker CLI e daemon responderam na versão 29.10.1. WSL 2.6.1.0 estava disponível. A instalação não foi feita pela CI.

`docker build --tag lab-semantica-sql:phase2 sandbox` construiu a imagem local. A base `python:3.12.15-slim` foi resolvida para `sha256:a0f57064cbdcd6285fa45f51237ab0b35ea8ebaed06a1f5973e89e19dfb86704`; a imagem final teve manifesto local `sha256:17bfdcb4be8c24566849570e9ea869c7c55b9fbf86fb77d0885556a8088ff68e` após o limite de saída ser adicionado. A imagem usa DuckDB 1.5.6. O container foi invocado com rede `none`, filesystem somente leitura, sem capacidades, usuário 65534, `no-new-privileges`, limites de CPU/memória/processos/arquivo e montagem somente leitura do diretório de dados sintéticos.

Uma consulta `SELECT COUNT(*) FROM orders` retornou 4 na fixture dentro do container. O comando opt-in `uv run --locked pytest tests/test_isolated.py -q -o cache_dir=.cache/docker-pytest-final --basetemp=.cache/docker-tests-final`, com `LAB_DOCKER_EXE` apontando para a CLI instalada, passou **8 testes**: leitura externa, tentativa de leitura por caminho adjacente, escrita, instalação de extensão, ATTACH, alteração de configuração e saída grande falharam; consulta confiável passou. Nenhum payload foi executado no host. A suíte geral, sem Docker, passou **91 testes e 8 skips**; Ruff check e format check passaram. Os skips são intencionais porque CI não tem daemon Docker.

O protótipo ainda não era o executor do runner naquele momento. Faltavam allowlist AST de SELECT/CTE, validação de identificadores, integração, persistência dos resultados e revisão de limites sob consultas adversariais. Até então, A/B continuavam bloqueadas e não havia comparação empírica entre condições. A revisão conceitual de R1 ocorreu posteriormente e está registrada em [REVIEW_RESULTS.md](REVIEW_RESULTS.md).

## Integração isolada e pacote de revisão — continuação

O registro acima documenta o estado anterior do protótipo. Nesta continuação, `execute_response` aceita uma opção explícita de dataset isolado e CLI Docker para respostas SQL. O ensaio roteirizado padrão continua com SQL livre bloqueado. O worker valida uma instrução SELECT/CTE ou UNION, tabelas e funções permitidas, e rejeita comandos de escrita e acesso externo. O resultado só passa pelo contrato do runner se tiver exatamente uma linha, colunas nomeadas pelos IDs de interpretação e valores inteiros. A montagem agora expõe apenas `dataset.duckdb` em leitura, em vez de todo o diretório da fixture. A imagem base foi fixada no digest observado `sha256:a0f57064cbdcd6285fa45f51237ab0b35ea8ebaed06a1f5973e89e19dfb86704`.

Verificações locais após essas alterações: `docker build -t lab-semantica-sql:phase2 sandbox` concluiu. Com `LAB_DOCKER_EXE` apontando para a instalação local, `uv run --locked pytest tests/test_isolated.py -q -o cache_dir=.cache/docker-pytest-release --basetemp=.cache/docker-tests-release` passou **14 testes**, incluindo integração A, rejeição de coluna incompatível e payloads adversariais. A suíte padrão `uv run --locked pytest -q -o cache_dir=.cache/pytest-release --basetemp=.cache/tests-release` passou **91 testes e 14 skips**, pois os testes Docker são opt-in. `uv run --locked ruff check .` e `uv run --locked ruff format --check .` passaram. Os comandos uv rodaram com cache e Python locais ao workspace e `UV_OFFLINE=1`. Nenhum SQL de teste do modelo foi executado no host. Não foi feita coleta A/B/C com modelo nem revisão humana do isolamento.

O mantenedor escolheu um documento único para compartilhar com o revisor independente. [REVIEW_PACKET.md](REVIEW_PACKET.md) reúne escopo, schema resumido, definições, rubrica, os 18 itens com referências propostas e instruções de parecer. O pacote foi preparado; a revisão ainda não foi recebida. A revisão dos SQLs de referência pelo revisor depende de acesso ao repositório, que permanece privado.

A [CI do commit `1b0d330`](https://github.com/lucasvidalsilva/lab-semantica-dados/actions/runs/47026111241) passou em Ubuntu e Windows: `uv sync --locked`, testes offline, Ruff check/format e ensaio roteirizado. A CI não executa testes Docker; esses foram verificados localmente conforme acima.

## Conferência de referências — continuação

Foram reabertas as páginas primárias da ACL Anthology para R02–R05, R07 e R08, o texto da dbt para R06, a política de segurança do DuckDB para R09, e as documentações oficiais de uv e GitHub para R10/R11. Títulos, anos e aplicações resumidas em `docs/01-fundamentacao.md` são compatíveis com os resumos consultados. As versões PDF de R02, R03, R04 e R07 foram abertas para conferir método e limitações relevantes. R01 apresentava uma divergência: DOI do resumo SIGMOD de 1979, enquanto a referência mais adequada para a exposição completa é o artigo de *ACM Transactions on Database Systems* do mesmo ano; `docs/referencias.md` foi corrigido. Isso é uma conferência direcionada, **não** leitura crítica integral de todas as fontes nem avaliação de licenças de redistribuição. Esses gates seguem abertos antes do congelamento.

## Catálogo v0.3 após parecer R1 — 03/12/2026

R1 informou que não participou da criação das perguntas. Revisou os 18 itens em conversa: 15 mantidos, MET-02, MET-04 e TIME-04 reescritos, nenhum removido. As respostas e motivos estão em [REVIEW_RESULTS.md](REVIEW_RESULTS.md). MET-04 e TIME-04 deixaram de depender de regras fictícias consideradas pouco críveis; a distribuição atual é 8 determinados, 3 ambíguos, 4 por regra e 3 irrespondíveis. A revisão foi conceitual e não conferiu o SQL. Não houve coleta principal nem alteração para acomodar saída de modelo.

TIME-04 agora usa `completed_order_value_by_order_date`: valor dos itens de pedidos registrados em novembro e concluídos até 15/12 inclusivo, implementado como cutoff exclusivo de 16/12 UTC. O SQL de referência em `lab_semantica/oracle/` e o template controlado em `compiler.py` são independentes. No contraste fixo de sete pedidos, `completed_sales_value` para confirmações em novembro dá **194000** centavos; a nova métrica para registros em novembro até o cutoff de TIME-04 dá **196000**. Um teste adicional inclui confirmação em 15/12 e exclui a de 16/12. As três expectativas originais de EXP-001 permanecem 260000, 180000 e 160000 centavos; os arquivos históricos de referência da fase 1 mantêm suas seis métricas originais.

Com `UV_OFFLINE=1` e cache/Python locais ao workspace, `uv run --locked ruff check .` e `uv run --locked ruff format --check .` passaram. A suíte completa passou **92 testes e 14 skips** antes do ajuste de inclusividade do dia 15. Após esse ajuste, a suíte focada `uv run --locked pytest tests/test_reference.py tests/test_catalogue_runner.py tests/test_compiler.py -q -o cache_dir=.cache/v03-cutoff-pytest --basetemp=.cache/v03-cutoff-tests` passou **42 testes**; Ruff check/format passou novamente. A [CI do commit `948acca`](https://github.com/lucasvidalsilva/lab-semantica-dados/actions/runs/47249700508) passou em Ubuntu e Windows com `uv sync --locked`, suíte completa, Ruff e ensaio roteirizado. Conferência independente do SQL, leitura integral de fontes e aprovação do protocolo continuam pendentes.

## Demonstração local e carrossel — 03/12/2026

O mantenedor escolheu transformar o laboratório em uma demonstração profissional acessível, sem exigir modelo instalado ou coleta principal. `lab_semantica.site_data` gera `site/data.json` a partir do catálogo v0.3, das definições e do oráculo no dataset fixo de sete pedidos. O teste de integridade confere equivalência exata com esses insumos. A página estática foi aberta por servidor HTTP local; `data.json` respondeu 200, com 18 casos. As telas de desktop (1440 px) e largura reduzida (500 px) foram inspecionadas visualmente. O carrossel HTML de seis slides foi exportado para PDF; cada slide foi renderizado para inspeção, um problema de contraste no slide 5 foi corrigido e o PDF final contém seis páginas.

`uv sync --locked` completou offline com cache local. `uv run --locked pytest -q -o cache_dir=.cache/pytest-showcase --basetemp=.cache/tests-showcase` passou **96 testes e 14 skips**. Os skips são testes Docker opt-in. Após formatação de um trecho, `uv run --locked ruff check .`, `uv run --locked ruff format --check .` e `node --check site/app.js` passaram. O teste da CLI com `examples/time04-response.json` retornou 196000 centavos e `pending_review`; a saída registra hashes, resposta, plano e julgamento. A busca local por padrões comuns de chave não encontrou correspondências nos arquivos de entrega. Nenhuma chamada de modelo, API paga ou infraestrutura externa foi usada nesta demonstração.

As condições A/B/C continuam sendo um desenho de pesquisa, sem alegação de vitória ou taxa de acerto. O SQL do oráculo ainda aguarda revisão independente antes de uma coleta comparativa. O repositório permanece privado; a página e o PDF só serão acessíveis publicamente após decisão explícita do mantenedor.

A CI do commit `a337390` ([execução 47256888057](https://github.com/lucasvidalsilva/lab-semantica-dados/actions/runs/47256888057)) concluiu com sucesso em Ubuntu e Windows: sync locked, testes, Ruff, formatação e ensaio de engenharia. O workflow de Pages foi versionado com disparo manual, mas não executado; o repositório continua privado.
