CREATE TABLE IF NOT EXISTS questions (
    question_id   INTEGER PRIMARY KEY,
    input         TEXT NOT NULL,
    input_ner     TEXT,
    input_nerw2v  TEXT,
    choice_a      TEXT,
    choice_b      TEXT,
    choice_c      TEXT,
    choice_d      TEXT,
    choice_e      TEXT,
    correct_letter CHAR(1),
    correct_answer TEXT
);

CREATE TABLE IF NOT EXISTS model_responses (
    id           SERIAL PRIMARY KEY,
    question_id  INTEGER NOT NULL REFERENCES questions(question_id),
    model        TEXT NOT NULL,
    prompt_type  TEXT NOT NULL,
    predicted    CHAR(1),
    is_correct   BOOLEAN,
    response     TEXT,
    error        TEXT DEFAULT '',
    created_at   TIMESTAMPTZ DEFAULT NOW(),
    UNIQUE (question_id, model, prompt_type)
);
