"""
Faz G0 — ücretsiz tarihsel veri analizi (API çağrısı YOK; tablolar yalnız okunur).

  python -m lab.phaseg.g0 [--only agreement literalism features noise labels]

G0.1 model uyuşması · G0.2 yüzeysel benzerlik (literalizm hipotezi) · G0.3 anlatı öznitelikleri ·
G0.4 gürültü tabanı · G0.5 etiket denetimi desteği (insan kararı dosyası DEĞİŞTİRİLMEZ).

Doğru cevap yalnız DEĞERLENDİRMEDE kullanılır; burada hesaplanan hiçbir soru düzeyi bilgi NLP yöntemlerine
aktarılmaz (yöntemler yalnız metin alır; tests/test_phaseg.py).
"""
import argparse
import json
import math
import random
from collections import Counter, defaultdict

from ..common import DATASET_ORDER, label as qlabel, letters_for
from ..stats import cluster_bootstrap, holm, mcnemar_exact
from . import data as D

SHORT = {"bigbench_abstract_narrative": "BB", "arn": "ARN", "morables": "MOR", "analobench": "ANB"}
MODELS6 = ["openai/gpt-5.2", "anthropic/claude-opus-4.5", "google/gemini-2.5-pro", "meta/llama-4-scout",
           "spacexai/grok-4.7", "deepseek/deepseek-r1", "xai/grok-3"]
SHORTM = {"openai/gpt-5.2": "GPT-5.2", "anthropic/claude-opus-4.5": "Opus-4.5", "google/gemini-2.5-pro": "Gemini-2.5P",
          "meta/llama-4-scout": "Llama-4S", "spacexai/grok-4.7": "Grok-4.7", "deepseek/deepseek-r1": "R1",
          "xai/grok-3": "Grok-3"}


def entropy(counts):
    n = sum(counts.values())
    if n == 0:
        return 0.0
    return -sum(c / n * math.log2(c / n) for c in counts.values() if c)


def pct(a, b):
    return None if not b else 100.0 * a / b


# ── G0.1 ──────────────────────────────────────────────────────────────────────
def agreement(dt):
    Q = dt.questions()
    ans = D.by_question(D.primary_answers(dt.responses()))
    rows = []
    for qid, mm in sorted(ans.items()):
        q = Q[qid]
        letters = letters_for(q["dataset"])
        gold = q["correct_letter"]
        preds = {m: r["predicted"] for m, r in mm.items()}
        valid = {m: p for m, p in preds.items() if p in letters}
        n = len(preds)
        nc = sum(1 for p in valid.values() if p == gold)
        wrong = [p for p in valid.values() if p != gold]
        dist = Counter(valid.values())
        wc = Counter(wrong)
        top_wrong, top_wrong_n = (wc.most_common(1)[0] if wc else (None, 0))
        pairs = [(a, b) for i, a in enumerate(sorted(valid)) for b in sorted(valid)[i + 1:]]
        pa = sum(1 for a, b in pairs if valid[a] == valid[b]) / len(pairs) if pairs else None
        top = dist.most_common()
        if not top:
            maj = "none"
        elif len(top) > 1 and top[0][1] == top[1][1]:
            maj = "tie"
        else:
            maj = "correct" if top[0][0] == gold else "wrong"
        rows.append({
            "question_id": qid, "label": qlabel(q["dataset"], qid), "dataset": SHORT[q["dataset"]],
            "n_options": len(letters), "gold": gold, "n_models": n, "n_correct": nc, "n_wrong": len(wrong),
            "n_invalid": n - len(valid), "distribution": dict(sorted(dist.items())),
            "top_wrong": top_wrong, "top_wrong_n": top_wrong_n,
            "wrong_convergence": (top_wrong_n / len(wrong)) if len(wrong) >= 2 else None,
            "entropy_bits": round(entropy(dist), 4), "pairwise_agreement": None if pa is None else round(pa, 4),
            "majority": maj, "unanimous_failure": nc == 0, "unanimous_success": nc == n,
            "unanimous_same_wrong": nc == 0 and len(wrong) == n and len(wc) == 1,
            "answers": {SHORTM.get(m, m): p for m, p in sorted(preds.items())},
        })
    # veri seti özeti
    summ = []
    for ds in DATASET_ORDER:
        rs = [r for r in rows if r["dataset"] == SHORT[ds]]
        k = rs[0]["n_options"] if rs else 0
        conv = [r["wrong_convergence"] for r in rs if r["wrong_convergence"] is not None]
        # şans düzeyi: yanlışlar (k-1) çeldiriciye eşit dağılsaydı en kalabalık yanlış şıkkın beklenen payı (simülasyon)
        rng = random.Random(42)
        exp = []
        for r in rs:
            w = r["n_wrong"]
            if w >= 2 and k > 2:
                sims = [max(Counter(rng.randrange(k - 1) for _ in range(w)).values()) / w for _ in range(200)]
                exp.append(sum(sims) / len(sims))
            elif w >= 2:
                exp.append(1.0)
        summ.append({
            "dataset": SHORT[ds], "n_questions": len(rs), "n_options": k,
            "accuracy_mean": round(100 * sum(r["n_correct"] for r in rs) / max(sum(r["n_models"] for r in rs), 1), 2),
            "invalid_answers": sum(r["n_invalid"] for r in rs),
            "unanimous_success": sum(r["unanimous_success"] for r in rs),
            "unanimous_failure": sum(r["unanimous_failure"] for r in rs),
            "unanimous_same_wrong": sum(r["unanimous_same_wrong"] for r in rs),
            "majority_correct": sum(r["majority"] == "correct" for r in rs),
            "majority_wrong": sum(r["majority"] == "wrong" for r in rs),
            "majority_tie": sum(r["majority"] == "tie" for r in rs),
            "mean_entropy_bits": round(sum(r["entropy_bits"] for r in rs) / max(len(rs), 1), 3),
            "mean_pairwise_agreement": round(sum(r["pairwise_agreement"] or 0 for r in rs) / max(len(rs), 1), 3),
            "questions_with_2plus_wrong": len(conv),
            "mean_wrong_convergence": round(sum(conv) / len(conv), 3) if conv else None,
            "chance_wrong_convergence": round(sum(exp) / len(exp), 3) if exp else None,
        })
    # model × model uyuşma ve Fleiss kappa (veri seti başına, yalnız geçerli cevaplı ortak sorular)
    pairm, kappas = [], {}
    for ds in DATASET_ORDER:
        rs = [r for r in rows if r["dataset"] == SHORT[ds]]
        models = sorted({m for r in rs for m in r["answers"]})
        L = letters_for(ds)
        for i, a in enumerate(models):
            for b in models[i + 1:]:
                both = [r for r in rs if r["answers"].get(a) in L and r["answers"].get(b) in L]
                if both:
                    pairm.append({"dataset": SHORT[ds], "model_a": a, "model_b": b, "n": len(both),
                                  "agreement": round(sum(r["answers"][a] == r["answers"][b] for r in both) / len(both), 3)})
        full = [r for r in rs if all(r["answers"].get(m) in L for m in models)]
        if full:
            kappas[SHORT[ds]] = round(fleiss([[sum(1 for m in models if r["answers"][m] == x) for x in L] for r in full]), 3)
    return {"rows": rows, "summary": summ, "pairwise_models": pairm, "fleiss_kappa": kappas}


