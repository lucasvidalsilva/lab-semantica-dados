# 06 — Implementação e reprodução da fase 1

O protocolo de pesquisa permanece rascunho v0.1. Esta implementação verifica dados sintéticos e referências computacionais; não executa modelos nem produz métricas de adequação. Os gates de revisão humana e fontes integrais continuam em vigor.

## Ambiente

Ambiente validado: Windows x86-64, Python 3.12.15, uv 0.12.22, DuckDB 1.5.6, pytest 9.2.0 e Ruff 0.17.6. As versões de pacotes e hashes das distribuições estão no lockfile real gerado por `uv lock`. `.python-version` fixa o patch do runtime; `pyproject.toml` restringe a série 3.12. Não houve validação em Linux ou macOS.

Na raiz, em PowerShell:

```powershell
$env:UV_CACHE_DIR = Join-Path $PWD '.cache/uv'
$env:UV_PYTHON_INSTALL_DIR = Join-Path $PWD '.python'
uv sync --locked
uv run --locked pytest
uv run --locked ruff check .
uv run --locked ruff format --check .
```

Os dois diretórios locais evitam escrita em caches globais. No ambiente restrito usado, o provisionamento inicial do Python exibiu avisos ao tentar criar atalho global e registro do Windows; o runtime local funcionou normalmente pelo uv. Esses atalhos não são requisitos. Em outros shells, configure as mesmas variáveis com caminhos absolutos equivalentes; somente PowerShell foi validado.

Na primeira instalação pode haver download do Python e dos pacotes. Não há acesso a serviços de dados ou APIs de modelos. Para reproduzir sem downloads após instalar dependências:

```powershell
$env:UV_OFFLINE = '1'
uv sync --locked
uv run --locked pytest
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked python -m lab_semantica --dataset fixture --output artifacts/fixture
uv run --locked python -m lab_semantica --dataset generated --output artifacts/generated
```

Cada comando de geração exige diretório novo. Para repetir, use outro nome, por exemplo `artifacts/fixture-repeat`. `UV_OFFLINE` controla downloads do uv; não constitui bloqueio de rede do sistema operacional. A aplicação só contém geração e consultas locais confiáveis.

## Dados e escolhas explícitas

- `lab_semantica/schema.sql`: seis tabelas com PK/FK e CHECKs. Valores unitários em BIGINT, quantidades positivas e aritmética de agregação em HUGEINT para não transbordar o produto intermediário BIGINT. Saídas em inteiros Python; nenhuma conversão monetária via float.
- `lab_semantica/data.py`: linhas tipadas, fixture mínima explícita e gerador versão `1`, semente padrão `202611`, âncora `2026-11-01T00:00:00Z`. Sem leitura de relógio, UUID ou estado global de RNG.
- `lab_semantica/database.py`: carregamento transacional e validações entre tabelas, com rollback completo em falhas. Os CHECKs protegem linhas; regras entre tabelas são verificadas ao carregar, não por triggers. Alterações diretas posteriores exigem nova validação.
- `lab_semantica/oracle/*.sql`: seis referências escritas diretamente das definições, sem usar totais calculados pelo gerador. Não existe compilador da condição C. `reference.py` executa apenas esses arquivos e vincula datas como parâmetros.
- `tests/`: valores manuais, casos inválidos, fronteiras temporais, invariâncias, múltiplos itens/pagamentos/devoluções, reprodução entre processos e hashes de regressão.

O dataset ampliado contém a fixture, três contrastes fixos e `--extra-orders` pedidos adicionais (padrão 100). Exemplo de configuração alternativa:

```powershell
uv run --locked python -m lab_semantica --dataset generated --seed 42 --extra-orders 5 --output artifacts/custom
```

A semente só governa os pedidos adicionais; fixture e contrastes fixos permanecem iguais. O gerador usa `random.Random` do Python fixado e operações inteiras. Para a mesma versão de código, runtime, seed e tamanho, o snapshot lógico é reproduzível. A expansão é pequena e discriminante, sem pretensão de representar estatisticamente uma empresa.

O banco usa TIMESTAMPTZ e sessão UTC. Períodos e cutoff têm limite superior exclusivo. O oráculo exige `start < end <= cutoff` e datas com timezone: o valor líquido representa a coorte completa confirmada no período. Cutoffs anteriores ao fechamento exigiriam outra especificação. `enabled_customers` consulta o snapshot inteiro e ignora o período; `purchasing_customers` recebe intervalo explícito, sem inferir uma janela de 90 dias. O primeiro não deve ser interpretado como estado histórico.

## Artefatos e rastreabilidade

Cada geração produz:

| Arquivo | Conteúdo |
|---|---|
| `dataset.duckdb` | Seis tabelas validadas, para inspeção local confiável |
| `dataset.json` | Linhas ordenadas pela chave primária, campos tipados pelo schema e datas UTC |
| `references.json` | Valores, unidades, período e cutoff explícitos |
| `manifest.json` | Configuração, contagens, versões e SHA-256 dos snapshots, código, SQL, lockfile e item de desenvolvimento |

JSON usa UTF-8 sem BOM, chaves ordenadas, indentação de dois espaços e LF final. O hash do dataset identifica esse snapshot lógico serializado, não os bytes físicos do DuckDB. Manifestos de ambientes com versões diferentes podem divergir; o hash lógico e os valores continuam verificáveis. Não se exige igualdade binária entre arquivos DuckDB. Parquet não foi introduzido porque não há consumidor que o necessite.

As evidências pequenas em `experiments/exp-001/*-reference.json` são mantidas no projeto; bancos e saídas regeneráveis ficam em `artifacts/`, ignorado pelo Git. Os valores manuais de Q01 não foram modificados. A fotografia do dataset ampliado é uma regressão gerada por esta execução, não um segundo oráculo independente. Alterar a geração exige justificar a mudança, atualizar sua versão e revisar fingerprints; nenhum dataset ou protocolo foi congelado para coleta principal.

A pasta inicial foi recebida sem `.git`; posteriormente o repositório foi inicializado, versionado e enviado ao GitHub privado após autorização do mantenedor. Os hashes permitem examinar os arquivos concretos, sem substituir revisão ou versionamento. O registro dos comandos e a reprodução em cópia limpa da fase 1 estão em [VALIDATION.md](../planning/VALIDATION.md).

Na continuidade, Git local foi inicializado e `origin` configurado, ainda sem commit ou push. O registro acima descreve a condição original da fase 1.

## Limites de segurança e escopo

A conexão desabilita acesso externo do DuckDB como defesa adicional. Isso não é sandbox. Somente o schema e SQLs locais confiáveis são executados; não existe entrada para SQL de modelos. A CLI cria arquivos apenas na saída explicitamente indicada e recusa sobrescrita, mas não é interface para usuários não confiáveis. Não há isolamento para código arbitrário, runner, adapter de LLM, catálogo principal, CI, interface ou infraestrutura externa nesta fase.

Os componentes posteriores de catálogo, contratos, compilador e ensaio roteirizado estão descritos em [Motor offline](07-motor-offline.md). Eles preservam o bloqueio de SQL livre e não tornam o isolamento ou a coleta principal disponíveis.
