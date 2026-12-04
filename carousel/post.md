Uma consulta SQL pode executar perfeitamente e, ainda assim, responder a uma pergunta diferente daquela que fizemos.

Pense em “quanto vendemos em novembro?”. Num conjunto de sete pedidos fictícios, encontrei três respostas possíveis: R$ 2.760 em pedidos registrados, R$ 1.940 em vendas concluídas e R$ 1.740 depois das devoluções consideradas até 30/11.

Os números não competem entre si. Cada um segue uma regra de data, estado e corte. O problema aparece quando apresentamos um deles sem dizer qual regra escolhemos.

Construí um laboratório para abrir essa caixa: dá para alternar as definições, ver os pedidos que entraram ou saíram, acompanhar o cálculo e ler o SQL de referência. Também usei o mesmo dataset para contrastar pagamentos, prazos e a definição de “cliente ativo”.

O carrossel conta o caso e conecta a discussão à modelagem de dados e à pesquisa sobre perguntas ambíguas traduzidas em SQL. A investigação publicada é determinística e reproduzível. A comparação proposta com modelos de linguagem continua como extensão, sem resultados inventados.

Antes de calcular uma métrica, precisamos saber o que ela significa.

Explore os pedidos na demonstração: https://lucasvidalsilva.github.io/lab-semantica-dados/

Código, consultas e metodologia: https://github.com/lucasvidalsilva/lab-semantica-dados

#EngenhariaDeDados #SQL #AnalyticsEngineering
