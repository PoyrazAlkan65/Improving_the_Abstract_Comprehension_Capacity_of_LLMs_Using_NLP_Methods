"""Temel ölçüm (12600 yanıt): NER ve NER+W2V farklarının testi, okunamayan yanıtlar, zor soru duyarlılığı.

  python docs/tez/scripts/temel_olcum_testi.py  -> docs/reports/tez_temel_olcum/{ozet.md,ozet.json}

API çağrısı ve veritabanı yok; kaynak Data_export/02_model_responses.xlsx. Yöntem tezdeki ile aynı:
soru kümeli bootstrap (10000 tekrar, tohum 2026), kesin McNemar, Holm. Önceden kaydedilmemiş, keşifsel analiz.
"""
import json, os, random, re, sys
from collections import Counter, defaultdict
from math import comb
import openpyxl

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
MODEL = lambda m: re.sub(r".*/", "", m).replace("4-5", "4.5")


def test(ciftler):
    g, w, l = defaultdict(lambda: [0, 0]), 0, 0
    for q, a, b in ciftler:
        d = b - a; g[q][0] += d; g[q][1] += 1; w += d > 0; l += d < 0
    v = [tuple(x) for x in g.values()]; r = random.Random(2026); B = []
    for _ in range(10000):
        s = r.choices(v, k=len(v)); B.append(100 * sum(x[0] for x in s) / sum(x[1] for x in s))
    B.sort(); n, m = sum(x[1] for x in v), w + l
    p = min(1.0, 2 * sum(comb(m, i) for i in range(min(w, l) + 1)) / 2 ** m) if m else 1.0
    return {"n": n, "delta": 100 * (w - l) / n, "ga": [B[249], B[9749]], "duzelen": w, "bozulan": l, "p": p}


def holm(T):
    mx = 0
    for j, t in enumerate(sorted(T, key=lambda t: t["p"])): mx = max(mx, min(1.0, t["p"] * (len(T) - j))); t["holm"] = mx


def main():
    it = openpyxl.load_workbook(os.path.join(REPO, "Data_export", "02_model_responses.xlsx"), read_only=True).worksheets[0].iter_rows(values_only=True)
    h = next(it); R = [dict(zip(h, r)) for r in it]; assert len(R) == 12600
    D = defaultdict(dict)
    for r in R:
        r["ok"] = int(str(r["is_correct"]) == "True"); r["m"] = MODEL(r["model"]); r["yok"] = r["predicted"] not in tuple("ABCDE")
        assert not (r["yok"] and r["ok"]); D[r["run_tag"], r["question_id"], r["m"]][r["prompt_type"]] = r
    assert len(D) == 4200
    kos = [dict(test([(k[1], v["original"]["ok"], v[p]["ok"]) for k, v in D.items() if k[0] == t]), kosu=t, istem=p) for t in sorted({k[0] for k in D}) for p in ("ner", "nerw2v")]
    top = [dict(test([(k[1], v["original"]["ok"], v[p]["ok"]) for k, v in D.items()]), kosu="tüm koşular", istem=p) for p in ("ner", "nerw2v")]
    gec = [dict(test([(k[1], v["original"]["ok"], v[p]["ok"]) for k, v in D.items() if not v["original"]["yok"] and not v[p]["yok"]]), kosu="tüm koşular, okunamayanlar hariç", istem=p) for p in ("ner", "nerw2v")]
    for T in (kos, top, gec): holm(T)
    Y = [r for r in R if r["yok"]]; hata = [r for r in Y if r["error"]]
    say = Counter(r["m"] for r in Y); A = defaultdict(lambda: [0, 0, 0])
    for r in R:
        if r["prompt_type"] == "original":
            for m in (r["m"], "grok (3 / 4.7)" if r["m"].startswith("grok") else None):
                if m: A[m][0] += 1; A[m][1] += r["ok"]; A[m][2] += r["yok"]
    dog = {m: {"n": a[0], "okunamayan": a[2], "dogruluk": 100 * a[1] / a[0], "okunanlarda": 100 * a[1] / (a[0] - a[2])} for m, a in A.items()}
    Q = defaultdict(lambda: defaultdict(list))
    for r in R:
        if r["prompt_type"] == "original": Q[r["question_id"]][r["m"]].append(r)
    zor = {json.loads(q)["question_id"] for q in ()} or {q["question_id"] for f in ("other", "analobench") for q in json.load(open(os.path.join(REPO, "docs", "reports", "phaseD_coding", f"coding_{f}.json"), encoding="utf-8"))["questions"]}
    ort = lambda q, hr: (lambda L: 100 * sum(r["ok"] for r in L) / len(L) if L else None)([r for m in Q[q].values() for r in m if not (hr and r["yok"])])
    z = {"soru": len(zor), "okunamayan_iceren": sum(any(r["yok"] for m in Q[q].values() for r in m) for q in zor),
         "esik_disi_kalan_okunanlarda": sorted(q for q in zor if ort(q, True) > 20), "en_yuksek": max(ort(q, False) for q in zor)}
    O = {"kosu_bazinda": kos, "toplam": top, "okunamayanlar_haric": gec, "okunamayan": {"toplam": len(Y), "api_hatasi": len(hata), "model": dict(say)}, "dogruluk": dog, "zor_soru": z}
    c = os.path.join(REPO, "docs", "reports", "tez_temel_olcum"); os.makedirs(c, exist_ok=True)
    json.dump(O, open(os.path.join(c, "ozet.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    o = ["# Temel ölçüm: NER ve NER+W2V farkları, okunamayan yanıtlar", "", "Keşifsel analiz, API çağrısı yok. Betik: `docs/tez/scripts/temel_olcum_testi.py`.", "",
         "| Koşu | İstem | n | Δ [%95 GA] | Düzelen / bozulan | p | Holm p |", "|---|---|---:|---|---|---:|---:|"]
    o += [f"| {t['kosu']} | {t['istem']} | {t['n']} | {t['delta']:+.2f} [{t['ga'][0]:.2f}, {t['ga'][1]:.2f}] | {t['duzelen']} / {t['bozulan']} | {t['p']:.4f} | {t['holm']:.3f} |" for t in kos + top + gec]
    o += ["", f"Seçenek okunamayan yanıt: {len(Y)} (API hatası {len(hata)}); modele göre {dict(say)}.", "", "| Model (özgün istem) | n | Okunamayan | Doğruluk (%) | Okunan yanıtlarda (%) |", "|---|---:|---:|---:|---:|"]
    o += [f"| {m} | {a['n']} | {a['okunamayan']} | {a['dogruluk']:.1f} | {a['okunanlarda']:.1f} |" for m, a in dog.items()] + ["", f"Zor soru kümesi: {z}"]
    open(os.path.join(c, "ozet.md"), "w", encoding="utf-8", newline="\n").write("\n".join(o) + "\n"); print("\n".join(o))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); main()
