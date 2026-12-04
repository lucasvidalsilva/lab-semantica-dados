# Laboratório de Semântica de Dados

**Ambiguidade semântica na interpretação de dados**

Uma investigação aplicada sobre a distância entre uma consulta válida e uma resposta que representa a intenção de quem perguntou.

## Motivação

Quando alguém pergunta «quanto vendemos?», o cálculo pode representar pedidos registrados, vendas concluídas ou vendas líquidas de devoluções. As três consultas podem executar corretamente. Sem uma definição compartilhada, porém, não há garantia de que a resposta represente a intenção original.

O problema ganha importância quando modelos de linguagem passam a traduzir perguntas de negócio em consultas SQL. Este laboratório investiga como diferentes formas de representar o contexto afetam essa tradução, incluindo situações em que responder imediatamente não é a atitude adequada.

## O que será entregue

- Dataset sintético comercial, determinístico e documentado, com casos de ambiguidade intencionais.
- Catálogo de perguntas e referências verificadas, independente dos modelos avaliados.
- Motor local para comparar estratégias de interpretação, executar consultas com segurança e registrar evidências.
- Relatório técnico com resultados, erros, custo, limitações e instruções de reprodução.
- Interface pública para explorar resultados previamente registrados, sem exigir credenciais dos visitantes.

Não se pretende demonstrar superioridade universal de uma ferramenta, criar uma nova teoria científica ou construir um agente empresarial completo. O laboratório é uma investigação aplicada de escopo deliberadamente limitado.

## Estado atual

**Fundamentos validados e motor offline em desenvolvimento.** Além dos dados e do oráculo, existem 18 perguntas principais, seis pilotos, contratos de resposta, contextos A/B/C, compilador restrito, execução SQL isolada por opção explícita e ensaio com respostas fixas identificadas. O protocolo está no rascunho v0.3 após revisão conceitual independente; a conferência independente do SQL e o congelamento ainda faltam. Uma sondagem técnica de modelo local foi registrada, sem resultado comparativo, benchmark principal ou aplicação publicada. O orçamento de provedor é zero. Consulte o [parecer](planning/REVIEW_RESULTS.md), as [decisões](planning/DECISIONS.md), a [validação](planning/VALIDATION.md) e o [motor offline](docs/07-motor-offline.md).

## Comece aqui

1. [Fundamentação](docs/01-fundamentacao.md)
2. [Metodologia](docs/02-metodologia.md)
3. [Modelagem e regras](docs/03-modelagem.md)
4. [Contrato de avaliação](docs/04-avaliacao.md)
5. [Arquitetura e segurança](docs/05-arquitetura.md)
6. [Referências](docs/referencias.md)
7. [Primeiro experimento](experiments/exp-001/README.md)
8. [Roadmap e aceites](planning/ROADMAP.md)

Para continuar com Codex, leia [AGENTS.md](AGENTS.md) e utilize [START_HERE.md](START_HERE.md).

## Reprodução local

Requer uv e Python 3.12.15 (o uv pode provisioná-lo). Em PowerShell, execute na raiz:

```powershell
$env:UV_CACHE_DIR = Join-Path $PWD '.cache/uv'
$env:UV_PYTHON_INSTALL_DIR = Join-Path $PWD '.python'
uv sync --locked
uv run --locked pytest
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked python -m lab_semantica --dataset fixture --output artifacts/fixture
uv run --locked python -m lab_semantica --dataset generated --output artifacts/generated
```

A instalação inicial requer os pacotes e o runtime disponíveis em cache ou acesso à rede. Depois de instalada, a geração e os testes são locais; use `UV_OFFLINE=1` no ambiente para impedir downloads pelo uv. Cada saída exige diretório novo e contém banco DuckDB, snapshot JSON, referências e manifesto com hashes. Na fixture: pedidos registrados **260000**, vendas concluídas **180000** e vendas líquidas **160000** centavos. Esses valores validam o oráculo; não medem adequação de modelos.

Detalhes de versões, invariantes, formatos e reprodução offline em [Reprodução e implementação](docs/06-reproducao.md).

Para testar o percurso completo com respostas roteirizadas, sem instalar modelo nem usar API:

```powershell
uv run --locked python -m lab_semantica.run --output artifacts/offline-rehearsal
```

O comando gera eventos, manifesto e relatório. Executa planos controlados em C, bloqueia SQL livre em A/B e conserva julgamentos pendentes de revisão. **É um teste de engenharia, sem comparação de desempenho entre modelos ou condições.**

## Autoria e licenciamento

Projeto autoral de **lucasvidalsilva**. Código original sob [licença MIT](LICENSE), confirmada pelo mantenedor. Não redistribuir datasets ou materiais de terceiros sem verificar seus termos.
