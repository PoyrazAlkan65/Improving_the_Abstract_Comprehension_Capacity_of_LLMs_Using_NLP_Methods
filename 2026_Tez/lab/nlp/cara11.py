"""
D27 v1.1.0 adayları (PUM 02, 2026-12-20). D27 1.0.0 (cara.py) DEĞİŞMEDEN kalır; bu dosya ayrı yöntem
kimlikleriyle üç aday ekler (registry aynı kimlikle iki sürüm tutamaz):

  D27v11-sal  yalnız önem düzeltmesi   (sal_fix)
  D27v11-sr   yalnız anlam/rol düzeltmesi (sr_fix)
  D27v11      birleşik aday            (sal_fix + sr_fix)

Önem düzeltmesi (sal_fix):
  * Kanıt bileşenleri AYRI saklanır: main_event_link (başka ilişkiyle ortak katılımcı; kimlik ya da yüzey lemması),
    actor_continuity (katılımcı anlatıda ≥ 2 kez anılıyor; 1./2. kişi zamirleri ve aynı cinsiyet/sayı sınıfındaki
    3. kişi zamirleri dahil), goal_outcome (amaç/sonuç cümlesi ya da ATTEMPT/SUCCEED/FAIL + açık tümleç),
    repetition (aynı fiil lemması anlatıda ≥ 2 kez), narrative_turn (karşıtlık/dönüş bağlacı olan cümle),
    final_sentence (YALNIZ kayıt; tek başına puan getirmez, başka kanıtla birlikteyse +1).
  * Dilsel açıdan güvenilir ilişkide (güvenilirlik high; ya da medium ve rol notu yok) düşük önem ELEMEZ,
    yalnız sıralamada sona atar (max_relations / bütçe yine uygulanır). Önem puanı, anlam ya da rol hatasını
    (reject / low) asla geçersiz kılmaz: önem yalnız anlam+rol denetiminden SAĞ ÇIKAN adaylara bakılır.

Anlam/rol düzeltmesi (sr_fix) — genel dilsel kurallar; soru kimliğine ya da belirli hikâyeye bağlı istisna YOK:
  * olumsuz emir / uyarı ('Don't let X fool you', 'Never trust ...'): olay gerçekleşmiş sayılmaz → ELE
  * olumsuz içerimli yönetici fiil (deny / refuse / avoid / fail / stop / forget ... + gerund/xcomp): iç olay
    gerçekleşmemiş → ELE (REFUSE/FAIL ilişkisinin kendisi değil, içindeki olay)
  * söz / anlaşma / istek bağlamı (agree, promise, vow, pledge, want X to, ask X to ...) ve 'would / was to':
    kip etiketi [promised/requested, not stated as done] → DÜZELT (pending_review)
  * rüya / hayal bağlamı ('in a dream'): [belief, not asserted] → DÜZELT
  * hafif fiil ve deyimler: give + olay/durum adı (a bite, a stomachache) → ELE; cansız soyut özne + GIVE/DECEIVE/
    HELP/PROTECT/REFUSE/ATTEMPT → ELE; find + öznenin iyelik zamiri (find their tune/voice/way) → ELE;
    find + cansız ad → GAIN değil FIND (DÜZELT); gather/collect + canlı nesne (topla) → ELE;
    olumsuz kip + ignore/deny/help/resist (couldn't ignore) → ELE; söylem kalıbındaki ad özne olamaz
    ('Long story short') → ELE; iki argüman aynı kimlik (reflexive değil) → ELE
  * try/attempt/refuse/decline/fail/manage + to-tümleç: kontrol fiili anlamı kesin → anlam 'confirmed'
  * edilgen sıfat-fiil ('his son, killed by a lion'): eden = by-tümleci, hasta = nitelenen ad → DÜZELT
  * edilgen ve eden belirtilmemiş: hasta açık ise güvenilirlik cezası YOK (yalnız 'someone')
  * eksik zorunlu nesne metinde dobj olarak varsa tamamlanır → DÜZELT; alıcı 'to/with' tümlecinde ise GIVE'a eklenir
  * zamir öncülleri: yalnız önceki 2 cümle + aynı cümle, sayı (tekil/çoğul) uyumu, Bağlama İlkesi B
    (nesne zamiri aynı cümlecikteki özneyle eşgönderimli olamaz)
  * mastar amaç cümleciğinde örtük özne ve yönetici cümlede başka canlı katılımcı → 'controller_ambiguous' cezası

Düzeltilen (correct) satırın eski doğruluk etiketi aktarılmaz: değerlendirme katmanı bunları pending_review
sayar. Güvenilir ilişki kalmazsa blok boş → prompt birebir B00. Girdi yalnız enrich(text, config).
"""
import re

