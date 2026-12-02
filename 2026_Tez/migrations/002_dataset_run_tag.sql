-- 002: Çoklu veri seti desteği + yeni kayıtları ayırt etmek için etiketler.
-- Yalnızca ekleme yapar; mevcut satırlar silinmez/değişmez, sadece etiketlenir.
-- Tekrar çalıştırılabilir (idempotent).
BEGIN;

-- ── questions ───────────────────────────────────────────────────────────────
ALTER TABLE questions ADD COLUMN IF NOT EXISTS dataset   TEXT;
ALTER TABLE questions ADD COLUMN IF NOT EXISTS source_id TEXT;        -- veri setindeki orijinal id
ALTER TABLE questions ADD COLUMN IF NOT EXISTS meta      JSONB;       -- veri setine özgü alanlar
ALTER TABLE questions ADD COLUMN IF NOT EXISTS run_tag   TEXT;        -- hangi çalışmada eklendi
ALTER TABLE questions ADD COLUMN IF NOT EXISTS added_at  TIMESTAMPTZ; -- eklenme zamanı (eski satırlarda NULL)

UPDATE questions
   SET dataset = 'bigbench_abstract_narrative',
       run_tag = 'v1_bigbench_2026-04'
 WHERE dataset IS NULL;

ALTER TABLE questions ALTER COLUMN dataset  SET DEFAULT 'bigbench_abstract_narrative';
ALTER TABLE questions ALTER COLUMN dataset  SET NOT NULL;
ALTER TABLE questions ALTER COLUMN added_at SET DEFAULT NOW();

-- ── model_responses ─────────────────────────────────────────────────────────
ALTER TABLE model_responses ADD COLUMN IF NOT EXISTS dataset TEXT;
ALTER TABLE model_responses ADD COLUMN IF NOT EXISTS run_tag TEXT;

UPDATE model_responses
   SET dataset = 'bigbench_abstract_narrative',
       run_tag = 'v1_bigbench_2026-04'
 WHERE dataset IS NULL;

ALTER TABLE model_responses ALTER COLUMN dataset SET DEFAULT 'bigbench_abstract_narrative';
ALTER TABLE model_responses ALTER COLUMN dataset SET NOT NULL;

CREATE INDEX IF NOT EXISTS ix_questions_dataset       ON questions (dataset);
CREATE INDEX IF NOT EXISTS ix_model_responses_dataset ON model_responses (dataset, run_tag);

COMMIT;
