# 4. Bulgular (4.7–4.9)

9 paragraf, 513 kelime. Kaynak: `Tez_Akademik.docx`

## 1. ChatGPT istemi

```text
Sen Türkçe akademik yazım konusunda deneyimli bir tez editörüsün. Aşağıda bir yüksek lisans tezinin "4. Bulgular (4.7–4.9)" bölümü var.
Tez: Büyük Dil Modellerinin Soyut Konuşma Anlama Yeteneğinin Doğal Dil İşleme Yöntemleri ile İyileştirilmesinin Karşılaştırmalı Analizi.
Son metni ben kendi cümlelerimle yazacağım; senden dil önerisi ve gerekçe istiyorum.

Her paragraf için [kimlik] vererek şunları yaz:
1. Dil ve anlatım sorunları (belirsiz özne, uzun cümle, tekrar, çeviri kokan ifade, kopuk geçiş).
2. Daha açık ve akademik bir anlatım önerisi.
3. Önerinin anlamı değiştirebileceği yer varsa uyarı.

Değiştirme kuralları:
- Sayıları, yüzdeleri, güven aralıklarını, p değerlerini ve atıfları aynen koru. Ondalık ayırıcı noktadır (0.4).
- Yeni bilgi, yorum, sonuç veya kaynak ekleme. Emin olmadığın yeri soru olarak yaz.
- İddianın gücünü değiştirme: "anlamlı bir artış saptanmamıştır" ifadesi "etkisizdir" veya "etkilidir" olamaz.
- Yöntem kodları (B00, C01, D04–D27, X01, CDPE) ve faz adları aynen kalır.
- Terimler: istem, temel istem, yanıt, doğruluk, puan, çeldirici, gürültü tabanı, anlatı, DDİ, BDM. "Cevap", "prompt", "tablo" kullanma; "çizelge" kullan.
- Edilgen ve nesnel anlatım kullan; "ben/biz" kullanma. Süslü ve abartılı ifadelerden kaçın.
- Şekil ve çizelge başlıkları ile çizelge içerikleri yalnız bağlam içindir, onları yeniden yazma.

Bu bölüme özel:
- Yalnız sonucu sunan cümleleri koru; yorum içeren cümle görürsen Tartışma'ya taşınması için işaretle.
- Şekil veya çizelgedeki sayıların metinde gereksiz tekrarlandığı yerleri göster.
- Karşılaştırmanın hangi gruplar arasında yapıldığı belirsizse soru olarak yaz.
- Önceden kayıtlı hipotez sonuçları ile betimsel (keşifsel) sonuçların ayrımını koru.
```

## 2. Mevcut metin

### 4.7 Faz G0: Mevcut Yanıtlar Üzerinde Tarihsel Analizler

**[4.7-P1]** Modellerin aynı seçenekte ne ölçüde birleştiğini belirlemek amacıyla ana verideki 12600 yanıt yeniden incelenmiştir. Modeller arası uyuşma katsayısı (Fleiss κ) BIG-bench’te 0.88, ARN’de 0.75, AnaloBench’te 0.74 ve MORABLES’ta 0.71 olarak hesaplanmıştır. Birden fazla modelin yanlış yanıtladığı sorularda en sık seçilen çeldiricinin yanlış yanıtlar içindeki payı 0.87 ile 0.90 arasında değişmiştir. Rastlantısal seçimde beklenen pay ise 0.54 ile 0.60 arasındadır (Şekil 4.8). Her soruda tek çeldirici bulunduğu için ARN bu ikinci analize alınmamıştır.

> *Şekil 4.8 Yanlış yanıtların tek bir yanlış seçenekte toplanma oranı: gözlenen ve şans beklentisi*

**[4.7-P2]** Literalizm. Sözcük benzerliği terim sıklığı–ters belge sıklığı (TF-IDF) ile ölçüldüğünde, anlatıya en çok benzeyen çeldiricinin yanlış yanıtlar içindeki payı beklenen değerin +3.8 [−4.1, 12.1] puan üzerinde bulunmuştur. Lemma, Jaccard ve bigram ölçülerinde de istatistiksel olarak anlamlı bir fark saptanmamıştır. MORABLES’taki yanlış yanıtların %79’unda partial_story (64) veya based_on_adjectives (53) çeldiricileri seçilmiştir. Anlatıyla sözcük düzeyindeki benzerlik partial_story çeldiricisinde doğru derse göre daha düşük bulunmuştur (sırasıyla 0.018 ve 0.025).

**[4.7-P3]** Anlatı öznitelikleri. Anlatı uzunluğu, olay sayısı, olumsuzluk, karşıtlık, zaman işaretleri ve bağımlılık derinliğini de içeren 14 öznitelik ile soruların hata oranları arasındaki ilişkiler incelenmiştir. Sınanan 70 ilişkinin hiçbiri Holm düzeltmesinden sonra istatistiksel olarak anlamlı bulunmamıştır.

