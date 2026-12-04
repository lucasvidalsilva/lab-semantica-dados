const MAIN_METRICS = [
  'registered_order_value',
  'completed_sales_value',
  'net_completed_sales_value',
];
const FAMILY = { metric: 'Métricas', time: 'Tempo', entity: 'Entidades' };
const STATE = {
  determined: 'Definida pelo enunciado',
  ambiguous: 'Ambígua',
  official_rule: 'Depende de regra',
  insufficient: 'Dado ausente',
};
const STATUS = { completed: 'concluído', cancelled: 'cancelado', pending: 'pendente' };
const STORY = {
  registered_order_value: {
    rule: 'Itens de pedidos criados em novembro, mesmo cancelados ou com status desconhecido.',
    note: 'Pedidos registrados não são receita. Essa soma inclui o pedido 002 cancelado e o 004, cujo status é desconhecido.',
  },
  completed_sales_value: {
    rule: 'Itens de pedidos concluídos pela data de confirmação em novembro.',
    note: 'O pedido 005 entra porque foi confirmado em novembro, embora tenha sido criado em outubro. O 006 só foi confirmado em dezembro.',
  },
  net_completed_sales_value: {
    rule: 'Vendas concluídas em novembro menos devoluções dessa coorte registradas até 30/11.',
    note: 'REF003 reduz o resultado em R$ 200. REF007 foi registrada em 01/12 e não altera esse fechamento.',
  },
};
const money = (cents) => new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL', maximumFractionDigits: 2 }).format(cents / 100);
const date = (iso) => iso ? `${iso.slice(8, 10)}/${iso.slice(5, 7)}` : '—';
const node = (tag, className, value) => {
  const element = document.createElement(tag);
  if (className) element.className = className;
  if (value !== undefined) element.textContent = value;
  return element;
};

let data;
let selectedMetric = 'registered_order_value';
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
    button.addEventListener('click', () => { selectedMetric = id; renderMain(); updateUrl(); });
    container.append(button);
  });
}

function renderMain() {
  renderSwitch();
  const metric = data.metrics[selectedMetric];
  document.querySelector('#selected-value').textContent = money(metric.value);
  document.querySelector('#selected-rule').textContent = STORY[selectedMetric].rule;
  document.querySelector('#reading-note').textContent = STORY[selectedMetric].note;
  document.querySelector('#main-sql').textContent = metric.sql;
  const included = data.orders.filter(order => metric.order_ids.includes(order.order_id));
  const equation = included.map(order => money(order.item_total_cents)).join(' + ');
  const display = document.querySelector('#equation-values');
  display.className = 'equation-values';
  display.textContent = equation;
  if (metric.deducted_refunds_cents) {
    display.append(node('span', 'minus', ` − ${money(metric.deducted_refunds_cents)}`));
  }
  const applied = data.refunds.filter(refund => metric.refund_ids.includes(refund.refund_id));
  const excluded = data.refunds.filter(refund => !metric.refund_ids.includes(refund.refund_id));
  const note = document.querySelector('#refund-note');
  note.textContent = selectedMetric === 'net_completed_sales_value'
    ? `Descontada: ${applied.map(r => `${r.refund_id} (${money(r.amount_cents)})`).join(', ')}. Fora do corte: ${excluded.map(r => `${r.refund_id} (${date(r.refunded_at)})`).join(', ')}.`
    : 'A definição escolhida não desconta devoluções.';
  document.querySelector('#ledger-summary').textContent = `${included.length} dos 7 pedidos entram. Compare o que acontece com 005, 006 e com as devoluções.`;
  const grid = document.querySelector('#order-grid');
  grid.replaceChildren();
  data.orders.forEach(order => {
    const isIncluded = metric.order_ids.includes(order.order_id);
    const card = node('article', `order-card ${isIncluded ? 'included' : 'excluded'}`);
    const status = order.status ? STATUS[order.status] : 'desconhecido';
    card.append(node('span', 'id', `#${order.order_id}`));
    card.append(node('span', 'date', `Registro ${date(order.ordered_at)} · Confirmação ${date(order.confirmed_at)}`));
    card.append(node('span', 'status', status));
    const refund = data.refunds.find(item => item.order_id === order.order_id);
    if (refund) {
      const counted = metric.refund_ids.includes(refund.refund_id);
      card.append(node('span', 'refund', `Devolução ${money(refund.amount_cents)} em ${date(refund.refunded_at)}${selectedMetric === 'net_completed_sales_value' ? counted ? ' · descontada' : ' · fora do corte' : ''}`));
    }
    card.append(node('strong', 'amount', money(order.item_total_cents)));
    card.append(node('span', 'decision', isIncluded ? '✓ ENTRA' : '× FICA FORA'));
    grid.append(card);
  });
}

