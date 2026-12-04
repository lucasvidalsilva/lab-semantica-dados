# Relatório final de qualidade

## Problema corrigido

No commit anterior (`2715d9c`), `README.md` tinha **um byte**: uma quebra de linha. O arquivo bruto do GitHub devolvia o mesmo conteúdo; a falha estava no artefato versionado, não na renderização externa. O README foi reescrito com a pergunta de pesquisa, demonstração, três métricas, limites e reprodução. No commit `641f2a5`, a API do GitHub informou 4.748 bytes; a página renderizada respondeu HTTP 200 e exibiu o título, a tabela e as imagens.

## Refinamentos da entrega

- **Carrossel:** página 2 apresenta primeiro a pergunta e os três números; a página 3 explica as sete linhas por base comum, acréscimos e devoluções. As páginas 5, 7 e 8 ganharam diagramas de relações, esclarecimento e dupla conferência. A última página aponta para o laboratório público e o código.
- **Demonstração:** cada pedido mostra **ENTRA** ou **FICA FORA**, com motivo textual, datas, estado e devolução. Foco de teclado, contraste, casos do catálogo, filtros e datas foram revisados.
- **Rastreabilidade:** [testes editoriais](../tests/test_publication.py) comparam números e proporções de barras ao [artefato calculado](../site/data.json). A dupla implementação Python/DuckDB confere consistência computacional, não valida de forma independente a definição de negócio.
- **Publicação:** [PDF](../carousel/carrossel.pdf), [nove PNGs](../carousel/png/), [prévia](../carousel/preview.png), [legenda](../carousel/post.md), [fontes editáveis](../carousel/) e [ZIP de publicação](../carousel/publication-kit.zip) estão juntos em `carousel/`.

## Revisão editorial

| Leitor | Critério observado |
|---|---|
| Iniciante | A página 2 desperta a dúvida; a 3 mostra a origem de cada resultado antes de definir ambiguidade. |
| Engenheiro de dados | Datas, estados, cortes, IDs, grão e SQL continuam rastreáveis; resultados são reproduzidos por dois caminhos. |
| Liderança técnica | O repositório expõe modelagem, implementação, testes, isolamento e comunicação sem alegar métricas de IA inexistentes. |
| Leitor do LinkedIn | Capa, contraste proporcional, esclarecimento prático e conclusão formam uma narrativa independente do repositório. |

Os metadados do artigo de Codd foram conferidos no registro do DOI. A [fonte primária do AmbiQT](https://aclanthology.org/2023.emnlp-main.436/) confirma mais de 3 mil exemplos com duas traduções SQL plausíveis. O carrossel não atribui esses resultados ao laboratório.

## Validação e limite

Comandos, resultados de testes, inspeção de navegador, PDF e links estão em [reprodução](06-reproducao.md). O [CI](https://github.com/lucasvidalsilva/lab-semantica-dados/actions/runs/47271688716) e o [deploy do Pages](https://github.com/lucasvidalsilva/lab-semantica-dados/actions/runs/47271720793) passaram para `641f2a5`. A página pública respondeu HTTP 200; no navegador, a troca para vendas concluídas mostrou R$ 1.940 e o motivo de exclusão do pedido 006, sem rolagem horizontal a 390 px. A investigação principal é determinística e está concluída. O protocolo A/B/C com LLM continua separado, sem coleta principal ou taxa de acerto alegada.