from . import narrative_core as NC
from .cara import (ANIMATE_LEX, NEEDS_OBJECT, PRONOUN_GENDER, REL_ORDER, SAL_ORDER, ContextAwareRelationalAbstraction,
                   _fmt, _lexname_noun, _span, role_check, salience, sense_check)

NEG_IMPLICATIVE = {"deny", "refuse", "decline", "avoid", "fail", "neglect", "forget", "stop", "quit", "cease",
                   "prevent", "refrain", "resist"}
COMMIT_VERBS = {"agree", "promise", "vow", "pledge", "swear", "offer", "plan", "intend", "threaten", "resolve"}
REQUEST_VERBS = {"want", "ask", "beg", "order", "command", "tell", "urge", "wish", "need", "expect", "require",
                 "invite", "advise", "instruct", "request"}
DREAM_NOUNS = {"dream", "vision", "nightmare", "imagination", "fantasy", "daydream"}
LIGHT_GIVE_LEX = {"noun.act", "noun.event", "noun.state", "noun.feeling", "noun.phenomenon", "noun.attribute",
                  "noun.process"}
TRANSFER_LEX = {"noun.possession", "noun.artifact", "noun.food", "noun.substance", "noun.object", "noun.plant",
                "noun.animal", "noun.communication"}
NEG_QUANT = {"nothing", "nobody", "none", "noone", "no-one", "which", "what", "whatever"}
AGENTIVE = {"GIVE", "DECEIVE", "HELP", "PROTECT", "REFUSE", "ATTEMPT"}
AGENT_LEX = ANIMATE_LEX | {"noun.group"}
LITOTES_VERBS = {"ignore", "deny", "help", "resist", "overlook", "avoid"}
GATHER_VERBS = {"gather", "collect", "assemble", "round"}
DISCOURSE_FORMULAS = ("long story short", "to make a long story short", "in short", "truth be told", "mind you",
                      "god knows", "heaven knows")
CONTROL_XCOMP = {"try": "ATTEMPT", "attempt": "ATTEMPT", "refuse": "REFUSE", "decline": "REFUSE", "fail": "FAIL",
                 "manage": "SUCCEED", "succeed": "SUCCEED", "strive": "ATTEMPT", "struggle": "ATTEMPT"}
PREP_WORDS = {"to", "with", "for", "of", "from", "by", "at", "in", "on"}
FIRST_SECOND = {"i": "1s", "me": "1s", "my": "1s", "myself": "1s", "we": "1p", "us": "1p", "our": "1p",
                "you": "2", "your": "2", "yourself": "2"}


def _noun_lexes(word):
    try:
        from nltk.corpus import wordnet as wn
        return [s.lexname() for s in wn.synsets(word, pos="n")]
    except Exception:  # noqa: BLE001
        return []


def _is_inanimate_common(tok):
    """Özne ad ve WordNet'te HİÇBİR anlamı canlı/grup değil (kişi varlığı, zamir → canlı kabul edilir).
    'kite' (uçurtma / çaylak kuşu) gibi bir canlı anlamı olan ad cansız SAYILMAZ (çekimser)."""
    if tok is None or tok.pos_ not in ("NOUN", "PROPN") or tok.ent_type_ in ("PERSON", "NORP", "ORG", "GPE"):
        return False
    lexes = _noun_lexes(tok.lemma_.lower())
    return bool(lexes) and not (set(lexes) & AGENT_LEX)


