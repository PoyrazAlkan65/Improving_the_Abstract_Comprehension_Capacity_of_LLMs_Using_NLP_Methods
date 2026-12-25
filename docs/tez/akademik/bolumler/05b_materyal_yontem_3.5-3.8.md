# 3. Materyal ve Yöntem (3.5–3.8)

17 paragraf, 646 kelime. Kaynak: `Tez_Akademik.docx`

## 1. ChatGPT istemi

```text
Sen Türkçe akademik yazım konusunda deneyimli bir tez editörüsün. Aşağıda bir yüksek lisans tezinin "3. Materyal ve Yöntem (3.5–3.8)" bölümü var.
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
- Yöntem açıklamalarında ne yapıldığı ile neden yapıldığını ayır.
- İstatistik terimlerini (eşleştirilmiş fark, bootstrap, McNemar, Holm, MDE80) ve formülleri değiştirme.
- Listelerde maddelerin dilbilgisi yapısını birbirine uydur.
```

## 2. Mevcut metin

### 3.5 DDİ Zenginleştirme Yöntemleri

**[3.5-P1]** İstemleri zenginleştiren yöntemlerin tümü yerel ortamda ve aynı girdiye aynı çıktıyı verecek biçimde uygulanmıştır. Bu amaçla spaCy en_core_web_sm modeli, NLTK WordNet, GloVe sözcük vektörleri ve elle hazırlanan sözlükler kullanılmıştır. Zenginleştirme aşamasında üretken dil modeli, bilgi getirme veya ince ayardan yararlanılmamıştır. Yöntemler, çıkarmayı amaçladıkları bilginin türüne göre dört ailede sınıflandırılmıştır (Çizelge 3.2).

> *Çizelge 3.2 Zenginleştirme yöntemleri*

| Aile | Kimlik | Eklenen bilgi |
| --- | --- | --- |
| Temel ölçüm | D02, D03 | spaCy varlık ve sözcük türü etiketleri (NER); NER'e ek olarak GloVe komşu sözcükleri (NER+W2V) |
| Genel amaçlı (Faz 1) | D04 | WordNet üst kavramı (en sık anlam) |
|  | D05 | Lesk anlam belirginleştirme + WordNet; belirsiz durumda çekimser |
|  | D06 | Bağımlılık ilişkileri (yüklem, özne, nesne, olumsuzluk) |
|  | D07-rb | Kural tabanlı anlamsal rol (eden, etkilenen, amaç, zaman, yer) |
|  | D08 | Açık bağlaçla kurulan söylem ilişkisi ve argümanları |
|  | D09, D10 | Rol ve söylem çerçevelerinin seçici (en çok 8) ve filtresiz (yoğun kontrol) birleşimi |
| Teşhis sonrası | X01, D11 | Yapılandırılmış düşünce zinciri (teşhis); anlatı dönüm noktası |
| Bağlaç | D13–D16 | Bağlaç yan cümleleri, eş anlamlı bağlaçlar, bağlaç sınıfına göre seçenek önceliği |
|  | CDPE | Hikâye ve seçeneklerde söylem ilişkisi analizi (MINIMAL, SEMANTIC, EXTENDED) |
| Hedefli anlatı (Faz G) | D18 | Amaç–sonuç (ulaşıldı / ulaşılamadı / belirsiz) |
|  | D19, D21 | Tek kırılma noktası; durum geçişi |
|  | D22 | İlişkisel soyutlama: TRUST, HARM, DECEIVE gibi ilişkiler, tür kimliğine indirgenmiş argümanlar, kiplik |
|  | D24 | Numaralı özne–yüklem–nesne olay listesi (hedefsiz yapı kontrolü) |
|  | D25 | Uyarlanabilir yönlendirme: kurala göre soru başına tek yöntem, yoksa B00 |
| Mekanizma (PUM) | D27 | D22 ilişkilerinin anlam, rol/kip ve önem süzgeçleriyle elenmesi |

