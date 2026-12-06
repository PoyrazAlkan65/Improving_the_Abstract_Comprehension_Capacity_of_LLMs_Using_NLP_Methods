# CDPE Faz C0 — bağlaç kapsam analizi (API çağrısı yok)

Analizör: `rule:connective_analyzer-1.1.0+filter-1.0.0` · 400 soru (4 benchmark × 100) · kaynak anlatı ve her seçenek ayrı analiz edildi. Doğru cevap kullanılmadı.

## 1. Kapsam

| Set | Soru | Kaynakta bağlaç | Seçeneklerde bağlaç (soru) | Herhangi bir metinde | Bağlaçsız kaynak | Bağlaçsız seçenek / toplam seçenek |
|---|---|---|---|---|---|---|
| BB | 100 | 90 (90%) | 39 | 95 | 10 | 453 / 500 |
| ARN | 100 | 95 (95%) | 100 | 100 | 5 | 15 / 200 |
| MOR | 100 | 97 (97%) | 65 | 100 | 3 | 400 / 500 |
| ANB | 100 | 100 (100%) | 100 | 100 | 0 | 0 / 400 |
| **Toplam** | 400 | 382 (96%) | 304 | 395 | 18 | 868 / 1600 |

## 2. Bağlaç sayıları

- Kaynak anlatılarda: **1705** bağlaç (1346 soru×tür)
- Seçeneklerde: **3373** bağlaç
- Çok anlamlı (birden fazla aday ilişki): **2243** / 5078 (44%); bağlaç dışı kullanımı da sık olan (HIGH_AMBIGUITY): 3112 (61%)

En sık bağlaçlar (kaynak | seçenek):

| # | Kaynak | n | Seçenek | n |
|---|---|---|---|---|
| 1 | and | 294 | and | 518 |
| 2 | but | 231 | but | 500 |
| 3 | as | 183 | as | 461 |
| 4 | when | 167 | when | 243 |
| 5 | if | 79 | however | 163 |
| 6 | after | 78 | after | 156 |
| 7 | so | 61 | or | 110 |
| 8 | however | 58 | before | 93 |
| 9 | or | 58 | while | 83 |
| 10 | before | 46 | despite | 73 |
| 11 | while | 43 | if | 65 |
| 12 | since | 39 | yet | 65 |
| 13 | because | 38 | since | 62 |
| 14 | until | 20 | so | 62 |
| 15 | without | 20 | without | 53 |
| 16 | despite | 19 | until | 48 |
| 17 | both ... and | 16 | instead of | 35 |
| 18 | for | 15 | although | 34 |
| 19 | yet | 13 | once | 32 |
| 20 | instead of | 13 | because | 32 |

## 3. İlişki kategorileri

| Kategori | Metin sayısı (kaynak+seçenek) | Aday ilişki geçişi |
|---|---|---|
| Contrast | 704 | 1202 |
| Concession | 699 | 1279 |
| Similarity | 441 | 675 |
| Cause | 595 | 934 |
| Result | 158 | 187 |
| Condition | 134 | 161 |
| Purpose | 89 | 93 |
| Temporal | 868 | 1828 |
| Addition | 526 | 887 |
| Other | 679 | 1450 |

Ayrıntılı aday ilişki: concession 1279, temporal_overlap 1209, contrast 1202, cause 934, addition 887, exception 808, similarity 675, temporal_after 297, negative_condition 265, result 187, alternative 182, condition 161, temporal_before 139, substitution 108, temporal_start 101, purpose 93, temporal_boundary 82, concessive_condition 44, appearance 35, preventive_purpose 4, negative_parallel 2, correlation 1, scope 1

## 4. Prompt'a eklenen token (yaklaşık, B00'a göre; bağlaçsız soruda 0)

| Set | B00 prompt | MINIMAL | SEMANTIC | EXTENDED | EXTENDED en fazla |
|---|---|---|---|---|---|
| BB | 258 | 190 | 362 | 502 | 964 |
| ARN | 449 | 271 | 609 | 872 | 1463 |
| MOR | 368 | 240 | 524 | 752 | 1339 |
| ANB | 1591 | 611 | 1341 | 1870 | 2290 |
| **Tümü** | 667 | 328 | 709 | 999 | 2290 |

## 5. Yanlış tespitler — bağlaç dışı kullanım süzgeci

Ham yüzey adayı: 13868 · süzgeçten geçen: 5078 · dışlanan: 8790

