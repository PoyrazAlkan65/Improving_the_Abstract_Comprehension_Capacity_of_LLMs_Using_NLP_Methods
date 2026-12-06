"""
D13 / D14 — Bağlaç kapsamlı NER ve NER+W2V (bağlaç lab'ı, 2026-12-06).

Fikir: Eski D02 (ner) ve D03 (nerw2v) yöntemleri metnin TAMAMINI token token etiketliyordu.
Bu lab'da önce metindeki açık söylem bağlaçları bulunur (D08 ile aynı sözlük + bağlam kuralları,
aynı Arg1/Arg2 çıkarımı) ve etiketleme YALNIZCA bağlacın bağladığı yan cümlelere (Arg1, Arg2)
uygulanır. Bağlaç içermeyen metinde annotation boştur ('no_connective' uyarısı).

  D13  Bağlaç kapsamlı NER      : Arg1/Arg2 token'ları  token[ENTITY_TYPE] ya da token[POS]
  D14  Bağlaç kapsamlı NER+W2V  : D13 + NOUN/VERB/ADJ (stop-word hariç) için GloVe'dan 3 komşu
                                  token[TAG~k1,k2,k3]  (augment.nerw2v_enrich ile aynı biçim)

İlişki TÜRÜ (CAUSE/CONTRAST...) bilerek yazılmaz: o bilgi D08'in kendisidir. D13/D14 yalnızca
bağlaç sözcüğünü (metinde zaten geçer) ve etiketli yan cümleleri verir; böylece
D08 = ilişki anlamı, D13 = aynı yan cümlelerde varlık/sözcük türü, D14 = + sözcük komşuları
karşılaştırılabilir. NEGATION satırları dahil edilmez.

Etiketler tam metnin tek bir spaCy çözümlemesinden alınır (varlık tanıma bağlamı korunur).
Doğru cevap bilgisi kullanılmaz: girdi yalnızca metindir.
"""
import functools
import os

from .base import PromptEnrichmentMethod, nlp_model_id
from .discourse import DiscourseRelationTagger
from ..common import sha256

W2V_MODEL = "glove-wiki-gigaword-100"   # augment.py (eski D03) ile aynı
W2V_POS = {"NOUN", "VERB", "ADJ"}

_D08 = DiscourseRelationTagger()


@functools.lru_cache(maxsize=1)
def _wv():
    """Önbellekteki dosya varsa doğrudan okunur (salt-okunur volume'da gensim.downloader information.json yazamaz);
    yoksa gensim.downloader ile indirilir. Her iki yol da aynı vektörleri verir (augment.py ile aynı model)."""
    base = os.environ.get("GENSIM_DATA_DIR") or os.path.join(os.path.expanduser("~"), "gensim-data")
    path = os.path.join(base, W2V_MODEL, W2V_MODEL + ".gz")
    if os.path.exists(path):
        from gensim.models import KeyedVectors
        return KeyedVectors.load_word2vec_format(path, binary=False)
    import gensim.downloader as api
    return api.load(W2V_MODEL)


@functools.lru_cache(maxsize=20000)
def similar_words(lemma: str, topn: int = 3) -> tuple:
    try:
        return tuple(w for w, _ in _wv().most_similar(lemma.lower(), topn=topn))
    except KeyError:
        return ()


def connective_relations(doc, max_arg_tokens: int, warnings: list) -> list:
    """D08 ile birebir aynı bağlaç + Arg1/Arg2 çıkarımı; NEGATION hariç."""
    cfg = _D08.config({"max_arg_tokens": max_arg_tokens, "include_negation": False})
    return [r for r in _D08._annotate(doc, cfg, warnings) if r["type"] != "NEGATION"]


def _tokens_in(doc, start: int, end: int) -> list:
    return [t for t in doc if t.idx >= start and t.idx + len(t.text) <= end]


def tag_token(t, w2v: bool, topn: int) -> str:
    if t.is_punct:
        return t.text
    tag = t.ent_type_ or t.pos_
    if w2v and t.pos_ in W2V_POS and not t.is_stop:
        sim = similar_words(t.lemma_, topn)
        if sim:
            return f"{t.text}[{tag}~{','.join(sim)}]"
    return f"{t.text}[{tag}]"


def tag_span(doc, span: dict, w2v: bool, topn: int) -> str:
    toks = [t for t in _tokens_in(doc, span["start"], span["end"]) if not t.is_space]
    text = " ".join(tag_token(t, w2v, topn) for t in toks)
    return text + ("…" if span["text"].endswith("…") else "")


class ConnectiveScopedNER(PromptEnrichmentMethod):
    method_id = "D13"
    version = "1.0.0"
    name = "Connective-scoped NER"
    description = ("Açık söylem bağlaçları (D08 çıkarımı) bulunur; NER/POS etiketi yalnızca bağlacın "
                   "bağladığı Arg1/Arg2 yan cümlelerine uygulanır (eski D02'nin bağlaçla sınırlı hali).")
    default_config = {"max_arg_tokens": 30, "max_relations": 8}
    w2v = False

    def cache_key(self, text: str, config: dict = None) -> str:
        extra = W2V_MODEL if self.w2v else ""
        return sha256(self.method_id, self.version, self.config(config), nlp_model_id(), extra, text)

    def _annotate(self, doc, cfg, warnings):
        rels = connective_relations(doc, cfg["max_arg_tokens"], warnings)
        if not rels:
            warnings.append("no_connective")
            return []
        if cfg.get("max_relations") and len(rels) > cfg["max_relations"]:
            warnings.append(f"relations_truncated:{len(rels)}>{cfg['max_relations']}")
            rels = rels[:cfg["max_relations"]]
        topn = cfg.get("w2v_topn", 3)
        out = []
        for r in rels:
            out.append({
                "type": "CONNECTIVE", "relation": r["type"], "cue": r["cue"], "sent": r["sent"],
                "arg1": {**r["arg1"], "tagged": tag_span(doc, r["arg1"], self.w2v, topn)},
                "arg2": {**r["arg2"], "tagged": tag_span(doc, r["arg2"], self.w2v, topn)},
            })
        return out

    def _render(self, annotations, cfg):
        # ilişki türü bilerek yazılmaz (bkz. modül açıklaması); kayıtta 'relation' olarak saklanır
        return "\n".join(f'- "{a["cue"]["text"]}": Arg1: {a["arg1"]["tagged"]} | Arg2: {a["arg2"]["tagged"]}'
                         for a in annotations)


class ConnectiveScopedNERW2V(ConnectiveScopedNER):
    method_id = "D14"
    version = "1.0.1"   # 1.0.0 önbellek kayıtları GloVe yükleme hatasıyla boş kaldı (salt-okunur volume)
    name = "Connective-scoped NER + W2V"
    description = ("D13 + Arg1/Arg2 içindeki NOUN/VERB/ADJ sözcükleri için GloVe (glove-wiki-gigaword-100) "
                   "en yakın 3 komşu (eski D03'ün bağlaçla sınırlı hali).")
    default_config = {"max_arg_tokens": 30, "max_relations": 8, "w2v_topn": 3}
    w2v = True
