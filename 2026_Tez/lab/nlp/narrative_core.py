"""
Faz G (Tez V3) ortak anlatı analizi — D17–D26 ve G0.3 / D25 öznitelikleri bu modülü paylaşır.

Tek parse, tek analiz: `analyze(text)` spaCy çıktısından (base.parse, lru önbellekli) deterministik bir
yapı üretir ve kendisi de lru önbelleklidir; aynı metin bir koşuda bir kez işlenir.

GİRDİ YALNIZCA METİNDİR. Doğru cevap, seçenek meta bilgisi, model cevapları, soru kimliği veya geçmiş
başarı bilgisi bu modüle hiçbir yoldan girmez (tests/test_phaseg.py doğrular).

Sözlükler benchmark cevaplarından türetilmedi; genel dilbilim kaynaklarından elle derlendi:
  * zaman işaretleri: TimeML SIGNAL sınıfı örnekleri (Pustejovsky ve ark., 2003), PDTB 2.0 Temporal bağlaçları
  * karşıtlık / neden: PDTB 2.0 açık bağlaç listesi (Comparison / Contingency)
  * amaç / beklenti / sonuç fiilleri: Levin (1993) ve VerbNet sınıf adlarına göre (ör. want-32.1, try-61,
    succeed-74, fail; give-13.1, get-13.5.1, steal-10.5, help-72, harm/hurt-40.8.3, deceive) — elle seçilmiş
    küçük çekirdek; kapsam sınırlıdır ve raporlarda böyle belirtilir.
Çıkarılan her öğe kaynak metindeki karakter aralığını (start/end) taşır.
"""
import functools
import math
import re

from .base import NEGATION_WORDS, negations, parse, tokens_span

# ── sözlükler ─────────────────────────────────────────────────────────────────
TEMPORAL_MARKERS = {
    ("before",), ("after",), ("until",), ("till",), ("while",), ("when",), ("whenever",), ("previously",),
    ("eventually",), ("later",), ("earlier",), ("finally",), ("then",), ("meanwhile",), ("afterwards",),
    ("afterward",), ("soon",), ("once",), ("as", "soon", "as"), ("at", "last"), ("in", "the", "end"),
    ("by", "the", "time"), ("one", "day"), ("the", "next", "day"), ("after", "that"), ("before", "that"),
    ("at", "the", "same", "time"), ("by", "then"), ("ever", "since"), ("from", "then", "on"),
}
CONTRAST_MARKERS = {
    ("but",), ("however",), ("yet",), ("although",), ("though",), ("even", "though"), ("instead",),
    ("nevertheless",), ("nonetheless",), ("whereas",), ("despite",), ("in", "spite", "of"),
    ("on", "the", "other", "hand"), ("on", "the", "contrary"), ("unfortunately",), ("ironically",),
    ("unexpectedly",), ("surprisingly",), ("to", "his", "surprise"), ("to", "her", "surprise"),
    ("to", "their", "surprise"), ("only", "to"),
}
ADVERSATIVE_MARKS = {"although", "though", "despite", "whereas"}   # alt yan cümle başı (mark/prep)
CAUSAL_MARKERS = {
    ("because",), ("so",), ("therefore",), ("thus",), ("hence",), ("consequently",), ("as", "a", "result"),
    ("because", "of"), ("due", "to"), ("so", "that"), ("in", "order", "to"), ("for", "this", "reason"),
}
RESULT_MARKERS = {
    ("finally",), ("eventually",), ("in", "the", "end"), ("at", "last"), ("as", "a", "result"),
    ("consequently",), ("therefore",), ("thus",), ("so",), ("ended", "up"), ("turned", "out"),
    ("from", "then", "on"), ("ever", "since"), ("never", "again"), ("from", "that", "day"),
}
PIVOT_TEMPORAL = {("suddenly",), ("one", "day"), ("then",), ("finally",), ("at", "last"), ("eventually",),
                  ("in", "the", "end"), ("soon",), ("after", "that")}

GOAL_VERBS = {"want", "wish", "hope", "try", "attempt", "plan", "decide", "intend", "aim", "seek", "strive",
              "desire", "long", "yearn", "mean", "determine", "resolve", "dream", "endeavor", "endeavour",
              "set", "hurry", "rush", "struggle", "work"}
ATTEMPT_VERBS = {"try", "attempt", "strive", "endeavor", "endeavour", "struggle", "seek"}
EXPECT_VERBS = {"expect", "think", "believe", "assume", "suppose", "predict", "anticipate", "imagine",
                "count", "promise", "plan", "hope"}
SUCCESS_VERBS = {"succeed", "manage", "achieve", "accomplish", "win", "attain", "reach", "obtain",
                 "complete", "finish", "earn"}
FAILURE_VERBS = {"fail", "lose", "miss", "ruin", "collapse", "perish", "die", "drown", "starve", "sink"}
MODALS = {"would", "could", "might", "may", "should", "can", "will", "shall", "must", "'d", "'ll"}
CONDITION_MARKS = {"if", "unless", "whether"}
# biliş / aktarma fiilleri: ccomp içeriği anlatıcı tarafından gerçekleşmiş olarak ileri sürülmez ("She suspected that
# he had been stealing") → 'reported' kipliği; durum geçişi / ilişki olarak gerçek olay sayılmaz
REPORT_VERBS = {"suspect", "think", "believe", "say", "claim", "fear", "doubt", "wonder", "hope", "imagine", "dream",
                "suppose", "assume", "guess", "worry", "pretend", "tell", "argue", "insist", "deny", "expect",
                "feel", "hear", "rumor", "rumour", "promise", "swear", "boast", "think"}

