"""D22–D27 çevrimdışı önizlemesi (152 G3 anlatısı), ablation karşılaştırması ve maliyetsiz dry-run planı.

Yeni model çağrısı YOK. D27'nin doğruluğu ve kazanım/kayıp alanları bilinmiyor: `null` + `not_run`.
D22 cevapları D27 sonucu gibi KULLANILMAZ. G3 artık D27 için geliştirme verisidir (kurallar bu önizlemeden
sonra ayarlanırsa G3 üzerinde değerlendirme yapılamaz). Denetim etiketleriyle karşılaştırma yalnız betimseldir.
"""
import csv
import json
import os
import random
import re
from collections import Counter

from ..common import approx_tokens, sha256
from ..prompts import build_prompt, prompt_hash

VARIANTS = ["D22", "D27", "D27-xsense", "D27-xrole", "D27-xsal"]


def preview(Q, g3_ids, audit, rels_by_q):
    from ..nlp import registry
    M = {v: registry.get(v) for v in VARIANTS}
    out = []
    for qid in g3_ids:
        q = Q[qid]
        rec = {"question_id": qid, "dataset": q["dataset"], "narrative_sha256": sha256(q["input"]),
               "d27_accuracy": None, "d27_gain_loss": None, "d27_status": "not_run",
               "d27_note": "Yeni model çağrısı yapılmadı; D22 cevapları D27 sonucu olarak kullanılmaz."}
        for v, m in M.items():
            o = m.enrich(q["input"])
            p = build_prompt(q["dataset"], q["input"], q["choices"], "STRUCT", q_block=o["annotation_block"])
            rec[v] = {"block": o["annotation_block"], "fallback": o["fallback"], "extra_tokens": o["extra_tokens"],
                      "warnings": o["warnings"], "prompt_hash": prompt_hash(p),
                      "equals_b00": not o["annotation_block"]}
            if v == "D27":
                rec["D27_trace"] = o.get("trace", [])
        d22_lines = [ln for ln in rec["D22"]["block"].split("\n") if ln and not ln.startswith("Arguments:")]
        d27_lines = [ln for ln in rec["D27"]["block"].split("\n") if ln and not ln.startswith("Arguments:")]
        # D22 adayı → D27 kararı (aday sırası D22 ile aynı; relation_id ile bağlanır)
        changes = []
        for t in rec["D27_trace"]:
            rid = f"G3-{qid}-R{t['candidate_index']:02d}"
            a = audit.get(rid, {})
            r22 = next((r for r in rels_by_q.get(qid, []) if r["relation_id"] == rid), {})
            changes.append({"relation_id": rid, "d22_line": t["d22_line"], "d22_send_status": r22.get("send_status"),
                            "d27_decision": t["decision"], "d27_line": t["line"], "d27_reliability": t["reliability"],
                            "d27_salience": (t["salience"] or {}).get("label"), "reasons": t["reasons"],
                            "audit_semantic": a.get("qual_semantic"), "audit_importance": a.get("qual_importance")})
        rec["relation_changes"] = changes
        rec["lines_removed"] = [ln for ln in d22_lines if ln not in d27_lines]
        rec["lines_added_or_corrected"] = [ln for ln in d27_lines if ln not in d22_lines]
        out.append(rec)
    return out


def compare_variants(prev):
    rows = []
    for v in VARIANTS:
        app = [r for r in prev if not r[v]["fallback"]]
        reasons = Counter()
        for r in prev:
            for w in r[v]["warnings"]:
                if w.startswith("fallback:"):
                    reasons[w.split(":", 1)[1]] += 1
        rows.append({"variant": v, "questions": len(prev), "applied": len(app), "fallback": len(prev) - len(app),
                     "coverage_pct": round(100 * len(app) / len(prev), 1),
                     "fallback_reasons": dict(reasons),
                     "mean_extra_tokens_applied": round(sum(r[v]["extra_tokens"] for r in app) / len(app), 1)
                     if app else None,
                     "max_extra_tokens": max((r[v]["extra_tokens"] for r in prev), default=0),
                     "accuracy": None, "status": "not_run"})
    return rows


