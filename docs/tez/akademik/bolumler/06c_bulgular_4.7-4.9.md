# 4. Bulgular (4.7–4.9)

9 paragraf, 571 kelime. Kaynak: `Tez_Akademik.docx`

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
- Yöntem ve deney adları (ör. temel istem, ilişkisel soyutlama, doğrulama deneyi) aynen kalır; eş anlamlısını kullanma.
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

### 4.7 Geçmiş Yanıtların Analizi

**[4.7-P1]** Modellerin aynı seçenekte ne ölçüde birleştiğini belirlemek amacıyla ana verideki 12600 yanıt yeniden incelenmiştir. Modeller arası uyuşma katsayısı (Fleiss κ) BIG-bench’te 0.88, ARN’de 0.75, AnaloBench’te 0.74 ve MORABLES’ta 0.71 olarak hesaplanmıştır. Birden fazla modelin yanlış yanıtladığı sorularda en sık seçilen çeldiricinin yanlış yanıtlar içindeki payı 0.87 ile 0.90 arasında değişmiştir. Rastlantısal seçimde beklenen pay ise 0.54 ile 0.60 arasındadır (Şekil 4.8). Her soruda tek çeldirici bulunduğu için ARN bu ikinci analize alınmamıştır.

> *Şekil 4.8 Yanlış yanıtların tek bir yanlış seçenekte toplanma oranı: gözlenen ve şans beklentisi*

**[4.7-P2]** Literalizm. Sözcük benzerliği terim sıklığı–ters belge sıklığı (TF-IDF) ile ölçüldüğünde, anlatıya en çok benzeyen çeldiricinin yanlış yanıtlar içindeki payı beklenen değerin +3.8 [−4.1, 12.1] puan üzerinde bulunmuştur. Lemma, Jaccard ve bigram ölçülerinde de istatistiksel olarak anlamlı bir fark saptanmamıştır. MORABLES’taki yanlış yanıtların %79’unda partial_story (64) veya based_on_adjectives (53) çeldiricileri seçilmiştir. Anlatıyla sözcük düzeyindeki benzerlik partial_story çeldiricisinde doğru derse göre daha düşük bulunmuştur (sırasıyla 0.018 ve 0.025).

**[4.7-P3]** Anlatı öznitelikleri. Anlatı uzunluğu, olay sayısı, olumsuzluk, karşıtlık, zaman işaretleri ve bağımlılık derinliğini de içeren 14 öznitelik ile soruların hata oranları arasındaki ilişkiler incelenmiştir. Sınanan 70 ilişkinin hiçbiri Holm düzeltmesinden sonra istatistiksel olarak anlamlı bulunmamıştır.

**[4.7-P4]** Güç. Güç analizinde 35 soru × 3 model için %80 güçle saptanabilecek en küçük etki (MDE80), zor soru havuzunda 8.4 puan, tüm soru havuzunda 6.3 puan olarak hesaplanmıştır.

### 4.8 Zor Soru ve Dengeli Soru Deneyleri: Hedefli Anlatı Yöntemleri

**[4.8-P1]** Önceden kaydedilen hipotezler doğrultusunda amaç–sonuç, kırılma noktası, durum geçişi ve ilişkisel soyutlama yöntemleri iki deneyde sınanmıştır. Belirli bir yapıyı hedeflemeyen hedefsiz kontrol koşulu ve her soru için tek yöntem seçen uyarlanabilir yönlendirme yöntemi de değerlendirilmiştir. Zor soru deneyinde 35 zor soru, dengeli soru deneyinde ise daha önce kullanılmamış ve zorluk düzeyine göre dengelenmiş 43 soru kullanılmıştır (Şekil 4.9).

> *Şekil 4.9 Zor soru ve dengeli soru deneylerinde hedefli yöntemlerin temel isteme göre doğruluk farkı ve %95 güven aralığı*

**[4.8-P2]** Zor soru deneyinde temel istemin doğruluğu %4.8 olarak ölçülmüştür. Doğruluk farkları −1.9 (kırılma noktası, durum geçişi, ilişkisel soyutlama) ile +1.0 (uyarlanabilir yönlendirme, hedefsiz kontrol) puan arasında değişmiştir. Hedefli yöntemlerle hedefsiz kontrol arasında belirgin bir fark gözlenmemiştir. Dengeli soru deneyinin birincil hipotezi, uyarlanabilir yönlendirmenin temel istemden daha yüksek doğruluk sağlayacağı yönündedir. Bu hipotez desteklenmemiştir. Bu karşılaştırmada Δ −0.8 [−5.4, 4.7] puan olarak hesaplanmış, 6 yanıt düzelirken 7 yanıt bozulmuştur. Aynı deneyde ilişkisel soyutlama için fark +2.3 [−2.3, 7.0] puandır. MORABLES alt grubunda betimsel olarak +10.0 puanlık fark gözlenmiştir (n = 30). Sonuçlar zorluk düzeyine göre Çizelge 4.3’te sunulmuştur.