**[3.5-P2]** Hedefli yöntemler, ilk incelemelerde belirlenen hata türleri temel alınarak tasarlanmıştır. D18 ile tek bir olaydan çıkarılan dersin anlatının bütününe genellenmesi (partial_story) ele alınmıştır. D19 ile olayların seyrini değiştiren son gelişme vurgulanmıştır. D22 ile anlatıların, içerdikleri ilişkiler üzerinden eşleştirilmesi amaçlanmıştır (Gentner, 1983). Belirli bir hata türü hedeflenmeden yapı bilgisi eklenmesinin etkisini incelemek üzere D24 kontrol koşulu olarak kullanılmıştır.

### 3.6 Sızıntı Önleme ve Kalite Denetimi

**[3.6-P1]** Yöntemlere girdi olarak yalnızca metin verilmiştir. Doğru yanıtın, soru kimliğinin ve meta verinin yöntemlere aktarılmadığı, yöntem arayüzü (enrich(metin, ayar)) ve kaynak kodu üzerinde yürütülen otomatik testlerle denetlenmiştir. Deney öncesi denetimde (Faz 0), Faz 1 yöntemleri (D04–D10) 400 sorunun tamamına uygulanmıştır. İşleme hatası saptanmamış ve tüm istemlerde anlatı metninin korunduğu doğrulanmıştır. Bağımsız testte D22 ile modele sunulan ilişkiler ayrıca bir BDM tarafından kör değerlendirmeyle doğru, yanlış veya belirsiz olarak sınıflandırılmıştır (PUM 01). Bu etiketler insan değerlendirmesiyle doğrulanmamıştır.

### 3.7 Deney Tasarımı

**[3.7-P1]** Deneyler aşamalı olarak yürütülmüştür. Her aşamanın raporu onaylandıktan sonra bir sonraki aşamaya geçilmiştir. Karşılaştırmalarda her deney koşulu, aynı soru ve model çiftine ait temel istem koşuluyla eşleştirilmiştir. Aşamaların kapsamı aşağıda açıklanmıştır.

**[3.7-P2]** Temel ölçümde 400 soru altı modele üç istem türüyle yöneltilmiştir. Bunlar özgün istem, adlandırılmış varlık tanıma ve sözcük türü etiketlerini içeren istem (NER) ve bu etiketlere GloVe komşu sözcüklerinin eklendiği istemdir (NER+W2V). BIG-bench’te yalnızca anlatı zenginleştirilmiş, diğer üç veri setinde anlatının ve seçeneklerin zenginleştirildiği iki ayrı koşu yapılmıştır. Böylece her biri 100 soruluk 7 koşuda toplam 12600 yanıt elde edilmiştir (7 koşu × 100 soru × 6 model × 3 istem).

**[3.7-P3]** Faz 1’de (eleme) zorluk düzeyine göre katmanlandırılmış 40 soru × 2 pilot model kullanılmıştır. Her veri setinden 2 kolay, 4 orta ve 4 zor soru seçilmiştir. Soru zorluğu, altı modelin ilgili soruda özgün istemle elde ettiği ortalama doğruluk üzerinden belirlenmiştir.

**[3.7-P4]** Faz D’de (teşhis) altı modelin özgün istemle ortalama doğruluğunun %20 veya altında kaldığı 35 soru seçilmiştir. “Zor 35” olarak adlandırılan bu kümede 6 modelden yapılandırılmış düşünce zinciriyle yanıt alınmış ve hatalar kodlanmıştır.

**[3.7-P5]** Faz E/F ve CDPE deneylerinde bağlaç tabanlı yöntemler zor 35 soru kümesinde değerlendirilmiştir.

**[3.7-P6]** Faz G0’da ana verideki yanıtlar kullanılarak yeni model çağrısı yapılmadan tarihsel analizler yürütülmüştür. Modeller arası uyuşma, aynı yanlış seçenekte birleşme, sözcüklerin düz anlamına bağlı kalma (literalizm), anlatı öznitelikleri ve istatistiksel güç incelenmiştir.

