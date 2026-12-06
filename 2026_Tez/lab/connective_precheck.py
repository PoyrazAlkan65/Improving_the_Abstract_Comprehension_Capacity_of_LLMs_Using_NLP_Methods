"""
D16 ön kontrolü (API çağrısı yok): "şıklarda eş anlamlı bağlaç olan şıklara öncelik ver" kuralı
tek başına ne kadar iyi bir sinyal?

Her soru için D16.score(hikâye, şıklar) çalıştırılır (yalnız metinler). Değerlendirme bu betikte yapılır
(altın cevap yönteme verilmez): işaretli şık (tek başına en çok ortak bağlaç sınıfı) altınla ne sıklıkla
örtüşüyor, şans düzeyi (1/şık sayısı) nedir; Faz D zor kümesinde işaret, modellerin çoğunluk yanlışıyla mı
örtüşüyor yoksa altınla mı?

  docker compose --profile eval run --rm lab python -m lab.connective_precheck </dev/null
Çıktı: docs/reports/phaseF_baglac_es_anlamli_onkontrol.md
"""
import os
from collections import Counter, defaultdict

from .common import DATASET_ORDER, letters_for
from .nlp import registry
from .sampling import select

SHORT = {"bigbench_abstract_narrative": "BB", "arn": "ARN", "morables": "MOR", "analobench": "ANB"}
PHASE_D_EXPERIMENT = "PD-20261205-065740"


def _pct(a, b):
    return f"{100 * a / b:.0f}%" if b else "—"


def evaluate(questions, hard_ids=(), majority=None) -> dict:
    m = registry.get("D16")
    majority = majority or {}
    per = defaultdict(Counter)
    hard = Counter()
    examples = []
    for q in questions:
        letters = letters_for(q["dataset"])
        sc = m.score(q["input"], q["choices"])
        c = per[q["dataset"]]
        c["n"] += 1
        c["story_conn"] += bool(sc["story"])
        c["opt_conn"] += sum(bool(o["cues"]) for o in sc["options"])
        c["opts"] += len(sc["options"])
        flag = [letters[i] for i, o in enumerate(sc["options"]) if o["highest"]]
        best = max((o["n_shared"] for o in sc["options"]), default=0)
        tops = [letters[i] for i, o in enumerate(sc["options"]) if best > 0 and o["n_shared"] == best]
        if flag:
            c["flag"] += 1
            c["flag_gold"] += flag[0] == q["correct_letter"]
            c["chance"] += 1 / len(letters)
        if tops:
            c["tops"] += 1
            c["gold_in_tops"] += q["correct_letter"] in tops
            c["tops_chance"] += len(tops) / len(letters)
        if q["question_id"] in hard_ids:
            hard["n"] += 1
            if flag:
                hard["flag"] += 1
                hard["flag_gold"] += flag[0] == q["correct_letter"]
                mj = majority.get(q["question_id"])
                hard["flag_majority_wrong"] += mj is not None and mj != q["correct_letter"] and flag[0] == mj
                examples.append((q["question_id"], SHORT[q["dataset"]], flag[0], q["correct_letter"], mj,
                                 sc["options"][letters.index(flag[0])]["shared"]))
    return {"per": per, "hard": hard, "examples": examples}


def markdown(res) -> str:
    L = ["# D16 ön kontrolü — şıklarda eş anlamlı bağlaç (API çağrısı yok)", "",
         "Kural: hikâyeyle en çok ortak bağlaç sınıfını (aynı ya da eş anlamlı bağlaç) paylaşan şık, tek başına "
         "en yüksekse işaretlenir. Altın cevap yalnız bu değerlendirmede kullanılır.", "",
         "| Set | Soru | Hikâyede bağlaç | Bağlaçlı şık oranı | İşaretli soru | İşaret = altın | Şans | "
         "Beraberlik dahil altın en üstte | Şans (beraberlik) |",
         "|---|---|---|---|---|---|---|---|---|"]
    tot = Counter()
    for ds in DATASET_ORDER:
        c = res["per"].get(ds)
        if not c:
            continue
        tot.update(c)
        L.append(f"| {SHORT[ds]} | {c['n']} | {c['story_conn']} | {_pct(c['opt_conn'], c['opts'])} | {c['flag']} | "
                 f"{c['flag_gold']} ({_pct(c['flag_gold'], c['flag'])}) | {_pct(c['chance'], c['flag'])} | "
                 f"{c['gold_in_tops']}/{c['tops']} ({_pct(c['gold_in_tops'], c['tops'])}) | "
                 f"{_pct(c['tops_chance'], c['tops'])} |")
    L.append(f"| **Toplam** | {tot['n']} | {tot['story_conn']} | {_pct(tot['opt_conn'], tot['opts'])} | {tot['flag']} | "
             f"{tot['flag_gold']} ({_pct(tot['flag_gold'], tot['flag'])}) | {_pct(tot['chance'], tot['flag'])} | "
             f"{tot['gold_in_tops']}/{tot['tops']} ({_pct(tot['gold_in_tops'], tot['tops'])}) | "
             f"{_pct(tot['tops_chance'], tot['tops'])} |")
    h = res["hard"]
    L += ["", f"## Faz D zor kümesi ({h['n']} soru)", "",
          f"- İşaretli: {h['flag']} · işaret = altın: {h['flag_gold']} · işaret = modellerin çoğunluk yanlışı: "
          f"{h['flag_majority_wrong']}", "",
          "| Soru | Set | İşaret | Altın | Çoğunluk (X01) | Ortak sınıflar |", "|---|---|---|---|---|---|"]
    for qid, ds, fl, gold, mj, shared in res["examples"]:
        L.append(f"| {qid} | {ds} | {fl} | {gold} | {mj or '—'} | {', '.join(shared)} |")
    return "\n".join(L) + "\n"


def main():
    from .cli import REPORT_DIR
    from .store import PgStore
    st = PgStore()
    qs = st.questions()
    hard = {i["question_id"] for i in select(qs, st.baseline_accuracy(), "E")["items"]}
    votes = defaultdict(Counter)
    for r in st.results(experiment_id=PHASE_D_EXPERIMENT):
        if r.get("predicted") not in (None, "?"):
            votes[r["question_id"]][r["predicted"]] += 1
    majority = {q: v.most_common(1)[0][0] for q, v in votes.items()}
    md = markdown(evaluate(qs, hard, majority))
    path = os.path.join(REPORT_DIR, "phaseF_baglac_es_anlamli_onkontrol.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(md)
    print(md)
    print(f"→ {path}")


if __name__ == "__main__":
    main()