> *Çizelge 4.3 Dengeli soru deneyinde zorluk düzeyine göre temel istem ve yöntem doğruluğu (%) ve farkı (puan)*

| Yöntem | Kolay | Orta | Zor |
| --- | --- | --- | --- |
| Uyarlanabilir yönlendirme | 93.8 → 95.8 (+2.1) | 52.1 → 45.8 (−6.2) | 18.2 → 21.2 (+3.0) |
| Amaç–sonuç | 93.8 → 91.7 (−2.1) | 52.1 → 47.9 (−4.2) | 18.2 → 27.3 (+9.1) |
| İlişkisel soyutlama | 93.8 → 95.8 (+2.1) | 52.1 → 56.2 (+4.2) | 18.2 → 18.2 (0.0) |

### 4.9 Doğrulama Deneyi: İlişkisel Soyutlamanın Yeni Sorularda Sınanması

**[4.9-P1]** Dengeli soru deneyinde öne çıkan ilişkisel soyutlama, önceki deneylerde kullanılmamış 152 soruda yeniden değerlendirilmiştir. Soruların 50’si ARN’den, 90’ı MORABLES’tan, 12’si AnaloBench’ten seçilmiştir. Üç modelin her birine aynı sorular temel istemle ve ilişkisel soyutlamayla ayrı ayrı yöneltilmiştir. Toplam 912 çağrıdan elde edilen bulgular, önceden kaydedilen iki hipotezden hiçbirini desteklememiştir (Çizelge 4.4).

> *Çizelge 4.4 Doğrulama deneyinin önceden kayıtlı hipotezlerine ilişkin sonuçları*

| Hipotez | n | Temel istem → yöntem (%) | Δ [%95 GA] | Düzelen / bozulan | Holm p |
| --- | --- | --- | --- | --- | --- |
| 1. Bütün sorular | 456 | 75.7 → 76.1 | +0.4 [−1.5, 2.4] | 10 / 8 | 1.0 |
| 2. MORABLES | 270 | 78.5 → 78.5 | 0.0 [−1.9, 2.2] | 4 / 4 | 1.0 |

**[4.9-P2]** İki koşulda elde edilen 456 yanıt çiftinin 337’sinde her iki yanıt da doğru, 101’inde her iki yanıt da yanlıştır. İlişkisel soyutlamayla 10 yanlış yanıt düzelmiş, 8 doğru yanıt bozulmuştur (Şekil 4.10). Yöntemin ilişki belirlediği 82 soruda (246 çift) doğruluk farkı +0.8 [−2.0, 4.1] puan, istemin temel istemle aynı kaldığı 70 soruda (210 çift) ise 0.0 [−2.9, 2.4] puandır. Duyarlılık analizlerinde, sonucu en çok etkileyen soru (300007 numaralı AnaloBench sorusu) dışlandığında fark 0.0 [−2.0, 1.8] puandır. Ana havuzla anlatı metni düzeyinde örtüşen 17 soru dışlandığında fark −0.2 [−2.2, 1.7], ortak çeldirici metinler de dahil olmak üzere herhangi bir örtüşmesi bulunan 66 soru dışlandığında −1.6 [−4.7, 1.2] puan olarak hesaplanmıştır. Bu analizlerin tümünde güven aralığı sıfırı içermektedir. Dengeli soru ve doğrulama deneylerinin verileri birlikte değerlendirildiğinde betimsel doğruluk farkı +0.9 [−1.0, 2.7] puandır.

**[4.9-P3]** Model bazındaki keşifsel incelemede, ilişkisel soyutlama ile temel istem arasındaki doğruluk farkının %95 güven aralığı zor soru deneyinin 35, dengeli soru deneyinin 43 ve doğrulama deneyinin 152 sorusunda üç modelin tümünde sıfırı içermiştir (Çizelge 4.5).

> *Çizelge 4.5 İlişkisel soyutlamanın üç deneyde model bazındaki sonuçları*

