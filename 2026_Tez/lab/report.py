"""
Faz raporu ve öneri (recommendation) motoru. Kararlar OTOMATİK UYGULANMAZ:
rapor öneriyi ve kullanılan kuralları yazar, sonraki faz `approve` ile kullanıcı onayı bekler.

Kurallar (rules alanında loglanır):
  R1  teknik eleme: parse/format hata oranı > %10 veya API hata oranı > %10 → elenir
  R2  sıralama: benchmark macro-average doğruluk farkı (pp), eşitlikte net kazanım, sonra düşük maliyet
  R3  Faz 1: en iyi 3 yöntem önerilir; 3. ile arası ≤ tie_margin olanlar 'belirsiz' (eleme yok; +10 soru önerisi)
  R4  Faz 2: kazanım ≥2 benchmark ve ≥1 modelde pozitif mi kontrol edilir; ≤ tie_margin farkta düşük token tercih
  R5  Faz 1–3'te istatistiksel anlamlılık şartı aranmaz (development); Faz 3 sonuçları nihai kanıt değildir
"""
from .common import DATASET_ORDER
from .metrics import evaluate, rank
from .pipeline import build_requests

TOP_K = {"1": 3, "2": 1, "3": 1, "C1": 1}
NEXT = {"1": "2", "2": "3", "3": "4", "C1": "C3"}


def collect(store, cfg, experiment: dict) -> tuple:
    """Deneyin manifesti × modeller × koşullar için GEÇERLİ (aynı prompt/gen/sürüm) sonuçları toplar."""
    conf = experiment["config"]
    items = store.manifest(experiment["manifest_id"])
    reqs = build_requests(store, cfg, items, conf["models"], conf["conditions"], conf["target"],
                          conf.get("repeat_id", 0))
    keys = {r["request_key"] for r in reqs}
    rows = [r for r in store.results(question_ids=[i["question_id"] for i in items], models=conf["models"],
                                     methods=conf["conditions"]) if r["request_key"] in keys]
    expected = {(i["question_id"], m) for i in items for m in conf["models"]}
    return rows, expected, reqs


def phase_report(store, cfg, experiment_id: str, tie_margin_pp: float = None) -> dict:
    exp = store.experiment(experiment_id)
    rows, expected, reqs = collect(store, cfg, exp)
    conf = exp["config"]
    methods = [c for c in conf["conditions"] if c != "B00"]
    ev = evaluate(rows, methods, expected)
    phase = exp["phase"]
    n_pairs = len(expected)
    tie = tie_margin_pp if tie_margin_pp is not None else round(200 / max(n_pairs, 1), 2)  # ≈ 2 soru-model farkı
    rules, eliminated, flags = [], {}, {}
    for mid, m in ev["methods"].items():
        if (m["parse_error_rate"] or 0) > 0.10:
            eliminated[mid] = f"R1 parse/format hata oranı {m['parse_error_rate']:.0%}"
        elif (m["api_error_rate"] or 0) > 0.10:
            eliminated[mid] = f"R1 API hata oranı {m['api_error_rate']:.0%}"
    ranking = [mid for mid in rank(ev) if mid not in eliminated]
    k = TOP_K.get(phase, 1)
    recommended = ranking[:k]
    uncertain = []
    if len(ranking) > k and recommended:
        cut = ev["methods"][recommended[-1]]["macro_delta_pp"] or 0
        uncertain = [mid for mid in ranking[k:] if abs((ev["methods"][mid]["macro_delta_pp"] or 0) - cut) <= tie]
    for mid in ranking:
        m = ev["methods"][mid]
        f = []
        if m["datasets_total"] and m["datasets_positive"] < min(2, m["datasets_total"]):
            f.append("kazanım <2 benchmark'ta pozitif")
        if m["models_total"] and m["models_positive"] == 0:
            f.append("hiçbir modelde pozitif değil")
        if (m["damage_rate"] or 0) > (m["repair_rate"] or 0):
            f.append("bozma oranı onarma oranından yüksek")
        flags[mid] = f
    rules = [
        "R1 teknik eleme: parse/format > %10 veya API hata > %10",
        "R2 sıralama: macro_delta_pp ↓, net_gain ↓, maliyet ↑",
        f"R3/R4 ilk {k} öneri; eşik farkı ≤ {tie} pp olanlar 'belirsiz' (elenmez, +10 soru önerilir)",
        "R5 Faz 1–3 development sonucudur; anlamlılık şartı yok, nihai kanıt değildir",
    ]
    status = {
        "planned": len(reqs), "results": len(rows),
        "api_errors": sum(1 for r in rows if r["error_kind"] == "api_error"),
        "cost_usd": sum((r.get("cost_usd") or 0) for r in rows),
    }
    rep = {"experiment_id": experiment_id, "phase": phase, "manifest_id": exp["manifest_id"],
           "models": conf["models"], "target": conf["target"], "status": status,
           "evaluation": ev, "ranking": ranking, "recommended": recommended, "uncertain": uncertain,
           "eliminated": eliminated, "flags": flags, "rules": rules, "tie_margin_pp": tie,
           "next_phase": NEXT.get(phase),
           "approve_command": (f"python -m lab.cli approve --phase {NEXT.get(phase)} --methods "
                               f"{' '.join(recommended)} --by <ad>") if recommended and NEXT.get(phase) else None}
    store.save_report("phase_report", rep, phase=phase, experiment_id=experiment_id)
    return rep