def _light_object(dobj):
    """give + olay/durum adı. Dönüş: (durum, ilişki|None). Ad bir VERB2REL fiilinden türemişse ilişki düzeltilir
    ('gave a bite' → HARM, 'gave assistance' → HELP); türev yoksa ve hiçbir anlamı aktarılabilir nesne değilse ele."""
    lexes = _noun_lexes(dobj.lemma_.lower())
    if not lexes or lexes[0] not in LIGHT_GIVE_LEX:
        return None, None
    try:
        from nltk.corpus import wordnet as wn
        verbs = sorted({d.name() for s_ in wn.synsets(dobj.lemma_.lower(), "n") for lm in s_.lemmas()
                        for d in lm.derivationally_related_forms() if d.synset().pos() == "v"})
    except Exception:  # noqa: BLE001
        verbs = []
    rels = sorted({NC.VERB2REL[v] for v in verbs if NC.VERB2REL.get(v) and NC.VERB2REL[v] != "GIVE"})
    if len(rels) == 1:
        return "corrected", rels[0]
    if not (set(lexes[:3]) & TRANSFER_LEX):
        return "rejected", None
    return None, None


def _subject_tok(v):
    s = [c for c in v.children if c.dep_ in ("nsubj", "nsubjpass")]
    if s:
        return s[0]
    if v.dep_ in ("xcomp", "advcl", "conj") and v.head.i != v.i:
        return _subject_tok(v.head) if v.head.i != v.i else None
    return None


def negative_imperative(v):
    """'Don't let his clothes fool you' / 'Never trust a liar': olumsuz emir kapsamındaki olay."""
    chain = [v] + list(v.ancestors)
    for h in chain:
        kids = list(h.children)
        neg = any(k.dep_ == "neg" or k.lower_ == "never" for k in kids)
        no_subj = not any(k.dep_ in ("nsubj", "nsubjpass", "expl") for k in kids)
        base = h.tag_ == "VB" or h.lemma_.lower() == "let"
        if neg and no_subj and base and (h.dep_ == "ROOT" or h.dep_ == "conj"):
            return f"negative_imperative('{h.text}')"
    return None


def neg_implicative_governor(v):
    for a in v.ancestors:
        if a.pos_ == "VERB" and a.lemma_.lower() in NEG_IMPLICATIVE and a.i != v.i:
            return a
        if a.dep_ in ("ROOT",):
            break
    return None


def commitment_context(v):
    """söz / anlaşma / istek kapsamı ya da 'would', 'was to' kipi → gerçekleşmiş olay değil."""
    for h in [v] + [a for a in v.ancestors if a.dep_ != "ROOT"][:2]:
        for k in h.children:
            if k.dep_ == "aux" and k.lower_ in ("would", "'d"):
                return "modal_would"
    if any(k.dep_ == "aux" and k.lower_ == "to" for k in v.children) and v.head.lemma_.lower() == "be" and \
            v.head.dep_ in ("ccomp", "ROOT", "conj"):
        return "was_to"
    for a in v.ancestors:
        lem = a.lemma_.lower()
        if lem in COMMIT_VERBS:
            return f"commitment('{a.text}')"
        if lem in REQUEST_VERBS and v.dep_ in ("xcomp", "ccomp"):
            return f"request('{a.text}')"
        if a.dep_ == "ROOT":
            break
    return None


def dream_context(v):
    sent = v.sent
    for t in sent:
        if t.lemma_.lower() in DREAM_NOUNS and t.dep_ == "pobj" and t.head.lower_ in ("in", "during"):
            return f"dream('{t.text}')"
        if t.lemma_.lower() == "dream" and t.pos_ == "VERB" and t.i < v.i:
            return f"dream('{t.text}')"
    return None


def litotes(v):
    neg = any(k.dep_ == "neg" for k in v.children)
    modal = any(k.dep_ == "aux" and k.lemma_.lower() in ("can", "could") for k in v.children)
    if v.lemma_.lower() in LITOTES_VERBS and neg and modal:
        return f"litotes('{v.text}')"
    return None


def discourse_formula_arg(doc, tok):
    if tok is None:
        return None
    low = doc.text.lower()
    for f in DISCOURSE_FORMULAS:
        for m in re.finditer(re.escape(f), low):
            if m.start() <= tok.idx < m.end():
                return f
    return None


def _number(tok):
    if tok.lower_ in ("they", "them", "their", "themselves"):
        return "p"
    if tok.tag_ in ("NNS", "NNPS"):
        return "p"
    return "s"


