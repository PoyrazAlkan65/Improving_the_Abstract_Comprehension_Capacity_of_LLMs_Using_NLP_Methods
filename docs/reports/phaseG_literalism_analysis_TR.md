# Faz G0.2 — Literalizm (yüzeysel benzerlik) analizi

Literalizm burada **kanıtlanmış bir mekanizma olarak değil, ölçülebilir bir hipotez olarak** ele alındı: "Modeller yanıldıklarında anlatıyla yüzeyde en çok örtüşen seçeneği tercih eder." Doğru cevap yalnız değerlendirmede kullanıldı; hesaplanan benzerlikler NLP yöntemlerine aktarılmadı.

## Ölçüler (hikâye × her seçenek)

token örtüşmesi (seçeneğin içerik tokenlarının hikâyede geçen payı) · lemma örtüşmesi · Jaccard (lemma) · TF-IDF kosinüs (IDF veri seti içinde, hikâye + seçenekler) · ortak adlandırılmış varlık sayısı · fiil / isim lemma örtüşmesi · bigram örtüşmesi. Birincil ölçü TF-IDF kosinüs; diğerleri sağlamlık için. Bütün görevler çoktan seçmeli. Q1'de ARN dışarıda kaldı, çünkü tek çeldirici olunca 'en benzer çeldirici' karşılaştırması tanımsız. ARN Q2'de yer alıyor.

## Q1 — Yanlış cevaplarda en benzer çeldirici daha sık mı seçiliyor?

Gözlenen: yanlış cevabın çeldiriciler arasında en yüksek benzerlikli seçenek olma oranı. Şans: eşitlikler dahil, çeldiriciler arasında rastgele seçimde beklenen oran. Fark için soru-kümeli bootstrap %95 GA.

| Kapsam | Yanlış cevap | Soru | En benzer seçildi | Şans | Fark (puan) [%95 GA] | Ort. yüzdelik sıra [%95 GA] (0,5 = şans) |
|---|---|---|---|---|---|---|
| Tümü (BB+MOR+ANB) | 368 | 129 | %46,2 | %42,3 | 3,8 [-4,1, 12,1] | 0,536 [0,473, 0,599] |
| BB | 61 | 22 | %59,0 | %60,7 | -1,6 [-14,6, 16,7] | 0,481 [0,390, 0,603] |
| MOR | 148 | 54 | %45,9 | %42,2 | 3,7 [-8,0, 17,4] | 0,530 [0,443, 0,623] |
| ANB | 159 | 53 | %41,5 | %35,4 | 6,1 [-6,2, 19,8] | 0,563 [0,449, 0,673] |

Model bazında (TF-IDF):

| Model | Yanlış | En benzer | Şans | Fark [%95 GA] |
|---|---|---|---|---|
| GPT-5.2 | 54 | %42,6 | %37,8 | 4,8 [-6,9, 17,1] |
| Opus-4.5 | 46 | %47,8 | %43,3 | 4,5 [-7,1, 17,2] |
| Gemini-2.5P | 61 | %49,2 | %42,6 | 6,6 [-4,4, 18,2] |
| Llama-4S | 92 | %46,7 | %43,7 | 3,1 [-5,2, 11,9] |
| Grok-4.7 | 31 | %38,7 | %35,2 | 3,5 [-12,1, 19,1] |
| R1 | 74 | %45,9 | %43,5 | 2,5 [-6,4, 11,8] |
| Grok-3 | 10 | %60,0 | %62,5 | -2,5 [-17,5, 17,5] |

Ölçü bazında (tümü):

| Ölçü | En benzer | Şans | Fark [%95 GA] |
|---|---|---|---|
| token_overlap | %51,6 | %48,1 | 3,5 [-4,3, 11,6] |
| lemma_overlap | %49,7 | %43,4 | 6,4 [-2,0, 15,2] |
| jaccard | %48,1 | %43,4 | 4,7 [-3,8, 12,9] |
| tfidf_cosine | %46,2 | %42,3 | 3,8 [-4,1, 12,1] |
| ne_overlap | %94,3 | %94,4 | -0,1 [-2,6, 2,4] |
| verb_overlap | %62,5 | %58,3 | 4,2 [-2,3, 11,3] |
| noun_overlap | %56,0 | %56,8 | -0,8 [-7,3, 5,8] |
| bigram_overlap | %63,3 | %63,9 | -0,5 [-6,2, 5,6] |