# durum boyutu: lemma → (boyut, geçiş). Geçiş özne (yoksa nesne) için; nesne tarafını belirtenler 'obj'.
STATE_LEXICON = {
    # POSSESSION (Levin 13: change of possession)
    "lose": ("POSSESSION", "LOSS"), "spend": ("POSSESSION", "LOSS"), "waste": ("POSSESSION", "LOSS"),
    "give": ("POSSESSION", "TRANSFER_OUT"), "sell": ("POSSESSION", "TRANSFER_OUT"),
    "donate": ("POSSESSION", "TRANSFER_OUT"), "drop": ("POSSESSION", "LOSS"),
    "gain": ("POSSESSION", "GAIN"), "find": ("POSSESSION", "GAIN"), "receive": ("POSSESSION", "GAIN"),
    "obtain": ("POSSESSION", "GAIN"), "acquire": ("POSSESSION", "GAIN"), "earn": ("POSSESSION", "GAIN"),
    "buy": ("POSSESSION", "GAIN"), "inherit": ("POSSESSION", "GAIN"), "steal": ("POSSESSION", "GAIN"),
    "collect": ("POSSESSION", "GAIN"), "gather": ("POSSESSION", "GAIN"),
    # KNOWLEDGE
    "learn": ("KNOWLEDGE", "GAIN"), "realize": ("KNOWLEDGE", "GAIN"), "realise": ("KNOWLEDGE", "GAIN"),
    "discover": ("KNOWLEDGE", "GAIN"), "notice": ("KNOWLEDGE", "GAIN"), "understand": ("KNOWLEDGE", "GAIN"),
    "forget": ("KNOWLEDGE", "LOSS"),
    # TRUST (nesne tarafında kırılma)
    "betray": ("TRUST", "BROKEN"), "deceive": ("TRUST", "BROKEN"), "trick": ("TRUST", "BROKEN"),
    "cheat": ("TRUST", "BROKEN"), "fool": ("TRUST", "BROKEN"), "trust": ("TRUST", "GRANTED"),
    # SOCIAL_RELATIONSHIP
    "befriend": ("SOCIAL_RELATIONSHIP", "BOND"), "marry": ("SOCIAL_RELATIONSHIP", "BOND"),
    "reconcile": ("SOCIAL_RELATIONSHIP", "BOND"), "join": ("SOCIAL_RELATIONSHIP", "BOND"),
    "quarrel": ("SOCIAL_RELATIONSHIP", "BREAK"), "abandon": ("SOCIAL_RELATIONSHIP", "BREAK"),
    "divorce": ("SOCIAL_RELATIONSHIP", "BREAK"), "desert": ("SOCIAL_RELATIONSHIP", "BREAK"),
    # PHYSICAL_CONDITION (Levin 45: change of state; 40.8.3 hurt)
    "die": ("PHYSICAL_CONDITION", "DECLINE"), "starve": ("PHYSICAL_CONDITION", "DECLINE"),
    "drown": ("PHYSICAL_CONDITION", "DECLINE"), "perish": ("PHYSICAL_CONDITION", "DECLINE"),
    "recover": ("PHYSICAL_CONDITION", "IMPROVE"), "heal": ("PHYSICAL_CONDITION", "IMPROVE"),
    "kill": ("PHYSICAL_CONDITION", "DECLINE_OBJ"), "injure": ("PHYSICAL_CONDITION", "DECLINE_OBJ"),
    "hurt": ("PHYSICAL_CONDITION", "DECLINE_OBJ"), "wound": ("PHYSICAL_CONDITION", "DECLINE_OBJ"),
    "break": ("PHYSICAL_CONDITION", "DECLINE_OBJ"), "destroy": ("PHYSICAL_CONDITION", "DECLINE_OBJ"),
    # AVAILABILITY
    "disappear": ("AVAILABILITY", "LOSS"), "vanish": ("AVAILABILITY", "LOSS"), "escape": ("AVAILABILITY", "LOSS"),
    "appear": ("AVAILABILITY", "GAIN"), "arrive": ("AVAILABILITY", "GAIN"),
    # SUCCESS / FAILURE
    "succeed": ("SUCCESS", "SUCCESS"), "win": ("SUCCESS", "SUCCESS"), "achieve": ("SUCCESS", "SUCCESS"),
    "manage": ("SUCCESS", "SUCCESS"), "accomplish": ("SUCCESS", "SUCCESS"),
    "fail": ("FAILURE", "FAILURE"),
}
# 'be/become/grow/feel/remain + sıfat' ile verilen açık durum (fiziksel/duygusal/maddi) — yalnız metinde geçen sıfat
COPULAS = {"be", "become", "grow", "feel", "remain", "get", "turn", "seem", "stay", "fall"}

# D22 ilişki sözlüğü (Levin/VerbNet sınıf adlarına göre elle seçilmiş çekirdek; benchmark cevaplarından türetilmedi)
RELATIONS = {
    "GIVE": {"give", "offer", "donate", "lend", "share", "grant", "feed"},
    "RECEIVE": {"receive", "accept", "obtain", "inherit"},
    "HELP": {"help", "assist", "aid", "support", "rescue", "save", "serve", "free"},
    "HARM": {"harm", "hurt", "attack", "injure", "kill", "bite", "beat", "destroy", "damage", "punish",
             "insult", "eat", "devour", "sting", "wound", "chase"},
    "LOSE": {"lose", "waste", "forfeit", "misplace", "drop"},
    "GAIN": {"gain", "earn", "acquire", "find", "collect", "gather", "steal"},
    "TRUST": {"trust", "believe", "rely", "depend", "confide"},
    "DECEIVE": {"deceive", "trick", "lie", "cheat", "fool", "betray", "mislead", "flatter"},
    "ATTEMPT": {"try", "attempt", "strive", "endeavor", "endeavour"},
    "SUCCEED": {"succeed", "manage", "achieve", "accomplish", "win"},
    "FAIL": {"fail"},
    "PROTECT": {"protect", "guard", "defend", "shelter", "shield", "warn", "hide"},
    "PREVENT": {"prevent", "stop", "block", "forbid", "prohibit", "hinder"},
    "REFUSE": {"refuse", "reject", "decline", "deny", "ignore"},
}
VERB2REL = {v: r for r, vs in RELATIONS.items() for v in vs}
# 'believe'/'get'/'take'/'find' çok anlamlı: yalnız doğrudan nesneyle (believe him, get the prize) kabul edilir
REL_NEED_OBJECT = {"believe", "find", "free", "stop", "hide", "eat", "give", "share", "win"}
# Hafif fiil deyimleri / parçacıklı fiiller ilişki sayılmaz (çok anlamlılık: "pay attention", "give up", "find out",
# "take time"). get/take/pay/pass/catch/hand/present çok anlamlı olduğundan sözlükten çıkarıldı (önizleme bulgusu).
REFLEXIVES = {"himself", "herself", "themselves", "itself", "myself", "yourself", "ourselves"}
EAT_LIKE = {"eat", "devour", "bite", "sting", "chase"}
LIGHT_OBJECTS = {"attention", "time", "care", "place", "part", "advantage", "look", "decision", "chance", "try",
                 "thought", "notice", "credit", "rise", "birth", "way", "hand", "damn"}

PERSON_PRONOUNS = {"he", "she", "him", "her", "they", "them", "i", "me", "we", "us", "you", "his", "hers",
                   "their", "theirs", "my", "our", "your", "himself", "herself", "themselves"}

_WORD_RE = re.compile(r"[A-Za-z][A-Za-z'\-]*")


def _match(lows, i, cue):
    return tuple(lows[i:i + len(cue)]) == cue


def find_cues(doc, cues: set, require_clause_start: set = frozenset()) -> list:
    """Çok kelimeli işaretleri bulur (uzun önce, çakışmasız). Dönüş: [{'cue', 'start', 'end', 'i', 'k', 'sent'}]."""
    lows = [t.lower_ for t in doc]
    order = sorted(cues, key=len, reverse=True)
    used, out = set(), []
    for i in range(len(doc)):
        if i in used:
            continue
        for cue in order:
            if not _match(lows, i, cue):
                continue
            k = len(cue)
            if cue in require_clause_start:
                prev = doc[i - 1] if i > 0 else None
                if not (i == doc[i].sent.start or (prev is not None and (prev.is_punct or prev.pos_ == "CCONJ"))):
                    continue
            if cue == ("but",) and doc[i].dep_ != "cc" and i != doc[i].sent.start:
                continue                                    # "nothing but", "all but"
            if cue == ("so",) and doc[i].dep_ not in ("cc", "advmod", "mark") :
                continue
            if cue == ("so",) and i + 1 < len(doc) and doc[i + 1].pos_ in ("ADJ", "ADV"):
                continue                                    # "so tired": derece zarfı, neden değil
            if cue == ("then",) and doc[i].dep_ not in ("advmod",):
                continue
            if cue == ("when",) and doc[i].dep_ not in ("advmod", "mark"):
                continue
            if cue == ("once",) and doc[i].dep_ != "mark":
                continue                                    # "once upon a time" / "once" (bir kez) zaman bağlacı değil
            if cue == ("soon",) and doc[i].dep_ != "advmod":
                continue
            if cue == ("yet",) and doc[i].dep_ not in ("cc", "advmod"):
                continue
            if cue == ("only", "to") and not (i + k < len(doc) and doc[i + k].pos_ in ("VERB", "AUX")):
                continue
            out.append({"cue": " ".join(cue), "start": doc[i].idx, "end": doc[i + k - 1].idx + len(doc[i + k - 1]),
                        "i": i, "k": k, "sent": sent_no(doc, doc[i])})
            used |= set(range(i, i + k))
            break
    return out


def sent_no(doc, tok) -> int:
    for j, s in enumerate(doc.sents):
        if s.start <= tok.i < s.end:
            return j
    return -1


