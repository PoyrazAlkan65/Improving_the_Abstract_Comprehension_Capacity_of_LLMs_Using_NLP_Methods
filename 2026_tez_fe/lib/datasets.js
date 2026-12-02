const pool = require('../db/pool');

// Bilinen veri setlerinin görünen adları; DB'de yeni bir dataset çıkarsa anahtarı gösterilir.
const LABELS = {
  bigbench_abstract_narrative: 'BIG-bench Abstract Narrative',
  arn: 'ARN — Analogical Reasoning on Narratives',
  morables: 'MORABLES — Moral Fables (MCQA)',
  analobench: 'AnaloBench — T1 Subset S10',
};

// Çalıştırmaların (run_tag) kısa açıklamaları
const RUN_LABELS = {
  'v1_bigbench_2026-04':       'v1 — soru metni zenginleştirildi',
  'arn_v1_2026-12-02':         'v1 — sorgu hikâyesi zenginleştirildi',
  'arn_v2_choices_2026-12-02': 'v2 — seçenekler zenginleştirildi',
  'morables_v1_choices_2026-12-02':  'v1 — seçenekler zenginleştirildi',
  'morables_v2_question_2026-12-02': 'v2 — fabl zenginleştirildi',
  'analobench_v1_choices_2026-12-02':  'v1 — adaylar zenginleştirildi',
  'analobench_v2_question_2026-12-02': 'v2 — sorgu hikâyesi zenginleştirildi',
};

const DEFAULT_DATASET = 'bigbench_abstract_narrative';
const ALL = 'all';

const label    = key => LABELS[key] || key;
const runLabel = tag => RUN_LABELS[tag] || tag;

/**
 * DB'deki çalıştırmalar (dataset + run_tag): cevap/model sayısı, zenginleştirme hedefi.
 * Her veri seti içinde eskiden yeniye sıralı.
 */
async function listRuns() {
  const { rows } = await pool.query(`
    SELECT dataset, run_tag,
           COUNT(*)              AS n_responses,
           COUNT(DISTINCT model) AS n_models,
           MIN(enrich_target)    AS enrich_target,
           MIN(created_at)       AS first_at
      FROM model_responses
     GROUP BY dataset, run_tag
     ORDER BY dataset, MIN(created_at)
  `);
  return rows.map(r => ({
    dataset:      r.dataset,
    key:          r.run_tag,
    label:        runLabel(r.run_tag),
    responses:    parseInt(r.n_responses),
    models:       parseInt(r.n_models),
    enrichTarget: r.enrich_target,
  }));
}

/**
 * DB'deki veri setleri: soru sayısı, cevap sayısı, çalıştırmaları ve beklenen
 * cevap sayısı (her çalıştırma için soru × model × prompt türü).
 */
async function listDatasets(runs) {
  runs = runs || await listRuns();
  const { rows } = await pool.query(`
    SELECT dataset, COUNT(*) AS n_questions, MIN(added_at) AS first_added
      FROM questions GROUP BY dataset
     ORDER BY MIN(added_at) NULLS FIRST, dataset
  `);
  return rows.map(r => {
    const questions = parseInt(r.n_questions);
    const dsRuns = runs.filter(x => x.dataset === r.dataset)
                       .map(x => ({ ...x, expected: questions * x.models * 3 }));
    return {
      key:       r.dataset,
      label:     label(r.dataset),
      questions,
      runs:      dsRuns,
      responses: dsRuns.reduce((s, x) => s + x.responses, 0),
      expected:  dsRuns.reduce((s, x) => s + x.expected, 0),
    };
  });
}

/** ?dataset= değerini doğrular; bilinmeyen değer → varsayılan. 'all' → filtre yok. */
function resolve(requested, datasets, fallback = DEFAULT_DATASET) {
  if (requested === ALL) return ALL;
  if (datasets.some(d => d.key === requested)) return requested;
  return datasets.some(d => d.key === fallback) ? fallback : ALL;
}

/**
 * ?run= değerini seçili veri setine göre doğrular. Döner: run_tag ya da ALL.
 * Veri seti 'all' ise çalıştırma filtresi yok. Geçersiz/boş değer → fallback
 * ('latest' = veri setinin en yeni çalıştırması, aksi halde ALL).
 */
function resolveRun(requested, dataset, datasets, fallback = 'latest') {
  if (dataset === ALL) return ALL;
  const runs = (datasets.find(d => d.key === dataset) || { runs: [] }).runs;
  if (requested === ALL) return ALL;
  if (runs.some(r => r.key === requested)) return requested;
  if (fallback === 'latest' && runs.length) return runs[runs.length - 1].key;
  return ALL;
}

module.exports = { listRuns, listDatasets, resolve, resolveRun, label, runLabel, ALL, DEFAULT_DATASET };
