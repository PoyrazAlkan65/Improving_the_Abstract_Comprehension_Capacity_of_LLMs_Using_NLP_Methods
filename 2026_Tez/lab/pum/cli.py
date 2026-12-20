"""PUM 01 — D22 denetimi, kazanım/kayıp analizi, D27 önizlemesi (çevrimdışı, yeniden çalıştırılabilir).

    cd 2026_Tez
    python -m lab.pum.cli blind --input ../Data_export --out /tmp/pum_blind
    python -m lab.pum.cli run02 --input ../Data_export --pum-root ../Data_export/pum --start-sha <SHA> --code-sha <SHA>
    python -m lab.pum.cli run   --input ../Data_export --pum-root ../Data_export/pum \
                                --start-sha <kısa SHA> --code-sha <kısa SHA> [--run-id <id>] [--sources-root ..]

Canlı DB ve model çağrısı YOK. Girdi Excel dosyaları salt-okunur; başta ve sonda SHA-256 ile doğrulanır.
Her koşu Data_export/pum/<run_id>/ altına yazılır; önceki koşular silinmez. run_id = <UTC>Z-<başlangıç SHA>.
"""
import argparse
import datetime as dt
import json
import os
import platform
import sys
from collections import Counter, defaultdict

from . import SCHEMA_VERSION
from . import blind as B
from . import d22_audit as A
from . import d27_preview as P
from . import gainloss as G
from . import writers as W
from . import xlsx_io

AUDIT_DEFAULT = os.path.join(os.path.dirname(__file__), "annotations", "d22_g3_relation_audit_v1.csv")
NOTES_DEFAULT = os.path.join(os.path.dirname(__file__), "annotations", "g3_changed_case_notes_v1.json")
HUMAN_REL = "human_decisions/d22_g3_relations.csv"
FOCUS = [300007, 100373, 200118, 200266, 200311, 200447, 200422]
EXPECTED = {"pairs": 456, "calls": 912, "correct_both": 337, "wrong_both": 101, "fixed": 10, "broken": 8,
            "applied_pairs": 246, "applied_fixed": 7, "applied_broken": 5, "fallback_pairs": 210,
            "fallback_fixed": 3, "fallback_broken": 3, "applied_questions": 82, "fallback_questions": 70}


def _prep(args):
    from ..nlp import registry
    cfg = registry.get("D22").config()
    data = A.load(args.input, extra_experiments=("PG1-20261219-002935", "PG2-20261219-002951"))
    links, integ = A.link_records(data, cfg)
    lesk = A.make_lesk()
    qinv, rels = B.inventory(data, links, cfg, lesk)
    return cfg, data, links, integ, qinv, rels


def cmd_blind(args):
    os.makedirs(args.out, exist_ok=True)
    cfg, data, links, integ, qinv, rels = _prep(args)
    W.write_json(os.path.join(args.out, "annotator_packet.json"), B.annotator_packet(rels, links["Q"]))
    W.write_json(os.path.join(args.out, "blind_counts.json"), B.summary_counts(qinv, rels))
    print(json.dumps(B.summary_counts(qinv, rels), ensure_ascii=False))


# ── insan kararları: kalıcı dosya, boş şablon, değerler korunur ──────────────
def merge_human(path, rel_ids):
    existing = {}
    if os.path.exists(path):
        for r in W.read_csv(path):
            existing[r["relation_id"]] = r
    rows = []
    for rid in rel_ids:
        r = existing.get(rid) or {"relation_id": rid}
        rows.append({k: r.get(k, "") for k in ["relation_id"] + B.HUMAN_COLS})
    orphan = sorted(set(existing) - set(rel_ids))
    for rid in orphan:                                  # silinmez: artık üretilmeyen ilişkinin kararı korunur
        rows.append({k: existing[rid].get(k, "") for k in ["relation_id"] + B.HUMAN_COLS})
    os.makedirs(os.path.dirname(path), exist_ok=True)
    W.write_csv(path, ["relation_id"] + B.HUMAN_COLS, rows)
    filled = sum(1 for r in rows if any(r[c] for c in B.HUMAN_COLS))
    return {r["relation_id"]: r for r in rows}, {"rows": len(rows), "filled": filled, "orphans": orphan}


def _previous_run(pum_root, run_id):
    if not os.path.isdir(pum_root):
        return None
    runs = sorted(d for d in os.listdir(pum_root) if os.path.isdir(os.path.join(pum_root, d)) and d[:8].isdigit()
                  and d != run_id)
    return runs[-1] if runs else None


