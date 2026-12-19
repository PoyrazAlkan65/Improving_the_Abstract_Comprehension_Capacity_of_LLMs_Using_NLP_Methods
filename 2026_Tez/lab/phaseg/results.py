"""
Faz G ücretli koşularının ÖN KAYITLI analizi (docs/reports/phaseG_preregistration_TR.md).
Yalnız okur (lab_results, lab_samples, questions); hiçbir tabloya yazmaz. API çağrısı yok.
    python -m lab.phaseg.results [--g1 PG1-...] [--g2 PG2-...]
"""
import argparse
import json
import os
from collections import Counter, defaultdict

from ..stats import cluster_bootstrap, holm, mcnemar_exact
from .. import sampling
from . import data as D
from .g0 import SHORT, category, _flip_stats
from .data import tr

G1 = "PG1-20261219-002935"
G2 = "PG2-20261219-002951"
G3 = "PG3-20261219-012853"
MODELS = {"openai/gpt-5.2": "GPT-5.2", "meta/llama-4-scout": "Llama-4-Scout", "deepseek/deepseek-r1": "R1"}
N_BOOT = 10000
CAT_TR = {"Statistically supported improvement": "İstatistiksel olarak desteklenen iyileşme",
          "Positive but inconclusive": "Pozitif ama sonuçsuz", "Inconclusive": "Sonuçsuz",
          "Negative but inconclusive": "Negatif ama sonuçsuz",
          "Statistically supported degradation": "İstatistiksel olarak desteklenen bozulma"}


def compare(pairs):
    """pairs: [(qid, base_ok, meth_ok, cost_meth)] → özet."""
    if not pairs:
        return None
    bt = cluster_bootstrap([(q, int(b), int(m)) for q, b, m, _ in pairs], n_boot=N_BOOT)
    fixed = sum(1 for _, b, m, _ in pairs if not b and m)
    broken = sum(1 for _, b, m, _ in pairs if b and not m)
    cost = sum(c or 0 for *_, c in pairs)
    net = fixed - broken
    return {"n": len(pairs), "n_questions": len({p[0] for p in pairs}),
            "acc_base_pct": round(100 * sum(p[1] for p in pairs) / len(pairs), 1),
            "acc_method_pct": round(100 * sum(p[2] for p in pairs) / len(pairs), 1),
            "delta_pp": round(bt["delta_pp"], 1), "ci": [round(bt["ci_low"], 1), round(bt["ci_high"], 1)],
            "fixed": fixed, "broken": broken, "net_corrected": net, "mcnemar_p": mcnemar_exact(broken, fixed),
            "category": category(bt["delta_pp"], bt["ci_low"], bt["ci_high"]),
            "method_cost_usd": round(cost, 4),
            "cost_per_net_correction_usd": round(cost / net, 4) if net > 0 else None}


def _routing(dt, qids):
    """D25 kararı yeniden hesaplanır (deterministik, yalnız metin + seçenek metni)."""
    from ..nlp import registry
    m = registry.get("D25")
    Q = {q["question_id"]: q for q in dt.st.questions(ids=list(qids))}
    out = {}
    for qid in qids:
        o = m.enrich_pair(Q[qid]["input"], Q[qid]["choices"])
        out[qid] = {"selected": o["routing"]["selected_method"], "rule": o["routing"]["applied_rule"] or "none"}
    return out


