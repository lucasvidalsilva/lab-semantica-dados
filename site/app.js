"use strict";

const labels = {
  registered_order_value: "Pedidos registrados",
  completed_sales_value: "Vendas concluídas",
  completed_order_value_by_order_date: "Pedidos registrados e concluídos",
  net_completed_sales_value: "Vendas líquidas",
  cash_received: "Pagamentos recebidos",
  enabled_customers: "Clientes habilitados",
  purchasing_customers: "Clientes compradores",
};
const states = {
  determined: "Interpretação clara",
  ambiguous: "Ambígua",
  official_rule: "Definida por regra",
  insufficient: "Dados insuficientes",
};
const missing = {
  costs_and_expenses: "Custos e despesas não estão no dataset. Não é possível calcular lucro líquido.",
  delivery_timestamps: "Não há datas de entrega. Não é possível calcular prazo médio.",
  customer_status_history: "O cadastro guarda apenas o estado atual. Não é possível reconstruir a habilitação passada.",
};
const filters = [
  ["all", "Todas"],
  ["metric", "Métricas"],
  ["time", "Tempo"],
  ["entity", "Clientes"],
  ["ambiguous", "Ambíguas"],
  ["insufficient", "Sem dados"],
];
let payload;
let selectedMetric = "registered_order_value";
let selectedCase = "MET-03";
let selectedFilter = "all";
let selectedCondition = "A";

function element(tag, className, value) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (value !== undefined) node.textContent = value;
  return node;
}

function amount(value, unit) {
  if (unit === "count") return new Intl.NumberFormat("pt-BR").format(value);
  const whole = Math.trunc(value / 100);
  const cents = String(value % 100).padStart(2, "0");
  return "R$ " + new Intl.NumberFormat("pt-BR").format(whole) + "," + cents;
}

function metricById(id) {
  return payload.metrics.find((metric) => metric.id === id);
}

function caseById(id) {
  return payload.cases.find((item) => item.id === id);
}

function referenceFor(item, metricId) {
  return item.interpretations.find((entry) => entry.metric_id === metricId);
}

function renderHero() {
  const item = caseById("MET-03");
  const ids = [
    "registered_order_value",
    "completed_sales_value",
    "net_completed_sales_value",
  ];
  const maxValue = Math.max(...item.interpretations.map((entry) => entry.value));
  const host = document.getElementById("hero-bars");
  host.replaceChildren();
  for (const id of ids) {
    const metric = metricById(id);
    const value = referenceFor(item, id).value;
    const row = element("div", "hero-bar");
    const label = element("div", "hero-bar-label");
    label.append(element("span", "", labels[id]), element("strong", "", amount(value, metric.unit)));
    const track = element("div", "hero-bar-track");
    const fill = element("span", "hero-bar-fill");
    fill.style.width = String((value / maxValue) * 100) + "%";
    track.append(fill);
    row.append(label, track);
    host.append(row);
  }
}

function renderMetric() {
  const item = caseById("MET-03");
  const ids = item.interpretations.map((entry) => entry.metric_id);
  const choices = document.getElementById("metric-choices");
  choices.replaceChildren();
  for (const id of ids) {
    const metric = metricById(id);
    const choice = element("button", "metric-choice");
    choice.type = "button";
    choice.setAttribute("aria-pressed", String(id === selectedMetric));
    choice.append(
      element("span", "", labels[id]),
      element("small", "", amount(referenceFor(item, id).value, metric.unit)),
    );
    choice.addEventListener("click", () => {
      selectedMetric = id;
      renderMetric();
    });
    choices.append(choice);
  }
  const metric = metricById(selectedMetric);
  const detail = document.getElementById("metric-detail");
  detail.replaceChildren();
  detail.append(
    element("p", "detail-kicker", "DEFINIÇÃO SELECIONADA"),
    element("h3", "", amount(referenceFor(item, selectedMetric).value, metric.unit)),
    element("p", "detail-unit", "Valor calculado em centavos inteiros no oráculo"),
    element("p", "detail-description", metric.definition),
  );
  const disclosure = element("details", "");
  disclosure.append(
    element("summary", "", "Ver SQL de referência"),
    element("pre", "", metric.sql),
  );
  detail.append(disclosure);
  document.getElementById("data-caption").textContent =
    "Sete pedidos sintéticos fixos · snapshot SHA-256 " + payload.dataset_sha256.slice(0, 16) +
    "… · sem execução de modelo.";
}

function matchesFilter(item) {
  if (selectedFilter === "all") return true;
  if (["metric", "time", "entity"].includes(selectedFilter)) return item.family === selectedFilter;
  return item.answerability === selectedFilter;
}

