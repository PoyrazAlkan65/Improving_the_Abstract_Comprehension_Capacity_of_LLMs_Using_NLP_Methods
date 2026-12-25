# 4. Bulgular (4.1–4.3)

8 paragraf, 595 kelime. Kaynak: `Tez_Akademik.docx`

## 1. ChatGPT istemi

```text
Sen Türkçe akademik yazım konusunda deneyimli bir tez editörüsün. Aşağıda bir yüksek lisans tezinin "4. Bulgular (4.1–4.3)" bölümü var.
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
```

## 2. Mevcut metin

### 4. BULGULAR

**[4-P1]** Bu bölümde bulgular deneylerin yürütülme sırasına göre sunulmuştur. Sayısal sonuçlar proje veri tabanındaki kayıtlardan ve bu kayıtlara dayalı raporlardan elde edilmiştir.

### 4.1 Deneylerin Genel Görünümü

**[4.1-P1]** Her yöntem aynı soru ve model çiftlerinde temel istemle karşılaştırılmıştır. Temel istemde anlatı, seçenekler ve yanıtın harfle belirtilmesine ilişkin talimat yer almıştır. Yöntem koşullarında bu isteme kural tabanlı DDİ araçlarıyla üretilen ayrı bir bilgi bloğu eklenmiştir. Sonuçlar eşleştirilmiş doğruluk farkı (Δ) olarak yüzde puanı cinsinden verilmiştir. Güven aralıkları (GA), soruların küme olarak alındığı bootstrap yöntemiyle 10000 yeniden örnekleme üzerinden hesaplanmıştır (Efron, 1979). Farkların anlamlılığı eşleştirilmiş McNemar testiyle sınanmış (McNemar, 1947) ve çoklu karşılaştırmalarda Holm düzeltmesi (Holm, 1979) uygulanmıştır. Temel istemle yanlış, yöntemle doğru yanıtlanan çiftler “düzelen”, temel istemle doğru, yöntemle yanlış yanıtlanan çiftler “bozulan” olarak sınıflandırılmıştır.

**[4.1-P2]** Temel ölçümde dört veri seti için altı modelden 12600 yanıt alınmıştır (Bölüm 4.2). Ardından 3–19 Aralık 2026 tarihleri arasında 13 deney adımında toplam 4828 çağrı yapılmıştır. Her koşu ve yöntem birleşimi ayrı değerlendirildiğinde 32 karşılaştırma elde edilmiştir (Çizelge 4.1). Yöntemlerin işleyişine ilişkin 20 Aralık 2026 tarihli analizlerde mevcut kayıtlar kullanılmıştır.

> *Çizelge 4.1 Deney adımları, örneklem ve çağrı sayısı*

| Adım | Tarih | Soru × model | Koşullar | Çağrı |
| --- | --- | --- | --- | --- |
| Ön denetim | 03.12 | 400 soru (API yok) | Yedi genel amaçlı yöntem | 0 |
| Eleme (ilk koşu) | 04.12 | 40 × 2 pilot | Temel istem, rehber kontrolü, yedi yöntem | 739 |
| Eleme (rehbersiz) | 04.12 | 40 × 2 pilot | Üst kavram, anlam ayrımı, rol | 240 |
| Eleme (tekrar) | 05.12 | 40 × 2 pilot | Temel istem (ikinci ölçüm) | 80 |
| Eleme (ek yöntem) | 05.12 | 40 × 2 pilot | Dönüm noktası, iki biçim | 160 |
| Teşhis | 05.12 | 35 zor × 6 | Düşünce zinciri | 210 |
| Bağlaç (1. koşu) | 06.12 | 35 zor × 5 | Temel istem, söylem ilişkisi, bağlaç NER, bağlaç NER+W2V | 711 |
| Bağlaç (2. koşu) | 06.12 | 35 zor × 3 | Bağlaç eş anlamlısı, eş anlamlı seçenek önceliği | 210 |
| Bağlaç (3. koşu) | 07.12 | 35 zor × 3 | Bağlaç çözümleme, üç varyant | 315 |
| Geçmiş yanıtlar | 19.12 | API yok | Mevcut yanıtların analizi | 0 |
| Zor soru | 19.12 | 35 zor × 3 | Temel istem, altı hedefli yöntem ve kontrol | 735 |
| Dengeli soru | 19.12 | 43 × 3 | Temel istem, üç hedefli yöntem | 516 |
| Doğrulama | 19.12 | 152 × 3 | Temel istem, ilişkisel soyutlama | 912 |
| Toplam |  |  |  | 4828 |