def fleiss(table):
    N = len(table)
    n = sum(table[0])
    k = len(table[0])
    p = [sum(r[j] for r in table) / (N * n) for j in range(k)]
    P = [(sum(x * x for x in r) - n) / (n * (n - 1)) for r in table]
    Pb, Pe = sum(P) / N, sum(x * x for x in p)
    return (Pb - Pe) / (1 - Pe) if Pe < 1 else 1.0


# ── G0.2 ──────────────────────────────────────────────────────────────────────
class Sim:
    """Hikâye × seçenek yüzeysel benzerlikleri (spaCy lemma/POS/NER; TF-IDF veri seti içinde)."""
    MEASURES = ["token_overlap", "lemma_overlap", "jaccard", "tfidf_cosine", "ne_overlap", "verb_overlap",
                "noun_overlap", "bigram_overlap"]

    def __init__(self, questions):
        from ..nlp.base import parse
        self.parse = parse
        self.feat = {}
        self.idf = {}
        by_ds = defaultdict(list)
        for q in questions.values():
            by_ds[q["dataset"]].append(q)
        for ds, qs in by_ds.items():
            df, ndoc = Counter(), 0
            for q in qs:
                for t in [q["input"]] + q["choices"]:
                    f = self._f(t)
                    df.update(set(f["lemmas"]))
                    ndoc += 1
            self.idf[ds] = {w: math.log((1 + ndoc) / (1 + c)) + 1 for w, c in df.items()}

    def _f(self, text):
        if text in self.feat:
            return self.feat[text]
        doc = self.parse(text)
        content = [t for t in doc if t.is_alpha and not t.is_stop]
        f = {"tokens": [t.lower_ for t in content], "lemmas": [t.lemma_.lower() for t in content],
             "verbs": {t.lemma_.lower() for t in content if t.pos_ == "VERB"},
             "nouns": {t.lemma_.lower() for t in content if t.pos_ in ("NOUN", "PROPN")},
             "ents": {e.text.lower() for e in doc.ents},
             "bigrams": {(a.lower_, b.lower_) for a, b in zip(doc, doc[1:]) if a.is_alpha and b.is_alpha}}
        self.feat[text] = f
        return f

    def pair(self, ds, story, option):
        s, o = self._f(story), self._f(option)
        st, ot = set(s["tokens"]), set(o["tokens"])
        sl, ol = set(s["lemmas"]), set(o["lemmas"])
        idf = self.idf[ds]
        vs, vo = Counter(s["lemmas"]), Counter(o["lemmas"])
        dot = sum(vs[w] * vo[w] * idf.get(w, 1) ** 2 for w in vo if w in vs)
        ns = math.sqrt(sum((c * idf.get(w, 1)) ** 2 for w, c in vs.items()))
        no = math.sqrt(sum((c * idf.get(w, 1)) ** 2 for w, c in vo.items()))
        return {
            "token_overlap": len(st & ot) / len(ot) if ot else 0.0,
            "lemma_overlap": len(sl & ol) / len(ol) if ol else 0.0,
            "jaccard": len(sl & ol) / len(sl | ol) if (sl | ol) else 0.0,
            "tfidf_cosine": dot / (ns * no) if ns and no else 0.0,
            "ne_overlap": len(s["ents"] & o["ents"]),
            "verb_overlap": len(s["verbs"] & o["verbs"]) / len(o["verbs"]) if o["verbs"] else 0.0,
            "noun_overlap": len(s["nouns"] & o["nouns"]) / len(o["nouns"]) if o["nouns"] else 0.0,
            "bigram_overlap": len(s["bigrams"] & o["bigrams"]) / len(o["bigrams"]) if o["bigrams"] else 0.0,
        }

    def question(self, q):
        return [self.pair(q["dataset"], q["input"], c) for c in q["choices"]]