def antecedents_v11(doc, v, pron, subj_tok):
    """Sayı uyumlu, yakın bağlam (önceki 2 cümle + bu cümle), Bağlama İlkesi B."""
    sents = list(doc.sents)
    si = next(k for k, s in enumerate(sents) if s.start <= v.i < s.end)
    lo = sents[max(0, si - 2)].start
    want = "p" if pron in ("they", "them", "their") else "s"
    seen = []
    for t in doc[lo:v.i]:
        if t.ent_type_ == "PERSON" and t.pos_ == "PROPN":
            key = t.text
        elif t.pos_ == "NOUN" and _lexname_noun(t) in ANIMATE_LEX:
            key = t.lemma_.lower()
        else:
            continue
        if _number(t) != want:
            continue
        if subj_tok is not None and pron in ("him", "her", "them") and t.i == subj_tok.i:
            continue                                     # Bağlama İlkesi B
        if key not in seen:
            seen.append(key)
    return seen


def _pp_objects(v, preps=("to", "with")):
    """Fiilin KENDİ cümleciğindeki 'to/with' tümleçlerinin adları (fiile ya da nesne öbeğine bağlı; iç içe fiil yok)."""
    out = []
    for tok in v.subtree:
        if tok.dep_ not in ("prep", "dative") or tok.lower_ not in preps:
            continue
        h, ok = tok.head, True
        while h.i != v.i:
            if h.pos_ in ("VERB", "AUX"):
                ok = False
                break
            h = h.head
        if ok:
            out += [p for p in tok.children if p.dep_ == "pobj"]
    return out