**[4.7-P4]** Güç. Güç analizinde 35 soru × 3 model için %80 güçle saptanabilecek en küçük etki (MDE80), zor soru havuzunda 8.4 puan, tüm soru havuzunda 6.3 puan olarak hesaplanmıştır.

### 4.8 Faz G1 ve G2: Hedefli Anlatı Yöntemleri

**[4.8-P1]** Faz G’de önceden kaydedilen hipotezler doğrultusunda amaç–sonuç (D18), kırılma noktası (D19), durum geçişi (D21) ve ilişkisel soyutlama (D22) yöntemleri sınanmıştır. Belirli bir yapıyı hedeflemeyen kontrol koşulu (D24) ve her soru için tek yöntem seçen uyarlanabilir yönlendirme (D25) de değerlendirilmiştir. G1’de zor 35 soru, G2’de ise daha önce kullanılmamış ve zorluk düzeyine göre dengelenmiş 43 soru kullanılmıştır (Şekil 4.9).

> *Şekil 4.9 Faz G1 ve G2'de hedefli yöntemlerin B00'a göre doğruluk farkı ve %95 güven aralığı*

**[4.8-P2]** G1’de B00 doğruluğu %4.8 olarak ölçülmüştür. Doğruluk farkları −1.9 (D19, D21, D22) ile +1.0 (D25, D24) puan arasında değişmiştir. Hedefli yöntemlerle kontrol koşulu D24 arasında fark gözlenmemiştir. G2’nin birincil hipotezi (H1: D25 > B00) desteklenmemiştir. Bu karşılaştırmada Δ −0.8 [−5.4, 4.7] puan olarak hesaplanmış, 6 yanıt düzelirken 7 yanıt bozulmuştur. G2’de D22 için fark +2.3 [−2.3, 7.0] puandır. MORABLES alt grubunda betimsel olarak +10.0 puanlık fark gözlenmiştir (n = 30). G2 sonuçları zorluk düzeyine göre Çizelge 4.3’te sunulmuştur.

> *Çizelge 4.3 G2'de zorluk bandına göre B00 ve yöntem doğruluğu (%) ve farkı (puan)*

| Yöntem | Kolay | Orta | Zor |
| --- | --- | --- | --- |
| D25 | 93.8 → 95.8 (+2.1) | 52.1 → 45.8 (−6.2) | 18.2 → 21.2 (+3.0) |
| D18 | 93.8 → 91.7 (−2.1) | 52.1 → 47.9 (−4.2) | 18.2 → 27.3 (+9.1) |
| D22 | 93.8 → 95.8 (+2.1) | 52.1 → 56.2 (+4.2) | 18.2 → 18.2 (0.0) |

### 4.9 Faz G3: D22'nin Bağımsız ve Önceden Kayıtlı Doğrulaması

**[4.9-P1]** G2’de öne çıkan D22, önceki deneylerde kullanılmamış 152 soruda yeniden değerlendirilmiştir. Soruların 50’si ARN’den, 90’ı MORABLES’tan, 12’si AnaloBench’ten seçilmiştir. Üç modelin her birine aynı sorular B00 ve D22 ile ayrı ayrı yöneltilmiştir. Toplam 912 çağrıdan elde edilen bulgular, önceden kaydedilen iki hipotezden hiçbirini desteklememiştir (Çizelge 4.4).

> *Çizelge 4.4 G3 önceden kayıtlı hipotezlerinin sonuçları*

| Hipotez | n | B00 → D22 (%) | Δ [%95 GA] | Düzelen / bozulan | Holm p |
| --- | --- | --- | --- | --- | --- |
| H1: bütün sorular | 456 | 75.7 → 76.1 | +0.4 [−1.5, 2.4] | 10 / 8 | 1.0 |
| H2: MORABLES | 270 | 78.5 → 78.5 | 0.0 [−1.9, 2.2] | 4 / 4 | 1.0 |

**[4.9-P2]** B00 ve D22 ile elde edilen 456 yanıt çiftinin 337’sinde her iki yanıt da doğru, 101’inde her iki yanıt da yanlıştır. D22 ile 10 yanlış yanıt düzelmiş, 8 doğru yanıt bozulmuştur (Şekil 4.10). D22’nin ilişki belirlediği 82 soruda (246 çift) doğruluk farkı +0.8 [−2.0, 4.1] puan, istemin B00 ile aynı kaldığı 70 soruda (210 çift) ise 0.0 [−2.9, 2.4] puandır. Duyarlılık analizlerinde 300007 numaralı soru dışlandığında fark 0.0 [−2.0, 1.8] puan, ana veriyle metin örtüşmesi bulunan 17 soru dışlandığında ise −0.2 [−2.2, 1.7] puan olarak hesaplanmıştır. G2 ve G3 verileri birlikte değerlendirildiğinde betimsel doğruluk farkı +0.9 [−1.0, 2.7] puandır.

