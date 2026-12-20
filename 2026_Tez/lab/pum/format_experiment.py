"""PUM 02 — bilgi etkisi × biçim etkisi deneyinin (B00 / F01 / D27 adayı [/ D22]) prompt üretimi, çağrı sırası,
maliyetsiz simülasyon ve ANALİZ kodu. Bu modül ücretli çağrı BAŞLATMAZ: `simulate` yalnız MockProvider ile
çalışır (paid=True sağlayıcı reddedilir). Gerçek sonuç yokken bütün doğruluk/fark/p/GA alanları null, durum not_run.

Tasarım kuralları (ön kayıt taslağıyla aynı):
  * Model başına soru × yöntem başına TEK çağrı. D27 adayı fallback verirse D27 ve F01 prompt'u B00 ile birebir
    aynıdır → ayrı çağrı yapılmaz, B00 yanıtı üç kol için kullanılır (aynı metin bağımsız müdahale sayılmaz).
  * Birincil karşılaştırma D27–F01; ikinciller D27–B00, F01–B00. Toplam etki (bütün sorular; fallback çiftleri
    tanım gereği fark 0) ve önceden belirlenen uygulanabilir alt küme (D27 adayı fallback DEĞİL) ayrı raporlanır.
  * Belirsizlik: soru kümeli eşleştirilmiş bootstrap (lab.stats.cluster_bootstrap, 10000, seed 42); model bazında
    McNemar (kesin); aileler içinde Holm.
"""
import random

from ..prompts import build_prompt, letters_for, prompt_hash
from ..stats import cluster_bootstrap, holm, mcnemar_exact

ARMS = ["B00", "F01", "D27C"]          # D27C = dondurulacak D27 adayı (öneri: D27v11)
OPTIONAL_ARMS = ["D22"]
N_BOOT = 10000
SEED = 42
PRIMARY_FAMILY = ["D27C-F01:total", "D27C-F01:applicable"]
SECONDARY_FAMILY = ["D27C-B00:total", "F01-B00:total", "D27C-B00:applicable", "F01-B00:applicable"]


def arm_prompts(q, blocks):
    """q: {"dataset", "input", "choices"}; blocks: {"F01": str, "D27C": str, ["D22": str]} → kol → prompt metni.
    B00 = build_prompt(B00); diğerleri STRUCT koşulu (blok boşsa birebir B00)."""
    out = {"B00": build_prompt(q["dataset"], q["input"], q["choices"], "B00")}
    for arm, blk in blocks.items():
        out[arm] = build_prompt(q["dataset"], q["input"], q["choices"], "STRUCT", q_block=blk)
    return out


def call_plan(questions, models, arms=ARMS, seed=2028):
    """Çağrı listesi: (model, question_id, arm, prompt_hash, reuse_of). Aynı prompt metni bir kez çağrılır.
    Sıra: her model için sorular seed'le karıştırılır; kol sırası soru başına döngüsel kaydırılır (dengeli)."""
    rng = random.Random(seed)
    plan = []
    for m in models:
        qs = sorted(questions, key=lambda q: q["question_id"])
        rng.shuffle(qs)
        for k, q in enumerate(qs):
            order = arms[k % len(arms):] + arms[:k % len(arms)]
            seen = {}
            for arm in order:
                h = prompt_hash(q["prompts"][arm])
                plan.append({"model": m, "question_id": q["question_id"], "arm": arm, "prompt_hash": h,
                             "reuse_of": seen.get(h)})
                seen.setdefault(h, arm)
    return plan


