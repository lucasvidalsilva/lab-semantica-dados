# Arquitetura e fronteiras

## Investigação determinística concluída

Os [sete pedidos fixos](../lab_semantica/data.py) são calculados por linhas em [findings.py](../lab_semantica/findings.py) e conferidos contra os [SQLs de referência](../lab_semantica/oracle/) no DuckDB. A geração falha se algum valor divergir. O mesmo processo exporta [data.json](../site/data.json) e `data.js`, consumidos pela [demonstração estática](../site/index.html). Ambos são gerados, não editados manualmente.

```text
dataset fixo ─→ cálculo por linhas ─┐
             └→ SQL DuckDB ─────────┴→ conferência → artefato da demo
```

O arquivo JavaScript permite abrir a demo diretamente no navegador, sem servidor. [Resultados e limites](08-resultados.md) separam esta evidência da futura comparação com LLM.

## Extensão experimental A/B/C

O [catálogo](../experiments/catalogue.json) descreve as perguntas; o [compilador](../lab_semantica/compiler.py) implementa as métricas conhecidas da condição C e não altera o oráculo.

```text
pergunta + contexto A/B/C → resposta estruturada → plano/SQL → execução → checagem → registro
                                         ↑                  ↑
                                      contrato       oráculo de referência
```

A recebe schema e pergunta. B acrescenta definições de negócio. C dispõe das mesmas definições e de um catálogo executável de sete métricas. Essa comparação é um desenho experimental, ainda sem resultados de LLM. As respostas fixas de [scripted-responses.json](../experiments/scripted-responses.json) exercitam o motor e são identificadas como simulação. B e C também diferem no mecanismo de execução; uma comparação futura medirá o pacote, não o efeito isolado da representação.

## SQL fornecido externamente

SQL de modelo é entrada não confiável. No ensaio padrão, A/B ficam bloqueadas. A execução opcional exige Docker: o [executor](../lab_semantica/isolated.py) envia a consulta para o [worker](../sandbox/worker.py) em um contêiner descartável, sem rede, com banco sintético montado em leitura e limites de recursos. O worker aceita somente consultas e um formato de resultado restritos. A análise de SQL complementa o isolamento; não é garantia absoluta. O compilador C usa templates controlados e parâmetros vinculados.

## Rastreabilidade

A geração grava snapshot, referências, versão, configuração e SHA-256. O ensaio registra respostas observáveis, consultas tentadas, resultados, erros e classificações. A checagem automática preserva `pending_review` quando a explicação exige julgamento humano. Número correto não vira adequação semântica por suposição.

A [CI](../.github/workflows/checks.yml) executa dependências bloqueadas, testes, Ruff e ensaio offline em Windows e Ubuntu, sem credenciais de modelo. A [reprodução](06-reproducao.md) registra comandos e resultados.
