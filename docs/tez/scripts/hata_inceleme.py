"""Teşhis deneyinin 210 yanıtı için kör insan incelemesi (API çağrısı yok, veritabanı kullanılmaz).

  python docs/tez/scripts/hata_inceleme.py                    -> docs/tez/inceleme/hata_turu_inceleme.html
  python docs/tez/scripts/hata_inceleme.py --oku karar.json   -> uyum raporu (docs/tez/inceleme/uyum_raporu.md)

HTML dosyasında model adları, Claude'un hata kodları ve etiket şüphesi görüşü YER ALMAZ.
Kararlar lab_results kimliğiyle kaydedilir; model ve Claude kodu yalnız --oku adımında eşlenir.
"""
import json, os, random, re, sys
from collections import Counter
import openpyxl

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
yol = lambda *a: os.path.join(REPO, *a)
KAYNAK = ("abstract_understanding_100.json", "arn_selected_100.json", "morables_selected_100.json", "analobench_selected_100.json")
KOD = {"S1": "Öz yanlış", "S2": "Doğru seçenek yanlış okunmuş", "S3": "Yüzeysel eşleme",
       "S4": "Doğruyu görüp başkasını seçme", "S5": "Yanıt anahtarı şüpheli"}


def yanitlar():
    s = openpyxl.load_workbook(yol("Data_export", "05_lab_results.xlsx"), read_only=True).worksheets[0]
    it = s.iter_rows(values_only=True); h = next(it)
    R = [r for r in (dict(zip(h, x)) for x in it) if r["method_id"] == "X01"]
    for r in R:   # "?" = seçenek belirtilmemiş
        if r["predicted"] not in tuple("ABCDE"): r["predicted"] = ""
    assert len(R) == 210 and len({r["question_id"] for r in R}) == 35
    return R


def claude():
    Q, C = {}, {}
    for f in ("other", "analobench"):
        d = json.load(open(yol("docs", "reports", "phaseD_coding", f"coding_{f}.json"), encoding="utf-8"))
        Q.update({q["question_id"]: q["label_suspect"] for q in d["questions"]})
        C.update({(r["question_id"], r["model"]): r["error_stage"].split("_")[0] for r in d["responses"]})
    return Q, C


def ceviriler():
    t = open(yol("docs", "reports", "phaseD_etiket_denetimi_TR.md"), encoding="utf-8").read()
    S = re.split(r"\n## \d+/35 · Soru (\d+) ", t)[1:]; out = {}
    for q, b in zip(S[::2], S[1::2]):
        ust, alt = b.split("**Şıklar:**", 1)
        hik = "\n".join(re.sub(r"^> ?", "", l) for l in ust.split("**Hikâye / sorgu:**")[1].strip().split("\n"))
        P = re.split(r"^- \*\*([A-E])\)(?: ✔ altın)?\*\*", alt.split("**Model seçimleri")[0], flags=re.M)[1:]
        sec = [re.sub(r'\s*\*\(orijinal: .*?\)\*\s*$', "", x.strip(), flags=re.S) for x in P[1::2]]
        out[int(q)] = (hik.strip(), [re.sub(r"\n {2}", "\n", x) for x in sec])
    return out


