// Experiment Lab — salt-okunur sayfalar. Deney başlatma/duraklatma/onay CLI ile yapılır;
// panel yalnızca hazır komutu gösterir (bilinçli tasarım: panelde yazma uç noktası yok).
const express = require('express');
const router = express.Router();
const lab = require('../lib/lab');

const RUN = 'docker compose --profile eval run --rm lab';
const ALL_METHODS = ['D08', 'D07-rb', 'D06', 'D04', 'D05', 'D09', 'D10', 'D04-ng', 'D05-ng', 'D07-rb-ng', 'D06-ng', 'D08-ng', 'D09-ng', 'D10-ng'];
const fail = (res, err) => { console.error(err); res.status(500).send(`<pre>${String(err.stack || err).replace(/</g, '&lt;')}</pre>`); };
const pct = (x) => x == null ? null : Math.round(1000 * x) / 10;
const r1 = (x) => x == null ? null : Math.round(10 * x) / 10;

function commandBuilder(q) {
  const phase = ['1', '2', '3'].includes(q.phase) ? q.phase : '1';
  const methods = [].concat(q.methods || []).filter(m => ALL_METHODS.includes(m));
  const models = String(q.models || '').split(/[\s,]+/).filter(m => /^[\w.\-]+\/[\w.\-]+$/.test(m));
  const target = ['question_only', 'choices_only', 'question_and_choices'].includes(q.target) ? q.target : 'question_only';
  const seed = /^\d+$/.test(q.seed || '') ? q.seed : '42';
  const budget = /^\d+(\.\d+)?$/.test(q.budget || '') ? q.budget : '';
  const parts = [`${RUN} python -m lab.cli plan --phase ${phase}`];
  if (methods.length) parts.push(`--methods ${methods.join(' ')}`);
  if (models.length) parts.push(`--models ${models.join(' ')}`);
  if (target !== 'question_only') parts.push(`--target ${target}`);
  if (seed !== '42') parts.push(`--seed ${seed}`);
  if (budget) parts.push(`--budget ${budget}`);
  if (q.nocontrol) parts.push('--no-control');
  return {
    form: { phase, methods, models: models.join(' '), target, seed, budget, nocontrol: !!q.nocontrol },
    plan: parts.join(' '),
    run: `${RUN} python -m lab.cli run --experiment-id <ID> --confirm-paid`,
    resume: `${RUN} python -m lab.cli resume --experiment-id <ID> --confirm-paid`,
    report: `${RUN} python -m lab.cli report --phase ${phase}`,
    approve: `${RUN} python -m lab.cli approve --phase ${Number(phase) + 1} --methods <YÖNTEMLER> --by <ad>`,
  };
}

router.get('/', async (req, res) => {
  try {
    if (!(await lab.tablesExist())) return res.render('lab', { currentPage: 'lab', title: 'Experiment Lab', missing: true });
    const [tot, exps, mans, meths, p0, lastReport] = await Promise.all([
      lab.totals(), lab.experiments(), lab.manifests(), lab.methods(),
      lab.latestReport('phase0_validation'), lab.latestReport('phase_report'),
    ]);
    const budgetMax = 5;
    const phaseState = lab.PHASES.map(p => {
      const e = exps.filter(x => x.phase === p.key);
      let state = 'bekliyor';
      if (p.key === '0' && p0) state = 'tamam';
      else if (e.some(x => x.status === 'completed')) state = 'tamam';
      else if (e.some(x => x.status === 'running' || x.status === 'paused')) state = 'sürüyor';
      else if (e.length) state = 'planlandı';
      return { ...p, state, n: e.length };
    });
    const mByPhase = {};
    for (const m of mans) {
      const k = m.manifest_id;
      (mByPhase[k] = mByPhase[k] || { manifest_id: k, phase: m.phase, total: 0, datasets: [] });
      mByPhase[k].total += m.n;
      mByPhase[k].datasets.push({ ...m, short: lab.DS_SHORT[m.dataset] });
    }
    const p0rows = p0 ? p0.summary.map(s => ({
      ...s, coverage: pct(s.coverage), empty: pct(s.empty_rate), err: pct(s.nlp_error_rate),
      ann: r1(s.ann_mean), tok: Math.round(s.prompt_tokens_mean), inc: Math.round(s.token_increase_vs_b00_mean),
      incPct: Math.round(s.token_increase_pct_mean), lat: r1(s.latency_ms_median), neg: pct(s.negation_preservation),
      kept: pct(s.original_text_preserved),
    })) : [];
    res.render('lab', {
      currentPage: 'lab', title: 'Experiment Lab',
      tot, budgetMax, budgetPct: Math.min(100, Math.round(100 * tot.cost / budgetMax)),
      exps: exps.map(e => ({ ...e, models: e.config.models, conditions: e.config.conditions,
        est: e.estimate && e.estimate.estimate_to_run ? e.estimate.estimate_to_run : null,
        planned: e.estimate ? e.estimate.planned_requests : null })),
      phaseState, manifests: Object.values(mByPhase), methods: meths, p0, p0rows,
      lastReport, cmd: commandBuilder(req.query), allMethods: ALL_METHODS,
    });
  } catch (err) { fail(res, err); }
});