**[4.1-P3]** Eleme deneyinde iki pilot model, teşhis deneyinde altı tez modeli, bağlaç deneylerinin ilk koşusunda beş tez modeli kullanılmıştır. Sonraki adımlarda deneyler GPT-5.2, Llama-4-Scout ve DeepSeek-R1 ile yürütülmüştür. Zor soru kümesi, altı tez modelinin özgün istemle ortalama doğruluğunun %20 veya altında kaldığı 35 sorudan oluşturulmuştur. Zor soru, dengeli soru ve doğrulama deneyleri için ön kayıt yapılmış, doğrulama deneyi için önceki deneylerde kullanılmamış 152 soru seçilmiştir.

### 4.2 Temel Ölçüm: Özgün, NER ve NER+W2V İstemleri

**[4.2-P1]** Dört veri setinin her birinden seçilen 100 soru, altı modele üç farklı istemle yöneltilmiştir. Özgün isteme adlandırılmış varlık ve sözcük türü etiketleri eklenerek NER koşulu oluşturulmuştur. NER+W2V koşulunda bu etiketlere GloVe vektör uzayındaki komşu sözcükler eklenmiştir. Özgün istemle elde edilen doğruluk değerleri model ve veri setine göre Şekil 4.1’de sunulmuştur.

> *Şekil 4.1 Özgün istemde model ve veri seti bazında doğruluk (%). ARN, MORABLES ve AnaloBench için iki özgün koşunun ortalaması alınmıştır; BIG-bench satırında Grok için Grok-3 kullanılmıştır*

**[4.2-P2]** Altı modelin ortalama doğruluğu BIG-bench’te %89.5, ARN’de %79.9, MORABLES’ta %75.0 ve AnaloBench’te %71.1 olarak ölçülmüştür. Özgün istemle yapılan yedi koşu birlikte değerlendirildiğinde (model başına 700 yanıt) en yüksek doğruluk Opus-4.5’te (%82.6), en düşük doğruluk ise Llama-4-Scout’ta (%67.0) elde edilmiştir (Çizelge 4.2). Temel ölçümde 171 yanıttan seçenek bilgisi elde edilememiş ve bu yanıtlar yanlış sayılmıştır. Bunların 162’si Grok-4.7’ye aittir. Model bu yanıtlarda seçeneklerden hiçbirinin uygun olmadığını belirtmiştir. Özgün istemde bu tür yanıtlar dışlandığında Grok satırındaki doğruluk %79.6’dan %87.0’a yükselmektedir. Bu nedenle Grok’un modeller arasındaki sırası, bu yanıtların nasıl değerlendirildiğine bağlıdır. Zor soru kümesindeki 35 sorunun tamamı, bu yanıtlar dışlandığında da %20 ölçütünü karşılamaktadır.

> *Çizelge 4.2 Modellere göre üç istem türünde doğruluk (%; her hücre 7 koşu, 700 yanıt)*

| Model | Özgün | NER | NER+W2V |
| --- | --- | --- | --- |
| Opus-4.5 | 82.6 | 81.4 | 82.0 |
| Gemini-2.5-Pro | 80.4 | 80.6 | 79.1 |
| GPT-5.2 | 79.9 | 78.9 | 77.9 |
| Grok (3 / 4.7) | 79.6 | 79.6 | 80.0 |
| DeepSeek-R1 | 74.7 | 75.1 | 74.9 |
| Llama-4-Scout | 67.0 | 65.0 | 63.0 |

**[4.2-P3]** NER ve NER+W2V koşullarında özgün isteme göre doğruluk farkı koşuya göre −4.0 ile +0.3 puan arasında değişmiştir (Şekil 4.2). En büyük düşüş, AnaloBench seçeneklerinin NER+W2V ile zenginleştirildiği koşuda gözlenmiştir. Bu koşuda doğruluktaki değişim −4.0 puandır (%71.7 → %67.7). Aynı koşuda yanlış yanıtlar içinde anlatıya en benzer çeldiricinin payı %41.5’ten %46.2’ye yükselmiştir. Yedi koşu birlikte değerlendirildiğinde fark NER için −0.6 [−1.5, 0.3], NER+W2V için −1.2 [−2.2, −0.1] puandır. Bu iki karşılaştırma arasında yapılan Holm düzeltmesinden sonra NER+W2V ile gözlenen düşüş istatistiksel olarak anlamlıdır (p = 0.028), NER için anlamlı bir fark saptanmamıştır (p = 0.20). Koşular ayrı ayrı sınandığında 14 karşılaştırmanın hiçbiri Holm düzeltmesinden sonra anlamlı değildir (en küçük düzeltilmiş p = 0.078). Bu testler önceden kaydedilmemiştir ve keşifsel niteliktedir.

> *Şekil 4.2 NER ve NER+W2V istemlerinin özgün isteme göre doğruluk farkı (koşu bazında). "Soru": zenginleştirme hikâyeye, "şık": seçeneklere uygulanmıştır*

