const express = require('express');
const router  = express.Router();
const pool    = require('../db/pool');

const PAGE_SIZE = 50;

// ── Liste ────────────────────────────────────────────────────────────────────
router.get('/', async (req, res) => {
  const { model, prompt_type, correct, page = '1' } = req.query;
  const currentPage = Math.max(1, parseInt(page) || 1);
  const offset      = (currentPage - 1) * PAGE_SIZE;

  const conditions = [];
  const params     = [];
  let   idx        = 1;

  if (model)       { conditions.push(`mr.model = $${idx++}`);       params.push(model); }
  if (prompt_type) { conditions.push(`mr.prompt_type = $${idx++}`); params.push(prompt_type); }
  if (correct === 'true')  conditions.push('mr.is_correct = true');
  if (correct === 'false') conditions.push('mr.is_correct = false');

  const where = conditions.length ? 'WHERE ' + conditions.join(' AND ') : '';

  try {
    const [rowsR, countR, modelsR] = await Promise.all([
      pool.query(`
        SELECT mr.id, mr.question_id, mr.model, mr.prompt_type,
               mr.predicted, mr.is_correct, mr.created_at,
               LEFT(q.input, 120) AS input_preview
        FROM model_responses mr
        JOIN questions q ON q.question_id = mr.question_id
        ${where}
        ORDER BY mr.id DESC
        LIMIT $${idx} OFFSET $${idx + 1}
      `, [...params, PAGE_SIZE, offset]),
      pool.query(
        `SELECT COUNT(*) FROM model_responses mr ${where}`,
        params
      ),
      pool.query('SELECT DISTINCT model FROM model_responses ORDER BY model'),
    ]);

    const total      = parseInt(countR.rows[0].count);
    const totalPages = Math.ceil(total / PAGE_SIZE);

    res.render('responses', {
      currentPage: 'responses',
      title: 'Sorgular',
      rows:   rowsR.rows,
      models: modelsR.rows.map(r => r.model),
      filters: { model, prompt_type, correct },
      pagination: {
        current:      currentPage,
        total:        totalPages,
        hasPrev:      currentPage > 1,
        hasNext:      currentPage < totalPages,
        prev:         currentPage - 1,
        next:         currentPage + 1,
        from:         total ? offset + 1 : 0,
        to:           Math.min(offset + PAGE_SIZE, total),
        totalRecords: total,
      },
    });
  } catch (err) {
    console.error(err);
    res.status(500).send('<pre>DB Hatası: ' + err.message + '</pre>');
  }
});

// ── Detay ────────────────────────────────────────────────────────────────────
router.get('/:id', async (req, res) => {
  try {
    const result = await pool.query(`
      SELECT mr.*,
             q.input, q.input_ner, q.input_nerw2v,
             q.choice_a, q.choice_b, q.choice_c, q.choice_d, q.choice_e,
             q.correct_letter, q.correct_answer
      FROM model_responses mr
      JOIN questions q ON q.question_id = mr.question_id
      WHERE mr.id = $1
    `, [req.params.id]);

    if (!result.rows.length) return res.status(404).send('Kayıt bulunamadı.');

    const row = result.rows[0];

    const inputVariant =
      row.prompt_type === 'ner'    ? (row.input_ner    || row.input) :
      row.prompt_type === 'nerw2v' ? (row.input_nerw2v || row.input) :
      row.input;

    const choices = ['A', 'B', 'C', 'D', 'E'].map((letter, i) => ({
      letter,
      text:        row[`choice_${letter.toLowerCase()}`],
      isCorrect:   row.correct_letter === letter,
      isPredicted: row.predicted       === letter,
    }));

    res.render('response-detail', {
      currentPage: 'responses',
      title: `Sorgu #${row.id}`,
      row,
      inputVariant,
      choices,
    });
  } catch (err) {
    console.error(err);
    res.status(500).send('<pre>DB Hatası: ' + err.message + '</pre>');
  }
});

module.exports = router;
