"""
CDPE komutları (docs/CDPE.md). Deney çalıştırma genel hattan yapılır (lab.cli plan/run/approve);
bu modül API çağrısı YAPMAZ.

  python -m lab.cdpe_cli analyze                      # Faz C0: 400 sorunun tamamı, yalnız NLP (API yok)
  python -m lab.cdpe_cli estimate --phase C3 --methods CDPE_V1_MINIMAL [--models ...]
                                                      # maliyet tahmini (deney kaydı açmaz, çağrı yok)
  python -m lab.cdpe_cli report --experiment-id PC1-...   # CDPE metrikleri + CSV/JSON dışa aktarım

Çıktılar: docs/reports/cdpe/ (LAB_REPORT_DIR/cdpe).
"""
import argparse
import csv
import json
import os
import re
import sys
from collections import Counter, defaultdict

from .common import DATASET_ORDER, approx_tokens, label, letters_for
from .nlp import connective_analyzer as CA
from .nlp.cdpe import CATEGORIES, analyze_item, analyzer_id, category, render_section, select_devset
from .prompts import build_prompt

SHORT = {"bigbench_abstract_narrative": "BB", "arn": "ARN", "morables": "MOR", "analobench": "ANB"}
VARIANTS = ["MINIMAL", "SEMANTIC", "EXTENDED"]
# Sözlükte olmayan olası bağlaçlar (yalnız raporlama): D08 sözlüğü + PDTB'de açık bağlaç olarak geçen yaygın ifadeler
EXTRA_CANDIDATES = ["then", "also", "later", "afterwards", "afterward", "meanwhile", "whenever", "finally",
                    "eventually", "indeed", "in fact", "for example", "for instance", "except", "in the end", "nor",
                    "in other words", "in turn", "subsequently", "previously", "earlier", "thereafter",
                    "by contrast", "conversely", "at the same time", "until then", "by then"]
AUDIT_WORDS = {"as", "since", "while", "for", "so", "but", "before", "after", "and", "once", "until", "when", "or",
               "yet", "still", "without", "if"}


def _out_dir():
    from .cli import REPORT_DIR
    d = os.path.join(REPORT_DIR, "cdpe")
    os.makedirs(d, exist_ok=True)
    return d


def _write(name, text):
    path = os.path.join(_out_dir(), name)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"→ {path}")
    return path


def _pct(a, b, d=0):
    return f"{100 * a / b:.{d}f}%" if b else "—"


def _f(x, d=1, sign=False):
    if x is None:
        return "—"
    return f"{x:+.{d}f}" if sign else f"{x:.{d}f}"


# ── Faz C0: yalnız NLP analizi ────────────────────────────────────────────────
def corpus_analysis(questions: list) -> dict:
    """Bütün sorular için CDPE analizi + varyant başına eklenen token (B00 prompt'una göre). API yok."""
    rows = []
    for q in questions:
        an = analyze_item(q["input"], q["choices"])
        base = build_prompt(q["dataset"], q["input"], q["choices"], "B00")
        added = {}
        for v in VARIANTS:
            sec = render_section(an, q["dataset"], v)
            added[v] = approx_tokens(build_prompt(q["dataset"], q["input"], q["choices"], "SECTION",
                                                  extra_section=sec)) - approx_tokens(base) if sec else 0
        rows.append({"question_id": q["question_id"], "dataset": q["dataset"], "label": label(q["dataset"], q["question_id"]),
                     "analysis": an, "added_tokens": added, "b00_tokens": approx_tokens(base)})
    return {"analyzer": analyzer_id(), "rows": rows}


def missed_candidates(questions: list) -> list:
    from .nlp.discourse import LEXICON
    cands = sorted({" ".join(k) for k in LEXICON} | set(EXTRA_CANDIDATES))
    cands = [c for c in cands if c not in CA.INDEX]
    texts = [q["input"] for q in questions] + [c for q in questions for c in q["choices"]]
    out = []
    for c in cands:
        rx = re.compile(r"(?<![\w-])" + re.escape(c).replace(r"\ ", r"\s+") + r"(?![\w-])", re.I)
        n = sum(len(rx.findall(t)) for t in texts)
        if n:
            out.append((c, n))
    return sorted(out, key=lambda x: -x[1])