| Kural | Dışlanan | Açıklama |
|---|---|---|
| X-PAIRED | 71 | eşli bağlacın parçası (ör. "not only … but also" içindeki "but"); eşli bağlaç olarak sayılır |
| X-IDIOM | 183 | sabit ifade, bağlaç değil (once upon a time, not yet, such as, so far, for example, a while, nothing but …) |
| X-AS-COMPARATIVE | 127 | eşitlik karşılaştırması "as … as" |
| X-TO | 4074 | yalın "to" (mastar/edat); amaç yalnız "in order to", "so as to" ile sayılır |
| X-AND | 2814 | yalın "and" yan cümle başında değil (virgül/noktalı virgül/cümle başı yok): öbek düzeyi bağlama sayılır |
| X-FOR | 1179 | yalın "for" virgül/noktalı virgülden sonra değil: edat sayılır |
| X-POSITION | 249 | so/yet/still/rather/for all yan cümle başında değil (derece zarfı, "still" = hâlâ vb.) |
| X-NO-CLAUSE | 93 | once/the moment/the second/the instant/provided ardından yan cümle öznesi gelmiyor |

Süzgeçten GEÇEN çok anlamlı adayların spaCy denetimi (yalnız rapor; CDPE spaCy kullanmaz). 'phrase' = edat + isim öbeği, PDTB'de açık bağlaç sayılmaz (yan cümle almıyor) → olası yanlış pozitif:

| Aday | Toplam | yan cümle/söylem | edat + isim öbeği | diğer |
|---|---|---|---|---|
| and | 812 | 812 (100%) | 0 (0%) | 0 |
| but | 731 | 731 (100%) | 0 (0%) | 0 |
| as | 644 | 434 (67%) | 200 (31%) | 10 |
| when | 410 | 410 (100%) | 0 (0%) | 0 |
| after | 234 | 55 (24%) | 130 (56%) | 49 |
| or | 168 | 168 (100%) | 0 (0%) | 0 |
| if | 144 | 144 (100%) | 0 (0%) | 0 |
| before | 139 | 73 (53%) | 38 (27%) | 28 |
| while | 126 | 125 (99%) | 0 (0%) | 1 |
| so | 123 | 123 (100%) | 0 (0%) | 0 |
| since | 101 | 78 (77%) | 23 (23%) | 0 |
| yet | 78 | 78 (100%) | 0 (0%) | 0 |
| without | 73 | 0 (0%) | 53 (73%) | 20 |
| until | 68 | 40 (59%) | 16 (24%) | 12 |
| once | 44 | 44 (100%) | 0 (0%) | 0 |
| for | 41 | 14 (34%) | 25 (61%) | 2 |
| still | 16 | 16 (100%) | 0 (0%) | 0 |

## 6. Sözlükte olmayan olası bağlaçlar (derlemde geçiş sayısı)

then (159), finally (127), also (94), indeed (49), eventually (46), later (39), whenever (22), meanwhile (15), in fact (14), earlier (13), in the end (11), until then (9), except (8), nor (8), afterwards (7), previously (7), in turn (3), by then (2), afterward (1), conversely (1), for instance (1)

Bu ifadeler CDPE_V1'de tespit edilmez (sözlük kullanıcının modülüdür; ekleme ayrı karar gerektirir).

## 7. Kaynak × seçenek ilişki kümesi benzerliği (yalnız kayıt; prompt'a yazılmaz)

| Set | Ölçüldü | Tek taraf boş | Ölçülemedi (iki taraf boş) | Ortalama Jaccard (ölçülen) |
|---|---|---|---|---|
| BB | 42 | 413 | 45 | 0.156 |
| ARN | 175 | 25 | 0 | 0.223 |
| MOR | 96 | 393 | 11 | 0.142 |
| ANB | 400 | 0 | 0 | 0.428 |

## 8. Geliştirme kümesi (Faz C1, 10 soru, deterministik, seed 42)

Seçim yalnız NLP özellikleriyle yapıldı (ilişki kategorisi kapsamı, bağlaçsız kaynak, çok anlamlı bağlaç); doğru cevap ve model sonucu kullanılmadı.

| # | Soru | Set | Kaynak ilişkileri | Kategoriler (kaynak+seçenek) | Bağlaçsız kaynak | Çok anlamlı | Kazanç |
|---|---|---|---|---|---|---|---|
| 1 | BB-011 (11) | BB | — | Concession, Contrast, Other, Temporal | evet |  | 104 |
| 2 | ARN-0736 (100736) | ARN | alternative, cause, concession, condition, contrast, exception, negative_condition, similarity, temporal_overlap | Cause, Concession, Condition, Contrast, Other, Similarity, Temporal |  | evet | 19 |
| 3 | MOR-0296 (200296) | MOR | addition, cause, condition, contrast, purpose, result, similarity, temporal_overlap, temporal_start | Addition, Cause, Condition, Contrast, Purpose, Result, Similarity, Temporal |  | evet | 11 |
| 4 | ANB-0013 (300013) | ANB | addition, cause, concession, contrast, exception, similarity, substitution, temporal_after, temporal_overlap | Addition, Cause, Concession, Condition, Contrast, Other, Similarity, Temporal |  | evet | 2 |
| 5 | BB-010 (10) | BB | addition | Addition, Contrast, Temporal |  |  | 0 |
| 6 | ARN-0502 (100502) | ARN | concession | Cause, Concession, Similarity, Temporal |  |  | 0 |
| 7 | MOR-0203 (200203) | MOR | cause, concession, similarity, temporal_overlap, temporal_start | Cause, Concession, Purpose, Similarity, Temporal |  | evet | 0 |
| 8 | ANB-0110 (300110) | ANB | addition, alternative, cause, concession, contrast, exception, negative_condition, similarity, temporal_before, temporal_overlap | Addition, Cause, Concession, Condition, Contrast, Other, Result, Similarity, Temporal |  | evet | 0 |
| 9 | BB-034 (34) | BB | cause, condition | Cause, Condition |  |  | 0 |
| 10 | ARN-1012 (101012) | ARN | cause, result, similarity, temporal_overlap | Addition, Cause, Concession, Contrast, Other, Result, Similarity, Temporal |  | evet | 0 |

