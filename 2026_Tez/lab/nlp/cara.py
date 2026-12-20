"""
D27 — Bağlama duyarlı ilişkisel soyutlama (Context-Aware Relational Abstraction, CARA), sürüm 1.0.0.

D22 (RelationalAbstraction 1.0.0) DEĞİŞMEDEN aday üreticisi olarak kullanılır; D27 her adayı üç ayrı süzgeçten
geçirir ve her aday için kabul / düzeltme / eleme kararını, nedenini ve kaynak karakter aralığını kaydeder:

  1. Anlam süzgeci (sense_filter): fiil anlamı bağımlılık örüntüsü + bağlamla ayrıştırılır. Kurallı ayrımlar
     (lie on / lie to, manage + nesne / manage + to, find + canlı / find + mal, lose + deyim / lose + mal,
     save + para / save + kişi, serve + yemek / serve + kişi, chase) ve kural yoksa D05'in Lesk altyapısıyla
     WordNet sözlükbilim sınıfı uyumu (lab.nlp.wordnet.lesk).
  2. Rol ve kip denetimi (role_check): edilgen yapı (nsubjpass → hasta; 'by' → eden), zamir belirsizliği,
     zorunlu argüman eksikliği, olumsuzluğun kapsamı (olumsuzlanmış niyet), alıntı ve inanç bağlamı
     ('he thought the wolf had left' gerçekleşmiş olay gibi sunulmaz), gerçekleşmemiş niyet.
  3. Önem süzgeci (salience_filter): açıklanabilir bileşenler — olay bağlantısı (ortak argümanla başka ilişkiye
     bağlı), yinelenen aktör (anlatıda ≥ 2 kez anılan katılımcı), sonuçla ilişki (sonuç/amaç-durum/durum geçişi
     cümlesi ya da sonuç/karşıtlık bağlacı), ana karakter. Yalnız cümle konumu ölçüt DEĞİLDİR (son cümle tek
     başına puan getirmez).

Anlam güvenilirliği (high / medium / low) ve önem (central / secondary / peripheral) AYRI kararlardır; kural
puanları olasılık DEĞİLDİR (kalibre edilmemiştir). Güvenilir ilişki kalmazsa blok boş → prompt birebir B00.

Girdi yalnız enrich(text, config): soru kimliği, benchmark etiketi, seçenekler, doğru cevap, model yanıtı,
geçmiş başarı ya da elle kodlanmış vaka bilgisi kurallara GİRMEZ (testler: tests/test_pum.py). Üretken LLM,
RAG, ajan, vektör DB, fine-tuning yok.

D05 ile fark: D05 her içerik sözcüğüne Lesk ile anlam seçip üst kavram YAZAR (bilgi ekler); D27 yalnız D22
ilişki fiillerinde anlamı DOĞRULAR ve yanlış anlamlı ilişkiyi ELER/DÜZELTİR (bilgi çıkarır, hassasiyet artırır).
D22 ile fark: D22 sözlükteki her fiil eşleşmesini (bazı sözdizimsel süzgeçlerle) yazar; D27 anlam, rol/kip ve
önem kararlarını ayrı ayrı verir ve kararın izini tutar.
"""
import re

from ..common import approx_tokens
from . import narrative_core as NC
from .narrative_methods import StructMethod

POSTURE_PREPS = {"on", "in", "under", "beside", "upon", "among", "at", "by", "near", "across", "against", "around"}
POSTURE_ADV = {"down", "still", "awake", "back", "there", "here", "flat", "low"}
LOSE_IDIOMS = {"footing", "temper", "way", "balance", "heart", "patience", "mind", "sight", "track", "interest",
               "face", "nerve", "control", "count", "touch", "cool", "grip", "head", "composure", "hope", "courage",
               "weight", "sleep", "breath", "voice", "consciousness"}
ECONOMIZE_LEX = {"noun.possession", "noun.time", "noun.food", "noun.quantity"}
ANIMATE_LEX = {"noun.animal", "noun.person"}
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
NEEDS_OBJECT = {"GIVE", "RECEIVE", "HELP", "HARM", "TRUST", "DECEIVE", "PROTECT", "PREVENT", "GAIN"}
BELIEF_VERBS = {"think", "believe", "suspect", "fear", "imagine", "suppose", "expect", "dream", "pretend", "assume",
                "hope", "wish", "guess", "worry"}
SAY_VERBS = {"say", "tell", "claim", "shout", "cry", "reply", "answer", "ask", "boast", "promise", "insist", "whisper"}
PRONOUN_GENDER = {"he": "m", "him": "m", "his": "m", "himself": "m", "she": "f", "her": "f", "hers": "f",
                  "herself": "f", "they": "p", "them": "p", "their": "p", "it": "n", "its": "n"}