# ── olay (yüklem) çıkarımı ───────────────────────────────────────────────────
EVENT_DEPS = {"ROOT", "conj", "advcl", "ccomp", "xcomp", "relcl", "pcomp", "acl", "parataxis"}


def _phrase(tok, max_tokens=8):
    sub = [t for t in tok.subtree]
    if len(sub) <= max_tokens:
        return tokens_span(sub)
    for chunk in tok.doc.noun_chunks:
        if chunk.root == tok:
            return tokens_span(list(chunk))
    left = [t for t in tok.lefts if t.dep_ in ("det", "amod", "compound", "poss", "nummod")]
    return tokens_span(left + [tok])


def _children(v, deps):
    return [c for c in v.children if c.dep_ in deps]


def _subject(v):
    s = _children(v, ("nsubj", "nsubjpass", "csubj", "expl"))
    if s:
        return s[0]
    cur = v
    # conj/xcomp özneyi baş fiilden devralır ("He ran and fell", "He wanted to win")
    while (cur.dep_ in ("conj", "xcomp") or (cur.dep_ == "advcl" and any(
            c.dep_ == "aux" and c.lower_ == "to" for c in cur.children))) and cur.head.i != cur.i:
        cur = cur.head
        s = _children(cur, ("nsubj", "nsubjpass"))
        if s:
            return s[0]
    return None


def _objects(v):
    objs = _children(v, ("dobj", "attr", "oprd", "dative", "acomp"))
    for p in _children(v, ("prep", "agent")):
        objs += [c for c in p.children if c.dep_ == "pobj"]
    return objs


def _is_negated(v):
    if any(c.dep_ == "neg" for c in v.children):
        return True
    for c in v.children:
        if c.lower_ in ("never", "nobody", "nothing", "no", "none") and c.dep_ in (
                "advmod", "nsubj", "dobj", "det", "nsubjpass"):
            return True
        if c.dep_ in ("dobj", "nsubj") and any(g.lower_ == "no" and g.dep_ == "det" for g in c.children):
            return True
    return False


def _neg_count(v):
    n = sum(1 for c in v.children if c.dep_ == "neg" or c.lower_ in ("never", "nothing", "nobody", "none"))
    n += sum(1 for c in v.children if c.dep_ in ("dobj", "nsubj") for g in c.children
             if g.lower_ == "no" and g.dep_ == "det")
    return n


def _modality(v):
    """'real' | 'modal' | 'conditional' | 'unrealized_goal' — gerçekleşmemiş olaylar gerçekleşmiş gösterilmez."""
    cur = v
    hops = 0
    while True:
        if any(c.dep_ == "mark" and c.lower_ in CONDITION_MARKS for c in cur.children):
            return "conditional"
        if cur.dep_ == "xcomp" and cur.head.lemma_.lower() in (GOAL_VERBS | EXPECT_VERBS) and cur.head.i != cur.i:
            return "unrealized_goal"
        if cur.dep_ == "advcl" and any(c.dep_ == "aux" and c.lower_ == "to" for c in cur.children) and not (
                any(c.lower_ == "only" for c in cur.children) or (cur.i >= 2 and cur.doc[cur.i - 2].lower_ == "only")):
            return "unrealized_goal"                       # amaç yan cümlesi: "worked hard to win" ('only to' hariç)
        if cur.dep_ == "ccomp" and cur.head.lemma_.lower() in EXPECT_VERBS:
            return "unrealized_goal"
        if cur.dep_ == "ccomp" and cur.head.lemma_.lower() in REPORT_VERBS:
            return "reported"
        if cur.dep_ in ("ROOT",) or cur.head.i == cur.i or hops > 4:
            break
        if cur.dep_ in ("conj",):
            cur = cur.head
            hops += 1
            continue
        break
    if any(c.dep_ == "aux" and c.lower_ in MODALS for c in v.children):
        return "modal"
    return "real"


def _past_perfect(v):
    aux = [c for c in v.children if c.dep_ in ("aux", "auxpass")]
    return v.tag_ == "VBN" and any(a.lower_ in ("had", "'d") for a in aux)


def _quoted_ranges(text):
    rng = []
    for m in re.finditer(r'["“]([^"”]{1,600})["”]', text):
        rng.append((m.start(), m.end()))
    return rng


def _in_ranges(pos, ranges):
    return any(a <= pos < b for a, b in ranges)


def _is_event_head(t):
    if t.pos_ == "VERB" and t.dep_ in EVENT_DEPS:
        return True
    if t.pos_ == "AUX" and t.dep_ in ("ROOT", "conj", "ccomp", "advcl") and t.lemma_ == "be" and \
            any(c.dep_ in ("acomp", "attr") for c in t.children):
        return True                                       # "He was rich." → durum yüklemi
    return False


def extract_events(doc):
    text = doc.text
    quotes = _quoted_ranges(text)
    events = []
    for t in doc:
        if not _is_event_head(t):
            continue
        subj = _subject(t)
        objs = _objects(t)
        prts = _children(t, ("prt",))
        toks = [t] + prts + [c for c in t.children if c.dep_ in ("aux", "auxpass", "neg")]
        span = tokens_span(toks)
        clause = tokens_span(list(t.subtree), 40)
        events.append({
            "i": t.i, "lemma": t.lemma_.lower(), "text": t.text, "pos": t.pos_, "dep": t.dep_,
            "sent": sent_no(doc, t), "verb_span": span,
            "subject": None if subj is None else {"i": subj.i, "lemma": subj.lemma_.lower(), "text": subj.text,
                                                  "pos": subj.pos_, "ent": subj.ent_type_,
                                                  "phrase": _phrase(subj)},
            "objects": [{"i": o.i, "lemma": o.lemma_.lower(), "text": o.text, "pos": o.pos_, "ent": o.ent_type_,
                         "dep": o.dep_, "prep": o.head.lower_ if o.dep_ == "pobj" else None,
                         "phrase": _phrase(o)} for o in objs],
            "negated": _is_negated(t), "neg_count": _neg_count(t), "modality": _modality(t),
            "past_perfect": _past_perfect(t), "in_quote": _in_ranges(t.idx, quotes),
            "clause": clause,
        })
    return events


def core_clause(doc, ev, max_tokens=16):
    """Bir olayın kısa, metinden alınmış yan cümlesi: özne + yardımcı/olumsuzluk + fiil + parçacık + nesne(ler)."""
    v = doc[ev["i"]]
    toks = []
    # özne: doğrudan çocuk; yalnız bağlı fiilde (conj) baş fiilden devralınır. xcomp/amaç yan cümlesine
    # özne eklenmez ("to climb the hill", "Tom to climb …" değil).
    subj = (_children(v, ("nsubj", "nsubjpass", "csubj", "expl")) or [None])[0]
    if subj is None and v.dep_ == "conj" and v.head.pos_ in ("VERB", "AUX"):
        # yalnız tek adım: bağlandığı fiilin KENDİ öznesi (xcomp/amaç zinciri üzerinden devralma yok)
        subj = (_children(v.head, ("nsubj", "nsubjpass")) or [None])[0]
    if subj is not None:            # bağlı (conj) fiilde özne baş fiilden devralınır: "He found nothing and [He] was poor"
        toks += [x for x in subj.subtree] if len(list(subj.subtree)) <= 6 else [subj]
    toks += [c for c in v.children if c.dep_ in ("aux", "auxpass", "neg") or
             (c.lower_ in ("never", "not") and c.dep_ == "advmod")]
    toks.append(v)
    toks += _children(v, ("prt",))
    for o in _children(v, ("dobj", "attr", "acomp", "oprd", "dative")):
        sub = list(o.subtree)
        toks += sub if len(sub) <= 7 else [x for x in o.lefts if x.dep_ in ("det", "poss", "amod", "nummod")] + [o]
    for p in _children(v, ("prep",)):
        pobj = [c for c in p.children if c.dep_ == "pobj"]
        if pobj and len(list(p.subtree)) <= 6:
            toks += list(p.subtree)
    xc = _children(v, ("xcomp",)) or [c for c in _children(v, ("ccomp",)) if v.lemma_.lower() in EXPECT_VERBS
                                       and len(list(c.subtree)) <= 8]
    if xc:
        x = xc[0]
        xs = _children(x, ("nsubj", "nsubjpass"))
        if xs and len(list(xs[0].subtree)) <= 4:
            toks += list(xs[0].subtree)
        toks += [c for c in x.children if c.dep_ in ("aux", "neg", "mark")] + [x] + _children(x, ("prt",))
        for o in _children(x, ("dobj", "attr", "acomp")):
            sub = list(o.subtree)
            toks += sub if len(sub) <= 6 else [o]
    return tokens_span(toks, max_tokens)


