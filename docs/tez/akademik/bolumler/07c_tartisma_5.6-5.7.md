# 5. Tartışma ve Sonuç (5.6–5.7)

10 paragraf, 681 kelime. Kaynak: `Tez_Akademik.docx`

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
- Yöntem ve deney adları (ör. temel istem, ilişkisel soyutlama, doğrulama deneyi) aynen kalır; eş anlamlısını kullanma.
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

**[5.6-P1]** Genel amaçlı yöntemler, söylem ilişkisi dışında yalnızca iki pilot modelle sınanmıştır. Bu nedenle bu aile, bağlaç tabanlı ve hedefli yöntemlerle aynı model ve sorularda karşılaştırılamamıştır. Hedefli yöntemler üç modelle (GPT-5.2, Llama-4-Scout, DeepSeek-R1) sınanmıştır. Bu deneylerde elde edilen sonuçların kapsamı, değerlendirmeye alınmayan Opus-4.5, Gemini-2.5-Pro ve Grok modellerine genişletilemez.

**[5.6-P2]** DDİ yöntemlerinde spaCy’nin küçük dil modeli ve elle hazırlanan sözlükler kullanılmıştır. Bu deneylerden hareketle daha kapsamlı çözümleyicilerin nasıl sonuç vereceği kestirilemez.

**[5.6-P3]** Zor soru kümesi, gerekçe de istenen özgün istemle elde edilen yanıtlara göre seçilmiş, yöntemler ise yalnızca harf istenen temel istemle sınanmıştır. Bu nedenle bir sorunun zorluğu iki istemde farklı olabilir. Zor soru kümesinin birden fazla deneyde kullanılması, bu deneylerin bağımsız tekrarlar olarak değerlendirilmesini engellemektedir. Doğrulama deneyinde ise BIG-bench’e yer verilememiş ve AnaloBench’ten yalnızca 12 uygun soru seçilebilmiştir. Bu deneydeki soruların bir bölümü ana havuzla ortak metin içerdiğinden soruların ana havuzdan tümüyle bağımsız olduğu söylenemez (Bölüm 3.1 ve 4.9).

**[5.6-P4]** Yanıtların hata türleri, yanıt anahtarındaki olası belirsizlikler ve çıkarılan ilişkilerin doğruluğu, kodlayıcı olarak kullanılan Claude tarafından değerlendirilmiştir. Claude’un bir sürümü (Opus 4.5) bu çalışmada sınanan modeller arasında yer aldığından kodlamada yanlılık oluşmuş olabilir. İkinci kodlayıcı ChatGPT ile uyum ilişkilerin doğruluğunda yüksek, hata türlerinde ve yanıt anahtarı değerlendirmesinde düşüktür (Bölüm 4.5 ve 4.10). İkinci kodlayıcının önceki etiketleri görmüş olma olasılığı dışlanamadığından hesaplanan uyum gerçekte olduğundan yüksek olabilir. İki kodlayıcı da yapay zekâ modelidir ve etiketler insan değerlendiriciler tarafından doğrulanmamıştır. Bu nedenle etiketlere dayanan bulgular keşifseldir. Yöntemlerin temel istemle karşılaştırılması ise bu etiketlerden bağımsızdır.

**[5.6-P5]** Model sürümleri sağlayıcı tarafında sabitlenememiştir. İsteklerde sıcaklık değeri 0 olarak belirtilmesine karşın aynı istemin tekrarlarında farklı yanıtlar alınmıştır.

**[5.6-P6]** Araştırma İngilizce çoktan seçmeli görevlerle sınırlandırılmıştır. Açık uçlu yorum gerektiren sorular ve Türkçe anlatılar incelenmemiştir. Diyaloglar için ayrı bir veri seti kullanılmamıştır.

### 5.7 Sonuç ve Öneriler

