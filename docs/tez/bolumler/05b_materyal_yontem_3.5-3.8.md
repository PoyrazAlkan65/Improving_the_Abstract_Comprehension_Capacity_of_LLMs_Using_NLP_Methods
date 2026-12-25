# 3. Materyal ve Yöntem (3.5–3.8)

17 paragraf, 500 kelime. Kaynak: `Tez_Taslak_v2.docx`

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

**[3.5-P1]** Bütün yöntemler deterministik ve yereldir: spaCy en_core_web_sm modeli, NLTK WordNet, GloVe vektörleri ve elle yazılmış sözlükler kullanılmıştır. Üretken dil modeli, bilgi getirme ve ince ayar kullanılmamıştır. Yöntemler, hedefledikleri bilgiye göre dört ailede toplanmıştır (Çizelge 3.2).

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

**[3.5-P2]** Hedefli yöntemlerin tasarımında ilk incelemelerde belirlenen hata türleri esas alınmıştır. Örneğin D18, hikâyenin tek bir olayından hareketle anlatının bütünü için ders çıkarma hatasına (partial_story) yöneliktir. D19, olayların seyrini değiştiren son gelişmeyi vurgular. D22 ise anlatılar arasındaki eşleşmeyi ilişkiler üzerinden kurmayı amaçlar (Gentner, 1983). Belirli bir hata türünü hedeflemeden yapı bilgisi eklemenin etkisini incelemek için D24 kontrol koşulu olarak kullanılmıştır.

### 3.6 Sızıntı Önleme ve Kalite Denetimi

**[3.6-P1]** Yöntemlere yalnız metin verilmiş; doğru yanıt, soru kimliği ve meta veri hiçbir yönteme aktarılmamıştır. Bu kural, yöntem arayüzü (enrich(metin, ayar)) ve kaynak kodu üzerinde çalışan otomatik testlerle denetlenmiştir. Deneylerden önce Faz 1 yöntemleri (D04–D10) 400 sorunun tamamında çalıştırılmış (Faz 0); işleme hatası görülmemiş ve anlatı metni bütün istemlerde değişmeden korunmuştur. D22'nin bağımsız testte modele gönderdiği ilişkiler ayrıca kör bir LLM denetimiyle doğru, yanlış ve belirsiz olarak etiketlenmiştir (PUM 01). Bu etiketler insan denetimiyle doğrulanmamıştır.

### 3.7 Deney Tasarımı

**[3.7-P1]** Deneyler aşamalı olarak yürütülmüş ve her aşamanın raporu onaylanmadan bir sonraki aşamaya geçilmemiştir. Bütün koşullar aynı (soru, model) çiftlerinde temel istemle eşleştirilmiştir. Aşamalar şunlardır:

**[3.7-P2]** Temel ölçüm: 400 soru × 6 model × 3 istem türü (özgün, NER, NER+W2V); 7 koşuda 12600 yanıt.

**[3.7-P3]** Faz 1 (eleme): Zorluğa göre katmanlı 40 soru (her veri setinden 2 kolay, 4 orta, 4 zor) × 2 pilot model. Zorluk, sorunun özgün istemdeki altı model ortalaması doğruluğundan hesaplanmıştır.

**[3.7-P4]** Faz D (teşhis): Altı modelin özgün istemde doğruluğu %20 ve altında olan 35 soru (zor 35) × 6 model; yapılandırılmış düşünce zinciri ve hata kodlaması.

**[3.7-P5]** Faz E/F ve CDPE: Zor 35 üzerinde bağlaç yöntemleri.

**[3.7-P6]** Faz G0: Ana verideki yanıtlar üzerinde ücretsiz tarihsel analizler (uyuşma, yanlış birleşmesi, literalizm, anlatı öznitelikleri, güç).

**[3.7-P7]** Faz G1–G2: Önceden kayıtlı hipotezlerle hedefli yöntemler; G1 zor 35, G2 daha önce kullanılmamış ve zorluğa göre dengelenmiş 43 soru. B00 her koşuda yöntemlerle eşzamanlı yeniden çekilmiştir.

