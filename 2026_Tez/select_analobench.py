"""
AnaloBench T1 (sınıflandırma) Subset-S10 bölümünden rastgele 100 soru seçer ve
analobench_selected_100.json dosyasına yazar.

Görev: ~10 cümlelik bir sorgu hikâyesi ve 4 aday hikâye verilir; adaylardan
yalnızca biri sorguya analogdur (aynı özü/atasözünü taşır). Hikâyenin özü olan
tek cümle (Sentence, çoğunlukla bir atasözü) modele gösterilmez, meta olarak saklanır.

question_id = ANALOBENCH_ID_OFFSET + Index → BIG-bench, ARN (100000+) ve
MORABLES (200000+) ile çakışmaz.
"""
import csv
import json
import random
import re
from collections import Counter
from pathlib import Path

CSV_FILE = Path(__file__).resolve().parent.parent / "AnaloBench" / "AnaloBench-T1-Subset-S10.csv"
OUTPUT_JSON = Path(__file__).resolve().parent / "analobench_selected_100.json"
SAMPLE_SIZE = 100
SEED = 42
ANALOBENCH_ID_OFFSET = 300000
DATASET = "analobench"


def split_options(text: str) -> list:
    """'A. ...\\nB. ...\\nC. ...\\nD. ...' → 4 seçenek (seçenekler çok paragraflı olabilir)."""
    parts = re.split(r"(?:^|\n+)([A-D])\. ", text.strip())
    assert parts[0] == "" and parts[1::2] == list("ABCD"), parts[1::2]
    return [p.strip() for p in parts[2::2]]


def main() -> None:
    csv.field_size_limit(10 ** 9)
    with open(CSV_FILE, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    print(f"Toplam AnaloBench T1-Subset-S10 sorusu: {len(rows)}")

    random.seed(SEED)
    selected = sorted(random.sample(rows, SAMPLE_SIZE), key=lambda r: int(r["Index"]))

    questions = []
    for r in selected:
        choices = split_options(r["Options"])
        letter = r["Label"].strip()
        questions.append({
            "id": ANALOBENCH_ID_OFFSET + int(r["Index"]),
            "source_id": r["Index"],
            "input": r["Story"].strip(),
            "choices": choices,
            "correct_letter": letter,
            "correct_answer": choices["ABCD".index(letter)],
            "meta": {"gist": r["Sentence"].strip(), "split": "T1-Subset-S10"},
        })

    output = {
        "source": "AnaloBench T1 Subset S10",
        "dataset": DATASET,
        "total_questions": SAMPLE_SIZE,
        "seed": SEED,
        "id_offset": ANALOBENCH_ID_OFFSET,
        "questions": questions,
    }
    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"{SAMPLE_SIZE} soru '{OUTPUT_JSON.name}' dosyasına kaydedildi.")
    print("  correct_letter:", dict(sorted(Counter(q["correct_letter"] for q in questions).items())))


if __name__ == "__main__":
    main()