def pos_audit(questions: list, rows: list) -> dict:
    """Yalnız rapor: süzgeçten geçen çok anlamlı tek kelimelik adayların spaCy POS/bağımlılık dağılımı.
    CDPE prompt'unda spaCy KULLANILMAZ; bu, yanlış tespit oranını tahmin etmek için bir denetimdir."""
    try:
        from .nlp.base import parse
    except Exception as e:  # noqa: BLE001
        return {"error": f"{type(e).__name__}: {e}"}
    qs = {q["question_id"]: q for q in questions}
    tally = defaultdict(Counter)
    for r in rows:
        q = qs[r["question_id"]]
        texts = [(q["input"], r["analysis"]["source"])] + list(zip(q["choices"], r["analysis"]["options"]))
        for text, a in texts:
            targets = [(c["connective"], s) for c in a["connectives"] if c["connective"] in AUDIT_WORDS
                       for s, _ in c["spans"]]
            if not targets:
                continue
            try:
                doc = parse(text)
            except Exception as e:  # noqa: BLE001
                return {"error": f"{type(e).__name__}: {e}"}
            by_idx = {t.idx: t for t in doc}
            for conn, s in targets:
                t = by_idx.get(s)
                if t is None:
                    tally[conn]["?"] += 1
                    continue
                if t.dep_ == "prep" and any(c.dep_ in ("pobj",) for c in t.children):
                    kind = "phrase (prep + noun phrase)"
                elif t.dep_ in ("mark", "cc", "advmod", "preconj") or t.pos_ in ("SCONJ", "CCONJ"):
                    kind = "clausal / discourse"
                else:
                    kind = f"other ({t.pos_}/{t.dep_})"
                tally[conn][kind] += 1
    return {"tally": {k: dict(v) for k, v in tally.items()}}


