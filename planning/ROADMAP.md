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

Evidência e limites: [validação local](VALIDATION.md). A pasta recebida não contém `.git`; a reprodução limpa foi verificada por cópia dos arquivos de projeto, sem reutilizar `.venv` nem artefatos de saída. O protocolo continua rascunho; revisão humana, fontes integrais e licenciamento permanecem pendentes na fase 0.

## Fase 2 — Catálogo e motor (fatia offline implementada)

- [x] Construir rascunho de 18 itens principais e seis pilotos; validar IDs e referências.
- [ ] Revisar com humano independente os itens e as rubricas antes de congelar.
- [x] Implementar contrato estrito, contextos A/B/C, respostas fixas identificadas e runner offline.
- [x] Implementar compilador controlado e bloqueio total de SQL livre; testar ausência de execução dos payloads negativos.
- [ ] Integrar executor isolado de SQL livre a A/B e validar AST, limites e contratos de saída. Protótipo Docker foi testado separadamente; ainda não participa do runner.
- [x] Implementar checagens automáticas, pendências humanas, eventos, hashes e relatório de engenharia.
- [ ] Implementar adjudicação humana e reavaliação dos registros antes da análise principal.
- [x] Preparar CI sem segredos, com ações fixadas por SHA completo verificado.
- [x] Validar CI no GitHub em Linux e Windows após o primeiro envio autorizado.

Aceite: pipeline completo offline com respostas de teste identificadas; segurança revisada; falhas e denominadores registrados. Nenhuma execução externa sem aprovação.

O ensaio dos seis pilotos funciona sem modelo instalado nem API. Bloqueios de A/B são evidência da proteção ativa, não desempenho inferior dessas condições. A fase não está concluída: isolamento de SQL, revisão humana, adjudicação e execução remota da CI continuam pendentes. Não iniciar coleta principal nem UI.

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