**[4.9-P3]** Model bazındaki keşifsel incelemede, D22 ile B00 arasındaki doğruluk farkının %95 güven aralığı 35 zor soruluk G1’de, 43 soruluk G2’de ve 152 soruluk G3’te üç modelin tümünde sıfırı içermiştir (Çizelge 4.5).

> *Çizelge 4.5 D22’nin G1–G3 aşamalarında model bazındaki sonuçları*

| Aşama | Model | Soru | Doğru yanıt (B00 → D22) | Düzelen / bozulan | Δ [%95 GA] |
| --- | --- | --- | --- | --- | --- |
| G1 (zor sorular) | GPT-5.2 | 35 | 1 → 1 | 1 / 1 | 0.0 [−8.6, 8.6] |
| G1 (zor sorular) | Llama-4-Scout | 35 | 2 → 1 | 1 / 2 | −2.9 [−14.3, 5.7] |
| G1 (zor sorular) | DeepSeek-R1 | 35 | 2 → 1 | 0 / 1 | −2.9 [−8.6, 0.0] |
| G2 | GPT-5.2 | 43 | 30 → 29 | 1 / 2 | −2.3 [−11.6, 4.7] |
| G2 | Llama-4-Scout | 43 | 23 → 24 | 2 / 1 | +2.3 [−4.7, 11.6] |
| G2 | DeepSeek-R1 | 43 | 23 → 26 | 6 / 3 | +7.0 [−7.0, 20.9] |
| G3 | GPT-5.2 | 152 | 122 → 123 | 3 / 2 | +0.7 [−2.0, 3.3] |
| G3 | Llama-4-Scout | 152 | 105 → 106 | 5 / 4 | +0.7 [−3.3, 4.6] |
| G3 | DeepSeek-R1 | 152 | 118 → 118 | 2 / 2 | 0.0 [−2.6, 2.6] |

> *Şekil 4.10 G3: (a) alt gruplarda ve duyarlılık analizlerinde doğruluk farkı, (b) B00 → D22 yanıt geçişleri*

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| 4.7-P1 | 12600, 0.88, 0.75, 0.74, 0.71, 0.87, 0.90, 0.54, 0.60, 4.8 | – |
| 4.7-P2 | +3.8, −4.1, 12.1, %79, 64, 53, 0.018, 0.025 | – |
| 4.7-P3 | 14, 70 | – |
| 4.7-P4 | 35, 3, %80, 8.4, 6.3 | – |
| 4.8-P1 | 35, 43, 4.9 | – |
| 4.8-P2 | %4.8, −1.9, +1.0, −0.8, −5.4, 4.7, 6, 7, +2.3, −2.3, 7.0, +10.0, 30, 4.3 | – |
| 4.9-P1 | 152, 50, 90, 12, 912, 4.4 | – |
| 4.9-P2 | 456, 337, 101, 10, 8, 4.10, 82, 246, +0.8, −2.0, 4.1, 70, 210, 0.0, −2.9, 2.4, 300007, 0.0, −2.0, 1.8, 17, −0.2, −2.2, 1.7, +0.9, −1.0, 2.7 | – |
| 4.9-P3 | %95, 35, 43, 152, 4.5 | – |

## 4. Benim metnim

### 4.7 Faz G0: Mevcut Yanıtlar Üzerinde Tarihsel Analizler

**[4.7-P1]** Modellerin aynı seçenekte ne ölçüde birleştiğini belirlemek amacıyla ana verideki 12600 yanıt yeniden incelenmiştir. Modeller arası uyuşma katsayısı (Fleiss κ) BIG-bench’te 0.88, ARN’de 0.75, AnaloBench’te 0.74 ve MORABLES’ta 0.71 olarak hesaplanmıştır. Birden fazla modelin yanlış yanıtladığı sorularda en sık seçilen çeldiricinin yanlış yanıtlar içindeki payı 0.87 ile 0.90 arasında değişmiştir. Rastlantısal seçimde beklenen pay ise 0.54 ile 0.60 arasındadır (Şekil 4.8). Her soruda tek çeldirici bulunduğu için ARN bu ikinci analize alınmamıştır.


