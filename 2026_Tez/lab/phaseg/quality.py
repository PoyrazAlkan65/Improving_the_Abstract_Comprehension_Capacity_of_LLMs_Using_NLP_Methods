"""
Faz G6 — ücretsiz NLP kalite değerlendirmesi ve önizleme (API çağrısı YOK, DB'ye yazma YOK).

  python -m lab.phaseg.quality

Kapsam:
  * Nicel ölçümler 400 sorunun tamamında (yalnız metin; etiket kullanılmaz): coverage, fallback nedeni, boş çıkarım,
    çıkarılan öğe sayısı, ek token, süre, determinizm (iki çalıştırma), metin sadakati (alıntıların kaynakta sırayla
    geçmesi), olumsuzluk korunumu, varlık tutarlılığı (D17), zamansal tutarlılık (D20).
  * NİTEL önizleme örnekleri yalnız GELİŞTİRME havuzundan (daha önce lab'da kullanılmış 74 soru) seçilir; G2/G3
    adayları yöntem geliştirmede gözle incelenmez.
  * İnsan doğrulaması olmayan çıkarımlara 'doğru' etiketi verilmez: kalite tablosu yalnız otomatik denetlenebilen
    özellikleri raporlar.
"""
import json
import re
import time
from collections import Counter, defaultdict

from ..common import DATASET_ORDER, approx_tokens, label as qlabel
from ..nlp import narrative_core as NC
from ..nlp import registry
from . import data as D

SHORT = {"bigbench_abstract_narrative": "BB", "arn": "ARN", "morables": "MOR", "analobench": "ANB"}
NEG_RE = re.compile(r"(\bnot\b|n't\b|n’t\b|\bnever\b|\bno\b|\bnobody\b|\bnothing\b|\bnone\b|\bneither\b|\bnor\b|"
                    r"\bwithout\b|\bNOT\b|\bcannot\b)", re.I)


def _spans(x):
    """Annotation içindeki bütün {'text','start','end'} aralıkları."""
    if isinstance(x, dict):
        if {"text", "start", "end"} <= set(x) and isinstance(x.get("start"), int):
            yield x
        for v in x.values():
            yield from _spans(v)
    elif isinstance(x, (list, tuple)):
        for v in x:
            yield from _spans(v)


def _run(m, q):
    if getattr(m, "pairwise", False):
        return m.enrich_pair(q["input"], q["choices"])
    return m.enrich(q["input"])


def _strip(o):
    return json.dumps({k: v for k, v in o.items() if k not in ("processing_time_ms",)}, sort_keys=True,
                      ensure_ascii=False, default=str)


def _subsequence(quote, text):
    """Alıntının kelimeleri kaynakta aynı sırayla geçiyor mu (kesintili çekirdek yan cümleler için)."""
    words = re.findall(r"[\w']+", quote.lower())
    src = re.findall(r"[\w']+", text.lower())
    j = 0
    for w in src:
        if j < len(words) and w == words[j]:
            j += 1
    return j == len(words)


