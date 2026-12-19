"""
Faz G6–G7 — deney tasarımı (G1/G2/G3) ve maliyet dry-run senaryoları A–D.

  python -m lab.phaseg.design [--methods D25 D22]

API çağrısı YOK ve DB'ye YAZMA YOK: manifest oluşturulmaz, deney kaydı açılmaz. Prompt'lar gerçek şablonla
(Enricher(None) — önbelleğe yazmadan) kurulur, istek anahtarları gerçek pipeline formülüyle hesaplanıp mevcut
lab_results ile karşılaştırılır (yeniden kullanılabilecek B00 sonuçları). Fiyatlar lab_model_prices son
anlık görüntüsünden; gözlenen çağrı maliyetleri aynı modellerin önceki koşularından (PE-175100 / 182430 / 221555).

Kullanıcı onayından sonra GERÇEK plan şu komutla açılır (dry-run, yine çağrı yapmaz):
  python -m lab.cli plan --phase G1 --methods <ID> --models openai/gpt-5.2 meta/llama-4-scout deepseek/deepseek-r1
"""
import argparse
import json
import math
import os
import random
from collections import Counter, defaultdict

from .. import config as C
from ..common import DATASET_ORDER, approx_tokens, sha256
from ..enrich import Enricher
from ..nlp import registry
from ..pipeline import CONTROL_TARGET, request_key
from ..pricing import cost_usd
from . import data as D

MODELS = ["openai/gpt-5.2", "meta/llama-4-scout", "deepseek/deepseek-r1"]
EMPIRICAL_EXPS = ("PE-20261206-175100", "PE-20261206-182430", "PE-20261206-221555")
SHORT = {"bigbench_abstract_narrative": "BB", "arn": "ARN", "morables": "MOR", "analobench": "ANB"}


def g2_proposal(dt, seed=42):
    """Dengeli doğrulama kümesi ÖNERİSİ — sampling.select('G2') ile aynı mantık, KAYDEDİLMEZ. Geliştirmede kullanılmış
    sorular hariç; strata mevcut 'original' doğruluğundan (yalnız seçim; NLP'ye gitmez)."""
    from .. import sampling
    excl = {p["question_id"] for m in sampling.G2_EXCLUDE_MANIFESTS for p in (dt.st.manifest(m) or [])}
    base = dt.st.baseline_accuracy()
    res = sampling.select(dt.st.questions(), base, "G2", seed, [], exclude=excl)
    avail = defaultdict(Counter)
    for q in dt.st.questions():
        if q["question_id"] not in excl and q["question_id"] in base:
            avail[SHORT[q["dataset"]]][sampling.stratum(base[q["question_id"]]["accuracy"])] += 1
    items = [{"question_id": i["question_id"], "dataset": SHORT[i["dataset"]], "stratum": i["stratum"]}
             for i in res["items"]]
    return items, {k: dict(v) for k, v in avail.items()}, res["fallbacks"], len(excl)


def empirical_costs(lab):
    per = defaultdict(list)
    for r in lab:
        if r["experiment_id"] in EMPIRICAL_EXPS and r["cost_usd"] is not None and r["model"] in MODELS:
            per[r["model"]].append(r["cost_usd"])
    out = {}
    for m, v in per.items():
        v = sorted(v)
        out[m] = {"n": len(v), "mean": sum(v) / len(v), "p95": v[int(0.95 * (len(v) - 1))], "max": v[-1]}
    return out


def build(Q, qids, conditions, models, cfg, repeat_id=0):
    enr = Enricher(None)
    reqs = []
    for qid in qids:
        q = Q[qid]
        for cond in conditions:
            m = registry.get(cond)
            b = enr.build(q, m.method_id)
            tgt = CONTROL_TARGET if m.is_control else b["target"]
            for model in models:
                gen = C.gen_config(cfg, model)
                gh = sha256(gen)
                reqs.append({"key": request_key(qid, model, m.method_id, m.version, tgt, b["prompt_hash"], gh, repeat_id),
                             "qid": qid, "model": model, "method": m.method_id, "in": approx_tokens(b["prompt"]),
                             "out": C.est_output(cfg, model), "fallback": bool(b.get("fallback")),
                             "extra": approx_tokens(b["prompt"]) - approx_tokens(enr.build(q, "B00")["prompt"])})
    return reqs