def _rank_pct(values, idx):
    """values içinde idx'in (0=en düşük, 1=en yüksek) yüzdelik sırası; eşitlikler ortalama sıra."""
    v = values[idx]
    lower = sum(1 for x in values if x < v)
    eq = sum(1 for x in values if x == v) - 1
    return (lower + eq / 2) / (len(values) - 1) if len(values) > 1 else 0.5


def literalism(dt, sim=None):
    Q = dt.questions()
    sim = sim or Sim(Q)
    S = {qid: sim.question(q) for qid, q in Q.items()}
    resp = dt.responses()
    letters = {qid: letters_for(q["dataset"]) for qid, q in Q.items()}
    opt_rows = []
    for qid, q in sorted(Q.items()):
        for k, sc in enumerate(S[qid]):
            L = letters[qid][k]
            cls = (q.get("meta") or {}).get("choice_classes")
            opt_rows.append({"question_id": qid, "dataset": SHORT[q["dataset"]], "option": L,
                             "is_gold": L == q["correct_letter"],
                             "choice_class": cls[k] if isinstance(cls, list) and len(cls) == len(q["choices"]) else None,
                             **{m: round(sc[m], 4) for m in Sim.MEASURES}})
    # gold-göreli benzerlik (soru düzeyi): gold − en yüksek çeldirici
    qrow = {}
    for qid, q in Q.items():
        gi = letters[qid].index(q["correct_letter"])
        out = {}
        for m in Sim.MEASURES:
            vals = [s[m] for s in S[qid]]
            dmax = max(v for i, v in enumerate(vals) if i != gi)
            out[m] = {"gold": vals[gi], "max_distractor": dmax, "margin": vals[gi] - dmax,
                      "gold_is_most_similar": vals[gi] > dmax, "gold_rank_pct": _rank_pct(vals, gi)}
        qrow[qid] = out

    # (1) yanlış cevaplarda: seçilen çeldirici, çeldiriciler arasında en benzer mi? (k ≥ 3; ARN'de tek çeldirici)
    def wrong_choice_stats(rows, measure="tfidf_cosine"):
        recs = []
        for r in rows:
            q = Q[r["question_id"]]
            L = letters[r["question_id"]]
            if len(L) < 3 or r["predicted"] not in L or r["predicted"] == q["correct_letter"]:
                continue
            gi = L.index(q["correct_letter"])
            ci = L.index(r["predicted"])
            dis = [i for i in range(len(L)) if i != gi]
            vals = [S[r["question_id"]][i][measure] for i in dis]
            j = dis.index(ci)
            top = max(vals)
            n_top = sum(1 for v in vals if v == top)
            recs.append({"qid": r["question_id"], "model": r["model"], "dataset": SHORT[q["dataset"]],
                         "chose_top": 1.0 if vals[j] == top else 0.0,      # eşitlikte en benzerler kümesinde mi
                         "chance": n_top / len(dis), "rank_pct": _rank_pct(vals, j)})
        return recs

    def summarize_wrong(recs):
        if not recs:
            return None
        obs = sum(r["chose_top"] for r in recs) / len(recs)
        exp = sum(r["chance"] for r in recs) / len(recs)
        rank = sum(r["rank_pct"] for r in recs) / len(recs)
        # soru-kümeli bootstrap: (gözlenen − şans) farkının %95 GA'sı
        pairs = [(r["qid"], r["chance"], r["chose_top"]) for r in recs]
        bt = _cluster_bootstrap_float(pairs)
        bt_rank = _cluster_bootstrap_float([(r["qid"], 0.5, r["rank_pct"]) for r in recs])
        return {"n_wrong": len(recs), "n_questions": len({r["qid"] for r in recs}),
                "chose_most_similar_pct": round(100 * obs, 1), "chance_pct": round(100 * exp, 1),
                "excess_pp": round(100 * (obs - exp), 1), "excess_ci": [round(100 * bt[0], 1), round(100 * bt[1], 1)],
                "mean_rank_pct": round(rank, 3), "rank_ci": [round(0.5 + bt_rank[0], 3), round(0.5 + bt_rank[1], 3)]}

    prim = [r for r in resp if r["run_tag"] == D.PRIMARY_RUN.get(r["dataset"]) and r["prompt_type"] == "original"]
    q1 = {"all": summarize_wrong(wrong_choice_stats(prim))}
    for ds in DATASET_ORDER:
        q1[SHORT[ds]] = summarize_wrong(wrong_choice_stats([r for r in prim if r["dataset"] == ds]))
    q1_models = {}
    for m in MODELS6:
        q1_models[SHORTM[m]] = summarize_wrong(wrong_choice_stats([r for r in prim if r["model"] == m]))
    q1_measures = {m: summarize_wrong(wrong_choice_stats(prim, m)) for m in Sim.MEASURES}

    # (2) gold'un göreli yüzeysel benzerliği düşükken hata artıyor mu? (soru düzeyi hata oranı, birincil original)
    err = defaultdict(lambda: [0, 0])
    for r in prim:
        err[r["question_id"]][0] += int(not r["is_correct"])
        err[r["question_id"]][1] += 1
    q2 = {}
    from scipy.stats import spearmanr
    for ds in DATASET_ORDER + ["all"]:
        ids = [qid for qid in Q if (ds == "all" or Q[qid]["dataset"] == ds) and err[qid][1]]
        res = {}
        for m in ("tfidf_cosine", "lemma_overlap", "jaccard"):
            x = [qrow[i][m]["margin"] for i in ids]
            y = [err[i][0] / err[i][1] for i in ids]
            rho, p = spearmanr(x, y) if len(set(x)) > 1 else (None, None)
            # gold en benzer seçenek mi değil mi → hata oranı
            g1 = [err[i][0] / err[i][1] for i in ids if qrow[i][m]["gold_is_most_similar"]]
            g0 = [err[i][0] / err[i][1] for i in ids if not qrow[i][m]["gold_is_most_similar"]]
            res[m] = {"spearman_margin_vs_error": None if rho is None else round(float(rho), 3),
                      "p": None if p is None else float(p),
                      "error_gold_most_similar": round(100 * sum(g1) / len(g1), 1) if g1 else None,
                      "n_gold_most_similar": len(g1),
                      "error_gold_not_most_similar": round(100 * sum(g0) / len(g0), 1) if g0 else None,
                      "n_gold_not_most_similar": len(g0)}
        q2["all" if ds == "all" else SHORT[ds]] = res

    # (3) NER / NER+W2V yüzeysel benzerlik eğilimini artırıyor mu? Aynı çalıştırma içinde prompt türleri karşılaştırılır
    q3 = []
    for run in sorted({r["run_tag"] for r in resp}):
        rr = [r for r in resp if r["run_tag"] == run]
        ds = rr[0]["dataset"]
        for pt in ("original", "ner", "nerw2v"):
            sub = [r for r in rr if r["prompt_type"] == pt]
            s = summarize_wrong(wrong_choice_stats(sub))
            acc = 100 * sum(r["is_correct"] for r in sub) / len(sub)
            # gold en benzer DEĞİLKEN doğruluk (literal tuzağın en güçlü olduğu sorular)
            hard = [r for r in sub if not qrow[r["question_id"]]["tfidf_cosine"]["gold_is_most_similar"]]
            q3.append({"run_tag": run, "dataset": SHORT[ds], "target": rr[0]["enrich_target"], "prompt_type": pt,
                       "accuracy": round(acc, 1),
                       "accuracy_gold_not_most_similar": round(100 * sum(r["is_correct"] for r in hard) / len(hard), 1)
                       if hard else None, "n_gold_not_most_similar": len(hard),
                       "chose_most_similar_pct": s["chose_most_similar_pct"] if s else None,
                       "chance_pct": s["chance_pct"] if s else None, "n_wrong": s["n_wrong"] if s else 0})
    # (MORABLES) yanlış cevapların çeldirici sınıfı — yalnız değerlendirme amaçlı meta
    mor = Counter()
    mor_all = Counter()
    for r in prim:
        q = Q[r["question_id"]]
        cls = (q.get("meta") or {}).get("choice_classes")
        if q["dataset"] != "morables" or not isinstance(cls, list):
            continue
        L = letters[r["question_id"]]
        if r["predicted"] in L and r["predicted"] != q["correct_letter"]:
            mor[cls[L.index(r["predicted"])]] += 1
    gold_class_ok = sum(1 for q in Q.values() if q["dataset"] == "morables" and isinstance((q.get("meta") or {}).get(
        "choice_classes"), list) and q["meta"]["choice_classes"][letters_for("morables").index(q["correct_letter"])]
        == "ground_truth")
    for o in opt_rows:
        if o["dataset"] == "MOR" and o["choice_class"] and not o["is_gold"]:
            mor_all[o["choice_class"]] += 1
    mor_sim = defaultdict(list)
    for o in opt_rows:
        if o["dataset"] == "MOR" and o["choice_class"]:
            mor_sim[o["choice_class"]].append(o["tfidf_cosine"])
    return {"options": opt_rows, "question_margins": qrow, "q1": q1, "q1_models": q1_models,
            "q1_measures": q1_measures, "q2": q2, "q3": q3,
            "morables_wrong_by_class": dict(mor), "morables_distractor_counts": dict(mor_all),
            "morables_gold_class_aligned": gold_class_ok,
            "morables_mean_tfidf_by_class": {k: round(sum(v) / len(v), 4) for k, v in mor_sim.items()},
            "sim": sim, "S": S}