**[5.7-P1]** Bu tezde, BDM’lerin soyut konuşma anlama yeteneği kısa anlatılar üzerinden ele alınmış ve bu görevlerdeki doğruluğunu artırmak amacıyla isteme bilgi ekleyen DDİ yöntemlerinin karşılaştırmalı analizi yapılmıştır. Genel amaçlı dilbilimsel zenginleştirmeyle (AS1) tutarlı bir doğruluk artışı saptanmamıştır. Pilot modellerde doğruluk temel isteme göre 5–14 puan daha düşük ölçülmüş, ancak bu farklar istatistiksel olarak anlamlı bulunmamıştır. Ana modellerde NER ve NER+W2V için farklar −4.0 ile +0.3 puan arasında değişmiş, yedi koşu birlikte değerlendirildiğinde NER+W2V ile doğruluk 1.2 puan daha düşük ölçülmüştür (%95 GA [−2.2, −0.1]). Bağlaç tabanlı ve hedefli anlatı yöntemlerinde de (AS2) tutarlı bir artış gözlenmemiştir. Doğruluk farkları bağlaç tabanlı yöntemlerde −2.3 ile +1.9, hedefli yöntemlerde −1.9 ile +2.3 puan arasındadır. Yöntem aileleri farklı model ve soru kümelerinde sınandığından bu aralıklara göre bir üstünlük sıralaması yapılamaz. Aynı soru ve modellerde sınanan bağlaç tabanlı ve hedefli yöntemler arasında da belirgin bir fark gözlenmemiştir (Çizelge 5.2). İlişkisel soyutlamanın doğrulama deneyinde gözlenen +0.4 puanlık farkın güven aralığı sıfırı içermektedir (%95 GA [−1.5, 2.4]).

**[5.7-P2]** Hata örüntülerine ilişkin incelemede (AS3) modellerin çoğunlukla aynı çeldiriciyi seçtiği görülmüştür. İncelenen sözcük benzerliği ölçüleri ve anlatı özellikleri bu eğilimi açıklamakta yetersiz kalmıştır. Bazı sorularda doğru kabul edilen seçeneğin tartışmaya açık olması, yorum farklılıklarının ayrıca incelenmesini gerektirmektedir. Gözlenen kazanımların aynı istemin tekrarlarında ortaya çıkan değişkenlikten güvenilir biçimde ayırt edilebildiğine ilişkin yeterli kanıt elde edilememiştir (AS4). Tekrarlarda yanıt değişim oranı deney koşuluna göre %3.8 ile %22.5 arasında değişmiştir. Bu oran, değişimin sıklığını gösterir. Doğruluğun artması için düzelen yanıt sayısının bozulan yanıt sayısını aşması gerekir. Doğrulama deneyinde bu iki sayı birbirine yakın bulunmuştur.

**[5.7-P3]** Çalışmanın alana katkısı üç noktada özetlenebilir. Birincisi, isteme bilgi ekleyen 20 kural tabanlı DDİ yöntemi eşleştirilmiş bir tasarımla değerlendirilmiş ve bağlaç tabanlı yöntemler ile hedefli yöntemler aynı soru ve modellerde karşılaştırılmıştır. İkincisi, doğruluk farkları aynı istemin tekrarlarında görülen yanıt değişimiyle birlikte ele alınmıştır. Küçük bir örneklemde öne çıkan yöntem, önceden kaydedilen hipotezlerle yeni sorularda sınanmış ve ilk deneyde gözlenen artış tekrarlanmamıştır. Üçüncüsü, sorular, istemler, model yanıtları ve analiz betikleri açık olarak paylaşılmıştır. Böylece sonuçlar yeniden incelenebilir ve yeni yöntemler aynı sorularda sınanabilir.

**[5.7-P4]** Birden fazla yoruma açık görünen soruların öncelikle bağımsız insan değerlendiriciler tarafından incelenmesi önerilmektedir. Ek bilginin içeriği ile sunuluş biçiminin etkilerini ayırmak için ön kaydı hazırlanan deneyde temel istem, nötr biçim kontrolü ve süzgeçli ilişkisel soyutlama karşılaştırılabilir. Gelecek çalışmalarda aynı istemin tekrarlarından elde edilen sonuçların, doğru ve yanlış yanıtlar arasındaki geçişlerle birlikte raporlanması önerilmektedir. Bulguların farklı koşullarda ne ölçüde geçerli olduğu, öğrenilmiş anlamsal çözümleyiciler, Türkçe anlatılar ve açık uçlu sorular kullanılarak incelenebilir.

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| 5.6-P3 | 12, 3.1, 4.9 | – |
| 5.6-P4 | 4.5, 4.5, 4.10 | – |
| 5.6-P5 | 0 | – |
| 5.7-P1 | 5–14, −4.0, +0.3, 1.2, %95, −2.2, −0.1, −2.3, +1.9, −1.9, +2.3, 5.2, +0.4, %95, −1.5, 2.4 | – |
| 5.7-P2 | %3.8, %22.5 | – |
| 5.7-P3 | 20 | – |

