# Özet

2 paragraf, 233 kelime. Kaynak: `Tez_Akademik.docx`

## 1. ChatGPT istemi

```text
Sen Türkçe akademik yazım konusunda deneyimli bir tez editörüsün. Aşağıda bir yüksek lisans tezinin "Özet" bölümü var.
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
- Sıra şöyle olmalı: problem, amaç, yöntem, bulgular, sonuç. Eksik veya yeri yanlış olan varsa belirt.
- Metin tek paragraf ve bir sayfa kalmalı; uzatma.
- Tezi okumamış birinin anlayamayacağı ifadeleri işaretle.
```

## 2. Mevcut metin

### ÖZET

**[OZET-P1]** Bir hikâyeye uygun atasözünü seçmek, bir fabldan ders çıkarmak ve farklı anlatılar arasında benzerlik kurmak soyut konuşma anlama becerisi gerektirir. Bu çalışmanın amacı, büyük dil modellerinin (BDM) bu görevlerdeki doğruluğunu artırmak için isteme bilgi ekleyen doğal dil işleme (DDİ) yöntemlerinin karşılaştırmalı analizini yapmaktır. BIG-bench, ARN, MORABLES ve AnaloBench’ten seçilen 400 soru için altı modelden 12600 yanıt alınmıştır. İlk ölçümlerde varlık etiketleri ve sözcük vektörlerinden elde edilen bilgilerle tutarlı bir doğruluk artışı gözlenmemiştir. Ardından geliştirilen 25’ten fazla yöntem genel amaçlı, bağlaç tabanlı ve hedefli anlatı yöntemleri olarak gruplandırılmıştır. Toplam 4828 çağrıda her yöntem aynı soru ve model çiftlerinde temel istemle karşılaştırılmıştır. Yanıt değişkenliğini ölçmek için aynı istemler tekrarlanmıştır. Temel isteme göre doğruluk farkları iki pilot modelde sınanan genel amaçlı yöntemlerde −13.8 ile −5.0, bağlaç tabanlı yöntemlerde −2.3 ile +1.9, hedefli yöntemlerde −1.9 ile +2.3 yüzde puanı arasında değişmiştir. Holm düzeltmesinden sonra 32 karşılaştırmanın hiçbirinde istatistiksel olarak anlamlı bir artış saptanmamıştır. İlişkisel soyutlama yöntemi, önceden kaydedilen hipotezler doğrultusunda 152 yeni soruda üç modelle sınanmıştır. Toplam 456 yanıt çiftinde 10 yanlış yanıt düzelmiş, 8 doğru yanıt bozulmuştur. Doğruluk farkı +0.4 yüzde puanıdır (%95 güven aralığı −1.5 ile +2.4). Modeller yanlış yanıt verdiklerinde çoğunlukla aynı çeldiriciyi seçmiştir. Sözcük benzerliği bu eğilimi açıklamakta yetersiz kalmıştır. İncelenen görevlerde kural tabanlı yöntemlerle çıkarılan bilgilerin isteme eklenmesinin doğruluğu tutarlı biçimde artırdığına ilişkin yeterli kanıt elde edilememiştir.

**[OZET-P2]** Anahtar kelimeler: Büyük dil modelleri, Doğal dil işleme, İstem zenginleştirme, Ön kayıt, Soyut anlatı anlama

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| OZET-P1 | 400, 12600, 25, 4828, −13.8, −5.0, −2.3, +1.9, −1.9, +2.3, 32, 152, 456, 10, 8, +0.4, %95, −1.5, +2.4 | – |

## 4. Benim metnim

### ÖZET

**[OZET-P1]** Bir hikâyeye uygun atasözünü seçmek, bir fabldan ders çıkarmak ve farklı anlatılar arasında benzerlik kurmak soyut konuşma anlama becerisi gerektirir. Bu çalışmanın amacı, büyük dil modellerinin (BDM) bu görevlerdeki doğruluğunu artırmak için isteme bilgi ekleyen doğal dil işleme (DDİ) yöntemlerinin karşılaştırmalı analizini yapmaktır. BIG-bench, ARN, MORABLES ve AnaloBench’ten seçilen 400 soru için altı modelden 12600 yanıt alınmıştır. İlk ölçümlerde varlık etiketleri ve sözcük vektörlerinden elde edilen bilgilerle tutarlı bir doğruluk artışı gözlenmemiştir. Ardından geliştirilen 25’ten fazla yöntem genel amaçlı, bağlaç tabanlı ve hedefli anlatı yöntemleri olarak gruplandırılmıştır. Toplam 4828 çağrıda her yöntem aynı soru ve model çiftlerinde temel istemle karşılaştırılmıştır. Yanıt değişkenliğini ölçmek için aynı istemler tekrarlanmıştır. Temel isteme göre doğruluk farkları iki pilot modelde sınanan genel amaçlı yöntemlerde −13.8 ile −5.0, bağlaç tabanlı yöntemlerde −2.3 ile +1.9, hedefli yöntemlerde −1.9 ile +2.3 yüzde puanı arasında değişmiştir. Holm düzeltmesinden sonra 32 karşılaştırmanın hiçbirinde istatistiksel olarak anlamlı bir artış saptanmamıştır. İlişkisel soyutlama yöntemi, önceden kaydedilen hipotezler doğrultusunda 152 yeni soruda üç modelle sınanmıştır. Toplam 456 yanıt çiftinde 10 yanlış yanıt düzelmiş, 8 doğru yanıt bozulmuştur. Doğruluk farkı +0.4 yüzde puanıdır (%95 güven aralığı −1.5 ile +2.4). Modeller yanlış yanıt verdiklerinde çoğunlukla aynı çeldiriciyi seçmiştir. Sözcük benzerliği bu eğilimi açıklamakta yetersiz kalmıştır. İncelenen görevlerde kural tabanlı yöntemlerle çıkarılan bilgilerin isteme eklenmesinin doğruluğu tutarlı biçimde artırdığına ilişkin yeterli kanıt elde edilememiştir.


**[OZET-P2]** Anahtar kelimeler: Büyük dil modelleri, Doğal dil işleme, İstem zenginleştirme, Ön kayıt, Soyut anlatı anlama
