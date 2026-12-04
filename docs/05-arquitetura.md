# Arquitetura e fronteiras

## Investiga??o conclu?da

O caminho principal ? local e determin?stico: [sete pedidos fixos](../lab_semantica/data.py) s?o calculados por linhas em [findings.py](../lab_semantica/findings.py) e conferidos contra [SQL DuckDB](../lab_semantica/oracle/). A gera??o falha se os valores divergem. O mesmo processo exporta [data.json](../site/data.json) e `data.js`, consumidos pela [demonstra??o est?tica](../site/index.html). O arquivo JavaScript permite abrir a p?gina diretamente no navegador, sem servidor; ambos os artefatos s?o gerados, n?o editados manualmente. [Resultados e limites](08-resultados.md) separam esta evid?ncia da futura compara??o com LLM.

## Extens?o experimental A/B/C

O laboratório separa quatro responsabilidades: [dataset sintético](../lab_semantica/data.py), [SQL de referência](../lab_semantica/oracle/), [catálogo de perguntas](../experiments/catalogue.json) e [avaliação](../lab_semantica/evaluation.py). O [compilador](../lab_semantica/compiler.py) implementa apenas as métricas conhecidas da condição C; não escreve nem altera o oráculo.

```text
pergunta + contexto A/B/C → resposta estruturada → plano/SQL → execução → checagem → registro
                                         ↑                  ↑
                                      contrato       oráculo independente
```

A recebe schema e pergunta. B acrescenta definições de negócio. C dispõe das mesmas definições e de um catálogo executável de sete métricas. Essa comparação é um desenho experimental, ainda sem resultados de LLM. Respostas fixas em [scripted-responses.json](../experiments/scripted-responses.json) exercitam o motor e são identificadas como simulação.

## SQL fornecido externamente

SQL é entrada não confiável. No ensaio padrão, A/B ficam bloqueadas. A execução opcional exige Docker: o [executor](../lab_semantica/isolated.py) envia a consulta para o [worker](../sandbox/worker.py) em um contêiner descartável, sem rede, com banco sintético montado em leitura e limites de recursos. O worker aceita apenas consultas e um formato de resultado restritos. A análise de SQL complementa o isolamento; não é uma garantia absoluta. O [compilador C](../lab_semantica/compiler.py) usa templates controlados e parâmetros vinculados.

## Rastreabilidade

A geração grava snapshot, referências, versão, configuração e SHA-256. O ensaio registra respostas observáveis, consultas tentadas, resultados, erros e classificações. A checagem automática preserva `pending_review` quando a explicação exige julgamento humano. Não transforma número correto em adequação semântica por suposição.

A CI em [checks.yml](../.github/workflows/checks.yml) usa dependências bloqueadas, testes, Ruff e ensaio offline em Windows e Ubuntu, sem credenciais de modelo. Os comandos estão em [reprodução](06-reproducao.md). As limitações e métricas propostas estão em [avaliação](04-avaliacao.md).
