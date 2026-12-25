"""Doğrulama deneyinde isteme eklenen 154 ilişki için kör insan incelemesi (API çağrısı ve veritabanı yok).

  python docs/tez/scripts/iliski_inceleme.py                    -> docs/tez/inceleme/iliski_inceleme.html
  python docs/tez/scripts/iliski_inceleme.py --oku karar.json   -> docs/tez/inceleme/iliski_uyum_raporu.md

HTML yalnız Claude'a verilen kör paketi içerir: anlatı, kaynak cümle, fiil, ilişki satırı, argümanlar.
Seçenekler, doğru yanıt, model yanıtları, otomatik işaretler ve Claude'un etiketleri YER ALMAZ.
Kod kitabı: 2026_Tez/lab/pum/annotations/AUDIT_RULES_v1.md
"""
import csv, json, os, random, sys
from collections import Counter

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
yol = lambda *a: os.path.join(REPO, *a)
ANN = ("2026_Tez", "lab", "pum", "annotations")
ANLAM, ONEM = ("doğru", "yanlış", "belirsiz"), ("merkezi", "ikincil", "ilgisiz", "belirsiz")
KOD = ("çok_anlamlı_fiil", "rol_yön", "zamir", "kapsam_olumsuzluk", "kip_inanç", "deyim", "eksik_argüman", "diğer")


def paket():
    P = [r for r in json.load(open(yol(*ANN, "d22_g3_annotator_packet_v1.json"), encoding="utf-8")) if r["was_sent_to_model"]]
    assert len(P) == 154
    return P


def uret():
    grup = {}
    for r in paket(): grup.setdefault(r["relation_id"].rsplit("-", 1)[0], []).append(r)
    D = []
    for q in sorted(grup):
        L = grup[q]; n = L[0]["narrative"]; assert all(r["narrative"] == n for r in L)
        D.append({"q": q, "n": n, "r": [{"id": r["relation_id"], "c": r["sentence"].strip(), "y": r["source_clause"], "f": r["verb_in_text"],
                                         "i": r["relation_line"], "a": list(r["argument_meaning"].items())} for r in L]})
    random.Random(20261225).shuffle(D)
    sab = open(yol("docs", "tez", "scripts", "iliski_inceleme_sablon.html"), encoding="utf-8").read()
    html = sab.replace("/*VERI*/[]", json.dumps(D, ensure_ascii=False).replace("</", "<\\/"))
    for yasak in ("qual_", "rationale", "auto_flags", "correct_letter", "predicted"): assert yasak not in html, yasak
    os.makedirs(yol("docs", "tez", "inceleme"), exist_ok=True)
    open(yol("docs", "tez", "inceleme", "iliski_inceleme.html"), "w", encoding="utf-8", newline="\n").write(html)
    print("anlatı", len(D), "ilişki", sum(len(d["r"]) for d in D))


def uyum(P):
    n = len(P); po = sum(x == y for x, y in P) / n
    a, b = Counter(x for x, _ in P), Counter(y for _, y in P); pe = sum(a[k] * b[k] for k in a) / n / n
    return f"{sum(x == y for x, y in P)}/{n} (%{100 * po:.1f}), Cohen κ = " + ("tanımsız" if pe == 1 else f"{(po - pe) / (1 - pe):.2f}")


def capraz(P, D, ad):
    c = Counter(P)
    return ["", f"| {ad}: insan \\ Claude | " + " | ".join(D) + " |", "|---" * (len(D) + 1) + "|"] + [
        f"| {k} | " + " | ".join(str(c[k, j]) for j in D) + " |" for k in D]


def oku(dosya, cikti=None):
    K = json.load(open(dosya, encoding="utf-8")); ids = [r["relation_id"] for r in paket()]
    with open(yol(*ANN, "d22_g3_relation_audit_v1.csv"), encoding="utf-8-sig", newline="") as f:
        C = {r["relation_id"]: r for r in csv.DictReader(f)}
    H = {i: K["iliski"].get(i, {}) for i in ids}
    for h in H.values():
        assert h.get("anlam", ANLAM[0]) in ANLAM and h.get("onem", ONEM[0]) in ONEM and (h.get("kod") or KOD[0]) in KOD, h
    tam = [i for i in ids if H[i].get("anlam") and H[i].get("onem") and (H[i]["anlam"] == "doğru" or H[i].get("kod"))]
    o = ["# İlişki incelemesi: insan ve Claude uyumu", "",
         f"- Durum: {'TAMAMLANDI' if len(tam) == len(ids) else 'EKSİK, teze doğrulama ifadesi yazılamaz'}",
         f"- Claude etiketlerini önceden görme (beyan): {K.get('onceden') or 'yanıtlanmadı'}",
         f"- İncelenen ilişki: {len(tam)}/{len(ids)}"]
    if tam:
        s = Counter(H[i]["anlam"] for i in tam); o.append("- İnsan dağılımı: " + ", ".join(f"{k} {s[k]}" for k in ANLAM))
        s = Counter(C[i]["qual_semantic"] for i in tam); o.append("- Claude dağılımı: " + ", ".join(f"{k} {s[k]}" for k in ANLAM))
        A = [(H[i]["anlam"], C[i]["qual_semantic"]) for i in tam]; B = [(H[i]["onem"], C[i]["qual_importance"]) for i in tam]
        o += ["- Doğruluk uyumu: " + uyum(A), "- Önem uyumu: " + uyum(B)]
        E = [(H[i]["kod"], C[i]["qual_error_code"]) for i in tam if H[i]["anlam"] != "doğru" and C[i]["qual_semantic"] != "doğru"]
        if E: o.append("- Hata türü uyumu (iki tarafın da doğru saymadığı ilişkiler): " + uyum(E))
        o += capraz(A, ANLAM, "Doğruluk") + capraz(B, ONEM, "Önem")
    cikti = cikti or yol("docs", "tez", "inceleme", "iliski_uyum_raporu.md")
    open(cikti, "w", encoding="utf-8", newline="\n").write("\n".join(o) + "\n"); print("\n".join(o))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    oku(*sys.argv[2:]) if sys.argv[1:2] == ["--oku"] else uret()
