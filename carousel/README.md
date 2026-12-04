# Materiais de publicação

- [PDF final, nove páginas 4:5](carrossel.pdf)
- [PNGs individuais, 1080 × 1350](png/)
- [Prévia conjunta](preview.png)
- [Texto final do LinkedIn](post.md)
- [ZIP para revisão e publicação](publication-kit.zip)

O ZIP contém somente PDF, nove PNGs, prévia e texto. Os arquivos-fonte editáveis são [index.html](index.html) e [slides.css](slides.css).

## Sistema visual

Grid de 1080 × 1350 px, margens internas de 76 px, páginas escuras e claras alternadas. A paleta usa azul quase preto (`#0a1719`), papel (`#f2eee3`), verde para definição (`#b8e986`), coral para exceção e verde azulado para confirmação. Arial sustenta leitura; Consolas identifica dados, datas e referências. A [ilustração original do terminal](../site/terminal-pixel.png) aparece na capa; diagramas e barras foram desenhados em HTML, CSS e SVG.

As barras da página 2 são proporcionais aos valores de [site/data.json](../site/data.json). A [verificação editorial](../tests/test_publication.py) compara os números principais entre artefato, README, fonte do carrossel e legenda. Os resultados são determinísticos; a comparação A/B/C com LLM não foi realizada.

## Exportação e revisão

Cada `section.slide` é uma página. `?slide=1` a `?slide=9` isolam as páginas para exportação em 1080 × 1350 px. O CSS define a página 4:5 para impressão com fundos. Os PNGs, a prévia e o PDF foram renderizados e inspecionados individualmente; o [registro de validação](../docs/06-reproducao.md) guarda comandos e resultados.