**[3.7-P7]** Faz G1–G2’de hedefli yöntemler önceden kaydedilen hipotezler doğrultusunda sınanmıştır. G1’de zor 35 soru kümesi, G2’de ise daha önce kullanılmamış ve zorluk düzeyine göre dengelenmiş 43 soru kullanılmıştır. Her koşuda B00 yanıtları, yöntem yanıtlarıyla eşzamanlı olarak yeniden alınmıştır.

**[3.7-P8]** Faz G3’te önceki aşamalarda öne çıkan D22, önceden kaydedilen iki hipotez doğrultusunda 152 bağımsız soruda sınanmıştır.

**[3.7-P9]** PUM 01–02 kapsamında yöntemlerin nasıl işlediği, yeni model çağrısı yapılmadan mevcut kayıtlar üzerinden incelenmiştir.

**[3.7-P10]** Faz G’de hipotezler, analiz planı ve karar kuralları her koşudan önce sürüm denetim sistemine kaydedilmiştir (Nosek vd., 2018). Ön kayıtta yer almayan tüm alt grup sonuçları keşifsel bulgular olarak raporlanmıştır.

### 3.8 İstatistiksel Çözümleme

**[3.8-P1]** Her yöntemin temel isteme göre doğruluk farkı (Δ), n eşleştirilmiş gözlem üzerinden yüzde puanı cinsinden hesaplanmıştır.

**[3.8-P2]** Δ = 100 × (1/n) Σ (yᵢᴰ − yᵢᴮ)

**[3.8-P3]** Eşitlikte yᵢᴰ ve yᵢᴮ, i. soru ve model çiftinde sırasıyla yöntemle ve B00 ile elde edilen yanıtın doğruluğunu göstermektedir. Doğru yanıtlar 1, yanlış yanıtlar 0 olarak kodlanmıştır. Aynı soruya ait model yanıtları arasındaki bağımlılığı korumak amacıyla yeniden örnekleme soru düzeyinde yapılmıştır. %95 güven aralıkları, 10000 tekrarlı bootstrap yöntemiyle hesaplanmıştır (Efron, 1979). Farkın istatistiksel anlamlılığı, yanıtın doğruluk durumunun değiştiği uyumsuz çiftler üzerinden kesin McNemar testiyle sınanmıştır (McNemar, 1947). Aynı aşamadaki çoklu karşılaştırmalara Holm düzeltmesi uygulanmıştır (Holm, 1979).

**[3.8-P4]** Gürültü tabanı, aynı istemin aynı modele iki kez gönderildiği çiftler içinde yanıtın değiştiği çiftlerin oranı olarak hesaplanmıştır. Modeller arası uyuşma Fleiss kappa katsayısıyla ölçülmüştür (Fleiss, 1971). Eşleştirilmiş tasarımda %80 güçle saptanabilecek en küçük etki (MDE80) hesaplanmıştır. Tüm analizler betiklerle yürütülmüş ve sonuçlar rapor dosyalarına kaydedilmiştir.

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| 3.5-P1 | 3.2 | – |
| 3.5-P2 | – | (Gentner, 1983) |
| 3.6-P1 | 0, 1, 400, 01 | – |
| 3.7-P2 | 400, 100, 7, 12600, 7, 100, 6, 3 | – |
| 3.7-P3 | 1, 40, 2, 2, 4, 4 | – |
| 3.7-P4 | %20, 35, 35, 6 | – |
| 3.7-P5 | 35 | – |
| 3.7-P7 | 35, 43 | – |
| 3.7-P8 | 152 | – |
| 3.7-P9 | 01–02 | – |
| 3.7-P10 | – | (Nosek vd., 2018) |
| 3.8-P2 | 100, 1 | – |
| 3.8-P3 | 1, 0, %95, 10000 | (Efron, 1979); (McNemar, 1947); (Holm, 1979) |
| 3.8-P4 | %80 | (Fleiss, 1971) |

