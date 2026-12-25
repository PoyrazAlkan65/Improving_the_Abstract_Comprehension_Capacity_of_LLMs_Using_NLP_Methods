# 5. Tartışma ve Sonuç (5.6–5.7)

9 paragraf, 421 kelime. Kaynak: `Tez_Akademik.docx`

## 1. ChatGPT istemi

```text
Sen Türkçe akademik yazım konusunda deneyimli bir tez editörüsün. Aşağıda bir yüksek lisans tezinin "5. Tartışma ve Sonuç (5.6–5.7)" bölümü var.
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
- Bulguyu tekrarlayan cümle ile yorumlayan cümleyi ayırt et; gereksiz tekrarı göster.
- Nedensellik bildiren ifadeleri denetle; veriyle desteklenmeyen kesinlik varsa uyar.
- Sonuç bölümünün AS1–AS4'ün her birine açık yanıt verip vermediğini denetle.
- Sınırlılıkları yumuşatma; önerilerin bulgulardan çıkıp çıkmadığını değerlendir.
- Yöntem ailelerinin aralıkları bir üstünlük sıralaması değildir; bu uyarıyı koru.
```

## 2. Mevcut metin

### 5.6 Sınırlılıklar

**[5.6-P1]** Faz G’de üç model (GPT-5.2, Llama-4-Scout, DeepSeek-R1) kullanılmıştır. Bu aşamada elde edilen sonuçların kapsamı, değerlendirmeye alınmayan Opus-4.5, Gemini-2.5-Pro ve Grok modellerine genişletilemez.

**[5.6-P2]** DDİ yöntemlerinde spaCy’nin küçük dil modeli ve elle hazırlanan sözlükler kullanılmıştır. Bu deneylerden hareketle daha kapsamlı çözümleyicilerin nasıl sonuç vereceği kestirilemez.

**[5.6-P3]** “Zor 35” soru kümesinin birden fazla aşamada kullanılması, bu aşamaların bağımsız tekrarlar olarak değerlendirilmesini engellemektedir. Bağımsız doğrulama aşaması G3’te ise BIG-bench’e yer verilememiş ve AnaloBench’ten yalnızca 12 uygun soru seçilebilmiştir.

**[5.6-P4]** Yanıt anahtarındaki olası belirsizlikler ve çıkarılan ilişkilerin doğruluğu, kodlayıcı olarak kullanılan BDM’ler tarafından değerlendirilmiştir. Bu değerlendirmelerin insan denetimi tamamlanmamıştır.

**[5.6-P5]** Model sürümleri sağlayıcı tarafında sabitlenememiştir. İsteklerde sıcaklık değeri 0 olarak belirtilmesine karşın aynı istemin tekrarlarında farklı yanıtlar alınmıştır.

**[5.6-P6]** Araştırma İngilizce çoktan seçmeli görevlerle sınırlandırılmıştır. Açık uçlu yorum gerektiren sorular ve Türkçe anlatılar incelenmemiştir. Diyaloglar için ayrı bir veri seti kullanılmamıştır.

### 5.7 Sonuç ve Öneriler

**[5.7-P1]** Bu tezde, BDM’lerin soyut anlatı anlama görevlerindeki doğruluğunu artırmak amacıyla isteme bilgi ekleyen DDİ yöntemlerinin karşılaştırmalı analizi yapılmıştır. Genel amaçlı dilbilimsel zenginleştirmeyle (AS1) tutarlı bir doğruluk artışı saptanmamıştır. Pilot modellerde doğruluk 5–14 puan düşmüş, ana modellerde NER ve NER+W2V için farklar −4 ile +0.3 puan arasında değişmiştir. Bağlaç tabanlı ve hedefli anlatı yöntemlerinde de (AS2) tutarlı bir artış gözlenmemiştir. Doğruluk farkları bağlaç tabanlı yöntemlerde −2.3 ile +1.9, hedefli yöntemlerde −1.9 ile +2.3 puan arasındadır. Yöntem aileleri farklı model ve soru kümelerinde sınandığından bu aralıklara göre bir üstünlük sıralaması yapılamaz. Aynı soru ve modellerde sınanan bağlaç tabanlı ve hedefli yöntemler arasında da belirgin bir fark gözlenmemiştir (Çizelge 5.2). D22’nin bağımsız testinde gözlenen +0.4 puanlık farkın güven aralığı sıfırı içermektedir (%95 GA [−1.5, 2.4]).

