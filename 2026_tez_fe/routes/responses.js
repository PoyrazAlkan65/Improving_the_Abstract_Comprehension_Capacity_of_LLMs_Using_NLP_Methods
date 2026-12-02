const express  = require('express');
const router   = express.Router();
const ExcelJS  = require('exceljs');
const pool     = require('../db/pool');
const datasets = require('../lib/datasets');
const rq       = require('../lib/responseQuery');

const PAGE_SIZE = 50;

// question_id → görünen etiket (app.js questionLabel ile aynı kural)
const qLabel = (id, ds) =>
  ds === 'arn'        ? `ARN-${String(id - 100000).padStart(4, '0')}` :
  ds === 'morables'   ? `MOR-${String(id - 200000).padStart(4, '0')}` :
  ds === 'analobench' ? `ANB-${String(id - 300000).padStart(4, '0')}` : `Q${id}`;

// ── Liste (gruplu / tekil) ───────────────────────────────────────────────────
router.get('/', async (req, res) => {
  const currentPage = Math.max(1, parseInt(req.query.page) || 1);
  const offset      = (currentPage - 1) * PAGE_SIZE;

  try {
    const list = await datasets.listDatasets();
    const f    = rq.readFilters(req.query, list);
    const dsEntry  = list.find(d => d.key === f.dataset);
    const dsParams = f.dataset !== datasets.ALL ? [f.dataset] : [];

    let rows, total;
    if (f.view === 'grouped') {
      const params = [];
      const sql = rq.groupedSql(f, params);
      const [rowsR, countR] = await Promise.all([
        pool.query(`
          SELECT g.*, LEFT(q.input, 110) AS input_preview
            FROM (${sql}) g JOIN questions q ON q.question_id = g.question_id
           ORDER BY g.dataset, g.question_id, g.model, g.run_tag
           LIMIT $${params.length + 1} OFFSET $${params.length + 2}`, [...params, PAGE_SIZE, offset]),
        pool.query(`SELECT COUNT(*) FROM (${sql}) x`, params),
      ]);
      rows  = rowsR.rows.map(r => ({
        ...r,
        cells: ['original', 'ner', 'nerw2v'].map(p => ({
          prompt: p, id: r[`${p}_id`], pred: r[`${p}_pred`], ok: r[`${p}_ok`],
        })),
      }));
      total = parseInt(countR.rows[0].count);
    } else {
      const params = [];
      const where  = rq.listWhere(f, params);
      const [rowsR, countR] = await Promise.all([
        pool.query(`
          SELECT mr.id, mr.question_id, mr.model, mr.prompt_type, mr.dataset, mr.run_tag,
                 mr.predicted, mr.is_correct, mr.created_at,
                 LEFT(q.input, 120) AS input_preview
            FROM model_responses mr
            JOIN questions q ON q.question_id = mr.question_id
            ${where}
           ORDER BY mr.id DESC
           LIMIT $${params.length + 1} OFFSET $${params.length + 2}`, [...params, PAGE_SIZE, offset]),
        pool.query(`SELECT COUNT(*) FROM model_responses mr ${where}`, params),
      ]);
      rows  = rowsR.rows;
      total = parseInt(countR.rows[0].count);
    }

    const modelsR = await pool.query(
      `SELECT DISTINCT model FROM model_responses ${dsParams.length ? 'WHERE dataset = $1' : ''} ORDER BY model`,
      dsParams);

    // Aynı filtrelerle sayfa/Excel bağlantıları için sorgu dizesi
    const qs = new URLSearchParams(Object.entries({
      view: f.view, dataset: f.dataset, run: f.run, model: f.model,
      prompt_type: f.prompt_type, correct: f.correct, outcome: f.outcome,
    }).filter(([, v]) => v)).toString();

    const totalPages = Math.ceil(total / PAGE_SIZE);
    res.render('responses', {
      currentPage: 'responses',
      title: 'Sorgular',
      rows,
      grouped: f.view === 'grouped',
      models: modelsR.rows.map(r => r.model),
      datasets: list,
      runs:     dsEntry ? dsEntry.runs : [],
      filters: f,
      qs,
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

// ── Excel dışa aktarım ───────────────────────────────────────────────────────
// /responses/export.xlsx?scope=all            → tüm veri
// /responses/export.xlsx?<sayfa filtreleri>   → filtreli
// Sayfalar: "Gruplu" (3 hal yan yana), "Tüm cevaplar" (cevap + gönderilen prompt), "Sorular"
const XL_MAX = 32000; // Excel hücre sınırı 32767 karakter
const clip = v => (typeof v === 'string' && v.length > XL_MAX ? v.slice(0, XL_MAX) + ' …[kısaltıldı]' : v);

router.get('/export.xlsx', async (req, res) => {
  try {
    const list = await datasets.listDatasets();
    const all  = req.query.scope === 'all';
    const f    = all ? rq.readFilters({ view: req.query.view }, list) : rq.readFilters(req.query, list);

    // Gruplu sayfa: gruplu görünüm filtreleri (outcome dahil)
    const gParams = [];
    const gSql = rq.groupedSql(f, gParams);
    const groupedR = await pool.query(`${gSql} ORDER BY dataset, question_id, model, run_tag`, gParams);

    // Tüm cevaplar: liste görünümündeyse liste filtreleri; gruplu görünümde
    // gruplu sayfadaki gruplara ait cevaplar
    let ansSql, ansParams = [];
    if (f.view === 'list') {
      const where = rq.listWhere(f, ansParams);
      ansSql = `SELECT mr.* FROM model_responses mr ${where}`;
    } else {
      const sql = rq.groupedSql(f, ansParams);
      ansSql = `SELECT mr.* FROM model_responses mr
                  JOIN (${sql}) g USING (dataset, run_tag, question_id, model)`;
    }
    const answersR = await pool.query(`
      SELECT a.id, a.dataset, a.run_tag, a.enrich_target, a.question_id, q.source_id, a.model,
             a.prompt_type, a.predicted, q.correct_letter, a.is_correct, a.created_at,
             a.response, a.error, a.prompt_text
        FROM (${ansSql}) a JOIN questions q ON q.question_id = a.question_id
       ORDER BY a.dataset, a.question_id, a.model, a.run_tag, a.prompt_type`, ansParams);

    const qIds = [...new Set(answersR.rows.map(r => r.question_id))];
    const questionsR = await pool.query(`
      SELECT question_id, dataset, source_id, input, input_ner, input_nerw2v,
             choice_a, choice_b, choice_c, choice_d, choice_e, correct_letter, correct_answer,
             choices_ner, choices_nerw2v, meta
        FROM questions WHERE question_id = ANY($1) ORDER BY dataset, question_id`, [qIds]);

    const stamp = new Date().toISOString().slice(0, 10);
    const name  = all ? `tez_tum_veri_${stamp}.xlsx`
                      : `tez_sorgular_${f.dataset}${f.run !== datasets.ALL ? '_' + f.run : ''}_${stamp}.xlsx`;
    res.setHeader('Content-Type', 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet');
    res.setHeader('Content-Disposition', `attachment; filename="${name}"`);

    const wb = new ExcelJS.stream.xlsx.WorkbookWriter({ stream: res, useStyles: true });
    wb.creator = 'Tez Panel';
    const header = ws => { ws.getRow(1).font = { bold: true }; ws.getRow(1).commit(); };
    const yn = v => (v == null ? '' : v ? 'Doğru' : 'Yanlış');

    // 1) Gruplu
    const g = wb.addWorksheet('Gruplu', { views: [{ state: 'frozen', ySplit: 1 }] });
    g.columns = [
      { header: 'Veri seti', key: 'dataset', width: 26 }, { header: 'Çalıştırma', key: 'run_tag', width: 32 },
      { header: 'Zenginleştirilen', key: 'enrich', width: 14 }, { header: 'Soru', key: 'label', width: 11 },
      { header: 'question_id', key: 'question_id', width: 11 }, { header: 'Model', key: 'model', width: 28 },
      { header: 'Doğru harf', key: 'correct', width: 10 },
      { header: 'original tahmin', key: 'o_pred', width: 9 }, { header: 'original sonuç', key: 'o_ok', width: 9 },
      { header: 'ner tahmin', key: 'n_pred', width: 9 },      { header: 'ner sonuç', key: 'n_ok', width: 9 },
      { header: 'nerw2v tahmin', key: 'w_pred', width: 9 },   { header: 'nerw2v sonuç', key: 'w_ok', width: 9 },
      { header: 'Doğru sayısı (3 hal)', key: 'n_ok_total', width: 12 },
    ];
    header(g);
    for (const r of groupedR.rows) {
      g.addRow({
        dataset: r.dataset, run_tag: r.run_tag,
        enrich: r.enrich_target === 'choices' ? 'seçenekler' : 'soru',
        label: qLabel(r.question_id, r.dataset), question_id: r.question_id, model: r.model,
        correct: (r.correct_letter || '').trim(),
        o_pred: r.original_pred, o_ok: yn(r.original_ok),
        n_pred: r.ner_pred,      n_ok: yn(r.ner_ok),
        w_pred: r.nerw2v_pred,   w_ok: yn(r.nerw2v_ok),
        n_ok_total: `${r.n_ok}/${r.n_total}`,
      }).commit();
    }
    g.autoFilter = 'A1:N1';
    await g.commit();

    // 2) Tüm cevaplar
    const a = wb.addWorksheet('Tüm cevaplar', { views: [{ state: 'frozen', ySplit: 1 }] });
    a.columns = [
      { header: 'id', key: 'id', width: 8 }, { header: 'Veri seti', key: 'dataset', width: 26 },
      { header: 'Çalıştırma', key: 'run_tag', width: 32 }, { header: 'Zenginleştirilen', key: 'enrich', width: 14 },
      { header: 'Soru', key: 'label', width: 11 }, { header: 'question_id', key: 'question_id', width: 11 },
      { header: 'Kaynak id', key: 'source_id', width: 18 }, { header: 'Model', key: 'model', width: 28 },
      { header: 'Prompt türü', key: 'prompt_type', width: 10 }, { header: 'Tahmin', key: 'predicted', width: 8 },
      { header: 'Doğru harf', key: 'correct', width: 9 }, { header: 'Sonuç', key: 'result', width: 9 },
      { header: 'Tarih', key: 'created_at', width: 20 }, { header: 'Model cevabı', key: 'response', width: 80 },
      { header: 'Hata', key: 'error', width: 20 }, { header: 'Gönderilen prompt', key: 'prompt_text', width: 80 },
    ];
    header(a);
    for (const r of answersR.rows) {
      a.addRow({
        id: r.id, dataset: r.dataset, run_tag: r.run_tag,
        enrich: r.enrich_target === 'choices' ? 'seçenekler' : 'soru',
        label: qLabel(r.question_id, r.dataset), question_id: r.question_id, source_id: r.source_id,
        model: r.model, prompt_type: r.prompt_type, predicted: r.predicted,
        correct: (r.correct_letter || '').trim(), result: yn(r.is_correct), created_at: r.created_at,
        response: clip(r.response), error: clip(r.error), prompt_text: clip(r.prompt_text),
      }).commit();
    }
    a.autoFilter = 'A1:P1';
    await a.commit();

    // 3) Sorular (metinler, seçenekler, zenginleştirilmiş halleri, meta)
    const s = wb.addWorksheet('Sorular', { views: [{ state: 'frozen', ySplit: 1 }] });
    s.columns = [
      { header: 'Soru', key: 'label', width: 11 }, { header: 'question_id', key: 'question_id', width: 11 },
      { header: 'Veri seti', key: 'dataset', width: 26 }, { header: 'Kaynak id', key: 'source_id', width: 18 },
      { header: 'Soru metni', key: 'input', width: 80 },
      { header: 'A', key: 'a', width: 40 }, { header: 'B', key: 'b', width: 40 }, { header: 'C', key: 'c', width: 40 },
      { header: 'D', key: 'd', width: 40 }, { header: 'E', key: 'e', width: 40 },
      { header: 'Doğru harf', key: 'correct', width: 9 }, { header: 'Doğru cevap', key: 'answer', width: 40 },
      { header: 'Soru (ner)', key: 'input_ner', width: 60 }, { header: 'Soru (nerw2v)', key: 'input_nerw2v', width: 60 },
      { header: 'Seçenekler (ner)', key: 'ch_ner', width: 60 }, { header: 'Seçenekler (nerw2v)', key: 'ch_w2v', width: 60 },
      { header: 'Meta', key: 'meta', width: 50 },
    ];
    header(s);
    const join = v => (Array.isArray(v) ? v.map((x, i) => `${'ABCDE'[i]}) ${x}`).join('\n') : '');
    for (const r of questionsR.rows) {
      s.addRow({
        label: qLabel(r.question_id, r.dataset), question_id: r.question_id, dataset: r.dataset,
        source_id: r.source_id, input: clip(r.input),
        a: clip(r.choice_a), b: clip(r.choice_b), c: clip(r.choice_c), d: clip(r.choice_d), e: clip(r.choice_e),
        correct: (r.correct_letter || '').trim(), answer: clip(r.correct_answer),
        input_ner: clip(r.input_ner), input_nerw2v: clip(r.input_nerw2v),
        ch_ner: clip(join(r.choices_ner)), ch_w2v: clip(join(r.choices_nerw2v)),
        meta: r.meta ? JSON.stringify(r.meta) : '',
      }).commit();
    }
    s.autoFilter = 'A1:Q1';
    await s.commit();

    await wb.commit();
  } catch (err) {
    console.error(err);
    if (!res.headersSent) res.status(500).send('<pre>Excel hatası: ' + err.message + '</pre>');
    else res.end();
  }
});

// ── Detay ────────────────────────────────────────────────────────────────────
router.get('/:id', async (req, res) => {
  try {
    const result = await pool.query(`
      SELECT mr.*,
             q.input, q.input_ner, q.input_nerw2v,
             q.choice_a, q.choice_b, q.choice_c, q.choice_d, q.choice_e,
             q.correct_letter, q.correct_answer, q.source_id, q.meta,
             q.choices_ner, q.choices_nerw2v
      FROM model_responses mr
      JOIN questions q ON q.question_id = mr.question_id
      WHERE mr.id = $1
    `, [req.params.id]);

    if (!result.rows.length) return res.status(404).send('Kayıt bulunamadı.');

    const row = result.rows[0];

    // Bu çalıştırmada neyin zenginleştirildiğine göre modele giden metinler
    const choicesEnriched = row.enrich_target === 'choices';
    const inputVariant = choicesEnriched ? row.input :
      row.prompt_type === 'ner'    ? (row.input_ner    || row.input) :
      row.prompt_type === 'nerw2v' ? (row.input_nerw2v || row.input) :
      row.input;
    const enrichedChoices = !choicesEnriched ? null :
      row.prompt_type === 'ner'    ? row.choices_ner :
      row.prompt_type === 'nerw2v' ? row.choices_nerw2v : null;

    // Boş seçenekler (ARN'de yalnızca A/B var) gösterilmez
    const choices = ['A', 'B', 'C', 'D', 'E']
      .map((letter, i) => ({
        letter,
        text:        (enrichedChoices && enrichedChoices[i]) || row[`choice_${letter.toLowerCase()}`],
        isCorrect:   (row.correct_letter || '').trim() === letter,
        isPredicted: row.predicted === letter,
        cls:         row.meta && row.meta.choice_classes ? row.meta.choice_classes[i] : null,
      }))
      .filter(c => c.text);

    res.render('response-detail', {
      currentPage: 'responses',
      title: `Sorgu #${row.id}`,
      row,
      inputVariant,
      choices,
      datasetLabel: datasets.label(row.dataset),
      runLabel:     datasets.runLabel(row.run_tag),
      enrichLabel:  row.prompt_type === 'original' ? 'yok (original)' :
                    choicesEnriched ? 'seçenekler' : 'soru / sorgu metni',
      meta: row.meta || null,
    });
  } catch (err) {
    console.error(err);
    res.status(500).send('<pre>DB Hatası: ' + err.message + '</pre>');
  }
});

module.exports = router;
