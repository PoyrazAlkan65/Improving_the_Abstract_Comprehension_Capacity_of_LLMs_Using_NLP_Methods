-- 003: Seçenek zenginleştirme + aynı soruyu farklı çalıştırmalarda (run_tag) saklama
--
-- * questions.choices_ner / choices_nerw2v: seçeneklerin NER ve NER+W2V halleri (JSON dizi, A..E sırası)
-- * model_responses.enrich_target: neyin zenginleştirildiği ('question' = sorgu metni, 'choices' = seçenekler)
-- * model_responses.prompt_text: modele gönderilen prompt'un birebir metni (yeni çalıştırmalarda dolar)
-- * Tekillik artık (question_id, model, prompt_type, run_tag): yeni çalıştırma eskisinin üstüne yazmaz.
--
-- İdempotent ve eklemelidir; mevcut kayıtlar değişmez (enrich_target='question' olarak işaretlenir).

BEGIN;

ALTER TABLE questions
    ADD COLUMN IF NOT EXISTS choices_ner    JSONB,
    ADD COLUMN IF NOT EXISTS choices_nerw2v JSONB;

ALTER TABLE model_responses
    ADD COLUMN IF NOT EXISTS enrich_target TEXT NOT NULL DEFAULT 'question',
    ADD COLUMN IF NOT EXISTS prompt_text   TEXT;

UPDATE model_responses
   SET run_tag = CASE WHEN dataset = 'arn' THEN 'arn_v1_2026-12-02' ELSE 'v1_bigbench_2026-04' END
 WHERE run_tag IS NULL;

ALTER TABLE model_responses ALTER COLUMN run_tag SET NOT NULL;

ALTER TABLE model_responses
    DROP CONSTRAINT IF EXISTS model_responses_question_id_model_prompt_type_key;

DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_constraint WHERE conname = 'model_responses_q_model_prompt_run_key') THEN
        ALTER TABLE model_responses
            ADD CONSTRAINT model_responses_q_model_prompt_run_key
            UNIQUE (question_id, model, prompt_type, run_tag);
    END IF;
END $$;

COMMIT;