def d27_vs_audit(prev):
    """Betimsel (G3 = geliştirme verisi): D27 kararları × kör denetim etiketi (yalnız D22'nin GÖNDERDİĞİ ilişkiler)."""
    tab = Counter()
    reasons = Counter()
    for r in prev:
        for c in r["relation_changes"]:
            if c["d22_send_status"] != "sent":
                continue
            dec = "kept" if c["d27_decision"] in ("accept", "correct") else "rejected"
            tab[(c["audit_semantic"] or "unaudited", dec)] += 1
            if dec == "rejected":
                reasons[c["reasons"][0].split("(")[0] if c["reasons"] else "?"] += 1
    sem = ["doğru", "yanlış", "belirsiz", "unaudited"]
    rows = [{"audit_semantic": s, "d27_kept": tab[(s, "kept")], "d27_rejected": tab[(s, "rejected")]} for s in sem
            if tab[(s, "kept")] + tab[(s, "rejected")]]
    wrong = tab[("yanlış", "kept")] + tab[("yanlış", "rejected")]
    right = tab[("doğru", "kept")] + tab[("doğru", "rejected")]
    return {"table": rows, "first_reject_reason": dict(reasons.most_common()),
            "wrong_rejected_share": round(tab[("yanlış", "rejected")] / wrong, 3) if wrong else None,
            "correct_kept_share": round(tab[("doğru", "kept")] / right, 3) if right else None,
            "note": "G3 geliştirme verisidir; bu oranlar D27 kurallarının G3'e uyumunu gösterir, genelleme kanıtı değildir."}


def error_examples(prev, k=12):
    """D27'nin denetime göre olası hataları: 'yanlış' ilişkiyi tutma ve 'doğru+merkezi' ilişkiyi eleme."""
    keep_wrong, drop_right = [], []
    for r in prev:
        for c in r["relation_changes"]:
            if c["d22_send_status"] != "sent":
                continue
            kept = c["d27_decision"] in ("accept", "correct")
            if kept and c["audit_semantic"] == "yanlış":
                keep_wrong.append(dict(c, question_id=r["question_id"]))
            if not kept and c["audit_semantic"] == "doğru" and c["audit_importance"] == "merkezi":
                drop_right.append(dict(c, question_id=r["question_id"]))
    return {"kept_but_audit_wrong": keep_wrong[:k], "n_kept_but_audit_wrong": len(keep_wrong),
            "rejected_but_audit_correct_central": drop_right[:k], "n_rejected_but_audit_correct_central": len(drop_right)}


# ── maliyetsiz dry-run planı: yeni, bağımsız, benchmark'lar arası tekrarsız test ─────────────────────
def _norm(t):
    return re.sub(r"\W+", " ", (t or "").lower()).strip()


