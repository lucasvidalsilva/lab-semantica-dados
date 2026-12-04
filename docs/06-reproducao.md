# Reprodução

## Ambiente

Python 3.12, uv, DuckDB, pytest e Ruff. As versões resolvidas estão em [uv.lock](../uv.lock); `.python-version` fixa o runtime usado no desenvolvimento. A primeira sincronização pode baixar Python e pacotes. O laboratório não chama API de modelo nem requer credenciais.

```powershell
uv sync --locked
uv run --locked pytest
uv run --locked ruff check .
uv run --locked ruff format --check .
```

Em ambiente sem acesso aos caches globais, defina `UV_CACHE_DIR` e `UV_PYTHON_INSTALL_DIR` para diretórios locais antes desses comandos. A [CI](https://github.com/lucasvidalsilva/lab-semantica-dados/actions) executa a mesma base de verificações em Ubuntu e Windows. O último resultado verificado antes desta revisão foi a [execução 47257092573](https://github.com/lucasvidalsilva/lab-semantica-dados/actions/runs/47257092573), com sucesso nas duas plataformas.

## Dados e referências

```powershell
uv run --locked python -m lab_semantica --dataset fixture --output artifacts/fixture
uv run --locked python -m lab_semantica --dataset generated --output artifacts/generated
```

Use um diretório novo a cada execução; a CLI recusa sobrescrita. A fixture tem quatro pedidos e expectativas manuais de 260000, 180000 e 160000 centavos para pedidos registrados, vendas concluídas e vendas líquidas. O gerador padrão acrescenta três contrastes fixos e cem pedidos determinados por semente. Com `--extra-orders 0`, os sete pedidos fixos produzem 276000, 194000 e 174000 centavos nas mesmas três leituras de novembro. O [teste de aceitação](../tests/test_reference.py) e os [SQLs independentes](../lab_semantica/oracle/) verificam essas definições. O snapshot em [EXP-001](../experiments/exp-001/README.md) preserva a referência inicial.

Cada execução grava `dataset.duckdb`, `dataset.json`, `references.json` e `manifest.json`. O manifesto inclui configuração e hashes de arquivos e dados lógicos. Os valores monetários são centavos inteiros; datas usam UTC e limite superior exclusivo. O DuckDB físico não precisa ter bytes idênticos em sistemas diferentes para que o snapshot lógico coincida.

## Teste uma resposta própria

O [exemplo TIME-04](../examples/time04-response.json) pode ser fornecido à CLI sem instalar um modelo:

```powershell
uv run --locked python -m lab_semantica.check_response --question TIME-04 --condition C --response examples/time04-response.json --output artifacts/minha-checagem
```

No dataset fixo, o resultado é 196000 centavos para pedidos registrados em novembro e concluídos até 15/12. `pending_review` significa que contrato e número passaram, enquanto a explicação textual ainda requer revisão humana. SQL direto de A/B só é executado com `--docker-exe` explícito, após construir o contêiner descrito em [arquitetura](05-arquitetura.md).

Para exercitar o percurso completo sem modelo, rode `uv run --locked python -m lab_semantica.run --output artifacts/ensaio`. O ensaio usa apenas seis pilotos com respostas fixas rotuladas como simulação; não gera taxas de acerto de LLM.

## Alcance da evidência

Testes, fixtures e CI verificam a implementação e a reprodução. R1 revisou conceitualmente as 18 perguntas e pediu três reescritas; a [revisão](revisao-catalogo.md) não conferiu o SQL. O protocolo v0.3 ainda não foi congelado e não houve coleta comparativa A/B/C. A definição de adequação e os denominadores de uma eventual coleta estão em [avaliação](04-avaliacao.md).

## Verifica??o desta entrega

Em 04/12/2026, no Windows com Python 3.12.15: `uv sync --locked` concluiu; `uv run --locked ruff check .` e `uv run --locked ruff format --check .` passaram. A su?te comum passou com **98 testes e 14 pulados**. Com `LAB_DOCKER_EXE` apontando para o Docker Desktop local, a su?te completa passou com **112 testes**, inclusive os 14 de isolamento. O `pytest` recebeu `-p no:cacheprovider --basetemp .cache/pytest-all-20261204` porque o TEMP global do sistema n?o era grav?vel nesta sess?o; isso n?o alterou o c?digo nem asser??es.

A demo foi aberta via `file://` em navegador desktop e em largura m?vel efetiva de 500 px; a sele??o da m?trica l?quida e do caso TIME-04 apareceu com R$ 1.740 e R$ 1.960, respectivamente. Os nove PNGs t?m 1080 ? 1350 px. O PDF foi renderizado novamente e inspecionado: nove p?ginas de 810 ? 1013 pt (propor??o 4:5 arredondada pelo navegador), sem corte ou sobreposi??o ap?s a corre??o do rodap? da p?gina 2. `node --check` passou para os dois JavaScripts da demo.
