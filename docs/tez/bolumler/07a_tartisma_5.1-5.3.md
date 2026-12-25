# 5. Tartışma ve Sonuç (5.1–5.3)

9 paragraf, 452 kelime. Kaynak: `Tez_Taslak_v2.docx`

## 1. ChatGPT istemi

```text
Sen Türkçe akademik yazım konusunda deneyimli bir tez editörüsün. Aşağıda bir yüksek lisans tezinin "5. Tartışma ve Sonuç (5.1–5.3)" bölümü var.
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
```

## 2. Mevcut metin

### 5. TARTIŞMA VE SONUÇ

**[5-P1]** Bu bölümde bulgular önce kendi aralarında değerlendirilmiş, ardından literatürle karşılaştırılmış ve sonuçlar araştırma sorularına göre özetlenmiştir.

### 5.1 Bulguların Genel Değerlendirmesi

**[5.1-P1]** İlk deneylerde en dikkat çekici sonuç, ilişkisel soyutlama yönteminin (D22) MORABLES alt grubunda sağladığı 10 puanlık artıştı. Aynı yöntem daha geniş bir MORABLES örnekleminde sınandığında temel istemle arasındaki fark sıfıra indi. Bağımsız testteki 152 sorunun tamamı dikkate alındığında ise üç modelden elde edilen 456 yanıt çiftinde D22 lehine yalnızca iki ek doğru yanıt vardı. Bu sayı +0.4 yüzde puanlık bir farka karşılık gelmektedir (%95 GA [−1.5, 2.4]).

**[5.1-P2]** Genel amaçlı, bağlaç tabanlı ve hedefli yöntemler için yapılan 32 karşılaştırmanın hiçbirinde Holm düzeltmesinden sonra B00’a göre anlamlı bir artış görülmemiştir. D22 için G2 ve G3 birlikte değerlendirildiğinde fark +0.9 puandır (%95 GA [−1.0, 2.7]). Bu betimsel tahmin, küçük bir artışla da küçük bir düşüşle de uyumludur. Sonuçların kapsamı, çalışmada kullanılan kural tabanlı yöntemler ve küçük ölçekli çözümleyicilerle sınırlıdır.

### 5.2 Yanıltıcı Kazanımlar: Seçim Etkisi, Taban–Tavan Asimetrisi ve Kazananın Laneti

**[5.2-P1]** İlk denemelerde gözlenen artışların neden tekrarlanmadığını anlamak için soruların nasıl seçildiğini, başlangıç doğruluğunu ve kaç alt grubun karşılaştırıldığını birlikte değerlendirmek gerekir.

**[5.2-P2]** Seçim etkisi ve ortalamaya dönüş. “Zor 35” kümesine, özgün istemle doğruluk oranı %20’yi aşmayan sorular alınmıştır. Bu seçim, ilk ölçümde rastlantısal olarak düşük sonuç veren soruları da kapsayabilir. Dolayısıyla yöntem değişmese bile ikinci ölçümde ortalama doğruluk yükselebilir. Ana verideki özgün istem ortalaması (%6.0) ile X01 doğruluğu (%12.4) arasındaki farkın bir bölümü bu yolla açıklanabilir. Faz 1’in zor soru grubunda aynı B00 istemiyle iki ölçümde %28.1 ve %18.8 doğruluk elde edilmesi, sonuçların tekrardan tekrara değişebildiğini gösterir. G1’de önceki B00 ölçümü ile eşzamanlı tekrar arasındaki fark 0.0 puandır. Yeni ölçümle karşılaştırıldığında yöntemlerin önceki üstünlüğü kaybolmuştur.

**[5.2-P3]** Taban–tavan asimetrisi. Başlangıç doğruluğu sıfıra yakınsa düşüş, %100’e yakınsa artış için çok az pay vardır. Bu nedenle yanıt değişkenliği zor sorularda artış, kolay sorularda düşüş izlenimi yaratabilir. G2’de D18’in doğruluk farkı zor sorularda +9.1, orta güçlükteki sorularda −4.2 puandır. D25 için aynı farklar sırasıyla +3.0 ve −6.2 puandır (Şekil 5.1).

**[5.2-P4]** Kazananın laneti. G2’de MORABLES için ölçülen 10 puanlık fark, 30 gözlemde üç ek doğru yanıta karşılık gelir. Yöntem, veri seti, zorluk ve model bakımından çok sayıda alt grup karşılaştırıldığında, en büyük farkın gözlendiği grubu seçmek yöntemin etkisini olduğundan büyük gösterebilir. Nitekim üç kat genişletilen bağımsız MORABLES örnekleminde D22 ile B00 arasındaki fark 0.0 puana inmiştir (%95 GA [−1.9, 2.2]).

