# 5. Tartışma ve Sonuç (5.1–5.3)

11 paragraf, 696 kelime. Kaynak: `Tez_Akademik.docx`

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

**[5-P1]** Bu bölümde, ilk deneylerde gözlenen doğruluk farklarının sonraki ölçümlerde ne ölçüde korunduğu ve yöntem aileleri arasında nasıl değiştiği incelenmiştir. Bulgular ilgili çalışmalarla karşılaştırılmış, araştırmanın sınırlılıkları dikkate alınarak dört araştırma sorusu yanıtlanmıştır.

### 5.1 Bulguların Genel Değerlendirmesi

**[5.1-P1]** İlişkisel soyutlama yönteminin (D22) ilk deneylerde MORABLES alt grubunda gösterdiği 10 puanlık doğruluk artışı, daha geniş bir MORABLES örnekleminde tekrarlanmamıştır. Bu örneklemde yöntem ile temel istem arasındaki fark sıfıra inmiştir. Bağımsız testteki 152 sorunun tamamı değerlendirildiğinde, üç modelden elde edilen 456 yanıt çiftinde D22 ile toplam iki ek doğru yanıt alınmıştır. Bu fark +0.4 yüzde puanına karşılık gelmektedir (%95 GA [−1.5, 2.4]).

**[5.1-P2]** Genel amaçlı, bağlaç tabanlı ve hedefli yöntemleri kapsayan 32 karşılaştırmanın hiçbirinde Holm düzeltmesinden sonra B00’a göre istatistiksel olarak anlamlı bir doğruluk artışı saptanmamıştır. D22 için G2 ve G3 verilerinden elde edilen ortak betimsel tahmin +0.9 puandır (%95 GA [−1.0, 2.7]). Güven aralığı hem küçük bir düşüşle hem de küçük bir artışla uyumludur. Bu değerlendirme çalışmada kullanılan kural tabanlı yöntemler ve küçük ölçekli çözümleyicilerle sınırlıdır.

### 5.2 Yanıltıcı Kazanımlar: Seçim Etkisi, Taban–Tavan Asimetrisi ve Kazananın Laneti

**[5.2-P1]** İlk ölçümlerde gözlenen artışların sonraki deneylerde neden tekrarlanmadığı incelenirken soru seçimi, başlangıç doğruluğu ve karşılaştırılan alt grup sayısı birlikte ele alınmalıdır.

**[5.2-P2]** Seçim etkisi ve ortalamaya dönüş. “Zor 35” kümesi, özgün istemle doğruluğun %20’yi aşmadığı sorulardan oluşturulmuştur. İlk ölçümde rastlantısal olarak düşük doğruluk gösteren soruların da bu kümeye girmesi mümkündür. Bu durumda yöntem aynı kalsa bile sonraki ölçümde ortalamaya dönüş nedeniyle doğruluk yükselebilir. Ana verideki özgün istem ortalaması (%6.0) ile X01 doğruluğu (%12.4) arasındaki farkın bir bölümü bu süreçle ilişkili olabilir. Faz 1’in zor soru grubunda aynı B00 istemiyle %28.1 ve %18.8 doğruluk elde edilmesi, ölçümler arasındaki değişkenliğe örnektir. G1’de ise önceki B00 ölçümü ile eşzamanlı tekrar arasındaki doğruluk farkı 0.0 puandır. Yöntemlerin önceki ölçümde gözlenen üstünlüğü eşzamanlı karşılaştırmada görülmemiştir.

**[5.2-P3]** Taban–tavan asimetrisi. Başlangıç doğruluğu, gözlenebilecek değişimin yönünü ve büyüklüğünü sınırlar. Doğruluk sıfıra yaklaştıkça düşüş, %100’e yaklaştıkça artış için kalan pay azalır. Bu nedenle yanıtlardaki doğal değişkenlik, zor sorularda kazanım ve kolay sorularda kayıp izlenimi verebilir. G2’de D18 için doğruluk farkı zor sorularda +9.1, orta güçlükteki sorularda −4.2 puandır. D25 için aynı gruplardaki farklar sırasıyla +3.0 ve −6.2 puandır (Şekil 5.1).

