# CDPE — Connective-Driven Prompt Enrichment (CDPE_V1)

Bağlaç tabanlı prompt zenginleştirme. Bu tez için geliştirilmiş, PDTB'den **esinlenen** kural tabanlı bir tekniktir.
PDTB annotation'ı ya da eğitilmiş bir söylem ayrıştırıcısı (discourse parser) değildir ve öyle raporlanmaz.
Bağlaçlara atanan ilişkiler **aday** ilişkilerdir. Bağlamdan çözülmezler ve olgu olarak sunulmazlar.

## 1. Kaynak ve konum
| Bileşen | Dosya |
|---|---|
| Kullanıcının modülü (özgün: `P:\yenirepo\…\2026_Tez\connective_analyzer.py`, ANALYZER 1.0.0) | `2026_Tez/lab/nlp/connective_analyzer.py` (1.1.0, filtre 1.0.0) |
| Geriye dönük CLI (`python connective_analyzer.py although [--text] [--compare]`) | `2026_Tez/connective_analyzer.py` |
| Prompt bölümü, varyantlar, geliştirme kümesi seçimi | `2026_Tez/lab/nlp/cdpe.py` |
| C0 analizi, maliyet tahmini, deney raporu ve dışa aktarma (API yok) | `2026_Tez/lab/cdpe_cli.py` |
| Testler (modül denetimi, prompt yapısı, sızıntı, C1/C3 hattı) | `2026_Tez/tests/test_cdpe.py` |

Sözlük tablolarının hiçbiri değiştirilmedi: `RELATIONS`, `SOURCE_GROUPS`, `SYNTAX`, `ALIASES` ve `HIGH_AMBIGUITY`. `analyze_connective`, `compare_connectives` ve `enrich_prompt` de aynen duruyor. Düzeltmeler (§4) yalnızca metin tarayıcısında. Ön işlemede LLM, API, dependency parsing ya da başka bir NLP yöntemi kullanılmaz; modül yalnızca standart kütüphaneye bağlıdır.

## 2. Varyantlar (her biri ayrı deney)
Üç varyant da hikâye **ve** şıkları tarar (`question_and_choices`, sabit hedef). Bölüm B00 prompt'unun içine, cevap talimatından önce eklenir. Rehber cümle (GUIDANCE) yoktur. Metinlerde bağlaç bulunmazsa bölüm boş kalır ve prompt B00 ile birebir aynıdır.

| Kimlik | İçerik | Ort. ek token (C0) |
|---|---|---|
| `CDPE_V1_MINIMAL` | bağlaç ×sayı, aday ilişkiler, aile (Comparison/Contingency/…) | +328 |
| `CDPE_V1_SEMANTIC` | MINIMAL + belirsizlik notu + aday ilişki sözlüğü (yorum, mantıksal kalıp) | +709 |
| `CDPE_V1_EXTENDED` | SEMANTIC + sentaktik ipucu + metinde **olmayan** benzer işlevli bağlaçlar (≤4) + karşıt işlevli ilişkiler | +999 (en çok 2.290, ANB) |

Kaynak × şık aday ilişki kümelerinin Jaccard benzerliği kaydedilir ama prompt'a **yazılmaz**. İki küme de boşsa skor üretilmez (`not_measurable`); 1 sayılmaz.

## 3. PDTB-3 ile ilişki
Kaynak: PDTB-3 Annotation Manual, Table 1 (PDTB-3 Sense Hierarchy). Eşleme yalnızca kavramsal bir karşılıktır; CDPE PDTB'nin argüman ve sense annotation'ını yapmaz.