### 4.3 Gürültü Tabanı: Aynı İstemin Tekrarında Yanıt Değişimi

**[4.3-P1]** Aynı istem aynı modele yeniden gönderildiğinde yanıtların ne sıklıkla değiştiği Şekil 4.3’te gösterilmiştir. Tez modellerinde özgün istemin iki tekrarı arasında yanıtların %6.0’ı [%95 GA 4.8, 7.3] değişmiş, doğruluk farkı −0.2 puan olarak ölçülmüştür. Yanıt değişim oranı modele göre %2.7 (Opus-4.5) ile %8.7 (Grok-4.7) arasında değişmiş, zor sorularda %13.5’e ulaşmıştır. Pilot modellerde yanıtların %22.5’i değişirken doğruluk %53.8’den %48.8’e düşmüştür. Dengeli soru deneyinde bilgi bloğu boş kaldığı için istemin temel istemle aynı olduğu 141 çiftte yanıt değişim oranı %16.3 [7.8, 25.2] olarak hesaplanmıştır. Doğrulama deneyinde aynı istemin eşzamanlı tekrarında bu oran %3.8 [1.4, 6.7] olmuştur.

> *Şekil 4.3 Aynı istemin tekrarında yanıt değişim oranı: (a) tez modelleri, (b) deney koşulları*

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| 4.1-P1 | 10000 | (Efron, 1979); (McNemar, 1947); (Holm, 1979) |
| 4.1-P2 | 12600, 4.2, 3–19, 2026, 13, 4828, 32, 4.1, 20, 2026 | – |
| 4.1-P3 | %20, 35, 152 | – |
| 4.2-P1 | 100, 4.1 | – |
| 4.2-P2 | %89.5, %79.9, %75.0, %71.1, 700, %82.6, %67.0, 4.2, 171, 162, %79.6, %87.0, 35, %20 | – |
| 4.2-P3 | −4.0, +0.3, 4.2, −4.0, %71.7, %67.7, %41.5, %46.2, −0.6, −1.5, 0.3, −1.2, −2.2, −0.1, 0.028, 0.20, 14, 0.078 | – |
| 4.3-P1 | 4.3, %6.0, %95, 4.8, 7.3, −0.2, %2.7, %8.7, %13.5, %22.5, %53.8, %48.8, 141, %16.3, 7.8, 25.2, %3.8, 1.4, 6.7 | – |

## 4. Benim metnim

### 4. BULGULAR

**[4-P1]** Bu bölümde bulgular deneylerin yürütülme sırasına göre sunulmuştur. Sayısal sonuçlar proje veri tabanındaki kayıtlardan ve bu kayıtlara dayalı raporlardan elde edilmiştir.


### 4.1 Deneylerin Genel Görünümü

**[4.1-P1]** Her yöntem aynı soru ve model çiftlerinde temel istemle karşılaştırılmıştır. Temel istemde anlatı, seçenekler ve yanıtın harfle belirtilmesine ilişkin talimat yer almıştır. Yöntem koşullarında bu isteme kural tabanlı DDİ araçlarıyla üretilen ayrı bir bilgi bloğu eklenmiştir. Sonuçlar eşleştirilmiş doğruluk farkı (Δ) olarak yüzde puanı cinsinden verilmiştir. Güven aralıkları (GA), soruların küme olarak alındığı bootstrap yöntemiyle 10000 yeniden örnekleme üzerinden hesaplanmıştır (Efron, 1979). Farkların anlamlılığı eşleştirilmiş McNemar testiyle sınanmış (McNemar, 1947) ve çoklu karşılaştırmalarda Holm düzeltmesi (Holm, 1979) uygulanmıştır. Temel istemle yanlış, yöntemle doğru yanıtlanan çiftler “düzelen”, temel istemle doğru, yöntemle yanlış yanıtlanan çiftler “bozulan” olarak sınıflandırılmıştır.


**[4.1-P2]** Temel ölçümde dört veri seti için altı modelden 12600 yanıt alınmıştır (Bölüm 4.2). Ardından 3–19 Aralık 2026 tarihleri arasında 13 deney adımında toplam 4828 çağrı yapılmıştır. Her koşu ve yöntem birleşimi ayrı değerlendirildiğinde 32 karşılaştırma elde edilmiştir (Çizelge 4.1). Yöntemlerin işleyişine ilişkin 20 Aralık 2026 tarihli analizlerde mevcut kayıtlar kullanılmıştır.


