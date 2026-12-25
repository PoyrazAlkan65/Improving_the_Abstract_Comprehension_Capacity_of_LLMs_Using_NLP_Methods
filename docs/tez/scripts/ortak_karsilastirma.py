"""Çizelge 5.2: yöntem ailelerinin ortak kümede (zor 35 soru × 3 model) karşılaştırması. API yok, yalnız stdlib.

Girdi: docs/reports/tez_ortak_karsilastirma/zor35_3model.csv (lab_results'tan salt okunur döküm).
Her koşul kendi koşusunun B00 yanıtlarıyla eşleşir (Faz E/F/CDPE/X01: repeat 0, Faz G1: repeat 1).
Keşifsel analizdir; önceden kaydedilmemiştir.
"""
import collections, csv, json, os, random, sys
from math import comb
sys.stdout.reconfigure(encoding="utf-8")
DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "reports", "tez_ortak_karsilastirma"))
AILE = [("Bağlaç tabanlı", ["D08-ng", "D13-ng", "D14-ng", "D15-ng", "D16-ng", "CDPE_V1_MINIMAL", "CDPE_V1_SEMANTIC", "CDPE_V1_EXTENDED"]),
        ("Hedefli anlatı", ["D18", "D19", "D21", "D22", "D25"]), ("Hedefsiz kontrol", ["D24"]), ("Düşünce zinciri", ["X01"])]
D = collections.defaultdict(dict)
for r in csv.DictReader(open(os.path.join(DIR, "zor35_3model.csv"), encoding="utf-8")):
    k = (r["question_id"], r["model"]); h = D[(r["method_id"], r["repeat_id"])]; assert k not in h; h[k] = r
REP = {m: rep for m, rep in D if m != "B00"}
Q = sorted({q for q, _ in D[("B00", "0")]})


def soru_farki(m):
    d, b = D[(m, REP[m])], D[("B00", REP[m])]; assert set(d) == set(b) and len(d) == 105
    s = collections.Counter()
    for k in d: s[k[0]] += int(d[k]["ok"]) - int(b[k]["ok"])
    return [s[q] for q in Q]


def ga(v, n, B=10000):
    rnd = random.Random(42); x = sorted(100 * sum(rnd.choices(v, k=len(v))) / n for _ in range(B))
    return [100 * sum(v) / n, x[int(.025 * B) - 1], x[int(.975 * B) - 1]]


sonuc = {"yontem": [], "aile": {}}
for a, ms in AILE:
    for m in ms:
        d, b = D[(m, REP[m])], D[("B00", REP[m])]; f = sum(int(d[k]["ok"]) > int(b[k]["ok"]) for k in d); br = sum(int(d[k]["ok"]) < int(b[k]["ok"]) for k in d); n = f + br
        sonuc["yontem"].append({"aile": a, "yontem": m, "dogru": sum(int(x["ok"]) for x in d.values()), "delta": ga(soru_farki(m), 105), "duzelen": f, "bozulan": br,
                                "ayni": 100 * sum(d[k]["predicted"] == b[k]["predicted"] for k in d) / 105, "p": min(1, 2 * sum(comb(n, i) for i in range(min(f, br) + 1)) / 2 ** n) if n else 1})
P = sorted(sonuc["yontem"], key=lambda o: o["p"]); mx = 0
for i, o in enumerate(P): mx = max(mx, min(1, o["p"] * (len(P) - i))); o["holm"] = mx
O = {}
for a, ms in AILE[:2]:
    F = [soru_farki(m) for m in ms]; O[a] = [sum(c) / len(ms) for c in zip(*F)]; sonuc["aile"][a] = ga(O[a], 105)
sonuc["aile"]["fark (hedefli − bağlaç)"] = ga([h - b for h, b in zip(O["Hedefli anlatı"], O["Bağlaç tabanlı"])], 105)
b0, b1 = D[("B00", "0")], D[("B00", "1")]
sonuc["B00"] = {"dogru": [sum(int(x["ok"]) for x in b.values()) for b in (b0, b1)], "tekrar_ayni": 100 * sum(b0[k]["predicted"] == b1[k]["predicted"] for k in b0) / 105}
json.dump(sonuc, open(os.path.join(DIR, "sonuc.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if __name__ == "__main__":
    for o in sonuc["yontem"]: print(o["aile"], o["yontem"], o["dogru"], [round(x, 1) for x in o["delta"]], o["duzelen"], o["bozulan"], round(o["ayni"]), "p", round(o["p"], 2), "Holm", round(o["holm"], 2))
    print({k: [round(x, 2) for x in v] for k, v in sonuc["aile"].items()}, sonuc["B00"])