def _cluster_bootstrap_float(pairs, n_boot=2000, seed=42):
    """pairs: (küme, beklenen, gözlenen) → ortalama (gözlenen − beklenen) için %95 GA (soru-kümeli)."""
    cl = defaultdict(lambda: [0.0, 0])
    for cid, e, o in pairs:
        cl[cid][0] += o - e
        cl[cid][1] += 1
    vals = list(cl.values())
    rng = random.Random(seed)
    k = len(vals)
    boots = []
    for _ in range(n_boot):
        s = n = 0
        for _ in range(k):
            v = vals[rng.randrange(k)]
            s += v[0]
            n += v[1]
        boots.append(s / n)
    boots.sort()
    return boots[int(0.025 * n_boot)], boots[int(0.975 * n_boot) - 1]


# ── G0.3 ──────────────────────────────────────────────────────────────────────
FEATURES = ["sentence_count", "token_count", "entity_count", "verb_count", "event_count", "temporal_marker_count",
            "negation_count", "contrast_marker_count", "causal_marker_count", "pronoun_density",
            "lexical_diversity_mattr", "dependency_depth_mean", "goal_indicator_count", "outcome_indicator_count"]


def narrative_features(dt):
    from scipy.stats import spearmanr
    from ..nlp.narrative_core import features
    Q = dt.questions()
    prim = D.primary_answers(dt.responses())
    err = defaultdict(lambda: [0, 0])
    errm = defaultdict(dict)
    for (qid, m), r in prim.items():
        err[qid][0] += int(not r["is_correct"])
        err[qid][1] += 1
        errm[m][qid] = int(not r["is_correct"])
    rows = []
    for qid, q in sorted(Q.items()):
        f = features(q["input"])
        rows.append({"question_id": qid, "dataset": SHORT[q["dataset"]],
                     "error_rate": round(err[qid][0] / err[qid][1], 4) if err[qid][1] else None,
                     **{k: f[k] for k in FEATURES}})
    corr = []
    tests = {}
    for ds in DATASET_ORDER:
        rs = [r for r in rows if r["dataset"] == SHORT[ds] and r["error_rate"] is not None]
        for k in FEATURES:
            x = [r[k] for r in rs]
            y = [r["error_rate"] for r in rs]
            if len(set(x)) < 3:
                corr.append({"dataset": SHORT[ds], "feature": k, "rho": None, "p": None, "n": len(rs)})
                continue
            rho, p = spearmanr(x, y)
            corr.append({"dataset": SHORT[ds], "feature": k, "rho": round(float(rho), 3), "p": float(p), "n": len(rs)})
            tests[(SHORT[ds], k)] = float(p)
    # veri seti içi sıra-merkezleme ile havuzlanmış ilişki (veri seti farkı karışmasın)
    pooled = []
    for k in FEATURES:
        xs, ys = [], []
        for ds in DATASET_ORDER:
            rs = [r for r in rows if r["dataset"] == SHORT[ds] and r["error_rate"] is not None]
            xs += _centered_ranks([r[k] for r in rs])
            ys += _centered_ranks([r["error_rate"] for r in rs])
        rho, p = spearmanr(xs, ys)
        pooled.append({"feature": k, "rho_within_dataset": round(float(rho), 3), "p": float(p)})
        tests[("pooled", k)] = float(p)
    adj = holm({f"{a}|{b}": p for (a, b), p in tests.items()})
    for c in corr:
        c["p_holm"] = adj.get(f"{c['dataset']}|{c['feature']}")
    for c in pooled:
        c["p_holm"] = adj.get(f"pooled|{c['feature']}")
    # model bazında (havuzlanmış, veri seti içi merkezli)
    per_model = []
    for m in MODELS6:
        if m not in errm:
            continue
        for k in FEATURES:
            xs, ys = [], []
            for ds in DATASET_ORDER:
                rs = [r for r in rows if r["dataset"] == SHORT[ds] and r["question_id"] in errm[m]]
                if len(rs) < 10:
                    continue
                xs += _centered_ranks([r[k] for r in rs])
                ys += _centered_ranks([errm[m][r["question_id"]] for r in rs])
            if len(xs) > 20:
                rho, p = spearmanr(xs, ys)
                per_model.append({"model": SHORTM[m], "feature": k, "rho": round(float(rho), 3), "p": float(p)})
    return {"rows": rows, "corr": corr, "pooled": pooled, "per_model": per_model, "n_tests": len(tests)}