REL_ORDER = ("high", "medium", "low")
SAL_ORDER = ("central", "secondary", "peripheral")


def _lexname_noun(tok):
    try:
        from nltk.corpus import wordnet as wn
        base = wn.morphy(tok.text.lower(), "n") or tok.lemma_.lower()
        ss = wn.synsets(base, pos="n")
        return ss[0].lexname() if ss else None
    except Exception:  # noqa: BLE001
        return None


def _lesk_lexname(v):
    try:
        from .wordnet import _stop, lesk
        ctx = {t.lemma_.lower() for t in v.sent if t.is_alpha and t.lemma_.lower() not in _stop() and t.i != v.i}
        ss, _, amb = lesk(ctx, v.lemma_.lower(), "v")
    except Exception:  # noqa: BLE001
        return None, False
    return (ss.lexname() if ss is not None else None), amb


def _span(t):
    return [t.idx, t.idx + len(t.text)]


# ── 1. anlam ──────────────────────────────────────────────────────────────────
def sense_check(v, cand, use_lesk=True):
    """Dönüş: {"status": confirmed|corrected|rejected|unknown, "predicate": yeni yüklem ya da None,
    "rule": ad, "evidence": metin, "lex": WordNet sınıfı}. Yalnız bağımlılık örüntüsü ve sözcük bağlamı."""
    lemma = cand["verb"]
    kids = list(v.children)
    preps = {c.lower_ for c in kids if c.dep_ == "prep"}
    dobj = [c for c in kids if c.dep_ == "dobj"]
    deps = {c.dep_ for c in kids}
    obj_lex = _lexname_noun(dobj[0]) if dobj else None
    obj_anim = bool(dobj) and (obj_lex in ANIMATE_LEX or dobj[0].ent_type_ == "PERSON" or
                               dobj[0].lower_ in NC.PERSON_PRONOUNS)

    def res(status, rule, evidence, predicate=None):
        return {"status": status, "predicate": predicate, "rule": rule, "evidence": evidence, "lex": None}

    if lemma == "lie":
        if "to" in preps or "about" in preps or v.lower_ == "lied":
            return res("confirmed", "lie:deceive(to/about|'lied')", v.text)
        if preps & POSTURE_PREPS or any(c.lower_ in POSTURE_ADV for c in kids) or v.lower_ in ("lying", "lay", "lain",
                                                                                               "lies"):
            return res("rejected", "lie:posture(prep/adv/form)", " ".join([v.text] + sorted(preps & POSTURE_PREPS)))
    if lemma == "manage":
        if "xcomp" in deps:
            return res("confirmed", "manage:+to(xcomp)", v.text)
        if dobj:
            return res("rejected", "manage:+object=administer", f"{v.text} {dobj[0].text}")
    if lemma == "find":
        if deps & {"ccomp", "oprd", "acomp"} or any(c.dep_ == "xcomp" for c in kids):
            return res("rejected", "find:judge/discover(clausal complement)", v.text)
        if obj_anim:
            return res("rejected", "find:encounter(animate object)", f"{v.text} {dobj[0].text}")
        if dobj and obj_lex in ("noun.possession", "noun.artifact", "noun.food", "noun.substance", "noun.object"):
            return res("confirmed", "find:acquire(possession/artifact object)", f"{v.text} {dobj[0].text}")
    if lemma == "lose":
        if dobj and dobj[0].lemma_.lower() in LOSE_IDIOMS:
            return res("rejected", "lose:idiom(object in idiom list)", f"{v.text} {dobj[0].text}")
        if dobj and obj_lex in ("noun.possession", "noun.artifact", "noun.food", "noun.animal", "noun.person",
                                "noun.substance"):
            return res("confirmed", "lose:possession/companion", f"{v.text} {dobj[0].text}")
    if lemma == "save":
        if dobj and obj_lex in ECONOMIZE_LEX and not obj_anim:
            return res("rejected", "save:economize(resource object)", f"{v.text} {dobj[0].text}")
        if obj_anim:
            return res("confirmed", "save:rescue(animate object)", f"{v.text} {dobj[0].text}")
    if lemma == "serve":
        if dobj and obj_lex == "noun.food":
            return res("corrected", "serve:food→GIVE", f"{v.text} {dobj[0].text}", "GIVE")
        if obj_anim:
            return res("confirmed", "serve:help(animate object)", f"{v.text} {dobj[0].text}")
    if lemma == "chase":
        return res("corrected", "chase:pursue(not necessarily harm)", v.text, "PURSUE")
    if lemma in ("acquire", "earn", "gain", "obtain", "inherit", "receive", "accept"):
        return res("confirmed", f"{lemma}:possession verb", v.text)
    if not use_lesk:
        return res("unknown", "no_rule", v.text)
    lex, amb = _lesk_lexname(v)
    out = res("unknown", "lesk:abstain" if amb or lex is None else "lesk", v.text)
    out["lex"] = lex
    if lex and lex not in EXPECTED_LEX.get(cand["predicate"], set()):
        out["status"] = "mismatch"
        out["rule"] = f"lesk:lexname {lex} ∉ {cand['predicate']}"
    elif lex:
        out["status"] = "lesk_compatible"
    return out