def uret():
    soru = {q["id"]: q for f in KAYNAK for q in json.load(open(yol("2026_Tez", f), encoding="utf-8"))["questions"]}
    tr, grup = ceviriler(), {}
    for r in yanitlar(): grup.setdefault(r["question_id"], []).append(r)
    rnd = random.Random(20261225); D = []
    for q in sorted(grup):
        s, L = soru[q], sorted(grup[q], key=lambda r: r["id"])
        assert len(L) == 6 and len(tr[q][1]) == len(s["choices"]), q
        altin = "ABCDE"[s["choices"].index(s["correct_answer"])] if not s.get("correct_letter") else s["correct_letter"]
        assert all(r["correct_letter"] == altin for r in L), q
        rnd.shuffle(L)
        D.append({"q": q, "en": s["input"], "tr": tr[q][0], "sen": s["choices"], "str": tr[q][1], "g": altin,
                  "y": [{"id": r["id"], "p": r["predicted"] or "", "t": (r["response"] or "").strip()} for r in L]})
    rnd.shuffle(D)
    sab = open(yol("docs", "tez", "scripts", "hata_inceleme_sablon.html"), encoding="utf-8").read()
    html = sab.replace("/*VERI*/[]", json.dumps(D, ensure_ascii=False).replace("</", "<\\/"))
    for yasak in ("label_suspect", "error_stage", "LABEL_DOUBT", "openai/", "anthropic/"): assert yasak not in html, yasak
    open(yol("docs", "tez", "inceleme", "hata_turu_inceleme.html"), "w", encoding="utf-8", newline="\n").write(html)
    y = [r for d in D for r in d["y"]]
    print("soru", len(D), "yanıt", len(y), "sınıflandırılacak", sum(1 for d in D for r in d["y"] if r["p"] and r["p"] != d["g"]))


def kappa(P):
    n = len(P)
    if not n: return float("nan")
    a, b = Counter(x for x, _ in P), Counter(y for _, y in P)
    po = sum(x == y for x, y in P) / n; pe = sum(a[k] * b[k] for k in a) / n / n
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def oku(dosya, cikti=None):
    K = json.load(open(dosya, encoding="utf-8")); Q, C = claude(); R = yanitlar()
    hedef = [r for r in R if r["predicted"] and r["predicted"] != r["correct_letter"]]
    var = [r for r in hedef if K["yanit"].get(str(r["id"]), {}).get("kod")]
    emin = [r for r in var if K["yanit"][str(r["id"])]["kod"] != "?"]
    P = [(K["yanit"][str(r["id"])]["kod"], C[r["question_id"], r["model"]]) for r in emin]
    S = [(q, v) for q, v in K["soru"].items() if v.get("etiket")]
    tam = len(var) == len(hedef) and len(S) == 35
    o = ["# Hata türü incelemesi: insan ve Claude uyumu", "",
         f"- Durum: {'TAMAMLANDI' if tam else 'EKSİK, teze doğrulama ifadesi yazılamaz'}",
         f"- Claude kodlarını önceden görme (beyan): {K.get('onceden') or 'yanıtlanmadı'}",
         f"- Sınıflandırılan yanıt: {len(var)}/{len(hedef)} (emin olunmayan {len(var) - len(emin)})",
         f"- Yanıt anahtarı kararı: {len(S)}/35", ""]
    if P:
        o += [f"- Aynı kod: {sum(a == b for a, b in P)}/{len(P)} (%{100 * sum(a == b for a, b in P) / len(P):.1f}), Cohen κ = {kappa(P):.2f}", "",
              "| İnsan \\ Claude | " + " | ".join(KOD) + " |", "|---" * 6 + "|"]
        c = Counter(P); o += [f"| {k} {KOD[k]} | " + " | ".join(str(c[k, j]) for j in KOD) + " |" for k in KOD]
    if S:
        c = Counter((v["etiket"], Q[int(q)]) for q, v in S)
        o += ["", "| Yanıt anahtarı (insan) | Claude: şüpheli | belirsiz | sağlam |", "|---|---|---|---|"]
        o += [f"| {e} | {c[e, 'yes']} | {c[e, 'unclear']} | {c[e, 'no']} |" for e in ("doğru", "tartışmalı", "yanlış", "emin değilim")]
    cikti = cikti or yol("docs", "tez", "inceleme", "uyum_raporu.md")
    open(cikti, "w", encoding="utf-8", newline="\n").write("\n".join(o) + "\n"); print("\n".join(o))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    oku(*sys.argv[2:]) if sys.argv[1:2] == ["--oku"] else uret()
