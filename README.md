# Lab Semântica de Dados

**Uma consulta pode executar sem erro e responder à pergunta errada.** Este laboratório usa uma loja fictícia para mostrar por que “quanto vendemos?” pode significar pedidos registrados, vendas concluídas ou vendas líquidas.

![Prévia da página interativa do laboratório](site/preview.png)

A [página interativa](site/index.html) permite explorar **18 perguntas**, alternar o contexto das condições A/B/C, ver as consultas de referência e comparar valores calculados sobre sete pedidos sintéticos fixos. É HTML, CSS e JavaScript puro; não há login, API paga ou backend. O arquivo [data.json](site/data.json) é gerado pelo oráculo Python, não digitado à mão.

Veja também o [carrossel de seis páginas](carousel/carrossel.pdf), com [fonte HTML editável](carousel/index.html), preparado para apresentar o caso sem atribuir resultados a modelos.
O [texto sugerido para o post](carousel/post.md) explicita o alcance da evidência.

## Experimente em dois minutos

Requer [uv](https://docs.astral.sh/uv/getting-started/installation/) e Python 3.12. Na raiz do repositório:

```powershell
uv sync --locked
uv run --locked pytest
uv run --locked python -m http.server 8765 --directory site
```

Abra **http://127.0.0.1:8765**. Para verificar os números da página, rode `uv run --locked python -m lab_semantica.site_data` e execute os testes novamente. O teste de integridade confere que `site/data.json` coincide com o catálogo e o oráculo atuais.

## Teste uma resposta própria

O laboratório não exige instalar um modelo. Gere uma resposta JSON com a ferramenta de sua escolha ou edite o [exemplo de TIME-04](examples/time04-response.json); depois confira o contrato e o resultado:

```powershell
uv run --locked python -m lab_semantica.check_response --question TIME-04 --condition C --response examples/time04-response.json --output artifacts/minha-checagem
```

O exemplo retorna **196000 centavos** para pedidos registrados em novembro e concluídos até 15/12 no dataset de sete pedidos. A saída fica em `artifacts/minha-checagem/check.json`. `pending_review` significa que números e estrutura passaram, mas a explicação textual ainda exige julgamento humano. SQL direto nas condições A/B só é executado com `--docker-exe` explícito e o contêiner isolado construído conforme a [arquitetura](docs/05-arquitetura.md).

## O que é evidência aqui

- **Dados e oráculo:** fixture de quatro pedidos com valores manuais de 260000, 180000 e 160000 centavos; contraste fixo de sete pedidos para testar datas, status e devoluções; gerador determinístico maior disponível.
- **Protocolo:** 18 perguntas principais em três famílias, seis pilotos separados e rascunho v0.3 revisado conceitualmente por R1. Condição A recebe schema; B acrescenta definições; C acrescenta catálogo e compilador de métricas.
- **Verificação:** testes, Ruff, CI em Windows/Ubuntu e trilha de hashes. A página mostra apenas referências sintéticas. **Não há resultado comparativo de LLM nem alegação de que B ou C venceu.**

Para aprofundar, leia [metodologia](docs/02-metodologia.md), [modelagem](docs/03-modelagem.md), [avaliação](docs/04-avaliacao.md), [reprodução](docs/06-reproducao.md) e [evidências de validação](planning/VALIDATION.md). O [roadmap](planning/ROADMAP.md) separa o laboratório demonstrável de uma eventual coleta com modelos.

Projeto de [lucasvidalsilva](https://github.com/lucasvidalsilva). Código original sob [MIT](LICENSE). Dados e perguntas são sintéticos; não use informações de empresa ou credenciais nos testes.
