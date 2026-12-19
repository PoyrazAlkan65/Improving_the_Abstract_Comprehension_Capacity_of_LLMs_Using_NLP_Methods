// Experiment Lab (Tez V2) — salt-okunur sorgular. Yalnızca lab_* tablolarını ve questions'ı okur.
// Deneyler CLI ile çalıştırılır (python -m lab.cli ...); panel hiçbir şey yazmaz veya başlatmaz.
const pool = require('../db/pool');

const DATASETS = ['bigbench_abstract_narrative', 'arn', 'morables', 'analobench'];
const DS_SHORT = { bigbench_abstract_narrative: 'BIG-bench', arn: 'ARN', morables: 'MORABLES', analobench: 'AnaloBench' };
const PHASES = [
  { key: '0', title: 'Faz 0', desc: 'Offline NLP doğrulama (API yok)' },
  { key: '1', title: 'Faz 1', desc: '10 soru × 4 benchmark, tüm yöntemler' },
  { key: '2', title: 'Faz 2', desc: '30 soru, en iyi 3 yöntem' },
  { key: '3', title: 'Faz 3', desc: '100 soru, 1–2 finalist' },
  { key: '4', title: 'Faz 4', desc: 'Akademik final (bağımsız test)' },
  { key: 'C1', title: 'CDPE C1', desc: 'Bağlaç tabanlı zenginleştirme pilotu: 10 soru × B00 + 3 varyant, tek ucuz model' },
  { key: 'C3', title: 'CDPE C3', desc: 'CDPE nihai: kalan sorular × B00 + seçilen varyant' },
];

async function tablesExist() {
  const r = await pool.query("SELECT to_regclass('public.lab_experiments') IS NOT NULL AS ok");
  return r.rows[0].ok;
}

async function latestReport(type, experimentId) {
  const r = await pool.query(
    `SELECT payload, created_at FROM lab_reports WHERE report_type = $1
       AND ($2::text IS NULL OR experiment_id = $2) ORDER BY created_at DESC LIMIT 1`, [type, experimentId || null]);
  return r.rows[0] ? { ...r.rows[0].payload, _created_at: r.rows[0].created_at } : null;
}

// Yöntem deneyi kararları (python -m lab.verdict): her (koşu, yöntem) ayrı bir kayıt. Koşu başına en yeni rapor.
async function verdicts() {
  const r = await pool.query(`SELECT DISTINCT ON (COALESCE(experiment_id, phase)) experiment_id, phase, payload, created_at
                                FROM lab_reports WHERE report_type = 'method_verdict'
                               ORDER BY COALESCE(experiment_id, phase), created_at DESC`);
  const entries = [];
  let noise = null, updated = null;
  for (const row of r.rows) {
    for (const e of row.payload.entries || []) entries.push(e);
    noise = noise || row.payload.noise;
    if (!updated || row.created_at > updated) updated = row.created_at;
  }
  entries.sort((a, b) => (a.experiment_id || 'Z').localeCompare(b.experiment_id || 'Z') || a.method_id.localeCompare(b.method_id));
  return { entries, noise, updated };
}

async function experiments() {
  const r = await pool.query(`
    SELECT e.experiment_id, e.phase, e.status, e.manifest_id, e.dry_run, e.budget_usd::float AS budget_usd,
           e.config, e.estimate, e.git_sha, e.template_version, e.notes, e.created_at, e.finished_at,
           COALESCE(x.n, 0)::int AS results, COALESCE(x.cost, 0)::float AS cost
      FROM lab_experiments e
      LEFT JOIN (SELECT experiment_id, COUNT(*) n, SUM(cost_usd) cost FROM lab_results GROUP BY 1) x
             ON x.experiment_id = e.experiment_id
     ORDER BY e.created_at DESC`);
  return r.rows;
}

async function totals() {
  const r = await pool.query(`SELECT COUNT(*)::int n, COALESCE(SUM(cost_usd), 0)::float cost,
                                     COUNT(*) FILTER (WHERE error_kind = 'api_error')::int api_errors
                                FROM lab_results`);
  const m = await pool.query('SELECT COUNT(DISTINCT manifest_id)::int n FROM lab_samples');
  const e = await pool.query('SELECT COUNT(*)::int n FROM lab_enrichments');
  return { ...r.rows[0], manifests: m.rows[0].n, enrichments: e.rows[0].n };
}

async function manifests() {
  const r = await pool.query(`SELECT manifest_id, phase, dataset, COUNT(*)::int n,
                                     COUNT(*) FILTER (WHERE stratum = 'easy')::int easy,
                                     COUNT(*) FILTER (WHERE stratum = 'medium')::int medium,
                                     COUNT(*) FILTER (WHERE stratum = 'hard')::int hard,
                                     COUNT(*) FILTER (WHERE stratum LIKE 'fill:%')::int fill
                                FROM lab_samples GROUP BY 1, 2, 3 ORDER BY 2, 1, 3`);
  return r.rows;
}

async function methods() {
  const r = await pool.query(`SELECT DISTINCT ON (method_id) method_id, version, name, description, is_control
                                FROM lab_methods ORDER BY method_id, registered_at DESC`);
  return r.rows;
}

