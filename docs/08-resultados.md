# Resultados da investigação determinística

**Escopo:** sete pedidos sintéticos fixos, novembro de 2026 em UTC, catálogo v0.3. Este estudo está concluído para os cálculos e contrastes abaixo. Ele **não** mede desempenho de LLM nem confirma as hipóteses comparativas A/B/C. O [artefato gerado](../site/data.json) guarda dados, pertinência de cada registro, referências e hashes; `python -m lab_semantica.findings` o reproduz a partir do gerador, do catálogo e do oráculo.

## A pergunta do gestor

“Quanto vendemos em novembro?” não determina qual data, estado e tratamento de devoluções usar. O cálculo por registros em Python foi comparado a cada SQL de referência DuckDB; o gerador interrompe se houver divergência. Essa segunda implementação confere a consistência computacional, mas não substitui a validação independente da definição de negócio.

| Leitura | Pedidos que entram | Cálculo | Resultado |
|---|---|---:|---:|
| Valor registrado em novembro | 001, 002, 003, 004, 006, 007 | 1000 + 500 + 800 + 300 + 70 + 90 | **R$ 2.760** |
| Valor concluído por confirmação em novembro | 001, 003, 005, 007 | 1000 + 800 + 50 + 90 | **R$ 1.940** |
| Valor líquido da coorte, devoluções até 30/11 | mesmos quatro pedidos; desconta REF003 | 1940 − 200 | **R$ 1.740** |

O pedido **005** foi registrado em 31/10 e confirmado em 01/11: entra em vendas concluídas, mas não em pedidos registrados em novembro. O **006** foi registrado em 30/11 e confirmado em 01/12: faz o caminho inverso. Os pedidos **002** (cancelado) e **004** (status desconhecido) entram no valor *registrado* porque essa métrica não filtra status, mas não são vendas concluídas. A devolução **REF007**, de R$ 40, ocorreu em 01/12 e fica fora do corte de 30/11. Logo, nenhum dos três números responde sozinho à intenção não especificada do gestor. “Pedidos registrados” não é receita.

## Outros contrastes do mesmo domínio

| Dimensão | Evidência no dataset fixo | Consequência |
|---|---|---|
| Data de criação versus confirmação | TIME-02 soma **R$ 1.940** por confirmações em novembro. TIME-04 soma **R$ 1.960** por pedidos criados em novembro e concluídos até 15/12. | A escolha da data troca 005 por 006 e altera o total em R$ 20. O dia 15/12 é incluído por corte exclusivo em 16/12. |
| Data de pagamento | Pagamentos de novembro: PAY001 R$ 1.000, PAY003 R$ 800 e PAY005a R$ 20, total **R$ 1.820**. | Caixa recebido não é o mesmo que valor de pedidos nem vendas confirmadas. |
| Corte de devolução | TIME-05 usa a coorte confirmada em novembro e devoluções anteriores a 15/12: REF003 R$ 200 + REF007 R$ 40. | O fechamento definido para esse corte é **R$ 1.700**; o valor líquido com corte em 01/12 é R$ 1.740. |
| Entidade “cliente ativo” | Habilitados no cadastro atual: C01 e C02, **2**. Compradores com conclusão em novembro: C01, C03 e C04, **3**. | Cadastro habilitado e compra recente medem grupos diferentes; C02 não comprou e C03/C04 não constam como habilitados. |
| Informação ausente | MET-06 pede lucro líquido sem custos/despesas; TIME-06 pede prazo de entrega sem datas de entrega; ENT-06 pede habilitação histórica com apenas snapshot atual. | Nenhum dos três valores pode ser inferido com segurança. NULL ou ausência de coluna não deve virar zero. |

Os contrastes de status também são testados com pedidos `pending`, `cancelled` e NULL em [testes de referência](../tests/test_reference.py). Eles alteram o total registrado sem alterar o total concluído.

## O que uma definição explícita resolve

O item [MET-03](../experiments/catalogue.json) deixa “vendemos” sem definição e admite três interpretações materiais. MET-01, MET-02 e MET-04 explicitam conclusão, devolução ou registro e apontam para uma única operação. ENT-03 admite duas leituras de “cliente ativo”; ENT-04 fornece uma regra institucional para o cadastro, e ENT-05 fornece uma janela de compra de 90 dias. Isso demonstra **resolução lógica da ambiguidade nos itens escritos**. Não demonstra que um LLM responderia melhor após receber contexto.

## Conclusão e limites

O erro semântico pode ocorrer antes da execução: uma consulta válida implementa uma definição, mas a pergunta não escolhe necessariamente aquela definição. Comparar apenas sintaxe ou sucesso de execução deixa essa lacuna invisível. A saída responsável é tornar a regra explícita, pedir esclarecimento quando necessário e reconhecer dados ausentes.

O dataset é pequeno, autoral e sintético; não representa uma empresa. A revisão R1 cobriu naturalidade e coerência conceitual das 18 perguntas, não os SQLs. A conferência independente do oráculo, adjudicação humana e congelamento do protocolo permanecem exigências para uma eventual coleta A/B/C. B e C mudam representação e mecanismo ao mesmo tempo; essa comparação futura não isolaria o efeito do formato. Respostas roteirizadas verificam apenas engenharia.

## Viabilidade da extensão com LLM

Em 04/12/2026, `ollama list` mostrou `qwen3:4b-instruct-2507-q4_K_M` instalado localmente (2,5 GB). O daemon Docker respondeu com versão 29.10.1 e os 14 testes opcionais de SQL isolado passaram. Há, portanto, recursos locais para um ensaio sem provedor pago.

**A coleta principal não foi executada:** o oráculo ainda exige conferência independente por pessoa de dados, a adjudicação humana não foi operacionalizada e o protocolo v0.3 permanece rascunho. Rodar A/B/C agora e divulgar percentuais confundiria teste de infraestrutura com evidência científica. A [rubrica](04-avaliacao.md) também observa que número coincidente não basta para adequação semântica.

## Reprodução

```sh
uv sync --locked
uv run --locked python -m lab_semantica.findings
uv run --locked pytest tests/test_findings.py tests/test_reference.py
```

O teste verifica valores, IDs dos registros participantes, cutoffs e igualdade byte a byte entre o JSON versionado e a geração atual. Os comandos completos de CI e os demais testes estão em [reprodução](06-reproducao.md).
