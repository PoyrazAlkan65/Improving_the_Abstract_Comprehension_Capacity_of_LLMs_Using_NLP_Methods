"""G3 kazanım / kayıp analizi ve ön kayıtlı G3 analizinin yeniden üretimi.

- Çiftler sonuç kayıtlarından kurulur: (soru, model) başına bir B00 + bir D22 (aynı deney, repeat 0).
- Geçiş sınıfları: correct_both · wrong_both_same · wrong_both_changed · fixed (Y→D) · broken (D→Y).
- İstatistik `lab.stats` ile, `lab.phaseg.results` ile aynı ayarlar: soru-kümeli bootstrap (küme = soru;
  aynı sorunun 3 modeldeki çifti birlikte yeniden örneklenir), N_BOOT = 10000, seed = 42; kesin McNemar;
  Holm ailesi {H1, H2} (ön kayıt phaseG3_preregistration_TR.md).
- Fallback çiftleri FARKLI sorulardır (D22 kuralı ilişki bulamadı); nedensel kontrol değil, aynı prompt'un
  eşzamanlı ikinci çekilişi olarak gürültü göstergesidir.
"""
from collections import Counter, defaultdict

from ..stats import cluster_bootstrap, holm, mcnemar_exact
from . import d22_audit as A

N_BOOT = 10000
SEED = 42


def build_pairs(data, links, qinv_by_q, rels_by_q):
    rows = data["results"]
    Q = links["Q"]
    by = defaultdict(dict)
    for r in rows:
        by[(r["question_id"], r["model"])][r["method_id"]] = r
    pairs = []
    for (qid, model), d in sorted(by.items()):
        b, m = d.get("B00"), d.get("D22")
        if b is None or m is None:
            continue
        q = Q[qid]
        letters = "ABCDE"[:len(q["choices"])]

        def opt(letter):
            return q["choices"][letters.index(letter)] if letter and letter in letters else None
        bc, mc = bool(b["is_correct"]), bool(m["is_correct"])
        if bc and mc:
            tr = "correct_both"
        elif not bc and not mc:
            tr = "wrong_both_same" if b["predicted"] == m["predicted"] else "wrong_both_changed"
        else:
            tr = "fixed" if mc else "broken"
        qi = qinv_by_q[qid]
        pairs.append({
            "pair_id": f"G3-{qid}-{A.MODELS[model]}", "question_id": qid, "dataset": q["dataset"], "model": model,
            "b00_result_id": b["id"], "d22_result_id": m["id"],
            "b00_request_key": b["request_key"], "d22_request_key": m["request_key"],
            "b00_prompt_hash": b["prompt_hash"], "d22_prompt_hash": m["prompt_hash"],
            "prompts_identical": b["prompt_hash"] == m["prompt_hash"],
            "applied": qi["applied"], "fallback_reason": qi["fallback_reason"],
            "n_relations_sent": qi["n_sent"],
            "correct_letter": q["correct_letter"], "b00_predicted": b["predicted"], "d22_predicted": m["predicted"],
            "b00_correct": bc, "d22_correct": mc, "answer_changed": b["predicted"] != m["predicted"],
            "transition": tr,
            "b00_option_text": opt(b["predicted"]), "d22_option_text": opt(m["predicted"]),
            "correct_option_text": opt(q["correct_letter"]),
            "gen_config": m["gen_config"], "gen_config_hash_equal": b["gen_config_hash"] == m["gen_config_hash"],
            "provider": m["provider"], "model_version": m["model_version"],
            "b00_error_kind": b["error_kind"], "d22_error_kind": m["error_kind"],
            "b00_cost_usd": b["cost_usd"], "d22_cost_usd": m["cost_usd"],
            "b00_finish_reason": b["finish_reason"], "d22_finish_reason": m["finish_reason"],
        })
    return pairs


def compare(pairs, cluster_prefix="PG3"):
    """lab.phaseg.results.compare ile aynı (küme kimliği 'deney:soru')."""
    if not pairs:
        return None
    bt = cluster_bootstrap([(f"{cluster_prefix}:{p['question_id']}", int(p["b00_correct"]), int(p["d22_correct"]))
                            for p in pairs], n_boot=N_BOOT, seed=SEED)
    fixed = sum(p["transition"] == "fixed" for p in pairs)
    broken = sum(p["transition"] == "broken" for p in pairs)
    wrong0 = sum(not p["b00_correct"] for p in pairs)
    right0 = sum(p["b00_correct"] for p in pairs)
    return {"n_pairs": len(pairs), "n_questions": len({p["question_id"] for p in pairs}),
            "acc_b00_pct": round(100 * right0 / len(pairs), 1),
            "acc_d22_pct": round(100 * sum(p["d22_correct"] for p in pairs) / len(pairs), 1),
            "delta_pp": round(bt["delta_pp"], 1), "ci95": [round(bt["ci_low"], 1), round(bt["ci_high"], 1)],
            "fixed": fixed, "broken": broken, "net": fixed - broken,
            "mcnemar_p": round(mcnemar_exact(broken, fixed), 4),
            "fix_rate_among_b00_wrong": round(fixed / wrong0, 4) if wrong0 else None, "b00_wrong": wrong0,
            "break_rate_among_b00_correct": round(broken / right0, 4) if right0 else None, "b00_correct": right0,
            "answer_changed": sum(p["answer_changed"] for p in pairs),
            "wrong_both_changed": sum(p["transition"] == "wrong_both_changed" for p in pairs),
            "questions_fixed": len({p["question_id"] for p in pairs if p["transition"] == "fixed"}),
            "questions_broken": len({p["question_id"] for p in pairs if p["transition"] == "broken"}),
            "questions_changed": len({p["question_id"] for p in pairs if p["answer_changed"]})}