def cmd_run(args):  # noqa: C901
    t0 = dt.datetime.now(dt.timezone.utc)
    run_id = args.run_id or f"{t0:%Y%m%dT%H%M%SZ}-{args.start_sha[:7]}"
    out = os.path.join(args.pum_root, run_id)
    os.makedirs(out, exist_ok=True)
    in_hash_start = xlsx_io.input_hashes(args.input)

    cfg, data, links, integ, qinv, rels = _prep(args)
    Q = links["Q"]
    g3_ids = sorted(q["question_id"] for q in data["lab_questions"])
    qinv_by_q = {q["question_id"]: q for q in qinv}
    rels_by_q = defaultdict(list)
    for r in rels:
        rels_by_q[r["question_id"]].append(r)

    # denetim (kayıtlı, sonuçlardan önce commit edilmiş) + insan kararları
    audit = {r["relation_id"]: r for r in W.read_csv(args.audit)} if os.path.exists(args.audit) else {}
    audit_sha = W.sha256_file(args.audit) if audit else None
    human, human_info = merge_human(os.path.join(args.pum_root, HUMAN_REL), [r["relation_id"] for r in rels])
    notes = json.load(open(args.notes, encoding="utf-8")) if os.path.exists(args.notes) else {}
    for r in rels:
        a = audit.get(r["relation_id"], {})
        for c in B.QUAL_COLS:
            r[c] = a.get(c) or None
        h = human.get(r["relation_id"], {})
        for c in B.HUMAN_COLS:
            r[c] = h.get(c) or None
    missing_audit = [r["relation_id"] for r in rels if r["send_status"] == "sent" and not r["qual_semantic"]]
    integ.append(A.check("audit.covers_all_sent_relations", not missing_audit, f"{len(audit)} etiket", missing_audit))

    # çiftler ve analiz
    pairs = G.build_pairs(data, links, qinv_by_q, rels_by_q)
    qq = G.question_quality(rels_by_q, audit)
    for q in g3_ids:
        qq.setdefault(q, {"n_sent": 0, "error_class": "fallback", "importance_class": "fallback"})
    for p in pairs:
        p.update({"question_error_class": qq[p["question_id"]]["error_class"],
                  "question_importance_class": qq[p["question_id"]]["importance_class"]})
    tr = G.transitions(pairs)
    app = [p for p in pairs if p["applied"]]
    fb = [p for p in pairs if not p["applied"]]
    conf = G.confirmatory(pairs)
    counts = {"pairs": len(pairs), "calls": len(data["results"]), "correct_both": tr["correct_both"],
              "wrong_both": tr["wrong_both_same"] + tr["wrong_both_changed"], "fixed": tr["fixed"],
              "broken": tr["broken"], "applied_pairs": len(app),
              "applied_fixed": sum(p["transition"] == "fixed" for p in app),
              "applied_broken": sum(p["transition"] == "broken" for p in app), "fallback_pairs": len(fb),
              "fallback_fixed": sum(p["transition"] == "fixed" for p in fb),
              "fallback_broken": sum(p["transition"] == "broken" for p in fb),
              "applied_questions": len({p["question_id"] for p in app}),
              "fallback_questions": len({p["question_id"] for p in fb})}
    mism = {k: {"expected": v, "observed": counts[k]} for k, v in EXPECTED.items() if counts[k] != v}
    integ.append(A.check("counts == pum_prompt beklenen sayılar", not mism, json.dumps(mism, ensure_ascii=False),
                         list(mism)))
    subsets = {"applied": G.compare(app), "fallback": G.compare(fb)}
    groups = []
    groups += G.group_table(pairs, lambda p: p["dataset"], "dataset")
    groups += G.group_table(pairs, lambda p: p["model"], "model")
    groups += G.group_table(pairs, lambda p: G.rel_bucket(p["n_relations_sent"]), "relations_sent")
    groups += G.group_table(pairs, lambda p: p["question_error_class"], "audit_error_class(question)")
    groups += G.group_table(pairs, lambda p: p["question_importance_class"], "audit_importance_class(question)")
    groups += G.group_table(pairs, lambda p: f"{p['dataset']}×{'applied' if p['applied'] else 'fallback'}",
                            "dataset×applied")
    loo = G.leave_one_out(pairs)
    # "kazanımlarda yanlış NLP, kayıplarda doğru NLP" olasılığı: uygulanan değişen çiftler × soru düzeyi denetim sınıfı
    wn = []
    for p in app:
        if p["transition"] in ("fixed", "broken"):
            rs = [r for r in rels_by_q[p["question_id"]] if r["send_status"] == "sent"]
            sem = [audit.get(r["relation_id"], {}).get("qual_semantic") for r in rs]
            imp = [audit.get(r["relation_id"], {}).get("qual_importance") for r in rs]
            wn.append({"pair_id": p["pair_id"], "transition": p["transition"], "n_sent": len(rs),
                       "n_wrong": sem.count("yanlış"), "n_correct": sem.count("doğru"), "n_uncertain": sem.count("belirsiz"),
                       "any_wrong": "yanlış" in sem, "all_correct": bool(sem) and all(x == "doğru" for x in sem),
                       "any_central_correct": any(s_ == "doğru" and i_ == "merkezi" for s_, i_ in zip(sem, imp)),
                       "error_codes": sorted({audit.get(r["relation_id"], {}).get("qual_error_code") for r in rs} - {None, ""})})
    wrong_nlp = {t: {"pairs": sum(1 for w in wn if w["transition"] == t),
                     "any_wrong_relation": sum(1 for w in wn if w["transition"] == t and w["any_wrong"]),
                     "all_relations_correct": sum(1 for w in wn if w["transition"] == t and w["all_correct"])}
                 for t in ("fixed", "broken")}
    base_q = Counter(qq[q]["error_class"] for q in g3_ids if qinv_by_q[q]["applied"])
    wrong_nlp["baseline_applied_questions_by_error_class"] = dict(base_q)
    wrong_nlp["pairs_detail"] = wn
    wrong_nlp["note"] = ("Uygulanan sorularda düzelen/bozulan çiftlerin gönderilen ilişkilerinin kör denetim etiketi. "
                         "Paydalar küçük (7/5); aynı sorunun birden çok modeli bağımlıdır; yalnız betimsel.")

    # örtüşme ve duyarlılık
    ov = A.overlaps(data["questions"], data["lab_questions"])
    ov_story = sorted({o["g3_question_id"] for o in ov if o["kind"] == "same_story_different_task"})
    ov_anyinput = sorted({o["g3_question_id"] for o in ov if o["kind"] in ("same_story_different_task",
                                                                             "story_appears_as_choice", "same_task")})
    ov_all = sorted({o["g3_question_id"] for o in ov})
    sens = []

    def sens_row(name, keep, note):
        sub = [p for p in pairs if keep(p)]
        h = {"H1": G.compare(sub), "H2": G.compare([p for p in sub if p["dataset"] == "morables"])}
        for k, c in h.items():
            sens.append(dict({"analysis": name, "hypothesis": k, "note": note}, **{x: c[x] for x in (
                "n_pairs", "n_questions", "acc_b00_pct", "acc_d22_pct", "delta_pp", "ci95", "fixed", "broken",
                "mcnemar_p")}))
    sens_row("original (ön kayıtlı)", lambda p: True, "resmi analiz; değiştirilmedi")
    sens_row("excl same_story_different_task", lambda p: p["question_id"] not in ov_story,
             f"BB anlatısı = G3 ARN sorgusu: {ov_story}")
    sens_row("excl any input-level overlap", lambda p: p["question_id"] not in ov_anyinput,
             f"aynı hikâye + hikâyenin şık olarak geçtiği G3 soruları ({len(ov_anyinput)})")
    sens_row("excl all overlaps incl. shared distractor texts", lambda p: p["question_id"] not in ov_all,
             f"{len(ov_all)} G3 sorusu")
    sens_row("excl 300007", lambda p: p["question_id"] != 300007, "pum_prompt: 300007 hariç")
    sens_row("applied only (82 soru)", lambda p: p["applied"], "betimsel; seçim yanlılığı")
    sens_row("excl questions with any audit-wrong sent relation", lambda p: p["question_error_class"] not in (
        "all_wrong", "mixed"), "keşifsel; etiket LLM yargısı")

    # G1 / G2 keşifsel
    gx = {}
    for eid in ("PG1-20261219-002935", "PG2-20261219-002951"):
        rows = [r for r in data["results_all"] if r["experiment_id"] == eid and r["method_id"] in ("B00", "D22")]
        by = defaultdict(dict)
        for r in rows:
            by[(r["question_id"], r["model"])][r["method_id"]] = r
        ps = []
        for (qid, m), d in sorted(by.items()):
            if "B00" in d and "D22" in d:
                b, x = d["B00"], d["D22"]
                bc, xc = bool(b["is_correct"]), bool(x["is_correct"])
                trn = ("correct_both" if bc and xc else "fixed" if xc else "broken" if bc else
                       "wrong_both_same" if b["predicted"] == x["predicted"] else "wrong_both_changed")
                ps.append({"question_id": qid, "b00_correct": bc, "d22_correct": xc, "transition": trn,
                           "answer_changed": b["predicted"] != x["predicted"], "applied": b["prompt_hash"] != x["prompt_hash"]})
        gx[eid] = {"all": G.compare(ps, eid[:3]), "applied": G.compare([p for p in ps if p["applied"]], eid[:3]),
                   "fallback": G.compare([p for p in ps if not p["applied"]], eid[:3]),
                   "transitions": G.transitions(ps), "b00_repeat_ids": sorted({r["repeat_id"] for r in rows
                                                                              if r["method_id"] == "B00"}),
                   "note": "keşifsel karşılaştırma; G1 zor 35 (yeniden kullanılmış), G2 43 dengeli"}

    # D27 önizleme + plan
    prev = P.preview(Q, g3_ids, audit, rels_by_q)
    variants = P.compare_variants(prev)
    vs_audit = P.d27_vs_audit(prev)
    errs = P.error_examples(prev)
    used = [dict(q, choices=A.choices_of(q)) for q in data["questions"]] + \
           [dict(q, choices=A.choices_of(q)) for q in data["lab_questions"]]
    d27cov = next(v["coverage_pct"] for v in variants if v["variant"] == "D27")
    plan = P.dry_run_plan(args.sources_root, used, data["results"], d27_coverage=d27cov)

    # ── yazım ──────────────────────────────────────────────────────────────────
    parts = {}
    qrecs, labels = [], []
    for qid in g3_ids:
        q = Q[qid]
        qrecs.append({"question_id": qid, "dataset": q["dataset"], "source_id": q.get("source_id"),
                      "source_file": q.get("source_file"), "narrative": q["input"],
                      "choices": dict(zip("ABCDE", q["choices"])), "narrative_sha256": A.sha256(q["input"]),
                      "choices_sha256": A.sha256(q["choices"]), "crlf_restored_from_export": bool(q.get("crlf_restored")),
                      "d22_applied": qinv_by_q[qid]["applied"], "d22_fallback_reason": qinv_by_q[qid]["fallback_reason"]})
        meta = q.get("meta") or {}
        labels.append({"question_id": qid, "correct_letter": q["correct_letter"], "correct_answer": q["correct_answer"],
                       "hidden_lesson": meta.get("proverb") or meta.get("moral") or meta.get("gist"),
                       "choice_classes": meta.get("choice_classes")})
    parts["questions"] = W.write_jsonl_parts(out, "questions", qrecs, "question_id")
    parts["labels"] = W.write_jsonl_parts(out, "labels", labels, "question_id")
    rel_out = [{k: r[k] for k in r} for r in rels]
    parts["relations"] = W.write_jsonl_parts(out, "relations", rel_out, "relation_id")
    blind_cols = ["relation_id", "question_id", "dataset", "rank", "send_status", "sent_line", "line_text",
                  "predicate", "args", "args_surface", "verb", "verb_text", "verb_char", "negated", "modality",
                  "sentence_index", "sentence_char", "sentence_text", "source_char", "source_text", "auto_flags"] + \
        B.QUAL_COLS + B.HUMAN_COLS
    W.write_csv(os.path.join(out, "blind_review.csv"), blind_cols, rel_out)
    parts["pairs"] = W.write_jsonl_parts(out, "pairs", pairs, "pair_id")
    # prompts (benzersiz hash) ve responses (tekrarlı metin bir kez)
    pr = {}
    for p in data["prompts"]:
        if p["prompt_hash"] in {r["prompt_hash"] for r in data["results"]}:
            e = pr.setdefault(p["prompt_hash"], {"prompt_hash": p["prompt_hash"], "text": p["text"],
                                                 "template_version": p["template_version"], "rows": [],
                                                 "crlf_restored_from_export": bool(p.get("crlf_restored"))})
            e["rows"].append({"method_id": p["method_id"], "question_id": p["question_id"], "target": p["target"]})
    used_by = defaultdict(list)
    for r in data["results"]:
        used_by[r["prompt_hash"]].append(r["id"])
    for h, e in pr.items():
        e["used_by_result_ids"] = sorted(used_by[h])
        e["text_sha256"] = A.sha256(e["text"])
    parts["prompts"] = W.write_jsonl_parts(out, "prompts", [pr[h] for h in sorted(pr)], "prompt_hash")
    seen_resp, resp = {}, []
    for r in sorted(data["results"], key=lambda x: x["id"]):
        sh = A.sha256(r["response"] or "")
        rec = {k: r[k] for k in ("id", "request_key", "experiment_id", "question_id", "dataset", "model", "method_id",
                                 "method_version", "repeat_id", "prompt_hash", "predicted", "correct_letter",
                                 "is_correct", "error_kind", "finish_reason", "input_tokens", "output_tokens",
                                 "reasoning_tokens", "cost_usd", "provider", "model_version", "latency_ms",
                                 "created_at")}
        rec["result_id"] = rec.pop("id")
        rec["response_sha256"] = sh
        if sh in seen_resp:
            rec["response_ref_result_id"] = seen_resp[sh]
        else:
            rec["response"] = r["response"]
            seen_resp[sh] = rec["result_id"]
        resp.append(rec)
    parts["responses"] = W.write_jsonl_parts(out, "responses", resp, "result_id")
    parts["d27_preview"] = W.write_jsonl_parts(out, "d27_preview", prev, "question_id")
    W.write_csv(os.path.join(out, "overlaps.csv"), list(ov[0].keys()) if ov else ["kind"], ov)
    W.write_csv(os.path.join(out, "sensitivity.csv"), list(sens[0].keys()), sens)
    W.write_csv(os.path.join(out, "quality_by_group.csv"), list(groups[0].keys()), groups)
    W.write_csv(os.path.join(out, "leave_one_out.csv"), list(loo[0].keys()), loo)
    W.write_csv(os.path.join(out, "d27_variants.csv"), list(variants[0].keys()), variants)
    W.write_json(os.path.join(out, "dry_run_plan.json"), plan)
    W.write_json(os.path.join(out, "integrity.json"), integ)

    changed = [p for p in pairs if p["answer_changed"]]
    W.write_text(os.path.join(out, "changed_cases.md"), render_cases(changed, Q, rels_by_q, qinv_by_q, data, notes,
                                                                    run_id))
    prev_run = _previous_run(args.pum_root, run_id)
    prev_actions = None
    if prev_run and os.path.exists(os.path.join(args.pum_root, prev_run, "next_actions.json")):
        prev_actions = json.load(open(os.path.join(args.pum_root, prev_run, "next_actions.json"), encoding="utf-8"))
    rel_sent = [r for r in rels if r["send_status"] == "sent"]
    aud = {"semantic": dict(Counter(r["qual_semantic"] for r in rel_sent)),
           "error_code": dict(Counter(r["qual_error_code"] for r in rel_sent if r["qual_error_code"])),
           "importance": dict(Counter(r["qual_importance"] for r in rel_sent)),
           "semantic_x_importance": {f"{s}|{i}": n for (s, i), n in Counter(
               (r["qual_semantic"], r["qual_importance"]) for r in rel_sent).items()},
           "not_sent": dict(Counter(r["qual_semantic"] for r in rels if r["send_status"] != "sent")),
           "auto_flags_sent": dict(Counter(f.split("(")[0] for r in rel_sent for f in r["auto_flags"]).most_common()),
           "auto_vs_qual": _auto_vs_qual(rel_sent)}
    actions = build_actions(run_id, integ, links, ov, aud, qinv, vs_audit, errs, human_info, prev_actions, rels)
    W.write_json(os.path.join(out, "next_actions.json"), actions)

    in_hash_end = xlsx_io.input_hashes(args.input)
    integ.append(A.check("input_excel_hashes_unchanged(start==end)", in_hash_start == in_hash_end, "",
                         [k for k in in_hash_start if in_hash_start[k] != in_hash_end.get(k)]))
    W.write_json(os.path.join(out, "integrity.json"), integ)
    summary = {
        "schema_version": SCHEMA_VERSION, "run_id": run_id, "experiment_id": A.G3,
        "new_model_calls": 0, "paid_runs": 0, "db_access": "none (Excel dökümü)",
        "counts": counts, "expected_counts_mismatch": mism, "transitions": tr,
        "confirmatory_reproduction": conf, "subsets": subsets,
        "inventory": B.summary_counts(qinv, rels), "crlf_restoration": {k: (len(v) if isinstance(v, list) else v)
                                                                       for k, v in links["crlf"].items()},
        "enrichment_link": dict(Counter(v["status"] for v in links["enr"].values())),
        "audit": dict(aud, file=os.path.relpath(args.audit, args.repo_root).replace("\\", "/"), sha256=audit_sha,
                      human_decisions=human_info),
        "overlaps": {"by_kind": dict(Counter(o["kind"] for o in ov)), "same_story_different_task": ov_story,
                     "g3_any_input_overlap": ov_anyinput, "g3_any_overlap": len(ov_all)},
        "wrong_nlp_in_gains_correct_in_losses": wrong_nlp,
        "leave_one_out": {"delta_min": min(x["delta_pp"] for x in loo), "delta_max": max(x["delta_pp"] for x in loo),
                          "sign_flips": [x["excluded_question_id"] for x in loo if x["delta_pp"] <= 0]},
        "g1_g2_exploratory": gx, "d27": {"status": "not_run", "accuracy": None, "gain_loss": None,
                                        "variants": variants, "vs_audit_dev_only": vs_audit,
                                        "error_examples_count": {k: v for k, v in errs.items() if k.startswith("n_")}},
        "dry_run_plan": {"questions": plan["design"]["questions"], "calls": plan["design"]["calls_total"],
                         "cost_point_usd": plan["cost_estimate_usd"]["point"], "status": plan["status"]},
        "integrity": {"ok": sum(c["status"] == "ok" for c in integ), "warn": sum(c["status"] == "warn" for c in integ),
                      "fail": sum(c["status"] == "fail" for c in integ)},
        "tests": args.tests_status, "focus_cases": FOCUS,
    }
    W.write_json(os.path.join(out, "summary.json"), summary)
    W.write_text(os.path.join(out, "README.md"), render_readme(summary, run_id, parts, args, prev_run))
    files = W.file_hashes(out)
    manifest = {
        "schema_version": SCHEMA_VERSION, "run_id": run_id, "generated_at_utc": t0.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "start_commit": args.start_sha, "code_commit": args.code_sha, "reference_export_commit": args.ref_export_sha,
        "inputs": {"dir": "Data_export", "sha256": in_hash_start, "unchanged_during_run": in_hash_start == in_hash_end},
        "audit_file": {"path": summary["audit"]["file"], "sha256": audit_sha},
        "notes_file": {"path": os.path.relpath(args.notes, args.repo_root).replace("\\", "/"),
                       "sha256": W.sha256_file(args.notes) if os.path.exists(args.notes) else None},
        "config": {"d22": cfg, "d27": __import__("lab.nlp.registry", fromlist=["get"]).get("D27").config(),
                   "bootstrap": {"n_boot": G.N_BOOT, "seed": G.SEED, "cluster": "question"},
                   "holm_family": ["H1", "H2"]},
        "dependencies": _deps(), "platform": platform.platform(), "python": sys.version.split()[0],
        "row_counts": {k: sum(p["rows"] for p in v) for k, v in parts.items()},
        "jsonl_parts": parts, "files": files,
        "note": "manifest.json kendi hash listesinde yer almaz.",
    }
    W.write_json(os.path.join(out, "manifest.json"), manifest)
    print(json.dumps({"run_id": run_id, "out": out, "integrity": summary["integrity"], "counts": counts,
                      "mismatch": mism}, ensure_ascii=False))


