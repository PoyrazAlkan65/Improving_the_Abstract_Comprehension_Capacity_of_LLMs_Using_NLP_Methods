"""Claude ve ChatGPT etiketlerinin uyumu (iki yapay zekâ kodlayıcısı; insan doğrulaması DEĞİLDİR).

  python docs/tez/scripts/kodlayici_uyumu.py   -> docs/tez/inceleme/kodlayici_uyumu.{md,json}

κ aralığı: aynı soruya/anlatıya ait kayıtlar birlikte örneklenir (10000 tekrar, tohum 2026).
"""
import csv, json, os, random, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hata_inceleme as H
import iliski_inceleme as I

AI = ("docs", "tez", "inceleme", "ai_on_etiketler")


def kap(c):
    n = sum(c.values()); a, b = Counter(), Counter()
    for (x, y), k in c.items(): a[x] += k; b[y] += k
    po = sum(k for (x, y), k in c.items() if x == y) / n; pe = sum(a[k] * b[k] for k in a) / n / n
    return (po - pe) / (1 - pe) if pe < 1 else None


def olc(ad, kayit, D):
    """kayit: [(küme, Claude, ChatGPT)]"""
    K = defaultdict(Counter)
    for g, x, y in kayit: assert x in D and y in D, (ad, x, y); K[g][x, y] += 1
    top = sum(K.values(), Counter()); L = [list(K[g].items()) for g in sorted(K)]; r = random.Random(2026); B = []
    for _ in range(10000):
        c = defaultdict(int)
        for it in r.choices(L, k=len(L)):
            for p, k in it: c[p] += k
        v = kap(c)
        if v is not None: B.append(v)
    B.sort(); n = len(kayit); e = sum(top[d, d] for d in D)
    return {"ad": ad, "n": n, "kume": len(K), "esit": e, "yuzde": round(100 * e / n, 1), "kappa": round(kap(top), 2),
            "ga": [round(B[int(.025 * len(B))], 2), round(B[int(.975 * len(B)) - 1], 2)], "duzey": D,
            "matris": [[top[x, y] for y in D] for x in D]}


def main():
    j = lambda f: json.load(open(H.yol(*AI, f), encoding="utf-8")); h, il = j("hata_turu_ai.json"), j("iliski_ai.json")
    assert not h["insan_dogrulamasi"] and not il["insan_dogrulamasi"]
    Q, C = H.claude(); R = {r["id"]: r for r in H.yanitlar()}
    with open(H.yol(*AI, "yanitlar.csv"), encoding="utf-8-sig", newline="") as f: Y = list(csv.DictReader(f))
    assert {int(y["yanit_id"]) for y in Y} == set(R) and len(Y) == 210
    for y in Y:
        r = R[int(y["yanit_id"])]; assert (int(y["soru_id"]), y["secim"], y["anahtar"]) == (r["question_id"], r["predicted"], r["correct_letter"]), y
    kod = [(int(y["soru_id"]), C[int(y["soru_id"]), R[int(y["yanit_id"])]["model"]], y["kod"]) for y in Y if y["durum"] == "kodlandı"]
    assert len(kod) == 181
    # Claude: evet/belirsiz/hayır şüphe · ChatGPT: doğru/tartışmalı/yanlış/emin değilim -> aynı üç düzey
    cl = {"yes": "şüpheli", "unclear": "belirsiz", "no": "sağlam"}
    gp = {"tartışmalı": "şüpheli", "yanlış": "şüpheli", "emin değilim": "belirsiz", "doğru": "sağlam"}
    S = h["sorular"]; assert {s["soru_id"] for s in S} == set(Q) and len(S) == 35
    with open(H.yol(*I.ANN, "d22_g3_relation_audit_v1.csv"), encoding="utf-8-sig", newline="") as f: A = {r["relation_id"]: r for r in csv.DictReader(f)}
    P = {r["relation_id"]: r for r in I.paket()}; L = il["iliskiler"]; assert {r["iliski_id"] for r in L} == set(P) and len(L) == 154
    assert all(P[r["iliski_id"]]["relation_line"] == r["iliski"] for r in L)
    s5 = lambda k: "S5" if k == "S5" else "diğer"
    O = [olc("Hata türü (yanlış yanıtlar)", kod, list(H.KOD) + ["?"]),
         olc("Hata türü, S5 ya da diğer", [(g, s5(a), s5(b)) for g, a, b in kod], ["S5", "diğer"]),
         olc("Yanıt anahtarı", [(s["soru_id"], cl[Q[s["soru_id"]]], gp[s["etiket"]]) for s in S], ["şüpheli", "belirsiz", "sağlam"]),
         olc("İlişkinin doğruluğu", [(r["soru_id"], A[r["iliski_id"]]["qual_semantic"], r["anlam"]) for r in L], list(I.ANLAM)),
         olc("İlişkinin önemi", [(r["soru_id"], A[r["iliski_id"]]["qual_importance"], r["onem"]) for r in L], list(I.ONEM))]
    o = ["# Claude ve ChatGPT etiketlerinin uyumu", "", "İki yapay zekâ kodlayıcısının uyumudur, insan doğrulaması değildir. ChatGPT depoya erişebildiğinden Claude etiketlerini görmüş olma olasılığı dışlanamaz; uyum olduğundan yüksek çıkmış olabilir.", "",
         "| Etiket | n | Aynı | Uyum (%) | Cohen κ [%95 GA] |", "|---|---:|---:|---:|---:|"]
    o += [f"| {x['ad']} | {x['n']} | {x['esit']} | {x['yuzde']} | {x['kappa']:.2f} [{x['ga'][0]:.2f}, {x['ga'][1]:.2f}] |" for x in O]
    for x in O:
        o += ["", f"## {x['ad']}", "", "| Claude \\ ChatGPT | " + " | ".join(x["duzey"]) + " |", "|---" * (len(x["duzey"]) + 1) + "|"]
        o += [f"| {d} | " + " | ".join(map(str, m)) + " |" for d, m in zip(x["duzey"], x["matris"])]
    y = lambda u: H.yol("docs", "tez", "inceleme", "kodlayici_uyumu." + u)
    open(y("md"), "w", encoding="utf-8", newline="\n").write("\n".join(o) + "\n")
    json.dump(O, open(y("json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print("\n".join(o))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); main()
