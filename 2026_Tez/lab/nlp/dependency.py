"""
D06 — Dependency Parsing (olay yapısına ait sözdizimsel ilişkiler).

Her kelime etiketlenmez; yalnızca yüklem merkezli yan cümle yapıları çıkarılır:
  Subject (nsubj/nsubjpass/csubj), Object (dobj/dative), Predicate,
  Complement (attr/acomp/xcomp/ccomp/oprd), Negation (neg),
  Clausal modifier (acl/relcl → değiştirdiği isim), Adverbial clause (advcl → bağlandığı yüklem).
Etiketler sözdizimsel adlarıyla verilir (D07-rb'deki anlamsal rollerden farkı budur).
"""
from .base import PromptEnrichmentMethod, compact_phrase, sent_index, token_ref

SUBJ = ("nsubj", "nsubjpass", "csubj")
OBJ = ("dobj", "dative")
COMP = ("attr", "acomp", "xcomp", "ccomp", "oprd")


def extract_clauses(doc, max_arg_tokens: int = 8) -> list:
    out = []
    for v in doc:
        if v.pos_ not in ("VERB", "AUX"):
            continue
        if v.pos_ == "AUX" and v.dep_ in ("aux", "auxpass"):
            continue
        rel = {}
        for c in v.children:
            d = c.dep_
            if d in SUBJ and "subj" not in rel:
                rel["subj"] = compact_phrase(c, max_arg_tokens)
            elif d in OBJ and "obj" not in rel:
                rel["obj"] = compact_phrase(c, max_arg_tokens)
            elif d in OBJ:
                rel["obj2"] = compact_phrase(c, max_arg_tokens)
            elif d in COMP and "comp" not in rel:
                rel["comp"] = compact_phrase(c, max_arg_tokens)
            elif d == "neg":
                rel["neg"] = token_ref(c)
        if not rel.get("subj") and not rel.get("obj") and not rel.get("comp"):
            continue
        item = {"type": "CLAUSE", "predicate": token_ref(v), "relations": rel,
                "dep": v.dep_, "sent": sent_index(v)}
        if v.dep_ in ("acl", "relcl"):
            item["modifies"] = token_ref(v.head)
        elif v.dep_ == "advcl":
            item["attached_to"] = token_ref(v.head)
        out.append(item)
    return out


LABELS = (("subj", "subject"), ("obj", "object"), ("obj2", "object2"), ("comp", "complement"))


def render_clause(c: dict) -> str:
    parts = [f'{lab}="{c["relations"][k]["text"]}"' for k, lab in LABELS if k in c["relations"]]
    if "neg" in c["relations"]:
        parts.append(f'negation="{c["relations"]["neg"]["text"]}"')
    tail = ""
    if "modifies" in c:
        tail = f' [clausal modifier of "{c["modifies"]["text"]}"]'
    elif "attached_to" in c:
        tail = f' [adverbial clause of "{c["attached_to"]["text"]}"]'
    return f'- predicate="{c["predicate"]["text"]}": ' + " | ".join(parts) + tail


class DependencyRelations(PromptEnrichmentMethod):
    method_id = "D06"
    version = "1.0.0"
    name = "Dependency Parsing"
    description = "spaCy dependency parse ile yüklem merkezli özne/nesne/tümleç/olumsuzluk ve yan cümle ilişkileri."
    default_config = {"max_arg_tokens": 8}

    def _annotate(self, doc, cfg, warnings):
        return extract_clauses(doc, cfg.get("max_arg_tokens", 8))

    def _render(self, annotations, cfg):
        return "\n".join(render_clause(c) for c in annotations)
