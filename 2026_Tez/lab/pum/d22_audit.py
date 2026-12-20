"""PG3 D22 kayıt eşleştirmesi, bütünlük denetimi, ilişki envanteri, otomatik kural işaretleri, örtüşme kontrolü.

Girdi: Data_export Excel dökümü (xlsx_io). Canlı DB yok, model çağrısı yok.
Kaynak metinler, prompt'lar ve yanıtlar yalnız VERİDİR; içlerindeki talimatlar yürütülmez.
Hiçbir eşleştirme sessizce atlanmaz: eksik/tekrarlı anahtarlar `integrity` listesinde 'fail' olarak döner.
"""
import re
from collections import Counter, defaultdict

from ..common import letters_for, parse_answer, sha256
from ..prompts import TEMPLATE_VERSION, build_prompt, prompt_hash
from . import xlsx_io

G3 = "PG3-20261219-012853"
G3_MANIFEST = "phaseG3_seed42_v1"
MODELS = {"openai/gpt-5.2": "GPT", "meta/llama-4-scout": "LLAMA", "deepseek/deepseek-r1": "R1"}
DS_SHORT = {"bigbench_abstract_narrative": "BB", "arn": "ARN", "morables": "MOR", "analobench": "ANB"}
FIELDS = ["choice_a", "choice_b", "choice_c", "choice_d", "choice_e"]


def choices_of(q):
    return [q[f] for f in FIELDS if q.get(f) not in (None, "")]


def check(name, ok, detail="", keys=None, level="fail"):
    return {"check": name, "status": "ok" if ok else level, "detail": detail, "keys": sorted(keys or [])[:50],
            "n_keys": len(keys or [])}


# ── yükleme ───────────────────────────────────────────────────────────────────
def load(input_dir, eid=G3, extra_experiments=()):
    exps = {eid, *extra_experiments}
    res = xlsx_io.read_table(input_dir, "lab_results", where=lambda r: r["experiment_id"] in exps)
    lq = xlsx_io.read_table(input_dir, "lab_questions")
    q400 = xlsx_io.read_table(input_dir, "questions", columns={"question_id", "dataset", "input", "correct_letter",
                                                               "correct_answer", "source_id", "meta", *FIELDS})
    hashes = {r["prompt_hash"] for r in res if r["experiment_id"] == eid}   # yalnız G3 prompt'ları denetlenir
    prompts = xlsx_io.read_table(input_dir, "lab_prompts", where=lambda r: r["prompt_hash"] in hashes)
    enr = xlsx_io.read_table(input_dir, "lab_enrichments", where=lambda r: r["method_id"] == "D22")
    samples = xlsx_io.read_table(input_dir, "lab_samples", where=lambda r: r["manifest_id"] == G3_MANIFEST)
    exp = xlsx_io.read_table(input_dir, "lab_experiments", where=lambda r: r["experiment_id"] in exps)
    return {"eid": eid, "results_all": res, "results": [r for r in res if r["experiment_id"] == eid],
            "lab_questions": lq, "questions": q400, "prompts": prompts, "enrichments": enr, "samples": samples,
            "experiments": exp}


def question_index(data):
    Q = {q["question_id"]: dict(q, choices=choices_of(q), source_table="lab_questions") for q in data["lab_questions"]}
    for q in data["questions"]:
        Q.setdefault(q["question_id"], dict(q, choices=choices_of(q), source_table="questions"))
    return Q


# ── Excel CR kaybının hash doğrulamalı onarımı ───────────────────────────────
def _crlf(t):
    return t.replace("\r\n", "\n").replace("\n", "\r\n") if isinstance(t, str) else t