**Sonuç (Q1):** Yanlış cevaplar yüzeyde en benzer çeldiriciye şanstan yalnız 3–7 puan daha sık gidiyor ve bu fark hiçbir ölçüde, hiçbir veri setinde ya da modelde %95 GA'da sıfırdan ayrışmıyor. Kelime düzeyindeki yüzeysel benzerlik, ortak yanlış şıkların (G0.1'de yakınsama 0,87–0,90) **başlıca açıklaması değil**. Bu, Faz D'deki D12 ön kontrolüyle ('literalizm kelime düzeyinde değil') tutarlı.

## Q2 — Doğru cevabın göreli benzerliği düşükken hata artıyor mu?

Göreli benzerlik (marj) = sim(doğru) − max sim(çeldirici). Soru düzeyi hata oranı ile Spearman; ayrıca doğru cevabın en benzer seçenek olduğu / olmadığı sorulardaki hata oranı.

| Veri seti | Ölçü | ρ (marj, hata) | p | Hata: doğru en benzer (n) | Hata: doğru en benzer değil (n) |
|---|---|---|---|---|---|
| BB | tfidf_cosine | -0,124 | 0,221 | %5,6 (18) | %11,6 (82) |
| BB | lemma_overlap | -0,185 | 0,065 | %2,9 (17) | %12,0 (83) |
| ARN | tfidf_cosine | -0,175 | 0,081 | %14,6 (40) | %24,7 (60) |
| ARN | lemma_overlap | -0,163 | 0,105 | %17,1 (36) | %22,7 (64) |
| MOR | tfidf_cosine | -0,094 | 0,354 | %23,3 (15) | %24,9 (85) |
| MOR | lemma_overlap | -0,052 | 0,611 | %28,7 (18) | %23,8 (82) |
| ANB | tfidf_cosine | -0,080 | 0,431 | %23,0 (37) | %31,5 (63) |
| ANB | lemma_overlap | -0,140 | 0,164 | %24,0 (43) | %31,6 (57) |
| Tümü | tfidf_cosine | -0,123 | 0,014 | %17,1 (110) | %22,5 (290) |
| Tümü | lemma_overlap | -0,101 | 0,044 | %19,4 (114) | %21,7 (286) |