def _centered_ranks(v):
    order = sorted(range(len(v)), key=lambda i: v[i])
    ranks = [0.0] * len(v)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
            j += 1
        r = (i + j) / 2
        for t in range(i, j + 1):
            ranks[order[t]] = r
        i = j + 1
    n = len(v)
    return [(r - (n - 1) / 2) / max(n - 1, 1) for r in ranks]


# ── G0.4 ──────────────────────────────────────────────────────────────────────
def _flip_stats(pairs):
    """pairs: [(qid, model, pred_a, ok_a, pred_b, ok_b)]"""
    n = len(pairs)
    flips = [p for p in pairs if p[2] != p[4]]
    c2i = sum(1 for p in pairs if p[3] and not p[5])
    i2c = sum(1 for p in pairs if not p[3] and p[5])
    i2i = sum(1 for p in pairs if not p[3] and not p[5] and p[2] != p[4])
    acc_a = sum(p[3] for p in pairs) / n
    acc_b = sum(p[5] for p in pairs) / n
    bt = cluster_bootstrap([(p[0], int(p[3]), int(p[5])) for p in pairs])
    fl = _cluster_bootstrap_float([(p[0], 0.0, float(p[2] != p[4])) for p in pairs])
    return {"n_pairs": n, "n_questions": len({p[0] for p in pairs}),
            "flip_rate_pct": round(100 * len(flips) / n, 1), "flip_ci": [round(100 * fl[0], 1), round(100 * fl[1], 1)],
            "correct_to_incorrect": c2i, "incorrect_to_correct": i2c, "incorrect_to_different_incorrect": i2i,
            "acc_a_pct": round(100 * acc_a, 1), "acc_b_pct": round(100 * acc_b, 1),
            "acc_diff_pp": round(bt["delta_pp"], 1), "acc_diff_ci": [round(bt["ci_low"], 1), round(bt["ci_high"], 1)],
            "mcnemar_p": mcnemar_exact(c2i, i2c),
            "net_flip_share_pct": round(100 * abs(i2c - c2i) / max(len(flips), 1), 1)}