def _auto_vs_qual(rel_sent):
    t = Counter()
    for r in rel_sent:
        flagged = any(f.startswith(("SENSE:", "ROLE:", "MOD:belief", "MOD:in_quote_as", "NEG:scope", "LESK:lexname"))
                      for f in r["auto_flags"])
        t[(("flagged" if flagged else "not_flagged"), r["qual_semantic"])] += 1
    return {f"{a}|{b}": n for (a, b), n in sorted(t.items())}


def _deps():
    out = {}
    for mod in ("spacy", "nltk", "openpyxl"):
        try:
            out[mod] = __import__(mod).__version__
        except Exception:  # noqa: BLE001
            out[mod] = None
    try:
        from ..nlp.base import nlp_model_id
        out["spacy_model"] = nlp_model_id()
    except Exception:  # noqa: BLE001
        pass
    return out


# ── vaka kartları ─────────────────────────────────────────────────────────────
def _clip(t, n=700):
    t = (t or "").replace("\r\n", "\n")
    return t if len(t) <= n else t[:n] + f" … [kesildi; tam metin questions.jsonl, {len(t)} karakter]"


def render_cases(changed, Q, rels_by_q, qinv_by_q, data, notes, run_id):
    resp = {r["id"]: r for r in data["results"]}
    order = {"fixed": 0, "broken": 1, "wrong_both_changed": 2}
    changed = sorted(changed, key=lambda p: (not p["applied"], order.get(p["transition"], 3), p["question_id"],
                                             p["model"]))
    L = [f"# Değişen çiftler — vaka kartları (G3, `{run_id}`)", "",
         "G3'te B00 ile D22 arasında şıkkı değişen **her** (soru, model) çifti. Önce D22'nin uygulandığı, sonra "
         "fallback çiftleri (prompt B00 ile birebir aynı → değişim yalnız örnekleme değişkenliği). Kaynak: "
         "`pairs.part*.jsonl`, `relations.part*.jsonl`, `responses.part*.jsonl`. Mekanizma notları araştırma "
         "amaçlı nitel yorumdur (sonuçlar görülerek yazıldı, kör DEĞİL); insan doğrulaması yok.", "",
         "| # | Çift | Veri seti | Geçiş | D22 uygulandı | B00 → D22 | Doğru |", "|---|---|---|---|---|---|---|"]
    for i, p in enumerate(changed, 1):
        L.append(f"| {i} | [{p['pair_id']}](#{p['pair_id'].lower()}) | {A.DS_SHORT[p['dataset']]} | {p['transition']} | "
                 f"{'evet' if p['applied'] else 'hayır'} | {p['b00_predicted']} → {p['d22_predicted']} | "
                 f"{p['correct_letter']} |")
    for p in changed:
        q = Q[p["question_id"]]
        qi = qinv_by_q[p["question_id"]]
        n = notes.get(p["pair_id"]) or notes.get(str(p["question_id"])) or {}
        L += ["", f"## {p['pair_id']}", "",
              f"- **Soru / model:** {p['question_id']} ({A.DS_SHORT[p['dataset']]}) · `{p['model']}` · "
              f"sonuç kimlikleri B00 `{p['b00_result_id']}`, D22 `{p['d22_result_id']}`",
              f"- **Geçiş:** `{p['transition']}` · B00 **{p['b00_predicted']}** → D22 **{p['d22_predicted']}** · "
              f"doğru etiket **{p['correct_letter']}** · D22 uygulandı: {'evet' if p['applied'] else 'hayır (fallback: ' + str(qi['fallback_reason']) + ')'}",
              f"- **Prompt hash:** B00 `{p['b00_prompt_hash'][:16]}` · D22 `{p['d22_prompt_hash'][:16]}`"
              f"{' (aynı prompt)' if p['prompts_identical'] else ''}", ""]
        if p["applied"]:
            L += ["**D22 eki (gönderilen blok):**", "", "```", qi["block_sent"], "```", "",
                  "**İlişkiler ve kör denetim:**", "", "| İlişki | Satır | Gönderildi | Kaynak ifade | Anlam | Önem | Hata | Otomatik işaret |",
                  "|---|---|---|---|---|---|---|---|"]
            for r in rels_by_q[p["question_id"]]:
                L.append(f"| {r['relation_id']} | `{r['line_text']}` | {r['send_status']} | \"{r['source_text']}\" | "
                         f"{r.get('qual_semantic') or '—'} | {r.get('qual_importance') or '—'} | "
                         f"{r.get('qual_error_code') or ''} | {', '.join(r['auto_flags'][:4])} |")
            srcs = sorted({(r["sentence_index"], r["sentence_text"].strip()) for r in rels_by_q[p["question_id"]]})
            L += ["", "**Kaynak cümleler:**", ""] + [f"> [{i}] {s}" for i, s in srcs]
        L += ["", f"**B00 seçimi ({p['b00_predicted']}):** {_clip(p['b00_option_text'])}", "",
              f"**D22 seçimi ({p['d22_predicted']}):** {_clip(p['d22_option_text'])}", "",
              f"**Doğru etiket ({p['correct_letter']}):** {_clip(p['correct_option_text'])}", "",
              f"**Anlatı:** {_clip(q['input'], 900)}", ""]
        for tag, rid in (("B00", p["b00_result_id"]), ("D22", p["d22_result_id"])):
            txt = (resp[rid]["response"] or "").strip().replace("\r\n", "\n")
            L.append(f"<details><summary>{tag} ham yanıt (son 500 karakter)</summary>\n\n```\n{txt[-500:]}\n```\n</details>")
        L += ["", f"**Olası mekanizma:** {n.get('mechanism') or _auto_mechanism(p, rels_by_q)}",
              f"**Belirsizlik:** {n.get('uncertainty') or 'Tek çekiliş; aynı prompt tekrarında değişim %3,8 (G3 fallback).'}"]
        if n.get("alt_hypotheses"):
            L.append(f"**Karşı açıklama:** {n['alt_hypotheses']}")
    return "\n".join(L) + "\n"


