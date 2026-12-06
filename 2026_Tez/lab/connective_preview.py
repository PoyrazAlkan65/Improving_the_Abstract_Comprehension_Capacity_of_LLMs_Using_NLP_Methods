"""
Bağlaç lab'ı (Faz E) önizlemesi — API çağrısı yok.

Faz D zor soru kümesinde (store.baseline_accuracy ≤ DIAG_MAX_ACC) her sorunun hikâye/sorgu metnindeki açık
bağlaçları ve D08 / D13 / D14 annotation bloklarını rapora yazar. Ücretli plan öncesi "kaç soruda bağlaç var,
etiketler makul mü" kontrolü içindir.

  docker compose --profile eval run --rm lab python -m lab.connective_preview </dev/null
Çıktı: docs/reports/phaseE_baglac_onizleme.md
"""
import os
from collections import Counter

from .enrich import Enricher
from .sampling import select

SHORT = {"bigbench_abstract_narrative": "BB", "arn": "ARN", "morables": "MOR", "analobench": "ANB"}


def build(store) -> str:
    items = select(store.questions(), store.baseline_accuracy(), "E")["items"]
    qs = {q["question_id"]: q for q in store.questions(ids=[i["question_id"] for i in items])}
    enr = Enricher(store)
    rows, cues, rel_types, per_ds = [], Counter(), Counter(), Counter()
    for it in items:
        q = qs[it["question_id"]]
        outs = {m: enr.enrich_text(m, q["input"], q["question_id"]) for m in ("D08", "D13", "D14")}
        anns = outs["D13"]["annotations"]
        for a in anns:
            cues[a["cue"]["text"].lower()] += 1
            rel_types[a["relation"]] += 1
        per_ds[(SHORT[q["dataset"]], bool(anns))] += 1
        rows.append((q, anns, outs))
    n_with = sum(1 for _, a, _ in rows if a)
    L = ["# Faz E bağlaç lab'ı — önizleme (API çağrısı yok)", "",
         f"- Soru: {len(rows)} (Faz D zor kümesi) · bağlaç içeren: **{n_with}** · içermeyen: {len(rows) - n_with}",
         "- Veri seti (bağlaçlı/bağlaçsız): " + ", ".join(
             f"{ds} {per_ds[(ds, True)]}/{per_ds[(ds, False)]}" for ds in ("BB", "ARN", "MOR", "ANB")),
         "- Bağlaç sıklığı: " + ", ".join(f"{c} {n}" for c, n in cues.most_common()),
         "- İlişki türleri (D08, yalnız kayıt — D13/D14 prompt'unda yazılmaz): " + ", ".join(
             f"{t} {n}" for t, n in rel_types.most_common()), "",
         "Bağlaçsız sorularda D13/D14 prompt'u '(no annotations found)' içerir.", ""]
    for q, anns, outs in rows:
        L += [f"## {q['question_id']} ({SHORT[q['dataset']]}) — {len(anns)} bağlaç", ""]
        for m in ("D08", "D13", "D14"):
            blk = outs[m]["annotation_block"] or "(no annotations found)"
            L += [f"**{m}**", "", "```", blk, "```", ""]
    return "\n".join(L)


def main():
    from .cli import REPORT_DIR
    from .store import PgStore
    md = build(PgStore())
    path = os.path.join(REPORT_DIR, "phaseE_baglac_onizleme.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(md)
    print("\n".join(md.splitlines()[:8]))
    print(f"→ {path}")


if __name__ == "__main__":
    main()
