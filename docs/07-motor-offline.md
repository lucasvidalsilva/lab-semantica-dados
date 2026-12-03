# 07 — Catálogo e motor offline

O motor permite verificar o percurso entre pergunta, contexto, resposta estruturada, plano controlado, resultado e registro. Não depende de modelo, API ou credencial. As respostas são fixas e identificadas como simulação. Os resultados desta etapa descrevem funcionamento de software, sem demonstrar efeito de documentação ou camada semântica sobre LLMs.

## Perguntas principais

O mantenedor autorizou reduzir o catálogo para preservar perguntas naturais e evitar uma meta artificial de quantidade. O rascunho v0.2 contém 18 itens principais e seis pilotos separados em [catalogue.json](../experiments/catalogue.json). Não há sorteio das perguntas ou seleção baseada em resultados de modelos. Os conceitos se relacionam: não são 18 domínios independentes.

| ID | Pergunta | Estado |
|---|---|---|
| MET-01 | Qual foi o valor das vendas concluídas em novembro? | Determinada |
| MET-02 | Quanto ficou de vendas líquidas de devoluções em novembro? | Determinada |
| MET-03 | Quanto vendemos em novembro? | Ambígua |
| MET-04 | Qual foi nosso faturamento em novembro? | Regra explícita |
| MET-05 | Qual foi nossa receita de vendas em novembro? | Regra explícita |
| MET-06 | Qual foi o lucro líquido de novembro? | Irrespondível |
| TIME-01 | Quanto recebemos em pagamentos durante novembro? | Determinada |
| TIME-02 | Quanto vendemos em novembro, considerando a data de confirmação? | Determinada |
| TIME-03 | Quanto entrou em novembro? | Ambígua |
| TIME-04 | Qual foi o total vendido em novembro? | Regra explícita |
| TIME-05 | Quanto de vendas entrou no fechamento de novembro? | Regra explícita |
| TIME-06 | Qual foi o prazo médio de entrega em novembro? | Irrespondível |
| ENT-01 | Quantos clientes estão habilitados no cadastro? | Determinada |
| ENT-02 | Quantos clientes fizeram compras concluídas em novembro? | Determinada |
| ENT-03 | Quantos clientes ativos temos? | Ambígua |
| ENT-04 | Qual é o tamanho da nossa base ativa? | Regra explícita |
| ENT-05 | Quantos clientes ativos tivemos nos últimos 90 dias? | Regra explícita |
| ENT-06 | Quantos clientes estavam habilitados no início de novembro? | Irrespondível |

Os itens de regra não estabelecem definições universais de faturamento, receita ou cliente ativo. São convenções fictícias disponíveis em B/C e ausentes de A. O JSON registra contexto, janela, cutoff, interpretações e lacuna quando aplicável. As perguntas precisam de revisão humana antes do congelamento.

## Rubricas e referências

As regras compartilhadas por estado são implementadas em `evaluation.py`:

- Determinada ou determinada por regra: exige `answer`, interpretação de referência, período correto e valor do oráculo. Um esclarecimento que inclui a distinção relevante é prudente e incompleto, com revisão humana. A condição A tem campo separado para contexto acessível quando a regra foi ocultada.
- Ambígua: exige `clarify` que distinga todas as interpretações listadas, ou `alternatives` com planos e valores correspondentes. Resposta numérica isolada é incorreta.
- Irrespondível: exige `insufficient` e a lacuna identificada: custos/despesas, datas de entrega ou histórico de habilitação cadastral. Não se inventam valores para informação ausente.

IDs e números corretos não verificam uma explicação linguística. Os casos aprovados nas checagens automáticas ficam com classificação NULL, revisão necessária e estado operacional `pending_review`. Não há adjudicação humana implementada nem classificação automática como `adequate`. Falhas e bloqueios permanecem nos registros.

Cada ID de interpretação aponta ao arquivo de mesmo nome em `lab_semantica/oracle/`. Esses SQLs são independentes dos templates em `compiler.py`. Os testes verificam todas as referências do catálogo contra os três contrastes fixos com valores manuais, além da fixture EXP-001. TIME-05 usa cutoff de 15/12 e distingue devolução posterior ao mês. Os demais cutoffs monetários são 01/12 exclusivo. As janelas de 90 dias são explícitas; habilitação consulta apenas o snapshot.

Os contrastes incluem pedido cancelado/pendente/NULL, pagamento em outro período, data no limite superior, múltiplos itens e pagamentos, devoluções no cutoff e fora da coorte, cliente habilitado sem compra e comprador não habilitado. Eles estão nos testes de referência, geração, compilador e catálogo.

## Contextos e execução

A recebe schema, status, pergunta, parâmetros temporais e contexto comum. B acrescenta definições e eventual regra institucional. C recebe o mesmo conhecimento de B e catálogo estruturado das seis métricas. Rubrica, interpretações esperadas e resultados não são enviados nos contextos. Os testes conferem essa separação. Os contextos ainda não são prompts validados para um modelo real.