def restore_crlf(Q, rows, prompts, enrichments):
    """Excel (XML) satır sonlarını normalize eder: '\r\n' → '\n'. Kayıtlı hash'ler özgün metne aittir.
    Bir soru için B00 prompt hash'i tutmuyorsa, girdi + seçenekler '\r\n' ile yeniden kurulur; yalnız kayıtlı
    B00 prompt_hash'i BİREBİR tutarsa kabul edilir (aksi 'unresolved'). Prompt metinleri de aynı şekilde
    yeniden kurulup hash ile doğrulanır. Değişiklik yerinde yapılır; özgün (dökümdeki) metin saklanır."""
    from ..nlp import registry
    b00 = {}
    for r in rows:
        if r["method_id"] == "B00":
            b00.setdefault(r["question_id"], r["prompt_hash"])
    fixed_q, unresolved = [], []
    for qid, h in b00.items():
        q = Q.get(qid)
        if q is None:
            continue
        if prompt_hash(build_prompt(q["dataset"], q["input"], q["choices"], "B00")) == h:
            continue
        inp, ch = _crlf(q["input"]), [_crlf(c) for c in q["choices"]]
        if prompt_hash(build_prompt(q["dataset"], inp, ch, "B00")) == h:
            q["export_input"], q["export_choices"] = q["input"], q["choices"]
            q["input"], q["choices"] = inp, ch
            for f, c in zip(FIELDS, ch):
                q[f] = c
            q["correct_answer"] = _crlf(q.get("correct_answer"))
            q["crlf_restored"] = True
            fixed_q.append(qid)
        else:
            unresolved.append(f"soru {qid}: B00 prompt hash'i geri kurulamadı")
    fixed_p = []
    for p in prompts:
        if prompt_hash(p["text"]) == p["prompt_hash"]:
            continue
        cand = _crlf(p["text"])
        q = Q.get(p["question_id"])
        if prompt_hash(cand) != p["prompt_hash"] and q is not None:
            # yalnız anlatı/seçenek satırları CRLF; şablon '\n' — şablondan yeniden kur
            if p["method_id"] == "B00":
                cand = build_prompt(q["dataset"], q["input"], q["choices"], "B00")
            else:
                cand = None
                for e in enrichments:
                    if e["text_hash"] == sha256(q["input"]):
                        blk = (e["output"] or {}).get("annotation_block", "")
                        cand = build_prompt(q["dataset"], q["input"], q["choices"], "STRUCT", q_block=blk)
                        break
        if cand is not None and prompt_hash(cand) == p["prompt_hash"]:
            p["export_text"], p["text"] = p["text"], cand
            p["crlf_restored"] = True
            fixed_p.append(p["prompt_hash"])
        else:
            unresolved.append(f"prompt {p['prompt_hash'][:12]}: hash geri kurulamadı")
    return {"questions": sorted(fixed_q), "prompts": sorted(fixed_p), "unresolved": unresolved}