def role_check_v11(doc, v, cand, persons, events_by_i, quotes, arg_ids=None):
    """role_check (1.0.0) + PUM 02 kuralları. Dönüş: (aday, notlar, ceza, eleme|None, kip_düzeltmesi|None)."""
    c = dict(cand)
    notes, penalty, reject = [], 0, None
    kids = list(v.children)
    subj = _subject_tok(v)
    # edilgen sıfat-fiil: '(his son lying dead,) killed by a lion'
    agent_pp = [p for k in kids if k.dep_ == "agent" for p in k.children if p.dep_ == "pobj"]
    passive = any(k.dep_ == "nsubjpass" for k in kids)
    if not passive and agent_pp and v.tag_ == "VBN" and v.dep_ in ("acl", "advcl", "conj", "relcl") and len(c["args"]) >= 1:
        c["args"] = [agent_pp[0].lemma_.lower()] + c["args"][:1] + c["args"][2:]
        notes.append(f"passive_participle: agent = by-phrase '{agent_pp[0].text}'")
    elif passive:
        patient = next(k for k in kids if k.dep_ == "nsubjpass")
        if agent_pp and len(c["args"]) >= 2:
            c["args"] = [c["args"][1], c["args"][0]] + c["args"][2:]
            notes.append(f"passive: swapped roles (agent = by-phrase '{agent_pp[0].text}', patient = '{patient.text}')")
        elif agent_pp and len(c["args"]) == 1:
            c["args"] = [agent_pp[0].lemma_.lower(), c["args"][0]]
            notes.append(f"passive: agent = by-phrase '{agent_pp[0].text}'")
        else:
            c["args"] = ["someone"] + c["args"][:1] + c["args"][2:]
            notes.append(f"passive: '{patient.text}' is the patient; agent not stated")
            penalty += 1
    # eksik zorunlu nesne: metinde dobj varsa tamamla
    dobj = [k for k in kids if k.dep_ == "dobj"]
    if c["predicate"] in NEEDS_OBJECT and len(c["args"]) < 2:
        if dobj and dobj[0].pos_ in ("NOUN", "PROPN", "PRON"):
            c["args"] = c["args"] + [dobj[0].lemma_.lower() if dobj[0].pos_ != "PRON" else dobj[0].lower_]
            notes.append(f"object_completed_from_dobj('{dobj[0].text}')")
        else:
            notes.append("missing_object")
            penalty += 1
    # argüman olarak edat ('to', 'with' …): tümlecin adıyla değiştir, yoksa ele
    inv = {vv: kk for kk, vv in (arg_ids or {}).items()}
    bad = [j for j, a in enumerate(c["args"]) if str(inv.get(a, a)).lower() in PREP_WORDS]
    if bad:
        pp = _pp_objects(v, ("to", "with", "for"))
        if pp:
            c["args"] = [a if j not in bad else (pp[0].text if pp[0].pos_ == "PROPN" else pp[0].lemma_.lower())
                         for j, a in enumerate(c["args"])]
            notes.append(f"preposition_argument_replaced_by_pobj('{pp[0].text}')")
        else:
            reject = "preposition_as_argument"
    # GIVE alıcısı 'to / with' tümlecinde
    if c["predicate"] == "GIVE":
        rec = _pp_objects(v)
        if len(c["args"]) < 3 and rec:
            c["args"] = [c["args"][0], rec[0].lemma_.lower() if rec[0].pos_ != "PROPN" else rec[0].text] + c["args"][1:]
            notes.append(f"recipient_completed_from_pp('{rec[0].text}')")
        elif len(c["args"]) < 3:
            notes.append("give_incomplete")
    # zamir belirsizliği (sayı + yakınlık + Bağlama B)
    for a in c["args"]:
        a_low = str(a).lower()
        g = PRONOUN_GENDER.get(a_low)
        if g not in ("m", "f", "p"):
            continue
        ants = antecedents_v11(doc, v, a_low, subj)
        if len(ants) >= 2:
            notes.append(f"ambiguous_pronoun:{a}({len(ants)} candidates)")
            if len(ants) >= 3:
                penalty += 1
    # mastar amaç cümleciğinde örtük özne + yönetici cümlede başka canlı katılımcı
    if v.dep_ in ("advcl", "acl", "xcomp") and any(k.dep_ == "aux" and k.lower_ == "to" for k in kids) and \
            not any(k.dep_ in ("nsubj", "nsubjpass") for k in kids):
        gov = v.head
        others = [t for t in gov.subtree if t.dep_ in ("dobj", "pobj") and t.i < v.i and
                  (t.ent_type_ == "PERSON" or _lexname_noun(t) in ANIMATE_LEX)]
        if others and gov.lemma_.lower() not in CONTROL_XCOMP and gov.lemma_.lower() not in REQUEST_VERBS:
            notes.append(f"controller_ambiguous(implicit subject; '{others[0].text}' in governing clause)")
            penalty += 1
    # olumsuz niyet (1.0.0) + yeni elemeler
    head = v.head
    if v.dep_ == "xcomp" and head.i != v.i and any(k.dep_ == "neg" for k in head.children):
        reject = "negated_intention(head verb negated)"
    reject = reject or negative_imperative(v)
    g = neg_implicative_governor(v)
    if not reject and g is not None and c["predicate"] not in ("REFUSE", "FAIL", "PREVENT"):
        reject = f"neg_implicative_governor('{g.text}')"
    reject = reject or litotes(v)
    dsubj = next((k for k in kids if k.dep_ == "nsubj"), None)       # yalnız doğrudan özne
    if not reject and dsubj is not None and c["predicate"] in AGENTIVE and _is_inanimate_common(dsubj):
        reject = f"inanimate_agent('{dsubj.text}' for {c['predicate']})"
    if not reject and any(str(a).lower() in NEG_QUANT for a in c["args"]):
        reject = "negative_or_wh_quantifier_argument"
    f = discourse_formula_arg(doc, subj)
    if not reject and f:
        reject = f"subject_in_discourse_formula('{f}')"
    if not reject and len(c["args"]) >= 2 and (c["args"][0] == c["args"][1] or (
            str(c["args"][0]).lower() in FIRST_SECOND and str(c["args"][1]).lower() in FIRST_SECOND and
            FIRST_SECOND[str(c["args"][0]).lower()] == FIRST_SECOND[str(c["args"][1]).lower()])):
        reject = "identical_arguments(not reflexive)"
    # kip: alıntı / inanç (1.0.0) + söz/istek + rüya
    ev = events_by_i.get(v.i) or {}
    in_quote = bool(ev.get("in_quote")) or any(a <= v.idx < b for a, b in quotes)
    from .cara import BELIEF_VERBS, SAY_VERBS
    belief = [a for a in v.ancestors if a.lemma_.lower() in BELIEF_VERBS]
    said = [a for a in v.ancestors if a.lemma_.lower() in SAY_VERBS]
    mod_fix = None
    if c["modality"] == "real" and (in_quote or said):
        c["modality"] = "reported"
        notes.append("reported/quoted → tagged [reported, not asserted]")
    if c["modality"] == "real" and belief:
        c["modality"] = "belief"
        notes.append(f"belief context ('{belief[0].text}') → tagged [belief, not asserted]")
    if c["modality"] in ("real", "reported"):
        dc = dream_context(v)
        if dc:
            c["modality"] = "belief"
            mod_fix = dc
            notes.append(f"{dc} → tagged [belief, not asserted]")
    if c["modality"] in ("real",):
        cc = commitment_context(v)
        if cc:
            c["modality"] = "unrealized_goal"
            mod_fix = cc
            notes.append(f"{cc} → tagged [intended, not stated as done]")
    return c, notes, penalty, reject, mod_fix