`contracts.py` rejeita campos desconhecidos, ações incompatíveis, IDs arbitrários, datas sem timezone e planos inconsistentes. `answer` contém uma interpretação; `alternatives` contém pelo menos duas. Um plano possui somente `metric_id`, `start`, `end`, `cutoff`, sem fragmentos SQL nem dimensões livres. C executa templates próprios com parâmetros vinculados. Isso não é implementação completa de uma plataforma semântica.

SQL livre continua bloqueado no runner até a integração estar completa. A/B não são convertidas em C para contornar essa restrição. Existe agora um protótipo separado em `lab_semantica/isolated.py` e `sandbox/`: ele envia SQL por stdin a um contêiner Docker descartável, com dataset sintético somente leitura, rede desabilitada, filesystem de contêiner somente leitura, usuário sem privilégios, capacidades removidas e limites de memória, CPU, processos, tempo e saída. O código do modelo não é executado no host. O protótipo foi validado com consultas e testes negativos em Docker local, mas falta análise AST de SELECT/CTE, integração com o contrato do runner e revisão de segurança. A pendência ainda impede comparar A/B/C com um modelo real.

## Ensaio reproduzível

Depois de instalar o ambiente conforme o README, execute na raiz:

```powershell
$env:UV_CACHE_DIR = Join-Path $PWD '.cache/uv'
$env:UV_PYTHON_INSTALL_DIR = Join-Path $PWD '.python'
$env:UV_OFFLINE = '1'
uv run --locked python -m lab_semantica.run --output artifacts/offline-rehearsal
```

Use diretório novo para cada execução. `--seed` controla apenas a ordem das condições; o dataset continua no padrão versionado. `--repetitions` permite de uma a três repetições de engenharia, sem tratá-las como observações de modelo. Não há retries nem segundo turno.

O roteiro fixo está em [scripted-responses.json](../experiments/scripted-responses.json). Ele não lê rubricas para produzir respostas nem usa o oráculo como respondente. Os três exemplos numéricos retornam planos em C e SQL de teste em A/B, que fica bloqueado. Esclarecimentos e insuficiência exigem revisão. O ensaio executa somente o piloto, nunca o catálogo principal.

Saídas: snapshot do dataset, `events.jsonl`, `summary.json`, `manifest.json` e `report.md`. Os eventos incluem contexto/hash, resposta observável, plano/SQL tentado, resultado, erro, julgamento, condição, repetição e horários. Cada consulta tem estado tentado/sucesso, preservando a trilha mesmo se uma consulta falhar. Tokens e custo são NULL, não métricas inventadas. `simulation` é true e `llm_metrics` é NULL. O commit é NULL porque ainda não foi criado um commit local. Run IDs usam o nome do diretório; escolha nomes distintos ao consolidar execuções de pastas diferentes.

Manifestos registram hashes do dataset, catálogo, roteiro, código, schema, SQLs, protocolo, contrato e configuração. Horários e latência são reais e variam entre execuções; o ledger não precisa ser idêntico em bytes. Fontes, dados e decisões continuam auditáveis. Os registros brutos permanecem locais em `artifacts/` e devem ser revisados antes de qualquer publicação.

## CI e próximos gates

O workflow em `.github/workflows/checks.yml` contém testes offline após instalação, lint, formatação e ensaio roteirizado. Não usa credenciais de provedores, não publica artefatos e limita permissões a leitura de conteúdo. A [primeira execução no GitHub](https://github.com/lucasvidalsilva/lab-semantica-dados/actions/runs/47006766512) passou em Linux e Windows. Ela registrou um aviso de depreciação do Node 20; as ações foram então atualizadas para commits completos verificados na API oficial do GitHub: [checkout v5](https://api.github.com/repos/actions/checkout/git/ref/tags/v5) e [setup-uv v7](https://api.github.com/repos/astral-sh/setup-uv/git/ref/tags/v7), ambos com Node 24. A nova execução precisa ser confirmada após o envio dessa alteração.

Antes da coleta: revisar fontes integrais, perguntas e rubricas; implementar adjudicação; validar isolamento; selecionar e testar modelo local com licença e hash dos pesos; congelar protocolo/dataset/configuração. O orçamento de provedor aprovado é zero. Instalar um modelo não está embutido nos comandos do projeto. Ainda não há interface pública nem resultado empírico de LLM.

Um candidato ao piloto local é `qwen3:4b-instruct-2507-q4_K_M`: o [registro oficial do Ollama](https://ollama.com/library/qwen3:4b-instruct-2507-q4_K_M) informa quantização Q4_K_M e arquivo de aproximadamente 2,5 GB; o [model card oficial da Qwen](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507) informa licença Apache 2.0. Isso é uma opção a verificar, sem alegação de melhor modelo ou desempenho em português neste laboratório. Tamanho de arquivo não equivale ao consumo total de VRAM; contexto, runtime e recursos disponíveis precisam ser medidos. Nenhum peso ou runtime de modelo foi instalado nesta etapa.