**[5.7-P2]** Hata örüntülerine ilişkin incelemede (AS3) modellerin çoğunlukla aynı çeldiriciyi seçtiği görülmüştür. İncelenen sözcük benzerliği ölçüleri ve anlatı özellikleri bu eğilimi açıklamakta yetersiz kalmıştır. Bazı sorularda doğru kabul edilen seçeneğin tartışmaya açık olması, yorum farklılıklarının ayrıca incelenmesini gerektirmektedir. Gözlenen kazanımların aynı istemin tekrarlarında ortaya çıkan değişkenlikten güvenilir biçimde ayırt edilebildiğine ilişkin yeterli kanıt elde edilememiştir (AS4). Tekrarlarda yanıt değişim oranı deney koşuluna göre %3.8 ile %22.5 arasında değişmiştir. Bu oran, değişimin sıklığını gösterir. Doğruluğun artması için düzelen yanıt sayısının bozulan yanıt sayısını aşması gerekir. D22’nin bağımsız testinde bu iki sayı birbirine yakın bulunmuştur.

**[5.7-P3]** Birden fazla yoruma açık görünen soruların öncelikle bağımsız insan değerlendiriciler tarafından incelenmesi önerilmektedir. Ek bilginin içeriği ile sunuluş biçiminin etkilerini ayırmak için ön kaydı hazırlanan deneyde temel istem (B00), nötr biçim kontrolü (F01) ve bağlama duyarlı ilişkisel soyutlama (D27) karşılaştırılabilir. Gelecek çalışmalarda aynı istemin tekrarlarından elde edilen sonuçların, doğru ve yanlış yanıtlar arasındaki geçişlerle birlikte raporlanması önerilmektedir. Bulguların farklı koşullarda ne ölçüde geçerli olduğu, öğrenilmiş anlamsal çözümleyiciler, Türkçe anlatılar ve açık uçlu sorular kullanılarak incelenebilir.

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| 5.6-P3 | 35, 12 | – |
| 5.6-P5 | 0 | – |
| 5.7-P1 | 5–14, −4, +0.3, −2.3, +1.9, −1.9, +2.3, 5.2, +0.4, %95, −1.5, 2.4 | – |
| 5.7-P2 | %3.8, %22.5 | – |

## 4. Benim metnim

### 5.6 Sınırlılıklar

**[5.6-P1]** Faz G’de üç model (GPT-5.2, Llama-4-Scout, DeepSeek-R1) kullanılmıştır. Bu aşamada elde edilen sonuçların kapsamı, değerlendirmeye alınmayan Opus-4.5, Gemini-2.5-Pro ve Grok modellerine genişletilemez.


**[5.6-P2]** DDİ yöntemlerinde spaCy’nin küçük dil modeli ve elle hazırlanan sözlükler kullanılmıştır. Bu deneylerden hareketle daha kapsamlı çözümleyicilerin nasıl sonuç vereceği kestirilemez.


**[5.6-P3]** “Zor 35” soru kümesinin birden fazla aşamada kullanılması, bu aşamaların bağımsız tekrarlar olarak değerlendirilmesini engellemektedir. Bağımsız doğrulama aşaması G3’te ise BIG-bench’e yer verilememiş ve AnaloBench’ten yalnızca 12 uygun soru seçilebilmiştir.


**[5.6-P4]** Yanıt anahtarındaki olası belirsizlikler ve çıkarılan ilişkilerin doğruluğu, kodlayıcı olarak kullanılan BDM’ler tarafından değerlendirilmiştir. Bu değerlendirmelerin insan denetimi tamamlanmamıştır.


