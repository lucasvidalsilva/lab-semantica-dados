Uma consulta SQL pode executar sem erro e ainda responder à pergunta errada.

No mesmo conjunto de sete pedidos sintéticos, “quanto vendemos em novembro?” produz R$ 2.760 em pedidos registrados, R$ 1.940 em vendas concluídas ou R$ 1.740 em vendas líquidas após devoluções. Cada valor segue uma regra diferente de data, status e corte.

Construí um laboratório reproduzível para tornar essas escolhas visíveis: dados determinísticos, SQL de referência, 18 perguntas catalogadas, testes contrastivos e um exemplo HTML que deixa alternar as definições. O README leva do enunciado à regra, ao código e à evidência. Também há uma CLI para conferir uma resposta JSON própria sem instalar modelo ou usar API paga.

O protocolo propõe comparar schema isolado, definições documentadas e métricas governadas. Essa comparação com LLM **ainda não foi coletada**; os valores do carrossel são referências do dataset sintético, não taxas de acerto de modelo.

Explore e questione: https://github.com/lucasvidalsilva/lab-semantica-dados

#SQL #EngenhariaDeDados #AnalyticsEngineering #DataQuality
