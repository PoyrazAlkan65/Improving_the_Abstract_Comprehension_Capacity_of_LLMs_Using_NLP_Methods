"""
MORABLES (Moral Fables) MCQA bölümünden rastgele 100 soru seçer ve
morables_selected_100.json dosyasına yazar.

Görev: Bir fabl/masal verilir; 5 seçenekten hangisinin hikâyenin dersi (moral)
olduğu sorulur. Doğru ders dışındaki 4 seçenek çeldiricidir ve her birinin
türü (class) veri setinde etiketlidir:
  ground_truth        → doğru ders
  similar_characters  → aynı tür karakterlerin geçtiği başka bir fablın dersi
  based_on_adjectives → hikâyedeki karakter sıfatlarından üretilmiş ders
  injected_adjectives → doğru derse sıfat eklenerek bozulmuş ders
  partial_story       → hikâyenin yalnızca bir kısmına uyan ders
Seçenek türleri ve hikâye başlığı modele gösterilmez, meta veri olarak saklanır.

Kaynak: MCQA/MCQAMorables_Shuffled.json (resmî karıştırılmış bölüm; doğru cevap
A–E arasında dengeli dağılır. Karıştırılmamış dosyada doğru cevap hep A'dır).

question_id = MORABLES_ID_OFFSET + kayıt sırası → BIG-bench (1..100) ve ARN (100000+) ile çakışmaz.
"""
import json
import random
from collections import Counter
from pathlib import Path

MCQA_JSON = Path(__file__).resolve().parent.parent / "morables" / "MCQA" / "MCQAMorables_Shuffled.json"
OUTPUT_JSON = Path(__file__).resolve().parent / "morables_selected_100.json"
SAMPLE_SIZE = 100
SEED = 42
MORABLES_ID_OFFSET = 200000
DATASET = "morables"


def collection_of(alias: str) -> str:
    """aesop_section_1_5 → aesop, gibbs_0_119 → gibbs"""
    return alias.split("_", 1)[0]


def main() -> None:
    with open(MCQA_JSON, encoding="utf-8") as f:
        rows = json.load(f)
    print(f"Toplam MORABLES MCQA sorusu: {len(rows)}")

    random.seed(SEED)
    picked = sorted(random.sample(range(len(rows)), SAMPLE_SIZE))

    questions = []
    for i in picked:
        r = rows[i]
        choices = [c.strip() for c in r["choices"]]
        idx = r["correct_moral_label"]
        assert r["classes"][idx] == "ground_truth", r["alias"]
        questions.append({
            "id": MORABLES_ID_OFFSET + i,
            "source_id": r["alias"],
            "input": r["story"].strip(),
            "choices": choices,
            "correct_letter": "ABCDE"[idx],
            "correct_answer": choices[idx],
            "meta": {
                "story_title": r["story_title"],
                "collection": collection_of(r["alias"]),
                "moral": r["moral"],
                "choice_classes": r["classes"],
            },
        })

    output = {
        "source": "MORABLES - Moral Fables (MCQA, shuffled)",
        "dataset": DATASET,
        "total_questions": SAMPLE_SIZE,
        "seed": SEED,
        "id_offset": MORABLES_ID_OFFSET,
        "questions": questions,
    }
    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"{SAMPLE_SIZE} soru '{OUTPUT_JSON.name}' dosyasına kaydedildi.")
    print("  correct_letter:", dict(sorted(Counter(q["correct_letter"] for q in questions).items())))
    print("  collection    :", dict(Counter(q["meta"]["collection"] for q in questions)))


if __name__ == "__main__":
    main()