router.get('/phase0', async (req, res) => {
  try {
    const p0 = await lab.latestReport('phase0_validation');
    if (!p0) return res.render('lab-phase0', { currentPage: 'lab', title: 'Faz 0', empty: true });
    const method = req.query.method || p0.methods[0];
    const cells = p0.cells.filter(c => c.method_id === method).map(c => ({
      ...c, short: lab.DS_SHORT[c.dataset], coverage: pct(c.coverage), ann: r1(c.ann_mean), inc: Math.round(c.token_increase_pct_mean),
      p95: r1(c.latency_ms_p95), neg: pct(c.negation_preservation),
      warn: Object.entries(c.warnings || {}).map(([k, v]) => `${k}=${v}`).join(', '),
    }));
    const samples = p0.samples.filter(s => s.method_id === method).map(s => ({ ...s, short: lab.DS_SHORT[s.dataset] }));
    // annotation sayısı / token artışı grafiği: yöntem × benchmark
    const chart = {
      labels: p0.methods,
      series: lab.DATASETS.map(ds => ({ label: lab.DS_SHORT[ds],
        data: p0.methods.map(m => { const c = p0.cells.find(x => x.method_id === m && x.dataset === ds); return c ? Math.round(c.token_increase_pct_mean) : null; }) })),
    };
    res.render('lab-phase0', { currentPage: 'lab', title: 'Faz 0', p0, method, methods: p0.methods.map(m => ({ m, active: m === method })),
      cells, samples, chartJson: JSON.stringify(chart) });
  } catch (err) { fail(res, err); }
});

router.get('/experiment/:id', async (req, res) => {
  try {
    const exp = await lab.experiment(req.params.id);
    if (!exp) return res.status(404).send('Deney bulunamadı');
    const [prog, rep, dry, qs] = await Promise.all([
      lab.progress(exp), lab.latestReport('phase_report', exp.experiment_id),
      lab.latestReport('dry_run', exp.experiment_id), lab.manifestQuestions(exp.manifest_id),
    ]);
    let board = null, heatDs = null, heatModel = null, charts = null;
    if (rep) {
      const ev = rep.evaluation.methods;
      const order = rep.ranking.concat(Object.keys(ev).filter(m => !rep.ranking.includes(m)));
      board = order.map((m, i) => ({ rank: i + 1, method: m, ...ev[m], recommended: rep.recommended.includes(m),
        uncertain: rep.uncertain.includes(m), eliminated: rep.eliminated[m] || null, flags: (rep.flags[m] || []).join('; '),
        base: pct(ev[m].baseline_accuracy), acc: pct(ev[m].accuracy), macro: r1(ev[m].macro_delta_pp), delta: r1(ev[m].delta_pp),
        ciLo: r1(ev[m].delta_ci[0]), ciHi: r1(ev[m].delta_ci[1]), vsC01: r1(ev[m].delta_vs_c01_pp),
        repair: pct(ev[m].repair_rate), damage: pct(ev[m].damage_rate), parse: pct(ev[m].parse_error_rate),
        net: ev[m].net_gain == null ? null : Math.round(1000 * ev[m].net_gain) / 1000,
        tin: ev[m].input_tokens_mean && Math.round(ev[m].input_tokens_mean), tout: ev[m].output_tokens_mean && Math.round(ev[m].output_tokens_mean),
        cost: ev[m].total_cost_usd }));
      heatDs = { cols: lab.DATASETS.map(d => lab.DS_SHORT[d]),
        rows: order.map(m => ({ method: m, cells: lab.DATASETS.map(d => ev[m].by_dataset[d] ? r1(ev[m].by_dataset[d].delta_pp) : null) })) };
      const models = exp.config.models;
      heatModel = { cols: models.map(x => x.split('/')[1] || x),
        rows: order.map(m => ({ method: m, cells: models.map(x => ev[m].by_model[x] ? r1(ev[m].by_model[x].delta_pp) : null) })) };
      charts = {
        methods: order,
        repair: order.map(m => pct(ev[m].repair_rate)), damage: order.map(m => pct(ev[m].damage_rate)),
        scatter: order.map(m => ({ x: Math.round(ev[m].input_tokens_mean || 0), y: r1(ev[m].macro_delta_pp), label: m })),
      };
    }
    res.render('lab-experiment', {
      currentPage: 'lab', title: exp.experiment_id, exp, prog, rep, dry, board, heatDs, heatModel,
      chartsJson: JSON.stringify(charts), hasCharts: !!charts,
      progPct: prog.expected ? Math.round(100 * prog.done / prog.expected) : 0,
      questions: qs.map(q => ({ ...q, short: lab.DS_SHORT[q.dataset], acc: q.info && q.info.baseline_accuracy != null ? pct(q.info.baseline_accuracy) : null })),
      cmd: {
        run: `${RUN} python -m lab.cli run --experiment-id ${exp.experiment_id} --confirm-paid`,
        report: `${RUN} python -m lab.cli report --experiment-id ${exp.experiment_id}`,
        approve: rep && rep.approve_command ? `${RUN} ${rep.approve_command}` : null,
      },
      configJson: JSON.stringify(exp.config, null, 2),
    });
  } catch (err) { fail(res, err); }
});

router.get('/prompt/:qid', async (req, res) => {
  try {
    const qid = parseInt(req.params.qid, 10);
    if (!Number.isFinite(qid)) return res.status(400).send('Geçersiz soru');
    const data = await lab.promptInspector(qid);
    if (!data) return res.status(404).send('Soru bulunamadı');
    const sel = req.query.m || 'D09';
    const prompts = data.prompts.map(p => ({ ...p, active: p.method_id === sel }));
    const active = prompts.find(p => p.active) || prompts.find(p => p.method_id !== 'B00') || prompts[0];
    res.render('lab-prompt', { currentPage: 'lab', title: `Prompt ${qid}`, q: data.question, prompts, active,
      base: prompts.find(p => p.method_id === 'B00'), back: req.query.exp || null });
  } catch (err) { fail(res, err); }
});

module.exports = router;