def scenario(name, Q, qids, methods, models, cfg, prices, emp, existing, include_b00, repeat_id, spent, total):
    conds = (["B00"] if include_b00 else []) + methods
    reqs = build(Q, qids, conds, models, cfg, repeat_id)
    if not include_b00:          # A/B: tarihsel (önbellek) B00 — yeniden kullanılabilirliği raporla
        b00 = build(Q, qids, ["B00"], models, cfg, 0)
        reuse = sum(1 for r in b00 if r["key"] in existing)
    else:
        reuse = None
    todo = [r for r in reqs if r["key"] not in existing]
    est = sum(cost_usd(prices[r["model"]], r["in"], r["out"]) for r in todo)
    emp_mean = sum(emp[r["model"]]["mean"] for r in todo)      # aynı modellerin önceki yalnız-cevap çağrı ortalaması
    upper = max(sum(emp[r["model"]]["p95"] for r in todo), 1.5 * max(est, emp_mean))
    fb = Counter(r["method"] for r in todo if r["fallback"] and r["method"] != "B00")
    return {"plan": name, "models": models, "n_questions": len(qids), "methods": methods,
            "conditions": conds, "repeat_id": repeat_id, "calls": len(todo),
            "method_calls": sum(1 for r in todo if r["method"] != "B00"),
            "b00_calls_new": sum(1 for r in todo if r["method"] == "B00"),
            "b00_cache_reusable": reuse, "b00_cache_needed": None if include_b00 else len(qids) * len(models),
            "input_tokens": sum(r["in"] for r in todo), "output_tokens": sum(r["out"] for r in todo),
            "avg_extra_tokens": {m: round(sum(r["extra"] for r in todo if r["method"] == m) /
                                         max(1, sum(1 for r in todo if r["method"] == m)), 1) for m in methods},
            "fallback_calls": dict(fb),
            "est_cost_tokens_usd": round(est, 4), "est_cost_empirical_usd": round(emp_mean, 4),
            "upper_usd": round(upper, 4), "remaining_after_upper_usd": round(total - spent - upper, 4)}


def run(methods=("D25", "D22")):
    cfg = C.load()
    dt = D.Data()
    Q = dt.questions()
    lab = dt.lab_results()
    existing = {r["request_key"] for r in lab if r["error_kind"] != "api_error"}
    prices = dt.st.latest_prices()
    emp = empirical_costs(lab)
    spent = dt.st.spent_usd()
    total = cfg["budget"]["development_total_max_usd"]
    hard = dt.manifest_ids(D.HARD_MANIFEST)
    g2, avail, g2_missing, n_excl = g2_proposal(dt)
    m1, m2 = list(methods)[0], list(methods)[1]
    plans = [
        scenario("A", Q, hard, [m1], MODELS, cfg, prices, emp, existing, False, 0, spent, total),
        scenario("B", Q, hard, [m1, m2], MODELS, cfg, prices, emp, existing, False, 0, spent, total),
        scenario("C", Q, hard, [m1], MODELS, cfg, prices, emp, existing, True, 1, spent, total),
        scenario("D", Q, [x["question_id"] for x in g2], [m1], MODELS, cfg, prices, emp, existing, True, 1, spent, total),
    ]
    # G3: DB dışı kaynak havuzları (repoda); BIG-bench kaynak dosyası repoda yok
    g3 = {"ARN": {"source_items": 1095, "in_db": 100}, "MOR": {"source_items": 709, "in_db": 100},
          "ANB(T1-S10)": {"source_items": 340, "in_db": 100}, "BB": {"source_items": None, "in_db": 100}}
    res = {"spent_usd": round(spent, 4), "total_budget_usd": total, "remaining_usd": round(total - spent, 4),
           "empirical_costs": emp, "prices": {m: prices[m] for m in MODELS}, "plans": plans,
           "g1": {"n": len(hard), "ids": hard}, "g2": {"proposal": g2, "available_by_stratum": avail,
                                                       "missing": g2_missing, "excluded_dev": n_excl}, "g3": g3}
    os.makedirs(D.OUTDIR, exist_ok=True)
    p = os.path.join(D.OUTDIR, "g6_design_cost.json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1, default=str)
    print(f"→ {p}")
    for x in plans:
        print(x["plan"], x["calls"], x["est_cost_empirical_usd"], x["upper_usd"], x["b00_cache_reusable"])
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(prog="lab.phaseg.design")
    ap.add_argument("--methods", nargs=2, default=["D25", "D22"])
    a = ap.parse_args(argv)
    run(a.methods)


if __name__ == "__main__":
    main()
