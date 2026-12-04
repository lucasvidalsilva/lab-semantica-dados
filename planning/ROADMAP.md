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

O ensaio dos seis pilotos funciona sem API. Bloqueios de A/B no ensaio padrão são evidência da proteção ativa, não desempenho inferior dessas condições. A CI Linux/Windows foi validada; testes Docker são opt-in locais. Adjudicação e revisão final do isolamento são requisitos de uma coleta comparativa, não da demonstração estática com referências sintéticas.

## Fase 3 — Laboratório demonstrável sem modelo obrigatório

- [x] Gerar dados de apresentação diretamente do catálogo e do oráculo, com hashes e teste de atualização.
- [x] Permitir que qualquer pessoa forneça uma resposta JSON para checagem local, sem instalar modelo; SQL livre exige Docker isolado explícito.
- [x] Validar página estática responsiva, navegação e reprodução local com lockfile.
- [x] Entregar carrossel visual de seis páginas que explica o contraste sem inventar desempenho de LLM.

Aceite: visitante entende o caso, explora perguntas e referências reais do dataset sintético, e reproduz os números sem credenciais. Não atribuir desempenho a A/B/C sem coleta real.

## Fase 4 — Compartilhamento

- [x] Implementar interface estática local baseada em referências calculadas, com acessibilidade e layout mobile.
- [x] Concluir README curto com acesso visual, reprodução, licença e revisão de segredos.
- [x] Preparar workflow manual de GitHub Pages com ações fixadas por SHA; ainda não executado.
- [ ] Obter aprovação do mantenedor para tornar repositório/site públicos.

Aceite: repositório público e página acessíveis, com links funcionais e sem credenciais.

## Extensão opcional — comparação com modelo local

Uma coleta A/B/C com modelo local continua possível, mas não é requisito para publicar este laboratório demonstrável. Se for feita, antes congelar protocolo, revisar integralmente fontes e SQL, validar piloto e isolamento, implementar adjudicação, registrar modelo/configuração/hashes e publicar falhas e denominadores. Ollama e Qwen3 4B foram sondados, sem coleta principal. Orçamento de provedor: zero. Não apresentar uma sondagem como comparação empírica.
