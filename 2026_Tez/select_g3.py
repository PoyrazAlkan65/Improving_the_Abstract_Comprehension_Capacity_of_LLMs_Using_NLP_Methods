"""
Faz G3 — bağımsız değerlendirme kümesi (D22 doğrulaması) için yeni soru seçimi.

Kaynaklar, mevcut 400 soruyla AYNI dosyalar ve AYNI dönüştürme (select_arn / select_morables / select_analobench):
  ARN csv · MORABLES MCQA (shuffled) · AnaloBench T1-Subset-S10.
BIG-bench task.json repo'da olmadığı için G3'e girmez.

Dışlama (sızıntı / tekrar önleme), mevcut 100'er soruya göre:
  * aynı kaynak kimliği (id / alias / Index),
  * sorgu anlatısı ya da DOĞRU seçenek metni mevcut sorularda herhangi bir rolde (sorgu / seçenek) geçiyorsa,
    (çeldirici metinlerinin tekrarına izin verilir: AnaloBench ve ARN seçenekleri ortak bir hikâye havuzundan
     yeniden kullanılır; katı kural AnaloBench'te 240/240 adayı eliyor — kural üç veri setinde aynı),
  * aynı gizli ders: ARN proverb · MORABLES moral ve story_title · AnaloBench Sentence (gist).
  G3 içinde de aynı ders / anlatı ikinci kez alınmaz.
Seçim yöntem çıktısına, model cevabına ya da zorluğa BAKMADAN rastgele yapılır (seed 2026).

question_id: mevcut şemayla aynı (offset + kaynak indeksi) → mevcut sorularla çakışmaz (dışlandılar).
Çıktı: g3_selected.json (lab_questions tablosuna 005 migration + lab/g3_load.py ile yüklenir).
"""
import csv
import json
import random
import re
from collections import Counter
from pathlib import Path

from select_analobench import split_options, CSV_FILE as ANB_CSV, ANALOBENCH_ID_OFFSET
from select_arn import ARN_CSV, ARN_ID_OFFSET
from select_morables import MCQA_JSON, MORABLES_ID_OFFSET, collection_of

HERE = Path(__file__).resolve().parent
OUTPUT_JSON = HERE / "g3_selected.json"
# Kotalar (ön kayıtta gerekçeli): MORABLES fazla örneklenir — G2'deki keşifsel D22 sinyali MORABLES'taydı ve
# en büyük bağımsız havuz orada; AnaloBench'te yalnız 12 bağımsız soru var (hepsi alınır).
PER_DATASET = {"arn": 50, "morables": 90, "analobench": 50}
SEED = 2026
HOLDOUT = "G3"


def norm(t: str) -> str:
    return re.sub(r"\W+", " ", (t or "").lower()).strip()


def _load(name):
    return json.load(open(HERE / name, encoding="utf-8"))["questions"]


def _texts(q):
    return {norm(q["input"])} | {norm(c) for c in q["choices"]}


def _key_texts(q):
    """sorgu anlatısı + doğru seçenek"""
    return {norm(q["input"]), norm(q["choices"]["ABCDE".index(q["correct_letter"])])}


def arn_pool():
    with open(ARN_CSV, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    return [{
        "id": ARN_ID_OFFSET + int(r["id"]), "source_id": r["id"], "input": r["query_narrative"].strip(),
        "choices": [r["first_choice"].strip(), r["second_choice"].strip()],
        "correct_letter": "AB"[int(r["correct_answer"]) - 1],
        "meta": {"proverb": r["proverb"].strip(), "analogy_level": r["analogy_level"],
                 "distractor_similarity": r["distractor_similarity"]},
        "_lesson": norm(r["proverb"])} for r in rows]


def mor_pool():
    rows = json.load(open(MCQA_JSON, encoding="utf-8"))
    out = []
    for i, r in enumerate(rows):
        idx = r["correct_moral_label"]
        assert r["classes"][idx] == "ground_truth", r["alias"]
        out.append({"id": MORABLES_ID_OFFSET + i, "source_id": r["alias"], "input": r["story"].strip(),
                    "choices": [c.strip() for c in r["choices"]], "correct_letter": "ABCDE"[idx],
                    "meta": {"story_title": r["story_title"], "collection": collection_of(r["alias"]),
                             "moral": r["moral"], "choice_classes": r["classes"]},
                    "_lesson": norm(r["moral"]), "_title": norm(r["story_title"])})
    return out


def anb_pool():
    csv.field_size_limit(10 ** 9)
    with open(ANB_CSV, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    return [{"id": ANALOBENCH_ID_OFFSET + int(r["Index"]), "source_id": r["Index"], "input": r["Story"].strip(),
             "choices": split_options(r["Options"]), "correct_letter": r["Label"].strip(),
             "meta": {"gist": r["Sentence"].strip(), "split": "T1-Subset-S10"},
             "_lesson": norm(r["Sentence"])} for r in rows]


def select(pool, existing, ds, rng):  # noqa: C901
    used_ids = {q["id"] for q in existing}
    used_text = set().union(*(_texts(q) for q in existing))
    les_key = {"arn": "proverb", "morables": "moral", "analobench": "gist"}[ds]
    used_les = {norm(q["meta"][les_key]) for q in existing}
    used_title = {norm(q["meta"].get("story_title", "")) for q in existing} - {""}
    reasons = Counter()
    cand = []
    for q in pool:
        if q["id"] in used_ids:
            reasons["same_source_id"] += 1
        elif _key_texts(q) & used_text:
            reasons["query_or_gold_text_seen"] += 1
        elif q["_lesson"] in used_les:
            reasons["same_hidden_lesson"] += 1
        elif q.get("_title") and q["_title"] in used_title:
            reasons["same_story_title"] += 1
        else:
            cand.append(q)
    rng.shuffle(cand)
    picked, les, texts = [], set(), set()
    for q in cand:
        if q["_lesson"] in les or _key_texts(q) & texts:
            reasons["dup_within_G3"] += 1
            continue
        picked.append(q)
        les.add(q["_lesson"])
        texts |= _key_texts(q)
        if len(picked) == PER_DATASET[ds]:
            break
    return sorted(picked, key=lambda q: q["id"]), {"pool": len(pool), "eligible": len(cand), "excluded": dict(reasons)}


def main():
    rng = random.Random(SEED)
    out, audit = [], {}
    for ds, pool, existing in (("arn", arn_pool(), _load("arn_selected_100.json")),
                               ("morables", mor_pool(), _load("morables_selected_100.json")),
                               ("analobench", anb_pool(), _load("analobench_selected_100.json"))):
        picked, info = select(pool, existing, ds, rng)
        audit[ds] = dict(info, selected=len(picked),
                         correct_letter=dict(Counter(q["correct_letter"] for q in picked)))
        for q in picked:
            q = {k: v for k, v in q.items() if not k.startswith("_")}
            q["dataset"] = ds
            q["correct_answer"] = q["choices"]["ABCDE".index(q["correct_letter"])]
            out.append(q)
    json.dump({"holdout": HOLDOUT, "seed": SEED, "per_dataset": PER_DATASET, "audit": audit, "questions": out},
              open(OUTPUT_JSON, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(json.dumps(audit, ensure_ascii=False, indent=1))
    print(f"-> {OUTPUT_JSON.name}: {len(out)} soru")


if __name__ == "__main__":
    main()