def analyse(dt, eid, family_label, b00_old=None):
    rows = [r for r in dt.lab_results() if r["experiment_id"] == eid]
    if not rows:
        return None
    Q = {q["question_id"]: q for q in dt.st.questions(ids=sorted({r["question_id"] for r in rows}))}   # G3: lab_questions
    rep = Counter(r["repeat_id"] for r in rows).most_common(1)[0][0]
    base = {(r["question_id"], r["model"]): r for r in rows if r["method_id"] == "B00"}
    methods = sorted({r["method_id"] for r in rows} - {"B00"}, key=lambda m: (m != "D25", m))
    api_err = sum(1 for r in rows if r["error_kind"] == "api_error")
    invalid = Counter(r["method_id"] for r in rows if (r["predicted"] or "?") in ("?", "") and r["error_kind"] != "api_error")
    strata = {}
    if eid == G2:
        st = {p["question_id"]: p for p in (dt.st.manifest("phaseG2_seed42_v1") or [])}
        strata = {q: (st[q].get("info", {}) or {}).get("target_stratum", st[q]["stratum"]) for q in st}
    route = _routing(dt, sorted({r["question_id"] for r in rows})) if "D25" in methods else {}

    res = {"experiment_id": eid, "family": family_label, "repeat_id": rep, "n_questions": len({r['question_id'] for r in rows}),
           "calls": len(rows), "api_errors": api_err, "invalid_answers": dict(invalid),
           "cost_usd": round(sum(r["cost_usd"] or 0 for r in rows), 4), "methods": {}}
    for m in methods:
        mr = [r for r in rows if r["method_id"] == m and r["error_kind"] != "api_error"]
        P, Papplied, Pfb, by_model, by_ds, by_str, by_rule = [], [], [], defaultdict(list), defaultdict(list), defaultdict(list), defaultdict(list)
        fb_n = 0
        for r in mr:
            b = base.get((r["question_id"], r["model"]))
            if b is None or b["error_kind"] == "api_error":
                continue
            t = (r["question_id"], bool(b["is_correct"]), bool(r["is_correct"]), r["cost_usd"])
            P.append(t)
            fb = r["prompt_hash"] == b["prompt_hash"]          # prompt B00 ile birebir aynı → fallback
            (Pfb if fb else Papplied).append(t)
            fb_n += fb
            by_model[MODELS.get(r["model"], r["model"])].append(t)
            by_ds[SHORT[Q[r["question_id"]]["dataset"]]].append(t)
            if strata:
                by_str[strata.get(r["question_id"], "?")].append(t)
            if route:
                by_rule[route[r["question_id"]]["selected"]].append(t)
        res["methods"][m] = {
            "all": compare(P), "applied": compare(Papplied), "fallback": compare(Pfb),
            "fallback_calls": fb_n, "fallback_questions": len({t[0] for t in Pfb}),
            "same_answer_as_b00_pct": round(100 * sum(1 for r in mr if base.get((r["question_id"], r["model"])) and
                                                    r["predicted"] == base[(r["question_id"], r["model"])]["predicted"]) / max(len(mr), 1), 1),
            "by_model": {k: compare(v) for k, v in sorted(by_model.items())},
            "by_dataset": {k: compare(v) for k, v in sorted(by_ds.items())},
            "by_stratum": {k: compare(v) for k, v in sorted(by_str.items())},
            "by_d25_route": {k: compare(v) for k, v in sorted(by_rule.items())} if m == "D25" else {}}
    adj = holm({m: v["all"]["mcnemar_p"] for m, v in res["methods"].items() if v["all"]})
    for m, v in res["methods"].items():
        if v["all"]:
            v["all"]["mcnemar_p_holm"] = adj[m]
    # fallback sorularında yöntem prompt'u = B00 prompt'u → aynı prompt'un eşzamanlı ikinci çekilişi (gürültü)
    fb_pairs = []
    for m in methods:
        for r in rows:
            if r["method_id"] == m:
                b = base.get((r["question_id"], r["model"]))
                if b and r["prompt_hash"] == b["prompt_hash"] and r["error_kind"] != "api_error":
                    fb_pairs.append((r["question_id"], r["model"], b["predicted"], bool(b["is_correct"]),
                                     r["predicted"], bool(r["is_correct"])))
    res["noise_same_prompt_concurrent"] = _flip_stats(fb_pairs) if fb_pairs else None
    if b00_old:
        old = {(r["question_id"], r["model"]): r for r in dt.lab_results() if r["method_id"] == "B00"
               and r["repeat_id"] == 0 and r["error_kind"] != "api_error" and r["experiment_id"] in b00_old}
        pp = [(q, mdl, old[(q, mdl)]["predicted"], bool(old[(q, mdl)]["is_correct"]), b["predicted"], bool(b["is_correct"]))
              for (q, mdl), b in base.items() if (q, mdl) in old and b["error_kind"] != "api_error"]
        res["noise_b00_old_vs_new"] = _flip_stats(pp) if pp else None
        # tarihsel B00'a karşı (Plan A tarzı) — yalnız karşılaştırma amaçlı, birincil değil
        res["vs_historical_b00"] = {}
        for m in methods:
            pr = [(r["question_id"], bool(old[(r["question_id"], r["model"])]["is_correct"]), bool(r["is_correct"]), r["cost_usd"])
                  for r in rows if r["method_id"] == m and (r["question_id"], r["model"]) in old and r["error_kind"] != "api_error"]
            res["vs_historical_b00"][m] = compare(pr)
    solved = defaultdict(set)
    for r in rows:
        if r["is_correct"]:
            solved[r["method_id"]].add(r["question_id"])
    res["unsolved_questions"] = {m: res["n_questions"] - len(solved[m]) for m in ["B00"] + methods}
    return res