def dry_run_plan(sources_root, used_questions, g3_cost_rows, seed=2027, per_dataset=None, d27_coverage=None):
    """Kaynak dosyalardan (ARN csv, MORABLES MCQA, AnaloBench S10) aday havuzu; 400 + 152 sorunun BÜTÜN metinleri
    (anlatı + seçenekler, bütün benchmark'larda) ve gizli dersleri dışlanır. API çağrısı ve DB yazımı YOK.
    Dönüş: havuz/eleme sayıları, örnek seçim, çağrı ve maliyet tahmini (G3'te gözlenen çağrı başı maliyet)."""
    per_dataset = per_dataset or {"arn": 60, "morables": 120, "analobench": 40}
    used_text = set()
    used_lesson = set()
    used_ids = {q["question_id"] for q in used_questions}
    for q in used_questions:
        used_text.add(_norm(q["input"]))
        for c in q["choices"]:
            used_text.add(_norm(c))
        meta = q.get("meta") or {}
        for k in ("proverb", "moral", "gist", "story_title"):
            if meta.get(k):
                used_lesson.add(_norm(meta[k]))
    pools = {}
    try:
        pools["arn"] = _arn(sources_root)
    except OSError as e:
        pools["arn"] = e
    try:
        pools["morables"] = _mor(sources_root)
    except OSError as e:
        pools["morables"] = e
    try:
        pools["analobench"] = _anb(sources_root)
    except OSError as e:
        pools["analobench"] = e
    rng = random.Random(seed)
    plan = {"seed": seed, "sources_root": "repo kökü (ARN/, morables/MCQA/, AnaloBench/)", "datasets": {},
            "bigbench": "BIG-bench task.json repoda yok → aday üretilemez; mevcut 100 BB metni dışlama kümesinde."}
    picked_texts = set()
    for ds, pool in pools.items():
        if isinstance(pool, Exception):
            plan["datasets"][ds] = {"error": f"kaynak okunamadı: {pool}"}
            continue
        reasons = Counter()
        cand = []
        for q in pool:
            texts = {_norm(q["input"])} | {_norm(c) for c in q["choices"]}
            if q["id"] in used_ids:
                reasons["same_question_id"] += 1
            elif texts & used_text:
                reasons["any_text_seen_in_400_or_G3(cross_benchmark)"] += 1
            elif q["lesson"] and _norm(q["lesson"]) in used_lesson:
                reasons["same_hidden_lesson"] += 1
            else:
                cand.append(q)
        rng.shuffle(cand)
        sel = []
        for q in cand:
            texts = {_norm(q["input"])} | {_norm(c) for c in q["choices"]}
            if texts & picked_texts:
                reasons["dup_within_new_set"] += 1
                continue
            sel.append(q)
            picked_texts |= texts
            if len(sel) >= per_dataset.get(ds, 0):
                break
        plan["datasets"][ds] = {"pool": len(pool), "eligible": len(cand), "excluded": dict(reasons),
                                "target": per_dataset.get(ds), "selectable": len(sel),
                                "selected_ids_preview": sorted(q["id"] for q in sel)[:20],
                                "selected_ids_sha256": sha256(sorted(q["id"] for q in sel))}
    n_q = sum(d.get("selectable", 0) for d in plan["datasets"].values())
    per_call = {}
    for r in g3_cost_rows:
        per_call.setdefault(r["model"], []).append(float(r["cost_usd"] or 0))
    mean = {m: sum(v) / len(v) for m, v in per_call.items()}
    calls = {"B00": n_q * len(mean), "D27": n_q * len(mean)}
    est = sum(mean.values()) * n_q * 2
    plan["design"] = {"conditions": ["B00", "D27"], "models": sorted(mean), "questions": n_q,
                      "calls_total": calls["B00"] + calls["D27"],
                      "note": "D27 fallback sorularında prompt = B00; bu çağrılar yine yapılır (eşzamanlı gürültü ölçüsü).",
                      "d27_coverage_on_g3_pct": d27_coverage}
    plan["cost_estimate_usd"] = {"mean_cost_per_call_g3": {m: round(v, 5) for m, v in mean.items()},
                                 "point": round(est, 2), "upper_x1.5": round(est * 1.5, 2),
                                 "basis": "PG3-20261219-012853 gözlenen çağrı başı ortalama maliyet (B00 + D22)"}
    plan["status"] = "dry_run_only: API çağrısı yok, lab_experiments/lab_samples'a yazılmadı, onay gerekli"
    plan["preregistration_needed"] = ["D27 kurallarını dondur (sürüm 1.0.0 SHA)", "H1: D27 > B00 (tümü)",
                                      "H2: anlam süzgecinin katkısı (D27 vs D27-xsense) — ayrı onay",
                                      "MDE hesabı ve Holm ailesi", "insan etiket denetimi sonucu"]
    return plan


def _arn(root):
    p = os.path.join(root, "ARN", "Analogical Reasoning on Narratives (ARN) dataset.xlsx - Sheet1.csv")
    with open(p, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    return [{"id": 100000 + int(r["id"]), "input": r["query_narrative"].strip(),
             "choices": [r["first_choice"].strip(), r["second_choice"].strip()], "lesson": r["proverb"]} for r in rows]


def _mor(root):
    p = os.path.join(root, "morables", "MCQA", "MCQAMorables_Shuffled.json")
    rows = json.load(open(p, encoding="utf-8"))
    return [{"id": 200000 + i, "input": r["story"].strip(), "choices": [c.strip() for c in r["choices"]],
             "lesson": r["moral"]} for i, r in enumerate(rows)]


def _anb(root):
    import sys
    sys.path.insert(0, os.path.join(root, "2026_Tez"))
    from select_analobench import split_options
    csv.field_size_limit(10 ** 9)
    p = os.path.join(root, "AnaloBench", "AnaloBench-T1-Subset-S10.csv")
    with open(p, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    return [{"id": 300000 + int(r["Index"]), "input": r["Story"].strip(), "choices": split_options(r["Options"]),
             "lesson": r["Sentence"]} for r in rows]
