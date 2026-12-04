Uma consulta SQL pode rodar perfeitamente e ainda responder à pergunta errada.

Peguei uma pergunta comum — “Quanto vendemos em novembro?” — e calculei três leituras sobre os mesmos sete pedidos sintéticos: R$ 2.760 em pedidos registrados, R$ 1.940 em vendas concluídas e R$ 1.740 em vendas líquidas após devoluções.

O ponto é a definição: data de criação ou confirmação? Pedidos pendentes entram? Até quando uma devolução altera o resultado?

Transformei isso em um laboratório reproduzível. Há 18 perguntas exploráveis, SQL de referência, dataset determinístico, testes e uma página interativa. Também dá para conferir uma resposta JSON própria sem instalar modelo ou usar API paga.

O desenho A/B/C compara níveis de contexto semântico, mas ainda não há coleta comparativa com LLM. Os valores do carrossel são referências calculadas no dataset sintético, não métricas de desempenho de modelo.

Explore o código e a demonstração: https://github.com/lucasvidalsilva/lab-semantica-dados

#SQL #EngenhariaDeDados #AnalyticsEngineering #DataQuality
