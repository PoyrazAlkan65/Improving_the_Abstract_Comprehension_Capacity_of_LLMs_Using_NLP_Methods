"""
PHASE 0 — Offline NLP Validation (API çağrısı YOK).

Tüm sorularda (varsayılan 400) her NLP yöntemini çalıştırır ve ölçer:
  NLP hata oranı, annotation coverage, annotation sayısı, token artışı (B00 ve C01 prompt'una göre),
  işleme gecikmesi (medyan / p95), boş annotation oranı, olumsuzluk korunumu,
  orijinal metin korunumu, span doğruluğu, uyarı türleri.
Benchmark × yöntem başına örnek prompt'lar üretir.
"""
import re
import statistics
import time
from collections import Counter, defaultdict

from .common import DATASET_ORDER, approx_tokens, label
from .enrich import Enricher
from .nlp import registry
from .nlp.base import negations, parse

NEG_MARK = re.compile(r"NEGATION|Negation=|negation=|^Negations:", re.M)
NEG_AWARE = {"D06", "D07-rb", "D08", "D09", "D10"}


def _pct(xs, p):
    if not xs:
        return None
    xs = sorted(xs)
    k = min(len(xs) - 1, max(0, int(round(p / 100 * (len(xs) - 1)))))
    return xs[k]


def _span_errors(text: str, annotations: list) -> int:
    """Tek token referanslarının (cue/word/predicate) ofsetleri metinle birebir eşleşmeli."""
    bad = 0
    for a in annotations:
        for k in ("cue", "word", "predicate"):
            r = a.get(k)
            if isinstance(r, dict) and "start" in r and k != "cue":
                if text[r["start"]:r["end"]] != r["text"]:
                    bad += 1
        for k in ("arg1", "arg2"):
            r = a.get(k)
            if isinstance(r, dict) and not (0 <= r["start"] < r["end"] <= len(text)):
                bad += 1
        cue = a.get("cue")
        if isinstance(cue, dict) and " " not in cue["text"] and text[cue["start"]:cue["end"]] != cue["text"]:
            bad += 1
    return bad


def run_validation(store, methods=None, target="question_only", datasets=None, limit=None,
                   samples_per_cell=1, progress=print) -> dict:
    methods = methods or registry.NLP_METHODS
    datasets = datasets or DATASET_ORDER
    enr = Enricher(store)
    qs = [q for ds in datasets for q in store.questions(dataset=ds)[:limit or None]]
    progress(f"Faz 0: {len(qs)} soru × {len(methods)} yöntem, hedef={target}")

    base_tok, c01_tok, has_neg = {}, {}, {}
    for q in qs:
        b = enr.build(q, "B00", target)
        c = enr.build(q, "C01", target)
        base_tok[q["question_id"]] = approx_tokens(b["prompt"])
        c01_tok[q["question_id"]] = approx_tokens(c["prompt"])
        has_neg[q["question_id"]] = bool(negations(parse(q["input"])))

    cells = {}
    samples = []
    t_all = time.time()
    for mid in methods:
        for ds in datasets:
            dq = [q for q in qs if q["dataset"] == ds]
            agg = defaultdict(list)
            warn = Counter()
            errors = empty = preserved_fail = span_bad = 0
            neg_total = neg_kept = 0
            for q in dq:
                built = enr.build(q, mid, target)
                outs = list(built["outputs"].values())
                n_ann = sum(len(o["annotations"]) for o in outs)
                if any(any(w.startswith("nlp_error") for w in o["warnings"]) for o in outs):
                    errors += 1
                if n_ann == 0:
                    empty += 1
                for o in outs:
                    for w in o["warnings"]:
                        if not w.startswith("info:"):
                            warn[w.split(":")[0]] += 1
                    span_bad += _span_errors(o["original_text"], o["annotations"])
                    agg["latency"].append(o["processing_time_ms"])
                p = built["prompt"]
                if q["input"] not in p or any(c not in p for c in q["choices"]):
                    preserved_fail += 1
                tok = approx_tokens(p)
                agg["ann"].append(n_ann)
                agg["tok"].append(tok)
                agg["inc_b00"].append(tok - base_tok[q["question_id"]])
                agg["inc_c01"].append(tok - c01_tok[q["question_id"]])
                agg["inc_pct"].append(100 * (tok - base_tok[q["question_id"]]) / base_tok[q["question_id"]])
                if has_neg[q["question_id"]] and mid in NEG_AWARE:
                    neg_total += 1
                    blocks = "\n".join(o["annotation_block"] for o in outs)
                    neg_kept += bool(NEG_MARK.search(blocks))
                if len([s for s in samples if s["method_id"] == mid and s["dataset"] == ds]) < samples_per_cell \
                        and n_ann > 0:
                    samples.append({"method_id": mid, "dataset": ds, "question_id": q["question_id"],
                                    "label": label(ds, q["question_id"]), "prompt": p,
                                    "annotations": n_ann})
            n = len(dq)
            cells[(mid, ds)] = {
                "method_id": mid, "dataset": ds, "n": n,
                "nlp_error_rate": errors / n if n else None,
                "coverage": (n - empty) / n if n else None,
                "empty_rate": empty / n if n else None,
                "ann_mean": statistics.mean(agg["ann"]) if n else None,
                "ann_median": statistics.median(agg["ann"]) if n else None,
                "prompt_tokens_mean": statistics.mean(agg["tok"]) if n else None,
                "token_increase_vs_b00_mean": statistics.mean(agg["inc_b00"]) if n else None,
                "token_increase_vs_c01_mean": statistics.mean(agg["inc_c01"]) if n else None,
                "token_increase_pct_mean": statistics.mean(agg["inc_pct"]) if n else None,
                "latency_ms_median": _pct(agg["latency"], 50),
                "latency_ms_p95": _pct(agg["latency"], 95),
                "negation_preservation": (neg_kept / neg_total) if neg_total else None,
                "negation_texts": neg_total,
                "original_text_preserved": (n - preserved_fail) / n if n else None,
                "span_errors": span_bad,
                "warnings": dict(warn),
            }
            progress(f"  {mid:<7} {ds:<28} coverage={cells[(mid, ds)]['coverage']:.2f} "
                     f"ann={cells[(mid, ds)]['ann_mean']:.1f} +tok%={cells[(mid, ds)]['token_increase_pct_mean']:.0f}")

    summary = []
    for mid in methods:
        cs = [cells[(mid, ds)] for ds in datasets]
        N = sum(c["n"] for c in cs)

        def w(k):
            vals = [(c[k], c["n"]) for c in cs if c[k] is not None]
            return sum(v * n for v, n in vals) / sum(n for _, n in vals) if vals else None
        negt = sum(c["negation_texts"] for c in cs)
        summary.append({
            "method_id": mid, "n": N,
            "nlp_error_rate": w("nlp_error_rate"), "coverage": w("coverage"), "empty_rate": w("empty_rate"),
            "ann_mean": w("ann_mean"), "prompt_tokens_mean": w("prompt_tokens_mean"),
            "token_increase_vs_b00_mean": w("token_increase_vs_b00_mean"),
            "token_increase_pct_mean": w("token_increase_pct_mean"),
            "latency_ms_median": statistics.median([c["latency_ms_median"] for c in cs]),
            "negation_preservation": (sum((c["negation_preservation"] or 0) * c["negation_texts"] for c in cs) / negt)
            if negt and mid in NEG_AWARE else None,
            "original_text_preserved": w("original_text_preserved"),
            "span_errors": sum(c["span_errors"] for c in cs),
        })
    return {
        "target": target, "n_questions": len(qs), "methods": methods, "datasets": datasets,
        "b00_prompt_tokens_mean": statistics.mean(base_tok.values()),
        "c01_prompt_tokens_mean": statistics.mean(c01_tok.values()),
        "summary": summary, "cells": list(cells.values()), "samples": samples,
        "elapsed_s": round(time.time() - t_all, 1),
    }


