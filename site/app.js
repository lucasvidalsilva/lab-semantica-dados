const MAIN_METRICS = [
  'registered_order_value',
  'completed_sales_value',
  'net_completed_sales_value',
];
const FAMILY = { metric: 'Métricas', time: 'Tempo', entity: 'Clientes' };
const STATE = {
  determined: ['Regra definida', 'O enunciado indica qual cálculo fazer.'],
  ambiguous: ['Mais de uma leitura', 'A pergunta permite interpretações diferentes. Peça esclarecimento ou mostre as alternativas.'],
  official_rule: ['Regra da empresa', 'A resposta depende de uma definição de negócio que precisa ser conhecida.'],
  insufficient: ['Dados insuficientes', 'A definição pode estar clara, mas falta informação para calcular a resposta.'],
};
const STATUS = { completed: 'concluído', cancelled: 'cancelado', pending: 'pendente' };
const STORY = {
  registered_order_value: {
    rule: 'Somamos pedidos criados em novembro, mesmo os cancelados ou de estado desconhecido.',
    note: 'Pedidos registrados não são receita. Compare os estados dos pedidos incluídos.',
  },
  completed_sales_value: {
    rule: 'Somamos pedidos concluídos pela data de confirmação em novembro.',
    note: 'A data de confirmação define o mês. Compare os pedidos 005 e 006.',
  },
  net_completed_sales_value: {
    rule: 'Partimos das vendas concluídas em novembro e descontamos devoluções registradas até 30/11.',
    note: 'A devolução de 003 entra no corte; a de 007 foi registrada em dezembro.',
  },
};
const CASE_RULE = {
  ...Object.fromEntries(Object.entries(STORY).map(([id, story]) => [id, story.rule])),
  completed_order_value_by_order_date: 'Somamos pedidos criados no mês que foram concluídos até o prazo indicado.',
  cash_received: 'Somamos pagamentos pela data em que foram recebidos, independentemente da data do pedido.',
  enabled_customers: 'Contamos clientes habilitados no cadastro atual.',
  purchasing_customers: 'Contamos clientes distintos com pedidos concluídos no período.',
};
const money = cents => new Intl.NumberFormat('pt-BR', {
  style: 'currency', currency: 'BRL', maximumFractionDigits: 2,
}).format(cents / 100);
const date = iso => iso ? `${iso.slice(8, 10)}/${iso.slice(5, 7)}` : '—';
const previousDay = iso => date(new Date(Date.parse(iso) - 86400000).toISOString());
const node = (tag, className = '', value) => {
  const element = document.createElement(tag);
  if (className) element.className = className;
  if (value !== undefined) element.textContent = value;
  return element;
};

let data;
let selectedMetric = MAIN_METRICS[0];
let selectedCase = 'MET-03';
let selectedFamily = 'all';

function updateUrl() {
  const url = new URL(location.href);
  url.searchParams.set('metric', selectedMetric);
  url.searchParams.set('case', selectedCase);
  history.replaceState(null, '', url);
}

function renderSwitch() {
  const container = document.querySelector('#metric-switch');
  container.replaceChildren();
  MAIN_METRICS.forEach((id, index) => {
    const metric = data.metrics[id];
    const button = node('button', 'metric-option');
    button.type = 'button';
    button.setAttribute('aria-pressed', String(id === selectedMetric));
    button.append(node('span', '', `0${index + 1} / ${metric.label.toUpperCase()}`));
    button.append(node('strong', '', money(metric.value)));
    button.addEventListener('click', () => {
      selectedMetric = id;
      renderMain();
      updateUrl();
      container.querySelectorAll('button')[index].focus();
    });
    container.append(button);
  });
}

function orderDecision(order) {
  const start = data.period.start;
  const end = data.period.end_exclusive;
  if (selectedMetric === 'registered_order_value') {
    const included = start <= order.ordered_at && order.ordered_at < end;
    return [included, included ? 'Criado em novembro' : 'Criado fora de novembro'];
  }
  if (order.status !== 'completed') {
    return [false, order.status === 'cancelled' ? 'Cancelado' : 'Sem conclusão confirmada'];
  }
  const included = order.confirmed_at && start <= order.confirmed_at && order.confirmed_at < end;
  return [Boolean(included), included ? 'Concluído em novembro' : 'Confirmado fora de novembro'];
}