> *Şekil 5.1 G2'de zorluk bandına göre doğruluk farkı. Parantez içinde bandın B00 doğruluğu verilmiştir*

### 5.3 Yöntem Ailelerinin Karşılaştırılması

**[5.3-P1]** Yöntem aileleri; ekledikleri bilgi, uzunlukları ve sonuçları açısından Çizelge 5.1'de karşılaştırılmıştır.

> *Çizelge 5.1 Yöntem ailelerinin karşılaştırması*

| Aile | Eklenen bilgi | Modeller | Δ aralığı | Gözlem |
| --- | --- | --- | --- | --- |
| Genel amaçlı (D04–D10, D11) | Üst kavram, anlam ayrımı, bağımlılık, rol, söylem, dönüm noktası | 2 pilot | −13.8 … −5.0 | Uzun ve yoğun bloklar en çok kaybettirdi; C01 de aynı örüntüyü verdi |
| Düşünce zinciri (X01) | Yapılandırılmış akıl yürütme talimatı | 6 tez | +5.2 | Yanıtların %78'i aynı yanlış |
| Bağlaç (D08-ng, D13–D16, CDPE) | Bağlaç, söylem ilişkisi, eş anlamlılar | 3–5 tez | −2.3 … +1.9 | Yanıtların %83–89'u B00 ile aynı |
| Hedefli anlatı (D18–D25) | Amaç–sonuç, kırılma, durum geçişi, ilişki, yönlendirme | 3 tez | −1.9 … +2.3 | Hedefsiz kontrol D24'ten farklı değil |
| Bağımsız doğrulama (G3 D22) | İlişkisel soyutlama | 3 tez | +0.4 | Fallback grubu ile aynı (0.0) |

**[5.3-P2]** Pilot modellerde 5 ile 14 puan arasında değişen doğruluk kayıpları, ana deneylerde kullanılan modellerde belirgin biçimde küçülmüştür. Bu modellerde bağlaç tabanlı ve hedefli yöntemlerin farkları −2.3 ile +2.3 puan arasında kalmış, yanıtların %84–95’i değişmemiştir. G2’de yöntemler B00’dan %12–16 oranında farklı yanıt üretirken aynı istemin tekrarında bu oran %16.3’tür. G3’te karşılık gelen oranlar yaklaşık %5 ve %3.8’dir. Hedefli yöntemler, belirli bir hata türüne odaklanmayan D24 ve yalnızca rehber cümle ekleyen C01 karşısında da belirgin bir üstünlük göstermemiştir.

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| 5.1-P1 | 10, 152, 456, +0.4, %95, −1.5, 2.4 | – |
| 5.1-P2 | 32, +0.9, %95, −1.0, 2.7 | – |
| 5.2-P2 | 35, %20, %6.0, %12.4, 1, %28.1, %18.8, 0.0 | – |
| 5.2-P3 | %100, +9.1, −4.2, +3.0, −6.2, 5.1 | – |
| 5.2-P4 | 10, 30, 0.0, %95, −1.9, 2.2 | – |
| 5.3-P1 | 5.1 | – |
| 5.3-P2 | 5, 14, −2.3, +2.3, %84–95, %12–16, %16.3, %5, %3.8 | – |

## 4. Benim metnim

### 5. TARTIŞMA VE SONUÇ

**[5-P1]**

<!-- kendi cümleleriniz -->


### 5.1 Bulguların Genel Değerlendirmesi

**[5.1-P1]**

<!-- kendi cümleleriniz -->


**[5.1-P2]**

<!-- kendi cümleleriniz -->


### 5.2 Yanıltıcı Kazanımlar: Seçim Etkisi, Taban–Tavan Asimetrisi ve Kazananın Laneti

**[5.2-P1]**

<!-- kendi cümleleriniz -->


**[5.2-P2]**

<!-- kendi cümleleriniz -->


**[5.2-P3]**

<!-- kendi cümleleriniz -->


**[5.2-P4]**

<!-- kendi cümleleriniz -->


### 5.3 Yöntem Ailelerinin Karşılaştırılması

**[5.3-P1]**

<!-- kendi cümleleriniz -->


**[5.3-P2]**

<!-- kendi cümleleriniz -->