# ── kişiler (D17) ─────────────────────────────────────────────────────────────
def person_entities(doc):
    """spaCy PERSON varlıkları → tutarlı kimlik eşlemesi. Belirsiz kısa adlar eşlenmez (ambiguous listesine)."""
    mentions = []
    for e in doc.ents:
        if e.label_ != "PERSON":
            continue
        lead = []
        for tok in e:
            if tok.pos_ != "PROPN" or not tok.is_alpha:
                break
            lead.append(tok)
        if not lead:
            continue
        name = " ".join(tok.text for tok in lead)
        if not _WORD_RE.fullmatch(name.replace(" ", "x")) and not all(_WORD_RE.fullmatch(w) for w in name.split()):
            continue
        if not name or not name[0].isupper():
            continue
        mentions.append({"text": name, "start": e.start_char, "end": e.start_char + len(name)})
    fulls = []
    for m in mentions:
        if m["text"] not in fulls:
            fulls.append(m["text"])
    # kısa ad (tek kelime) birden fazla çok kelimeli ada uyuyorsa belirsiz
    canon, ambiguous = {}, set()
    multi = [f for f in fulls if " " in f]
    for f in fulls:
        if " " in f:
            canon[f] = f
            continue
        hosts = [g for g in multi if f in g.split()]
        if len(hosts) == 1:
            canon[f] = hosts[0]
        elif len(hosts) > 1:
            ambiguous.add(f)
        else:
            canon[f] = f
    ids, order = {}, []
    for f in fulls:
        c = canon.get(f)
        if c and c not in ids:
            ids[c] = f"PERSON_{len(ids) + 1}"
            order.append(c)
    return {"mentions": mentions, "canon": canon, "ids": ids, "ambiguous": sorted(ambiguous), "order": order}


# ── amaç / sonuç (D18) ────────────────────────────────────────────────────────
def _antonyms(lemma):
    try:
        from nltk.corpus import wordnet as wn
    except Exception:  # noqa: BLE001
        return set()
    out = set()
    for s in wn.synsets(lemma, pos="v")[:3]:
        for l in s.lemmas():
            for a in l.antonyms():
                out.add(a.name().lower())
    return out


def extract_goals(doc, events):
    goals = []
    by_i = {e["i"]: e for e in events}
    for t in doc:
        gv = t.lemma_.lower()
        target = None
        kind = None
        if t.pos_ in ("VERB", "AUX") and gv in GOAL_VERBS:
            xc = [c for c in t.children if c.dep_ == "xcomp" and c.pos_ in ("VERB", "AUX")]
            if gv == "set" and not any(c.dep_ == "prt" and c.lower_ == "out" for c in t.children):
                xc = []
            if gv in ("work", "hurry", "rush", "struggle") :
                xc = [c for c in xc if any(a.dep_ == "aux" and a.lower_ == "to" for a in c.children)]
            if gv == "mean" and not xc:
                continue
            if gv == "dream":
                pc = [c for p in t.children if p.dep_ == "prep" and p.lower_ == "of" for c in p.children
                      if c.dep_ == "pcomp"]
                xc = xc or pc
            if xc:
                target, kind = xc[0], ("attempt" if gv in ATTEMPT_VERBS else "goal_verb")
        only_to = any(c.lower_ == "only" for c in t.children) or (t.i >= 2 and doc[t.i - 2].lower_ == "only")
        if target is None and t.pos_ == "VERB" and t.dep_ == "advcl" and not only_to and \
                any(c.dep_ == "aux" and c.lower_ == "to" for c in t.children) and t.head.pos_ in ("VERB", "AUX"):
            # amaç yan cümlesi: "He saved money (in order) to buy a house"
            target, kind, t_head = t, "purpose", t.head
        if target is None:
            continue
        head = t if kind != "purpose" else t.head
        if kind != "purpose" and _is_negated(head):
            continue                                       # "didn't want to X": kaçınma, amaç değil
        subj = _subject(head)
        gspan = core_clause(doc, {"i": target.i}) if target.i in by_i else tokens_span([target] + _children(target, ("prt", "dobj")))
        goals.append({"goal_verb": head.lemma_.lower(), "goal_i": target.i, "goal_lemma": target.lemma_.lower(),
                      "kind": kind, "sent": sent_no(doc, target), "goal_span": gspan,
                      "trigger": {"text": head.text, "start": head.idx, "end": head.idx + len(head)},
                      "actor": None if subj is None else {"text": subj.text, "lemma": subj.lemma_.lower(),
                                                          "phrase": _phrase(subj)},
                      "negated_goal": _is_negated(head)})
    return goals


def goal_status(doc, goal, events):
    """Açık dilsel kanıt varsa ACHIEVED / NOT_ACHIEVED, yoksa UNKNOWN. Kanıt olayını ve türünü döndürür."""
    gl = goal["goal_lemma"]
    head_i = goal["trigger"]["start"]
    actor = (goal.get("actor") or {}).get("lemma")
    trig = doc.char_span(goal["trigger"]["start"], goal["trigger"]["end"])
    trig_tok = trig[0] if trig is not None and len(trig) else None
    # (1) aynı yan cümlede başarısızlık/başarı: "tried to X but failed", "managed to X", "could not X"
    if trig_tok is not None and trig_tok.lemma_.lower() in ("try", "attempt") and _is_negated(trig_tok):
        return "UNKNOWN", None, None
    ants = _antonyms(gl)
    later = [e for e in events if e["i"] > goal["goal_i"] and e["modality"] == "real" and not e["in_quote"]]
    for e in later:
        same_actor = actor is None or e["subject"] is None or e["subject"]["lemma"] == actor or \
            (e["subject"]["lemma"] in PERSON_PRONOUNS)
        x = [o for o in doc[e["i"]].children if o.dep_ == "xcomp"]
        xl = x[0].lemma_.lower() if x else None
        if e["lemma"] == "fail" and same_actor and (xl in (gl, None)):
            return "NOT_ACHIEVED", e, "failure_verb"
        if e["lemma"] in ("manage", "succeed") and same_actor and xl == gl and not e["negated"]:
            return "ACHIEVED", e, "success_verb"
        if e["lemma"] == gl and same_actor:
            if e["negated"]:
                return "NOT_ACHIEVED", e, "negated_goal_predicate"
            return "ACHIEVED", e, "goal_predicate_realized"
        if e["lemma"] in ("can", "could") or (xl == gl and e["negated"] and same_actor):
            return "NOT_ACHIEVED", e, "negated_ability"
        if e["lemma"] in ants and same_actor and not e["negated"]:
            return "NOT_ACHIEVED", e, "antonym_realized"
    # "could not reach": fiilin kendisi olumsuz + modal (gerçekleşmedi) — modalite 'modal' olduğundan ayrıca bak
    for e in events:
        if e["i"] > goal["goal_i"] and e["lemma"] == gl and e["negated"] and e["modality"] == "modal":
            return "NOT_ACHIEVED", e, "negated_ability"
    return "UNKNOWN", None, None