## 4. Benim metnim

### 5.6 Sınırlılıklar

**[5.6-P1]** Genel amaçlı yöntemler, söylem ilişkisi dışında yalnızca iki pilot modelle sınanmıştır. Bu nedenle bu aile, bağlaç tabanlı ve hedefli yöntemlerle aynı model ve sorularda karşılaştırılamamıştır. Hedefli yöntemler üç modelle (GPT-5.2, Llama-4-Scout, DeepSeek-R1) sınanmıştır. Bu deneylerde elde edilen sonuçların kapsamı, değerlendirmeye alınmayan Opus-4.5, Gemini-2.5-Pro ve Grok modellerine genişletilemez.


**[5.6-P2]** DDİ yöntemlerinde spaCy’nin küçük dil modeli ve elle hazırlanan sözlükler kullanılmıştır. Bu deneylerden hareketle daha kapsamlı çözümleyicilerin nasıl sonuç vereceği kestirilemez.


**[5.6-P3]** Zor soru kümesi, gerekçe de istenen özgün istemle elde edilen yanıtlara göre seçilmiş, yöntemler ise yalnızca harf istenen temel istemle sınanmıştır. Bu nedenle bir sorunun zorluğu iki istemde farklı olabilir. Zor soru kümesinin birden fazla deneyde kullanılması, bu deneylerin bağımsız tekrarlar olarak değerlendirilmesini engellemektedir. Doğrulama deneyinde ise BIG-bench’e yer verilememiş ve AnaloBench’ten yalnızca 12 uygun soru seçilebilmiştir. Bu deneydeki soruların bir bölümü ana havuzla ortak metin içerdiğinden soruların ana havuzdan tümüyle bağımsız olduğu söylenemez (Bölüm 3.1 ve 4.9).


**[5.6-P4]** Yanıtların hata türleri, yanıt anahtarındaki olası belirsizlikler ve çıkarılan ilişkilerin doğruluğu, kodlayıcı olarak kullanılan Claude tarafından değerlendirilmiştir. Claude’un bir sürümü (Opus 4.5) bu çalışmada sınanan modeller arasında yer aldığından kodlamada yanlılık oluşmuş olabilir. İkinci kodlayıcı ChatGPT ile uyum ilişkilerin doğruluğunda yüksek, hata türlerinde ve yanıt anahtarı değerlendirmesinde düşüktür (Bölüm 4.5 ve 4.10). İkinci kodlayıcının önceki etiketleri görmüş olma olasılığı dışlanamadığından hesaplanan uyum gerçekte olduğundan yüksek olabilir. İki kodlayıcı da yapay zekâ modelidir ve etiketler insan değerlendiriciler tarafından doğrulanmamıştır. Bu nedenle etiketlere dayanan bulgular keşifseldir. Yöntemlerin temel istemle karşılaştırılması ise bu etiketlerden bağımsızdır.


**[5.6-P5]** Model sürümleri sağlayıcı tarafında sabitlenememiştir. İsteklerde sıcaklık değeri 0 olarak belirtilmesine karşın aynı istemin tekrarlarında farklı yanıtlar alınmıştır.


**[5.6-P6]** Araştırma İngilizce çoktan seçmeli görevlerle sınırlandırılmıştır. Açık uçlu yorum gerektiren sorular ve Türkçe anlatılar incelenmemiştir. Diyaloglar için ayrı bir veri seti kullanılmamıştır.


### 5.7 Sonuç ve Öneriler