def _cmp_row(name, c, holm_p=True):
    if not c:
        return f"| {name} | — | — | — | — | — | — | — | — |"
    return (f"| {name} | {c['n']} | %{tr(c['acc_base_pct'])} → %{tr(c['acc_method_pct'])} | **{tr(c['delta_pp'])}** "
            f"[{tr(c['ci'][0])}, {tr(c['ci'][1])}] | {c['fixed']} / {c['broken']} ({c['net_corrected']:+d}) | "
            f"{tr(c['mcnemar_p'], 3)} | {tr(c.get('mcnemar_p_holm'), 3) if holm_p else '—'} | {CAT_TR[c['category']]} | "
            f"{('$' + tr(c['cost_per_net_correction_usd'], 3)) if c['cost_per_net_correction_usd'] else '—'} |")


HDR = ("| Koşul | n | Doğruluk B00 → yöntem | Δ puan [%95 GA] | Düzelen / bozulan (net) | McNemar p | Holm p | Kategori | "
       "Net düzeltme başına maliyet |\n|---|---|---|---|---|---|---|---|---|")


def report(r1, r2):
    L = ["# Faz G — Ücretli koşu sonuçları (ön kayıtlı analiz)", "",
         "Ön kayıt: `docs/reports/phaseG_preregistration_TR.md` (koşudan önce commit edildi). Analiz: `python -m lab.phaseg.results`. "
         f"Soru-kümeli bootstrap {N_BOOT} yeniden örnekleme; McNemar kesin; Holm her deney ailesi içinde. Kategori, bootstrap GA'ya göre "
         "5'li tamamlayıcı sınıflamadır. Mevcut `lab.verdict` kararları ayrıca panelde (`/lab/methods`).", ""]
    for r, title in ((r2, "G2 — Dengeli doğrulama (birincil hipotez H1: D25 > B00)"), (r1, "G1 — Tanısal zor küme (35 soru)")):
        if not r:
            continue
        L += [f"## {title}", "",
              f"Deney `{r['experiment_id']}` · {r['n_questions']} soru × 3 model · {r['calls']} çağrı · API hatası {r['api_errors']} · "
              f"harcama **${tr(r['cost_usd'], 3)}** · repeat {r['repeat_id']} (B00 aynı anda çekildi).", "",
              "### Bütün sorular (birincil)", "", HDR]
        for m, v in r["methods"].items():
            L.append(_cmp_row(m, v["all"]))
        L += ["", "### Yalnız yöntemin uygulandığı sorular (betimsel; seçim yanlılığı uyarısı)", "", HDR]
        for m, v in r["methods"].items():
            L.append(_cmp_row(f"{m} (fallback {v['fallback_questions']} soru)", v["applied"], holm_p=False))
        L += ["", "### Model bazında Δ (puan) [%95 GA]", "", "| Koşul | " + " | ".join(MODELS.values()) + " |",
              "|---|" + "---|" * len(MODELS)]
        for m, v in r["methods"].items():
            L.append(f"| {m} | " + " | ".join(
                (f"{tr(c['delta_pp'])} [{tr(c['ci'][0])}, {tr(c['ci'][1])}]" if (c := v["by_model"].get(k)) else "—")
                for k in MODELS.values()) + " |")
        L += ["", "### Benchmark bazında Δ (puan)", "", "| Koşul | BB | ARN | MOR | ANB |", "|---|---|---|---|---|"]
        for m, v in r["methods"].items():
            L.append(f"| {m} | " + " | ".join((f"{tr(c['delta_pp'])} (n={c['n']})" if (c := v["by_dataset"].get(k)) else "—")
                                             for k in ("BB", "ARN", "MOR", "ANB")) + " |")
        if any(v["by_stratum"] for v in r["methods"].values()):
            L += ["", "### Zorluk stratumu bazında (B00 → yöntem doğruluğu, Δ)", "", "| Koşul | kolay | orta | zor |", "|---|---|---|---|"]
            for m, v in r["methods"].items():
                L.append(f"| {m} | " + " | ".join(
                    (f"%{tr(c['acc_base_pct'])} → %{tr(c['acc_method_pct'])} ({tr(c['delta_pp'])})" if (c := v["by_stratum"].get(k)) else "—")
                    for k in ("easy", "medium", "hard")) + " |")
        d25 = r["methods"].get("D25")
        if d25 and d25["by_d25_route"]:
            L += ["", "### D25 — seçilen yönteme göre alt gruplar (betimsel)", "", "| Seçilen | n | B00 → D25 | Δ | düzelen / bozulan |", "|---|---|---|---|---|"]
            for k, c in d25["by_d25_route"].items():
                L.append(f"| {k} | {c['n']} | %{tr(c['acc_base_pct'])} → %{tr(c['acc_method_pct'])} | {tr(c['delta_pp'])} | {c['fixed']} / {c['broken']} |")
        L += ["", "### Diğer ölçüler", "",
              "| Koşul | B00 ile aynı cevap | Hiçbir modelin çözemediği soru | Geçersiz cevap |", "|---|---|---|---|"]
        L.append(f"| B00 | — | {r['unsolved_questions'].get('B00')} / {r['n_questions']} | {r['invalid_answers'].get('B00', 0)} |")
        for m, v in r["methods"].items():
            L.append(f"| {m} | %{tr(v['same_answer_as_b00_pct'])} | {r['unsolved_questions'].get(m)} / {r['n_questions']} | {r['invalid_answers'].get(m, 0)} |")
        nz = r.get("noise_same_prompt_concurrent")
        if nz:
            L += ["", f"**Eşzamanlı gürültü (fallback soruları, yöntem prompt'u = B00 prompt'u):** {nz['n_pairs']} çift, cevap değişimi "
                      f"%{tr(nz['flip_rate_pct'])} [{tr(nz['flip_ci'][0])}, {tr(nz['flip_ci'][1])}], doğruluk farkı {tr(nz['acc_diff_pp'])} "
                      f"[{tr(nz['acc_diff_ci'][0])}, {tr(nz['acc_diff_ci'][1])}] puan."]
        no = r.get("noise_b00_old_vs_new")
        if no:
            L += ["", f"**Eski B00 (2026-12-06, repeat 0) ↔ yeni B00 (repeat 1):** {no['n_pairs']} çift, değişim %{tr(no['flip_rate_pct'])} "
                      f"[{tr(no['flip_ci'][0])}, {tr(no['flip_ci'][1])}]; doğruluk %{tr(no['acc_a_pct'])} → %{tr(no['acc_b_pct'])} "
                      f"(Δ {tr(no['acc_diff_pp'])} [{tr(no['acc_diff_ci'][0])}, {tr(no['acc_diff_ci'][1])}]); D→Y {no['correct_to_incorrect']}, "
                      f"Y→D {no['incorrect_to_correct']}, Y→Y' {no['incorrect_to_different_incorrect']}."]
            L += ["", "Tarihsel B00'a göre (Plan A tarzı; yalnız karşılaştırma, birincil DEĞİL):", "", HDR]
            for m, c in r["vs_historical_b00"].items():
                L.append(_cmp_row(m, c, holm_p=False))
        L.append("")
    return "\n".join(L)


