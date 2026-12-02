const pool = require('../db/pool');

// Bilinen veri setlerinin görünen adları; DB'de yeni bir dataset çıkarsa anahtarı gösterilir.
const LABELS = {
  bigbench_abstract_narrative: 'BIG-bench Abstract Narrative',
  arn: 'ARN — Analogical Reasoning on Narratives',
};

const DEFAULT_DATASET = 'bigbench_abstract_narrative';
const ALL = 'all';

const label = key => LABELS[key] || key;

/**
 * DB'deki veri setleri: soru sayısı, cevap sayısı, model sayısı ve beklenen
 * cevap sayısı (soru × model × prompt türü).
 */
async function listDatasets() {
  const { rows } = await pool.query(`
    SELECT q.dataset,
           q.n_questions,
           COALESCE(r.n_responses, 0) AS n_responses,
           COALESCE(r.n_models, 0)    AS n_models,
           COALESCE(r.n_prompts, 0)   AS n_prompts,
           q.first_added
    FROM (SELECT dataset, COUNT(*) AS n_questions, MIN(added_at) AS first_added
            FROM questions GROUP BY dataset) q
    LEFT JOIN (SELECT dataset, COUNT(*) AS n_responses,
                      COUNT(DISTINCT model) AS n_models,
                      COUNT(DISTINCT prompt_type) AS n_prompts
                 FROM model_responses GROUP BY dataset) r USING (dataset)
    ORDER BY q.first_added NULLS FIRST, q.dataset
  `);
  return rows.map(r => ({
    key:         r.dataset,
    label:       label(r.dataset),
    questions:   parseInt(r.n_questions),
    responses:   parseInt(r.n_responses),
    models:      parseInt(r.n_models),
    expected:    parseInt(r.n_questions) * parseInt(r.n_models) * 3,
  }));
}

/** ?dataset= değerini doğrular; bilinmeyen değer → varsayılan. 'all' → filtre yok. */
function resolve(requested, datasets, fallback = DEFAULT_DATASET) {
  if (requested === ALL) return ALL;
  if (datasets.some(d => d.key === requested)) return requested;
  return datasets.some(d => d.key === fallback) ? fallback : ALL;
}

module.exports = { listDatasets, resolve, label, ALL, DEFAULT_DATASET };