def explicit_outcome(doc, events, result_cues, after_i=-1):
    """Sonuç işaretiyle (finally, in the end, as a result, ended up …) başlayan / içeren gerçek olay."""
    for c in reversed(result_cues):
        if c["i"] <= after_i:
            continue
        sent = doc[c["i"]].sent
        cand = [e for e in events if sent.start <= e["i"] < sent.end and e["modality"] == "real"
                and e["i"] >= c["i"] - 0]
        if not cand:
            cand = [e for e in events if sent.start <= e["i"] < sent.end and e["modality"] == "real"]
        if cand:
            return cand[0], c
    return None, None


# ── zaman ilişkileri (D20) ────────────────────────────────────────────────────
SUB_TEMPORAL = {"after": "SUB_BEFORE_MAIN", "once": "SUB_BEFORE_MAIN", "since": None,
                "before": "MAIN_BEFORE_SUB", "until": "MAIN_BEFORE_SUB", "till": "MAIN_BEFORE_SUB",
                "while": "SIMULTANEOUS", "as": None, "when": None}
XSENT_FORWARD = {("later",), ("then",), ("afterwards",), ("afterward",), ("after", "that"), ("eventually",),
                 ("finally",), ("the", "next", "day"), ("soon",), ("at", "last"), ("in", "the", "end")}
XSENT_BACKWARD = {("earlier",), ("previously",), ("before", "that")}
XSENT_SIMUL = {("meanwhile",), ("at", "the", "same", "time")}


def _main_event(events, sent_idx):
    cand = [e for e in events if e["sent"] == sent_idx and e["dep"] == "ROOT"]
    if not cand:
        cand = [e for e in events if e["sent"] == sent_idx]
    return cand[0] if cand else None


def temporal_relations(doc, events):
    """Yalnız açık işaretli ilişkiler. Dönüş: [{'a': i, 'b': i, 'rel': 'BEFORE'|'SIMULTANEOUS', 'cue', 'kind'}]
    a BEFORE b = a olayı b'den önce gerçekleşti."""
    rels = []
    ev_i = {e["i"]: e for e in events}
    for e in events:
        v = doc[e["i"]]
        if e["dep"] != "advcl":
            continue
        marks = [c for c in v.children if c.dep_ in ("mark", "advmod") and c.lower_ in SUB_TEMPORAL]
        if not marks:
            # "as soon as": mark 'as' + advmod 'soon'
            if any(c.lower_ == "soon" for c in v.children) and any(c.lower_ == "as" for c in v.children):
                marks = [next(c for c in v.children if c.lower_ == "soon")]
                kind = "SUB_BEFORE_MAIN"
            else:
                continue
        else:
            kind = SUB_TEMPORAL[marks[0].lower_]
        main = v.head
        while main.i not in ev_i and main.head.i != main.i:
            main = main.head
        if main.i not in ev_i or kind is None:
            continue
        cue = marks[0]
        if kind == "SUB_BEFORE_MAIN":
            rels.append({"a": e["i"], "b": main.i, "rel": "BEFORE", "cue": cue.lower_, "kind": "subordinate"})
        elif kind == "MAIN_BEFORE_SUB":
            rels.append({"a": main.i, "b": e["i"], "rel": "BEFORE", "cue": cue.lower_, "kind": "subordinate"})
        else:
            rels.append({"a": main.i, "b": e["i"], "rel": "SIMULTANEOUS", "cue": cue.lower_, "kind": "subordinate"})
    # "after/before + gerund/NP" edat yapısı: "After eating, he slept" → pcomp
    for t in doc:
        if t.lower_ in ("after", "before") and t.dep_ == "prep":
            pc = [c for c in t.children if c.dep_ == "pcomp" and c.i in ev_i]
            main = t.head
            if pc and main.i in ev_i:
                a, b = (pc[0].i, main.i) if t.lower_ == "after" else (main.i, pc[0].i)
                rels.append({"a": a, "b": b, "rel": "BEFORE", "cue": t.lower_, "kind": "prepositional"})
    # cümleler arası işaretler (cümle başı zarf)
    sents = list(doc.sents)
    for j, s in enumerate(sents):
        if j == 0:
            continue
        lows = [t.lower_ for t in s][:4]
        cur = _main_event(events, j)
        prev = _main_event(events, j - 1)
        if cur is None or prev is None:
            continue
        for cues, rel in ((XSENT_FORWARD, "FWD"), (XSENT_BACKWARD, "BWD"), (XSENT_SIMUL, "SIM")):
            hit = next((c for c in cues if tuple(lows[:len(c)]) == c or
                        (len(lows) > len(c) and lows[0] in (",", "and", "but") and tuple(lows[1:1 + len(c)]) == c)),
                       None)
            if hit:
                if rel == "FWD":
                    rels.append({"a": prev["i"], "b": cur["i"], "rel": "BEFORE", "cue": " ".join(hit), "kind": "cross_sentence"})
                elif rel == "BWD":
                    rels.append({"a": cur["i"], "b": prev["i"], "rel": "BEFORE", "cue": " ".join(hit), "kind": "cross_sentence"})
                else:
                    rels.append({"a": prev["i"], "b": cur["i"], "rel": "SIMULTANEOUS", "cue": " ".join(hit), "kind": "cross_sentence"})
                break
        else:
            # geçmiş-mükemmel: önceki cümlenin basit geçmiş ana olayından ÖNCE (Reichenbach)
            if cur["past_perfect"] and not prev["past_perfect"] and doc[prev["i"]].tag_ == "VBD":
                rels.append({"a": cur["i"], "b": prev["i"], "rel": "BEFORE", "cue": "had + past participle",
                             "kind": "past_perfect"})
    # tekilleştir
    seen, out = set(), []
    for r in rels:
        k = (r["a"], r["b"], r["rel"])
        if k not in seen and r["a"] != r["b"]:
            seen.add(k)
            out.append(r)
    return out


def temporal_graph(rels):
    """BEFORE kenarlarından kısmi sıra. SIMULTANEOUS düğümleri birleştirilmez (yalnız raporlanır).
    Döngü (çelişki) varsa döngüdeki kenarlar 'conflicts' olarak ayrılır ve sıralamaya girmez."""
    edges = [(r["a"], r["b"]) for r in rels if r["rel"] == "BEFORE"]
    nodes = sorted({x for e in edges for x in e})
    adj = {n: set() for n in nodes}
    for a, b in edges:
        adj[a].add(b)

    def reach(src, dst):
        stack, seen = [src], set()
        while stack:
            x = stack.pop()
            if x == dst:
                return True
            if x in seen:
                continue
            seen.add(x)
            stack.extend(adj.get(x, ()))
        return False
    conflicts = [(a, b) for a, b in edges if reach(b, a)]
    good = [(a, b) for a, b in edges if (a, b) not in conflicts]
    adj2 = {n: set() for n in nodes}
    indeg = {n: 0 for n in nodes}
    for a, b in good:
        if b not in adj2[a]:
            adj2[a].add(b)
            indeg[b] += 1
    order, ready = [], sorted([n for n in nodes if indeg[n] == 0])
    while ready:
        n = ready.pop(0)
        order.append(n)
        for m in sorted(adj2[n]):
            indeg[m] -= 1
            if indeg[m] == 0:
                ready.append(m)
                ready.sort()
    inversions = [(a, b) for a, b in good if a > b]     # olay sırası anlatım sırasının tersi
    return {"edges": good, "conflicts": conflicts, "order": order, "inversions": inversions}