def _pairs(dt, eid, method, dataset=None):
    rows = [r for r in dt.lab_results() if r["experiment_id"] == eid and r["error_kind"] != "api_error"]
    Q = {q["question_id"]: q for q in dt.st.questions(ids=sorted({r["question_id"] for r in rows}))}
    base = {(r["question_id"], r["model"]): r for r in rows if r["method_id"] == "B00"}
    return [(f"{eid}:{r['question_id']}", bool(base[(r["question_id"], r["model"])]["is_correct"]), bool(r["is_correct"]),
             r["cost_usd"]) for r in rows if r["method_id"] == method and (r["question_id"], r["model"]) in base
            and (dataset is None or SHORT[Q[r["question_id"]]["dataset"]] == dataset)]


def g3_confirmatory(dt, eid=G3):
    """Ön kayıt (phaseG3_preregistration_TR.md): H1 tüm G3, H2 MORABLES; Holm (2 test); karar kuralı."""
    h = {"H1": compare(_pairs(dt, eid, "D22")), "H2": compare(_pairs(dt, eid, "D22", "MOR"))}
    if not h["H1"]:
        return None
    adj = holm({k: v["mcnemar_p"] for k, v in h.items() if v})
    for k, v in h.items():
        if not v:
            continue
        v["mcnemar_p_holm"] = adj[k]
        a, b = v["ci"][0] > 0, adj[k] < 0.05
        v["decision"] = ("Doğrulandı" if a and b else "Kısmi destek" if a else
                         "Pozitif ama sonuçsuz" if v["delta_pp"] > 0 else "Doğrulanmadı")
    comb = compare(_pairs(dt, G2, "D22") + _pairs(dt, eid, "D22"))
    comb_mor = compare(_pairs(dt, G2, "D22", "MOR") + _pairs(dt, eid, "D22", "MOR"))
    return {"hypotheses": h, "g2_plus_g3_descriptive": comb, "g2_plus_g3_morables_descriptive": comb_mor}


