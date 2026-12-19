-- 005_lab_questions.sql — Faz G3 bağımsız değerlendirme soruları için lab'a ait soru tablosu.
-- questions / model_responses tablolarına DOKUNMAZ (satır, sütun, kısıt). Mevcut 400 soru ve 12.600 cevap aynen kalır.
--
-- Kullanıcı kararı (2026-12-19): "Lab FK'larını gevşet". lab_* tablolarındaki questions(question_id) FK'ları
-- kaldırılır; yerine aynı denetimi (questions ∪ lab_questions) yapan tetikleyici konur. Bu, CLAUDE.md'deki
-- "yalnız ekleme yapan migration" kuralına kullanıcının onayladığı bilinçli istisnadır (yalnız lab_* kısıtları).
--
-- Yedek (alındı): ~/backups/tez/full_20261219_012150/tez_db_ONCESI_G3_D22_20261219_012150.dump
-- Uygulama: docker exec -i tez_postgres psql -U postgres -d tez_db -v ON_ERROR_STOP=1 < 005_lab_questions.sql
-- Geri alma (lab_questions'a bağlı lab satırı YOKSA):
--   DROP TRIGGER ... (4 tablo); ALTER TABLE <t> ADD CONSTRAINT <t>_question_id_fkey FOREIGN KEY (question_id)
--   REFERENCES questions(question_id); DROP TABLE lab_questions; DROP FUNCTION lab_check_question_id, lab_questions_guard;

BEGIN;

CREATE TABLE IF NOT EXISTS lab_questions (
    question_id     INTEGER PRIMARY KEY,
    dataset         TEXT NOT NULL,                -- arn | morables | analobench (prompt şablonu bununla seçilir)
    input           TEXT NOT NULL,
    choice_a        TEXT, choice_b TEXT, choice_c TEXT, choice_d TEXT, choice_e TEXT,
    correct_letter  CHARACTER(1) NOT NULL,
    correct_answer  TEXT,
    source_id       TEXT,
    meta            JSONB,
    holdout_set     TEXT NOT NULL,                -- 'G3'
    source_file     TEXT,
    selection       JSONB,                        -- seçim betiği, seed, kota
    added_at        TIMESTAMPTZ DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS ix_lab_questions_holdout ON lab_questions (holdout_set, dataset);

-- lab_questions: questions ile kimlik çakışmasın; eklendikten sonra değiştirilemez / silinemez
CREATE OR REPLACE FUNCTION lab_questions_guard() RETURNS trigger AS $$
BEGIN
    IF TG_OP = 'INSERT' THEN
        IF EXISTS (SELECT 1 FROM questions WHERE question_id = NEW.question_id) THEN
            RAISE EXCEPTION 'lab_questions: question_id % questions tablosunda zaten var', NEW.question_id;
        END IF;
        RETURN NEW;
    END IF;
    RAISE EXCEPTION 'lab_questions değiştirilemez (%): yeni soru = yeni question_id', TG_OP;
END $$ LANGUAGE plpgsql;
DROP TRIGGER IF EXISTS trg_lab_questions_guard ON lab_questions;
CREATE TRIGGER trg_lab_questions_guard BEFORE INSERT OR UPDATE OR DELETE ON lab_questions
    FOR EACH ROW EXECUTE FUNCTION lab_questions_guard();

-- FK yerine: question_id questions ∪ lab_questions içinde olmalı
CREATE OR REPLACE FUNCTION lab_check_question_id() RETURNS trigger AS $$
BEGIN
    IF NEW.question_id IS NULL THEN
        RETURN NEW;
    END IF;
    IF EXISTS (SELECT 1 FROM questions WHERE question_id = NEW.question_id)
       OR EXISTS (SELECT 1 FROM lab_questions WHERE question_id = NEW.question_id) THEN
        RETURN NEW;
    END IF;
    RAISE EXCEPTION '%.question_id % ne questions ne lab_questions içinde', TG_TABLE_NAME, NEW.question_id;
END $$ LANGUAGE plpgsql;

ALTER TABLE lab_samples     DROP CONSTRAINT IF EXISTS lab_samples_question_id_fkey;
ALTER TABLE lab_results     DROP CONSTRAINT IF EXISTS lab_results_question_id_fkey;
ALTER TABLE lab_prompts     DROP CONSTRAINT IF EXISTS lab_prompts_question_id_fkey;
ALTER TABLE lab_enrichments DROP CONSTRAINT IF EXISTS lab_enrichments_question_id_fkey;

DROP TRIGGER IF EXISTS trg_lab_samples_qid ON lab_samples;
CREATE TRIGGER trg_lab_samples_qid BEFORE INSERT OR UPDATE OF question_id ON lab_samples
    FOR EACH ROW EXECUTE FUNCTION lab_check_question_id();
DROP TRIGGER IF EXISTS trg_lab_results_qid ON lab_results;
CREATE TRIGGER trg_lab_results_qid BEFORE INSERT OR UPDATE OF question_id ON lab_results
    FOR EACH ROW EXECUTE FUNCTION lab_check_question_id();
DROP TRIGGER IF EXISTS trg_lab_prompts_qid ON lab_prompts;
CREATE TRIGGER trg_lab_prompts_qid BEFORE INSERT OR UPDATE OF question_id ON lab_prompts
    FOR EACH ROW EXECUTE FUNCTION lab_check_question_id();
DROP TRIGGER IF EXISTS trg_lab_enrichments_qid ON lab_enrichments;
CREATE TRIGGER trg_lab_enrichments_qid BEFORE INSERT OR UPDATE OF question_id ON lab_enrichments
    FOR EACH ROW EXECUTE FUNCTION lab_check_question_id();

-- questions'tan soru silinmesi zaten yasak (CLAUDE.md); FK'nın ON DELETE koruması bu yüzden gerekmiyor.

COMMIT;