## 4. Benim metnim

### 3.5 DDİ Zenginleştirme Yöntemleri

**[3.5-P1]** İstemleri zenginleştiren yöntemlerin tümü yerel ortamda ve aynı girdiye aynı çıktıyı verecek biçimde uygulanmıştır. Bu amaçla spaCy en_core_web_sm modeli, NLTK WordNet, GloVe sözcük vektörleri ve elle hazırlanan sözlükler kullanılmıştır. Zenginleştirme aşamasında üretken dil modeli, bilgi getirme veya ince ayardan yararlanılmamıştır. Yöntemler, çıkarmayı amaçladıkları bilginin türüne göre dört ailede sınıflandırılmıştır (Çizelge 3.2).


**[3.5-P2]** Hedefli yöntemler, ilk incelemelerde belirlenen hata türleri temel alınarak tasarlanmıştır. D18 ile tek bir olaydan çıkarılan dersin anlatının bütününe genellenmesi (partial_story) ele alınmıştır. D19 ile olayların seyrini değiştiren son gelişme vurgulanmıştır. D22 ile anlatıların, içerdikleri ilişkiler üzerinden eşleştirilmesi amaçlanmıştır (Gentner, 1983). Belirli bir hata türü hedeflenmeden yapı bilgisi eklenmesinin etkisini incelemek üzere D24 kontrol koşulu olarak kullanılmıştır.


### 3.6 Sızıntı Önleme ve Kalite Denetimi

**[3.6-P1]** Yöntemlere girdi olarak yalnızca metin verilmiştir. Doğru yanıtın, soru kimliğinin ve meta verinin yöntemlere aktarılmadığı, yöntem arayüzü (enrich(metin, ayar)) ve kaynak kodu üzerinde yürütülen otomatik testlerle denetlenmiştir. Deney öncesi denetimde (Faz 0), Faz 1 yöntemleri (D04–D10) 400 sorunun tamamına uygulanmıştır. İşleme hatası saptanmamış ve tüm istemlerde anlatı metninin korunduğu doğrulanmıştır. Bağımsız testte D22 ile modele sunulan ilişkiler ayrıca bir BDM tarafından kör değerlendirmeyle doğru, yanlış veya belirsiz olarak sınıflandırılmıştır (PUM 01). Bu etiketler insan değerlendirmesiyle doğrulanmamıştır.


### 3.7 Deney Tasarımı

**[3.7-P1]** Deneyler aşamalı olarak yürütülmüştür. Her aşamanın raporu onaylandıktan sonra bir sonraki aşamaya geçilmiştir. Karşılaştırmalarda her deney koşulu, aynı soru ve model çiftine ait temel istem koşuluyla eşleştirilmiştir. Aşamaların kapsamı aşağıda açıklanmıştır.


**[3.7-P2]** Temel ölçümde 400 soru altı modele üç istem türüyle yöneltilmiştir. Bunlar özgün istem, adlandırılmış varlık tanıma ve sözcük türü etiketlerini içeren istem (NER) ve bu etiketlere GloVe komşu sözcüklerinin eklendiği istemdir (NER+W2V). BIG-bench’te yalnızca anlatı zenginleştirilmiş, diğer üç veri setinde anlatının ve seçeneklerin zenginleştirildiği iki ayrı koşu yapılmıştır. Böylece her biri 100 soruluk 7 koşuda toplam 12600 yanıt elde edilmiştir (7 koşu × 100 soru × 6 model × 3 istem).


**[3.7-P3]** Faz 1’de (eleme) zorluk düzeyine göre katmanlandırılmış 40 soru × 2 pilot model kullanılmıştır. Her veri setinden 2 kolay, 4 orta ve 4 zor soru seçilmiştir. Soru zorluğu, altı modelin ilgili soruda özgün istemle elde ettiği ortalama doğruluk üzerinden belirlenmiştir.