function renderFilters() {
  const filter = document.querySelector('#case-filters');
  filter.replaceChildren();
  [['all', 'Todas'], ['metric', 'Métrica'], ['time', 'Tempo'], ['entity', 'Entidade']].forEach(([id, label]) => {
    const button = node('button', '', label);
    button.type = 'button';
    button.setAttribute('aria-pressed', String(id === selectedFamily));
    button.addEventListener('click', () => {
      selectedFamily = id;
      renderFilters();
      renderCaseList();
    });
    filter.append(button);
  });
}

function renderCaseList() {
  const list = document.querySelector('#case-list');
  list.replaceChildren();
  data.cases.filter(item => selectedFamily === 'all' || item.family === selectedFamily).forEach(item => {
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
    });
    list.append(button);
  });
}

function renderCaseDetail() {
  const item = data.cases.find(entry => entry.id === selectedCase);
  const detail = document.querySelector('#case-detail');
  detail.replaceChildren();
  detail.append(node('p', 'case-meta', `${item.id} / ${FAMILY[item.family]} / ${STATE[item.answerability]}`));
  detail.append(node('h3', '', item.question));
  if (item.context) detail.append(node('p', 'context', item.context));
  if (item.official_rule) detail.append(node('p', 'context', `Regra do relatório: ${item.official_rule}`));
  if (item.gap_explanation) {
    detail.append(node('div', 'gap', item.gap_explanation));
    detail.append(node('p', 'aside', 'Sem o dado exigido, uma consulta executável não produz a resposta solicitada.'));
    return;
  }
  if (item.answerability === 'ambiguous') {
    detail.append(node('p', 'aside', 'A pergunta admite mais de uma leitura. Escolher um valor sem esclarecimento seria uma suposição.'));
  }
  item.interpretations.forEach(interpretation => {
    const metric = data.metrics[interpretation.metric_id];
    const block = node('div', 'interpretation');
    block.append(node('span', 'small-label', metric.label.toUpperCase()));
    const formatted = interpretation.unit === 'count'
      ? `${interpretation.value} cliente${interpretation.value === 1 ? '' : 's'}`
      : money(interpretation.value);
    block.append(node('strong', '', formatted));
    block.append(node('p', '', metric.definition.replace(/^(BRL_cents|count);\s*/, '')));
    const ids = interpretation.customer_ids.length ? `Clientes: ${interpretation.customer_ids.join(', ')}`
      : interpretation.payment_ids.length ? `Pagamentos: ${interpretation.payment_ids.join(', ')}`
        : `Pedidos: ${interpretation.order_ids.join(', ')}`;
    block.append(node('p', '', ids));
    if (interpretation.refund_ids.length) block.append(node('p', '', `Devoluções descontadas: ${interpretation.refund_ids.join(', ')}`));
    const drawer = node('details');
    drawer.append(node('summary', '', 'Ver SQL de referência'));
    const pre = node('pre');
    pre.append(node('code', '', metric.sql));
    drawer.append(pre);
    block.append(drawer);
    detail.append(block);
  });
  detail.append(node('p', 'aside', `Janela UTC: ${date(item.start)} a ${date(item.end_exclusive)} (fim exclusivo). Corte: ${date(item.cutoff_exclusive)} (exclusivo).`));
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