def to_markdown(rep: dict) -> str:
    def f(x, d=2, pct=False):
        if x is None:
            return "—"
        return f"{100 * x:.1f}%" if pct else f"{x:.{d}f}"
    L = [f"# Faz 0 — Offline NLP Doğrulama Raporu",
         "",
         f"Hedef: `{rep['target']}` · Soru: {rep['n_questions']} · Süre: {rep['elapsed_s']} sn · "
         f"B00 prompt ≈ {rep['b00_prompt_tokens_mean']:.0f} token, C01 ≈ {rep['c01_prompt_tokens_mean']:.0f} token "
         "(yaklaşık token: kelime/noktalama × 1.3)",
         "",
         "## Yöntem özeti (4 benchmark ağırlıklı)",
         "",
         "| Yöntem | NLP hata | Coverage | Boş | Ort. annotation | Prompt token | +token vs B00 | Medyan gecikme (ms) | Olumsuzluk korunumu | Orijinal metin korunumu | Span hatası |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for s in rep["summary"]:
        L.append(f"| {s['method_id']} | {f(s['nlp_error_rate'], pct=True)} | {f(s['coverage'], pct=True)} | "
                 f"{f(s['empty_rate'], pct=True)} | {f(s['ann_mean'], 1)} | {f(s['prompt_tokens_mean'], 0)} | "
                 f"+{f(s['token_increase_vs_b00_mean'], 0)} ({f(s['token_increase_pct_mean'], 0)}%) | "
                 f"{f(s['latency_ms_median'], 1)} | {f(s['negation_preservation'], pct=True)} | "
                 f"{f(s['original_text_preserved'], pct=True)} | {s['span_errors']} |")
    L += ["", "## Benchmark × yöntem", "",
          "| Yöntem | Benchmark | Coverage | Ort. annotation | +token % | p95 gecikme (ms) | Olumsuzluk | Uyarılar |",
          "|---|---|---|---|---|---|---|---|"]
    for c in rep["cells"]:
        warns = ", ".join(f"{k}={v}" for k, v in sorted(c["warnings"].items())) or "—"
        L.append(f"| {c['method_id']} | {c['dataset']} | {f(c['coverage'], pct=True)} | {f(c['ann_mean'], 1)} | "
                 f"{f(c['token_increase_pct_mean'], 0)}% | {f(c['latency_ms_p95'], 1)} | "
                 f"{f(c['negation_preservation'], pct=True)} ({c['negation_texts']}) | {warns} |")
    L += ["", "Uyarı anahtarları: `ambiguous_connective` = bağlamı yetersiz çok anlamlı bağlaç (etiketlenmedi), "
          "`wsd_abstain` = Lesk belirsiz (zenginleştirme yapılmadı), `no_args` = bağlaç bulundu ama argüman "
          "çıkarılamadı, `empty_annotation` = metinde annotation yok.", ""]
    return "\n".join(L)


def samples_markdown(rep: dict) -> str:
    L = ["# Faz 0 — Örnek zenginleştirilmiş prompt'lar", ""]
    for s in rep["samples"]:
        L += [f"## {s['method_id']} · {s['dataset']} · {s['label']} ({s['annotations']} annotation)", "",
              "```text", s["prompt"].rstrip(), "```", ""]
    return "\n".join(L)