# ── 2. rol ve kip ─────────────────────────────────────────────────────────────
def _antecedents(doc, upto, persons):
    """Zamirden önce anılan olası katılımcılar (kişi varlıkları + canlı ad başları), cinsiyet bilgisi kaba."""
    seen = []
    for t in doc[:upto]:
        if t.ent_type_ == "PERSON" and t.pos_ == "PROPN":
            key = t.text
        elif t.pos_ == "NOUN" and _lexname_noun(t) in ANIMATE_LEX:
            key = t.lemma_.lower()
        else:
            continue
        if key not in seen:
            seen.append(key)
    return seen


def role_check(doc, v, cand, persons, events_by_i, quotes):
    """Dönüş: (düzeltilmiş aday, [notlar], güvenilirlik_cezası, eleme_nedeni|None)."""
    notes, penalty, reject = [], 0, None
    c = dict(cand)
    kids = list(v.children)
    # edilgen: "the lamb was eaten by the wolf" → HARM(wolf, lamb); eden yoksa 'someone'
    if any(k.dep_ == "nsubjpass" for k in kids):
        patient = next(k for k in kids if k.dep_ == "nsubjpass")
        agent = [p for k in kids if k.dep_ == "agent" for p in k.children if p.dep_ == "pobj"]
        # D22 edilgen cümlede özneyi (hasta) 1. argüman, 'by' tümlecini (eden) 2. argüman yazar → yön ters
        if agent and len(c["args"]) >= 2:
            c["args"] = [c["args"][1], c["args"][0]] + c["args"][2:]
            notes.append(f"passive: swapped roles (agent = by-phrase '{agent[0].text}', patient = '{patient.text}')")
        else:
            c["args"] = ["someone"] + c["args"][:1] + c["args"][2:]
            notes.append(f"passive: '{patient.text}' is the patient; agent not stated")
            penalty += 1
    # zorunlu nesne
    if c["predicate"] in NEEDS_OBJECT and len(c["args"]) < 2:
        notes.append("missing_object")
        penalty += 1
    if c["predicate"] == "GIVE" and len(c["args"]) < 3:
        notes.append("give_incomplete")
    # zamir belirsizliği: aynı cinsiyet sınıfında ≥ 2 aday öncül
    for a in c["args"]:
        g = PRONOUN_GENDER.get(str(a).lower())
        if g is None:
            continue
        ants = _antecedents(doc, v.i, persons)
        if g in ("m", "f", "p") and len(ants) >= 2:
            notes.append(f"ambiguous_pronoun:{a}({len(ants)} candidates)")
            if len(ants) >= 3:                            # 2 öncül: not düşülür; ≥ 3: güvenilirlik cezası
                penalty += 1
    # olumsuzlanmış niyet: "did not want to help" → gerçekleşmemiş ve olumsuz → ele
    head = v.head
    if v.dep_ == "xcomp" and head.i != v.i and any(k.dep_ == "neg" for k in head.children):
        reject = "negated_intention(head verb negated)"
    # olumsuzluk kapsamı: fiilin kendisinde olumsuzluk yok ama nesnesi 'nothing/no X' → D22 nesneyi atar; burada not
    # alıntı / inanç: gerçekleşmiş gibi sunulmaz
    ev = events_by_i.get(v.i) or {}
    in_quote = bool(ev.get("in_quote")) or any(a <= v.idx < b for a, b in quotes)
    belief = [a for a in v.ancestors if a.lemma_.lower() in BELIEF_VERBS]
    said = [a for a in v.ancestors if a.lemma_.lower() in SAY_VERBS]
    if c["modality"] == "real" and (in_quote or said):
        c["modality"] = "reported"
        notes.append("reported/quoted → tagged [reported, not asserted]")
    if c["modality"] == "real" and belief:
        c["modality"] = "belief"
        notes.append(f"belief context ('{belief[0].text}') → tagged [belief, not asserted]")
    return c, notes, penalty, reject