# ── durum geçişleri (D21) ─────────────────────────────────────────────────────
def copular_states(doc):
    """'X was/became/grew rich' → (varlık lemması, sıfat, cümle, aralık). Yalnız metindeki sıfatlar."""
    out = []
    for t in doc:
        if t.lemma_.lower() in COPULAS and t.pos_ in ("AUX", "VERB"):
            for c in t.children:
                if c.dep_ in ("acomp", "attr") and c.pos_ == "ADJ":
                    subj = _subject(t)
                    if subj is None:
                        continue
                    out.append({"entity": subj.lemma_.lower(), "entity_text": subj.text, "state": c.text.lower(),
                                "negated": _is_negated(t), "sent": sent_no(doc, t), "i": t.i,
                                "verb": t.lemma_.lower(),
                                "span": tokens_span([subj, t] + [x for x in t.children if x.dep_ in ("neg", "aux")]
                                                    + list(c.subtree))})
    return out


def possession_states(doc):
    """'X had a goose' → başlangıç sahiplik durumu (nesne lemması)."""
    out = []
    for t in doc:
        if t.lemma_.lower() in ("have", "own", "possess") and t.pos_ in ("VERB", "AUX") and \
                not any(c.dep_ == "aux" for c in t.children if c.lower_ == "to"):
            objs = _children(t, ("dobj",))
            subj = _subject(t)
            if objs and subj is not None and not any(x.dep_ == "xcomp" for x in t.children):
                out.append({"entity": subj.lemma_.lower(), "object": objs[0].lemma_.lower(), "sent": sent_no(doc, t),
                            "i": t.i, "negated": _is_negated(t),
                            "span": tokens_span([subj, t] + list(objs[0].subtree)[:6])})
    return out


def state_transitions(doc, events):
    trans = []
    poss = possession_states(doc)
    cops = copular_states(doc)
    for e in events:
        lex = STATE_LEXICON.get(e["lemma"])
        if not lex or e["negated"] or e["modality"] != "real" or e["in_quote"]:
            continue
        dim, kind = lex
        obj_side = kind.endswith("_OBJ") or (dim == "TRUST" and kind == "BROKEN")
        objs = [o for o in e["objects"] if o["dep"] in ("dobj", "dative")]
        if obj_side and not objs:
            continue
        ent = (objs[0] if obj_side else e["subject"])
        if ent is None:
            continue
        initial = None
        if dim == "POSSESSION" and kind in ("LOSS", "TRANSFER_OUT"):
            o = [x for x in e["objects"] if x["dep"] == "dobj"]
            if o:
                initial = next((p for p in poss if p["object"] == o[0]["lemma"] and p["i"] < e["i"]
                                and not p["negated"]), None)
        if dim == "PHYSICAL_CONDITION" and obj_side:
            initial = None
        trans.append({"entity": ent["phrase"]["text"] if ent.get("phrase") else ent["text"],
                      "entity_lemma": ent["lemma"], "dimension": dim, "transition": kind.replace("_OBJ", ""),
                      "action": core_clause(doc, e), "sent": e["sent"], "i": e["i"],
                      "initial": None if initial is None else {"text": initial["span"]["text"],
                                                               "start": initial["span"]["start"],
                                                               "end": initial["span"]["end"],
                                                               "sent": initial["sent"]},
                      "final": None, "source": "lexicon"})
    # sıfat durumları: aynı varlığın önceki ve sonraki farklı (olumsuzlanmamış) sıfatları
    by_ent = {}
    for c in cops:
        if not c["negated"]:
            by_ent.setdefault(c["entity"], []).append(c)
    for ent, lst in by_ent.items():
        if ent in ("it", "this", "that", "there"):
            continue
        lst = sorted(lst, key=lambda x: x["i"])
        if len(lst) >= 2 and lst[0]["state"] != lst[-1]["state"] and lst[-1]["i"] > lst[0]["i"]:
            trans.append({"entity": lst[0]["entity_text"], "entity_lemma": ent, "dimension": "CONDITION",
                          "transition": f"{lst[0]['state'].upper()}→{lst[-1]['state'].upper()}",
                          "action": None, "sent": lst[-1]["sent"], "i": lst[-1]["i"],
                          "initial": {"text": lst[0]["span"]["text"], "start": lst[0]["span"]["start"],
                                      "end": lst[0]["span"]["end"], "sent": lst[0]["sent"]},
                          "final": {"text": lst[-1]["span"]["text"], "start": lst[-1]["span"]["start"],
                                    "end": lst[-1]["span"]["end"], "sent": lst[-1]["sent"]},
                          "source": "copular"})
    return sorted(trans, key=lambda x: x["i"])


# ── ilişkiler (D22) ───────────────────────────────────────────────────────────
def _noun_base(text):
    """WordNet morphy ile ad taban biçimi (spaCy küçük modelinin 'cookies'→'cooky' hatasını önler)."""
    try:
        from nltk.corpus import wordnet as wn
        return wn.morphy(text.lower(), "n")
    except Exception:  # noqa: BLE001
        return None


def _wn_type(lemma, pos, text=None):
    if pos == "PRON":
        return None
    try:
        from nltk.corpus import wordnet as wn
        # WordNet'in kendi biçimbilimi (morphy) spaCy lemmasından önce: "cookies" → cookie (spaCy: "cooky")
        base = wn.morphy(text.lower(), "n") if text else None
        ss = wn.synsets(base or lemma, pos="n")
    except Exception:  # noqa: BLE001
        ss = []
    if not ss:
        return "ENTITY"
    lex = ss[0].lexname()
    return {"noun.person": "PERSON", "noun.animal": "ANIMAL", "noun.food": "RESOURCE",
            "noun.possession": "RESOURCE", "noun.artifact": "OBJECT", "noun.plant": "OBJECT",
            "noun.group": "GROUP", "noun.location": "PLACE", "noun.body": "OBJECT"}.get(lex, "ENTITY")