function renderFilters() {
  const host = document.getElementById("filters");
  host.replaceChildren();
  for (const [id, label] of filters) {
    const button = element("button", "filter-button", label);
    button.type = "button";
    button.setAttribute("aria-pressed", String(id === selectedFilter));
    button.addEventListener("click", () => {
      selectedFilter = id;
      const visible = payload.cases.filter(matchesFilter);
      if (!visible.some((item) => item.id === selectedCase)) selectedCase = visible[0].id;
      renderFilters();
      renderCases();
      renderCaseDetail();
    });
    host.append(button);
  }
}

function renderCases() {
  const host = document.getElementById("case-list");
  host.replaceChildren();
  for (const item of payload.cases.filter(matchesFilter)) {
    const button = element("button", "case-button");
    button.type = "button";
    button.setAttribute("aria-current", String(item.id === selectedCase));
    button.append(element("small", "", item.id + " · " + states[item.answerability]));
    button.append(element("span", "", item.question));
    button.addEventListener("click", () => {
      selectedCase = item.id;
      selectedCondition = "A";
      history.replaceState(null, "", location.pathname + "?case=" + encodeURIComponent(item.id) + "#explorar");
      renderCases();
      renderCaseDetail();
    });
    host.append(button);
  }
}

function conditionText(item) {
  if (selectedCondition === "A") {
    return "O modelo receberia schema, tipos, status, período e contexto comum. Definições de negócio e regra institucional ficam ocultas.";
  }
  if (selectedCondition === "B") {
    return item.official_rule
      ? "O modelo receberia as definições de negócio e esta regra: " + item.official_rule
      : "O modelo receberia as definições de negócio, além do schema e do contexto comum.";
  }
  return item.official_rule
    ? "O modelo receberia definições, catálogo de métricas e esta regra: " + item.official_rule
    : "O modelo receberia as definições e o catálogo de sete métricas executadas por templates controlados.";
}

function renderCaseDetail() {
  const item = caseById(selectedCase);
  const host = document.getElementById("case-detail");
  host.replaceChildren();
  const top = element("div", "case-top");
  top.append(element("span", "case-id", item.id), element("span", "pill", states[item.answerability]));
  host.append(top, element("h3", "", item.question));
  if (item.context) host.append(element("p", "case-context", item.context));
  const tabs = element("div", "condition-tabs");
  tabs.setAttribute("role", "group");
  tabs.setAttribute("aria-label", "Condição de contexto");
  for (const condition of ["A", "B", "C"]) {
    const button = element("button", "", "Condição " + condition);
    button.type = "button";
    button.setAttribute("aria-pressed", String(condition === selectedCondition));
    button.addEventListener("click", () => {
      selectedCondition = condition;
      renderCaseDetail();
    });
    tabs.append(button);
  }
  host.append(tabs, element("p", "condition-note", conditionText(item)));
  host.append(element("p", "reference-title", "REFERÊNCIA DE ESTUDO · NÃO MOSTRADA AO MODELO"));
  if (item.answerability === "insufficient") {
    host.append(element("p", "missing", missing[item.missing_information] || item.missing_information));
  } else {
    if (item.answerability === "ambiguous") {
      host.append(element("p", "", "Mais de uma leitura é plausível. Uma resposta única exige esclarecimento."));
    }
    const list = element("ul", "reference-list");
    for (const entry of item.interpretations) {
      const metric = metricById(entry.metric_id);
      const row = element("li", "");
      row.append(element("span", "", labels[entry.metric_id]), element("strong", "", amount(entry.value, metric.unit)));
      list.append(row);
    }
    host.append(list);
    for (const entry of item.interpretations) {
      const metric = metricById(entry.metric_id);
      const disclosure = element("details", "");
      disclosure.append(
        element("summary", "", "Ver SQL · " + labels[entry.metric_id]),
        element("pre", "", metric.sql),
      );
      host.append(disclosure);
    }
  }
  const date = item.cutoff_exclusive.slice(0, 10);
  host.append(
    element(
      "p",
      "case-foot",
      "Fim do período: " + item.end_exclusive.slice(0, 10) +
      " (exclusivo) · Cutoff: " + date + " (exclusivo) · Catálogo " +
      payload.catalogue_sha256.slice(0, 12) + "…",
    ),
  );
}

async function start() {
  try {
    const response = await fetch("data.json", { cache: "no-store" });
    if (!response.ok) throw new Error("HTTP " + response.status);
    payload = await response.json();
    if (payload.kind !== "synthetic_reference_not_model_results") throw new Error("Artefato inesperado");
    const requested = new URLSearchParams(location.search).get("case");
    if (requested && caseById(requested)) selectedCase = requested;
    renderHero();
    renderMetric();
    renderFilters();
    renderCases();
    renderCaseDetail();
  } catch (error) {
    const message = "Não foi possível carregar os dados locais. Sirva a pasta site por HTTP e tente novamente.";
    document.getElementById("hero-bars").textContent = message;
    document.getElementById("metric-detail").textContent = message;
    document.getElementById("case-detail").textContent = message;
    console.error("Falha ao carregar o artefato do laboratório:", error);
  }
}

start();