function renderMain() {
  renderSwitch();
  const metric = data.metrics[selectedMetric];
  document.querySelector('#selected-value').textContent = money(metric.value);
  document.querySelector('#selected-rule').textContent = STORY[selectedMetric].rule;
  document.querySelector('#reading-note').textContent = STORY[selectedMetric].note;
  document.querySelector('#main-sql').textContent = metric.sql;
  const included = data.orders.filter(order => metric.order_ids.includes(order.order_id));
  const display = document.querySelector('#equation-values');
  display.replaceChildren(document.createTextNode(included.map(order => money(order.item_total_cents)).join(' + ')));
  if (metric.deducted_refunds_cents) {
    display.append(node('span', 'minus', ` − ${money(metric.deducted_refunds_cents)}`));
  }
  const applied = data.refunds.filter(refund => metric.refund_ids.includes(refund.refund_id));
  const excluded = data.refunds.filter(refund => !metric.refund_ids.includes(refund.refund_id));
  document.querySelector('#refund-note').textContent = selectedMetric === 'net_completed_sales_value'
    ? `Descontada: ${applied.map(refund => `${refund.refund_id} (${money(refund.amount_cents)})`).join(', ')}. Fora do corte: ${excluded.map(refund => `${refund.refund_id} (${date(refund.refunded_at)})`).join(', ')}.`
    : 'Esta definição não desconta devoluções.';
  document.querySelector('#ledger-summary').textContent = `${included.length} dos ${data.orders.length} pedidos entram. Cada registro mostra o motivo.`;
  const grid = document.querySelector('#order-grid');
  grid.replaceChildren();
  data.orders.forEach(order => {
    const [isIncluded, reason] = orderDecision(order);
    if (isIncluded !== metric.order_ids.includes(order.order_id)) {
      throw new Error(`A decisão visual diverge do cálculo: ${order.order_id}`);
    }
    const card = node('article', `order-card ${isIncluded ? 'included' : 'excluded'}`);
    const status = order.status ? STATUS[order.status] : 'desconhecido';
    card.append(node('span', 'id', `#${order.order_id}`));
    card.append(node('span', 'date', `Criado ${date(order.ordered_at)} · Confirmado ${date(order.confirmed_at)}`));
    card.append(node('span', 'status', status));
    const refund = data.refunds.find(item => item.order_id === order.order_id);
    if (refund) {
      const counted = metric.refund_ids.includes(refund.refund_id);
      const suffix = selectedMetric === 'net_completed_sales_value'
        ? counted ? ' · descontada' : ' · fora do corte' : '';
      card.append(node('span', 'refund', `Devolução ${money(refund.amount_cents)} em ${date(refund.refunded_at)}${suffix}`));
    }
    card.append(node('strong', 'amount', money(order.item_total_cents)));
    card.append(node('span', 'decision', isIncluded ? '✓ ENTRA' : '× FICA FORA'));
    card.append(node('span', 'reason', reason));
    grid.append(card);
  });
}

function filteredCases() {
  return data.cases.filter(item => selectedFamily === 'all' || item.family === selectedFamily);
}

function renderFilters() {
  const container = document.querySelector('#case-filters');
  container.replaceChildren();
  [['all', 'Todas'], ['metric', 'Métricas'], ['time', 'Tempo'], ['entity', 'Clientes']].forEach(([id, label]) => {
    const button = node('button', '', label);
    button.type = 'button';
    button.setAttribute('aria-pressed', String(id === selectedFamily));
    button.addEventListener('click', () => {
      selectedFamily = id;
      if (!filteredCases().some(item => item.id === selectedCase)) selectedCase = filteredCases()[0].id;
      renderFilters();
      renderCaseList();
      renderCaseDetail();
      updateUrl();
      [...container.querySelectorAll('button')].find(item => item.textContent === label).focus();
    });
    container.append(button);
  });
}