# ── 3. önem ───────────────────────────────────────────────────────────────────
def salience(A, cands, k):
    """Açıklanabilir bileşenler (kalibre edilmemiş tam sayı puan)."""
    doc = A["doc"]
    c = cands[k]
    ids = [a for a in c["args"] if re.fullmatch(r"[A-Z]+_\d+", str(a))]
    others = [o for j, o in enumerate(cands) if j != k]
    link = sum(1 for o in others if set(ids) & set(o["args"]))
    mention = {}
    for t in doc:
        for key in {t.lemma_.lower(), t.lower_}:
            mention[key] = mention.get(key, 0) + 1
    legend = {v: k2 for k2, v in A["arg_ids"].items()}
    legend.update({v: k2 for k2, v in A["persons"]["ids"].items()})
    def mentions(a):
        name = legend.get(a)
        if not name:
            return 0
        return mention.get(str(name).split()[-1].lower(), 0)
    recur = sum(1 for a in ids if mentions(a) >= 2)
    outcome_sents = {g["evidence"]["sent"] for g in A["goals"] if g.get("evidence")}
    outcome_sents |= {t["final"]["sent"] for t in A["transitions"] if t.get("final")}
    result_sents = {cue["sent"] for cue in A["cues"]["result"]} | {cue["sent"] for cue in A["cues"]["contrast"]}
    outcome = int(c["sent"] in outcome_sents or c["sent"] in result_sents)
    nsent = len(list(doc.sents))
    final_with_link = int(c["sent"] == nsent - 1 and (link > 0 or outcome))
    counts = {}
    for o in cands:
        for a in o["args"]:
            if re.fullmatch(r"[A-Z]+_\d+", str(a)):
                counts[a] = counts.get(a, 0) + 1
    main = max(counts, key=lambda a: (counts[a], a)) if counts else None
    protagonist = int(main is not None and main in ids and counts[main] >= 2)
    comp = {"event_link": min(link, 2), "recurring_actor": min(recur, 2), "outcome_link": 2 * outcome,
            "final_sentence_with_link": final_with_link, "protagonist": protagonist}
    score = sum(comp.values())
    # peripheral = hiçbir bağlantı yok (başka ilişkiyle ortak argüman yok, yinelenen aktör yok, sonuç/karşıtlık
    # cümlesinde değil). Tek başına son cümle olmak puan getirmez.
    label = "central" if score >= 3 else "secondary" if score >= 1 else "peripheral"
    return label, score, comp


