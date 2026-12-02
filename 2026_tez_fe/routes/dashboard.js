const express  = require('express');
const router   = express.Router();
const pool     = require('../db/pool');
const datasets = require('../lib/datasets');
const compare  = require('../lib/compare');

router.get('/', async (req, res) => {
  try {
    const list     = await datasets.listDatasets();

    // Varsayılan açılış: Genel Bakış (veri setlerinin karşılaştırması)
    if (!req.query.dataset || req.query.dataset === 'overview') {
      const data = await compare.overview();
      const project = require('../lib/project');
      const fmt = v => ((v > 0 ? '+' : v < 0 ? '−' : '') + Math.abs(v).toFixed(1)).replace('.', ',');
      const qRuns = data.runs.filter(r => r.enrich === 'question');
      const bb = data.runs.find(r => r.dataset === 'BIG-bench');
      const summary = {
        totalResponses: data.datasets.reduce((s, d) => s + d.responses, 0).toLocaleString('tr-TR'),
        questionMaxAbs: Math.max(...qRuns.flatMap(r => [Math.abs(r.dNer), Math.abs(r.dNerw2v)])).toFixed(1).replace('.', ','),
        choiceDeltas:   data.runs.filter(r => r.enrich === 'choices').sort((x, y) => x.optWords - y.optWords),
        bigbenchDeltas: bb ? `${fmt(bb.dNer)} / ${fmt(bb.dNerw2v)}` : '–',
      };
      return res.render('overview', {
        currentPage: 'dashboard',
        title: 'Genel Bakış',
        datasets: list,
        overviewActive: true,
        data,
        summary,
        project:    project.PROJECT,
        benchmarks: project.BENCHMARKS,
        planned:    project.PLANNED,
        modelSlots: { 'claude-opus-4.5': 1, 'gemini-2.5-pro': 2, 'gpt-5.2': 3, grok: 4, 'deepseek-r1': 5, 'llama-4-scout': 6 },
      });
    }

    const selected = datasets.resolve(req.query.dataset, list);
    // Çalıştırma: varsayılan veri setinin en yeni çalıştırması (sonuçlar çalıştırmalar arası toplanmasın)
    const selRun   = datasets.resolveRun(req.query.run, selected, list);
    // $1 NULL → tüm veri setleri, $2 NULL → tüm çalıştırmalar
    const ds  = selected === datasets.ALL ? null : selected;
    const run = selRun   === datasets.ALL ? null : selRun;
    const DS  = '($1::text IS NULL OR dataset = $1) AND ($2::text IS NULL OR run_tag = $2)';
    const DSm = '($1::text IS NULL OR mr.dataset = $1) AND ($2::text IS NULL OR mr.run_tag = $2)';

    const [overviewR, byModelR, byPromptR, recentR, mxpR] = await Promise.all([
      pool.query(`
        SELECT
          COUNT(*)                                                              AS total_responses,
          SUM(CASE WHEN is_correct THEN 1 ELSE 0 END)                          AS correct_count,
          ROUND(100.0 * SUM(CASE WHEN is_correct THEN 1 ELSE 0 END)
                / NULLIF(COUNT(*), 0), 1)                                       AS overall_pct,
          COUNT(DISTINCT model)                                                 AS model_count
        FROM model_responses
        WHERE ${DS}
      `, [ds, run]),
      pool.query(`
        SELECT model,
          COUNT(*)                                                              AS total,
          SUM(CASE WHEN is_correct THEN 1 ELSE 0 END)                          AS correct,
          ROUND(100.0 * SUM(CASE WHEN is_correct THEN 1 ELSE 0 END)
                / NULLIF(COUNT(*), 0), 1)                                       AS pct
        FROM model_responses
        WHERE ${DS}
        GROUP BY model
        ORDER BY pct DESC NULLS LAST
      `, [ds, run]),
      pool.query(`
        SELECT prompt_type,
          COUNT(*)                                                              AS total,
          SUM(CASE WHEN is_correct THEN 1 ELSE 0 END)                          AS correct,
          ROUND(100.0 * SUM(CASE WHEN is_correct THEN 1 ELSE 0 END)
                / NULLIF(COUNT(*), 0), 1)                                       AS pct
        FROM model_responses
        WHERE ${DS}
        GROUP BY prompt_type
        ORDER BY pct DESC NULLS LAST
      `, [ds, run]),
      pool.query(`
        SELECT mr.id, mr.question_id, mr.model, mr.prompt_type, mr.dataset,
               mr.predicted, mr.is_correct, mr.created_at
        FROM model_responses mr
        WHERE ${DSm}
        ORDER BY mr.created_at DESC
        LIMIT 15
      `, [ds, run]),
      pool.query(`
        SELECT model, prompt_type,
          ROUND(100.0 * SUM(CASE WHEN is_correct THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0), 1) AS pct
        FROM model_responses
        WHERE ${DS}
        GROUP BY model, prompt_type
      `, [ds, run]),
    ]);

    const ov = overviewR.rows[0];
    const totalDone    = parseInt(ov.total_responses) || 0;
    const correctCount = parseInt(ov.correct_count)   || 0;
    const scope        = ds ? list.filter(d => d.key === ds) : list;
    const scopeRuns    = scope.flatMap(d => d.runs).filter(r => !run || r.key === run);
    const totalExpected = scopeRuns.reduce((s, r) => s + r.expected, 0);
    const dsEntry      = list.find(d => d.key === selected);
    const runs         = (dsEntry ? dsEntry.runs : []).map(r => ({ ...r, active: r.key === selRun }));
    const completionPct = totalExpected ? Math.round((totalDone / totalExpected) * 100) : 0;

    const byModel  = byModelR.rows;
    const byPrompt = byPromptR.rows;

    const modelChart = {
      labels: byModel.map(r => r.model.split('/')[1] || r.model),
      data:   byModel.map(r => parseFloat(r.pct) || 0),
    };
    // Model × prompt türü (gruplu çubuk)
    const mxpModels = byModel.map(r => r.model);
    const mxpChart = {
      labels: mxpModels.map(m => m.split('/')[1] || m),
      series: ['original', 'ner', 'nerw2v'].map(p => ({
        label: p,
        data: mxpModels.map(m => {
          const r = mxpR.rows.find(x => x.model === m && x.prompt_type === p);
          return r ? parseFloat(r.pct) : null;
        }),
      })),
    };

    const promptChart = {
      labels: byPrompt.map(r => r.prompt_type),
      data:   byPrompt.map(r => parseFloat(r.pct) || 0),
    };

    res.render('dashboard', {
      currentPage: 'dashboard',
      title: 'Dashboard',
      datasets: list.map(d => ({ ...d, active: d.key === selected })),
      allActive: selected === datasets.ALL,
      selectedDataset: selected,
      selectedLabel: selected === datasets.ALL ? 'Tüm veri setleri' : datasets.label(selected),
      runs,
      showRuns:    runs.length > 1,
      allRunsActive: selRun === datasets.ALL,
      selectedRun: selRun,
      selectedRunLabel: run ? datasets.runLabel(run) : '',
      overview: {
        totalResponses: totalDone,
        correctCount,
        overallPct:     ov.overall_pct || 0,
        completionPct,
        totalExpected,
        modelCount:     parseInt(ov.model_count) || 0,
      },
      byModel,
      byPrompt,
      recent: recentR.rows,
      modelChartJson:  JSON.stringify(modelChart),
      promptChartJson: JSON.stringify(promptChart),
      mxpChartJson:    JSON.stringify(mxpChart),
    });
  } catch (err) {
    console.error(err);
    res.status(500).send('<pre>DB Hatası: ' + err.message + '</pre>');
  }
});

// ── Proje tanıtım sayfası ────────────────────────────────────────────────────
router.get('/proje', async (req, res) => {
  try {
    const data = await compare.overview();
    const project = require('../lib/project');
    const fmt = v => ((v > 0 ? '+' : v < 0 ? '−' : '') + Math.abs(v).toFixed(1)).replace('.', ',');
    const bb = data.runs.find(r => r.dataset === 'BIG-bench');
    res.render('project', {
      currentPage: 'project',
      title: 'Proje',
      summary: {
        totalResponses: data.datasets.reduce((s, d) => s + d.responses, 0).toLocaleString('tr-TR'),
        bigbenchDeltas: bb ? `${fmt(bb.dNer)} / ${fmt(bb.dNerw2v)}` : '–',
      },
      project:    project.PROJECT,
      benchmarks: project.BENCHMARKS,
      planned:    project.PLANNED,
    });
  } catch (err) {
    console.error(err);
    res.status(500).send('<pre>DB Hatası: ' + err.message + '</pre>');
  }
});

module.exports = router;