def analysis_markdown(questions, res, missed, audit, dev) -> str:
    rows = res["rows"]
    by_ds = defaultdict(list)
    for r in rows:
        by_ds[r["dataset"]].append(r)
    L = ["# CDPE Faz C0 — bağlaç kapsam analizi (API çağrısı yok)", "",
         f"Analizör: `{res['analyzer']}` · {len(rows)} soru (4 benchmark × 100) · kaynak anlatı ve her seçenek ayrı "
         "analiz edildi. Doğru cevap kullanılmadı.", "",
         "## 1. Kapsam", "",
         "| Set | Soru | Kaynakta bağlaç | Seçeneklerde bağlaç (soru) | Herhangi bir metinde | Bağlaçsız kaynak | "
         "Bağlaçsız seçenek / toplam seçenek |", "|---|---|---|---|---|---|---|"]
    tot = Counter()
    for ds in DATASET_ORDER:
        rs = by_ds.get(ds, [])
        if not rs:
            continue
        c = Counter()
        for r in rs:
            a = r["analysis"]
            src = a["source"]["n_hits"] > 0
            opt = any(o["n_hits"] for o in a["options"])
            c["n"] += 1
            c["src"] += src
            c["opt"] += opt
            c["any"] += src or opt
            c["opts"] += len(a["options"])
            c["opt_empty"] += sum(1 for o in a["options"] if not o["n_hits"])
        tot.update(c)
        L.append(f"| {SHORT[ds]} | {c['n']} | {c['src']} ({_pct(c['src'], c['n'])}) | {c['opt']} | {c['any']} | "
                 f"{c['n'] - c['src']} | {c['opt_empty']} / {c['opts']} |")
    L.append(f"| **Toplam** | {tot['n']} | {tot['src']} ({_pct(tot['src'], tot['n'])}) | {tot['opt']} | {tot['any']} | "
             f"{tot['n'] - tot['src']} | {tot['opt_empty']} / {tot['opts']} |")

    src_hits = Counter()
    opt_hits = Counter()
    rel_hits = Counter()
    cat_texts = Counter()
    poly_hits = high_hits = all_hits = 0
    excl = Counter()
    raw = 0
    for r in rows:
        a = r["analysis"]
        for role, an in [("src", a["source"])] + [("opt", o) for o in a["options"]]:
            for c in an["connectives"]:
                (src_hits if role == "src" else opt_hits)[c["connective"]] += c["count"]
                all_hits += c["count"]
                poly_hits += c["count"] if c["polysemous"] else 0
                high_hits += c["count"] if c["high_ambiguity"] else 0
                for rel in c["relations"]:
                    rel_hits[rel] += c["count"]
            for cat in an["categories"]:
                cat_texts[cat] += 1
            for e in an["excluded"]:
                excl[e["rule"]] += 1
            raw += an["n_hits"] + len(an["excluded"])
    n_src = sum(r["analysis"]["source"]["n_hits"] for r in rows)
    n_opt = sum(o["n_hits"] for r in rows for o in r["analysis"]["options"])
    L += ["", "## 2. Bağlaç sayıları", "",
          f"- Kaynak anlatılarda: **{n_src}** bağlaç ({sum(r['analysis']['source']['n_types'] for r in rows)} soru×tür)",
          f"- Seçeneklerde: **{n_opt}** bağlaç",
          f"- Çok anlamlı (birden fazla aday ilişki): **{poly_hits}** / {all_hits} ({_pct(poly_hits, all_hits)}); "
          f"bağlaç dışı kullanımı da sık olan (HIGH_AMBIGUITY): {high_hits} ({_pct(high_hits, all_hits)})",
          "", "En sık bağlaçlar (kaynak | seçenek):", "", "| # | Kaynak | n | Seçenek | n |", "|---|---|---|---|---|"]
    s_top, o_top = src_hits.most_common(20), opt_hits.most_common(20)
    for i in range(max(len(s_top), len(o_top))):
        s = s_top[i] if i < len(s_top) else ("", "")
        o = o_top[i] if i < len(o_top) else ("", "")
        L.append(f"| {i + 1} | {s[0]} | {s[1]} | {o[0]} | {o[1]} |")
    L += ["", "## 3. İlişki kategorileri", "",
          "| Kategori | Metin sayısı (kaynak+seçenek) | Aday ilişki geçişi |", "|---|---|---|"]
    cat_hits = Counter()
    for rel, n in rel_hits.items():
        cat_hits[category(rel)] += n
    for cat in CATEGORIES:
        L.append(f"| {cat} | {cat_texts.get(cat, 0)} | {cat_hits.get(cat, 0)} |")
    L += ["", "Ayrıntılı aday ilişki: " + ", ".join(f"{k} {v}" for k, v in rel_hits.most_common())]
    L += ["", "## 4. Prompt'a eklenen token (yaklaşık, B00'a göre; bağlaçsız soruda 0)", "",
          "| Set | B00 prompt | " + " | ".join(VARIANTS) + " | EXTENDED en fazla |", "|---|---|---|---|---|---|"]
    for ds in DATASET_ORDER + ["all"]:
        rs = rows if ds == "all" else by_ds.get(ds, [])
        if not rs:
            continue
        mean = lambda xs: sum(xs) / len(xs)   # noqa: E731
        L.append(f"| {'**Tümü**' if ds == 'all' else SHORT[ds]} | {mean([r['b00_tokens'] for r in rs]):.0f} | " +
                 " | ".join(f"{mean([r['added_tokens'][v] for r in rs]):.0f}" for v in VARIANTS) +
                 f" | {max(r['added_tokens']['EXTENDED'] for r in rs)} |")
    L += ["", "## 5. Yanlış tespitler — bağlaç dışı kullanım süzgeci", "",
          f"Ham yüzey adayı: {raw} · süzgeçten geçen: {raw - sum(excl.values())} · dışlanan: {sum(excl.values())}", "",
          "| Kural | Dışlanan | Açıklama |", "|---|---|---|"]
    for rule, desc in CA.FILTER_RULES.items():
        L.append(f"| {rule} | {excl.get(rule, 0)} | {desc} |")
    L += ["", "Süzgeçten GEÇEN çok anlamlı adayların spaCy denetimi (yalnız rapor; CDPE spaCy kullanmaz). "
          "'phrase' = edat + isim öbeği, PDTB'de açık bağlaç sayılmaz (yan cümle almıyor) → olası yanlış pozitif:", ""]
    if "error" in audit:
        L.append(f"- spaCy denetimi yapılamadı: {audit['error']}")
    else:
        L += ["| Aday | Toplam | yan cümle/söylem | edat + isim öbeği | diğer |", "|---|---|---|---|---|"]
        for conn, t in sorted(audit["tally"].items(), key=lambda x: -sum(x[1].values())):
            n = sum(t.values())
            cl = t.get("clausal / discourse", 0)
            ph = t.get("phrase (prep + noun phrase)", 0)
            L.append(f"| {conn} | {n} | {cl} ({_pct(cl, n)}) | {ph} ({_pct(ph, n)}) | {n - cl - ph} |")
    L += ["", "## 6. Sözlükte olmayan olası bağlaçlar (derlemde geçiş sayısı)", "",
          ", ".join(f"{c} ({n})" for c, n in missed) or "—",
          "", "Bu ifadeler CDPE_V1'de tespit edilmez (sözlük kullanıcının modülüdür; ekleme ayrı karar gerektirir).",
          "", "## 7. Kaynak × seçenek ilişki kümesi benzerliği (yalnız kayıt; prompt'a yazılmaz)", "",
          "| Set | Ölçüldü | Tek taraf boş | Ölçülemedi (iki taraf boş) | Ortalama Jaccard (ölçülen) |",
          "|---|---|---|---|---|"]
    for ds in DATASET_ORDER:
        st = Counter()
        js = []
        for r in by_ds.get(ds, []):
            for c in r["analysis"]["comparisons"]:
                st[c["status"]] += 1
                if c["status"] == "measured":
                    js.append(c["jaccard"])
        L.append(f"| {SHORT[ds]} | {st['measured']} | {st['one_side_empty']} | {st['not_measurable']} | "
                 f"{_f(sum(js) / len(js), 3) if js else '—'} |")
    L += ["", "## 8. Geliştirme kümesi (Faz C1, 10 soru, deterministik, seed 42)", "",
          "Seçim yalnız NLP özellikleriyle yapıldı (ilişki kategorisi kapsamı, bağlaçsız kaynak, çok anlamlı bağlaç); "
          "doğru cevap ve model sonucu kullanılmadı.", "",
          "| # | Soru | Set | Kaynak ilişkileri | Kategoriler (kaynak+seçenek) | Bağlaçsız kaynak | Çok anlamlı | Kazanç |",
          "|---|---|---|---|---|---|---|---|"]
    for d in dev:
        f = d["info"]
        L.append(f"| {f['pick']} | {label(d['dataset'], d['question_id'])} ({d['question_id']}) | {SHORT[d['dataset']]} | "
                 f"{', '.join(f['source_relations']) or '—'} | {', '.join(f['categories']) or '—'} | "
                 f"{'evet' if f['no_source_connective'] else ''} | {'evet' if f['polysemous'] else ''} | {f['gain']} |")
    covered = set(c for d in dev for c in d["info"]["categories"])
    L += ["", f"Kapsanan kategoriler: {len(covered)}/{len(CATEGORIES)} ({', '.join(c for c in CATEGORIES if c in covered)})"]
    if dev:
        q = next(x for x in questions if x["question_id"] == dev[0]["question_id"])
        an = analyze_item(q["input"], q["choices"])
        L += ["", f"## 9. Örnek prompt bölümleri — {label(q['dataset'], q['question_id'])}", ""]
        for v in VARIANTS:
            sec = render_section(an, q["dataset"], v)
            L += [f"### CDPE_V1_{v} (+{approx_tokens(sec)} token)", "", "```text", sec or "(bağlaç yok → B00 ile aynı)",
                  "```", ""]
    return "\n".join(L) + "\n"


