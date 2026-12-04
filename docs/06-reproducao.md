# Reprodução

## Ambiente

Python 3.12, uv, DuckDB, pytest e Ruff. As versões resolvidas estão em [uv.lock](../uv.lock); `.python-version` fixa o runtime usado no desenvolvimento. A primeira sincronização pode baixar Python e pacotes. O laboratório não chama API de modelo nem requer credenciais.

```powershell
uv sync --locked
uv run --locked pytest
uv run --locked ruff check .
uv run --locked ruff format --check .
```

Em ambiente sem acesso aos caches globais, defina `UV_CACHE_DIR` e `UV_PYTHON_INSTALL_DIR` para diretórios locais. A [CI 47266044378](https://github.com/lucasvidalsilva/lab-semantica-dados/actions/runs/47266044378) passou em Ubuntu e Windows no commit da entrega.

## Estudo determinístico e demonstração

```powershell
uv run --locked python -m lab_semantica.findings
uv run --locked pytest tests/test_findings.py tests/test_reference.py
```

A geração confere as sete métricas por cálculo de linhas e SQL DuckDB, além das interpretações das 18 perguntas. Atualiza [data.json](../site/data.json) e `data.js` somente após a conferência. A [demo pública](https://lucasvidalsilva.github.io/lab-semantica-dados/) também pode ser aberta por [arquivo local](../site/index.html), sem servidor. O [relato](08-resultados.md) mostra os pedidos, pagamentos, clientes e devoluções participantes.

O [workflow manual de Pages](../.github/workflows/pages.yml) publica `site/`. O [deploy 47266210360](https://github.com/lucasvidalsilva/lab-semantica-dados/actions/runs/47266210360) passou. O endereço público respondeu HTTP 200 para HTML, JavaScript e imagem; `data.json` retornou sete pedidos, 18 perguntas e 276000, 194000 e 174000 centavos nas três métricas centrais.

## Dados e referências

```powershell
uv run --locked python -m lab_semantica --dataset fixture --output artifacts/fixture
uv run --locked python -m lab_semantica --dataset generated --output artifacts/generated
```

Use diretório novo a cada execução; a CLI recusa sobrescrita. A fixture tem quatro pedidos e expectativas manuais de 260000, 180000 e 160000 centavos. O gerador padrão acrescenta três contrastes fixos e cem pedidos determinados por semente. Com `--extra-orders 0`, os sete pedidos fixos produzem 276000, 194000 e 174000 centavos para pedidos registrados, vendas concluídas e vendas líquidas de novembro. O [teste de aceitação](../tests/test_reference.py) e os [SQLs de referência](../lab_semantica/oracle/) verificam as definições. O [snapshot EXP-001](../experiments/exp-001/README.md) preserva a referência inicial de quatro pedidos.

Cada execução grava `dataset.duckdb`, `dataset.json`, `references.json` e `manifest.json`. O manifesto inclui configuração e hashes de arquivos e dados lógicos. Valores monetários usam centavos inteiros; datas usam UTC e limite superior exclusivo. O arquivo DuckDB físico não precisa ter bytes idênticos em sistemas diferentes para que o snapshot lógico coincida.

## Teste uma resposta própria

O [exemplo TIME-04](../examples/time04-response.json) pode ser fornecido à CLI sem instalar um modelo:

```powershell
uv run --locked python -m lab_semantica.check_response --question TIME-04 --condition C --response examples/time04-response.json --output artifacts/minha-checagem
```

No dataset fixo, o resultado é 196000 centavos para pedidos criados em novembro e concluídos até 15/12. `pending_review` indica que contrato e número passaram, enquanto a explicação ainda exige revisão humana. SQL direto de A/B só roda com `--docker-exe` explícito, no contêiner descrito em [arquitetura](05-arquitetura.md).

Para exercitar o percurso sem modelo, rode `uv run --locked python -m lab_semantica.run --output artifacts/ensaio`. O ensaio usa apenas seis pilotos com respostas fixas rotuladas como simulação; não gera taxas de acerto de LLM.

## Verificação desta entrega

Em 04/12/2026, no Windows com Python 3.12.15: `uv sync --locked`, Ruff check e format check passaram. A suíte comum passou com **98 testes e 14 pulados**. Com `LAB_DOCKER_EXE` apontando ao Docker Desktop local, a suíte completa passou com **112 testes**, inclusive os 14 de isolamento. O pytest recebeu `-p no:cacheprovider --basetemp .cache/pytest-final2-20261204` porque o TEMP global não era gravável nesta sessão; isso não alterou as asserções.

A demo foi aberta via `file://` em desktop e em largura móvel efetiva de 500 px. Os nove PNGs têm 1080 × 1350 px. O PDF foi renderizado e inspecionado: nove páginas de 810 × 1013 pt (4:5, com arredondamento do navegador), sem cortes ou sobreposição após corrigir o rodapé da página 2. `node --check` passou nos dois JavaScripts da demo.

## Alcance da evidência

R1 revisou conceitualmente as 18 perguntas e pediu três reescritas; o [parecer](revisao-catalogo.md) não conferiu SQL. O protocolo v0.3 não foi congelado e não houve coleta A/B/C. A [rubrica](04-avaliacao.md) define a futura avaliação.