**[5.2-P4]** Kazananın laneti. Yöntem, veri seti, zorluk düzeyi ve modele göre çok sayıda alt grup karşılaştırıldığında, en büyük farkın gözlendiği grubun seçilmesi etki büyüklüğünün olduğundan yüksek tahmin edilmesine yol açabilir. G2’de MORABLES için gözlenen 10 puanlık fark, 30 gözlemde üç ek doğru yanıta karşılık gelmektedir. Üç kat genişletilmiş bağımsız MORABLES örnekleminde ise D22 ile B00 arasındaki fark 0.0 puan olarak ölçülmüştür (%95 GA [−1.9, 2.2]). Model düzeyinde de benzer bir durum görülmüştür. DeepSeek-R1’de D22 ile B00 arasındaki fark, G2’nin 43 sorusunda +7.0 puan (üç net doğru yanıt) iken G3’ün 152 yeni sorusunda 0.0 puandır (%95 GA [−2.6, 2.6]; Çizelge 4.5). Daha büyük örneklemde güven aralığı daralmış, ancak başlangıçta gözlenen artış doğrulanmamıştır. İki aşamanın soruları ve veri seti dağılımları farklı olduğundan bu değişimin tamamı seçim etkisine bağlanamaz. Küçük bir etkinin varlığı da bu verilerle dışlanamaz.

> *Şekil 5.1 G2'de zorluk bandına göre doğruluk farkı. Parantez içinde bandın B00 doğruluğu verilmiştir*

### 5.3 Yöntem Ailelerinin Karşılaştırılması

**[5.3-P1]** Yöntem aileleri, isteme eklenen bilginin türü ve uzunluğu ile elde edilen sonuçlar bakımından Çizelge 5.1’de karşılaştırılmıştır.

> *Çizelge 5.1 Yöntem ailelerinin karşılaştırması*

| Aile | Eklenen bilgi | Modeller | Δ aralığı | Gözlem |
| --- | --- | --- | --- | --- |
| Genel amaçlı (D04–D10, D11) | Üst kavram, anlam ayrımı, bağımlılık, rol, söylem, dönüm noktası | 2 pilot | −13.8 … −5.0 | Uzun ve yoğun bloklar en çok kaybettirdi; C01 de aynı örüntüyü verdi |
| Düşünce zinciri (X01) | Yapılandırılmış akıl yürütme talimatı | 6 tez | +5.2 | Yanıtların %78'i aynı yanlış |
| Bağlaç (D08-ng, D13–D16, CDPE) | Bağlaç, söylem ilişkisi, eş anlamlılar | 3–5 tez | −2.3 … +1.9 | Yanıtların %83–89'u B00 ile aynı |
| Hedefli anlatı (D18–D25) | Amaç–sonuç, kırılma, durum geçişi, ilişki, yönlendirme | 3 tez | −1.9 … +2.3 | Hedefsiz kontrol D24'ten farklı değil |
| Bağımsız doğrulama (G3 D22) | İlişkisel soyutlama | 3 tez | +0.4 | Fallback grubu ile aynı (0.0) |

**[5.3-P2]** Pilot modellerde doğruluk kayıpları 5 ile 14 puan arasında değişmiştir. Ana deneylerde kullanılan modellerde ise bağlaç tabanlı ve hedefli yöntemlerin doğruluk farkları −2.3 ile +2.3 puan arasında kalmış, yanıtların %83–95’i değişmemiştir. Bu farkları yorumlarken aynı istemin tekrarları arasındaki değişimi de dikkate almak gerekir. G2’de yöntemlerle B00 arasında yanıtların %12–16’sı değişirken aynı istemin tekrarında bu oran %16.3’tür. G3’te karşılık gelen oranlar yaklaşık %5 ve %3.8’dir. Hedefli yöntemlerin sonuçlarında, belirli bir hata türüne odaklanmayan D24 karşısında da belirgin bir üstünlük gözlenmemiştir. Yalnızca rehber cümle ekleyen C01 pilot modellerde uygulandığından hedefli yöntemlerle karşılaştırılamamıştır.