function renderCaseList() {
  const container = document.querySelector('#case-list');
  container.replaceChildren();
  filteredCases().forEach(item => {
    const button = node('button');
    button.type = 'button';
    button.setAttribute('aria-current', String(item.id === selectedCase));
    button.append(node('b', '', item.id));
    button.append(node('span', '', item.question));
    button.addEventListener('click', () => {
      selectedCase = item.id;
      renderCaseList();
      renderCaseDetail();
      updateUrl();
      [...container.querySelectorAll('button')].find(entry => entry.textContent.startsWith(item.id)).focus();
    });
    container.append(button);
  });
}

function renderCaseDetail() {
  const item = data.cases.find(entry => entry.id === selectedCase);
  const detail = document.querySelector('#case-detail');
  detail.replaceChildren();
  const [status, explanation] = STATE[item.answerability];
  detail.append(node('p', 'case-meta', `${item.id} / ${FAMILY[item.family]} / ${status}`));
  detail.append(node('h3', '', item.question));
  detail.append(node('p', 'case-guide', explanation));
  if (item.context) detail.append(node('p', 'context', item.context));
  if (item.official_rule) detail.append(node('p', 'context', `Regra da empresa: ${item.official_rule}`));
  if (item.gap_explanation) {
    detail.append(node('div', 'gap', item.gap_explanation));
    return;
  }
  item.interpretations.forEach(interpretation => {
    const metric = data.metrics[interpretation.metric_id];
    const block = node('div', 'interpretation');
    block.append(node('span', 'small-label', metric.label.toUpperCase()));
    block.append(node('strong', '', interpretation.unit === 'count'
      ? `${interpretation.value} cliente${interpretation.value === 1 ? '' : 's'}`
      : money(interpretation.value)));
    block.append(node('p', '', CASE_RULE[interpretation.metric_id]));
    const ids = interpretation.customer_ids.length
      ? `Clientes: ${interpretation.customer_ids.join(', ')}`
      : interpretation.payment_ids.length
        ? `Pagamentos: ${interpretation.payment_ids.join(', ')}`
        : `Pedidos: ${interpretation.order_ids.join(', ')}`;
    block.append(node('p', 'ids', ids));
    if (interpretation.refund_ids.length) {
      block.append(node('p', 'ids', `Devoluções descontadas: ${interpretation.refund_ids.join(', ')}`));
    }
    const drawer = node('details');
    drawer.append(node('summary', '', 'Ver SQL de referência'));
    const pre = node('pre');
    pre.append(node('code', '', metric.sql));
    drawer.append(pre);
    block.append(drawer);
    detail.append(block);
  });
  const dates = node('details', 'date-guide');
  dates.append(node('summary', '', 'Como o período foi aplicado?'));
  let period = `De ${date(item.start)} a ${previousDay(item.end_exclusive)}, inclusive. No SQL, o dia seguinte é usado como limite superior exclusivo.`;
  if (item.interpretations.some(entry => ['net_completed_sales_value', 'completed_order_value_by_order_date'].includes(entry.metric_id))) {
    period += ` Corte até ${previousDay(item.cutoff_exclusive)}, inclusive.`;
  }
  dates.append(node('p', '', period));
  detail.append(dates);
}

function start() {
  try {
    data = globalThis.LAB_DATA;
    if (data.kind !== 'deterministic_reference_not_llm_results') throw new Error('Artefato de dados inesperado');
    const query = new URLSearchParams(location.search);
    if (MAIN_METRICS.includes(query.get('metric'))) selectedMetric = query.get('metric');
    if (data.cases.some(item => item.id === query.get('case'))) selectedCase = query.get('case');
    document.querySelector('#data-hash').textContent = `dataset ${data.dataset_sha256.slice(0, 12)}`;
    renderMain();
    renderFilters();
    renderCaseList();
    renderCaseDetail();
  } catch (error) {
    document.querySelector('#metric-switch').textContent = 'Não foi possível carregar os dados da demonstração. Confira se data.js está ao lado deste arquivo.';
    document.querySelector('#case-detail').textContent = String(error);
  }
}

start();