**[5.6-P5]** Model sürümleri sağlayıcı tarafında sabitlenememiştir. İsteklerde sıcaklık değeri 0 olarak belirtilmesine karşın aynı istemin tekrarlarında farklı yanıtlar alınmıştır.


**[5.6-P6]** Araştırma İngilizce çoktan seçmeli görevlerle sınırlandırılmıştır. Açık uçlu yorum gerektiren sorular ve Türkçe anlatılar incelenmemiştir. Diyaloglar için ayrı bir veri seti kullanılmamıştır.


### 5.7 Sonuç ve Öneriler

**[5.7-P1]** Bu tezde, BDM’lerin soyut anlatı anlama görevlerindeki doğruluğunu artırmak amacıyla isteme bilgi ekleyen DDİ yöntemlerinin karşılaştırmalı analizi yapılmıştır. Genel amaçlı dilbilimsel zenginleştirmeyle (AS1) tutarlı bir doğruluk artışı saptanmamıştır. Pilot modellerde doğruluk 5–14 puan düşmüş, ana modellerde NER ve NER+W2V için farklar −4 ile +0.3 puan arasında değişmiştir. Bağlaç tabanlı ve hedefli anlatı yöntemlerinde de (AS2) tutarlı bir artış gözlenmemiştir. Doğruluk farkları bağlaç tabanlı yöntemlerde −2.3 ile +1.9, hedefli yöntemlerde −1.9 ile +2.3 puan arasındadır. Yöntem aileleri farklı model ve soru kümelerinde sınandığından bu aralıklara göre bir üstünlük sıralaması yapılamaz. Aynı soru ve modellerde sınanan bağlaç tabanlı ve hedefli yöntemler arasında da belirgin bir fark gözlenmemiştir (Çizelge 5.2). D22’nin bağımsız testinde gözlenen +0.4 puanlık farkın güven aralığı sıfırı içermektedir (%95 GA [−1.5, 2.4]).


**[5.7-P2]** Hata örüntülerine ilişkin incelemede (AS3) modellerin çoğunlukla aynı çeldiriciyi seçtiği görülmüştür. İncelenen sözcük benzerliği ölçüleri ve anlatı özellikleri bu eğilimi açıklamakta yetersiz kalmıştır. Bazı sorularda doğru kabul edilen seçeneğin tartışmaya açık olması, yorum farklılıklarının ayrıca incelenmesini gerektirmektedir. Gözlenen kazanımların aynı istemin tekrarlarında ortaya çıkan değişkenlikten güvenilir biçimde ayırt edilebildiğine ilişkin yeterli kanıt elde edilememiştir (AS4). Tekrarlarda yanıt değişim oranı deney koşuluna göre %3.8 ile %22.5 arasında değişmiştir. Bu oran, değişimin sıklığını gösterir. Doğruluğun artması için düzelen yanıt sayısının bozulan yanıt sayısını aşması gerekir. D22’nin bağımsız testinde bu iki sayı birbirine yakın bulunmuştur.


**[5.7-P3]** Birden fazla yoruma açık görünen soruların öncelikle bağımsız insan değerlendiriciler tarafından incelenmesi önerilmektedir. Ek bilginin içeriği ile sunuluş biçiminin etkilerini ayırmak için ön kaydı hazırlanan deneyde temel istem (B00), nötr biçim kontrolü (F01) ve bağlama duyarlı ilişkisel soyutlama (D27) karşılaştırılabilir. Gelecek çalışmalarda aynı istemin tekrarlarından elde edilen sonuçların, doğru ve yanlış yanıtlar arasındaki geçişlerle birlikte raporlanması önerilmektedir. Bulguların farklı koşullarda ne ölçüde geçerli olduğu, öğrenilmiş anlamsal çözümleyiciler, Türkçe anlatılar ve açık uçlu sorular kullanılarak incelenebilir.