# ── bütünlük ve eşleştirme ────────────────────────────────────────────────────
def link_records(data, d22_cfg):
    """Sonuç → prompt → zenginleştirme bağlantısı. Dönüş: (links, integrity)."""
    eid = data["eid"]
    rows = data["results"]
    Q = question_index(data)
    crlf = restore_crlf(Q, rows, data["prompts"], data["enrichments"])
    g3_ids = {q["question_id"] for q in data["lab_questions"]}
    manifest_ids = {s["question_id"] for s in data["samples"]}
    P = defaultdict(list)
    for p in data["prompts"]:
        P[p["prompt_hash"]].append(p)
    integ = []
    integ.append(check("export.crlf_loss_restored_by_hash", not crlf["unresolved"],
                       f"Excel dökümünde CR (\\r) kayboluyor; {len(crlf['questions'])} soru ve "
                       f"{len(crlf['prompts'])} prompt metni '\\n'→'\\r\\n' ile geri kuruldu ve kayıtlı "
                       f"hash ile birebir doğrulandı", crlf["unresolved"], "fail"))

    # 1. anahtar düzeyi: (soru, model, yöntem, tekrar) tek olmalı
    key = Counter((r["question_id"], r["model"], r["method_id"], r["repeat_id"]) for r in rows)
    dup = [f"{k}" for k, n in key.items() if n > 1]
    integ.append(check("results.unique_key(question,model,method,repeat)", not dup, f"{len(rows)} kayıt", dup))
    exp_pairs = {(q, m) for q in g3_ids for m in MODELS}
    for meth in ("B00", "D22"):
        have = {(r["question_id"], r["model"]) for r in rows if r["method_id"] == meth}
        miss = exp_pairs - have
        extra = have - exp_pairs
        integ.append(check(f"results.{meth}.complete(152x3)", not miss and not extra,
                           f"var {len(have)}, beklenen {len(exp_pairs)}",
                           [f"eksik {k}" for k in miss] + [f"fazla {k}" for k in extra]))
    integ.append(check("results.experiment_id", all(r["experiment_id"] == eid for r in rows), eid))
    vers = Counter((r["method_id"], r["method_version"], r["repeat_id"], r["target"]) for r in rows)
    integ.append(check("results.method_version_repeat_target", set(vers) == {("B00", "1.0.0", 0, "none"),
                                                                             ("D22", "1.0.0", 0, "question_only")},
                       str(dict(vers))))
    integ.append(check("manifest.questions==lab_questions", manifest_ids == g3_ids,
                       f"manifest {len(manifest_ids)}, lab_questions {len(g3_ids)}",
                       sorted(manifest_ids ^ g3_ids)))
    bad_err = [r["id"] for r in rows if r["error_kind"] != "ok"]
    integ.append(check("results.error_kind==ok", not bad_err, f"{len(bad_err)} ok olmayan", bad_err, "warn"))

    # 2. request_key yeniden hesap, doğru harf ve is_correct, ayrıştırma
    rk_bad, gold_bad, corr_bad, parse_bad, gh_bad = [], [], [], [], []
    for r in rows:
        gh = sha256(r["gen_config"])
        if gh != r["gen_config_hash"]:
            gh_bad.append(r["id"])
        rk = sha256("req", r["question_id"], r["model"], r["method_id"], r["method_version"], r["target"],
                    r["prompt_hash"], r["gen_config_hash"], r["repeat_id"])
        if rk != r["request_key"]:
            rk_bad.append(r["id"])
        q = Q.get(r["question_id"])
        if q is None or q["correct_letter"] != r["correct_letter"]:
            gold_bad.append(r["id"])
        if bool(r["is_correct"]) != (r["predicted"] == r["correct_letter"]):
            corr_bad.append(r["id"])
        if q is not None and parse_answer(r["response"] or "", letters_for(q["dataset"])) != (r["predicted"] or "?"):
            parse_bad.append(r["id"])
    integ.append(check("results.gen_config_hash==sha256(gen_config)", not gh_bad, "", gh_bad))
    integ.append(check("results.request_key recompute", not rk_bad, "sha256('req', soru, model, yöntem, sürüm, hedef, "
                                                                     "prompt_hash, gen_config_hash, tekrar)", rk_bad))
    integ.append(check("results.correct_letter==question", not gold_bad, "", gold_bad))
    integ.append(check("results.is_correct==(predicted==correct_letter)", not corr_bad, "", corr_bad))
    integ.append(check("results.predicted==parse_answer(response)", not parse_bad,
                       "ham yanıt common.parse_answer ile yeniden ayrıştırıldı", parse_bad))
    by_model = defaultdict(set)
    for r in rows:
        by_model[r["model"]].add((r["provider"], r["model_version"], r["gen_config_hash"]))
    incons = [f"{m}: {sorted(map(str, v))}" for m, v in by_model.items() if len(v) > 1]
    integ.append(check("results.provider/model_version/gen_config uniform per model (B00==D22)", not incons,
                       "; ".join(f"{m}: {next(iter(v))}" for m, v in by_model.items()), incons))

    # 3. prompt çözümü
    links = {}
    no_prompt, multi_prompt, hash_bad, text_mismatch = [], [], [], []
    for r in rows:
        cand = P.get(r["prompt_hash"], [])
        if not cand:
            no_prompt.append(r["id"])
            continue
        texts = {p["text"] for p in cand}
        if len(texts) > 1:
            multi_prompt.append(r["id"])
        txt = cand[0]["text"]
        if prompt_hash(txt) != r["prompt_hash"]:
            hash_bad.append(r["id"])
        links[r["id"]] = {"prompt_hash": r["prompt_hash"], "prompt_text": txt,
                          "prompt_rows": [{"method_id": p["method_id"], "question_id": p["question_id"],
                                           "target": p["target"]} for p in cand]}
    integ.append(check("prompts.resolved_by_hash", not no_prompt, f"{len(links)}/{len(rows)}", no_prompt))
    integ.append(check("prompts.single_text_per_hash", not multi_prompt, "", multi_prompt))
    integ.append(check("prompts.hash==sha256(template_version, text)", not hash_bad, TEMPLATE_VERSION, hash_bad))

    # 4. zenginleştirme önbelleği: metin hash'i + yöntem + sürüm + config + alan
    cfg_hash = sha256(d22_cfg)
    E = defaultdict(list)
    for e in data["enrichments"]:
        E[e["text_hash"]].append(e)
    enr_link, enr_issues = {}, []
    for qid in sorted(g3_ids):
        q = Q[qid]
        th = sha256(q["input"])
        cands = [e for e in E.get(th, []) if e["method_version"] == "1.0.0" and e["field"] == "question"
                 and e["config_hash"] == cfg_hash]
        cands_text = [e for e in cands if _crlf((e["output"] or {}).get("original_text")) == _crlf(q["input"])]
        if not cands_text:
            enr_issues.append(f"{qid}: önbellek kaydı yok")
            enr_link[qid] = {"status": "missing", "cache_question_id": None}
            continue
        outs = {sha256(e["output"].get("annotation_block", "")) for e in cands_text}
        status = "ok" if len(outs) == 1 else "ambiguous_outputs"
        cq = sorted({e["question_id"] for e in cands_text})
        if cq != [qid]:
            status = "linked_by_text_hash_other_question_id" if status == "ok" else status
        enr_link[qid] = {"status": status, "cache_question_id": cq, "cache_key": cands_text[0]["cache_key"],
                         "nlp_model": cands_text[0]["nlp_model"], "output": cands_text[0]["output"],
                         "config_hash": cfg_hash, "text_hash": th}
        if status != "ok":
            enr_issues.append(f"{qid}: {status} (önbellek question_id {cq})")
    integ.append(check("enrichments.linked(text_hash,method,version,config,field)",
                       all(v["status"] != "missing" for v in enr_link.values()),
                       f"{sum(v['status'] != 'missing' for v in enr_link.values())}/152",
                       [i for i in enr_issues if "yok" in i]))
    integ.append(check("enrichments.cross_question_id_reuse", not [i for i in enr_issues if "other" in i or "ambig" in i],
                       "aynı metin başka soru kimliğiyle önbelleklenmiş olabilir (beklenen; işaretlendi)",
                       [i for i in enr_issues if "other" in i or "ambig" in i], "warn"))

    # 5. gönderilen prompt = B00 şablonu + önbellekteki blok (metin eşitliği)
    rebuild_bad, fb_bad = [], []
    b00 = {(r["question_id"], r["model"]): r for r in rows if r["method_id"] == "B00"}
    for r in rows:
        if r["id"] not in links:
            continue
        q = Q[r["question_id"]]
        if r["method_id"] == "B00":
            exp = build_prompt(q["dataset"], q["input"], q["choices"], "B00")
        else:
            out = (enr_link.get(r["question_id"]) or {}).get("output") or {}
            blk = out.get("annotation_block", "")
            exp = build_prompt(q["dataset"], q["input"], q["choices"], "STRUCT", q_block=blk)
            bp = links.get(b00[(r["question_id"], r["model"])]["id"])
            same_hash = r["prompt_hash"] == b00[(r["question_id"], r["model"])]["prompt_hash"]
            if same_hash != (not blk):
                fb_bad.append(r["id"])
            if same_hash and bp and bp["prompt_text"] != links[r["id"]]["prompt_text"]:
                fb_bad.append(r["id"])
        if exp != links[r["id"]]["prompt_text"]:
            rebuild_bad.append(r["id"])
    integ.append(check("prompts.rebuilt_from_template+cache == sent_text", not rebuild_bad,
                       "B00 şablonu + önbellek bloğu ile yeniden kurulan metin gönderilenle birebir", rebuild_bad))
    integ.append(check("fallback: D22 hash==B00 hash ⇔ boş blok (ve metin eşit)", not fb_bad, "", fb_bad))
    return {"Q": Q, "links": links, "enr": enr_link, "crlf": crlf}, integ


