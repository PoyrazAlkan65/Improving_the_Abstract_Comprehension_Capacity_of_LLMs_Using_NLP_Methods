const express = require('express');
const router  = express.Router();
const pool    = require('../db/pool');

const TOTAL_EXPECTED = 1800; // 100 soru × 6 model × 3 prompt türü

router.get('/', async (req, res) => {
  try {
    const [overviewR, byModelR, byPromptR, recentR, matrixR] = await Promise.all([
      pool.query(`
        SELECT
          COUNT(*)                                                              AS total_responses,
          SUM(CASE WHEN is_correct THEN 1 ELSE 0 END)                          AS correct_count,
          ROUND(100.0 * SUM(CASE WHEN is_correct THEN 1 ELSE 0 END)
                / NULLIF(COUNT(*), 0), 1)                                       AS overall_pct
        FROM model_responses
      `),
      pool.query(`
        SELECT model,
          COUNT(*)                                                              AS total,
          SUM(CASE WHEN is_correct THEN 1 ELSE 0 END)                          AS correct,
          ROUND(100.0 * SUM(CASE WHEN is_correct THEN 1 ELSE 0 END)
                / NULLIF(COUNT(*), 0), 1)                                       AS pct
        FROM model_responses
        GROUP BY model
        ORDER BY pct DESC NULLS LAST
      `),
      pool.query(`
        SELECT prompt_type,
          COUNT(*)                                                              AS total,
          SUM(CASE WHEN is_correct THEN 1 ELSE 0 END)                          AS correct,
          ROUND(100.0 * SUM(CASE WHEN is_correct THEN 1 ELSE 0 END)
                / NULLIF(COUNT(*), 0), 1)                                       AS pct
        FROM model_responses
        GROUP BY prompt_type
        ORDER BY pct DESC NULLS LAST
      `),
      pool.query(`
        SELECT mr.id, mr.question_id, mr.model, mr.prompt_type,
               mr.predicted, mr.is_correct, mr.created_at
        FROM model_responses mr
        ORDER BY mr.created_at DESC
        LIMIT 15
      `),
      pool.query(`
        SELECT model, prompt_type,
          ROUND(100.0 * SUM(CASE WHEN is_correct THEN 1 ELSE 0 END)
                / NULLIF(COUNT(*), 0), 1) AS pct
        FROM model_responses
        GROUP BY model, prompt_type
        ORDER BY model, prompt_type
      `),
    ]);

    const ov = overviewR.rows[0];
    const totalDone    = parseInt(ov.total_responses) || 0;
    const correctCount = parseInt(ov.correct_count)   || 0;
    const completionPct = Math.round((totalDone / TOTAL_EXPECTED) * 100);

    const byModel  = byModelR.rows;
    const byPrompt = byPromptR.rows;
    const recent   = recentR.rows;

    // Chart verisi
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
      overview: {
        totalResponses: totalDone,
        correctCount,
        overallPct:     ov.overall_pct || 0,
        completionPct,
        totalExpected:  TOTAL_EXPECTED,
      },
      byModel,
      byPrompt,
      recent,
      modelChartJson:  JSON.stringify(modelChart),
      promptChartJson: JSON.stringify(promptChart),
    });
  } catch (err) {
    console.error(err);
    res.status(500).send('<pre>DB Hatası: ' + err.message + '</pre>');
  }
});

module.exports = router;