**[5.3-P3]** Bağlaç tabanlı ve hedefli yöntemler aynı 35 zor soru ve aynı üç modelde (GPT-5.2, Llama-4-Scout, DeepSeek-R1) sınandığından doğrudan karşılaştırılabilmektedir (Çizelge 5.2). Her koşul, aynı deney adımında alınan ya da o adımla eşleştirilen B00 yanıtlarıyla karşılaştırılmıştır. İki B00 ölçümünün her birinde 105 yanıtın 5’i doğrudur. Beş veya altı modelle yürütülen deneylerden yalnızca ortak üç modelin yanıtları alındığı için değerler Çizelge 5.1’dekilerden farklı olabilir. Genel amaçlı yöntemler pilot modellerde sınandığından bu karşılaştırmaya alınmamıştır.

> *Çizelge 5.2 Bağlaç tabanlı ve hedefli yöntemlerin ortak kümede karşılaştırması (zor 35 soru × 3 model, 105 yanıt çifti)*

| Aile | Yöntem | Doğru yanıt | Δ [%95 GA] | Düzelen / bozulan | B00 ile aynı yanıt (%) |
| --- | --- | --- | --- | --- | --- |
| Bağlaç tabanlı | D08-ng | 6 | +1.0 [−3.8, 6.7] | 4 / 3 | 86 |
|  | D13-ng | 2 | −2.9 [−6.7, 1.0] | 1 / 4 | 89 |
|  | D14-ng | 3 | −1.9 [−6.7, 2.9] | 2 / 4 | 89 |
|  | D15-ng | 7 | +1.9 [0.0, 4.8] | 5 / 3 | 85 |
|  | D16-ng | 4 | −1.0 [−6.7, 5.7] | 4 / 5 | 83 |
|  | CDPE MINIMAL | 3 | −1.9 [−6.7, 2.9] | 2 / 4 | 83 |
|  | CDPE SEMANTIC | 4 | −1.0 [−4.8, 2.9] | 2 / 3 | 88 |
|  | CDPE EXTENDED | 4 | −1.0 [−4.8, 2.9] | 2 / 3 | 87 |
|  | Aile ortalaması | – | −0.8 [−4.4, 2.5] | – | – |
| Hedefli anlatı | D18 | 5 | 0.0 [−4.8, 3.8] | 2 / 2 | 93 |
|  | D19 | 3 | −1.9 [−7.6, 2.9] | 3 / 5 | 87 |
|  | D21 | 3 | −1.9 [−7.6, 2.9] | 2 / 4 | 90 |
|  | D22 | 3 | −1.9 [−7.6, 2.9] | 2 / 4 | 90 |
|  | D25 | 6 | +1.0 [−6.7, 8.6] | 6 / 5 | 85 |
|  | Aile ortalaması | – | −1.0 [−6.3, 3.4] | – | – |
| Hedefsiz kontrol | D24 | 6 | +1.0 [−5.7, 7.6] | 4 / 3 | 84 |
| Düşünce zinciri | X01 | 13 | +7.6 [0.0, 16.2] | 12 / 4 | 76 |