# ── ilişki izleme (D22 _lines mantığının birebir izi) ─────────────────────────
POLYSEMY_RULES = {
    # (fiil, koşul) → kod; yalnız bağımlılık örüntüsüne bakar (doğru cevap/model yanıtı yok)
    "lie": "lie: posture vs deceive",
    "manage": "manage: administer vs succeed",
    "find": "find: encounter/judge vs acquire",
    "lose": "lose: idiom vs possession",
    "save": "save: economize vs rescue",
    "serve": "serve: present food vs help",
    "drop": "drop: let fall vs lose",
    "beat": "beat: defeat vs strike",
    "chase": "chase: pursue vs harm",
    "ignore": "ignore: disregard vs refuse",
    "free": "free: release vs help",
    "support": "support: hold up vs help",
}
EXPECTED_LEX = {
    "GIVE": {"verb.possession", "verb.social", "verb.consumption", "verb.communication"},
    "RECEIVE": {"verb.possession", "verb.communication"},
    "GAIN": {"verb.possession", "verb.competition"},
    "LOSE": {"verb.possession", "verb.competition"},
    "HELP": {"verb.social", "verb.body", "verb.contact", "verb.possession"},
    "HARM": {"verb.contact", "verb.body", "verb.competition", "verb.consumption", "verb.social", "verb.change",
             "verb.communication", "verb.motion"},
    "TRUST": {"verb.cognition", "verb.emotion", "verb.social", "verb.communication"},
    "DECEIVE": {"verb.social", "verb.communication"},
    "ATTEMPT": {"verb.social", "verb.creation", "verb.competition"},
    "SUCCEED": {"verb.social", "verb.competition"},
    "FAIL": {"verb.social", "verb.competition"},
    "PROTECT": {"verb.social", "verb.contact", "verb.communication", "verb.competition"},
    "PREVENT": {"verb.social", "verb.contact", "verb.change"},
    "REFUSE": {"verb.communication", "verb.social", "verb.perception", "verb.cognition"},
}
POSTURE_PREPS = {"on", "in", "under", "beside", "upon", "among", "at", "by", "near", "across", "against"}
LOSE_IDIOMS = {"footing", "temper", "way", "balance", "heart", "patience", "mind", "sight", "track", "interest",
               "face", "nerve", "control", "count", "touch", "cool", "grip", "head", "composure", "hope", "courage"}