| Deney | Model | Soru | Doğru yanıt (temel istem → yöntem) | Düzelen / bozulan | Δ [%95 GA] |
| --- | --- | --- | --- | --- | --- |
| Zor soru | GPT-5.2 | 35 | 1 → 1 | 1 / 1 | 0.0 [−8.6, 8.6] |
| Zor soru | Llama-4-Scout | 35 | 2 → 1 | 1 / 2 | −2.9 [−14.3, 5.7] |
| Zor soru | DeepSeek-R1 | 35 | 2 → 1 | 0 / 1 | −2.9 [−8.6, 0.0] |
| Dengeli soru | GPT-5.2 | 43 | 30 → 29 | 1 / 2 | −2.3 [−11.6, 4.7] |
| Dengeli soru | Llama-4-Scout | 43 | 23 → 24 | 2 / 1 | +2.3 [−4.7, 11.6] |
| Dengeli soru | DeepSeek-R1 | 43 | 23 → 26 | 6 / 3 | +7.0 [−7.0, 20.9] |
| Doğrulama | GPT-5.2 | 152 | 122 → 123 | 3 / 2 | +0.7 [−2.0, 3.3] |
| Doğrulama | Llama-4-Scout | 152 | 105 → 106 | 5 / 4 | +0.7 [−3.3, 4.6] |
| Doğrulama | DeepSeek-R1 | 152 | 118 → 118 | 2 / 2 | 0.0 [−2.6, 2.6] |

> *Şekil 4.10 Doğrulama deneyi: (a) alt gruplarda ve duyarlılık analizlerinde doğruluk farkı, (b) temel istemden ilişkisel soyutlamaya yanıt geçişleri*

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
| 4.9-P2 | 456, 337, 101, 10, 8, 4.10, 82, 246, +0.8, −2.0, 4.1, 70, 210, 0.0, −2.9, 2.4, 300007, 0.0, −2.0, 1.8, 17, −0.2, −2.2, 1.7, 66, −1.6, −4.7, 1.2, +0.9, −1.0, 2.7 | – |
| 4.9-P3 | %95, 35, 43, 152, 4.5 | – |

## 4. Benim metnim

### 4.7 Geçmiş Yanıtların Analizi

**[4.7-P1]** Modellerin aynı seçenekte ne ölçüde birleştiğini belirlemek amacıyla ana verideki 12600 yanıt yeniden incelenmiştir. Modeller arası uyuşma katsayısı (Fleiss κ) BIG-bench’te 0.88, ARN’de 0.75, AnaloBench’te 0.74 ve MORABLES’ta 0.71 olarak hesaplanmıştır. Birden fazla modelin yanlış yanıtladığı sorularda en sık seçilen çeldiricinin yanlış yanıtlar içindeki payı 0.87 ile 0.90 arasında değişmiştir. Rastlantısal seçimde beklenen pay ise 0.54 ile 0.60 arasındadır (Şekil 4.8). Her soruda tek çeldirici bulunduğu için ARN bu ikinci analize alınmamıştır.


**[4.7-P2]** **Literalizm.** Sözcük benzerliği terim sıklığı–ters belge sıklığı (TF-IDF) ile ölçüldüğünde, anlatıya en çok benzeyen çeldiricinin yanlış yanıtlar içindeki payı beklenen değerin +3.8 [−4.1, 12.1] puan üzerinde bulunmuştur. Lemma, Jaccard ve bigram ölçülerinde de istatistiksel olarak anlamlı bir fark saptanmamıştır. MORABLES’taki yanlış yanıtların %79’unda partial_story (64) veya based_on_adjectives (53) çeldiricileri seçilmiştir. Anlatıyla sözcük düzeyindeki benzerlik partial_story çeldiricisinde doğru derse göre daha düşük bulunmuştur (sırasıyla 0.018 ve 0.025).


**[4.7-P3]** **Anlatı öznitelikleri.** Anlatı uzunluğu, olay sayısı, olumsuzluk, karşıtlık, zaman işaretleri ve bağımlılık derinliğini de içeren 14 öznitelik ile soruların hata oranları arasındaki ilişkiler incelenmiştir. Sınanan 70 ilişkinin hiçbiri Holm düzeltmesinden sonra istatistiksel olarak anlamlı bulunmamıştır.


**[4.7-P4]** **Güç.** Güç analizinde 35 soru × 3 model için %80 güçle saptanabilecek en küçük etki (MDE80), zor soru havuzunda 8.4 puan, tüm soru havuzunda 6.3 puan olarak hesaplanmıştır.


