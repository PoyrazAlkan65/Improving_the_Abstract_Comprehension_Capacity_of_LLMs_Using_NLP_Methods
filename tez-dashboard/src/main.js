// ── State ────────────────────────────────────────────────────────────────────
let chartAccuracy = null;
let chartPrompt = null;
let refreshTimer = null;
let countdown = 5;
const TOTAL_EXPECTED = 1800; // 100 soru × 6 model × 3 prompt

// ── DOM refs ─────────────────────────────────────────────────────────────────
const statusBadge      = document.getElementById('status-badge');
const progressBar      = document.getElementById('progress-bar');
const progressText     = document.getElementById('progress-text');
const refreshCountdown = document.getElementById('refresh-countdown');
const feedBody         = document.getElementById('feed-body');
const filterModel      = document.getElementById('filter-model');
const filterPrompt     = document.getElementById('filter-prompt');
const filterCorrect    = document.getElementById('filter-correct');
const btnRefresh       = document.getElementById('btn-refresh');

// ── API helper ───────────────────────────────────────────────────────────────
async function api(path) {
  const res = await fetch(path);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
}

// ── Dashboard ────────────────────────────────────────────────────────────────
function startDashboard() {
  initCharts();
  refresh();
  startCountdown();
}

function startCountdown() {
  countdown = 5;
  refreshCountdown.textContent = `${countdown}s`;
  refreshTimer = setInterval(() => {
    countdown--;
    refreshCountdown.textContent = `${countdown}s`;
    if (countdown <= 0) {
      countdown = 5;
      refresh();
    }
  }, 1000);
}

async function refresh() {
  try {
    const data = await api('/api/dashboard');
    updateStats(data.stats);
    updateCharts(data.matrix, data.by_model);
    updateDetailTables(data);
    await updateFeed();
    statusBadge.className = 'badge badge-green';
    statusBadge.textContent = 'Bağlı';
  } catch (e) {
    statusBadge.className = 'badge badge-red';
    statusBadge.textContent = 'Hata';
    console.error(e);
  }
}

btnRefresh.addEventListener('click', () => {
  countdown = 5;
  refresh();
});

// ── İstatistik Kartları ──────────────────────────────────────────────────────
function updateStats(stats) {
  const { total, correct } = stats;
  const pct = total > 0 ? ((correct / total) * 100).toFixed(1) : 0;
  const remaining = Math.max(0, TOTAL_EXPECTED - total);

  document.getElementById('stat-total').textContent    = total;
  document.getElementById('stat-correct').textContent  = correct;
  document.getElementById('stat-accuracy').textContent = `${pct}%`;
  document.getElementById('stat-remaining').textContent = remaining;

  const pctDone = Math.min(100, (total / TOTAL_EXPECTED) * 100);
  progressBar.style.width = `${pctDone}%`;
  progressText.textContent = `${total} / ${TOTAL_EXPECTED} (${pctDone.toFixed(0)}%)`;
}

// ── Grafikler ────────────────────────────────────────────────────────────────
function initCharts() {
  const defOptions = () => ({
    responsive: true,
    maintainAspectRatio: true,
    plugins: {
      legend: { labels: { color: '#e8eaf6', font: { size: 11 } } },
      tooltip: { callbacks: { label: (ctx) => ` ${ctx.parsed.y?.toFixed(1) ?? ctx.parsed}%` } },
    },
    scales: {
      x: { ticks: { color: '#7b82a8', font: { size: 10 } }, grid: { color: '#2e3150' } },
      y: { ticks: { color: '#7b82a8', font: { size: 10 } }, grid: { color: '#2e3150' }, min: 0, max: 100 },
    },
  });

  chartAccuracy = new Chart(document.getElementById('chart-accuracy'), {
    type: 'bar',
    data: { labels: [], datasets: [] },
    options: defOptions(),
  });

  chartPrompt = new Chart(document.getElementById('chart-prompt'), {
    type: 'bar',
    data: { labels: [], datasets: [] },
    options: { ...defOptions(), plugins: { ...defOptions().plugins, legend: { display: false } } },
  });
}

const PROMPT_COLORS = {
  original: 'rgba(108,99,255,0.8)',
  ner:      'rgba(255,193,7,0.8)',
  nerw2v:   'rgba(33,150,243,0.8)',
};