**[5.3-P4]** Ortalama doğruluk farkı bağlaç tabanlı yöntemlerde −0.8 [−4.4, 2.5], hedefli yöntemlerde −1.0 [−6.3, 3.4] puandır. İki aile arasındaki fark −0.1 [−4.2, 3.4] puan olarak hesaplanmıştır. Holm düzeltmesinden sonra hiçbir koşulda B00’a göre istatistiksel olarak anlamlı bir fark saptanmamıştır (tüm düzeltilmiş p = 1.0). Bu analiz önceden kaydedilmemiştir ve keşifsel niteliktedir.

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| 5.1-P1 | 10, 152, 456, +0.4, %95, −1.5, 2.4 | – |
| 5.1-P2 | 32, +0.9, %95, −1.0, 2.7 | – |
| 5.2-P2 | 35, %20, %6.0, %12.4, 1, %28.1, %18.8, 0.0 | – |
| 5.2-P3 | %100, +9.1, −4.2, +3.0, −6.2, 5.1 | – |
| 5.2-P4 | 10, 30, 0.0, %95, −1.9, 2.2, 43, +7.0, 152, 0.0, %95, −2.6, 2.6, 4.5 | – |
| 5.3-P1 | 5.1 | – |
| 5.3-P2 | 5, 14, −2.3, +2.3, %83–95, %12–16, %16.3, %5, %3.8 | – |
| 5.3-P3 | 35, 5.2, 105, 5, 5.1 | – |
| 5.3-P4 | −0.8, −4.4, 2.5, −1.0, −6.3, 3.4, −0.1, −4.2, 3.4, 1.0 | – |

## 4. Benim metnim

### 5. TARTIŞMA VE SONUÇ

**[5-P1]** Bu bölümde, ilk deneylerde gözlenen doğruluk farklarının sonraki ölçümlerde ne ölçüde korunduğu ve yöntem aileleri arasında nasıl değiştiği incelenmiştir. Bulgular ilgili çalışmalarla karşılaştırılmış, araştırmanın sınırlılıkları dikkate alınarak dört araştırma sorusu yanıtlanmıştır.


### 5.1 Bulguların Genel Değerlendirmesi

**[5.1-P1]** İlişkisel soyutlama yönteminin (D22) ilk deneylerde MORABLES alt grubunda gösterdiği 10 puanlık doğruluk artışı, daha geniş bir MORABLES örnekleminde tekrarlanmamıştır. Bu örneklemde yöntem ile temel istem arasındaki fark sıfıra inmiştir. Bağımsız testteki 152 sorunun tamamı değerlendirildiğinde, üç modelden elde edilen 456 yanıt çiftinde D22 ile toplam iki ek doğru yanıt alınmıştır. Bu fark +0.4 yüzde puanına karşılık gelmektedir (%95 GA [−1.5, 2.4]).


**[5.1-P2]** Genel amaçlı, bağlaç tabanlı ve hedefli yöntemleri kapsayan 32 karşılaştırmanın hiçbirinde Holm düzeltmesinden sonra B00’a göre istatistiksel olarak anlamlı bir doğruluk artışı saptanmamıştır. D22 için G2 ve G3 verilerinden elde edilen ortak betimsel tahmin +0.9 puandır (%95 GA [−1.0, 2.7]). Güven aralığı hem küçük bir düşüşle hem de küçük bir artışla uyumludur. Bu değerlendirme çalışmada kullanılan kural tabanlı yöntemler ve küçük ölçekli çözümleyicilerle sınırlıdır.


### 5.2 Yanıltıcı Kazanımlar: Seçim Etkisi, Taban–Tavan Asimetrisi ve Kazananın Laneti

**[5.2-P1]** İlk ölçümlerde gözlenen artışların sonraki deneylerde neden tekrarlanmadığı incelenirken soru seçimi, başlangıç doğruluğu ve karşılaştırılan alt grup sayısı birlikte ele alınmalıdır.