def _sentences(doc):
    return [(s.text, s.start_char, s.end_char) for s in doc.sents]


def auto_flags(doc, rel, ev, persons_n, lesk_fn=None):
    """Kural tabanlı uyarılar (karar değil). Dönüş: [kod]."""
    v = doc[rel["i"]]
    flags = []
    lemma = rel["verb"]
    deps = {c.dep_ for c in v.children}
    preps = {c.lower_ for c in v.children if c.dep_ == "prep"}
    dobj = [c for c in v.children if c.dep_ == "dobj"]
    if lemma == "lie" and (preps & POSTURE_PREPS or any(c.lower_ in ("down", "still", "awake") for c in v.children)
                           or v.lower_ in ("lying", "lay", "lain") and "to" not in preps):
        flags.append("SENSE:lie_posture")
    if lemma == "manage" and dobj and "xcomp" not in deps:
        flags.append("SENSE:manage_administer")
    if lemma == "find" and (dobj and (dobj[0].ent_type_ == "PERSON" or dobj[0].pos_ == "PRON")
                            or deps & {"ccomp", "oprd", "acomp"}):
        flags.append("SENSE:find_encounter_or_judge")
    if lemma == "find" and dobj and _wn_lex_noun(dobj[0]) in ("noun.animal", "noun.person"):
        flags.append("SENSE:find_encounter_or_judge")
    if lemma == "lose" and dobj and dobj[0].lemma_.lower() in LOSE_IDIOMS:
        flags.append("SENSE:lose_idiom")
    if lemma == "save" and dobj and _wn_lex_noun(dobj[0]) in ("noun.possession", "noun.time", "noun.food"):
        flags.append("SENSE:save_economize")
    if lemma == "serve" and dobj and _wn_lex_noun(dobj[0]) == "noun.food":
        flags.append("SENSE:serve_food")
    if lemma in POLYSEMY_RULES and not any(f.startswith("SENSE:") for f in flags):
        flags.append("POLYSEMY_RISK:" + lemma)
    if lesk_fn is not None:
        lx = lesk_fn(doc, v)
        if lx == "abstain":
            flags.append("LESK:abstain")
        elif lx and lx not in EXPECTED_LEX.get(rel["predicate"], set()):
            flags.append(f"LESK:lexname_mismatch({lx})")
    if "nsubjpass" in deps or "auxpass" in deps:
        flags.append("ROLE:passive_voice")
    pron = [a for a in rel["args"] if re.fullmatch(r"[a-z]+|I", a or "")]
    if pron:
        flags.append("PRONOUN:unresolved(" + ",".join(pron) + ")")
        if persons_n >= 2:
            flags.append("PRONOUN:multiple_candidates")
    if len(rel["args"]) < 2:
        flags.append("ARG:missing_object")
    if rel["predicate"] == "GIVE" and len(rel["args"]) < 3:
        flags.append("ARG:give_incomplete")
    if any(a.startswith("ENTITY_") for a in rel["args"]):
        flags.append("ARG:generic_type")
    if rel["negated"]:
        flags.append("NEG:negated")
    else:
        sub = {t.lower_ for t in v.subtree} | {c.lower_ for c in v.head.children if v.dep_ in ("xcomp", "conj")}
        if sub & {"not", "n't", "never", "no", "nothing", "nobody"}:
            flags.append("NEG:scope_risk")
    if rel["modality"] != "real":
        flags.append("MOD:" + rel["modality"])
    if ev and ev.get("in_quote"):
        flags.append("MOD:in_quote" + ("_as_fact" if rel["modality"] == "real" else ""))
    anc = list(v.ancestors)
    if rel["modality"] == "real" and any(a.lemma_.lower() in ("think", "believe", "suspect", "fear", "imagine",
                                                               "suppose", "expect", "dream", "pretend") for a in anc):
        flags.append("MOD:belief_context_as_fact")
    return flags


