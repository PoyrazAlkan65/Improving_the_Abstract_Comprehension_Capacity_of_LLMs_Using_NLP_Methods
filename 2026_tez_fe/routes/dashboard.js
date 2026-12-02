const express  = require('express');
const router   = express.Router();
const pool     = require('../db/pool');
const datasets = require('../lib/datasets');

router.get('/', async (req, res) => {
  try {
    const list     = await datasets.listDatasets();
    const selected = datasets.resolve(req.query.dataset, list);
    // $1 NULL → tüm veri setleri
    const ds  = selected === datasets.ALL ? null : selected;
    const DS  = '($1::text IS NULL OR dataset = $1)';
    const DSm = '($1::text IS NULL OR mr.dataset = $1)';

    const [overviewR, byModelR, byPromptR, recentR] = await Promise.all([
      pool.query(`
        SELECT
          COUNT(*)                                                              AS total_responses,
          SUM(CASE WHEN is_correct THEN 1 ELSE 0 END)                          AS correct_count,
          ROUND(100.0 * SUM(CASE WHEN is_correct THEN 1 ELSE 0 END)
                / NULLIF(COUNT(*), 0), 1)                                       AS overall_pct,
          COUNT(DISTINCT model)                                                 AS model_count
        FROM model_responses
        WHERE ${DS}
      `, [ds]),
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
      `, [ds]),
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
      `, [ds]),
      pool.query(`
        SELECT mr.id, mr.question_id, mr.model, mr.prompt_type, mr.dataset,
               mr.predicted, mr.is_correct, mr.created_at
        FROM model_responses mr
        WHERE ${DSm}
        ORDER BY mr.created_at DESC
        LIMIT 15
      `, [ds]),
    ]);

    const ov = overviewR.rows[0];
    const totalDone    = parseInt(ov.total_responses) || 0;
    const correctCount = parseInt(ov.correct_count)   || 0;
    const scope        = ds ? list.filter(d => d.key === ds) : list;
    const totalExpected = scope.reduce((s, d) => s + d.expected, 0);
    const completionPct = totalExpected ? Math.round((totalDone / totalExpected) * 100) : 0;

    const byModel  = byModelR.rows;
    const byPrompt = byPromptR.rows;

    const modelChart = {
      labels: byModel.map(r => r.model.split('/')[1] || r.model),
      data:   byModel.map(r => parseFloat(r.pct) || 0),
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
    });
  } catch (err) {
    console.error(err);
    res.status(500).send('<pre>DB Hatası: ' + err.message + '</pre>');
  }
});

module.exports = router;
