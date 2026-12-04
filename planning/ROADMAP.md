# Roadmap e gates

## Fase 0 — Fundação (entregue como rascunho)

- [x] Identidade, fundamentação inicial e referências.
- [x] Proposta de protocolo, modelagem, avaliação e arquitetura.
- [ ] Revisão integral de fontes e aprovação humana do protocolo.
- [x] Confirmar licença antes da publicação: MIT para código original, autoria pública `lucasvidalsilva`.

## Fase 1 — Dados e oráculo (implementada e validada localmente)

- [x] Criar pyproject, lockfile real, lint e testes; documentar comandos.
- [x] Implementar schema, fixture mínima, gerador determinístico e validações.
- [x] Escrever consultas de referência independentes e testes contrastivos.
- [x] Validar os três valores de EXP-001 e relações de invariância.

Aceite: checkout limpo reproduz fixture e resultados sem rede nem API após instalar dependências; testes e lint executados; nenhuma métrica de LLM simulada como real.

Evidência e limites: [validação local](VALIDATION.md). A reprodução limpa da fase 1 foi verificada por cópia dos arquivos de projeto, sem reutilizar `.venv` nem artefatos de saída; depois o Git foi inicializado e a CI Linux/Windows passou. O protocolo continua rascunho; revisão humana e leitura integral das fontes permanecem pendentes. Licença MIT foi confirmada posteriormente.

## Fase 2 — Catálogo e motor (fatia offline implementada)

- [x] Construir rascunho de 18 itens principais e seis pilotos; validar IDs e referências.
- [ ] Concluir revisão humana antes de congelar. R1 revisou naturalidade e referências conceituais dos 18 itens e aprovou três reescritas; falta conferir SQL do oráculo e aprovar protocolo v0.3.
- [x] Implementar contrato estrito, contextos A/B/C, respostas fixas identificadas e runner offline.
- [x] Implementar compilador controlado e bloqueio de SQL livre por padrão; testar ausência de execução dos payloads negativos no host.
- [x] Integrar executor isolado de SQL livre ao contrato de A/B/C por opção explícita, com allowlist AST, limites e contrato de saída; validar em Docker local. O ensaio roteirizado padrão mantém SQL livre desativado.
- [x] Implementar checagens automáticas, pendências humanas, eventos, hashes e relatório de engenharia.
- [ ] Implementar adjudicação humana e reavaliação dos registros antes da análise principal.
- [x] Preparar CI sem segredos, com ações fixadas por SHA completo verificado.
- [x] Validar CI no GitHub em Linux e Windows após o primeiro envio autorizado.

Aceite: pipeline completo offline com respostas de teste identificadas; segurança revisada; falhas e denominadores registrados. Nenhuma execução externa sem aprovação.

O ensaio dos seis pilotos funciona sem API. Bloqueios de A/B no ensaio padrão são evidência da proteção ativa, não desempenho inferior dessas condições. A fase não está concluída: revisão humana, adjudicação e revisão final da execução isolada continuam pendentes. A CI Linux/Windows foi validada; testes Docker são opt-in locais. Não iniciar coleta principal nem UI.

## Fase 3 — Coleta e análise

- [ ] Ler fontes integrais, revisar piloto, congelar protocolo e hashes.
- [ ] Aprovar modelo local, parâmetros, limites de recursos e retenção após piloto; executar coleta. Orçamento de provedor: zero. Ollama e Qwen3 4B foram instalados e passaram por uma sondagem técnica, sem coleta principal.
- [ ] Gerar relatório a partir dos registros e revisar erros.

Aceite: manifesto, dados, métricas, consultas, limites e resultados negativos auditáveis; reprodução local da avaliação.

## Fase 4 — Entrega pública

- [ ] Interface estática baseada em evidências registradas; acessibilidade e uso em mobile.
- [ ] README com instruções reais de reprodução, licença aprovada, revisão de segredos.
- [ ] Aprovação do mantenedor para publicar GitHub e interface.

Aceite: visitante consegue investigar casos e rastrear resultados sem credenciais.

## Fase 5 — Distribuição (standby)

Carrossel e texto já possuem direção editorial acordada em conversa. Revisar escrita, ilustração e identidade visual com resultados reais antes de publicar. Não antecipar resultados nem iniciar design agora.
