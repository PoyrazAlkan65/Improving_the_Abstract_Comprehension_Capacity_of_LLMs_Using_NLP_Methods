import os
import psycopg2
from psycopg2.extras import execute_values
from dotenv import load_dotenv

load_dotenv()

PROMPT_TYPES = ("original", "ner", "nerw2v")


def get_conn():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", 5432)),
        dbname=os.getenv("DB_NAME", "tez_db"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", "postgres"),
    )


def seed_questions(questions_file: str = "abstract_understanding_100.json") -> None:
    """Soruları questions tablosuna yükler; NER/W2V sütunlarını augment ile doldurur."""
    import json
    from augment import ner_enrich, nerw2v_enrich

    with open(questions_file, encoding="utf-8") as f:
        data = json.load(f)

    with get_conn() as conn, conn.cursor() as cur:
        for i, q in enumerate(data["questions"], 1):
            choices = q["choices"]
            correct_letter = "ABCDE"[choices.index(q["correct_answer"])]

            # NER ve W2V zenginleştirme
            input_ner    = ner_enrich(q["input"])
            input_nerw2v = nerw2v_enrich(q["input"])

            cur.execute("""
                INSERT INTO questions
                    (question_id, input, input_ner, input_nerw2v,
                     choice_a, choice_b, choice_c, choice_d, choice_e,
                     correct_letter, correct_answer)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                ON CONFLICT (question_id) DO UPDATE SET
                    input_ner    = EXCLUDED.input_ner,
                    input_nerw2v = EXCLUDED.input_nerw2v
            """, (
                q["id"], q["input"], input_ner, input_nerw2v,
                choices[0], choices[1], choices[2], choices[3], choices[4],
                correct_letter, q["correct_answer"],
            ))

            if i % 10 == 0:
                print(f"  {i}/100 soru işlendi...")
        conn.commit()

    print("Tüm sorular NER ve NER+W2V ile zenginleştirildi.")


def seed_arn_questions(questions_file: str, run_tag: str) -> int:
    """
    select_arn.py çıktısını questions tablosuna yükler (dataset='arn').
    Yalnızca 2 seçenek olduğu için choice_c/d/e NULL kalır.
    Zaten yüklü sorular yeniden işlenmez. Eklenen soru sayısını döndürür.
    """
    import json

    with open(questions_file, encoding="utf-8") as f:
        data = json.load(f)
    dataset = data["dataset"]

    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("SELECT question_id FROM questions WHERE dataset = %s", (dataset,))
        existing = {r[0] for r in cur.fetchall()}
        todo = [q for q in data["questions"] if q["id"] not in existing]
        if not todo:
            print(f"{dataset}: {len(existing)} soru zaten DB'de, yükleme atlandı.")
            return 0

        from augment import ner_enrich, nerw2v_enrich
        for i, q in enumerate(todo, 1):
            cur.execute("""
                INSERT INTO questions
                    (question_id, input, input_ner, input_nerw2v,
                     choice_a, choice_b, correct_letter, correct_answer,
                     dataset, source_id, meta, run_tag, added_at)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,NOW())
                ON CONFLICT (question_id) DO NOTHING
            """, (
                q["id"], q["input"], ner_enrich(q["input"]), nerw2v_enrich(q["input"]),
                q["choices"][0], q["choices"][1], q["correct_letter"], q["correct_answer"],
                dataset, q["source_id"], json.dumps(q["meta"], ensure_ascii=False), run_tag,
            ))
            if i % 10 == 0:
                print(f"  {i}/{len(todo)} {dataset} sorusu işlendi...")
        conn.commit()

    print(f"{dataset}: {len(todo)} soru NER ve NER+W2V ile zenginleştirilip eklendi.")
    return len(todo)


def save_response(question_id: int, model: str, prompt_type: str,
                  predicted: str, is_correct: bool,
                  response: str, error: str = "",
                  dataset: str = "bigbench_abstract_narrative",
                  run_tag: str = None) -> None:
    assert prompt_type in PROMPT_TYPES, f"Geçersiz prompt_type: {prompt_type}"
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("""
            INSERT INTO model_responses
                (question_id, model, prompt_type, predicted, is_correct, response, error,
                 dataset, run_tag)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (question_id, model, prompt_type) DO UPDATE SET
                predicted  = EXCLUDED.predicted,
                is_correct = EXCLUDED.is_correct,
                response   = EXCLUDED.response,
                error      = EXCLUDED.error,
                dataset    = EXCLUDED.dataset,
                run_tag    = EXCLUDED.run_tag,
                created_at = NOW()
        """, (question_id, model, prompt_type, predicted, is_correct, response, error,
              dataset, run_tag))
        conn.commit()


def is_done(question_id: int, model: str, prompt_type: str) -> bool:
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute(
            "SELECT 1 FROM model_responses WHERE question_id=%s AND model=%s AND prompt_type=%s",
            (question_id, model, prompt_type)
        )
        return cur.fetchone() is not None


def accuracy_summary(dataset: str = "bigbench_abstract_narrative") -> None:
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("""
            SELECT prompt_type, model,
                   COUNT(*)                                               AS total,
                   SUM(CASE WHEN is_correct THEN 1 ELSE 0 END)           AS correct,
                   ROUND(100.0 * SUM(CASE WHEN is_correct THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct
            FROM model_responses
            WHERE dataset = %s
            GROUP BY prompt_type, model
            ORDER BY prompt_type, pct DESC
        """, (dataset,))
        rows = cur.fetchall()

    current_type = None
    for prompt_type, model, total, correct, pct in rows:
        if prompt_type != current_type:
            current_type = prompt_type
            print(f"\n[{prompt_type.upper()}]")
            print(f"  {'Model':<40} {'Dogru':>6} {'Toplam':>7} {'%':>6}")
            print("  " + "-" * 56)
        print(f"  {model:<40} {correct:>6} {total:>7} {pct:>5}%")


if __name__ == "__main__":
    seed_questions()
    accuracy_summary()