def simulate(questions, models, provider, arms=ARMS, seed=2028):
    """Maliyetsiz prova: yalnız ücretsiz (MockProvider) sağlayıcı. Dönüş: sonuç satırları (analyze girdisi)."""
    if getattr(provider, "paid", False):
        raise PermissionError("format_experiment.simulate ücretli sağlayıcıyla çalışmaz (ön kayıt + onay gerekli)")
    from ..common import parse_answer
    byq = {q["question_id"]: q for q in questions}
    rows, cache = [], {}
    for c in call_plan(questions, models, arms, seed):
        q = byq[c["question_id"]]
        key = (c["model"], c["prompt_hash"])
        if key not in cache:
            r = provider.complete(c["model"], q["prompts"][c["arm"]], {})
            cache[key] = parse_answer(r["content"], letters_for(q["dataset"]))
        pred = cache[key]
        rows.append({"question_id": c["question_id"], "model": c["model"], "arm": c["arm"],
                     "prompt_hash": c["prompt_hash"], "predicted": pred, "is_correct": pred == q["correct_letter"],
                     "applicable": q["applicable"], "reused": c["reuse_of"] is not None})
    return rows


def _pairs(rows, a, b, subset):
    by = {}
    for r in rows:
        if subset == "applicable" and not r["applicable"]:
            continue
        by.setdefault((r["question_id"], r["model"]), {})[r["arm"]] = r
    return [(f"Q:{q}", int(d[b]["is_correct"]), int(d[a]["is_correct"]), m) for (q, m), d in sorted(by.items())
            if a in d and b in d]


def compare(rows, a, b, subset="total"):
    """a − b (doğruluk puanı farkı). Boş girdi → null alanlar."""
    P = _pairs(rows, a, b, subset)
    empty = {"comparison": f"{a}-{b}:{subset}", "n_pairs": len(P), "n_questions": len({p[0] for p in P}),
             "acc_a_pct": None, "acc_b_pct": None, "delta_pp": None, "ci95": None, "mcnemar_p": None,
             "per_model": {}, "status": "not_run"}
    if not P:
        return empty
    bt = cluster_bootstrap([(c, x, y) for c, x, y, _ in P], n_boot=N_BOOT, seed=SEED)
    a_win = sum(1 for _, x, y, _ in P if y and not x)
    b_win = sum(1 for _, x, y, _ in P if x and not y)
    per = {}
    for m in sorted({p[3] for p in P}):
        pm = [p for p in P if p[3] == m]
        aw = sum(1 for _, x, y, _ in pm if y and not x)
        bw = sum(1 for _, x, y, _ in pm if x and not y)
        per[m] = {"n_pairs": len(pm), "a_only_correct": aw, "b_only_correct": bw,
                  "mcnemar_p": round(mcnemar_exact(bw, aw), 4)}
    return dict(empty, acc_a_pct=round(100 * sum(p[2] for p in P) / len(P), 1),
                acc_b_pct=round(100 * sum(p[1] for p in P) / len(P), 1), delta_pp=round(bt["delta_pp"], 1),
                ci95=[round(bt["ci_low"], 1), round(bt["ci_high"], 1)], a_only_correct=a_win, b_only_correct=b_win,
                mcnemar_p=round(mcnemar_exact(b_win, a_win), 4), per_model=per, status="computed")


def analyze(rows):
    """Ön kayıtlı analiz. rows boşsa her şey null + not_run."""
    comps = {}
    for fam in (PRIMARY_FAMILY, SECONDARY_FAMILY):
        for key in fam:
            pair, subset = key.split(":")
            a, b = pair.split("-")
            comps[key] = compare(rows, a, b, subset)
    out = {"comparisons": comps, "status": "computed" if rows else "not_run"}
    for name, fam in (("primary", PRIMARY_FAMILY), ("secondary", SECONDARY_FAMILY)):
        ps = {k: comps[k]["mcnemar_p"] for k in fam if comps[k]["mcnemar_p"] is not None}
        adj = holm(ps) if ps else {}
        for k in fam:
            comps[k]["holm_family"] = name
            comps[k]["mcnemar_p_holm"] = round(adj[k], 4) if k in adj else None
    return out


def mde_pp(n_pairs, p_discordant, z_alpha=1.959964, z_power=0.841621):
    """Kaba en küçük saptanabilir fark (eşleştirilmiş ikili, kümelenme YOK sayılır → iyimser)."""
    if not n_pairs or p_discordant is None:
        return None
    return round(100 * (z_alpha + z_power) * (p_discordant / n_pairs) ** 0.5, 1)
