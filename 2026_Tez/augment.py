"""
NER ve NER+W2V ile soru metni zenginleştirme modülü.

Prompt türleri:
  original  → ham metin
  ner       → her token'a [ENTITY_TYPE] veya [POS] etiketi
  nerw2v    → NER etiketleri + NOUN/VERB/ADJ için W2V'den 3 benzer kelime
"""

import spacy
import gensim.downloader as api

# ── Model yüklemeleri (modül import edilince bir kere çalışır) ────────────────
print("spaCy modeli yükleniyor...")
nlp = spacy.load("en_core_web_sm")

print("GloVe word2vec modeli yükleniyor (ilk seferinde yavaş olabilir)...")
_wv = api.load("glove-wiki-gigaword-100")
print("Modeller hazır.")

W2V_TOPN = 3          # her kelime için kaç benzer kelime
W2V_POS  = {"NOUN", "VERB", "ADJ"}  # hangi POS'lar için W2V


def _similar_words(lemma: str) -> list[str]:
    try:
        return [w for w, _ in _wv.most_similar(lemma.lower(), topn=W2V_TOPN)]
    except KeyError:
        return []


def ner_enrich(text: str) -> str:
    """
    Metindeki her token'a NER varlık etiketi (PERSON, ORG, GPE...) ya da
    POS etiketi (NOUN, VERB, ADJ...) ekler.

    Örnek:
      "Karen yelled at the cashier"
      → "Karen[PERSON] yelled[VERB] at[ADP] the[DET] cashier[NOUN]"
    """
    doc = nlp(text)
    tokens = []
    for token in doc:
        if token.is_space:
            continue
        if token.is_punct:
            tokens.append(token.text)
            continue
        tag = token.ent_type_ if token.ent_type_ else token.pos_
        tokens.append(f"{token.text}[{tag}]")
    return " ".join(tokens)


def nerw2v_enrich(text: str) -> str:
    """
    NER etiketleri + NOUN/VERB/ADJ için W2V'den 3 benzer kelime ekler.

    Örnek:
      "Karen yelled at the cashier"
      → "Karen[PERSON] yelled[VERB~shouted,screamed,hollered] at[ADP]
         the[DET] cashier[NOUN~clerk,teller,barista]"
    """
    doc = nlp(text)
    tokens = []
    for token in doc:
        if token.is_space:
            continue
        if token.is_punct:
            tokens.append(token.text)
            continue

        tag = token.ent_type_ if token.ent_type_ else token.pos_

        if token.pos_ in W2V_POS and not token.is_stop:
            similar = _similar_words(token.lemma_)
            if similar:
                tokens.append(f"{token.text}[{tag}~{','.join(similar)}]")
            else:
                tokens.append(f"{token.text}[{tag}]")
        else:
            tokens.append(f"{token.text}[{tag}]")

    return " ".join(tokens)


if __name__ == "__main__":
    sample = (
        "Karen continued to yell at the cashier about her order. "
        "The cashier apologized and offered to remake the order."
    )
    print("ORIGINAL :", sample)
    print()
    print("NER      :", ner_enrich(sample))
    print()
    print("NER+W2V  :", nerw2v_enrich(sample))