def decision(c, holm_p):
    a, b = c["ci95"][0] > 0, holm_p < 0.05
    return ("Doğrulandı" if a and b else "Kısmi destek" if a else
            "Pozitif ama sonuçsuz" if c["delta_pp"] > 0 else "Doğrulanmadı")


def confirmatory(pairs):
    h = {"H1": compare(pairs), "H2": compare([p for p in pairs if p["dataset"] == "morables"])}
    adj = holm({k: v["mcnemar_p"] for k, v in h.items()})
    for k, v in h.items():
        v["mcnemar_p_holm"] = round(adj[k], 4)
        v["decision"] = decision(v, adj[k])
    return h


def transitions(pairs):
    c = Counter(p["transition"] for p in pairs)
    return {k: c.get(k, 0) for k in ("correct_both", "wrong_both_same", "wrong_both_changed", "fixed", "broken")}


def leave_one_out(pairs):
    """Her soru tek tek çıkarılınca Δ (nokta) ve net; bootstrap yok (hız), McNemar var."""
    out = []
    for qid in sorted({p["question_id"] for p in pairs}):
        rest = [p for p in pairs if p["question_id"] != qid]
        f = sum(p["transition"] == "fixed" for p in rest)
        b = sum(p["transition"] == "broken" for p in rest)
        d = 100 * (sum(p["d22_correct"] for p in rest) - sum(p["b00_correct"] for p in rest)) / len(rest)
        mine = [p for p in pairs if p["question_id"] == qid]
        out.append({"excluded_question_id": qid, "dataset": mine[0]["dataset"], "applied": mine[0]["applied"],
                    "excluded_fixed": sum(p["transition"] == "fixed" for p in mine),
                    "excluded_broken": sum(p["transition"] == "broken" for p in mine),
                    "delta_pp": round(d, 2), "fixed": f, "broken": b, "mcnemar_p": round(mcnemar_exact(b, f), 4)})
    return out


def group_table(pairs, key_fn, label):
    g = defaultdict(list)
    for p in pairs:
        g[key_fn(p)].append(p)
    rows = []
    for k in sorted(g, key=str):
        c = compare(g[k])
        rows.append(dict({"grouping": label, "group": k}, **{x: c[x] for x in (
            "n_pairs", "n_questions", "acc_b00_pct", "acc_d22_pct", "delta_pp", "ci95", "fixed", "broken", "net",
            "mcnemar_p", "b00_wrong", "fix_rate_among_b00_wrong", "b00_correct", "break_rate_among_b00_correct",
            "answer_changed")}))
    return rows


def question_quality(rels_by_q, audit):
    """Soru düzeyi denetim özeti (yalnız GÖNDERİLEN ilişkiler). Çok ilişkili soruda model cevabı çoğaltılmaz:
    her çift soru düzeyindeki tek etikete bağlanır."""
    out = {}
    for qid, rels in rels_by_q.items():
        sent = [r for r in rels if r["send_status"] == "sent"]
        if not sent:
            out[qid] = {"n_sent": 0, "error_class": "fallback", "importance_class": "fallback"}
            continue
        sem = [audit.get(r["relation_id"], {}).get("qual_semantic") for r in sent]
        imp = [audit.get(r["relation_id"], {}).get("qual_importance") for r in sent]
        if any(s is None for s in sem):
            ec = "unaudited"
        elif all(s == "doğru" for s in sem):
            ec = "all_correct"
        elif all(s == "yanlış" for s in sem):
            ec = "all_wrong"
        else:
            ec = "mixed"
        central_ok = any(i == "merkezi" and s == "doğru" for s, i in zip(sem, imp))
        central_bad = any(i == "merkezi" and s == "yanlış" for s, i in zip(sem, imp))
        ic = ("central_correct" if central_ok and not central_bad else "central_wrong" if central_bad and not central_ok
              else "central_both" if central_ok else "no_central")
        out[qid] = {"n_sent": len(sent), "error_class": ec, "importance_class": ic,
                    "n_correct": sem.count("doğru"), "n_wrong": sem.count("yanlış"), "n_unclear": sem.count("belirsiz"),
                    "error_codes": sorted({audit[r["relation_id"]]["qual_error_code"] for r in sent
                                           if audit.get(r["relation_id"], {}).get("qual_error_code")})}
    return out


def rel_bucket(n):
    return "0 (fallback)" if n == 0 else "1" if n == 1 else "2" if n == 2 else "3+"