async function experiment(id) {
  const r = await pool.query('SELECT *, budget_usd::float AS budget_usd FROM lab_experiments WHERE experiment_id = $1', [id]);
  return r.rows[0] || null;
}

// Plan kapsamındaki (manifest × model × koşul) sonuçların ilerlemesi
async function progress(exp) {
  const c = exp.config;
  const r = await pool.query(`
    SELECT r.method_id, r.model, COUNT(*)::int n,
           COUNT(*) FILTER (WHERE r.error_kind = 'api_error')::int api_errors,
           COUNT(*) FILTER (WHERE r.is_correct)::int correct,
           COALESCE(SUM(r.cost_usd), 0)::float cost
      FROM lab_results r
      JOIN lab_samples s ON s.question_id = r.question_id AND s.manifest_id = $1
     WHERE r.model = ANY($2) AND r.method_id = ANY($3) AND r.target IN ($4, 'none') AND r.repeat_id = $5
     GROUP BY 1, 2`, [exp.manifest_id, c.models, c.conditions, c.target, c.repeat_id || 0]);
  const nq = (await pool.query('SELECT COUNT(*)::int n FROM lab_samples WHERE manifest_id = $1', [exp.manifest_id])).rows[0].n;
  const cells = {};
  for (const row of r.rows) cells[`${row.method_id}|${row.model}`] = row;
  const rows = c.conditions.map(m => ({
    method: m,
    cells: c.models.map(model => {
      const x = cells[`${m}|${model}`] || { n: 0, api_errors: 0, correct: 0, cost: 0 };
      return { ...x, model, expected: nq, pct: nq ? Math.round(100 * x.n / nq) : 0 };
    }),
  }));
  const done = r.rows.reduce((a, x) => a + x.n - x.api_errors, 0);
  return { rows, nq, done, expected: nq * c.models.length * c.conditions.length };
}

async function manifestQuestions(manifestId) {
  // lab_questions (Faz G3, 005 migration) soruları da gösterilir; ana sorular için davranış aynı
  const r = await pool.query(`SELECT s.question_id, s.dataset, s.position, s.stratum, s.difficulty, s.info,
                                     LEFT(COALESCE(q.input, lq.input), 160) AS preview
                                FROM lab_samples s LEFT JOIN questions q USING (question_id)
                                LEFT JOIN lab_questions lq USING (question_id)
                               WHERE s.manifest_id = $1 ORDER BY s.dataset, s.position`, [manifestId]);
  return r.rows;
}

async function promptInspector(qid, models) {
  const q = (await pool.query(`SELECT question_id, dataset, input, choice_a, choice_b, choice_c, choice_d, choice_e,
                                      correct_letter FROM questions WHERE question_id = $1
                                UNION ALL
                                SELECT question_id, dataset, input, choice_a, choice_b, choice_c, choice_d, choice_e,
                                      correct_letter FROM lab_questions WHERE question_id = $1`, [qid])).rows[0];
  if (!q) return null;
  const prompts = (await pool.query(`SELECT DISTINCT ON (method_id, target) prompt_hash, method_id, target, text,
                                            template_version, created_at
                                       FROM lab_prompts WHERE question_id = $1
                                      ORDER BY method_id, target, created_at DESC`, [qid])).rows;
  const results = (await pool.query(`SELECT method_id, target, model, predicted, is_correct, error_kind, prompt_hash,
                                            input_tokens, output_tokens, reasoning_tokens, cost_usd::float AS cost,
                                            LEFT(response, 400) AS response
                                       FROM lab_results WHERE question_id = $1
                                        AND ($2::text[] IS NULL OR model = ANY($2))
                                      ORDER BY method_id, model`, [qid, models || null])).rows;
  const byHash = {};
  for (const r of results) (byHash[r.prompt_hash] = byHash[r.prompt_hash] || []).push(r);
  const order = ['B00', 'C01', 'D08', 'D07-rb', 'D06', 'D04', 'D05', 'D09', 'D10', 'D08-ng', 'D07-rb-ng', 'D06-ng', 'D04-ng', 'D05-ng', 'D09-ng', 'D10-ng',
                 'CDPE_V1_MINIMAL', 'CDPE_V1_SEMANTIC', 'CDPE_V1_EXTENDED'];
  prompts.sort((a, b) => (order.indexOf(a.method_id) + 99 * (order.indexOf(a.method_id) < 0)) -
                         (order.indexOf(b.method_id) + 99 * (order.indexOf(b.method_id) < 0)));
  const base = prompts.find(p => p.method_id === 'B00');
  for (const p of prompts) {
    p.results = byHash[p.prompt_hash] || [];
    // B00'a göre eklenen kısım (annotation / rehber) — inceleme kolaylığı
    if (base && p !== base) {
      const tailIdx = base.text.lastIndexOf('Respond with only');
      const head = base.text.slice(0, tailIdx);
      p.added = p.text.startsWith(head) ? p.text.slice(head.length, p.text.lastIndexOf('Respond with only')).trim() : null;
    }
  }
  return { question: q, prompts };
}

module.exports = {
  DATASETS, DS_SHORT, PHASES, tablesExist, latestReport, experiments, verdicts, totals, manifests, methods,
  experiment, progress, manifestQuestions, promptInspector,
};
