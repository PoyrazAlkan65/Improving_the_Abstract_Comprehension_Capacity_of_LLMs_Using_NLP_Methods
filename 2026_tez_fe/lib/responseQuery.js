/**
 * Sorgular sayfası ve Excel dışa aktarımı için ortak filtre/sorgu kurucu.
 *
 * Görünümler:
 *   grouped → her satır: soru × model × çalıştırma; original / ner / nerw2v yan yana
 *   list    → her satır tek bir cevap
 *
 * Filtreler: dataset, run, model (ikisinde ortak)
 *   list    : prompt_type, correct ('true' | 'false')
 *   grouped : outcome ('all_true' | 'all_false' | 'mixed') — 3 halin sonucu
 */
const datasets = require('./datasets');

const OUTCOMES = {
  all_true:  'n_ok = n_total',
  all_false: 'n_ok = 0',
  mixed:     'n_ok > 0 AND n_ok < n_total',
};

function readFilters(query, list) {
  const view    = query.view === 'list' ? 'list' : 'grouped';
  const dataset = datasets.resolve(query.dataset || datasets.ALL, list, datasets.ALL);
  const run     = datasets.resolveRun(query.run || datasets.ALL, dataset, list, datasets.ALL);
  return {
    view, dataset, run,
    model:       query.model || '',
    prompt_type: ['original', 'ner', 'nerw2v'].includes(query.prompt_type) ? query.prompt_type : '',
    correct:     ['true', 'false'].includes(query.correct) ? query.correct : '',
    outcome:     OUTCOMES[query.outcome] ? query.outcome : '',
  };
}

/** Ortak (veri seti / çalıştırma / model) koşulları. */
function baseWhere(f, params) {
  const c = [];
  if (f.dataset !== datasets.ALL) { params.push(f.dataset); c.push(`mr.dataset = $${params.length}`); }
  if (f.run     !== datasets.ALL) { params.push(f.run);     c.push(`mr.run_tag = $${params.length}`); }
  if (f.model)                    { params.push(f.model);   c.push(`mr.model = $${params.length}`); }
  return c;
}

/** Liste görünümü koşulları (tek cevap satırları). */
function listWhere(f, params) {
  const c = baseWhere(f, params);
  if (f.prompt_type) { params.push(f.prompt_type); c.push(`mr.prompt_type = $${params.length}`); }
  if (f.correct === 'true')  c.push('mr.is_correct = true');
  if (f.correct === 'false') c.push('mr.is_correct = false');
  return c.length ? 'WHERE ' + c.join(' AND ') : '';
}

/** Gruplu görünüm: soru × model × çalıştırma başına 3 prompt türü yan yana. */
function groupedSql(f, params) {
  const c = baseWhere(f, params);
  const where  = c.length ? 'WHERE ' + c.join(' AND ') : '';
  const having = f.outcome ? `WHERE ${OUTCOMES[f.outcome]}` : '';
  const col = p => `
      MAX(mr.id)        FILTER (WHERE mr.prompt_type = '${p}') AS ${p}_id,
      MAX(mr.predicted) FILTER (WHERE mr.prompt_type = '${p}') AS ${p}_pred,
      BOOL_OR(mr.is_correct) FILTER (WHERE mr.prompt_type = '${p}') AS ${p}_ok`;
  return `
    WITH g AS (
      SELECT mr.dataset, mr.run_tag, MIN(mr.enrich_target) AS enrich_target,
             mr.question_id, mr.model,
             MIN(q.correct_letter) AS correct_letter,
             ${col('original')}, ${col('ner')}, ${col('nerw2v')},
             COUNT(*)::int AS n_total,
             SUM(mr.is_correct::int)::int AS n_ok
        FROM model_responses mr
        JOIN questions q ON q.question_id = mr.question_id
        ${where}
       GROUP BY mr.dataset, mr.run_tag, mr.question_id, mr.model
    )
    SELECT * FROM g ${having}`;
}

module.exports = { readFilters, listWhere, groupedSql, OUTCOMES };
