# Carrossel editorial

Nove páginas verticais 4:5 sobre ambiguidade semântica. [PDF final](carrossel.pdf) · [PNGs 1080 × 1350](png/) · [legenda do LinkedIn](post.md).

## Fonte e sistema visual

Edite [index.html](index.html) e [slides.css](slides.css). Cada `section.slide` é uma página. O CSS usa página de 1080 × 1350 px, margens internas de 78 px, fundo azul quase preto (`#0a1719`), papel (`#f2eee3`), verde de interpretação (`#b4e88c`), coral para exceções e tipografia de leitura em Arial com anotações monoespaçadas. A numeração, a linha de rodapé e as referências bibliográficas permanecem discretas. A ilustração original do terminal está em [site/terminal-pixel.png](../site/terminal-pixel.png).

Os números do texto foram conferidos contra [resultados](../docs/08-resultados.md) e [dados gerados](../site/data.json). Ao mudar o dataset, atualize o texto editorial e regenere todos os formatos. A página 8 deixa explícito que não há resultado de LLM.

## Exportação

Abra `index.html` no Edge ou Chromium e imprima em PDF com fundos gráficos, margens zero e cabeçalhos desativados. Para PNG individual, use `?slide=1` até `?slide=9` e capture a janela em 1080 × 1350 px, escala 1. O PDF e os PNGs versionados foram renderizados e inspecionados em 04/12/2026; [registro de validação](../docs/06-reproducao.md).