**[3.7-P8]** Faz G3: En umut verici aday D22'nin, önceden kayıtlı iki hipotezle 152 bağımsız soruda doğrulanması.

**[3.7-P9]** PUM 01–02: Yeni model çağrısı yapılmadan, mevcut kayıtlar üzerinde mekanizma analizleri.

**[3.7-P10]** Faz G'de hipotezler, analiz planı ve karar kuralları koşudan önce sürüm denetimine işlenerek kayıt altına alınmıştır (Nosek vd., 2018). Önceden kayıtlı olmayan bütün alt grup sonuçları keşifsel olarak raporlanmıştır.

### 3.8 İstatistiksel Çözümleme

**[3.8-P1]** Bir yöntemin etkisi, n eşleştirilmiş gözlem üzerinden doğruluk farkı olarak hesaplanmıştır:

**[3.8-P2]** Δ = 100 × (1/n) Σ (yᵢᴰ − yᵢᴮ)

**[3.8-P3]** Burada yᵢᴰ ve yᵢᴮ, i. (soru, model) çiftinde sırasıyla yöntemin ve B00'ın doğru (1) ya da yanlış (0) olmasını gösterir. %95 güven aralıkları, aynı soruya ait model yanıtlarının bağımlılığını korumak için soru düzeyinde yeniden örnekleme yapan bootstrap ile 10000 tekrarla hesaplanmıştır (Efron, 1979). Anlamlılık, uyumsuz çiftlere (düzelen ve bozulan) dayanan kesin McNemar testiyle sınanmıştır (McNemar, 1947). Aynı aşamadaki çoklu karşılaştırmalarda Holm düzeltmesi uygulanmıştır (Holm, 1979).

**[3.8-P4]** Gürültü tabanı, aynı istemin aynı modele iki kez sorulduğu çiftlerde yanıtın değişme oranı olarak ölçülmüştür. Modeller arası uyuşma Fleiss kappa ile (Fleiss, 1971), %80 güçle saptanabilecek en küçük etki (MDE80) eşleştirilmiş tasarım için hesaplanmıştır. Bütün analizler betiklerle yapılmış ve sonuçlar rapor dosyalarına yazılmıştır.

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| 3.5-P1 | 3.2 | – |
| 3.5-P2 | – | (Gentner, 1983) |
| 3.6-P1 | 1, 400, 0, 01 | – |
| 3.7-P2 | 400, 6, 3, 7, 12600 | – |
| 3.7-P3 | 1, 40, 2, 4, 4, 2 | – |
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

**[3.5-P1]**

<!-- kendi cümleleriniz -->


**[3.5-P2]**

<!-- kendi cümleleriniz -->


### 3.6 Sızıntı Önleme ve Kalite Denetimi

**[3.6-P1]**

<!-- kendi cümleleriniz -->


### 3.7 Deney Tasarımı

**[3.7-P1]**

<!-- kendi cümleleriniz -->


**[3.7-P2]**

<!-- kendi cümleleriniz -->


**[3.7-P3]**

<!-- kendi cümleleriniz -->


**[3.7-P4]**

<!-- kendi cümleleriniz -->


**[3.7-P5]**

<!-- kendi cümleleriniz -->


**[3.7-P6]**

<!-- kendi cümleleriniz -->


**[3.7-P7]**

<!-- kendi cümleleriniz -->


**[3.7-P8]**

<!-- kendi cümleleriniz -->


**[3.7-P9]**

<!-- kendi cümleleriniz -->


**[3.7-P10]**

<!-- kendi cümleleriniz -->


### 3.8 İstatistiksel Çözümleme

**[3.8-P1]**

<!-- kendi cümleleriniz -->


**[3.8-P2]**

<!-- kendi cümleleriniz -->


**[3.8-P3]**

<!-- kendi cümleleriniz -->


**[3.8-P4]**

<!-- kendi cümleleriniz -->