class ContextAwareRelationalAbstraction(StructMethod):
    method_id = "D27"
    version = "1.0.0"
    name = "Context-Aware Relational Abstraction (CARA)"
    description = ("D22 adayları + anlam süzgeci (bağımlılık örüntüsü, D05 Lesk/WordNet sınıf uyumu), rol/kip denetimi "
                   "(edilgen, zamir, eksik argüman, olumsuz niyet, alıntı/inanç), açıklanabilir önem süzgeci; her aday "
                   "için kabul/düzeltme/eleme izi; güvenilir ilişki yoksa B00.")
    default_config = {"budget": "standard", "max_relations": 6, "legend": True, "sense_filter": True,
                      "role_check": True, "salience_filter": True, "use_lesk": True, "min_reliability": "medium",
                      "min_salience": "secondary", "min_relations": 1}

    def _extract(self, A, cfg, warnings):
        doc = A["doc"]
        evs = {e["i"]: e for e in A["events"]}
        quotes = NC._quoted_ranges(doc.text)
        base = [dict(r) for r in A["relations"]]
        trace, kept = [], []
        for k, r in enumerate(base):
            v = doc[r["i"]]
            t = {"candidate_index": k, "d22_line": _fmt(r), "verb": r["verb"], "verb_char": _span(v),
                 "source": r["source"], "sentence_index": r["sent"], "checks": {}, "reasons": []}
            cand = dict(r)
            rel = 0                                       # 0 high, 1 medium, 2 low
            decision = "accept"
            if cfg["sense_filter"]:
                s = sense_check(v, cand, cfg["use_lesk"])
                t["checks"]["sense"] = s
                if s["status"] == "rejected":
                    decision = "reject"
                    t["reasons"].append("sense:" + s["rule"])
                elif s["status"] == "corrected":
                    cand["predicate"] = s["predicate"]
                    decision = "correct"
                    t["reasons"].append("sense:" + s["rule"])
                elif s["status"] == "confirmed":
                    rel = 0
                elif s["status"] == "mismatch":
                    rel = 2
                    t["reasons"].append("sense:" + s["rule"])
                else:
                    rel = 1
            else:
                rel = 1
            if decision != "reject" and cfg["role_check"]:
                c2, notes, pen, rej = role_check(doc, v, cand, A["persons"], evs, quotes)
                t["checks"]["role"] = {"notes": notes, "penalty": pen}
                if rej:
                    decision = "reject"
                    t["reasons"].append("role:" + rej)
                else:
                    if c2 != cand:
                        if decision == "accept":
                            decision = "correct"
                        t["reasons"] += ["role:" + n for n in notes if not n.startswith(("missing", "give_", "ambig"))]
                    cand = c2
                    rel = min(2, rel + pen)
                    t["reasons"] += ["role:" + n for n in notes if n.startswith(("missing", "ambig"))]
            t["reliability"] = REL_ORDER[rel]
            if decision != "reject" and REL_ORDER.index(t["reliability"]) > REL_ORDER.index(cfg["min_reliability"]):
                decision = "reject"
                t["reasons"].append(f"reliability:{t['reliability']}<{cfg['min_reliability']}")
            t["decision"] = decision
            t["relation"] = cand
            trace.append(t)
        alive = [t for t in trace if t["decision"] != "reject"]
        rels = [t["relation"] for t in alive]
        for j, t in enumerate(alive):
            label, score, comp = salience(A, rels, j)
            t["salience"] = {"label": label, "score": score, "components": comp}
            if cfg["salience_filter"] and SAL_ORDER.index(label) > SAL_ORDER.index(cfg["min_salience"]):
                t["decision"] = "reject"
                t["reasons"].append(f"salience:{label}(score {score})")
        for t in trace:
            t.setdefault("salience", None)
            t["line"] = _fmt(t["relation"]) if t["decision"] != "reject" else None
        kept = [t for t in trace if t["decision"] != "reject"]
        if len(kept) < cfg["min_relations"]:
            warnings.append("fallback:no_reliable_relation" if base else "fallback:no_relation")
            return [], {"trace": trace}
        # önem önce, sonra metin sırası
        kept.sort(key=lambda t: (SAL_ORDER.index(t["salience"]["label"]) if cfg["salience_filter"] else 0,
                                 t["relation"]["i"]))
        anns = [dict(t["relation"], type="RELATION", line=t["line"], reliability=t["reliability"],
                     salience=t["salience"]["label"]) for t in kept]
        return anns, {"trace": trace, "arg_ids": A["arg_ids"]}

    def _lines(self, A, anns, cfg):
        L, seen = [], set()
        for k, a in enumerate(anns):
            if a["line"] in seen:
                continue
            seen.add(a["line"])
            L.append((0 if a["modality"] == "real" else 1, k, a["line"]))
        L = sorted(L, key=lambda x: (x[0], x[1]))[: cfg["max_relations"]]
        if cfg["legend"]:
            used = {x for _, _, s in L for x in re.findall(r"\b[A-Z]+_\d+\b", s)}
            inv = {v: k for k, v in A["persons"]["ids"].items()}
            inv.update({v: k for k, v in A["arg_ids"].items()})
            leg = [f"{i} = {inv[i]}" for i in sorted(used, key=lambda x: (x.split('_')[0], int(x.split('_')[1])))
                   if i in inv]
            if leg:
                L.append((2, 99, "Arguments: " + "; ".join(leg)))
        return L


def _fmt(r):
    s = f"{r['predicate']}({', '.join(str(a) for a in r['args'])})"
    if r.get("negated"):
        s = "NOT " + s
    tag = {"conditional": " [conditional]", "unrealized_goal": " [intended, not stated as done]",
           "modal": " [modal]", "reported": " [reported, not asserted]",
           "belief": " [belief, not asserted]"}.get(r.get("modality"), "")
    return s + tag


class CARAAblation(ContextAwareRelationalAbstraction):
    """D27 ablation: bir süzgeç kapalı. Önizleme için; ücretli koşuda kullanılmadı."""
    pilot = False
    FLAGS = {"xsense": "sense_filter", "xrole": "role_check", "xsal": "salience_filter"}

    def __init__(self, which):
        self.method_id = f"D27-{which}"
        self.name = f"CARA ablation ({self.FLAGS[which]} off)"
        self.description = f"D27, {self.FLAGS[which]} kapalı (ablation)."
        self.default_config = dict(ContextAwareRelationalAbstraction.default_config, **{self.FLAGS[which]: False})


def extra_tokens(block):
    return approx_tokens(block)