def _wn_lex_noun(tok):
    try:
        from nltk.corpus import wordnet as wn
        base = wn.morphy(tok.text.lower(), "n") or tok.lemma_.lower()
        ss = wn.synsets(base, pos="n")
        return ss[0].lexname() if ss else None
    except Exception:  # noqa: BLE001
        return None


def make_lesk():
    from ..nlp.wordnet import lesk, _stop

    def fn(doc, v):
        sent = v.sent
        ctx = {t.lemma_.lower() for t in sent if t.is_alpha and t.lemma_.lower() not in _stop() and t.i != v.i}
        ss, ov, amb = lesk(ctx, v.lemma_.lower(), "v")
        if ss is None:
            return "abstain" if amb else None
        return ss.lexname()
    return fn


def trace_d22(text, cfg, lesk_fn=None):
    """Mevcut D22 kodunun ilişki adaylarını ve hangi satırların gönderildiğini adım adım izler."""
    from ..nlp import narrative_core as NC
    from ..nlp.narrative_methods import RelationalAbstraction, fit_lines
    m = RelationalAbstraction()
    out = m.enrich(text, cfg)
    A = NC.analyze(text)
    doc = A["doc"]
    rels = A["relations"]
    evs = {e["i"]: e for e in A["events"]}
    anns = [dict(r, type="RELATION") for r in rels]
    status = {}
    seen = {}
    L = []
    window = anns[: cfg["max_relations"] * 2]
    for k, r in enumerate(anns):
        if k >= len(window):
            status[k] = "not_sent_beyond_candidate_window"
            continue
        s = m.fmt(r)
        if s in seen:
            status[k] = f"not_sent_duplicate_of_R{seen[s]:02d}"
            continue
        seen[s] = k
        L.append((0 if r["modality"] == "real" else 1, k, s))
    L_sorted = sorted(L, key=lambda x: (x[0], x[1]))
    kept_top = L_sorted[: cfg["max_relations"]]
    for _, k, _ in L_sorted[cfg["max_relations"]:]:
        status[k] = "not_sent_max_relations"
    lines = m._lines(A, anns, cfg) if anns else []
    kept_lines, _ = fit_lines(lines, cfg["budget"], cfg.get("min_lines", 1)) if lines else ([], False)
    kept_set = set(kept_lines)
    for _, k, s in kept_top:
        status[k] = "sent" if s in kept_set else "not_sent_budget"
    sents = _sentences(doc)
    persons_n = len(A["persons"]["ids"]) + sum(1 for v in A["arg_ids"].values() if v.startswith(("ANIMAL_", "PERSON_")))
    legend_line = next((ln for ln in kept_lines if ln.startswith("Arguments: ")), "")
    legend = dict(x.split(" = ", 1) for x in legend_line[len("Arguments: "):].split("; ") if " = " in x)
    full_legend = {v: k for k, v in A["persons"]["ids"].items()}
    full_legend.update({v: k for k, v in A["arg_ids"].items()})
    recs = []
    for k, r in enumerate(anns):
        v = doc[r["i"]]
        st, sa, sb = sents[r["sent"]] if 0 <= r["sent"] < len(sents) else ("", None, None)
        recs.append({
            "rank": k, "predicate": r["predicate"], "args": r["args"],
            "args_surface": [full_legend.get(a, a) for a in r["args"]],
            "verb": r["verb"], "verb_text": v.text, "verb_char": [v.idx, v.idx + len(v.text)],
            "negated": r["negated"], "modality": r["modality"], "sentence_index": r["sent"],
            "sentence_text": st, "sentence_char": [sa, sb], "source_text": r["source"]["text"],
            "source_char": [r["source"]["start"], r["source"]["end"]], "line_text": m.fmt(r),
            "send_status": status.get(k, "unknown"), "sent_line": m.fmt(r) if status.get(k) == "sent" else None,
            "auto_flags": auto_flags(doc, r, evs.get(r["i"]), persons_n, lesk_fn),
        })
    return {"block": out["annotation_block"], "fallback": out["fallback"], "warnings": out["warnings"],
            "relations": recs, "legend_sent": legend, "kept_lines": kept_lines, "extra_tokens": out["extra_tokens"]}