### 4.8 Zor Soru ve Dengeli Soru Deneyleri: Hedefli Anlatı Yöntemleri

**[4.8-P1]** Önceden kaydedilen hipotezler doğrultusunda amaç–sonuç, kırılma noktası, durum geçişi ve ilişkisel soyutlama yöntemleri iki deneyde sınanmıştır. Belirli bir yapıyı hedeflemeyen hedefsiz kontrol koşulu ve her soru için tek yöntem seçen uyarlanabilir yönlendirme yöntemi de değerlendirilmiştir. Zor soru deneyinde 35 zor soru, dengeli soru deneyinde ise daha önce kullanılmamış ve zorluk düzeyine göre dengelenmiş 43 soru kullanılmıştır (Şekil 4.9).


**[4.8-P2]** Zor soru deneyinde temel istemin doğruluğu %4.8 olarak ölçülmüştür. Doğruluk farkları −1.9 (kırılma noktası, durum geçişi, ilişkisel soyutlama) ile +1.0 (uyarlanabilir yönlendirme, hedefsiz kontrol) puan arasında değişmiştir. Hedefli yöntemlerle hedefsiz kontrol arasında belirgin bir fark gözlenmemiştir. Dengeli soru deneyinin birincil hipotezi, uyarlanabilir yönlendirmenin temel istemden daha yüksek doğruluk sağlayacağı yönündedir. Bu hipotez desteklenmemiştir. Bu karşılaştırmada Δ −0.8 [−5.4, 4.7] puan olarak hesaplanmış, 6 yanıt düzelirken 7 yanıt bozulmuştur. Aynı deneyde ilişkisel soyutlama için fark +2.3 [−2.3, 7.0] puandır. MORABLES alt grubunda betimsel olarak +10.0 puanlık fark gözlenmiştir (n = 30). Sonuçlar zorluk düzeyine göre Çizelge 4.3’te sunulmuştur.


### 4.9 Doğrulama Deneyi: İlişkisel Soyutlamanın Yeni Sorularda Sınanması

**[4.9-P1]** Dengeli soru deneyinde öne çıkan ilişkisel soyutlama, önceki deneylerde kullanılmamış 152 soruda yeniden değerlendirilmiştir. Soruların 50’si ARN’den, 90’ı MORABLES’tan, 12’si AnaloBench’ten seçilmiştir. Üç modelin her birine aynı sorular temel istemle ve ilişkisel soyutlamayla ayrı ayrı yöneltilmiştir. Toplam 912 çağrıdan elde edilen bulgular, önceden kaydedilen iki hipotezden hiçbirini desteklememiştir (Çizelge 4.4).


**[4.9-P2]** İki koşulda elde edilen 456 yanıt çiftinin 337’sinde her iki yanıt da doğru, 101’inde her iki yanıt da yanlıştır. İlişkisel soyutlamayla 10 yanlış yanıt düzelmiş, 8 doğru yanıt bozulmuştur (Şekil 4.10). Yöntemin ilişki belirlediği 82 soruda (246 çift) doğruluk farkı +0.8 [−2.0, 4.1] puan, istemin temel istemle aynı kaldığı 70 soruda (210 çift) ise 0.0 [−2.9, 2.4] puandır. Duyarlılık analizlerinde, sonucu en çok etkileyen soru (300007 numaralı AnaloBench sorusu) dışlandığında fark 0.0 [−2.0, 1.8] puandır. Ana havuzla anlatı metni düzeyinde örtüşen 17 soru dışlandığında fark −0.2 [−2.2, 1.7], ortak çeldirici metinler de dahil olmak üzere herhangi bir örtüşmesi bulunan 66 soru dışlandığında −1.6 [−4.7, 1.2] puan olarak hesaplanmıştır. Bu analizlerin tümünde güven aralığı sıfırı içermektedir. Dengeli soru ve doğrulama deneylerinin verileri birlikte değerlendirildiğinde betimsel doğruluk farkı +0.9 [−1.0, 2.7] puandır.


**[4.9-P3]** Model bazındaki keşifsel incelemede, ilişkisel soyutlama ile temel istem arasındaki doğruluk farkının %95 güven aralığı zor soru deneyinin 35, dengeli soru deneyinin 43 ve doğrulama deneyinin 152 sorusunda üç modelin tümünde sıfırı içermiştir (Çizelge 4.5).