**Sonuç (Q2):** Yön tutarlı ama etki küçük. Havuzlanmış veride doğru cevabın göreli benzerliği azaldıkça hata hafifçe artıyor (TF-IDF ρ = −0,12, p = 0,014; doğru en benzer olduğunda hata %17,1, değilken %22,5). Etki tek tek veri setlerinde anlamlı değil (yalnız ARN'de Jaccard p = 0,043, düzeltmesiz). MORABLES'ta hiç yok.

## Q3 — NER / NER+W2V yüzeysel benzerlik eğilimini artırıyor mu?

| Çalıştırma | Hedef | Prompt | Doğruluk | Doğruluk (doğru en benzer DEĞİL) | Yanlışta en benzer çeldirici | Şans |
|---|---|---|---|---|---|---|
| analobench_v1_choices_2026-12-02 | choices | original | %71,7 | %68,5 | %41,5 | %35,4 |
| analobench_v1_choices_2026-12-02 | choices | ner | %69,0 | %66,1 | %42,4 | %35,6 |
| analobench_v1_choices_2026-12-02 | choices | nerw2v | %67,7 | %63,2 | %46,2 | %35,5 |
| analobench_v2_question_2026-12-02 | question | original | %70,5 | %67,2 | %44,5 | %35,8 |
| analobench_v2_question_2026-12-02 | question | ner | %70,7 | %66,1 | %43,5 | %35,4 |
| analobench_v2_question_2026-12-02 | question | nerw2v | %70,2 | %65,6 | %41,8 | %35,4 |
| arn_v1_2026-12-02 | question | original | %79,3 | %75,3 | — | — |
| arn_v1_2026-12-02 | question | ner | %79,0 | %75,0 | — | — |
| arn_v1_2026-12-02 | question | nerw2v | %79,3 | %74,2 | — | — |
| arn_v2_choices_2026-12-02 | choices | original | %80,5 | %77,2 | — | — |
| arn_v2_choices_2026-12-02 | choices | ner | %79,2 | %75,8 | — | — |
| arn_v2_choices_2026-12-02 | choices | nerw2v | %78,3 | %73,1 | — | — |
| morables_v1_choices_2026-12-02 | choices | original | %75,3 | %75,1 | %45,9 | %42,2 |
| morables_v1_choices_2026-12-02 | choices | ner | %75,2 | %75,7 | %45,0 | %42,6 |
| morables_v1_choices_2026-12-02 | choices | nerw2v | %73,8 | %73,7 | %48,1 | %43,8 |
| morables_v2_question_2026-12-02 | question | original | %74,7 | %74,7 | %45,4 | %42,3 |
| morables_v2_question_2026-12-02 | question | ner | %74,5 | %73,9 | %45,1 | %42,2 |
| morables_v2_question_2026-12-02 | question | nerw2v | %74,3 | %73,9 | %45,5 | %43,0 |
| v1_bigbench_2026-04 | question | original | %89,5 | %88,4 | %59,0 | %60,7 |
| v1_bigbench_2026-04 | question | ner | %89,8 | %88,8 | %55,9 | %58,1 |
| v1_bigbench_2026-04 | question | nerw2v | %89,3 | %87,6 | %56,5 | %57,7 |

**Sonuç (Q3):** Tek tutarlı örüntü AnaloBench **seçenek** zenginleştirmesinde (v1) var. NER+W2V burada doğruluğu %71,7'den %67,7'ye düşürürken yanlış cevapların en benzer çeldiriciye gitme oranını %41,5'ten %46,2'ye çıkarıyor. Seçeneklere eklenen GloVe komşu kelimeleri yüzey örtüşmesini yapay olarak artırıyor olabilir. Soru zenginleştirmesinde (v2) ve diğer veri setlerinde benzer bir kayma yok. Tek çalıştırma çifti olduğundan bu bir hipotezdir.

## MORABLES çeldirici sınıfları (yalnız değerlendirme amaçlı meta)

`choice_classes` ile doğru şık hizalaması: 100/100 soruda 'ground_truth' doğru harfte.

| Çeldirici sınıfı | Yanlış cevap sayısı (6 model) | Ort. TF-IDF benzerliği |
|---|---|---|
| partial_story | 64 | 0,0178 |
| based_on_adjectives | 53 | 0,0305 |
| injected_adjectives | 24 | 0,0385 |
| similar_characters | 7 | 0,0103 |
| ground_truth (doğru) | — | 0,0251 |

MORABLES yanlışlarının %79'u 'partial_story' (64) ve 'based_on_adjectives' (53) çeldiricilerinde. Ancak partial_story derslerinin hikâyeyle TF-IDF benzerliği doğru dersten bile DÜŞÜK (0,018 / 0,025). Bu çeldiriciler kelime paylaşarak değil, **hikâyenin bir alt olayını / karakter sıfatını ders gibi sunarak** çekiyor. Literalizm varsa kelime düzeyinde değil, **olay / öz düzeyinde** (S1: kısmi olaydan ders çıkarma).

## Genel değerlendirme

1. Kelime düzeyindeki literalizm hipotezi bu veride **desteklenmedi** (Q1). Yalnız küçük, havuzlanmış bir eğilim var (Q2).
2. Ortak yanlış şıklar güçlü (G0.1), ama yüzeysel örtüşmeyle açıklanmıyor. Olası açıklamalar: (a) olay düzeyinde kısmi okuma (MORABLES partial_story), (b) etiket belirsizliği (19 şüpheli etiket), (c) modeller arası ortak öğrenilmiş öncül. Bu üçü bu veriyle ayrıştırılamaz.
3. Yöntem tasarımına sonuç: yüzey kelimeyi bastıran (D17) ya da örtüşmeyi işaretleyen (D12) yöntemlerin etkisi sınırlı beklenmeli. Olay yapısını görünür kılan (D18/D21/D22) ve yapısal soyutlama yapan yöntemler hipotez açısından daha tutarlı, ama bu da kanıt değil, beklentidir.
