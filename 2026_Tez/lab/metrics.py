"""
Yöntem değerlendirme motoru.

Eşleştirme: (soru, model, repeat_id) üzerinde yöntem sonucu ↔ B00 (baseline) sonucu.
api_error sonuçları eşleştirmeden ÇIKARILIR (modelin yanlış cevabı sayılmaz) ve ayrıca raporlanır.
parse_error / refusal modelin davranışıdır: yanlış sayılır, oranları ayrıca gösterilir.

  net_gain     = (fixed − broken) / evaluated_pairs
  repair_rate  = fixed / baseline_wrong        (payda 0 → None)
  damage_rate  = broken / baseline_correct     (payda 0 → None)
  macro_delta  = benchmark'lar arası ortalama doğruluk farkı (yüzde puan) — birincil sıralama metriği
"""
from collections import defaultdict

from .common import DATASET_ORDER
from .stats import cluster_bootstrap, holm, mcnemar_exact, wilson

BASE = "B00"


def _ratio(a, b):
    return a / b if b else None


def _pair_stats(pairs: list, method_rows: list) -> dict:
    n = len(pairs)
    fixed = sum(1 for _, b, m in pairs if not b and m)
    broken = sum(1 for _, b, m in pairs if b and not m)
    cc = sum(1 for _, b, m in pairs if b and m)
    ww = n - fixed - broken - cc
    base_c = cc + broken
    meth_c = cc + fixed
    attempted = len(method_rows)
    api = sum(1 for r in method_rows if r["error_kind"] == "api_error")
    ok_rows = [r for r in method_rows if r["error_kind"] != "api_error"]
    tok_in = [r["input_tokens"] for r in ok_rows if r.get("input_tokens") is not None]
    tok_out = [r["output_tokens"] for r in ok_rows if r.get("output_tokens") is not None]
    tok_rs = [r["reasoning_tokens"] for r in ok_rows if r.get("reasoning_tokens") is not None]
    cost = sum((r.get("cost_usd") or 0) for r in method_rows)
    boot = cluster_bootstrap([(q, int(b), int(m)) for q, b, m in pairs])
    return {
        "pairs": n,
        "baseline_accuracy": _ratio(base_c, n), "accuracy": _ratio(meth_c, n),
        "accuracy_ci": wilson(meth_c, n), "baseline_accuracy_ci": wilson(base_c, n),
        "delta_pp": (100 * (meth_c - base_c) / n) if n else None,
        "delta_ci": [boot["ci_low"], boot["ci_high"]],
        "fixed": fixed, "broken": broken, "correct_to_correct": cc, "wrong_to_wrong": ww,
        "net_gain": _ratio(fixed - broken, n),
        "repair_rate": _ratio(fixed, n - base_c), "damage_rate": _ratio(broken, base_c),
        "mcnemar_p": mcnemar_exact(broken, fixed) if n else None,
        "refusal_rate": _ratio(sum(r["error_kind"] == "refusal" for r in ok_rows), len(ok_rows)),
        "parse_error_rate": _ratio(sum(r["error_kind"] in ("parse_error", "length") for r in ok_rows), len(ok_rows)),
        "api_error_rate": _ratio(api, attempted), "api_errors": api,
        "input_tokens_mean": _ratio(sum(tok_in), len(tok_in)),
        "output_tokens_mean": _ratio(sum(tok_out), len(tok_out)),
        "reasoning_tokens_mean": _ratio(sum(tok_rs), len(tok_rs)),
        "total_cost_usd": cost,
        "cost_per_question": _ratio(cost, attempted),
    }


def evaluate(results: list, methods: list, expected: dict = None, base: str = BASE) -> dict:
    """
    results: store.results() kayıtları (B00 dahil). methods: değerlendirilecek yöntem kimlikleri.
    expected: {(qid, model)} beklenen eşleşme kümesi (eksik eşleşme sayımı için).
    """
    idx = {}
    for r in results:
        idx[(r["method_id"], r["question_id"], r["model"], r.get("repeat_id", 0))] = r
    base_rows = {k[1:]: v for k, v in idx.items() if k[0] == base}
    out = {"methods": {}, "base": base}
    pvals = {}
    for mid in methods:
        rows = [v for k, v in idx.items() if k[0] == mid]
        groups = defaultdict(lambda: {"pairs": [], "rows": []})
        missing = 0
        paired = set()
        for r in rows:
            key = (r["question_id"], r["model"], r.get("repeat_id", 0))
            for g in ("all", f"ds:{r['dataset']}", f"model:{r['model']}"):
                groups[g]["rows"].append(r)
            b = base_rows.get(key)
            if r["error_kind"] == "api_error" or b is None or b["error_kind"] == "api_error":
                missing += 1
                continue
            paired.add((r["question_id"], r["model"]))
            p = (r["question_id"], bool(b["is_correct"]), bool(r["is_correct"]))
            for g in ("all", f"ds:{r['dataset']}", f"model:{r['model']}"):
                groups[g]["pairs"].append(p)
        if expected is not None:                  # beklenen (soru, model) − eşleşen çiftler
            missing = len(set(expected) - paired)
        overall = _pair_stats(groups["all"]["pairs"], groups["all"]["rows"])
        by_ds = {g[3:]: _pair_stats(v["pairs"], v["rows"]) for g, v in groups.items() if g.startswith("ds:")}
        by_model = {g[6:]: _pair_stats(v["pairs"], v["rows"]) for g, v in groups.items() if g.startswith("model:")}
        ds_deltas = [by_ds[d]["delta_pp"] for d in DATASET_ORDER if d in by_ds and by_ds[d]["delta_pp"] is not None]
        model_deltas = [v["delta_pp"] for v in by_model.values() if v["delta_pp"] is not None]
        out["methods"][mid] = {
            **overall,
            "macro_delta_pp": sum(ds_deltas) / len(ds_deltas) if ds_deltas else None,
            "datasets_positive": sum(1 for d in ds_deltas if d > 0), "datasets_total": len(ds_deltas),
            "models_positive": sum(1 for d in model_deltas if d > 0), "models_total": len(model_deltas),
            "missing_pairs": missing,
            "by_dataset": by_ds, "by_model": by_model,
        }
        if overall["mcnemar_p"] is not None:
            pvals[mid] = overall["mcnemar_p"]
    for mid, p in holm(pvals).items():
        out["methods"][mid]["mcnemar_p_holm"] = p
    # Base ile karşılaştırılan yöntemlerin kendi aralarındaki fark: Dxx − C01 (NLP etkisi)
    if "C01" in out["methods"]:
        c01 = out["methods"]["C01"]
        for mid, m in out["methods"].items():
            if mid != "C01" and m["delta_pp"] is not None and c01["delta_pp"] is not None:
                m["delta_vs_c01_pp"] = m["delta_pp"] - c01["delta_pp"]
    return out


def rank(evaluation: dict, exclude=("C01",)) -> list:
    """Birincil: macro_delta_pp; eşitlikte net_gain, sonra düşük maliyet."""
    items = [(mid, m) for mid, m in evaluation["methods"].items() if mid not in exclude]
    items.sort(key=lambda x: (-(x[1]["macro_delta_pp"] if x[1]["macro_delta_pp"] is not None else -1e9),
                              -(x[1]["net_gain"] or 0), x[1]["total_cost_usd"]))
    return [mid for mid, _ in items]
