"""
D07-rb — Kural tabanlı anlamsal rol çıkarımı (spaCy dependency → semantic roles).

NOT: Bu GERÇEK bir SRL modeli değildir. Yerel, AllenNLP gerektirmeyen ve
Python 3.11/spaCy 3.8 ile çalışan bir PropBank SRL modeli bulunamadı
(bkz. docs/NLP_METHODS.md). Bu nedenle yöntem kimliği 'D07-rb' olarak
raporlanır ve tezde "rule-based role extraction" olarak adlandırılır.

Eşleme (yalnızca metinde bulunan argümanlar; amaç/sonuç uydurulmaz):
  Agent      nsubj (etken) | 'by' + pobj (edilgen, agent bağımlılığı)
  Patient    dobj (alıcı yoksa) | nsubjpass
  Theme      dobj (dative alıcı varsa)
  Recipient  dative
  Purpose    advcl (in order to / so that / mastar 'to')
  Time       DATE/TIME varlığı (npadvmod / prep+pobj) | zaman zarfları
  Location   GPE/LOC/FAC varlığı (prep+pobj) | here/there/home
  Negation   neg / never
"""
from .base import PromptEnrichmentMethod, compact_phrase, negations, sent_index, token_ref

TIME_ADVS = {"yesterday", "today", "tomorrow", "tonight", "now", "then", "later", "soon",
             "once", "afterwards", "earlier", "recently", "already", "finally", "always", "never"}
LOC_ADVS = {"here", "there", "home", "abroad", "away", "outside", "inside", "upstairs", "downstairs"}
TIME_PREPS = {"at", "on", "in", "during", "after", "before", "until", "since", "by", "within"}
LOC_PREPS = {"in", "at", "on", "near", "under", "into", "from", "to", "across", "through", "over",
             "behind", "beside", "inside", "outside", "toward", "towards", "around"}
NON_AGENTIVE = {"be", "seem", "appear", "prove", "turn", "become", "remain", "stay", "fall", "happen",
                "occur", "exist", "pass", "die", "grow", "feel", "look", "sound", "get", "come", "go"}
CORE = ("Agent", "Patient", "Theme", "Recipient")


def _purpose_clause(verb):
    for ch in verb.children:
        if ch.dep_ != "advcl":
            continue
        kids = {c.lower_ for c in ch.children}
        lefts = [t.lower_ for t in ch.doc[max(ch.left_edge.i - 2, 0): ch.left_edge.i + 2]]
        if ("to" in kids and ch.tag_ == "VB") or "order" in lefts or ("so" in lefts and "that" in lefts):
            return ch
    for ch in verb.children:  # "went to buy" → xcomp + to (hareket fiilleriyle amaç)
        if ch.dep_ == "xcomp" and ch.tag_ == "VB" and any(c.lower_ == "to" for c in ch.children) \
                and verb.lemma_ in ("go", "come", "run", "return", "leave", "travel", "walk", "hurry"):
            return ch
    return None


def extract_frames(doc, max_arg_tokens: int = 8) -> list:
    frames = []
    neg_by_pred = {}
    for n in negations(doc):                 # no / nothing / without vb. de Negation rolüne eklenir
        neg_by_pred.setdefault(n["predicate"]["start"], n["cue"])
    for v in doc:
        if v.pos_ != "VERB" or v.dep_ in ("amod", "compound"):
            continue                                     # sıfat gibi kullanılan fiiller ("groundbreaking success")
        roles = {}
        kids = list(v.children)
        has_dative = any(c.dep_ == "dative" for c in kids)
        for c in kids:
            d = c.dep_
            if d == "nsubj" and "Agent" not in roles and "Theme" not in roles:
                # nesnesiz ve etken olmayan (kopula benzeri / oluş) fiillerde özne Theme'dir
                role = "Theme" if (v.lemma_ in NON_AGENTIVE and not any(
                    k.dep_ in ("dobj", "dative") for k in kids)) else "Agent"
                roles[role] = compact_phrase(c, max_arg_tokens)
            elif d == "nsubjpass" and "Patient" not in roles:
                roles["Patient"] = compact_phrase(c, max_arg_tokens)
            elif d == "agent":
                objs = [g for g in c.children if g.dep_ == "pobj"]
                if objs:
                    roles["Agent"] = compact_phrase(objs[0], max_arg_tokens)
            elif d == "dobj":
                roles["Theme" if has_dative else "Patient"] = compact_phrase(c, max_arg_tokens)
            elif d == "dative":
                obj = [g for g in c.children if g.dep_ == "pobj"]
                roles["Recipient"] = compact_phrase(obj[0] if obj else c, max_arg_tokens)
            elif d == "neg" or (c.lower_ == "never" and d == "advmod"):
                roles["Negation"] = token_ref(c)
            elif d == "npadvmod" and c.ent_type_ in ("DATE", "TIME") and "Time" not in roles:
                roles["Time"] = compact_phrase(c, max_arg_tokens)
            elif d == "advmod" and c.lower_ in TIME_ADVS and c.lower_ != "never" and "Time" not in roles:
                roles["Time"] = token_ref(c)
            elif d == "advmod" and c.lower_ in LOC_ADVS and "Location" not in roles:
                roles["Location"] = token_ref(c)
            elif d == "prep":
                objs = [g for g in c.children if g.dep_ == "pobj"]
                if not objs:
                    continue
                o = objs[0]
                ent = o.ent_type_
                if c.lower_ in TIME_PREPS and ent in ("DATE", "TIME") and "Time" not in roles:
                    roles["Time"] = compact_phrase(c, max_arg_tokens)
                elif c.lower_ in LOC_PREPS and ent in ("GPE", "LOC", "FAC") and "Location" not in roles:
                    roles["Location"] = compact_phrase(c, max_arg_tokens)
        if "Negation" not in roles and v.idx in neg_by_pred:
            roles["Negation"] = neg_by_pred[v.idx]
        purp = _purpose_clause(v)
        if purp is not None:
            roles["Purpose"] = compact_phrase(purp, max_arg_tokens)
        if not any(r in roles for r in CORE):
            continue
        frames.append({
            "type": "FRAME",
            "predicate": {**token_ref(v), "lemma": v.lemma_},
            "roles": roles,
            "is_root": v.dep_ == "ROOT",
            "sent": sent_index(v),
        })
    return frames


ROLE_ORDER = ("Agent", "Patient", "Theme", "Recipient", "Purpose", "Time", "Location", "Negation")


def render_frame(f: dict) -> str:
    parts = [f'{r}="{f["roles"][r]["text"]}"' for r in ROLE_ORDER if r in f["roles"]]
    return f'- {f["predicate"]["text"]}: ' + " | ".join(parts)


class RuleBasedRoleExtractor(PromptEnrichmentMethod):
    method_id = "D07-rb"
    version = "1.1.0"
    name = "Rule-based Semantic Role Extraction"
    description = ("spaCy dependency tabanlı kural sistemiyle Agent/Patient/Theme/Recipient/Purpose/"
                   "Time/Location/Negation rolleri (gerçek SRL modeli değildir).")
    default_config = {"max_arg_tokens": 8}

    def _annotate(self, doc, cfg, warnings):
        return extract_frames(doc, cfg.get("max_arg_tokens", 8))

    def _render(self, annotations, cfg):
        return "\n".join(render_frame(f) for f in annotations)