def sense_check_v11(v, cand, use_lesk=True):
    """sense_check (1.0.0) + kontrol fiili, hafif fiil, deyim ve find/gather kuralları."""
    lemma = cand["verb"]
    kids = list(v.children)
    dobj = [c for c in kids if c.dep_ == "dobj"]
    obj_lex = _lexname_noun(dobj[0]) if dobj else None
    obj_anim = bool(dobj) and (obj_lex in ANIMATE_LEX or dobj[0].ent_type_ == "PERSON" or
                               dobj[0].lower_ in NC.PERSON_PRONOUNS)

    def res(status, rule, evidence, predicate=None):
        return {"status": status, "predicate": predicate, "rule": rule, "evidence": evidence, "lex": obj_lex}
    if lemma in CONTROL_XCOMP and any(c.dep_ == "xcomp" for c in kids) and cand["predicate"] == CONTROL_XCOMP[lemma]:
        return res("confirmed", f"{lemma}:+to(xcomp) control verb", v.text)
    if cand["predicate"] == "GIVE" and dobj:
        st, rel_ = _light_object(dobj[0])
        if st == "corrected":
            return res("corrected", f"give:light_verb(deverbal object → {rel_})", f"{v.text} {dobj[0].text}", rel_)
        if st == "rejected":
            return res("rejected", f"give:light_verb(event/state object {obj_lex})", f"{v.text} {dobj[0].text}")
    if lemma == "find" and dobj:
        subj = _subject_tok(v)
        poss = [c for c in dobj[0].children if c.dep_ == "poss"]
        if poss and subj is not None and (poss[0].lower_ in ("my", "your", "his", "her", "its", "our", "their")):
            return res("rejected", "find:idiom(object with subject-possessive: find one's tune/way/voice)",
                       f"{v.text} {poss[0].text} {dobj[0].text}")
    if lemma in GATHER_VERBS and obj_anim:
        return res("rejected", f"{lemma}:assemble(animate object)", f"{v.text} {dobj[0].text}")
    base = sense_check(v, cand, use_lesk)
    if lemma == "find" and base["status"] == "confirmed" and cand["predicate"] == "GAIN":
        acq = [t for t in v.sent if t.i > v.i and t.pos_ == "VERB" and
               t.lemma_.lower() in ("take", "keep", "pick", "carry", "eat", "grab", "seize", "collect", "steal")]
        if not acq:
            return res("corrected", "find:discover≠acquire(no acquisition verb follows)", f"{v.text} {dobj[0].text}",
                       "FIND")
    return base


