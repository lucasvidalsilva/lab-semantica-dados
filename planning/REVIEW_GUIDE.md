# Revisão independente do catálogo — rascunho

Este roteiro deve ser entregue a uma pessoa que não escreveu as perguntas nem viu respostas do modelo. O objetivo é detectar formulações artificiais, ambiguidades omitidas e referências inadequadas **antes** de congelar o protocolo.

Leia [modelagem](../docs/03-modelagem.md), [metodologia](../docs/02-metodologia.md), [rubrica](../docs/04-avaliacao.md) e [catálogo](../experiments/catalogue.json). Use a fixture pequena para verificar exemplos, sem ler saídas do modelo. O catálogo tem 18 itens principais e seis pilotos; os pilotos são separados e não entram na avaliação.

Para cada item, anote:

| Campo | Pergunta ao revisor |
|---|---|
| Clareza | Uma pessoa de negócio faria essa pergunta naturalmente? Quais termos soam artificiais? |
| Contexto | O período, a unidade e as regras fornecidas permitem a ação prevista? |
| Ambiguidade | Há outra interpretação material e plausível que a rubrica omitiu? |
| Referência | O conceito e a consulta de referência correspondem à intenção declarada? |
| Independência | O item acrescenta um contraste real ou repete outro item? |
| Decisão | Manter, reescrever ou remover, com motivo. |

Observe em especial MET-04/MET-05 e TIME-04/TIME-05: as regras institucionais fictícias precisam ser críveis e distinguíveis. Para ENT-03/ENT-05, verifique a janela de 90 dias e a diferença entre habilitação e compra. Para itens irrespondíveis, confirme que a lacuna indicada não pode ser preenchida pelas tabelas existentes.

Registre nome ou identificador escolhido pelo revisor, data, IDs examinados e comentários. Podemos publicar apenas um resumo anônimo da revisão, mantendo o registro completo local. Divergências devem ser resolvidas antes do congelamento; não modifique respostas de referência para acomodar o modelo. Se um item mudar após coleta, publique outra versão e marque a análise como exploratória.

Não há aprovação presumida: este documento prepara a revisão e não declara que ela ocorreu.