| CDPE ilişkisi (modül) | CDPE kategorisi | PDTB-3 karşılığı (Level-1 › Level-2) |
|---|---|---|
| contrast | Contrast | Comparison › Contrast |
| concession | Concession | Comparison › Concession (Level-3: arg1-/arg2-as-denier) |
| similarity | Similarity | Comparison › Similarity (PDTB-3'te yeni) |
| cause | Cause | Contingency › Cause (Level-3: reason) |
| result | Result | Contingency › Cause (Level-3: result) |
| condition | Condition | Contingency › Condition (Level-3: arg1-/arg2-as-cond) |
| negative_condition | Other | Contingency › Negative-condition |
| purpose | Purpose | Contingency › Purpose (Level-3: arg1-/arg2-as-goal) |
| addition | Addition | Expansion › Conjunction |
| alternative | Other | Expansion › Disjunction |
| substitution | Other | Expansion › Substitution |
| exception | Other | Expansion › Exception |
| temporal_before / temporal_after | Temporal | Temporal › Asynchronous (Level-3: precedence / succession) |
| temporal_overlap | Temporal | Temporal › Synchronous |
| temporal_boundary, temporal_start | Temporal | Temporal (ayrı bir PDTB-3 sense'i yok; modülün kendi ayrımı) |
| concessive_condition, preventive_purpose, negative_parallel | Other | Table 1'de ayrı bir sense değil; modülün kendi etiketi |
| appearance, scope, correlation | Other | modülde "custom" olarak işaretli; PDTB-3 karşılığı yok |

PDTB-3 §2.5'e göre edat türü yan cümle başlatıcılar (subordinators: because of, by, despite, for, from, in, instead of, regardless of, with, without) yalnızca **yan cümle tümleci** aldıklarında açık bağlaç sayılır. CDPE sözdizimsel çözümleme yapmadığı için bu ayrımı yapamaz. C0 denetimine göre süzgeçten geçen adaylarda edat + isim öbeği oranları şöyle: after %56, without %73, for %61, as %31, before %27, since %23. Bu, bilinen bir yanlış pozitif kaynağıdır; spesifikasyon gereği düzeltilmedi, yalnızca raporlandı.

## 4. Teknik düzeltmeler (ANALYZER 1.1.0)
- **F1 — Kelime sınırı.** Tire de sınır sayılıyor; "so-called" ve "to-do" içindeki so/to artık bağlaç sayılmıyor.
- **F2 — Eşli (parçalı) bağlaçlar.** both…and, either…or, neither…nor, not only…but (also), whether…or ve the more/less…the more/less taranıyor; aradaki boşluk en çok 120 karakter ve cümle sınırı aşılmıyor. 1.0.0'da "not only … but also" içindeki "but" karşıtlık sanılıyordu, "neither … nor" ise hiç bulunmuyordu. Eşin içindeki tekil bağlaç tüketiliyor (`X-PAIRED`).
- **F3 — Bağlaç dışı kullanım süzgeci.** Yalnızca yüzey kurallarıyla çalışır (§5). Adayın ilişki listesini daraltmaz; yalnızca açıkça bağlaç olmayan kullanımı çıkarır.
- **F4 — `compare_relation_sets`.** Jaccard hesaplar. İki taraf da boşsa `not_measurable` döner; tek taraf boşsa `one_side_empty`.

## 5. Bağlaç dışı kullanım süzgeci (FILTER 1.0.0) ve C0 sayıları
Ham aday 13.868 → dışlanan 8.790.

| Kural | Ne dışlanır | Dışlanan |
|---|---|---|
| X-TO | yalın "to" (mastar/edat); amaç yalnız "in order to", "so as to" ile sayılır | 4.074 |
| X-AND | yan cümle başında olmayan "and" (öbek bağlama) | 2.814 |
| X-FOR | virgül veya noktalı virgülden sonra gelmeyen "for" (edat) | 1.179 |
| X-POSITION | yan cümle başında olmayan so/yet/still/rather/for all | 249 |
| X-IDIOM | once upon a time, not yet, such as, so far, for example, a while, nothing but … | 183 |
| X-AS-COMPARATIVE | "as … as" eşitlik karşılaştırması | 127 |
| X-NO-CLAUSE | ardından özne gelmeyen once / the moment / the second / the instant / provided | 93 |
| X-PAIRED | eşli bağlacın parçası | 71 |

## 6. Modül denetimi (spesifikasyon §13) — testlerle doğrulandı
- **Büyük/küçük harf:** eşleme büyük-küçük harf duyarsız ("HOWEVER").
- **Kelime sınırı:** kelime içinde eşleşme olmaz (butler, sofas); tire sınır sayılır (F1).
- **Noktalama:** parantez, satır sonu ve virgül arasında da bulunur.
- **Çok kelimeli ifade ve iç içe ifade:** en uzun eşleşme kazanır ("in order to", "even though", "as a result of").
- **Parçalı bağlaç:** F2.
- **Tekrar:** tür başına tek satır, ×sayı ile.
- **Çok anlamlılık:** bütün aday ilişkiler korunur ("but" → contrast/concession/exception; "since" → cause/temporal_start); belirsiz olanlar işaretlenir. C0'da çok anlamlı bağlaçlar 2.243/5.078 (%44).
- **Yanlış pozitif:** süzgeç (§5) ve spaCy ile **yalnızca rapor amaçlı** denetim (§3). Uyarı: bu denetim `cc` bağımlılığını yan cümle saydığı için and/but/or oranları (%100) iyimserdir.
- **Sözlükte olmayan sık ifadeler:** then 159, finally 127, also 94, indeed 49, eventually 46, later 39, whenever 22, meanwhile 15, in fact 14. CDPE_V1 bunları tespit etmez; sözlüğe ekleme ayrı bir karar gerektirir.

## 7. Deney protokolü (lab fazları)
| Faz | İçerik | API | Durum |
|---|---|---|---|
| C0 | 400 sorunun hepsinde kapsam analizi: `python -m lab.cdpe_cli analyze` → `docs/reports/cdpe/C0_*` | yok | ✅ |
| C1 | Pilot: 10 soruluk sabit geliştirme kümesi (CDPE sonuçlarına bakılmadan; yalnız NLP özellikleriyle, seed 42), gpt-6-luna, B00 + 3 varyant | 40 çağrı, tahmini $0,0083 | 🔒 dry-run `PC1-20261206-215336` |
| C2 | Seçim: doğruluk, token, I→C / C→I, süre (`cdpe_cli report`) → `approve --phase C3` | yok | ⏳ |
| C3 | Geliştirme kümesi dışındaki 390 soru; manifest `phaseC3_seed42_v1` | B00 350 + 3 × 390 çağrı, tahmini $0,33 | 🔒 |

Geliştirme kümesi: 11, 100736, 200296, 300013, 10, 100502, 200203, 300110, 34, 101012 (BB 3, ARN 3, MOR 2, ANB 2). Doğru cevap kullanılmadı; seçim kuralı `cdpe.select_devset` içinde.

Metrikler (`cdpe_cli report`):
- doğruluk, B00, Δpp, göreli fark, dört geçiş (C→C, C→I, I→C, I→I), McNemar, soru kümeli bootstrap GA;
- bağlaç kapsamı, ortalama bağlaç sayısı, eklenen token, giriş/çıkış token, maliyet, NLP/LLM/toplam süre;
- alt kümeler: bağlaçlı / bağlaçsız kaynak, B00 ile özdeş prompt; ilişki kategorisine göre kırılım.

Dışa aktarma CSV/JSON olarak yapılır; Excel'e CSV'den aktarılır. Her satırda orijinal ve zenginleştirilmiş prompt, bağlaçlar, ilişkiler, benzerlik, altın cevap, iki tahmin, token, maliyet, süre ve yapılandırma bulunur.

Komutlar (sunucu, `~/tez_deploy`; önek `docker compose --profile eval run --rm lab`):
```
python -m lab.cdpe_cli analyze                                     # C0 (API yok)
python -m lab.cdpe_cli estimate --phase C1                         # maliyet (API yok)
python -m lab.cli run --experiment-id PC1-20261206-215336 --confirm-paid   # 🔒 kullanıcı onayı
python -m lab.cdpe_cli report --experiment-id PC1-20261206-215336  # C1 raporu + dışa aktarma
python -m lab.cli approve --phase C3 --methods <seçilen> --by <ad>  # 🔒
python -m lab.cli plan --phase C3                                   # dry-run
python -m lab.verdict                                               # panel /lab/methods kararları
```

## 8. Sınırlılıklar
- İlişkiler bağlamdan çözülmez. Çok anlamlı bağlaçlarda modele bütün adaylar verilir.
- Edat + isim öbeği kullanımı (PDTB-3 §2.5) ayırt edilmez (§3).
- Örtük (implicit) ilişkiler ve sözlükte olmayan bağlaçlar kapsam dışıdır.
- BB ve MOR şıklarının çoğunda bağlaç yok (BB 453/500, MOR 400/500 şık bağlaçsız). Bu benchmark'larda şık tarafı sinyali zayıftır.
- Faz C1–C3 geliştirme fazlarıdır; sonuçlar nihai bilimsel kanıt olarak raporlanmaz.

## Kaynaklar
- Webber, B., Prasad, R., Lee, A., & Joshi, A. *The Penn Discourse Treebank 3.0 Annotation Manual.* (PDTB-3, LDC2019T05 ile dağıtılır.)
- Prasad, R., Webber, B., Lee, A., & Joshi, A. (2019). *Penn Discourse Treebank Version 3.0* (LDC2019T05). Linguistic Data Consortium. https://doi.org/10.35111/qebf-gk47
- Prasad, R., Dinesh, N., Lee, A., Miltsakaki, E., Robaldo, L., Joshi, A., & Webber, B. (2008). The Penn Discourse TreeBank 2.0. *LREC 2008.*