def _auto_mechanism(p, rels_by_q):
    if not p["applied"]:
        return "Prompt B00 ile birebir aynı; değişim yöntemden değil örnekleme değişkenliğinden (gürültü)."
    rs = [r for r in rels_by_q[p["question_id"]] if r["send_status"] == "sent"]
    bad = [r for r in rs if r.get("qual_semantic") == "yanlış"]
    return (f"{len(rs)} ilişki gönderildi; kör denetimde {len(bad)} yanlış. Nitel not yok "
            f"(annotations/g3_changed_case_notes_v1.json).")


# ── sorun listesi ─────────────────────────────────────────────────────────────
def build_actions(run_id, integ, links, ov, aud, qinv, vs_audit, errs, human_info, prev, rels):  # noqa: C901
    I = []

    def add(issue_id, priority, title, evidence, affected, files, fix, test, accept, uncertainty, status):
        I.append({"issue_id": issue_id, "priority": priority, "title": title, "evidence": evidence,
                  "affected": affected, "files_functions": files, "proposed_fix": fix, "regression_test": test,
                  "acceptance_criteria": accept, "uncertainty": uncertainty, "status": status})
    cr = links["crlf"]
    if cr["questions"] or cr["prompts"]:
        add("DATA-EXPORT-CRLF", "P1", "Excel dökümü CR (\\r) karakterini kaybediyor",
            {"questions_restored": cr["questions"], "prompts_restored": len(cr["prompts"]),
             "db_rows_with_cr_at_export_time": {"questions": 100, "model_responses": 3588, "lab_prompts": 401}},
            {"question_ids": cr["questions"]}, ["2026_Tez/lab/export_xlsx.py:norm", "2026_Tez/lab/pum/xlsx_io.py:read_table",
                                                "2026_Tez/lab/pum/d22_audit.py:restore_crlf"],
            "export_xlsx CR'yi _x000D_ olarak yazıyor (kodda düzeltildi); taze döküm alınmalı. Bu koşuda metinler "
            "kayıtlı hash ile doğrulanarak geri kuruldu.", "tests/test_pum.py::test_export_cr_escape_roundtrip",
            "Taze dökümde export_manifest.cr_escape var; restore_crlf hiçbir kaydı onarmak zorunda kalmıyor; "
            "integrity 'export.crlf_loss_restored_by_hash' sayıları 0.",
            "Model yanıtlarındaki CR geri kurulamaz (hash yok); 02_model_responses 3.588 satır etkilenmiş olabilir.",
            "fixed_in_code_pending_reexport")
    story = [o for o in ov if o["kind"] == "same_story_different_task"]
    if story:
        add("DATA-OVERLAP-BB-ARN", "P1", "G3 ARN sorgu anlatıları ana BIG-bench anlatılarıyla aynı",
            {"pairs": [(o["main_question_id"], o["g3_question_id"]) for o in story]},
            {"g3_question_ids": sorted({o["g3_question_id"] for o in story})},
            ["2026_Tez/select_g3.py:select (dışlama yalnız aynı veri setine bakıyordu)"],
            "Seçimde bütün benchmark'ların anlatı + seçenek metinlerini dışla (d27_preview.dry_run_plan bunu yapıyor).",
            "tests/test_pum.py::test_overlaps_detects_cross_benchmark",
            "Yeni bağımsız kümede overlaps.csv 'same_story_different_task' ve 'story_appears_as_choice' = 0.",
            "Görev farklı (atasözü vs analoji); etki büyük olasılıkla küçük — sensitivity.csv'de dışlamalı analiz var.",
            "open")
    sac = [o for o in ov if o["kind"] == "story_appears_as_choice"]
    if sac:
        add("DATA-OVERLAP-STORY-AS-CHOICE", "P2", "Ana küme sorgu anlatıları G3 seçeneklerinde geçiyor",
            {"n": len(sac), "examples": [(o["main_question_id"], o["g3_question_id"], o["g3_role"],
                                          o["g3_role_is_gold"]) for o in sac[:10]]},
            {"g3_question_ids": sorted({o["g3_question_id"] for o in sac})},
            ["2026_Tez/select_g3.py:select (çeldirici tekrarına izin)"],
            "Ön kayıtta belirtilmişti (çeldirici tekrarı); duyarlılık analizinde dışla, yeni kümede yasakla.",
            "tests/test_pum.py::test_overlaps_detects_cross_benchmark",
            "sensitivity.csv 'excl any input-level overlap' satırı raporlandı; yeni kümede 0.",
            "Gold rolünde tekrar var mı: overlaps.csv g3_role_is_gold sütunu.", "open")
    sent = [r for r in rels if r["send_status"] == "sent"]

    def codes(c):
        return [r["relation_id"] for r in sent if r.get("qual_error_code") == c and r.get("qual_semantic") == "yanlış"]
    mapping = [("D22-SENSE-POLYSEMY", "çok_anlamlı_fiil", "Çok anlamlı fiil yanlış ilişkiye eşleniyor",
                "D27 sense_check (bağımlılık örüntüsü + Lesk sınıf uyumu)", "tests/test_pum.py::test_d27_sense_contrasts"),
               ("D22-IDIOM", "deyim", "Deyim / parçacıklı kullanım ilişki sayılıyor", "D27 LOSE_IDIOMS ve deyim kuralları",
                "tests/test_pum.py::test_d27_sense_contrasts"),
               ("D22-ROLE-DIRECTION", "rol_yön", "Rol / yön hatası (edilgen, özne-nesne)", "D27 role_check (edilgen yön düzeltmesi)",
                "tests/test_pum.py::test_d27_passive_and_modality"),
               ("D22-MODALITY-BELIEF", "kip_inanç", "İnanç / alıntı / niyet gerçekleşmiş olay gibi sunuluyor",
                "D27 role_check (reported / belief etiketi, olumsuz niyet eleme)", "tests/test_pum.py::test_d27_passive_and_modality"),
               ("D22-NEG-SCOPE", "kapsam_olumsuzluk", "Olumsuzluk kapsamı hatası", "D27 olumsuz niyet kuralı; kapsam için yeni kural gerekli",
                "tests/test_pum.py::test_d27_passive_and_modality"),
               ("D22-PRONOUN", "zamir", "Çözümlenmemiş / belirsiz zamir", "D27 zamir belirsizliği cezası",
                "tests/test_pum.py::test_d27_passive_and_modality"),
               ("D22-MISSING-ARG", "eksik_argüman", "Eksik argüman yanıltıcı ilişki üretiyor", "D27 zorunlu nesne cezası",
                "tests/test_pum.py::test_d27_passive_and_modality")]
    for iid, code, title, fix, test in mapping:
        ids = codes(code)
        if ids:
            add(iid, "P1" if len(ids) >= 10 else "P2", title, {"audit_wrong_sent_relations": len(ids), "relation_ids": ids},
                {"question_ids": sorted({int(x.split("-")[1]) for x in ids})},
                ["2026_Tez/lab/nlp/narrative_core.py:relations", "2026_Tez/lab/nlp/cara.py"], fix, test,
                "Yeni bağımsız kümede insan denetimiyle bu koddaki yanlış oranı D22'ye göre düşük; D27 önizlemesinde "
                "bu ilişkiler eleniyor/düzeltiliyor (d27_preview).",
                "Etiketler tek kör LLM denetçisinin yargısı; insan doğrulaması yok.",
                "addressed_in_D27_preview_not_validated")
    low = [r["relation_id"] for r in sent if r.get("qual_importance") in ("ilgisiz",)]
    sec = [r["relation_id"] for r in sent if r.get("qual_importance") == "ikincil"]
    add("D22-SALIENCE", "P2", "D22 önem ayrımı yapmıyor (ikincil/ilgisiz ilişkiler gönderiliyor)",
        {"secondary": len(sec), "irrelevant": len(low)}, {"relation_ids": low + sec[:20]},
        ["2026_Tez/lab/nlp/narrative_methods.py:RelationalAbstraction._lines", "2026_Tez/lab/nlp/cara.py:salience"],
        "D27 önem süzgeci (açıklanabilir bileşenler).", "tests/test_pum.py::test_d27_salience_not_position_only",
        "D27 önizlemesinde ikincil/ilgisiz gönderim oranı düşük, doğru+merkezi eleme oranı düşük.",
        "Önem etiketleri LLM yargısı; D27 önem puanı kalibre edilmemiştir.", "addressed_in_D27_preview_not_validated")
    if errs["n_rejected_but_audit_correct_central"]:
        add("D27-OVERFILTER", "P1", "D27 doğru ve merkezi ilişkileri de eliyor",
            {"n": errs["n_rejected_but_audit_correct_central"],
             "examples": [e["relation_id"] for e in errs["rejected_but_audit_correct_central"]],
             "correct_kept_share": vs_audit["correct_kept_share"]},
            {}, ["2026_Tez/lab/nlp/cara.py:salience", "2026_Tez/lab/nlp/cara.py:role_check"],
            "Önem eşiği / zamir cezası gözden geçirilmeli; ablation (D27-xsal, D27-xrole) karşılaştırması d27_variants.csv.",
            "tests/test_pum.py::test_d27_salience_not_position_only",
            "Bağımsız (G3 dışı) geliştirme örneğinde doğru+merkezi tutma oranı ≥ 0,8 (insan etiketiyle).",
            "G3 geliştirme verisi oldu; burada ayar yapılırsa yeni bağımsız test zorunlu.", "open")
    if errs["n_kept_but_audit_wrong"]:
        add("D27-UNDERFILTER", "P2", "D27 denetimde yanlış bulunan bazı ilişkileri tutuyor",
            {"n": errs["n_kept_but_audit_wrong"], "examples": [e["relation_id"] for e in errs["kept_but_audit_wrong"]],
             "wrong_rejected_share": vs_audit["wrong_rejected_share"]}, {},
            ["2026_Tez/lab/nlp/cara.py:sense_check", "2026_Tez/lab/nlp/cara.py:role_check"],
            "Hata kodlarına göre yeni kurallar (bkz. relations.jsonl qual_error_code).", "tests/test_pum.py",
            "Bağımsız örnekte yanlış ilişki eleme oranı ≥ 0,7 (insan etiketiyle).", "Aynı.", "open")
    if links["enr"].get(100838, {}).get("status", "").startswith("linked_by_text_hash"):
        add("CACHE-CROSS-QUESTION-ID", "P3", "Zenginleştirme önbelleği metin hash'iyle başka soru kimliğine bağlı",
            {"100838": links["enr"][100838]["cache_question_id"]}, {"question_ids": [100838]},
            ["2026_Tez/lab/enrich.py:Enricher.enrich_text", "2026_Tez/lab/store.py:put_enrichment"],
            "Önbellek kaydında question_id tek değer; ilk kullanan soru yazılıyor. Bağlantı text_hash + yöntem + "
            "sürüm + config ile yapılmalı (pum bunu yapıyor).", "tests/test_pum.py::test_link_by_text_hash",
            "pum integrity 'enrichments.linked' 152/152 ve çapraz bağlantılar işaretli.",
            "Davranış doğru; yalnız raporlama/izlenebilirlik sorunu.", "mitigated_in_pum")
    nolegend = [q["question_id"] for q in qinv if q["applied"] and not q["legend_sent"]
                and any(ch.isupper() and "_" in tok for tok in q["block_sent"].split() for ch in tok[:1])]
    if nolegend:
        add("D22-LEGEND-DROPPED", "P3", "Bazı bloklarda kimlik (PERSON_1…) var ama 'Arguments' açıklaması gönderilmemiş",
            {"question_ids": nolegend}, {"question_ids": nolegend},
            ["2026_Tez/lab/nlp/narrative_methods.py:fit_lines"], "Açıklama satırına bütçe önceliği ver ya da kimlik kullanma.",
            "tests/test_pum.py", "Gönderilen her kimliğin açıklaması blokta.", "Etkisi bilinmiyor.", "open")
    add("AUDIT-HUMAN-PENDING", "P1", "İnsan doğrulaması yapılmadı",
        human_info, {}, ["Data_export/pum/human_decisions/d22_g3_relations.csv"],
        "Tez yazarı/danışman human_* sütunlarını doldurmalı; sonraki koşu otomatik birleştirir.",
        "tests/test_pum.py::test_human_decisions_preserved", "≥ 1 bağımsız insan tüm gönderilen ilişkileri etiketledi; "
        "Cohen κ (insan × qual) raporlandı.", "—", "open" if human_info["filled"] == 0 else "in_progress")
    add("AUDIT-SINGLE-ANNOTATOR", "P2", "Her ilişkiyi tek kör LLM denetçisi etiketledi (uyum ölçülmedi)",
        {"annotators": 3, "overlap": 0}, {}, ["2026_Tez/lab/pum/annotations/d22_g3_relation_audit_v1.csv"],
        "Rastgele %25 alt kümeyi ikinci bir denetçiye ver, κ hesapla.", "—", "κ ≥ 0,6 ya da uyuşmazlıklar insan kararıyla çözülmüş.",
        "—", "open")
    add("D27-NOT-RUN", "P1", "D27'nin doğruluk etkisi bilinmiyor (yeni deney yapılmadı)",
        {"preview_only": True}, {}, ["Data_export/pum/<run>/dry_run_plan.json"],
        "Önce D27 kurallarını dondur + ön kayıt; sonra bağımsız, benchmark'lar arası tekrarsız kümede B00 vs D27 (ücretli, onay gerekli).",
        "—", "Ön kayıtlı H1 sonucu raporlandı.", "—", "open")
    for c in integ:
        if c["status"] == "fail":
            add(f"INTEGRITY-{c['check'][:40]}", "P1", f"Bütünlük denetimi başarısız: {c['check']}", c, {}, [], "İncele",
                "—", "Denetim ok.", "—", "open")
    # önceki koşuyla karşılaştırma
    prev_ids = {i["issue_id"]: i for i in (prev or {}).get("issues", [])}
    cur_ids = {i["issue_id"] for i in I}
    for i in I:
        i["delta_vs_previous_run"] = "new" if prev is not None and i["issue_id"] not in prev_ids else (
            "still_open" if prev is not None else "first_run")
    resolved = [{"issue_id": k, "previous_status": v["status"]} for k, v in prev_ids.items() if k not in cur_ids]
    return {"run_id": run_id, "previous_run": (prev or {}).get("run_id"), "issues": I, "resolved_since_previous": resolved}