**[5.2-P2]** **Seçim etkisi ve ortalamaya dönüş.** “Zor 35” kümesi, özgün istemle doğruluğun %20’yi aşmadığı sorulardan oluşturulmuştur. İlk ölçümde rastlantısal olarak düşük doğruluk gösteren soruların da bu kümeye girmesi mümkündür. Bu durumda yöntem aynı kalsa bile sonraki ölçümde ortalamaya dönüş nedeniyle doğruluk yükselebilir. Ana verideki özgün istem ortalaması (%6.0) ile X01 doğruluğu (%12.4) arasındaki farkın bir bölümü bu süreçle ilişkili olabilir. Faz 1’in zor soru grubunda aynı B00 istemiyle %28.1 ve %18.8 doğruluk elde edilmesi, ölçümler arasındaki değişkenliğe örnektir. G1’de ise önceki B00 ölçümü ile eşzamanlı tekrar arasındaki doğruluk farkı 0.0 puandır. Yöntemlerin önceki ölçümde gözlenen üstünlüğü eşzamanlı karşılaştırmada görülmemiştir.


**[5.2-P3]** **Taban–tavan asimetrisi.** Başlangıç doğruluğu, gözlenebilecek değişimin yönünü ve büyüklüğünü sınırlar. Doğruluk sıfıra yaklaştıkça düşüş, %100’e yaklaştıkça artış için kalan pay azalır. Bu nedenle yanıtlardaki doğal değişkenlik, zor sorularda kazanım ve kolay sorularda kayıp izlenimi verebilir. G2’de D18 için doğruluk farkı zor sorularda +9.1, orta güçlükteki sorularda −4.2 puandır. D25 için aynı gruplardaki farklar sırasıyla +3.0 ve −6.2 puandır (Şekil 5.1).


**[5.2-P4]** **Kazananın laneti.** Yöntem, veri seti, zorluk düzeyi ve modele göre çok sayıda alt grup karşılaştırıldığında, en büyük farkın gözlendiği grubun seçilmesi etki büyüklüğünün olduğundan yüksek tahmin edilmesine yol açabilir. G2’de MORABLES için gözlenen 10 puanlık fark, 30 gözlemde üç ek doğru yanıta karşılık gelmektedir. Üç kat genişletilmiş bağımsız MORABLES örnekleminde ise D22 ile B00 arasındaki fark 0.0 puan olarak ölçülmüştür (%95 GA [−1.9, 2.2]). Model düzeyinde de benzer bir durum görülmüştür. DeepSeek-R1’de D22 ile B00 arasındaki fark, G2’nin 43 sorusunda +7.0 puan (üç net doğru yanıt) iken G3’ün 152 yeni sorusunda 0.0 puandır (%95 GA [−2.6, 2.6]; Çizelge 4.5). Daha büyük örneklemde güven aralığı daralmış, ancak başlangıçta gözlenen artış doğrulanmamıştır. İki aşamanın soruları ve veri seti dağılımları farklı olduğundan bu değişimin tamamı seçim etkisine bağlanamaz. Küçük bir etkinin varlığı da bu verilerle dışlanamaz.


### 5.3 Yöntem Ailelerinin Karşılaştırılması

**[5.3-P1]** Yöntem aileleri, isteme eklenen bilginin türü ve uzunluğu ile elde edilen sonuçlar bakımından Çizelge 5.1’de karşılaştırılmıştır.


**[5.3-P2]** Pilot modellerde doğruluk kayıpları 5 ile 14 puan arasında değişmiştir. Ana deneylerde kullanılan modellerde ise bağlaç tabanlı ve hedefli yöntemlerin doğruluk farkları −2.3 ile +2.3 puan arasında kalmış, yanıtların %83–95’i değişmemiştir. Bu farkları yorumlarken aynı istemin tekrarları arasındaki değişimi de dikkate almak gerekir. G2’de yöntemlerle B00 arasında yanıtların %12–16’sı değişirken aynı istemin tekrarında bu oran %16.3’tür. G3’te karşılık gelen oranlar yaklaşık %5 ve %3.8’dir. Hedefli yöntemlerin sonuçlarında, belirli bir hata türüne odaklanmayan D24 karşısında da belirgin bir üstünlük gözlenmemiştir. Yalnızca rehber cümle ekleyen C01 pilot modellerde uygulandığından hedefli yöntemlerle karşılaştırılamamıştır.