**[3.7-P4]** Faz D’de (teşhis) altı modelin özgün istemle ortalama doğruluğunun %20 veya altında kaldığı 35 soru seçilmiştir. “Zor 35” olarak adlandırılan bu kümede 6 modelden yapılandırılmış düşünce zinciriyle yanıt alınmış ve hatalar kodlanmıştır.


**[3.7-P5]** Faz E/F ve CDPE deneylerinde bağlaç tabanlı yöntemler zor 35 soru kümesinde değerlendirilmiştir.


**[3.7-P6]** Faz G0’da ana verideki yanıtlar kullanılarak yeni model çağrısı yapılmadan tarihsel analizler yürütülmüştür. Modeller arası uyuşma, aynı yanlış seçenekte birleşme, sözcüklerin düz anlamına bağlı kalma (literalizm), anlatı öznitelikleri ve istatistiksel güç incelenmiştir.


**[3.7-P7]** Faz G1–G2’de hedefli yöntemler önceden kaydedilen hipotezler doğrultusunda sınanmıştır. G1’de zor 35 soru kümesi, G2’de ise daha önce kullanılmamış ve zorluk düzeyine göre dengelenmiş 43 soru kullanılmıştır. Her koşuda B00 yanıtları, yöntem yanıtlarıyla eşzamanlı olarak yeniden alınmıştır.


**[3.7-P8]** Faz G3’te önceki aşamalarda öne çıkan D22, önceden kaydedilen iki hipotez doğrultusunda 152 bağımsız soruda sınanmıştır.


**[3.7-P9]** PUM 01–02 kapsamında yöntemlerin nasıl işlediği, yeni model çağrısı yapılmadan mevcut kayıtlar üzerinden incelenmiştir.


**[3.7-P10]** Faz G’de hipotezler, analiz planı ve karar kuralları her koşudan önce sürüm denetim sistemine kaydedilmiştir (Nosek vd., 2018). Ön kayıtta yer almayan tüm alt grup sonuçları keşifsel bulgular olarak raporlanmıştır.


### 3.8 İstatistiksel Çözümleme

**[3.8-P1]** Her yöntemin temel isteme göre doğruluk farkı (Δ), n eşleştirilmiş gözlem üzerinden yüzde puanı cinsinden hesaplanmıştır.


**[3.8-P2]** Δ = 100 × (1/n) Σ (yᵢᴰ − yᵢᴮ)


**[3.8-P3]** Eşitlikte yᵢᴰ ve yᵢᴮ, i. soru ve model çiftinde sırasıyla yöntemle ve B00 ile elde edilen yanıtın doğruluğunu göstermektedir. Doğru yanıtlar 1, yanlış yanıtlar 0 olarak kodlanmıştır. Aynı soruya ait model yanıtları arasındaki bağımlılığı korumak amacıyla yeniden örnekleme soru düzeyinde yapılmıştır. %95 güven aralıkları, 10000 tekrarlı bootstrap yöntemiyle hesaplanmıştır (Efron, 1979). Farkın istatistiksel anlamlılığı, yanıtın doğruluk durumunun değiştiği uyumsuz çiftler üzerinden kesin McNemar testiyle sınanmıştır (McNemar, 1947). Aynı aşamadaki çoklu karşılaştırmalara Holm düzeltmesi uygulanmıştır (Holm, 1979).


**[3.8-P4]** Gürültü tabanı, aynı istemin aynı modele iki kez gönderildiği çiftler içinde yanıtın değiştiği çiftlerin oranı olarak hesaplanmıştır. Modeller arası uyuşma Fleiss kappa katsayısıyla ölçülmüştür (Fleiss, 1971). Eşleştirilmiş tasarımda %80 güçle saptanabilecek en küçük etki (MDE80) hesaplanmıştır. Tüm analizler betiklerle yürütülmüş ve sonuçlar rapor dosyalarına kaydedilmiştir.