def noise(dt, mde_models=("openai/gpt-5.2", "meta/llama-4-scout", "deepseek/deepseek-r1"), mde_n=35):
    resp = dt.responses()
    Q = dt.questions()
    out = {"sources": [], "per_model": [], "per_source_model": []}
    idx = {(r["question_id"], r["model"], r["prompt_type"], r["run_tag"]): r for r in resp}
    all_pairs = {}
    for ds, rep in D.REPEAT_RUN.items():
        prim = D.PRIMARY_RUN[ds]
        pairs, same_prompt = [], 0
        for (qid, m, pt, run), a in idx.items():
            if run != prim or pt != "original":
                continue
            b = idx.get((qid, m, pt, rep))
            if b is None:
                continue
            same_prompt += int(a["prompt_md5"] == b["prompt_md5"] and a["prompt_md5"] != "d41d8cd98f00b204e9800998ecf8427e")
            pairs.append((qid, m, a["predicted"], a["is_correct"], b["predicted"], b["is_correct"]))
        all_pairs[SHORT[ds]] = pairs
        st = _flip_stats(pairs)
        st.update({"source": f"ana veri {SHORT[ds]} original: {prim} × {rep}", "dataset": SHORT[ds],
                   "prompt_identical_verified": f"{same_prompt}/{len(pairs)}"})
        out["sources"].append(st)
    # lab B00 tekrar (repeat 0 × 1)
    lab = [r for r in dt.lab_results() if r["method_id"] == "B00" and r["error_kind"] != "api_error"]
    li = defaultdict(dict)
    for r in lab:
        li[(r["question_id"], r["model"])][r["repeat_id"]] = r
    lp = [(k[0], k[1], v[0]["predicted"], bool(v[0]["is_correct"]), v[1]["predicted"], bool(v[1]["is_correct"]))
          for k, v in li.items() if 0 in v and 1 in v]
    if lp:
        st = _flip_stats(lp)
        st.update({"source": "lab B00 repeat 0 × 1 (Faz 1, pilot modeller)", "dataset": "LAB-P1",
                   "prompt_identical_verified": "aynı prompt_hash (request_key yalnız repeat_id ile ayrışır)"})
        out["sources"].append(st)
        all_pairs["LAB-P1"] = lp
    for src, pairs in all_pairs.items():
        for m in sorted({p[1] for p in pairs}):
            sub = [p for p in pairs if p[1] == m]
            st = _flip_stats(sub)
            out["per_source_model"].append({"source": src, "model": SHORTM.get(m, m), **st})
    main_pairs = [p for s in ("ARN", "MOR", "ANB") for p in all_pairs.get(s, [])]
    for m in sorted({p[1] for p in main_pairs}):
        st = _flip_stats([p for p in main_pairs if p[1] == m])
        out["per_model"].append({"model": SHORTM.get(m, m), **st})
    out["pooled_main"] = _flip_stats(main_pairs)
    # zor sorular (original doğruluğu ≤ %20) ayrı: gürültü yapısı farklı (çoğu değişim yanlış → başka yanlış)
    base = dt.st.baseline_accuracy()
    hard = [p for p in main_pairs if base.get(p[0], {}).get("accuracy", 1) <= 0.20]
    out["pooled_main_hard"] = _flip_stats(hard) if hard else None
    out["mde"] = mde(main_pairs, base, mde_models, mde_n)
    return out


