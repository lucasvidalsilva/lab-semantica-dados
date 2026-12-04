# Lab Semântica de Dados

![Ilustração original em pixel art: um terminal exibe três leituras para os mesmos dados](assets/readme-cover.png)

> **SQL válido não garante resposta adequada.** Este laboratório usa uma loja fictícia para separar o que foi perguntado, a definição de negócio aplicada e o número que a consulta devolve.

## Uma pergunta, três resultados

<img src="assets/three-definitions.gif" width="720" alt="Animação alternando pedidos registrados: R$ 2.760; vendas concluídas: R$ 1.940; vendas líquidas: R$ 1.740, no mesmo conjunto sintético de novembro.">

| Leitura de “quanto vendemos em novembro?” | Regra aplicada | Referência |
|---|---|---:|
| Pedidos registrados | Itens de pedidos criados em novembro, qualquer status | **R$ 2.760** |
| Vendas concluídas | Itens de pedidos confirmados em novembro | **R$ 1.940** |
| Vendas líquidas | Concluídas, menos devoluções registradas até 30/11 | **R$ 1.740** |

São **sete pedidos sintéticos fixos**, com datas, status e devoluções escolhidos para distinguir essas regras. “Pedidos registrados” não é sinônimo de receita: inclui pedidos que não foram concluídos. Os [SQLs de referência](lab_semantica/oracle/) e os [testes contrastivos](tests/test_reference.py) permitem conferir os valores.

<details>
<summary><strong>Abra um exemplo de ambiguidade real</strong></summary>

“Quanto vendemos em novembro?” não informa qual das três leituras usar. Sem uma regra adicional, uma resposta adequada precisa pedir esclarecimento ou mostrar alternativas identificadas. Um número isolado pode coincidir com uma consulta correta e ainda interpretar a pergunta de forma indevida. Esse é o item [MET-03](experiments/catalogue.json); a [rubrica](docs/04-avaliacao.md) separa execução de adequação semântica.

</details>

## O estudo

A pergunta de pesquisa é: **como regras de negócio explícitas mudam a adequação de respostas analíticas produzidas por um LLM?** O protocolo [v0.3](docs/02-metodologia.md) propõe comparar a mesma pergunta e o mesmo dataset em três condições:

| Condição | Contexto disponível |
|---|---|
| **A** | Schema, tipos e pergunta |
| **B** | A + definições de negócio |
| **C** | B + catálogo de métricas com execução controlada |

O [catálogo](experiments/catalogue.json) tem **18 perguntas principais** de métricas, tempo e entidades, além de seis pilotos separados. Há perguntas determinadas, ambíguas, dependentes de regra e irrespondíveis por falta de dados. O revisor R1 examinou a naturalidade e a coerência conceitual dos 18 itens: 15 mantidos e três reescritos; o [parecer](docs/revisao-catalogo.md) delimita o que foi revisado.

**Estado da evidência:** dataset, oráculo, contrato, compilador, checagens e ensaio offline estão implementados e testados. **Ainda não há coleta A/B/C com LLM**, nem conclusão de que B ou C melhora resultados. O SQL do oráculo ainda precisa de conferência independente antes do congelamento do protocolo.

## Explore no repositório

- [Exemplo HTML interativo](examples/contrast.html) — abra o arquivo localmente para alternar as três definições e ver o SQL; não requer servidor.
- [Modelo de dados](docs/03-modelagem.md) e [schema DuckDB](lab_semantica/schema.sql) — grão, datas, status e centavos inteiros.
- [Fixture EXP-001](experiments/exp-001/README.md) — quatro pedidos com expectativas manuais de R$ 2.600, R$ 1.800 e R$ 1.600.
- [Avaliação](docs/04-avaliacao.md) — ações admissíveis, rubricas, métricas e denominadores.
- [Arquitetura](docs/05-arquitetura.md), [reprodução](docs/06-reproducao.md) e [fundamentação](docs/01-fundamentacao.md) — implementação e limites do estudo.

## Rode e confira

Requer [uv](https://docs.astral.sh/uv/getting-started/installation/) e Python 3.12. Na raiz do repositório:

```sh
uv sync --locked
uv run --locked pytest
uv run --locked ruff check .
uv run --locked ruff format --check .
```

Para testar uma resposta própria, edite o [JSON de TIME-04](examples/time04-response.json) e execute:

```sh
uv run --locked python -m lab_semantica.check_response --question TIME-04 --condition C --response examples/time04-response.json --output artifacts/minha-checagem
```

O exemplo calcula **196000 centavos** para pedidos registrados em novembro e concluídos até 15/12. `pending_review` indica que a checagem numérica passou, mas a explicação textual precisa de revisão humana. SQL fornecido nas condições A/B só roda com Docker isolado e opção explícita; veja [reprodução](docs/06-reproducao.md). Nenhum modelo, chave de API ou pagamento é necessário para explorar o laboratório.

## Apresentação

O [carrossel em PDF](carousel/carrossel.pdf) resume o caso e o [texto do post](carousel/post.md) contextualiza a evidência. A arte em pixel art é original deste repositório, inspirada apenas pelo clima de computação retrô.

Feito por [lucasvidalsilva](https://github.com/lucasvidalsilva) · [Licença MIT](LICENSE) · Dados inteiramente sintéticos.