class CARA11(ContextAwareRelationalAbstraction):
    """D27 1.1.0 adayı. sal_fix / sr_fix ayrı ayrı açılıp kapanabilir; diğer süzgeç bayrakları 1.0.0 ile aynı."""
    version = "1.1.0"
    pilot = False

    def __init__(self, method_id="D27v11", sal_fix=True, sr_fix=True):
        self.method_id = method_id
        self.name = f"CARA 1.1.0 ({'+'.join(x for x, on in (('salience', sal_fix), ('sense/role', sr_fix)) if on)})"
        self.description = ("D27 1.1.0 adayı (PUM 02): " + ("önem yumuşatma " if sal_fix else "") +
                            ("anlam/rol düzeltmesi" if sr_fix else "") + "; 1.0.0 değişmedi.")
        self.default_config = dict(ContextAwareRelationalAbstraction.default_config, sal_fix=sal_fix, sr_fix=sr_fix,
                                   peripheral_policy="backfill")

    def _extract(self, A, cfg, warnings):  # noqa: C901
        doc = A["doc"]
        evs = {e["i"]: e for e in A["events"]}
        quotes = NC._quoted_ranges(doc.text)
        base = [dict(r) for r in A["relations"]]
        trace = []
        for k, r in enumerate(base):
            v = doc[r["i"]]
            t = {"candidate_index": k, "d22_line": _fmt(r), "verb": r["verb"], "verb_char": _span(v),
                 "source": r["source"], "sentence_index": r["sent"], "checks": {}, "reasons": [], "triggered": []}
            cand = dict(r)
            rel = 1
            decision = "accept"
            # anlam (her zaman değerlendirilir → 'triggered'; karar yalnız süzgeç açıkken)
            s = sense_check_v11(v, cand, cfg["use_lesk"]) if cfg["sr_fix"] else sense_check(v, cand, cfg["use_lesk"])
            t["checks"]["sense"] = s
            if s["status"] in ("rejected", "corrected", "mismatch"):
                t["triggered"].append("sense:" + s["rule"])
            if cfg["sense_filter"]:
                if s["status"] == "rejected":
                    decision = "reject"
                    t["reasons"].append("sense:" + s["rule"])
                elif s["status"] == "corrected":
                    if cand["predicate"] == "GIVE" and s["rule"].startswith("give:light_verb") and len(cand["args"]) >= 2:
                        cand["args"] = cand["args"][:2]          # (veren, alıcı) → (eden, etkilenen)
                    cand["predicate"] = s["predicate"]
                    decision = "correct"
                    t["reasons"].append("sense:" + s["rule"])
                elif s["status"] == "confirmed":
                    rel = 0
                elif s["status"] == "mismatch":
                    rel = 2
                    t["reasons"].append("sense:" + s["rule"])
            # rol / kip
            if cfg["sr_fix"]:
                c2, notes, pen, rej, modfix = role_check_v11(doc, v, cand, A["persons"], evs, quotes, A["arg_ids"])
            else:
                c2, notes, pen, rej = role_check(doc, v, cand, A["persons"], evs, quotes)
                modfix = None
            t["checks"]["role"] = {"notes": notes, "penalty": pen, "reject": rej, "modality_fix": modfix}
            t["triggered"] += ["role:" + n for n in notes] + (["role:" + rej] if rej else [])
            role_notes = [n for n in notes if n.startswith(("missing", "ambig", "controller"))]
            if decision != "reject" and cfg["role_check"]:
                if rej:
                    decision = "reject"
                    t["reasons"].append("role:" + rej)
                else:
                    if c2 != cand:
                        if decision == "accept":
                            decision = "correct"
                        t["reasons"] += ["role:" + n for n in notes if not n.startswith(("missing", "give_", "ambig",
                                                                                          "controller"))]
                    cand = c2
                    rel = min(2, rel + pen)
                    t["reasons"] += ["role:" + n for n in role_notes]
            t["role_clean"] = not role_notes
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
            if cfg["sal_fix"]:
                label, score, comp = salience_v11(A, rels, j)
            else:
                label, score, comp = salience(A, rels, j)
            t["salience"] = {"label": label, "score": score, "components": comp}
            low = SAL_ORDER.index(label) > SAL_ORDER.index(cfg["min_salience"])
            if low:
                t["triggered"].append(f"salience:{label}(score {score})")
            if cfg["salience_filter"] and low:
                reliable = t["reliability"] == "high" or (t["reliability"] == "medium" and t["role_clean"])
                if cfg["sal_fix"] and reliable:
                    t["salience"]["used_for"] = "ordering_only(reliable relation)"
                    t["peripheral_reliable"] = True
                else:
                    t["decision"] = "reject"
                    t["reasons"].append(f"salience:{label}(score {score})")
        if cfg["sal_fix"] and cfg.get("peripheral_policy") == "backfill":
            # düşük önemli güvenilir ilişki yalnız daha önemli bir ilişki kalmadıysa kullanılır (sıralama/doldurma)
            stronger = [t for t in trace if t["decision"] != "reject" and not t.get("peripheral_reliable")]
            for t in trace:
                if t.get("peripheral_reliable") and t["decision"] != "reject" and stronger:
                    t["decision"] = "reject"
                    t["reasons"].append(f"salience:{t['salience']['label']}(backfill: stronger relation present)")
        for t in trace:
            t.setdefault("salience", None)
            t["line"] = _fmt(t["relation"]) if t["decision"] != "reject" else None
        kept = [t for t in trace if t["decision"] != "reject"]
        if len(kept) < cfg["min_relations"]:
            warnings.append("fallback:no_reliable_relation" if base else "fallback:no_relation")
            return [], {"trace": trace}
        kept.sort(key=lambda t: (SAL_ORDER.index(t["salience"]["label"]) if cfg["salience_filter"] else 0,
                                 -(t["salience"]["score"] if cfg["sal_fix"] else 0), t["relation"]["i"]))
        anns = [dict(t["relation"], type="RELATION", line=t["line"], reliability=t["reliability"],
                     salience=t["salience"]["label"]) for t in kept]
        return anns, {"trace": trace, "arg_ids": A["arg_ids"]}


