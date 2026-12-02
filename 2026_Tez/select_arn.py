"""
ARN (Analogical Reasoning on Narratives) veri setinden rastgele 100 soru seçer
ve arn_selected_100.json dosyasına yazar.

Görev: Bir sorgu anlatısı ve iki aday anlatı verilir; adaylardan biri sorgu ile
aynı atasözünü/dersi taşır (analog), diğeri çeldiricidir. Atasözü (proverb)
modele gösterilmez, yalnızca meta veri olarak saklanır.

question_id = ARN_ID_OFFSET + ARN id  → BIG-bench soruları (1..100) ile çakışmaz.
"""
import csv
import json
import random
from pathlib import Path

ARN_CSV = Path(__file__).resolve().parent.parent / "ARN" / "Analogical Reasoning on Narratives (ARN) dataset.xlsx - Sheet1.csv"
OUTPUT_JSON = Path(__file__).resolve().parent / "arn_selected_100.json"
SAMPLE_SIZE = 100
SEED = 42
ARN_ID_OFFSET = 100000
DATASET = "arn"


def main() -> None:
    with open(ARN_CSV, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    print(f"Toplam ARN sorusu: {len(rows)}")

    random.seed(SEED)
    selected = sorted(random.sample(rows, SAMPLE_SIZE), key=lambda r: int(r["id"]))

    questions = []
    for r in selected:
        choices = [r["first_choice"].strip(), r["second_choice"].strip()]
        idx = int(r["correct_answer"]) - 1          # ARN: 1 veya 2
        questions.append({
            "id": ARN_ID_OFFSET + int(r["id"]),
            "source_id": r["id"],
            "input": r["query_narrative"].strip(),
            "choices": choices,
            "correct_letter": "AB"[idx],
            "correct_answer": choices[idx],
            "meta": {
                "proverb": r["proverb"].strip(),
                "analogy_level": r["analogy_level"],
                "distractor_similarity": r["distractor_similarity"],
            },
        })

    output = {
        "source": "ARN - Analogical Reasoning on Narratives",
        "dataset": DATASET,
        "total_questions": SAMPLE_SIZE,
        "seed": SEED,
        "id_offset": ARN_ID_OFFSET,
        "questions": questions,
    }
    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    from collections import Counter
    print(f"{SAMPLE_SIZE} soru '{OUTPUT_JSON.name}' dosyasına kaydedildi.")
    print("  analogy_level        :", dict(Counter(q["meta"]["analogy_level"] for q in questions)))
    print("  distractor_similarity:", dict(Counter(q["meta"]["distractor_similarity"] for q in questions)))
    print("  correct_letter       :", dict(Counter(q["correct_letter"] for q in questions)))


if __name__ == "__main__":
    main()