def g3_report(r3, conf):
    L = ["", "## G3 — Bağımsız D22 doğrulaması (ön kayıt: `phaseG3_preregistration_TR.md`)", "",
         f"Deney `{r3['experiment_id']}` · {r3['n_questions']} yeni soru × 3 model · {r3['calls']} çağrı · API hatası "
         f"{r3['api_errors']} · harcama **${tr(r3['cost_usd'], 3)}**.", "",
         "### Doğrulayıcı hipotezler (Holm, 2 test)", "",
         "| Hipotez | n | Doğruluk B00 → D22 | Δ puan [%95 GA] | Düzelen / bozulan (net) | McNemar p | Holm p | Ön kayıtlı karar |",
         "|---|---|---|---|---|---|---|---|"]
    for k, lab in (("H1", "H1: G3 tümü"), ("H2", "H2: MORABLES")):
        c = conf["hypotheses"][k]
        L.append(f"| {lab} | {c['n']} | %{tr(c['acc_base_pct'])} → %{tr(c['acc_method_pct'])} | **{tr(c['delta_pp'])}** "
                 f"[{tr(c['ci'][0])}, {tr(c['ci'][1])}] | {c['fixed']} / {c['broken']} ({c['net_corrected']:+d}) | "
                 f"{tr(c['mcnemar_p'], 3)} | {tr(c['mcnemar_p_holm'], 3)} | **{c['decision']}** |")
    m = r3["methods"]["D22"]
    L += ["", "### İkincil / keşifsel (karar vermez)", "", HDR,
          _cmp_row(f"Uygulanan sorular (fallback {m['fallback_questions']} soru)", m["applied"], holm_p=False),
          _cmp_row("Fallback soruları (prompt = B00)", m["fallback"], holm_p=False)]
    for k, c in m["by_model"].items():
        L.append(_cmp_row(f"Model: {k}", c, holm_p=False))
    for k, c in m["by_dataset"].items():
        L.append(_cmp_row(f"Benchmark: {k}", c, holm_p=False))
    for k, lab in (("g2_plus_g3_descriptive", "G2 + G3 birleşik (betimsel)"),
                   ("g2_plus_g3_morables_descriptive", "G2 + G3 MORABLES (betimsel)")):
        L.append(_cmp_row(lab, conf[k], holm_p=False))
    nz = r3.get("noise_same_prompt_concurrent")
    if nz:
        L += ["", f"Eşzamanlı gürültü (fallback soruları): {nz['n_pairs']} çift, cevap değişimi %{tr(nz['flip_rate_pct'])} "
                  f"[{tr(nz['flip_ci'][0])}, {tr(nz['flip_ci'][1])}], doğruluk farkı {tr(nz['acc_diff_pp'])} puan. "
                  f"D22'de B00 ile aynı cevap: %{tr(m['same_answer_as_b00_pct'])}. Hiçbir modelin çözemediği soru: B00 "
                  f"{r3['unsolved_questions'].get('B00')} → D22 {r3['unsolved_questions'].get('D22')} / {r3['n_questions']}."]
    return "\n".join(L) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--g1", default=G1)
    ap.add_argument("--g2", default=G2)
    ap.add_argument("--g3", default=G3)
    a = ap.parse_args(argv)
    dt = D.Data()
    old = {"PE-20261206-182430", "PE-20261206-175100", "PE-20261206-221555"}
    r1 = analyse(dt, a.g1, "G1", b00_old=old)
    r2 = analyse(dt, a.g2, "G2")
    r3 = analyse(dt, a.g3, "G3")
    conf = g3_confirmatory(dt, a.g3) if r3 else None
    os.makedirs(D.OUTDIR, exist_ok=True)
    with open(os.path.join(D.OUTDIR, "g8_results.json"), "w", encoding="utf-8") as f:
        json.dump({"G1": r1, "G2": r2, "G3": r3, "G3_confirmatory": conf}, f, ensure_ascii=False, indent=1, default=str)
    txt = report(r1, r2) + (g3_report(r3, conf) if r3 and conf else "")
    print("→", D.write_md("phaseG_results_TR.md", txt))
    if conf:
        print({k: (v["delta_pp"], v["ci"], round(v["mcnemar_p_holm"], 4), v["decision"]) for k, v in conf["hypotheses"].items()})
    for r in (r1, r2, r3):
        if r:
            print(r["experiment_id"], r["cost_usd"], {m: (v["all"]["delta_pp"], v["all"]["ci"], v["all"]["fixed"], v["all"]["broken"],
                                                       round(v["all"]["mcnemar_p_holm"], 3)) for m, v in r["methods"].items()})


if __name__ == "__main__":
    main()