def evaluate(methods=None, questions=None, dev_ids=None, hard_ids=None):
    methods = methods or registry.PHASEG_METHODS + registry.PHASEG_HYBRID
    qs = sorted(questions.values(), key=lambda q: q["question_id"])
    rows, per_q = [], defaultdict(dict)
    for mid in methods:
        m = registry.get(mid)
        stats = Counter()
        reasons = Counter()
        tokens, times, items = [], [], []
        unsupported, quotes_n = 0, 0
        neg_total = neg_kept = 0
        ent_bad = 0
        tconf = tinv = 0
        by_ds = defaultdict(lambda: [0, 0])
        for q in qs:
            t0 = time.perf_counter()
            o = _run(m, q)
            times.append((time.perf_counter() - t0) * 1000)
            o2 = _run(m, q)
            stats["deterministic"] += int(_strip(o) == _strip(o2))
            stats["n"] += 1
            fb = bool(o.get("fallback"))
            by_ds[SHORT[q["dataset"]]][0] += int(not fb)
            by_ds[SHORT[q["dataset"]]][1] += 1
            for w in o["warnings"]:
                if w.startswith("fallback:"):
                    reasons[w.split(":")[1]] += 1
                if w.startswith("nlp_error"):
                    stats["nlp_error"] += 1
            per_q[q["question_id"]][mid] = o
            if fb:
                continue
            stats["covered"] += 1
            tokens.append(o.get("extra_tokens", approx_tokens(o["annotation_block"])))
            items.append(len(o["annotations"]))
            block = o["annotation_block"] or ""
            for qt in re.findall(r'"([^"]{2,})"', block):
                quotes_n += 1
                if not _subsequence(qt, q["input"]):
                    unsupported += 1
            # olumsuzluk korunumu: çıkarılan bir aralık olumsuzlanmış bir olay yüklemini kapsıyorsa, aralık metni
            # olumsuzluk işaretini de içermeli (D22: olumsuz olaydan üretilen ilişki 'NOT' ile başlamalı)
            A = NC.analyze(q["input"])
            neg_idx = [(A["doc"][e["i"]].idx, e["text"]) for e in A["events"] if e["negated"]]
            for sp in _spans(o["annotations"]):
                # kesintili aralıklarda yalnız kapsam yetmez: olumsuzlanmış fiilin kendisi aralık metninde geçmeli
                hit = [c for c, w in neg_idx if sp["start"] <= c < sp["end"]
                       and re.search(rf"\b{re.escape(w)}\b", sp["text"])]
                if hit:
                    neg_total += 1
                    neg_kept += int(bool(NEG_RE.search(sp["text"])))
            if mid == "D22":
                for r in o["annotations"]:
                    ev = next((e for e in A["events"] if e["i"] == r["i"]), None)
                    if ev is not None and ev["negated"]:
                        neg_total += 1
                        neg_kept += int(r["negated"])
            if mid in ("D17", "D17-sup"):
                # tutarlılık: eşlenen her biçim yer değiştirmiş metinde kalmamalı; aynı kimlik tek kişiye ait olmalı
                rep = o.get("replacement_text") or block
                for a in o["annotations"]:
                    if re.search(rf"\b{re.escape(a['name'])}\b", rep or ""):
                        ent_bad += 1
                ids = {}
                for a in o["annotations"]:
                    canon = NC.person_entities(A["doc"])["canon"].get(a["name"], a["name"])
                    if ids.setdefault(a["id"], canon) != canon:
                        ent_bad += 1
                stats["names_skipped"] += sum(1 for w in o["warnings"] if w.startswith("skip_unreliable_name"))
            if mid == "D20":
                ann = o["annotations"][0]
                tconf += len(ann["conflicts"])
                tinv += len(ann["inversions"])
        n = stats["n"]
        cov = stats["covered"]
        hard = [qid for qid in hard_ids if not per_q[qid][mid].get("fallback")] if hard_ids else []
        dev = [qid for qid in dev_ids if not per_q[qid][mid].get("fallback")] if dev_ids else []
        rows.append({
            "method": mid, "name": m.name, "version": m.version, "n": n,
            "coverage_pct": round(100 * cov / n, 1), "fallback_pct": round(100 * (n - cov) / n, 1),
            "coverage_hard35": f"{len(hard)}/{len(hard_ids or [])}", "coverage_dev": f"{len(dev)}/{len(dev_ids or [])}",
            "coverage_by_dataset": {k: f"{v[0]}/{v[1]}" for k, v in by_ds.items()},
            "empty_extraction_pct": round(100 * (n - cov - stats["nlp_error"]) / n, 1),
            "nlp_errors": stats["nlp_error"], "fallback_reasons": dict(reasons.most_common()),
            "avg_items": round(sum(items) / len(items), 2) if items else 0,
            "avg_extra_tokens": round(sum(tokens) / len(tokens), 1) if tokens else 0,
            "max_extra_tokens": max(tokens) if tokens else 0,
            "avg_ms": round(sum(times) / len(times), 2),
            "deterministic_pct": round(100 * stats["deterministic"] / n, 1),
            "quotes": quotes_n, "unsupported_quotes": unsupported,
            "negated_events_rendered": neg_total, "negation_preserved": neg_kept,
            "entity_consistency_errors": ent_bad, "names_skipped_unreliable": stats["names_skipped"],
            "temporal_conflicts": tconf, "temporal_inversions": tinv,
        })
    return rows, per_q


