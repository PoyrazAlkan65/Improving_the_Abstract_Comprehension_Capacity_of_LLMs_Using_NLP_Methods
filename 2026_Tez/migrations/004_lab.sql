-- 004_lab.sql — Experiment Lab (Tez V2) için YALNIZCA EKLEME yapan migration.
-- questions / model_responses tablolarına dokunmaz; mevcut 12.600 sonuç aynen kalır.
-- Uygulamadan önce yedek:  docker exec tez_postgres pg_dump -U postgres -Fc tez_db > ~/backups/tez/tez_db_ONCESI_LAB_<ts>.dump
-- Uygulama:                docker exec -i tez_postgres psql -U postgres -d tez_db -v ON_ERROR_STOP=1 < 004_lab.sql
-- Geri alma (yalnızca lab_* tabloları): DROP TABLE lab_results, lab_prompts, lab_samples, lab_decisions,
--   lab_reports, lab_experiments, lab_model_prices, lab_models, lab_enrichments, lab_methods CASCADE;

BEGIN;

-- NLP yöntem kayıt defteri (D04..D10, D07-rb, C01, B00)
CREATE TABLE IF NOT EXISTS lab_methods (
    method_id      TEXT NOT NULL,
    version        TEXT NOT NULL,
    name           TEXT NOT NULL,
    description    TEXT,
    is_control     BOOLEAN NOT NULL DEFAULT FALSE,
    config         JSONB,
    registered_at  TIMESTAMPTZ DEFAULT NOW(),
    PRIMARY KEY (method_id, version)
);

