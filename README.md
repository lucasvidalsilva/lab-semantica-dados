# O SQL está correto. A resposta também?

Um gestor pergunta: **“Quanto vendemos em novembro?”** Uma consulta pode executar sem erro e, ainda assim, responder a uma definição que ele não tinha em mente. Este laboratório mostra onde a interpretação muda o resultado.

![Ilustração de um terminal exibindo três leituras possíveis](assets/readme-cover.png)

> **[Explore o laboratório interativo →](https://lucasvidalsilva.github.io/lab-semantica-dados/)**
>
> Troque a definição, veja quais pedidos entram, acompanhe devoluções e abra o SQL. Funciona também [como arquivo local](site/index.html).

## Uma pergunta, três resultados

<img src="assets/three-definitions.gif" width="720" alt="Os mesmos sete pedidos geram R$ 2.760 em pedidos registrados, R$ 1.940 em vendas concluídas ou R$ 1.740 em vendas líquidas.">

| Definição | Regra | Resultado |
|---|---|---:|
| **Pedidos registrados** | Pedidos criados em novembro, inclusive cancelado e estado desconhecido | **R$ 2.760** |
| **Vendas concluídas** | Pedidos concluídos e confirmados em novembro | **R$ 1.940** |
| **Vendas líquidas** | Vendas concluídas menos devoluções registradas até 30/11 | **R$ 1.740** |

São **três métricas distintas sobre os mesmos sete pedidos sintéticos**, não três contas concorrentes para uma métrica já definida. O pedido 005 foi criado em outubro e confirmado em novembro; o 006 fez o caminho inverso. A devolução de R$ 200 do pedido 003 reduz o líquido; a de R$ 40 do pedido 007 ocorreu em dezembro e fica fora do corte. “Pedidos registrados” **não é receita**.

A pergunta original não especifica data, estado ou tratamento de devoluções. Sem essa informação, escolher um único número seria assumir uma intenção que o gestor não declarou.

## Por que importa?

Dashboards, relatórios e sistemas que geram SQL com IA podem produzir números precisos para a **regra errada**. Validar a sintaxe e a execução de uma consulta é necessário; também é preciso conferir a definição de negócio e os registros que ela seleciona.

## O que a investigação demonstrou

A [investigação determinística](docs/08-resultados.md) vai além das três vendas:

- **Tempo:** R$ 1.940 por confirmação em novembro versus R$ 1.960 por criação em novembro e conclusão até 15/12.
- **Devolução:** R$ 1.740 com corte em 30/11 versus R$ 1.700 com corte em 14/12.
- **Entidade:** dois clientes habilitados no cadastro atual versus três compradores com conclusão no mês.
- **Dado ausente:** sem custos e despesas não há lucro líquido calculável; sem data de entrega não há prazo médio de entrega.

As regras explícitas resolvem a ambiguidade de certos enunciados. Isso não demonstra que um modelo de linguagem responderia melhor. O [catálogo](experiments/catalogue.json) reúne 18 perguntas, mas **não houve coleta principal com LLM**.

## Como funciona

```text
                    ┌─→ cálculo por registros em Python ─┐
dataset sintético ───┤                                    ├─→ comparação ─→ demo
       fixo          └─→ SQL de referência no DuckDB ──────┘
```

Os dois caminhos devem produzir os mesmos valores. Essa dupla implementação verifica **consistência computacional**; não valida de forma independente se a definição de negócio escolhida é a melhor para uma empresa real. A [demo pública](https://lucasvidalsilva.github.io/lab-semantica-dados/) usa o [artefato gerado](site/data.json), com IDs dos registros, SQL e hashes. Os [testes contrastivos](tests/test_reference.py) cobrem diferenças de data, estado, NULL e devolução.

## Reproduza

Requer [uv](https://docs.astral.sh/uv/getting-started/installation/) e Python 3.12:

```sh
uv sync --locked
uv run --locked python -m lab_semantica.findings
uv run --locked pytest
uv run --locked ruff check .
uv run --locked ruff format --check .
```

O gerador compara as implementações antes de atualizar `site/data.json` e `site/data.js`. Veja [modelo de dados](docs/03-modelagem.md), [SQLs](lab_semantica/oracle/), [reprodução detalhada](docs/06-reproducao.md) e [carrossel editorial](carousel/carrossel.pdf).

## Fundamentação e limites

A [fundamentação](docs/01-fundamentacao.md) e as [referências](docs/referencias.md) contextualizam o problema; a [rubrica](docs/04-avaliacao.md) distingue número correto de adequação semântica. O [protocolo A/B/C](docs/02-metodologia.md) é uma possível extensão com modelo local, ainda sem coleta. O conjunto de dados é pequeno e fictício: demonstra contrastes verificáveis, sem estimar sua frequência no mundo real.

Feito por [Lucas Vidal](https://github.com/lucasvidalsilva) · [Licença MIT](LICENSE).