def _arg_keys(A, a):
    """Argümanın yüzey anahtarları: kimlik → lemma/ad; zamir → kişi/sayı sınıfı."""
    s = str(a)
    low = s.lower()
    if low in FIRST_SECOND:
        return {"pron:" + FIRST_SECOND[low]}
    if low in PRONOUN_GENDER:
        return {"pron:" + PRONOUN_GENDER[low]}
    inv = {v: k for k, v in A["arg_ids"].items()}
    inv.update({v: k for k, v in A["persons"]["ids"].items()})
    name = inv.get(s, s.strip('"'))
    return {s, str(name).split()[-1].lower()} if name else {s}


def salience_v11(A, cands, k):
    """Ayrı kanıt bileşenleri (kalibre edilmemiş tam sayı). Son cümle tek başına puan getirmez."""
    doc = A["doc"]
    c = cands[k]
    keys = set().union(*[_arg_keys(A, a) for a in c["args"]]) if c["args"] else set()
    link = sum(1 for j, o in enumerate(cands) if j != k and keys & set().union(*[_arg_keys(A, a) for a in o["args"]]))
    count = {}
    for t in doc:
        low = t.lower_
        if low in FIRST_SECOND:
            key = "pron:" + FIRST_SECOND[low]
        elif low in PRONOUN_GENDER:
            key = "pron:" + PRONOUN_GENDER[low]
        else:
            key = t.lemma_.lower()
        count[key] = count.get(key, 0) + 1
        if t.lower_ != key:
            count[t.lower_] = count.get(t.lower_, 0) + 1
    recur = sum(1 for a in c["args"] if any(count.get(x.split(":")[-1] if not x.startswith("pron:") else x, 0) >= 2
                                              for x in _arg_keys(A, a)))
    goal_sents = {g["evidence"]["sent"] for g in A["goals"] if g.get("evidence")} | {g["sent"] for g in A["goals"]}
    goal_sents |= {t["final"]["sent"] for t in A["transitions"] if t.get("final")}
    result_sents = {cue["sent"] for cue in A["cues"]["result"]}
    goal_outcome = int(c["sent"] in goal_sents or c["sent"] in result_sents or
                       (c["predicate"] in ("ATTEMPT", "SUCCEED", "FAIL") and len(c["args"]) >= 2))
    turn = int(c["sent"] in {cue["sent"] for cue in A["cues"]["contrast"]})
    rep = int(sum(1 for t in doc if t.pos_ == "VERB" and t.lemma_.lower() == c["verb"]) >= 2)
    nsent = len(list(doc.sents))
    final = int(c["sent"] == nsent - 1)
    comp = {"main_event_link": min(link, 2), "actor_continuity": min(recur, 2), "goal_outcome": 2 * goal_outcome,
            "repetition": rep, "narrative_turn": turn,
            "final_sentence_with_other_evidence": int(final and (link > 0 or goal_outcome or turn)),
            "final_sentence_only_recorded": final}
    score = sum(v for kk, v in comp.items() if kk != "final_sentence_only_recorded")
    label = "central" if score >= 3 else "secondary" if score >= 1 else "peripheral"
    return label, score, comp