def mde(pairs, base, models, n_q, n_sim=4000, seed=42):
    """Minimum saptanabilir etki (MDE): aynı prompt'un iki çekilişi arasındaki Δ'nın, n_q soru × len(models) model
    örnekleminde soru-kümeli yeniden örneklemle dağılımı (H0: gerçek etki yok). MDE ≈ (1.96 + 0.84) × SE (%80 güç).
    İki havuz: tüm sorular ve zor sorular (original doğruluğu ≤ %20)."""
    out = {}
    for name, flt in (("all", lambda q: True), ("hard", lambda q: base.get(q, {}).get("accuracy", 1) <= 0.20)):
        cl = defaultdict(list)
        for p in pairs:
            if p[1] in models and flt(p[0]):
                cl[p[0]].append(int(p[5]) - int(p[3]))
        ids = [q for q, v in cl.items() if len(v) == len(models)]
        if len(ids) < 10:
            out[name] = None
            continue
        rng = random.Random(seed)
        ds = []
        for _ in range(n_sim):
            s = [cl[ids[rng.randrange(len(ids))]] for _ in range(n_q)]
            ds.append(100 * sum(sum(x) for x in s) / (n_q * len(models)))
        mu = sum(ds) / n_sim
        sd = math.sqrt(sum((x - mu) ** 2 for x in ds) / (n_sim - 1))
        disc = sum(1 for q in ids for x in cl[q] if x != 0) / (len(ids) * len(models))
        out[name] = {"pool_questions": len(ids), "models": [SHORTM.get(m, m) for m in models], "n_questions": n_q,
                     "n_obs": n_q * len(models), "se_pp": round(sd, 2), "mde80_pp": round(2.80 * sd, 1),
                     "null_95_range_pp": [round(sorted(ds)[int(0.025 * n_sim)], 1), round(sorted(ds)[int(0.975 * n_sim)], 1)],
                     "discordance_pct": round(100 * disc, 1)}
    return out


def lab_verdict_extended(dt):
    """Mevcut 22 (koşu, yöntem) için tamamlayıcı 5'li sınıflama + Holm. Mevcut verdict kararlarına DOKUNMAZ."""
    res = [r for r in dt.lab_results() if r["error_kind"] != "api_error"]
    exps = {e["experiment_id"]: e for e in dt.experiments() if e["status"] == "completed"}
    out = []
    for eid, e in sorted(exps.items()):
        rr = [r for r in res if r["experiment_id"] == eid]
        methods = sorted({r["method_id"] for r in rr} - {"B00", "C01"})
        b00 = {(r["question_id"], r["model"]): r for r in res if r["method_id"] == "B00" and r["repeat_id"] == 0}
        for m in methods:
            mr = [r for r in rr if r["method_id"] == m]
            pairs = [(r["question_id"], int(bool(b00[(r["question_id"], r["model"])]["is_correct"])), int(bool(r["is_correct"])))
                     for r in mr if (r["question_id"], r["model"]) in b00]
            if not pairs:
                continue
            bt = cluster_bootstrap(pairs)
            c2i = sum(1 for _, b, x in pairs if b and not x)
            i2c = sum(1 for _, b, x in pairs if not b and x)
            out.append({"experiment_id": eid, "method": m, "n": len(pairs), "delta_pp": round(bt["delta_pp"], 1),
                        "ci": [round(bt["ci_low"], 1), round(bt["ci_high"], 1)], "fixed": i2c, "broken": c2i,
                        "net_corrected": i2c - c2i, "mcnemar_p": mcnemar_exact(c2i, i2c),
                        "category": category(bt["delta_pp"], bt["ci_low"], bt["ci_high"])})
    adj = holm({f"{r['experiment_id']}|{r['method']}": r["mcnemar_p"] for r in out})
    for r in out:
        r["mcnemar_p_holm"] = adj[f"{r['experiment_id']}|{r['method']}"]
    return out


def category(d, lo, hi):
    if lo is not None and lo > 0:
        return "Statistically supported improvement"
    if hi is not None and hi < 0:
        return "Statistically supported degradation"
    if d > 0.5:
        return "Positive but inconclusive"
    if d < -0.5:
        return "Negative but inconclusive"
    return "Inconclusive"