def relations(doc, events, persons):
    """PRED(arg1, arg2[, arg3]). Argüman kimlikleri tutarlı: aynı kişi (D17 eşlemesi) / aynı ad lemması → aynı kimlik.
    Çözümlenmemiş zamirler kimliksiz, olduğu gibi yazılır (eşleme uydurulmaz)."""
    ids, counters = {}, {}
    pid = persons["ids"]
    canon = persons["canon"]

    def arg_id(a):
        if a is None:
            return None
        txt = a["text"]
        if a["pos"] == "PRON":
            return "I" if txt.lower() == "i" else txt.lower()
        if a["pos"] == "PROPN" and (txt in canon or a.get("ent") == "PERSON"):
            c = canon.get(txt) or next((k for k in pid if txt in k.split()), None)
            if c and c in pid:
                return pid[c]
        key = _noun_base(txt) or a["lemma"]
        if key not in ids:
            typ = "PERSON" if a.get("ent") == "PERSON" else _wn_type(a["lemma"], a["pos"], txt) or "ENTITY"
            counters[typ] = counters.get(typ, 0) + 1
            ids[key] = f"{typ}_{counters[typ]}"
        return ids[key]

    out = []
    for e in events:
        rel = VERB2REL.get(e["lemma"])
        if rel is None:
            continue
        v = doc[e["i"]]
        if any(c.dep_ == "prt" for c in v.children):
            continue                                       # find out / give up / take off: ayrı anlam
        if any(c.dep_ == "dobj" and c.lemma_.lower() in LIGHT_OBJECTS for c in v.children):
            continue
        dobj = [o for o in e["objects"] if o["dep"] in ("dobj",)]
        dat = [o for o in e["objects"] if o["dep"] == "dative" or (o["dep"] == "pobj" and o["prep"] in ("to", "for"))]
        neg_obj = {o.i for o in v.children if o.dep_ == "dobj" and (o.lower_ in ("nothing", "none") or any(
            g.lower_ == "no" and g.dep_ == "det" for g in o.children))}
        dobj = [o for o in dobj if o["i"] not in neg_obj
                and o["text"].lower() not in ("what", "which", "whatever", "that", "this", "it")]
        if e["lemma"] in REL_NEED_OBJECT and not dobj:
            continue
        if any(o["text"].lower() in REFLEXIVES for o in dobj):
            continue                                       # "lose himself": dönüşlü deyim, ilişki değil
        subj = e["subject"]
        if subj is not None and subj["text"].lower() in REFLEXIVES:
            continue
        if subj is not None and subj["lemma"] in ("that", "which", "who") and v.dep_ == "relcl":
            h = v.head                                     # ilgi zamiri → nitelediği ad
            subj = {"i": h.i, "lemma": h.lemma_.lower(), "text": h.text, "pos": h.pos_, "ent": h.ent_type_}
        if subj is None or subj["lemma"] in ("what", "which", "that", "it", "this"):
            continue                                       # öznesi belirsiz ilişki yazılmaz
        if e["lemma"] in EAT_LIKE:
            tgt = dobj[0] if dobj else None
            if tgt is None or not (tgt["pos"] == "PRON" or _wn_type(tgt["lemma"], tgt["pos"]) in ("ANIMAL", "PERSON")
                                   or tgt.get("ent") == "PERSON"):
                continue                                   # "eat vegetables" zarar değil; "the wolf ate the lamb" zarar
        args = [arg_id(subj)]
        if rel in ("GIVE",):
            # give X to Y / give Y X: dative alıcı, dobj nesne
            args += [arg_id(dat[0]) if dat else None, arg_id(dobj[0]) if dobj else None]
        elif rel in ("ATTEMPT", "SUCCEED", "FAIL", "REFUSE", "PREVENT"):
            xc = _children(v, ("xcomp",))
            if xc:
                inner = core_clause(doc, {"i": xc[0].i}, 8)
                args.append(f'"{inner["text"]}"' if inner else None)
            elif dobj:
                args.append(arg_id(dobj[0]))
        else:
            if dobj:
                args.append(arg_id(dobj[0]))
            elif e["objects"] and e["objects"][0]["dep"] == "pobj":
                args.append(arg_id(e["objects"][0]))
        args = [a for a in args if a is not None]
        if len(args) < 1:
            continue
        out.append({"predicate": rel, "args": args, "negated": e["negated"], "modality": e["modality"],
                    "verb": e["lemma"], "sent": e["sent"], "i": e["i"],
                    "source": core_clause(doc, e) or e["verb_span"]})
    return out, ids


# ── kırılma noktası (D19) ─────────────────────────────────────────────────────
PIVOT_WEIGHTS = {"contrast_marker": 2.0, "adversative_clause": 1.0, "position": 1.0, "resultative": 1.0,
                 "negation_change": 1.0, "goal_outcome_mismatch": 2.0, "state_change": 1.0,
                 "temporal_transition": 0.5}
STRONG_PIVOT = {"contrast_marker", "adversative_clause", "goal_outcome_mismatch", "negation_change"}


def pivot_candidates(doc, A, weights=None):
    w = dict(PIVOT_WEIGHTS)
    w.update(weights or {})
    sents = [s for s in doc.sents if s.text.strip()]
    n = len(sents)
    if n < 2:
        return []
    events = A["events"]
    contrast = A["cues"]["contrast"]
    result = A["cues"]["result"]
    ptemp = find_cues(doc, PIVOT_TEMPORAL)
    mismatch_sents = {g["evidence"]["sent"] for g in A["goals"] if g["status"] == "NOT_ACHIEVED" and g.get("evidence")}
    state_sents = {t["sent"] for t in A["transitions"]}
    cands = []
    for j, s in enumerate(sents):
        comps = {}
        cs = [c for c in contrast if s.start <= c["i"] < s.end and c["cue"] not in ADVERSATIVE_MARKS]
        adv = [c for c in contrast if s.start <= c["i"] < s.end and c["cue"] in ADVERSATIVE_MARKS]
        if cs:
            comps["contrast_marker"] = w["contrast_marker"]
        if adv:
            comps["adversative_clause"] = w["adversative_clause"]
        comps["position"] = round(w["position"] * j / (n - 1), 3)
        if any(s.start <= c["i"] < s.end for c in result) or any(
                e["sent"] == j and e["lemma"] in (SUCCESS_VERBS | FAILURE_VERBS) and e["modality"] == "real"
                for e in events):
            comps["resultative"] = w["resultative"]
        cur = _main_event(events, j)
        prev = _main_event(events, j - 1) if j > 0 else None
        if cur and prev and cur["negated"] != prev["negated"] and cur["modality"] == prev["modality"] == "real":
            comps["negation_change"] = w["negation_change"]
        if j in mismatch_sents:
            comps["goal_outcome_mismatch"] = w["goal_outcome_mismatch"]
        if j in state_sents:
            comps["state_change"] = w["state_change"]
        if any(s.start <= c["i"] < s.end for c in ptemp):
            comps["temporal_transition"] = w["temporal_transition"]
        anchor = (cs or adv or [None])[0]
        cands.append({"sent": j, "n_sents": n, "score": round(sum(comps.values()), 3), "components": comps,
                      "anchor": anchor})
    return cands


def select_pivot(doc, A, cfg):
    cands = pivot_candidates(doc, A, cfg.get("weights"))
    if not cands:
        return None, cands
    strong = [c for c in cands if STRONG_PIVOT & set(c["components"])]
    if not strong:
        return None, cands                       # son cümle tek başına kırılma noktası sayılmaz
    best = max(strong, key=lambda c: (c["score"], c["sent"]))
    if best["score"] < cfg.get("min_score", 2.5):
        return None, cands
    sents = [s for s in doc.sents if s.text.strip()]
    s = sents[best["sent"]]
    anchor = best["anchor"]
    if anchor is not None and anchor["i"] > s.start + 1:
        # cümle içi karşıtlık: öncesi önceki olay, sonrası dönüm noktası
        prior = tokens_span([t for t in s if t.i < anchor["i"]], cfg.get("max_span_tokens", 30))
        turn = tokens_span([t for t in s if t.i >= anchor["i"]], cfg.get("max_span_tokens", 30))
    else:
        prior = tokens_span(list(sents[best["sent"] - 1]), cfg.get("max_span_tokens", 30)) if best["sent"] > 0 else None
        turn = tokens_span(list(s), cfg.get("max_span_tokens", 30))
    after = tokens_span(list(sents[best["sent"] + 1]), cfg.get("max_span_tokens", 30)) \
        if best["sent"] + 1 < len(sents) else None
    return {"sent": best["sent"], "n_sents": best["n_sents"], "score": best["score"],
            "components": best["components"], "prior": prior, "turn": turn, "after": after,
            "anchor": anchor["cue"] if anchor else None}, cands