**[4.7-P2]** **Literalizm.** Sözcük benzerliği terim sıklığı–ters belge sıklığı (TF-IDF) ile ölçüldüğünde, anlatıya en çok benzeyen çeldiricinin yanlış yanıtlar içindeki payı beklenen değerin +3.8 [−4.1, 12.1] puan üzerinde bulunmuştur. Lemma, Jaccard ve bigram ölçülerinde de istatistiksel olarak anlamlı bir fark saptanmamıştır. MORABLES’taki yanlış yanıtların %79’unda partial_story (64) veya based_on_adjectives (53) çeldiricileri seçilmiştir. Anlatıyla sözcük düzeyindeki benzerlik partial_story çeldiricisinde doğru derse göre daha düşük bulunmuştur (sırasıyla 0.018 ve 0.025).


**[4.7-P3]** **Anlatı öznitelikleri.** Anlatı uzunluğu, olay sayısı, olumsuzluk, karşıtlık, zaman işaretleri ve bağımlılık derinliğini de içeren 14 öznitelik ile soruların hata oranları arasındaki ilişkiler incelenmiştir. Sınanan 70 ilişkinin hiçbiri Holm düzeltmesinden sonra istatistiksel olarak anlamlı bulunmamıştır.


**[4.7-P4]** **Güç.** Güç analizinde 35 soru × 3 model için %80 güçle saptanabilecek en küçük etki (MDE80), zor soru havuzunda 8.4 puan, tüm soru havuzunda 6.3 puan olarak hesaplanmıştır.


### 4.8 Faz G1 ve G2: Hedefli Anlatı Yöntemleri

**[4.8-P1]** Faz G’de önceden kaydedilen hipotezler doğrultusunda amaç–sonuç (D18), kırılma noktası (D19), durum geçişi (D21) ve ilişkisel soyutlama (D22) yöntemleri sınanmıştır. Belirli bir yapıyı hedeflemeyen kontrol koşulu (D24) ve her soru için tek yöntem seçen uyarlanabilir yönlendirme (D25) de değerlendirilmiştir. G1’de zor 35 soru, G2’de ise daha önce kullanılmamış ve zorluk düzeyine göre dengelenmiş 43 soru kullanılmıştır (Şekil 4.9).


**[4.8-P2]** G1’de B00 doğruluğu %4.8 olarak ölçülmüştür. Doğruluk farkları −1.9 (D19, D21, D22) ile +1.0 (D25, D24) puan arasında değişmiştir. Hedefli yöntemlerle kontrol koşulu D24 arasında fark gözlenmemiştir. G2’nin birincil hipotezi (H1: D25 > B00) desteklenmemiştir. Bu karşılaştırmada Δ −0.8 [−5.4, 4.7] puan olarak hesaplanmış, 6 yanıt düzelirken 7 yanıt bozulmuştur. G2’de D22 için fark +2.3 [−2.3, 7.0] puandır. MORABLES alt grubunda betimsel olarak +10.0 puanlık fark gözlenmiştir (n = 30). G2 sonuçları zorluk düzeyine göre Çizelge 4.3’te sunulmuştur.


### 4.9 Faz G3: D22'nin Bağımsız ve Önceden Kayıtlı Doğrulaması

**[4.9-P1]** G2’de öne çıkan D22, önceki deneylerde kullanılmamış 152 soruda yeniden değerlendirilmiştir. Soruların 50’si ARN’den, 90’ı MORABLES’tan, 12’si AnaloBench’ten seçilmiştir. Üç modelin her birine aynı sorular B00 ve D22 ile ayrı ayrı yöneltilmiştir. Toplam 912 çağrıdan elde edilen bulgular, önceden kaydedilen iki hipotezden hiçbirini desteklememiştir (Çizelge 4.4).


**[4.9-P2]** B00 ve D22 ile elde edilen 456 yanıt çiftinin 337’sinde her iki yanıt da doğru, 101’inde her iki yanıt da yanlıştır. D22 ile 10 yanlış yanıt düzelmiş, 8 doğru yanıt bozulmuştur (Şekil 4.10). D22’nin ilişki belirlediği 82 soruda (246 çift) doğruluk farkı +0.8 [−2.0, 4.1] puan, istemin B00 ile aynı kaldığı 70 soruda (210 çift) ise 0.0 [−2.9, 2.4] puandır. Duyarlılık analizlerinde 300007 numaralı soru dışlandığında fark 0.0 [−2.0, 1.8] puan, ana veriyle metin örtüşmesi bulunan 17 soru dışlandığında ise −0.2 [−2.2, 1.7] puan olarak hesaplanmıştır. G2 ve G3 verileri birlikte değerlendirildiğinde betimsel doğruluk farkı +0.9 [−1.0, 2.7] puandır.

**[4.9-P3]** Model bazındaki keşifsel incelemede, D22 ile B00 arasındaki doğruluk farkının %95 güven aralığı 35 zor soruluk G1’de, 43 soruluk G2’de ve 152 soruluk G3’te üç modelin tümünde sıfırı içermiştir (Çizelge 4.5).