**[5.7-P1]** Bu tezde, BDM’lerin soyut konuşma anlama yeteneği kısa anlatılar üzerinden ele alınmış ve bu görevlerdeki doğruluğunu artırmak amacıyla isteme bilgi ekleyen DDİ yöntemlerinin karşılaştırmalı analizi yapılmıştır. Genel amaçlı dilbilimsel zenginleştirmeyle (AS1) tutarlı bir doğruluk artışı saptanmamıştır. Pilot modellerde doğruluk temel isteme göre 5–14 puan daha düşük ölçülmüş, ancak bu farklar istatistiksel olarak anlamlı bulunmamıştır. Ana modellerde NER ve NER+W2V için farklar −4.0 ile +0.3 puan arasında değişmiş, yedi koşu birlikte değerlendirildiğinde NER+W2V ile doğruluk 1.2 puan daha düşük ölçülmüştür (%95 GA [−2.2, −0.1]). Bağlaç tabanlı ve hedefli anlatı yöntemlerinde de (AS2) tutarlı bir artış gözlenmemiştir. Doğruluk farkları bağlaç tabanlı yöntemlerde −2.3 ile +1.9, hedefli yöntemlerde −1.9 ile +2.3 puan arasındadır. Yöntem aileleri farklı model ve soru kümelerinde sınandığından bu aralıklara göre bir üstünlük sıralaması yapılamaz. Aynı soru ve modellerde sınanan bağlaç tabanlı ve hedefli yöntemler arasında da belirgin bir fark gözlenmemiştir (Çizelge 5.2). İlişkisel soyutlamanın doğrulama deneyinde gözlenen +0.4 puanlık farkın güven aralığı sıfırı içermektedir (%95 GA [−1.5, 2.4]).


**[5.7-P2]** Hata örüntülerine ilişkin incelemede (AS3) modellerin çoğunlukla aynı çeldiriciyi seçtiği görülmüştür. İncelenen sözcük benzerliği ölçüleri ve anlatı özellikleri bu eğilimi açıklamakta yetersiz kalmıştır. Bazı sorularda doğru kabul edilen seçeneğin tartışmaya açık olması, yorum farklılıklarının ayrıca incelenmesini gerektirmektedir. Gözlenen kazanımların aynı istemin tekrarlarında ortaya çıkan değişkenlikten güvenilir biçimde ayırt edilebildiğine ilişkin yeterli kanıt elde edilememiştir (AS4). Tekrarlarda yanıt değişim oranı deney koşuluna göre %3.8 ile %22.5 arasında değişmiştir. Bu oran, değişimin sıklığını gösterir. Doğruluğun artması için düzelen yanıt sayısının bozulan yanıt sayısını aşması gerekir. Doğrulama deneyinde bu iki sayı birbirine yakın bulunmuştur.


**[5.7-P3]** Çalışmanın alana katkısı üç noktada özetlenebilir. Birincisi, isteme bilgi ekleyen 20 kural tabanlı DDİ yöntemi eşleştirilmiş bir tasarımla değerlendirilmiş ve bağlaç tabanlı yöntemler ile hedefli yöntemler aynı soru ve modellerde karşılaştırılmıştır. İkincisi, doğruluk farkları aynı istemin tekrarlarında görülen yanıt değişimiyle birlikte ele alınmıştır. Küçük bir örneklemde öne çıkan yöntem, önceden kaydedilen hipotezlerle yeni sorularda sınanmış ve ilk deneyde gözlenen artış tekrarlanmamıştır. Üçüncüsü, sorular, istemler, model yanıtları ve analiz betikleri açık olarak paylaşılmıştır. Böylece sonuçlar yeniden incelenebilir ve yeni yöntemler aynı sorularda sınanabilir.


**[5.7-P4]** Birden fazla yoruma açık görünen soruların öncelikle bağımsız insan değerlendiriciler tarafından incelenmesi önerilmektedir. Ek bilginin içeriği ile sunuluş biçiminin etkilerini ayırmak için ön kaydı hazırlanan deneyde temel istem, nötr biçim kontrolü ve süzgeçli ilişkisel soyutlama karşılaştırılabilir. Gelecek çalışmalarda aynı istemin tekrarlarından elde edilen sonuçların, doğru ve yanlış yanıtlar arasındaki geçişlerle birlikte raporlanması önerilmektedir. Bulguların farklı koşullarda ne ölçüde geçerli olduğu, öğrenilmiş anlamsal çözümleyiciler, Türkçe anlatılar ve açık uçlu sorular kullanılarak incelenebilir.