def _f(x, d=1, pct=False, sign=False):
    if x is None:
        return "—"
    if pct:
        return f"{100 * x:.{d}f}%"
    return f"{x:+.{d}f}" if sign else f"{x:.{d}f}"


def to_markdown(rep: dict) -> str:
    ev = rep["evaluation"]["methods"]
    st = rep["status"]
    L = [f"# Faz {rep['phase']} raporu — {rep['experiment_id']}", "",
         f"Manifest: `{rep['manifest_id']}` · Modeller: {', '.join(rep['models'])} · Hedef: `{rep['target']}`",
         f"Sonuç: {st['results']}/{st['planned']} · API hatası: {st['api_errors']} · Maliyet: ${st['cost_usd']:.4f}",
         "", "> Development örneklemi zor sorulara ağırlık verir; doğruluklar benchmark geneli değildir.", "",
         "## Yöntem sıralaması", "",
         "| # | Yöntem | Macro Δ (pp) | Δ (pp) [%95 CI] | Δ vs C01 | Base acc | Yöntem acc | Fixed | Broken | Net gain | Repair | Damage | Parse hata | Token in/out | Maliyet |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    order = rep["ranking"] + [m for m in ev if m not in rep["ranking"]]
    for i, mid in enumerate(order, 1):
        m = ev[mid]
        ci = m["delta_ci"]
        L.append(f"| {i} | {mid}{' ⭐' if mid in rep['recommended'] else ''}{' ❌' if mid in rep['eliminated'] else ''} | "
                 f"{_f(m['macro_delta_pp'], sign=True)} | {_f(m['delta_pp'], sign=True)} [{_f(ci[0])}, {_f(ci[1])}] | "
                 f"{_f(m.get('delta_vs_c01_pp'), sign=True)} | {_f(m['baseline_accuracy'], pct=True)} | "
                 f"{_f(m['accuracy'], pct=True)} | {m['fixed']} | {m['broken']} | {_f(m['net_gain'], 3)} | "
                 f"{_f(m['repair_rate'], pct=True)} | {_f(m['damage_rate'], pct=True)} | "
                 f"{_f(m['parse_error_rate'], pct=True)} | {_f(m['input_tokens_mean'], 0)}/{_f(m['output_tokens_mean'], 0)} | "
                 f"${m['total_cost_usd']:.4f} |")
    L += ["", "## Benchmark × yöntem (Δ pp)", "",
          "| Yöntem | " + " | ".join(DATASET_ORDER) + " |", "|---|" + "---|" * len(DATASET_ORDER)]
    for mid in order:
        bd = ev[mid]["by_dataset"]
        L.append(f"| {mid} | " + " | ".join(_f(bd[d]["delta_pp"], sign=True) if d in bd else "—"
                                            for d in DATASET_ORDER) + " |")
    models = sorted({mm for m in ev.values() for mm in m["by_model"]})
    L += ["", "## Model × yöntem (Δ pp)", "", "| Yöntem | " + " | ".join(models) + " |",
          "|---|" + "---|" * len(models)]
    for mid in order:
        bm = ev[mid]["by_model"]
        L.append(f"| {mid} | " + " | ".join(_f(bm[x]["delta_pp"], sign=True) if x in bm else "—" for x in models) + " |")
    L += ["", "## Öneri", ""]
    L.append(f"- Önerilen: **{', '.join(rep['recommended']) or '—'}**")
    if rep["uncertain"]:
        L.append(f"- Belirsiz (eşik ±{rep['tie_margin_pp']} pp): {', '.join(rep['uncertain'])} → hemen elemeyin; "
                 "+10 soruluk tie-breaker önerilir")
    for mid, why in rep["eliminated"].items():
        L.append(f"- Elenen: {mid} — {why}")
    for mid, fl in rep["flags"].items():
        if fl:
            L.append(f"- Uyarı {mid}: {'; '.join(fl)}")
    L += ["", "Kurallar:"] + [f"- {r}" for r in rep["rules"]]
    if rep["approve_command"]:
        L += ["", "Onay (kullanıcı kararı):", "", f"```\n{rep['approve_command']}\n```"]
    return "\n".join(L) + "\n"