def routing_distribution(per_q, ids):
    c = Counter()
    rules = Counter()
    for qid in ids:
        o = per_q[qid].get("D25")
        if o:
            c[o["routing"]["selected_method"]] += 1
            rules[o["routing"]["applied_rule"] or "none"] += 1
    return dict(c.most_common()), dict(rules.most_common())


def pick_previews(per_q, questions, dev_ids, mid, k=10):
    """Geliştirme havuzundan, benchmarklar arasında sırayla dönerek fallback olmayan k örnek (deterministik)."""
    pools = {ds: [qid for qid in sorted(dev_ids) if questions[qid]["dataset"] == ds
                  and not per_q[qid][mid].get("fallback")] for ds in DATASET_ORDER}
    out = []
    while len(out) < k and any(pools.values()):
        for ds in DATASET_ORDER:
            if pools[ds] and len(out) < k:
                out.append(pools[ds].pop(0))
    return out


def run():
    dt = D.Data()
    Q = dt.questions()
    dev = sorted(dt.dev_question_ids())
    hard = dt.manifest_ids(D.HARD_MANIFEST)
    rows, per_q = evaluate(questions=Q, dev_ids=dev, hard_ids=hard)
    route_all = routing_distribution(per_q, list(Q))
    route_hard = routing_distribution(per_q, hard)
    previews = {}
    for mid in registry.PHASEG_METHODS + ["D26"]:
        ids = pick_previews(per_q, Q, dev, mid)
        previews[mid] = [{"question_id": qid, "label": qlabel(Q[qid]["dataset"], qid), "dataset": SHORT[Q[qid]["dataset"]],
                          "text": Q[qid]["input"], "block": per_q[qid][mid]["annotation_block"],
                          "replacement_text": per_q[qid][mid].get("replacement_text"),
                          "routing": per_q[qid][mid].get("routing", {}).get("reason") if mid == "D25" else None,
                          "warnings": per_q[qid][mid]["warnings"],
                          "debug": per_q[qid][mid].get("debug_candidates") if mid == "D19" else None}
                         for qid in ids]
    # zor 35 soruda yöntem başına ek token (maliyet tahmini için)
    hard_tokens = {mid: [per_q[qid][mid].get("extra_tokens", 0) for qid in hard] for mid in registry.PHASEG_METHODS}
    res = {"quality": rows, "routing_all": route_all, "routing_hard35": route_hard, "previews": previews,
           "hard_extra_tokens": hard_tokens, "dev_ids": dev, "hard_ids": hard,
           "d25_hard_detail": [{"question_id": qid, "label": qlabel(Q[qid]["dataset"], qid),
                                "selected": per_q[qid]["D25"]["routing"]["selected_method"],
                                "rule": per_q[qid]["D25"]["routing"]["applied_rule"],
                                "trace": per_q[qid]["D25"]["routing"]["trace"],
                                "features": {k: per_q[qid]["D25"]["routing"]["features"].get(k) for k in (
                                    "temporal_inversions", "goals_with_status", "state_transitions_both",
                                    "person_count", "relation_count")}} for qid in hard]}
    import os
    os.makedirs(D.OUTDIR, exist_ok=True)
    p = os.path.join(D.OUTDIR, "g6_quality.json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1, default=str)
    D.write_csv("g6_quality.csv", rows)
    print(f"→ {p}")
    return res


if __name__ == "__main__":
    run()