def render_readme(s, run_id, parts, args, prev_run):
    c, h = s["counts"], s["confirmatory_reproduction"]
    a = s["audit"]
    v = {x["variant"]: x for x in s["d27"]["variants"]}

    def plink(name):
        return ", ".join(f"[{p['file']}]({p['file']})" for p in parts[name])
    sub = s["subsets"]
    L = [f"# PUM 01 koşusu `{run_id}` — D22 denetimi, kazanım/kayıp, D27 önizlemesi", "",
         f"Deney `{s['experiment_id']}` · **yeni model çağrısı: 0** · ücretli koşu: 0 · canlı DB: yok (Excel dökümü). "
         f"Başlangıç commit `{args.start_sha}`, kod commit `{args.code_sha}`, referans döküm `{args.ref_export_sha}`. "
         f"Önceki koşu: {prev_run or 'yok'}.", "",
         "## Kesin sayılar", "",
         "| Ölçü | Değer |", "|---|---|",
         f"| Çağrı / çift | {c['calls']} / {c['pairs']} |",
         f"| Doğru kalan / yanlış kalan / düzelen / bozulan | {c['correct_both']} / {c['wrong_both']} "
         f"(şık değiştiren {s['transitions']['wrong_both_changed']}) / {c['fixed']} / {c['broken']} |",
         f"| D22 uygulanan: çift (soru) · düzelen/bozulan | {c['applied_pairs']} ({c['applied_questions']}) · "
         f"{c['applied_fixed']}/{c['applied_broken']} |",
         f"| Fallback: çift (soru) · düzelen/bozulan | {c['fallback_pairs']} ({c['fallback_questions']}) · "
         f"{c['fallback_fixed']}/{c['fallback_broken']} |",
         f"| H1 (tümü) | {h['H1']['acc_b00_pct']} → {h['H1']['acc_d22_pct']} · Δ {h['H1']['delta_pp']} "
         f"[{h['H1']['ci95'][0]}, {h['H1']['ci95'][1]}] · McNemar {h['H1']['mcnemar_p']} · Holm {h['H1']['mcnemar_p_holm']} · "
         f"**{h['H1']['decision']}** |",
         f"| H2 (MORABLES) | {h['H2']['acc_b00_pct']} → {h['H2']['acc_d22_pct']} · Δ {h['H2']['delta_pp']} "
         f"[{h['H2']['ci95'][0]}, {h['H2']['ci95'][1]}] · Holm {h['H2']['mcnemar_p_holm']} · **{h['H2']['decision']}** |",
         f"| Uygulanan / fallback Δ | {sub['applied']['delta_pp']} [{sub['applied']['ci95'][0]}, {sub['applied']['ci95'][1]}]"
         f" / {sub['fallback']['delta_pp']} [{sub['fallback']['ci95'][0]}, {sub['fallback']['ci95'][1]}] |",
         f"| Düzeltme oranı (B00 yanlışlar içinde) / bozma oranı (B00 doğrular içinde) | "
         f"{h['H1']['fixed']}/{h['H1']['b00_wrong']} = {h['H1']['fix_rate_among_b00_wrong']} / "
         f"{h['H1']['broken']}/{h['H1']['b00_correct']} = {h['H1']['break_rate_among_b00_correct']} |",
         f"| İlişki envanteri | {s['inventory']['relations_total']} aday, gönderilen {s['inventory']['send_status'].get('sent')} |",
         f"| Kör denetim (gönderilen) | {a['semantic']} · önem {a['importance']} |",
         f"| D27 kapsam (önizleme) | {v['D27']['applied']}/152 (%{v['D27']['coverage_pct']}); D22 {v['D22']['applied']}/152 · doğruluk: **not_run** |",
         f"| Bütünlük denetimi | ok {s['integrity']['ok']} · warn {s['integrity']['warn']} · fail {s['integrity']['fail']} |",
         f"| Beklenen sayılarla fark | {s['expected_counts_mismatch'] or 'yok'} |", "",
         "## Farklılıklar (pum_prompt'taki beklentilere ve referans döküme göre)", "",
         f"- **Excel CR kaybı:** {s['crlf_restoration']['questions']} G3 sorusu ve {s['crlf_restoration']['prompts']} prompt "
         "metninde Excel dökümü `\\r\\n`'i `\\n`'e çevirmiş. Metinler kayıtlı prompt hash'i ve önbellek text_hash'i ile "
         "birebir doğrulanarak geri kuruldu (`d22_audit.restore_crlf`). Kaynak Excel'ler değiştirilmedi.",
         f"- **Önbellek bağlantısı:** {s['enrichment_link']}. 100838'in D22 çıktısı metni aynı olan ana soru 42 kimliğiyle "
         "önbelleklenmiş; bağlantı text_hash + yöntem + sürüm + config + alan ile kuruldu ve işaretlendi.",
         f"- **Örtüşme:** {s['overlaps']['by_kind']}.",
         "", "## Dosyalar", "",
         f"- [summary.json](summary.json) · [manifest.json](manifest.json) · [integrity.json](integrity.json) · "
         f"[next_actions.json](next_actions.json)",
         f"- [changed_cases.md](changed_cases.md) — değişen {c['pairs'] and sum(1 for _ in range(0))}"
         "çiftlerin vaka kartları",
         f"- Sorular (etiketsiz, kör): {plink('questions')} · Etiketler (ayrı): {plink('labels')}",
         f"- İlişkiler: {plink('relations')} · Kör denetim tablosu: [blind_review.csv](blind_review.csv)",
         f"- Çiftler: {plink('pairs')}",
         f"- Prompt'lar: {plink('prompts')} · Yanıtlar: {plink('responses')}",
         f"- D22–D27 önizleme: {plink('d27_preview')} · [d27_variants.csv](d27_variants.csv) · "
         f"[dry_run_plan.json](dry_run_plan.json)",
         "- [overlaps.csv](overlaps.csv) · [sensitivity.csv](sensitivity.csv) · [quality_by_group.csv](quality_by_group.csv)"
         " · [leave_one_out.csv](leave_one_out.csv)", "",
         "## Alan sözlüğü (kısa)", "",
         "- `pairs`: `pair_id` = G3-<soru>-<GPT|LLAMA|R1>; `transition` ∈ correct_both · wrong_both_same · "
         "wrong_both_changed · fixed · broken; `applied` = D22 bloğu gönderildi; `prompts_identical` = fallback; "
         "`*_result_id` → `responses.result_id`; `*_prompt_hash` → `prompts.prompt_hash`; `question_error_class` / "
         "`question_importance_class` = gönderilen ilişkilerin kör denetim özeti (soru düzeyi; model cevabı çoğaltılmaz).",
         "- `relations`: `relation_id` = G3-<soru>-R<sıra>; `send_status` ∈ sent · not_sent_max_relations · "
         "not_sent_duplicate_of_Rxx · not_sent_budget; `*_char` = özgün (CR'li) anlatıdaki karakter aralığı; "
         "`auto_flags` = kural işareti (karar değil); `qual_*` = kör nitel denetim; `human_*` = insan kararı (boş).",
         "- `d27_preview`: her varyant için blok, fallback, ek token, prompt hash; `D27_trace` aday başına anlam / rol / "
         "önem kararı ve nedenleri; `d27_accuracy` = null, `d27_status` = not_run.",
         "- `responses`: tekrarlı yanıt metni bir kez saklanır (`response_ref_result_id`).", "",
         "## Çalıştırma", "", "```", "cd 2026_Tez",
         "python -m lab.pum.cli run --input ../Data_export --pum-root ../Data_export/pum \\",
         f"    --start-sha {args.start_sha} --code-sha <kod commit> --sources-root ..", "```",
         "Aynı girdi + aynı kod → aynı içerik (zaman damgası ve run_id dışında). Testler: "
         "`python -m pytest -q tests` (sonuç: summary.json → tests).", "",
         "## Sınırlılıklar", "",
         "- Kör denetim LLM yargısıdır (3 bağımsız alt ajan, her ilişki tek denetçi); insan doğrulaması yok. Ana oturum "
         "G3 toplu sonuçlarını önceden biliyordu; pum_prompt bazı vakaları adıyla anıyor → tam körlük iddia edilmez.",
         "- Vaka kartlarındaki mekanizma notları sonuçlar görülerek yazıldı.",
         "- Alt gruplar küçük; aynı sorunun 3 model çifti bağımlıdır (bootstrap soru düzeyinde kümelenir).",
         "- Fallback çiftleri farklı sorulardır; nedensel kontrol değil, gürültü göstergesi.",
         "- D27 yalnız önizlendi; G3 artık D27 için geliştirme verisi.", "",
         "## Takip sırası", "",
         "1. [changed_cases.md](changed_cases.md) → 2. [next_actions.json](next_actions.json) → 3. "
         "[summary.json](summary.json) → 4. [blind_review.csv](blind_review.csv) → 5. [d27_variants.csv](d27_variants.csv)"
         " ve d27_preview → 6. [sensitivity.csv](sensitivity.csv) → 7. [manifest.json](manifest.json) ile hash doğrulama."]
    return "\n".join(L).replace("değişen 0çiftlerin", "değişen çiftlerin") + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python -m lab.pum.cli")
    sp = ap.add_subparsers(dest="cmd", required=True)
    b = sp.add_parser("blind")
    b.add_argument("--input", required=True)
    b.add_argument("--out", required=True)
    r = sp.add_parser("run")
    r.add_argument("--input", required=True)
    r.add_argument("--pum-root", required=True)
    r.add_argument("--start-sha", required=True)
    r.add_argument("--code-sha", required=True)
    r.add_argument("--ref-export-sha", default="7a0e5c3")
    r.add_argument("--run-id", default=None)
    r.add_argument("--audit", default=AUDIT_DEFAULT)
    r.add_argument("--notes", default=NOTES_DEFAULT)
    r.add_argument("--sources-root", default="..")
    r.add_argument("--repo-root", default="..")
    r.add_argument("--tests-status", default="not_recorded")
    r2 = sp.add_parser("run02", help="PUM 02: D27 filtre denetimi, 1.1.0 adayları, F01, deney hazırlığı")
    r2.add_argument("--input", required=True)
    r2.add_argument("--pum-root", required=True)
    r2.add_argument("--start-sha", required=True)
    r2.add_argument("--code-sha", required=True)
    r2.add_argument("--ref-sha", default="0a94afd")
    r2.add_argument("--pum01", default="20261220T001555Z-6c00905")
    r2.add_argument("--run-id", default=None)
    r2.add_argument("--audit", default=AUDIT_DEFAULT)
    r2.add_argument("--sources-root", default="..")
    r2.add_argument("--repo-root", default="..")
    r2.add_argument("--tests-status", default="not_recorded")
    a = ap.parse_args(argv)
    if a.cmd == "run02":
        from .pum02 import cmd_run02
        return cmd_run02(a)
    {"blind": cmd_blind, "run": cmd_run}[a.cmd](a)


if __name__ == "__main__":
    main()