# ── beklenti / sonuç (D23) ────────────────────────────────────────────────────
def expectations(doc, events, goals):
    """Açık beklenti: expect/think/believe/sure + yan cümle; ya da açık amaç/girişim (D18 ile ortak)."""
    out = []
    for t in doc:
        lem = t.lemma_.lower()
        target = None
        if t.pos_ in ("VERB", "AUX") and lem in ("expect", "think", "believe", "assume", "suppose", "predict",
                                                   "anticipate", "imagine", "promise"):
            xc = [c for c in t.children if c.dep_ in ("xcomp", "ccomp") and c.pos_ in ("VERB", "AUX")]
            if xc:
                target = xc[0]
        if lem in ("sure", "certain", "confident") and t.pos_ == "ADJ":
            xc = [c for c in t.children if c.dep_ in ("xcomp", "ccomp") and c.pos_ in ("VERB", "AUX")]
            if xc:
                target = xc[0]
        if target is None:
            continue
        # beklenen yüklem: 'would win' → win; 'it would be easy' → be+easy
        acomp = [c for c in target.children if c.dep_ in ("acomp", "attr") and c.pos_ == "ADJ"]
        out.append({"kind": "expectation", "trigger": lem, "lemma": target.lemma_.lower(),
                    "adj": acomp[0].lemma_.lower() if acomp else None, "i": target.i,
                    "sent": sent_no(doc, target), "negated": _is_negated(target),
                    "span": core_clause(doc, {"i": target.i}, 12)})
    for g in goals:
        out.append({"kind": "attempt" if g["kind"] == "attempt" else "intention", "trigger": g["goal_verb"],
                    "lemma": g["goal_lemma"], "adj": None, "i": g["goal_i"], "sent": g["sent"],
                    "negated": g["negated_goal"], "span": g["goal_span"], "goal": g})
    return sorted(out, key=lambda x: x["i"])


def _adj_antonyms(adj):
    try:
        from nltk.corpus import wordnet as wn
    except Exception:  # noqa: BLE001
        return set()
    out = set()
    for s in wn.synsets(adj, pos="a")[:3]:
        for l in s.lemmas():
            for a in l.antonyms():
                out.add(a.name().lower())
    return out


def counter_expectations(doc, A):
    found = []
    events = A["events"]
    contrast_sents = {c["sent"] for c in A["cues"]["contrast"]}
    for x in A["expectations"]:
        if x["negated"]:
            continue
        if x["kind"] in ("intention", "attempt"):
            g = x["goal"]
            if g["status"] == "NOT_ACHIEVED" and g.get("evidence"):
                found.append({"expected": x, "actual": g["evidence"]["span"], "actual_sent": g["evidence"]["sent"],
                              "evidence": g["evidence_kind"], "contrast": g["evidence"]["sent"] in contrast_sents})
            continue
        ants = _antonyms(x["lemma"]) | (_adj_antonyms(x["adj"]) if x["adj"] else set())
        for e in events:
            if e["i"] <= x["i"] or e["modality"] != "real" or e["in_quote"]:
                continue
            kind = None
            if e["lemma"] == x["lemma"] and e["negated"] and not x["adj"]:
                kind = "negated_expected_predicate"
            elif e["lemma"] in ants:
                kind = "antonym_predicate"
            elif x["adj"] and any(c.dep_ in ("acomp", "attr") and c.lemma_.lower() in ants for c in doc[e["i"]].children):
                kind = "antonym_state"
            elif x["adj"] and e["lemma"] == "be" and e["negated"] and any(
                    c.lemma_.lower() == x["adj"] for c in doc[e["i"]].children):
                kind = "negated_expected_state"
            if kind:
                found.append({"expected": x, "actual": core_clause(doc, e), "actual_sent": e["sent"],
                              "evidence": kind, "contrast": e["sent"] in contrast_sents})
                break
    return found


# ── ana analiz ────────────────────────────────────────────────────────────────
@functools.lru_cache(maxsize=4096)
def analyze(text: str) -> dict:
    """Metnin tek seferlik analizi (önbellekli). Değiştirilmemesi için çağıranlar kopyalamadan yalnız okur."""
    doc = parse(text)
    events = extract_events(doc)
    cues = {"temporal": find_cues(doc, TEMPORAL_MARKERS), "contrast": find_cues(doc, CONTRAST_MARKERS,
                                                                                  {("yet",)}),
            "causal": find_cues(doc, CAUSAL_MARKERS), "result": find_cues(doc, RESULT_MARKERS)}
    goals = extract_goals(doc, events)
    for g in goals:
        st, ev, kind = goal_status(doc, g, events)
        g["status"] = st
        g["evidence_kind"] = kind
        g["evidence"] = None if ev is None else {"i": ev["i"], "sent": ev["sent"], "span": core_clause(doc, ev)}
    persons = person_entities(doc)
    trans = state_transitions(doc, events)
    rels = temporal_relations(doc, events)
    graph = temporal_graph(rels)
    A = {"doc": doc, "events": events, "cues": cues, "goals": goals, "persons": persons, "transitions": trans,
         "temporal": rels, "tgraph": graph, "negations": negations(doc)}
    A["relations"], A["arg_ids"] = relations(doc, events, persons)
    A["expectations"] = expectations(doc, events, goals)
    A["counter"] = counter_expectations(doc, A)
    return A


def features(text: str) -> dict:
    """G0.3 ve D25 öznitelikleri — yalnız metinden. Yoğunluklar 100 token başına."""
    A = analyze(text)
    doc = A["doc"]
    toks = [t for t in doc if not t.is_space]
    words = [t for t in toks if t.is_alpha]
    n = max(len(toks), 1)
    sents = [s for s in doc.sents if s.text.strip()]

    def depth(t):
        d = 0
        while t.head.i != t.i:
            t = t.head
            d += 1
        return d
    depths = [max((depth(t) for t in s), default=0) for s in sents]
    # MATTR (pencere 50) — metin uzunluğundan görece bağımsız sözcük çeşitliliği
    lw = [t.lower_ for t in words]
    if len(lw) >= 50:
        mattr = sum(len(set(lw[i:i + 50])) / 50 for i in range(len(lw) - 49)) / (len(lw) - 49)
    else:
        mattr = len(set(lw)) / max(len(lw), 1)
    goals = A["goals"]
    outcome_ind = len(A["cues"]["result"]) + sum(1 for e in A["events"] if e["lemma"] in (SUCCESS_VERBS | FAILURE_VERBS)
                                                  and e["modality"] == "real")
    f = {
        "sentence_count": len(sents),
        "token_count": len(toks),
        "entity_count": len(doc.ents),
        "person_count": len(A["persons"]["ids"]),
        "verb_count": sum(1 for t in toks if t.pos_ == "VERB"),
        "event_count": len(A["events"]),
        "temporal_marker_count": len(A["cues"]["temporal"]),
        "negation_count": len(A["negations"]),
        "contrast_marker_count": len(A["cues"]["contrast"]),
        "causal_marker_count": len(A["cues"]["causal"]),
        "pronoun_density": round(100 * sum(1 for t in toks if t.pos_ == "PRON") / n, 3),
        "lexical_diversity_mattr": round(mattr, 4),
        "dependency_depth_mean": round(sum(depths) / max(len(depths), 1), 3),
        "dependency_depth_max": max(depths, default=0),
        "goal_indicator_count": len(goals),
        "outcome_indicator_count": outcome_ind,
        # D25 yönlendirme için ek (yalnız metin)
        "entity_density": round(100 * len(doc.ents) / n, 3),
        "temporal_marker_density": round(100 * len(A["cues"]["temporal"]) / n, 3),
        "temporal_inversions": len(A["tgraph"]["inversions"]),
        "temporal_relations": len(A["tgraph"]["edges"]),
        "goals_with_status": sum(1 for g in goals if g["status"] != "UNKNOWN"),
        "state_transitions": len(A["transitions"]),
        "state_transitions_both": sum(1 for t in A["transitions"] if t["initial"] is not None),
        "predicate_count": len(A["events"]),
        "relation_count": len(A["relations"]),
        "relation_density": round(100 * len(A["relations"]) / n, 3),
        "counter_expectations": len(A["counter"]),
    }
    return f


def has_proper_nouns(text: str) -> bool:
    return bool(person_entities(parse(text))["ids"])