-- NLP çıktı önbelleği / artefaktları (hash anahtarlı, deterministik)
CREATE TABLE IF NOT EXISTS lab_enrichments (
    cache_key         TEXT PRIMARY KEY,           -- sha256(method, version, config, nlp_model, text)
    method_id         TEXT NOT NULL,
    method_version    TEXT NOT NULL,
    config_hash       TEXT NOT NULL,
    nlp_model         TEXT NOT NULL,
    text_hash         TEXT NOT NULL,
    question_id       INTEGER REFERENCES questions(question_id),
    field             TEXT,                       -- question | choice_a .. choice_e
    output            JSONB NOT NULL,             -- PromptEnrichmentMethod.enrich() çıktısı
    annotation_count  INTEGER,
    processing_ms     REAL,
    created_at        TIMESTAMPTZ DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS ix_lab_enrich_q ON lab_enrichments (question_id, method_id);

-- Model kayıt defteri + fiyat anlık görüntüleri (gateway /v1/models)
CREATE TABLE IF NOT EXISTS lab_models (
    model_id      TEXT PRIMARY KEY,
    provider      TEXT,
    role          TEXT,                           -- pilot | alternative | strong | local
    tags          JSONB,
    available     BOOLEAN,
    first_seen    TIMESTAMPTZ DEFAULT NOW(),
    last_checked  TIMESTAMPTZ
);
CREATE TABLE IF NOT EXISTS lab_model_prices (
    id                  SERIAL PRIMARY KEY,
    model_id            TEXT NOT NULL,
    input_per_m         NUMERIC,                  -- USD / 1M token
    output_per_m        NUMERIC,
    cache_read_per_m    NUMERIC,
    raw                 JSONB,
    fetched_at          TIMESTAMPTZ DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS ix_lab_prices_model ON lab_model_prices (model_id, fetched_at DESC);

-- Deneyler (faz başına bir veya daha fazla)
CREATE TABLE IF NOT EXISTS lab_experiments (
    experiment_id     TEXT PRIMARY KEY,
    phase             TEXT NOT NULL,              -- 0 | 1 | 2 | 3 | 3B | 4
    parent_id         TEXT REFERENCES lab_experiments(experiment_id),
    manifest_id       TEXT,
    status            TEXT NOT NULL DEFAULT 'planned',  -- planned|running|paused|completed|stopped_budget|failed
    dry_run           BOOLEAN NOT NULL DEFAULT TRUE,
    config            JSONB NOT NULL,             -- modeller, yöntemler, hedef, generation, bütçe
    estimate          JSONB,                      -- çağrı/token/maliyet tahmini
    budget_usd        NUMERIC,
    git_sha           TEXT,
    template_version  TEXT,
    notes             TEXT,
    created_at        TIMESTAMPTZ DEFAULT NOW(),
    started_at        TIMESTAMPTZ,
    finished_at       TIMESTAMPTZ
);

-- Değiştirilemez örneklem manifestleri
CREATE TABLE IF NOT EXISTS lab_samples (
    manifest_id   TEXT NOT NULL,
    phase         TEXT NOT NULL,
    dataset       TEXT NOT NULL,
    question_id   INTEGER NOT NULL REFERENCES questions(question_id),
    position      INTEGER NOT NULL,
    stratum       TEXT,                           -- easy | medium | hard | fill
    difficulty    REAL,
    seed          INTEGER,
    info          JSONB,
    created_at    TIMESTAMPTZ DEFAULT NOW(),
    PRIMARY KEY (manifest_id, question_id)
);

CREATE OR REPLACE FUNCTION lab_forbid_modify() RETURNS trigger AS $$
BEGIN
    RAISE EXCEPTION 'lab_samples değiştirilemez (immutable manifest): %', TG_OP;
END;
$$ LANGUAGE plpgsql;

DROP TRIGGER IF EXISTS trg_lab_samples_immutable ON lab_samples;
CREATE TRIGGER trg_lab_samples_immutable
    BEFORE UPDATE OR DELETE ON lab_samples
    FOR EACH ROW EXECUTE FUNCTION lab_forbid_modify();

-- Gönderilen prompt metinleri (hash ile tekil)
CREATE TABLE IF NOT EXISTS lab_prompts (
    prompt_hash       TEXT PRIMARY KEY,
    template_version  TEXT NOT NULL,
    method_id         TEXT NOT NULL,
    target            TEXT NOT NULL,
    question_id       INTEGER REFERENCES questions(question_id),
    text              TEXT NOT NULL,
    created_at        TIMESTAMPTZ DEFAULT NOW()
);

-- Hedef LLM sonuçları. request_key deneyden bağımsızdır → fazlar arası yeniden kullanım.
CREATE TABLE IF NOT EXISTS lab_results (
    id                   SERIAL PRIMARY KEY,
    request_key          TEXT NOT NULL UNIQUE,    -- sha256(question, model, method, target, prompt_hash, gen_config_hash, repeat_id)
    experiment_id        TEXT REFERENCES lab_experiments(experiment_id),
    question_id          INTEGER NOT NULL REFERENCES questions(question_id),
    dataset              TEXT NOT NULL,
    model                TEXT NOT NULL,
    method_id            TEXT NOT NULL,
    method_version       TEXT NOT NULL,
    target               TEXT NOT NULL,           -- question_only | choices_only | question_and_choices
    repeat_id            INTEGER NOT NULL DEFAULT 0,
    prompt_hash          TEXT NOT NULL REFERENCES lab_prompts(prompt_hash),
    gen_config_hash      TEXT NOT NULL,
    gen_config           JSONB,
    predicted            CHAR(1),
    correct_letter       CHAR(1),
    is_correct           BOOLEAN,
    error_kind           TEXT NOT NULL,           -- ok | parse_error | refusal | api_error | length
    error                TEXT DEFAULT '',
    response             TEXT,
    finish_reason        TEXT,
    input_tokens         INTEGER,
    output_tokens        INTEGER,
    reasoning_tokens     INTEGER,
    cached_input_tokens  INTEGER,
    cost_usd             NUMERIC,
    cost_source          TEXT,                    -- provider | estimated
    provider             TEXT,
    model_version        TEXT,
    latency_ms           INTEGER,
    created_at           TIMESTAMPTZ DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS ix_lab_results_cmp ON lab_results (question_id, model, method_id, target);
CREATE INDEX IF NOT EXISTS ix_lab_results_exp ON lab_results (experiment_id);

-- Faz geçiş kararları / kullanıcı onayları
CREATE TABLE IF NOT EXISTS lab_decisions (
    id            SERIAL PRIMARY KEY,
    from_phase    TEXT NOT NULL,
    to_phase      TEXT NOT NULL,
    methods       JSONB NOT NULL,
    models        JSONB,
    rules         JSONB,                          -- otomatik öneri kuralları + gerekçe
    approved_by   TEXT,
    approved_at   TIMESTAMPTZ,
    note          TEXT,
    created_at    TIMESTAMPTZ DEFAULT NOW()
);

-- Raporlar (Faz 0 validasyon, faz özetleri, metrik anlık görüntüleri) — panel bunları okur
CREATE TABLE IF NOT EXISTS lab_reports (
    id             SERIAL PRIMARY KEY,
    report_type    TEXT NOT NULL,                 -- phase0_validation | phase_report | dry_run
    phase          TEXT,
    experiment_id  TEXT,
    payload        JSONB NOT NULL,
    created_at     TIMESTAMPTZ DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS ix_lab_reports_type ON lab_reports (report_type, created_at DESC);

COMMIT;
