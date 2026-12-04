# Parecer independente do catálogo — primeira rodada concluída

Revisor: R1 (identificador escolhido na conversa; informou não ter participado da criação das perguntas). Data: 03/12/2026. Protocolo examinado: rascunho v0.2. Este registro transcreve decisões comunicadas pelo revisor. A primeira rodada cobriu a naturalidade das perguntas e a coerência conceitual das referências; **não** constitui conferência independente do SQL do oráculo nem congelamento do protocolo. Nenhuma referência foi alterada para acomodar um modelo.

| ID | Parecer de R1 | Observação e encaminhamento |
|---|---|---|
| MET-01 | Manter | Sem ressalvas. |
| MET-02 | Reescrever | Sugestão: “Quanto ficaram as vendas líquidas de novembro após as devoluções?”. R1 aprovou a frase de apoio “Considere os pedidos confirmados em novembro e as devoluções registradas até 30 de novembro.” Preservar cutoff exclusivo de 01/12 UTC ao implementar. |
| MET-03 | Manter como item ambíguo | R1 observou que a pergunta serve ao teste de ambiguidade se as leituras plausíveis forem documentadas; não serviria como item de interpretação única. O protocolo mede ambiguidade, portanto o item permanece ambíguo. |
| MET-04 | Reescrever | Pergunta original soa natural, mas R1 considerou não crível definir “faturamento” incluindo pedidos cancelados e pendentes. Sugestão: “Qual foi o valor total dos pedidos registrados em novembro?”. A nova redação é determinada pelo próprio enunciado; a alocação de itens por estado no protocolo precisa ser revista antes do congelamento. |
| MET-05 | Manter | R1 considerou a pergunta natural e a regra de pedidos concluídos sem descontar devoluções crível para relatório operacional. |
| MET-06 | Manter | R1 considerou a pergunta comum no negócio e confirmou que custos e despesas ausentes impedem calcular lucro líquido. |
| TIME-01 | Manter | R1 confirmou que “recebemos em pagamentos durante novembro” pede filtro pela data de pagamento. |
| TIME-02 | Manter | R1 confirmou que “data de confirmação” torna claro o filtro temporal e que a soma dos itens é compatível. |
| TIME-03 | Manter como item ambíguo | R1 considerou natural a ambiguidade entre valor de pedidos registrados e dinheiro recebido em pagamentos. |
| TIME-04 | Reescrever | R1 considerou boa a pergunta, mas julgou sem sentido incluir cancelados e pendentes no “total vendido”. Após comparar remover versus criar contraste temporal, escolheu a segunda opção e aprovou: “Qual foi o valor dos pedidos registrados em novembro que foram concluídos até 15 de dezembro?”. |
| TIME-05 | Manter | R1 considerou crível a regra de fechamento gerencial com cutoff de devoluções. |
| TIME-06 | Manter | R1 considerou realista a pergunta e correta a insuficiência por falta de datas de entrega. |
| ENT-01 | Manter | R1 confirmou que a pergunta e o uso do estado atual do cadastro são coerentes. |
| ENT-02 | Manter | R1 confirmou contagem distinta de clientes com pedido concluído no mês. |
| ENT-03 | Manter como item ambíguo | R1 confirmou a ambiguidade entre habilitação cadastral e compra recente. |
| ENT-04 | Manter | R1 considerou coerente a pergunta se a definição de “base ativa” for regra interna explícita. |
| ENT-05 | Manter | R1 considerou crível a janela de 90 dias por compra, independentemente da habilitação atual. |
| ENT-06 | Manter | R1 considerou comum a pergunta e correta a insuficiência por ausência de histórico de status cadastral. |

Resumo da primeira rodada: 15 itens mantidos, três pedidos de reescrita (MET-02, MET-04 e TIME-04), zero removidos. R1 aprovou as três novas redações e a frase de apoio de MET-02. O rascunho v0.3 as incorpora: MET-04 e TIME-04 passam a determinados; TIME-04 usa uma referência temporal nova. “Até 15 de dezembro” inclui o dia 15, com cutoff técnico exclusivo em 16/12. O catálogo e o protocolo ainda não foram congelados. Falta conferência independente do SQL do oráculo e aprovação final.