**[4.1-P3]** Eleme deneyinde iki pilot model, teşhis deneyinde altı tez modeli, bağlaç deneylerinin ilk koşusunda beş tez modeli kullanılmıştır. Sonraki adımlarda deneyler GPT-5.2, Llama-4-Scout ve DeepSeek-R1 ile yürütülmüştür. Zor soru kümesi, altı tez modelinin özgün istemle ortalama doğruluğunun %20 veya altında kaldığı 35 sorudan oluşturulmuştur. Zor soru, dengeli soru ve doğrulama deneyleri için ön kayıt yapılmış, doğrulama deneyi için önceki deneylerde kullanılmamış 152 soru seçilmiştir.


### 4.2 Temel Ölçüm: Özgün, NER ve NER+W2V İstemleri

**[4.2-P1]** Dört veri setinin her birinden seçilen 100 soru, altı modele üç farklı istemle yöneltilmiştir. Özgün isteme adlandırılmış varlık ve sözcük türü etiketleri eklenerek NER koşulu oluşturulmuştur. NER+W2V koşulunda bu etiketlere GloVe vektör uzayındaki komşu sözcükler eklenmiştir. Özgün istemle elde edilen doğruluk değerleri model ve veri setine göre Şekil 4.1’de sunulmuştur.


**[4.2-P2]** Altı modelin ortalama doğruluğu BIG-bench’te %89.5, ARN’de %79.9, MORABLES’ta %75.0 ve AnaloBench’te %71.1 olarak ölçülmüştür. Özgün istemle yapılan yedi koşu birlikte değerlendirildiğinde (model başına 700 yanıt) en yüksek doğruluk Opus-4.5’te (%82.6), en düşük doğruluk ise Llama-4-Scout’ta (%67.0) elde edilmiştir (Çizelge 4.2). Temel ölçümde 171 yanıttan seçenek bilgisi elde edilememiş ve bu yanıtlar yanlış sayılmıştır. Bunların 162’si Grok-4.7’ye aittir. Model bu yanıtlarda seçeneklerden hiçbirinin uygun olmadığını belirtmiştir. Özgün istemde bu tür yanıtlar dışlandığında Grok satırındaki doğruluk %79.6’dan %87.0’a yükselmektedir. Bu nedenle Grok’un modeller arasındaki sırası, bu yanıtların nasıl değerlendirildiğine bağlıdır. Zor soru kümesindeki 35 sorunun tamamı, bu yanıtlar dışlandığında da %20 ölçütünü karşılamaktadır.


**[4.2-P3]** NER ve NER+W2V koşullarında özgün isteme göre doğruluk farkı koşuya göre −4.0 ile +0.3 puan arasında değişmiştir (Şekil 4.2). En büyük düşüş, AnaloBench seçeneklerinin NER+W2V ile zenginleştirildiği koşuda gözlenmiştir. Bu koşuda doğruluktaki değişim −4.0 puandır (%71.7 → %67.7). Aynı koşuda yanlış yanıtlar içinde anlatıya en benzer çeldiricinin payı %41.5’ten %46.2’ye yükselmiştir. Yedi koşu birlikte değerlendirildiğinde fark NER için −0.6 [−1.5, 0.3], NER+W2V için −1.2 [−2.2, −0.1] puandır. Bu iki karşılaştırma arasında yapılan Holm düzeltmesinden sonra NER+W2V ile gözlenen düşüş istatistiksel olarak anlamlıdır (p = 0.028), NER için anlamlı bir fark saptanmamıştır (p = 0.20). Koşular ayrı ayrı sınandığında 14 karşılaştırmanın hiçbiri Holm düzeltmesinden sonra anlamlı değildir (en küçük düzeltilmiş p = 0.078). Bu testler önceden kaydedilmemiştir ve keşifsel niteliktedir.


### 4.3 Gürültü Tabanı: Aynı İstemin Tekrarında Yanıt Değişimi

**[4.3-P1]** Aynı istem aynı modele yeniden gönderildiğinde yanıtların ne sıklıkla değiştiği Şekil 4.3’te gösterilmiştir. Tez modellerinde özgün istemin iki tekrarı arasında yanıtların %6.0’ı [%95 GA 4.8, 7.3] değişmiş, doğruluk farkı −0.2 puan olarak ölçülmüştür. Yanıt değişim oranı modele göre %2.7 (Opus-4.5) ile %8.7 (Grok-4.7) arasında değişmiş, zor sorularda %13.5’e ulaşmıştır. Pilot modellerde yanıtların %22.5’i değişirken doğruluk %53.8’den %48.8’e düşmüştür. Dengeli soru deneyinde bilgi bloğu boş kaldığı için istemin temel istemle aynı olduğu 141 çiftte yanıt değişim oranı %16.3 [7.8, 25.2] olarak hesaplanmıştır. Doğrulama deneyinde aynı istemin eşzamanlı tekrarında bu oran %3.8 [1.4, 6.7] olmuştur.
