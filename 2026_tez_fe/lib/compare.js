const pool = require('../db/pool');

// Veri setlerinin sabit sırası ve görev bilgileri (Genel Bakış sayfası için)
const DATASETS = [
  { key: 'bigbench_abstract_narrative', short: 'BIG-bench',  task: 'Hikâye → doğru anlam/atasözü', options: 5, qWords: 'kısa hikâye', optWords: 12  },
  { key: 'arn',                         short: 'ARN',        task: 'Sorgu hikâyesi → analog hikâye', options: 2, qWords: '~80 kelime',  optWords: 80  },
  { key: 'morables',                    short: 'MORABLES',   task: 'Fabl → doğru ders (moral)',      options: 5, qWords: '~113 kelime', optWords: 9   },
  { key: 'analobench',                  short: 'AnaloBench', task: 'Sorgu hikâyesi → analog hikâye', options: 4, qWords: '~188 kelime', optWords: 188 },
];

// Modeller: farklı çalıştırmalardaki adlar tek ada indirgenir
const MODELS = [
  { key: 'claude-opus-4.5', label: 'Claude Opus 4.5' },
  { key: 'gemini-2.5-pro',  label: 'Gemini 2.5 Pro' },
  { key: 'gpt-5.2',         label: 'GPT-5.2' },
  { key: 'grok',            label: 'Grok (3 → 4.7)' },
  { key: 'deepseek-r1',     label: 'DeepSeek-R1' },
  { key: 'llama-4-scout',   label: 'Llama 4 Scout' },
];
const normModel = m => {
  const s = (m.split('/')[1] || m);
  if (s.startsWith('grok')) return 'grok';
  if (s === 'claude-opus-4-5') return 'claude-opus-4.5';
  return s;
};

const PROMPTS = ['original', 'ner', 'nerw2v'];
const pct = (c, n) => (n ? Math.round(1000 * c / n) / 10 : null);

/** Tüm karşılaştırma verisi tek sorgudan türetilir. */
async function overview() {
  const { rows } = await pool.query(`
    SELECT dataset, run_tag, enrich_target, model, prompt_type,
           COUNT(*)::int AS n, SUM(is_correct::int)::int AS c,
           COUNT(*) FILTER (WHERE predicted = '?')::int AS q
      FROM model_responses
     GROUP BY 1,2,3,4,5
  `);

  const acc = () => ({ n: 0, c: 0, q: 0 });
  const add = (o, r) => { o.n += r.n; o.c += r.c; o.q += r.q; };

  // 1) model × veri seti (original prompt; aynı prompt'un tüm çalıştırmaları birleşik)
  const mxd = {}, dsOrig = {}, dsAll = {}, dsRef = {};
  // 2) çalıştırma × prompt türü
  const runs = {};
  for (const r of rows) {
    const m = normModel(r.model);
    if (r.prompt_type === 'original') {
      add((mxd[`${m}|${r.dataset}`] ||= acc()), r);
      add((dsOrig[r.dataset] ||= acc()), r);
    }
    add((dsAll[r.dataset] ||= acc()), r);
    dsRef[r.dataset] = (dsRef[r.dataset] || 0) + r.q;
    const run = (runs[r.run_tag] ||= { key: r.run_tag, dataset: r.dataset, enrich: r.enrich_target, p: {} });
    add((run.p[r.prompt_type] ||= acc()), r);
  }

  const dsList = DATASETS.filter(d => dsAll[d.key]).map(d => {
    const byModel = MODELS.map(m => ({ ...m, pct: pct(mxd[`${m.key}|${d.key}`]?.c, mxd[`${m.key}|${d.key}`]?.n) }));
    const best = byModel.filter(x => x.pct != null).sort((a, b) => b.pct - a.pct)[0];
    return {
      ...d,
      origPct: pct(dsOrig[d.key].c, dsOrig[d.key].n),
      responses: dsAll[d.key].n,
      refusals: dsRef[d.key],
      best,
    };
  });

  const matrix = MODELS.map(m => {
    const cells = dsList.map(d => {
      const v = mxd[`${m.key}|${d.key}`];
      return { dataset: d.short, pct: v ? pct(v.c, v.n) : null };
    });
    const vals = cells.map(c => c.pct).filter(v => v != null);
    return { ...m, cells, avg: vals.length ? Math.round(10 * vals.reduce((a, b) => a + b, 0) / vals.length) / 10 : null };
  }).sort((a, b) => (b.avg ?? 0) - (a.avg ?? 0));

  const runList = DATASETS.flatMap(d =>
    Object.values(runs).filter(r => r.dataset === d.key).sort((a, b) => a.enrich.localeCompare(b.enrich)).map(r => {
      const v = Object.fromEntries(PROMPTS.map(p => [p, r.p[p] ? pct(r.p[p].c, r.p[p].n) : null]));
      const round1 = x => Math.round(10 * x) / 10;
      return {
        key: r.key, dataset: d.short, optWords: d.optWords,
        enrich: r.enrich,
        enrichLabel: r.enrich === 'choices' ? 'seçenekler' : 'soru',
        label: `${d.short} · ${r.enrich === 'choices' ? 'seçenek' : 'soru'}`,
        ...v,
        dNer:    v.ner    != null && v.original != null ? round1(v.ner - v.original) : null,
        dNerw2v: v.nerw2v != null && v.original != null ? round1(v.nerw2v - v.original) : null,
        refusals: PROMPTS.reduce((s, p) => s + (r.p[p]?.q || 0), 0),
      };
    }));

  return { datasets: dsList, matrix, runs: runList, models: MODELS };
}

module.exports = { overview, DATASETS, MODELS };