Kapsanan kategoriler: 10/10 (Contrast, Concession, Similarity, Cause, Result, Condition, Purpose, Temporal, Addition, Other)

## 9. Örnek prompt bölümleri — BB-011

### CDPE_V1_MINIMAL (+188 token)

```text
[DISCOURSE RELATION ANALYSIS]
The following information was extracted using a deterministic rule-based NLP method (lexicon lookup of explicit connectives). Each connective is listed with all of its candidate relations; the method does not decide which one applies in context. Texts in which no connective was detected are not listed.

Option A:
- "but": contrast (Comparison) | concession (Comparison) | exception (Expansion)
- "once": temporal_after (Temporal)

These annotations represent possible lexical discourse relations, not verified conclusions.
Consider these relationships when evaluating the abstract meaning of each text.
Do not assume that matching discourse relations necessarily imply matching abstract meanings. Do not select an answer solely based on connective similarity.
[END OF DISCOURSE RELATION ANALYSIS]
```

### CDPE_V1_SEMANTIC (+377 token)

```text
[DISCOURSE RELATION ANALYSIS]
The following information was extracted using a deterministic rule-based NLP method (lexicon lookup of explicit connectives). Each connective is listed with all of its candidate relations; the method does not decide which one applies in context. Texts in which no connective was detected are not listed.

Option A:
- "but": contrast (Comparison) | concession (Comparison) | exception (Expansion) [ambiguous: 3 candidate relations, context decides]
- "once": temporal_after (Temporal) [this word often has non-connective uses; check the context]

Candidate relation functions:
- contrast (Comparison): Compare A and B along a shared dimension; identify a difference, not necessarily negation. Logical pattern: A differs from B.
- concession (Comparison): One proposition holds despite an expectation raised by the other; both may be true. Logical pattern: A holds despite B.
- exception (Expansion): Identify an item excluded from the scope of a statement. Logical pattern: A except B.
- temporal_after (Temporal): Identify the event that follows the event introduced by after or once. Logical pattern: main event after marked event (typical reading).

These annotations represent possible lexical discourse relations, not verified conclusions.
Consider these relationships when evaluating the abstract meaning of each text.
Do not assume that matching discourse relations necessarily imply matching abstract meanings. Do not select an answer solely based on connective similarity.
[END OF DISCOURSE RELATION ANALYSIS]
```

### CDPE_V1_EXTENDED (+524 token)

```text
[DISCOURSE RELATION ANALYSIS]
The following information was extracted using a deterministic rule-based NLP method (lexicon lookup of explicit connectives). Each connective is listed with all of its candidate relations; the method does not decide which one applies in context. Texts in which no connective was detected are not listed.

Option A:
- "but": contrast (Comparison) | concession (Comparison) | exception (Expansion) [ambiguous: 3 candidate relations, context decides]
- "once": temporal_after (Temporal) [this word often has non-connective uses; check the context; syntax: typically introduces a finite clause]

Candidate relation functions:
- contrast (Comparison): Compare A and B along a shared dimension; identify a difference, not necessarily negation. Logical pattern: A differs from B. Similar-function connectives (not in the texts): however, whereas, while, on the other hand. Opposed-function relations: similarity.
- concession (Comparison): One proposition holds despite an expectation raised by the other; both may be true. Logical pattern: A holds despite B. Similar-function connectives (not in the texts): although, though, even though, much as. Opposed-function relations: cause.
- exception (Expansion): Identify an item excluded from the scope of a statement. Logical pattern: A except B. Similar-function connectives (not in the texts): apart from, besides, without.
- temporal_after (Temporal): Identify the event that follows the event introduced by after or once. Logical pattern: main event after marked event (typical reading). Similar-function connectives (not in the texts): after, as soon as, the moment, the second. Opposed-function relations: temporal_before.

These annotations represent possible lexical discourse relations, not verified conclusions.
Consider these relationships when evaluating the abstract meaning of each text.
Do not assume that matching discourse relations necessarily imply matching abstract meanings. Do not select an answer solely based on connective similarity.
[END OF DISCOURSE RELATION ANALYSIS]
```