function updateCharts(matrix, byModel) {
  const models  = [...new Set(matrix.map(r => r.model))];
  const prompts = ['original', 'ner', 'nerw2v'];
  const shortModel = (m) => m.split('/')[1] || m;

  // Chart 1: grouped bar per model
  chartAccuracy.data.labels = models.map(shortModel);
  chartAccuracy.data.datasets = prompts.map(pt => ({
    label: pt,
    data: models.map(m => {
      const r = matrix.find(x => x.model === m && x.prompt_type === pt);
      return r ? r.pct : null;
    }),
    backgroundColor: PROMPT_COLORS[pt],
    borderRadius: 4,
  }));
  chartAccuracy.update();

  // Chart 2: prompt type averages
  const promptAvg = prompts.map(pt => {
    const filtered = matrix.filter(r => r.prompt_type === pt);
    if (!filtered.length) return 0;
    return filtered.reduce((s, r) => s + r.pct, 0) / filtered.length;
  });

  chartPrompt.data.labels = prompts;
  chartPrompt.data.datasets = [{
    label: 'Ortalama Başarı %',
    data: promptAvg,
    backgroundColor: prompts.map(pt => PROMPT_COLORS[pt]),
    borderRadius: 4,
  }];
  chartPrompt.update();

  // Update model filter dropdown
  const currentVal = filterModel.value;
  filterModel.innerHTML = '<option value="">Tüm Modeller</option>';
  models.forEach(m => {
    const opt = document.createElement('option');
    opt.value = m;
    opt.textContent = shortModel(m);
    filterModel.appendChild(opt);
  });
  filterModel.value = currentVal;
}

// ── Detay Tabloları ──────────────────────────────────────────────────────────
function updateDetailTables(data) {
  const { by_model, by_prompt, matrix } = data;
  const shortModel = (m) => m.split('/')[1] || m;

  // Model detay
  document.getElementById('model-detail-body').innerHTML = by_model.map(r => `
    <tr>
      <td style="font-family:monospace;font-size:11px">${shortModel(r.model)}</td>
      <td class="text-center">${r.total}</td>
      <td class="text-center">${r.correct}</td>
      <td class="text-center"><span class="pct-badge">${r.pct ?? '—'}%</span></td>
    </tr>
  `).join('');

  // Prompt tipi detay
  document.getElementById('prompt-detail-body').innerHTML = by_prompt.map(r => `
    <tr>
      <td><span class="tag tag-${r.prompt_type}">${r.prompt_type}</span></td>
      <td class="text-center">${r.total}</td>
      <td class="text-center">${r.correct}</td>
      <td class="text-center"><span class="pct-badge">${r.pct ?? '—'}%</span></td>
    </tr>
  `).join('');

  // Matrix
  const models  = [...new Set(matrix.map(r => r.model))];
  const prompts = ['original', 'ner', 'nerw2v'];

  const pctClass = (v) => {
    if (v === null || v === undefined) return '';
    if (v >= 70) return 'high';
    if (v >= 50) return 'mid';
    return 'low';
  };

  const headerCols = prompts.map(p => `<th>${p}</th>`).join('');
  const bodyRows = models.map(m => {
    const cells = prompts.map(p => {
      const row = matrix.find(r => r.model === m && r.prompt_type === p);
      const val = row ? row.pct : null;
      const cls = pctClass(val);
      return `<td><span class="matrix-cell ${cls}">${val !== null ? val + '%' : '—'}</span></td>`;
    }).join('');
    return `<tr><td>${shortModel(m)}</td>${cells}</tr>`;
  }).join('');

  document.getElementById('matrix-wrap').innerHTML = `
    <table>
      <thead><tr><th>Model</th>${headerCols}</tr></thead>
      <tbody>${bodyRows}</tbody>
    </table>
  `;
}

// ── Canlı Feed ───────────────────────────────────────────────────────────────
async function updateFeed() {
  const params = new URLSearchParams();
  if (filterModel.value)   params.set('model', filterModel.value);
  if (filterPrompt.value)  params.set('prompt', filterPrompt.value);
  if (filterCorrect.value) params.set('correct', filterCorrect.value);

  const rows = await api(`/api/feed?${params}`);

  feedBody.innerHTML = rows.map(r => {
    const time = new Date(r.created_at).toLocaleTimeString('tr-TR');
    const promptTag = `<span class="tag tag-${r.prompt_type}">${r.prompt_type}</span>`;
    const result = r.is_correct
      ? `<span class="correct">✓ ${r.predicted}</span>`
      : `<span class="wrong">✗ ${r.predicted}</span>`;
    const model = `<span class="model-name">${(r.model + '').split('/')[1] || r.model}</span>`;
    return `<tr>
      <td>${time}</td>
      <td>Q${String(r.question_id).padStart(3, '0')}</td>
      <td>${promptTag}</td>
      <td>${model}</td>
      <td>${r.predicted || '?'}</td>
      <td>${result}</td>
    </tr>`;
  }).join('');
}

[filterModel, filterPrompt, filterCorrect].forEach(el =>
  el.addEventListener('change', updateFeed)
);

// ── Başlangıç ────────────────────────────────────────────────────────────────
startDashboard();
