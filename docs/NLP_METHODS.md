# NLP yöntemleri (Tez V2)

Tüm yöntemler `2026_Tez/lab/nlp/` altında, ortak `PromptEnrichmentMethod` arayüzüyle (`enrich(text, config) -> dict`).
Yerel ve deterministik çalışırlar. Generatif LLM, RAG ve öğrenilmiş ağırlık kullanılmaz. Orijinal metin değiştirilmez; çıktı prompt'ta ayrı bir
*Additional linguistic annotations* bölümü olarak verilir. Çıktılar `lab_enrichments` tablosunda hash anahtarıyla
(yöntem + sürüm + config + spaCy model sürümü + metin) önbelleklenir.

| Kimlik | Ad | Sürüm | Teknik | Çıktı biçimi |
|---|---|---|---|---|
| D01–D03 | original / ner / nerw2v | — | v1 (değişmez) | `model_responses` |
| B00 | Baseline V2 | 1.0.0 | — | annotation ve rehber cümle yok |
| C01 | Instruction-only | 1.0.0 | — | yalnız rehber cümle (NLP etkisini prompt değişikliğinden ayırır) |
| D04 | WordNet hypernym | 1.0.0 | spaCy lemma/POS + WordNet, en sık anlam (ilk synset), 1. seviye hypernym | `apple → edible fruit` |
| D05 | WSD + WordNet | 1.0.0 | Simplified Lesk (tanım+örnek, stopword'süz; config ile Extended Lesk). Örtüşme 0 veya eşitlik → **zenginleştirme yok** | D04 ile aynı |
| D06 | Dependency relations | 1.0.0 | spaCy dependency; yalnız yüklem merkezli subj/obj/comp/neg ve acl/relcl, advcl | `predicate="learn": subject=… \| negation="not" [adverbial clause of …]` |
| D07-rb | Rule-based role extraction | 1.1.0 | dependency → Agent/Patient/Theme/Recipient/Purpose/Time/Location/Negation kuralları | `gave: Agent="John" \| Recipient="Mary" \| Theme="a book"` |
| D08 | Discourse relation tagging | 1.0.0 | açık bağlaç sözlüğü + dependency; CAUSE/RESULT/CONTRAST/CONCESSION/TEMPORAL/CONDITION/PURPOSE + NEGATION | `CONTRAST ("but"): Arg1: "…" \| Arg2: "…"` |
| D09 | SRPE (seçici) | 1.1.0 | D07-rb + D08, kural tabanlı seçim (aşağıda) | Events / Relations / Negations bölümleri |
| D10 | Dense kontrol | 1.1.0 | D09 ile aynı çıkarım, filtre/kısaltma yok | aynı biçim, daha uzun |
| D11–D16 | Faz D/E yöntemleri | — | dönüm noktası, yüzeysel örtüşme, bağlaç NER/GloVe, bağlaç eş anlamlıları | `docs/EXPERIMENT_LOG.md` |
| CDPE_V1_MINIMAL / _SEMANTIC / _EXTENDED | Connective-Driven Prompt Enrichment | 1.0.0 (analyzer 1.1.0, filtre 1.0.0) | kullanıcının kural tabanlı bağlaç sözlüğü; hikâye + şıklar; aday ilişkiler, PDTB'den esinlenen | `[DISCOURSE RELATION ANALYSIS]` bölümü — ayrıntı `docs/CDPE.md` |

## Ayrıntılar
**D04/D05.** Adaylar: alfabetik, ≥3 harf, stopword olmayan NOUN/VERB. Hafif fiiller (be, have, do, get, make, go, say…) ve kişi/yer/kurum varlıkları atlanır. Her lemma bir kez işlenir. Bilgi taşımayan genel üst kavramlar (entity, abstraction, object, act, event, be…) atlanır. D04 "en sık anlam" varsayımıyla hatalı anlam seçebilir (ör. *walkers → four-minute man*); D05 bunu ölçmek için vardır. D05'in çekimser kaldığı kelimeler `wsd_abstain` uyarısıyla sayılır.

**D06.** Sözdizimsel etiketler adlarıyla verilir (subject/object/complement). D07-rb'deki anlamsal rollerden farkı budur.

**D07-rb.** Gerçek bir SRL modeli değildir. Kurallar:
- nsubj → Agent; nesnesiz ve etken olmayan (kopula benzeri) fiillerde nsubj → Theme.
- Edilgen yapıda `by` + pobj → Agent, nsubjpass → Patient.
- dobj → Patient; dative alıcı varsa dobj → Theme.
- dative → Recipient.
- Amaç: advcl + mastar `to` / *in order to* / *so that*, ya da hareket fiili + xcomp → Purpose.
- DATE/TIME varlıkları ve zaman zarfları → Time; GPE/LOC/FAC varlıkları ve here/there/home → Location.
- neg, never, no/nothing/without → Negation.

Çekirdek rolü (Agent/Patient/Theme/Recipient) olmayan yüklem raporlanmaz. Metinde olmayan amaç veya sonuç üretilmez.

**D08.** Arg2 bağlacın sözdizimsel olarak bağlı olduğu argümandır (PDTB geleneği). Arg1 ana yan cümle ya da önceki cümledir. Çok anlamlı bağlaçlar şu kurallarla ele alınır:

| Bağlaç | Kural |
|---|---|
| since | Edat → TEMPORAL. Yan cümle + ana cümlede perfect zaman → TEMPORAL, değilse CAUSE |
| while | Yalnızca ilerleyen zamanla (progressive) → TEMPORAL; diğerleri belirsiz kabul edilir ve etiketlenmez |
| so | Yoğunlaştırıcı kullanım ("so tired") ve bileşik sözcük ("so-called") hariç tutulur |
| yet | Yalnızca cc ("not yet" hariç) |
| if / when | Yalnızca advcl işaretçisi ("asked if" hariç) |
| before / after | Yalnızca yan cümle veya edat + nesne |

Etiketlenmeyen belirsiz bağlaçlar `ambiguous_connective` uyarısıyla sayılır.

**D09 seçim kuralları.**
- İlişkiler ≤ 8, argümanlar ≤ 15 token.
- Çerçeve şu koşullardan biri sağlanırsa tutulur: söylem argümanı içindeyse, cümle köküyse veya ≥ 2 rolü varsa.
- Tüm rolleri zamir olan ve ilişkide yer almayan çerçeve atılır. Tekrarlar atılır.
- Puan = 3·ilişkide + 2·kök + olumsuzluk + (rol sayısı − 1, en fazla 3). En yüksek puanlı ≤ 8 çerçeve tutulur, metin sırasıyla verilir.
- Çerçevede zaten görünen olumsuzluk ayrıca yazılmaz.

**D10.** D09 ile aynı çıkarımı yapar ama hiçbir filtre, kısaltma veya üst sınır uygulamaz. D09 − D10 farkı seçiciliğin etkisini ölçer.

## SRL modeli araştırması (D07, 2026-12-04)
| Aday | Durum |
|---|---|
| AllenNLP SRL (BERT, Shi & Lin 2019) | AllenNLP arşivlendi; Python 3.11 / spaCy 3.8 / güncel torch ile uyumsuz |
| `transformer-srl` 2.5.2 (Riccorl, PyPI) | AllenNLP tabanlı ([github](https://github.com/Riccorl/transformer-srl)); aynı bağımlılık sorunu |
| `liaad/srl-en_xlmr-base` (Hugging Face, Apache-2.0, OntoNotes 5.0 / CoNLL-2012) | Hub'da yalnız encoder ağırlıkları; decoding katmanı ayrı projede ve AllenNLP gerektiriyor ([model kartı](https://huggingface.co/liaad/srl-en_xlmr-base)) |

**Karar:** Kural tabanlı **D07-rb**. Tezde "dependency-based rule-based role extraction" olarak adlandırılır, gerçek SRL olarak sunulmaz. İleride uygun bir yerel SRL modeli eklenirse ayrı kimlikle (ör. `D07`) kaydedilir.

## Kaynaklar ve lisanslar
| Bileşen | Sürüm | Lisans | Kaynak |
|---|---|---|---|
| spaCy | 3.8.14 | MIT | Honnibal et al., spaCy |
| en_core_web_sm | 3.8.x | MIT (OntoNotes 5 eğitimli model) | explosion/spacy-models |
| NLTK | 3.9.2 | Apache-2.0 | Bird, Klein & Loper (2009) |
| WordNet 3.0 | — | WordNet License (Princeton) | Miller (1995); Fellbaum (1998) |
| Lesk algoritması | — | — | Lesk (1986); Simplified Lesk: Kilgarriff & Rosenzweig (2000); Extended: Banerjee & Pedersen (2003) |
| Bağlaç sözlüğü | proje içi | — | PDTB 2.0/3.0 açık bağlaç kategorilerinden esinlenilmiştir (Prasad et al., 2008) |

Akademik özgünlük doğrulanmış kabul edilmez. Hypernym zenginleştirme, Lesk WSD, dependency ve söylem işaretleri literatürde bilinen tekniklerdir. Katkı, bunların seçici bir prompt annotation olarak soyut anlatı anlamaya etkisinin kontrollü ölçümüdür.

## Faz 0 sonuçları
Bkz. `docs/reports/phase0_validation.md` ve `phase0_samples.md`. Panel: `/lab/phase0`.
