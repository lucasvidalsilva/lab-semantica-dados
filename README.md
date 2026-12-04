# O SQL está correto. A resposta também?

![Terminal ilustrado com três leituras para os mesmos dados](assets/readme-cover.png)

Um gestor pergunta: **“Quanto vendemos em novembro?”** A consulta pode executar sem erro e ainda escolher uma definição que o gestor não pretendia. Este laboratório torna visível o caminho entre pergunta, regra de negócio, SQL e resultado.

<img src="assets/three-definitions.gif" width="720" alt="Os mesmos pedidos geram R$ 2.760 registrados, R$ 1.940 concluídos ou R$ 1.740 líquidos.">

## Uma pergunta, três leituras

| Definição | Registros e data usados | Valor |
|---|---|---:|
| **Pedidos registrados** | Pedidos criados em novembro, incluindo cancelado e estado desconhecido: 001, 002, 003, 004, 006 e 007 | **R$ 2.760** |
| **Vendas concluídas** | Pedidos concluídos e confirmados em novembro: 001, 003, 005 e 007 | **R$ 1.940** |
| **Vendas líquidas** | Os mesmos concluídos, menos a devolução de R$ 200 registrada até 30/11 | **R$ 1.740** |

O pedido **005** foi criado em outubro e confirmado em novembro; o **006** foi criado em novembro e confirmado em dezembro. A devolução de **007** ocorreu em 01/12 e não entra no corte de 30/11. O valor registrado **não é receita**: contém um pedido cancelado e outro cujo estado é desconhecido. Nenhum dos três números, sozinho, revela qual definição o gestor tinha em mente.

> **[Explore os sete pedidos na demonstração interativa →](site/index.html)**
> Abra o arquivo no navegador, sem instalação ou servidor. Alterne as definições para ver registros incluídos, devoluções, cálculo e SQL. O repositório permanece privado até a publicação autorizada.

## Por que isso importa?

Indicadores, dashboards e respostas geradas por IA podem parecer precisos enquanto aplicam datas, estados ou entidades diferentes. A checagem de execução responde **“a consulta rodou?”**. A checagem semântica pergunta **“esta regra atende à intenção?”**.

## O que foi demonstrado

O [estudo determinístico](docs/08-resultados.md) cruza cálculos independentes por linhas com consultas DuckDB e mostra, no mesmo conjunto sintético:

- **Tempo:** R$ 1.940 por confirmação em novembro; R$ 1.960 por criação em novembro com conclusão até 15/12.
- **Corte:** R$ 1.740 em vendas líquidas com devoluções até 30/11; R$ 1.700 com corte em 14/12.
- **Entidade:** dois clientes habilitados no cadastro atual; três compradores com conclusão em novembro.
- **Dados ausentes:** não é possível calcular lucro líquido sem custos e despesas, nem prazo de entrega sem datas de entrega.

São **sete pedidos fixos** e **18 perguntas catalogadas**. As definições explícitas tornam determinadas algumas perguntas antes ambíguas; isso é uma conclusão lógica sobre os enunciados, **não** uma taxa de acerto de modelo.

## Como funciona

```text
dados sintéticos fixos ──→ cálculo por linhas ──┐
          │                                      ├─→ comparação → site/data.json
          └─→ DuckDB + SQL de referência ───────┘                  │
                    18 perguntas ───────────────────────→ demo estática
```

A [demonstração](site/index.html) lê um artefato gerado e versionado. O [catálogo](experiments/catalogue.json), o [modelo de dados](docs/03-modelagem.md), os [SQLs](lab_semantica/oracle/) e os [testes](tests/) permitem seguir cada resultado até os registros. Há também um [carrossel editorial de nove páginas](carousel/carrossel.pdf) e [seus PNGs](carousel/png/).

## Reproduza

Requer [uv](https://docs.astral.sh/uv/getting-started/installation/) e Python 3.12. Na raiz do repositório:

```sh
uv sync --locked
uv run --locked python -m lab_semantica.findings
uv run --locked pytest
uv run --locked ruff check .
uv run --locked ruff format --check .
```

O gerador confere cada referência com o SQL DuckDB antes de atualizar `site/data.json` e `site/data.js`. A [reprodução detalhada](docs/06-reproducao.md) explica fixture, hashes, execução e isolamento de SQL externo.

## Metodologia, referências e limites

A [fundamentação](docs/01-fundamentacao.md), a [avaliação](docs/04-avaliacao.md) e as [fontes](docs/referencias.md) aprofundam as decisões. O [protocolo A/B/C](docs/02-metodologia.md) propõe uma comparação futura com modelo local; **não houve coleta principal com LLM**. Respostas roteirizadas são testes de engenharia, não resultados de IA. O dataset é pequeno e inteiramente fictício; ele demonstra a divergência entre regras, sem estimar sua frequência em empresas reais.

Feito por [Lucas Vidal](https://github.com/lucasvidalsilva) · [Licença MIT](LICENSE).