def _csv_rows(res: dict, dev_ids: set) -> list:
    out = []
    for r in res["rows"]:
        a = r["analysis"]
        s = a["source"]
        letters = letters_for(r["dataset"])
        out.append({
            "question_id": r["question_id"], "label": r["label"], "dataset": r["dataset"],
            "in_devset": r["question_id"] in dev_ids,
            "source_hits": s["n_hits"], "source_types": s["n_types"],
            "source_connectives": "|".join(c["connective"] for c in s["connectives"]),
            "source_relations": "|".join(s["relations"]), "source_categories": "|".join(s["categories"]),
            "source_polysemous_types": s["n_polysemous_types"], "source_excluded": len(s["excluded"]),
            "option_hits": "|".join(f"{L}:{o['n_hits']}" for L, o in zip(letters, a["options"])),
            "option_relations": "|".join(f"{L}:{'+'.join(o['relations'])}" for L, o in zip(letters, a["options"])),
            "relation_jaccard": "|".join(f"{L}:{'' if c['jaccard'] is None else round(c['jaccard'], 4)}({c['status']})"
                                         for L, c in zip(letters, a["comparisons"])),
            **{f"added_tokens_{v}": r["added_tokens"][v] for v in VARIANTS},
        })
    return out


def _to_csv(rows: list) -> str:
    import io
    buf = io.StringIO()
    if rows:
        w = csv.DictWriter(buf, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    return buf.getvalue()


def cmd_analyze(a):
    from .store import PgStore
    st = PgStore()
    qs = st.questions()
    res = corpus_analysis(qs)
    dev = select_devset(qs, a.seed)
    audit = {"error": "atlandı (--no-audit)"} if a.no_audit else pos_audit(qs, res["rows"])
    md = analysis_markdown(qs, res, missed_candidates(qs), audit, dev)
    _write("C0_analysis.md", md)
    _write("C0_analysis.json", json.dumps({"analyzer": res["analyzer"], "filter_rules": CA.FILTER_RULES,
                                           "devset": dev, "rows": res["rows"]}, ensure_ascii=False))
    _write("C0_questions.csv", _to_csv(_csv_rows(res, {d["question_id"] for d in dev})))
    st.save_report("cdpe_c0_analysis", {"analyzer": res["analyzer"], "devset": dev, "audit": audit},
                   phase="C0")


# ── maliyet tahmini (deney kaydı yok) ─────────────────────────────────────────
def cmd_estimate(a):
    from . import config as C
    from .pipeline import CONTROL_TARGET, build_requests, estimate
    from .sampling import create_manifest
    from .store import PgStore
    cfg = C.load()
    st = PgStore()
    man = create_manifest(st, a.phase, a.seed)
    models = a.models or cfg["cdpe_models"]
    prices = st.latest_prices()
    print(f"Manifest {man['manifest_id']}: {len(man['items'])} soru · modeller: {', '.join(models)}")
    print(f"Harcanan (lab toplam): ${st.spent_usd():.4f} / ${cfg['budget']['development_total_max_usd']:.2f} · "
          f"faz {a.phase} limiti ${C.phase_budget(cfg, a.phase):.2f}")
    for cond in ["B00"] + list(a.methods):
        reqs = build_requests(st, cfg, man["items"], models, [cond], "question_only")
        ex = st.existing_keys([r["request_key"] for r in reqs])
        todo = [r for r in reqs if ex.get(r["request_key"], "api_error") == "api_error"]
        e = estimate(todo, prices) if todo else {"calls": 0, "cost_usd": 0.0, "input_tokens": 0}
        tgt = CONTROL_TARGET if cond == "B00" else reqs[0]["target"] if reqs else "-"
        print(f"  {cond:<18} istek {len(reqs):>4} · yeniden kullanılan {len(reqs) - len(todo):>4} · çalışacak "
              f"{len(todo):>4} · input≈{e['input_tokens']:,} · tahmini ${e['cost_usd']:.4f}  (hedef {tgt})")


# ── deney raporu + dışa aktarım ───────────────────────────────────────────────
def experiment_report(store, cfg, experiment_id: str) -> dict:
    from .enrich import Enricher
    from .metrics import evaluate
    from .report import collect
    exp = store.experiment(experiment_id)
    if exp is None:
        raise SystemExit(f"Deney yok: {experiment_id}")
    rows, expected, reqs = collect(store, cfg, exp)
    conf = exp["config"]
    methods = [c for c in conf["conditions"] if c != "B00"]
    ev = evaluate(rows, methods, expected)
    qs = {q["question_id"]: q for q in store.questions(ids=[i["question_id"] for i in store.manifest(exp["manifest_id"])])}
    enr = Enricher(store)
    info = {}                     # (qid, method) → analiz + bölüm
    for qid, q in qs.items():
        for m in methods:
            b = enr.build(q, m)
            out = b["outputs"]["pair"]
            info[(qid, m)] = {"section": b["section"], "section_tokens": approx_tokens(b["section"]),
                              "nlp_ms": out["processing_time_ms"], "analysis": out["analysis"],
                              "prompt": b["prompt"]}
    prompts = {r["request_key"]: r["prompt"] for r in reqs}
    versions = {r["request_key"]: r["method_version"] for r in reqs}     # PgStore.results bu sütunu döndürmeyebilir
    base_prompt = {r["question_id"]: r["prompt"] for r in reqs if r["method_id"] == "B00"}
    idx = {(r["method_id"], r["question_id"], r["model"]): r for r in rows}
    per = {}
    for m in methods:
        grp = defaultdict(list)       # alt küme → [(qid, b_ok, m_ok)]
        cats = defaultdict(list)
        times = {"nlp": [], "llm": [], "total": []}
        toks = {"in": [], "out": [], "added_actual": []}
        cost = 0.0
        for (mid, qid, model), r in idx.items():
            if mid != m:
                continue
            b = idx.get(("B00", qid, model))
            inf = info[(qid, m)]
            cost += r.get("cost_usd") or 0
            if r.get("input_tokens") is not None:
                toks["in"].append(r["input_tokens"])
                if b is not None and b.get("input_tokens") is not None:
                    toks["added_actual"].append(r["input_tokens"] - b["input_tokens"])
            if r.get("output_tokens") is not None:
                toks["out"].append(r["output_tokens"])
            if r.get("latency_ms") is not None:
                times["llm"].append(r["latency_ms"])
                times["total"].append(r["latency_ms"] + inf["nlp_ms"])
            times["nlp"].append(inf["nlp_ms"])
            if b is None or "api_error" in (r["error_kind"], b["error_kind"]):
                continue
            p = (qid, bool(b["is_correct"]), bool(r["is_correct"]))
            an = inf["analysis"]
            src = an and an["source"]["n_hits"] > 0
            grp["all"].append(p)
            grp["source_has_connective" if src else "source_no_connective"].append(p)
            if not inf["section"]:
                grp["prompt_identical_to_B00"].append(p)
            for c in (an["source"]["categories"] if an else []):
                cats[c].append(p)
        mean = lambda xs: (sum(xs) / len(xs)) if xs else None   # noqa: E731
        an_all = [info[(q, m)]["analysis"] for q in qs]
        per[m] = {
            "subsets": {k: _paired(v) for k, v in grp.items()},
            "categories": {c: _paired(cats[c]) for c in CATEGORIES if cats.get(c)},
            "coverage_source": sum(1 for x in an_all if x and x["source"]["n_hits"]) / len(an_all) if an_all else None,
            "coverage_any": sum(1 for q in qs if info[(q, m)]["section"]) / len(qs) if qs else None,
            "avg_source_connectives": mean([x["source"]["n_hits"] for x in an_all if x]),
            "avg_option_connectives": mean([sum(o["n_hits"] for o in x["options"]) for x in an_all if x]),
            "avg_added_tokens_approx": mean([info[(q, m)]["section_tokens"] for q in qs]),
            "avg_added_input_tokens_actual": mean(toks["added_actual"]),
            "input_tokens_total": sum(toks["in"]), "output_tokens_total": sum(toks["out"]),
            "input_tokens_mean": mean(toks["in"]), "output_tokens_mean": mean(toks["out"]),
            "cost_usd": cost, "nlp_ms_mean": mean(times["nlp"]), "llm_ms_mean": mean(times["llm"]),
            "total_ms_mean": mean(times["total"]),
        }
    b_cost = sum((r.get("cost_usd") or 0) for r in rows if r["method_id"] == "B00")
    ranking = sorted(methods, key=lambda m: (-(ev["methods"][m]["delta_pp"] or -1e9),
                                             -(ev["methods"][m]["fixed"] - ev["methods"][m]["broken"]),
                                             per[m]["avg_added_tokens_approx"] or 0, per[m]["nlp_ms_mean"] or 0))
    export = []
    for (mid, qid, model), r in sorted(idx.items(), key=lambda x: (x[0][1], x[0][2], x[0][0])):
        b = idx.get(("B00", qid, model))
        inf = info.get((qid, mid))
        an = inf["analysis"] if inf else None
        export.append({
            "experiment_id": experiment_id, "question_id": qid, "label": label(r["dataset"], qid),
            "dataset": r["dataset"], "model": model, "experiment_type": mid, "method_version": r.get("method_version") or versions.get(r["request_key"]),
            "ground_truth": r["correct_letter"],
            "baseline_prediction": b["predicted"] if b else None,
            "experiment_prediction": r["predicted"], "is_correct": r["is_correct"],
            "baseline_correct": b["is_correct"] if b else None,
            "detected_connectives": "|".join(c["connective"] for c in an["source"]["connectives"]) if an else "",
            "discourse_relations": "|".join(an["source"]["relations"]) if an else "",
            "option_relations": json.dumps([o["relations"] for o in an["options"]]) if an else "",
            "relation_similarity": json.dumps([{"jaccard": c["jaccard"], "status": c["status"], "shared": c["shared"],
                                                "opposed_pairs": c["opposed_pairs"]} for c in an["comparisons"]])
            if an else "",
            "input_tokens": r.get("input_tokens"), "output_tokens": r.get("output_tokens"),
            "cost_usd": r.get("cost_usd"), "nlp_ms": inf["nlp_ms"] if inf else 0.0,
            "llm_ms": r.get("latency_ms"), "error_kind": r["error_kind"], "error": r.get("error") or "",
            "configuration": json.dumps({"analyzer": analyzer_id(), "gen_config_hash": r.get("gen_config_hash"),
                                         "prompt_hash": r["prompt_hash"]}),
            "original_prompt": base_prompt.get(qid, ""), "enriched_prompt": prompts.get(r["request_key"], ""),
        })
    return {"experiment_id": experiment_id, "phase": exp["phase"], "manifest_id": exp["manifest_id"],
            "models": conf["models"], "methods": methods, "analyzer": analyzer_id(),
            "evaluation": ev, "cdpe": per, "baseline_cost_usd": b_cost, "ranking": ranking,
            "results": len(rows), "planned": len(reqs), "export": export}


def _paired(pairs: list) -> dict:
    n = len(pairs)
    b = sum(1 for _, x, _ in pairs if x)
    m = sum(1 for _, _, y in pairs if y)
    return {"n": n, "baseline_acc": b / n if n else None, "acc": m / n if n else None,
            "delta_pp": 100 * (m - b) / n if n else None,
            "fixed": sum(1 for _, x, y in pairs if not x and y), "broken": sum(1 for _, x, y in pairs if x and not y)}


def report_markdown(rep: dict) -> str:
    ev = rep["evaluation"]["methods"]
    L = [f"# CDPE raporu — {rep['experiment_id']} (Faz {rep['phase']})", "",
         f"Manifest `{rep['manifest_id']}` · modeller: {', '.join(rep['models'])} · analizör `{rep['analyzer']}` · "
         f"sonuç {rep['results']}/{rep['planned']} · B00 maliyeti ${rep['baseline_cost_usd']:.4f}", "",
         "> Development sonucu: küçük örneklemde fark gürültü düzeyinde olabilir; nihai kanıt değildir. "
         "Önceki ölçüm: aynı prompt bile cevapların ~%20'sini değiştirebiliyor (Faz D, B00 tekrarı).", "",
         "## Doğruluk ve geçişler", "",
         "| Varyant | Base acc | Acc | Δ (pp) [%95 bootstrap] | Göreli | I→C | C→I | C→C | I→I | McNemar p | Parse hata |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for m in rep["ranking"]:
        e = ev[m]
        rel = (e["accuracy"] - e["baseline_accuracy"]) / e["baseline_accuracy"] if e["baseline_accuracy"] else None
        ci = e["delta_ci"]
        L.append(f"| {m} | {_pct(e['baseline_accuracy'] or 0, 1, 1)} | {_pct(e['accuracy'] or 0, 1, 1)} | "
                 f"{_f(e['delta_pp'], sign=True)} [{_f(ci[0])}, {_f(ci[1])}] | {_f(100 * rel if rel is not None else None, 1, True)}% | "
                 f"{e['fixed']} | {e['broken']} | {e['correct_to_correct']} | {e['wrong_to_wrong']} | "
                 f"{_f(e['mcnemar_p'], 3)} | {_pct(e['parse_error_rate'] or 0, 1, 1)} |")
    L += ["", "## Maliyet, token ve süre", "",
          "| Varyant | Kapsam (kaynak / herhangi) | Ort. bağlaç (kaynak / seçenek) | Eklenen token (yaklaşık / API) | "
          "Input ort. | Output ort. | Input top. | Output top. | Maliyet | NLP ms | LLM ms | Toplam ms |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for m in rep["ranking"]:
        c = rep["cdpe"][m]
        L.append(f"| {m} | {_pct(c['coverage_source'] or 0, 1)} / {_pct(c['coverage_any'] or 0, 1)} | "
                 f"{_f(c['avg_source_connectives'])} / {_f(c['avg_option_connectives'])} | "
                 f"{_f(c['avg_added_tokens_approx'], 0)} / {_f(c['avg_added_input_tokens_actual'], 0)} | "
                 f"{_f(c['input_tokens_mean'], 0)} | {_f(c['output_tokens_mean'], 0)} | {c['input_tokens_total']:,} | "
                 f"{c['output_tokens_total']:,} | ${c['cost_usd']:.4f} | {_f(c['nlp_ms_mean'], 2)} | "
                 f"{_f(c['llm_ms_mean'], 0)} | {_f(c['total_ms_mean'], 0)} |")
    L += ["", "## Bağlaç içeren / içermeyen sorular", "",
          "| Varyant | Alt küme | n | Base acc | Acc | Δ (pp) | I→C | C→I |", "|---|---|---|---|---|---|---|---|"]
    names = {"all": "tümü", "source_has_connective": "kaynakta bağlaç var", "source_no_connective": "kaynakta bağlaç yok",
             "prompt_identical_to_B00": "prompt = B00 (hiç bağlaç yok; gürültü kontrolü)"}
    for m in rep["ranking"]:
        for k in ("all", "source_has_connective", "source_no_connective", "prompt_identical_to_B00"):
            s = rep["cdpe"][m]["subsets"].get(k)
            if s:
                L.append(f"| {m} | {names[k]} | {s['n']} | {_pct(s['baseline_acc'] or 0, 1, 1)} | {_pct(s['acc'] or 0, 1, 1)} | "
                         f"{_f(s['delta_pp'], sign=True)} | {s['fixed']} | {s['broken']} |")
    L += ["", "## İlişki kategorisine göre (kaynak anlatıdaki aday ilişki; bir soru birden çok kategoride olabilir)", "",
          "| Varyant | " + " | ".join(CATEGORIES) + " |", "|---|" + "---|" * len(CATEGORIES)]
    for m in rep["ranking"]:
        cs = rep["cdpe"][m]["categories"]
        L.append(f"| {m} | " + " | ".join(
            (f"{_f(cs[c]['delta_pp'], 0, True)} (n={cs[c]['n']})" if c in cs else "—") for c in CATEGORIES) + " |")
    L += ["", "## Benchmark ve model bazında Δ (pp)", "",
          "| Varyant | " + " | ".join(SHORT[d] for d in DATASET_ORDER) + " |", "|---|" + "---|" * len(DATASET_ORDER)]
    for m in rep["ranking"]:
        bd = ev[m]["by_dataset"]
        L.append(f"| {m} | " + " | ".join(_f(bd[d]["delta_pp"], sign=True) if d in bd else "—" for d in DATASET_ORDER) + " |")
    if rep["phase"] == "C1" and rep["ranking"]:
        best = rep["ranking"][0]
        L += ["", "## Faz C2 — yöntem seçimi (öneri; karar kullanıcının)", "",
              "Sıralama kuralı: Δ doğruluk ↓, net düzeltme (I→C − C→I) ↓, eklenen token ↑, NLP süresi ↑. "
              "10 soruluk pilotta 1 soru = 10 pp; sıralama kesin başarı göstergesi değildir.", "",
              f"- Önerilen: **{best}**", "", "Onay ve nihai değerlendirme (kalan sorular; önce maliyet tahmini):", "",
              "```",
              f"python -m lab.cli approve --phase C3 --methods {best} --models {' '.join(rep['models'])} --by <ad>",
              f"python -m lab.cdpe_cli estimate --phase C3 --methods {best} --models {' '.join(rep['models'])}",
              "python -m lab.cli plan --phase C3",
              "python -m lab.cli run --experiment-id <PC3-...> --confirm-paid",
              "```"]
    L += ["", "Dışa aktarım (soru × model × koşul, prompt'lar dahil): "
          f"`docs/reports/cdpe/{rep['phase']}_export_{rep['experiment_id']}.csv` / `.json`"]
    return "\n".join(L) + "\n"


def cmd_report(a):
    from . import config as C
    from .report import phase_report
    from .store import PgStore
    cfg = C.load()
    st = PgStore()
    phase_report(st, cfg, a.experiment_id)            # genel faz raporu (panelde görünür)
    rep = experiment_report(st, cfg, a.experiment_id)
    _write(f"{rep['phase']}_report_{a.experiment_id}.md", report_markdown(rep))
    _write(f"{rep['phase']}_export_{a.experiment_id}.csv", _to_csv(rep["export"]))
    _write(f"{rep['phase']}_export_{a.experiment_id}.json", json.dumps(rep["export"], ensure_ascii=False, indent=1))
    st.save_report("cdpe_report", {k: v for k, v in rep.items() if k != "export"}, phase=rep["phase"],
                   experiment_id=a.experiment_id)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="lab.cdpe_cli")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("analyze")
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--no-audit", action="store_true", help="spaCy denetimini atla")
    p = sub.add_parser("estimate")
    p.add_argument("--phase", required=True, choices=["C1", "C3"])
    p.add_argument("--methods", nargs="+", required=True)
    p.add_argument("--models", nargs="+")
    p.add_argument("--seed", type=int, default=42)
    p = sub.add_parser("report")
    p.add_argument("--experiment-id", required=True)
    a = ap.parse_args(argv)
    return {"analyze": cmd_analyze, "estimate": cmd_estimate, "report": cmd_report}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