# ── G0.5 ──────────────────────────────────────────────────────────────────────
def label_support(dt, lit=None):
    Q = dt.questions()
    hard = dt.manifest_ids(D.HARD_MANIFEST)
    coding, coding_resp = D.load_coding()
    resp = dt.responses()
    lab = dt.lab_results()
    human = human_decisions()
    sim = lit["S"] if lit else None
    rows = []
    for k, qid in enumerate(hard):
        q = Q[qid]
        L = letters_for(q["dataset"])
        main = Counter(r["predicted"] for r in resp if r["question_id"] == qid and r["prompt_type"] == "original")
        mainm = {}
        for r in resp:
            if r["question_id"] == qid and r["prompt_type"] == "original" and r["run_tag"] == D.PRIMARY_RUN[q["dataset"]]:
                mainm[SHORTM.get(r["model"], r["model"])] = r["predicted"]
        x01 = Counter(r["predicted"] for r in lab if r["question_id"] == qid and r["method_id"] == "X01")
        b00 = Counter(r["predicted"] for r in lab if r["question_id"] == qid and r["method_id"] == "B00")
        valid = [p for p in mainm.values() if p in L]
        uw = valid[0] if valid and len(set(valid)) == 1 and valid[0] != q["correct_letter"] and len(valid) == len(mainm) else None
        c = coding.get(qid, {})
        rows.append({
            "no": k + 1, "dataset": SHORT[q["dataset"]], "question_id": qid, "label": qlabel(q["dataset"], qid),
            "narrative": q["input"], "options": dict(zip(L, q["choices"])), "dataset_label": q["correct_letter"],
            "main_original_by_model": mainm, "main_original_all_runs": dict(sorted(main.items())),
            "lab_B00": dict(sorted(b00.items())), "lab_X01_cot": dict(sorted(x01.items())),
            "unanimous_wrong_answer": uw,
            "similarity_tfidf": {L[i]: round(s["tfidf_cosine"], 3) for i, s in enumerate(sim[qid])} if sim else None,
            "similarity_lemma_overlap": {L[i]: round(s["lemma_overlap"], 3) for i, s in enumerate(sim[qid])} if sim else None,
            "llm_coder_label_suspect": c.get("label_suspect"), "llm_coder_reason": c.get("label_reason"),
            "llm_coder_attracting_distractor": c.get("attracting_distractor"),
            "human_decision": human.get(qid) or "boş (henüz doldurulmadı)",
        })
    return {"rows": rows, "n_human_decided": sum(1 for v in human.values() if v)}


def human_decisions():
    """phaseD_etiket_denetimi_TR.md içindeki insan kararlarını OKUR (dosya değiştirilmez). ☒ işaretli satır yoksa boş."""
    import os
    import re
    p = os.path.join(D.REPORTS, "phaseD_etiket_denetimi_TR.md")
    if not os.path.exists(p):
        return {}
    txt = open(p, encoding="utf-8").read()
    out = {}
    for block in re.split(r"\n(?=## )", txt):
        m = re.search(r"\b(\d{1,6})\b", block.split("\n", 1)[0])
        if not m:
            continue
        marks = re.findall(r"☒\s*([^\n☐☒]+)", block)
        if marks:
            out[int(m.group(1))] = "; ".join(s.strip() for s in marks)
    return out


# ── çalıştırma ───────────────────────────────────────────────────────────────
RESULTS = "g0_results.json"


def _jsonable(res):
    out = dict(res)
    if "literalism" in out:
        lit = {k: v for k, v in out["literalism"].items() if k not in ("sim", "S")}
        lit["question_margins"] = {str(k): v for k, v in lit["question_margins"].items()}
        out["literalism"] = lit
    return out


def run(only=None):
    import os
    dt = D.Data()
    res = {}
    todo = only or ["agreement", "literalism", "features", "noise", "labels"]
    if "agreement" in todo:
        res["agreement"] = agreement(dt)
    if "literalism" in todo or "labels" in todo:
        res["literalism"] = literalism(dt)
    if "features" in todo:
        res["features"] = narrative_features(dt)
    if "noise" in todo:
        res["noise"] = noise(dt)
        res["verdict_ext"] = lab_verdict_extended(dt)
    if "labels" in todo:
        res["labels"] = label_support(dt, res.get("literalism"))
    os.makedirs(D.OUTDIR, exist_ok=True)
    path = os.path.join(D.OUTDIR, RESULTS)
    old = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    old.update(_jsonable(res))
    with open(path, "w", encoding="utf-8") as f:
        json.dump(old, f, ensure_ascii=False, indent=1, default=str)
    print(f"→ {path}")
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(prog="lab.phaseg.g0")
    ap.add_argument("--only", nargs="+")
    ap.add_argument("--report", action="store_true", help="kayıtlı sonuçlardan raporları yaz (hesaplama yok)")
    a = ap.parse_args(argv)
    if not a.report:
        run(a.only)
    from . import g0_report
    g0_report.write_all()


if __name__ == "__main__":
    main()