**[5.3-P3]** Bağlaç tabanlı ve hedefli yöntemler aynı 35 zor soru ve aynı üç modelde (GPT-5.2, Llama-4-Scout, DeepSeek-R1) sınandığından doğrudan karşılaştırılabilmektedir (Çizelge 5.2). Her koşul, aynı deney adımında alınan ya da o adımla eşleştirilen B00 yanıtlarıyla karşılaştırılmıştır. İki B00 ölçümünün her birinde 105 yanıtın 5’i doğrudur. Beş veya altı modelle yürütülen deneylerden yalnızca ortak üç modelin yanıtları alındığı için değerler Çizelge 5.1’dekilerden farklı olabilir. Genel amaçlı yöntemler pilot modellerde sınandığından bu karşılaştırmaya alınmamıştır.

> *Çizelge 5.2 Bağlaç tabanlı ve hedefli yöntemlerin ortak kümede karşılaştırması (zor 35 soru × 3 model, 105 yanıt çifti)*

| Aile | Yöntem | Doğru yanıt | Δ [%95 GA] | Düzelen / bozulan | B00 ile aynı yanıt (%) |
|---|---|---|---|---|---|
| Bağlaç tabanlı | D08-ng | 6 | +1.0 [−3.8, 6.7] | 4 / 3 | 86 |
|  | D13-ng | 2 | −2.9 [−6.7, 1.0] | 1 / 4 | 89 |
|  | D14-ng | 3 | −1.9 [−6.7, 2.9] | 2 / 4 | 89 |
|  | D15-ng | 7 | +1.9 [0.0, 4.8] | 5 / 3 | 85 |
|  | D16-ng | 4 | −1.0 [−6.7, 5.7] | 4 / 5 | 83 |
|  | CDPE MINIMAL | 3 | −1.9 [−6.7, 2.9] | 2 / 4 | 83 |
|  | CDPE SEMANTIC | 4 | −1.0 [−4.8, 2.9] | 2 / 3 | 88 |
|  | CDPE EXTENDED | 4 | −1.0 [−4.8, 2.9] | 2 / 3 | 87 |
|  | Aile ortalaması | – | −0.8 [−4.4, 2.5] | – | – |
| Hedefli anlatı | D18 | 5 | 0.0 [−4.8, 3.8] | 2 / 2 | 93 |
|  | D19 | 3 | −1.9 [−7.6, 2.9] | 3 / 5 | 87 |
|  | D21 | 3 | −1.9 [−7.6, 2.9] | 2 / 4 | 90 |
|  | D22 | 3 | −1.9 [−7.6, 2.9] | 2 / 4 | 90 |
|  | D25 | 6 | +1.0 [−6.7, 8.6] | 6 / 5 | 85 |
|  | Aile ortalaması | – | −1.0 [−6.3, 3.4] | – | – |
| Hedefsiz kontrol | D24 | 6 | +1.0 [−5.7, 7.6] | 4 / 3 | 84 |
| Düşünce zinciri | X01 | 13 | +7.6 [0.0, 16.2] | 12 / 4 | 76 |

**[5.3-P4]** Ortalama doğruluk farkı bağlaç tabanlı yöntemlerde −0.8 [−4.4, 2.5], hedefli yöntemlerde −1.0 [−6.3, 3.4] puandır. İki aile arasındaki fark −0.1 [−4.2, 3.4] puan olarak hesaplanmıştır. Holm düzeltmesinden sonra hiçbir koşulda B00’a göre istatistiksel olarak anlamlı bir fark saptanmamıştır (tüm düzeltilmiş p = 1.0). Bu analiz önceden kaydedilmemiştir ve keşifsel niteliktedir.