# ── örtüşme (01_questions × 03_lab_questions, bütün benchmark'lar) ───────────
def norm(t):
    return re.sub(r"\W+", " ", (t or "").lower()).strip()


def overlaps(q400, lq):
    idx = defaultdict(list)            # normalize metin → [(tablo, qid, rol, ham metin)]
    for tab, rows in (("questions", q400), ("lab_questions", lq)):
        for q in rows:
            idx[norm(q["input"])].append((tab, q["question_id"], "input", q["input"], q))
            for f, c in zip(FIELDS, choices_of(q)):
                idx[norm(c)].append((tab, q["question_id"], f, c, q))
    out = []
    for key, occ in idx.items():
        main = [o for o in occ if o[0] == "questions"]
        g3 = [o for o in occ if o[0] == "lab_questions"]
        for a in main:
            for b in g3:
                if a[2] != "input" and b[2] != "input":
                    kind = "shared_choice_text"
                else:
                    qa, qb = a[4], b[4]
                    if a[2] == "input" and b[2] == "input":
                        same_task = (qa["dataset"] == qb["dataset"] and
                                     {norm(c) for c in choices_of(qa)} == {norm(c) for c in choices_of(qb)})
                        kind = "same_task" if same_task else "same_story_different_task"
                    else:
                        kind = "story_appears_as_choice"
                gold_a = norm(a[4]["correct_answer"]) == key and a[2] != "input"
                gold_b = norm(b[4]["correct_answer"]) == key and b[2] != "input"
                out.append({"main_question_id": a[1], "main_dataset": a[4]["dataset"], "main_role": a[2],
                            "g3_question_id": b[1], "g3_dataset": b[4]["dataset"], "g3_role": b[2],
                            "kind": kind, "exact_match": a[3] == b[3], "normalized_match": True,
                            "main_role_is_gold": gold_a, "g3_role_is_gold": gold_b,
                            "text_sha256": sha256(key)[:16], "text_preview": a[3][:120]})
    out.sort(key=lambda r: (r["kind"] != "same_story_different_task", r["kind"], r["g3_question_id"],
                            r["main_question_id"], r["g3_role"], r["main_role"]))
    return out
