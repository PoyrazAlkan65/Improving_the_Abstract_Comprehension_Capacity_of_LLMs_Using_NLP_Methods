# 5. Tartışma ve Sonuç (5.1–5.3)

11 paragraf, 738 kelime. Kaynak: `Tez_Akademik.docx`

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
- Yöntem ve deney adları (ör. temel istem, ilişkisel soyutlama, doğrulama deneyi) aynen kalır; eş anlamlısını kullanma.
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

**[5.1-P1]** İlişkisel soyutlama yönteminin dengeli soru deneyinde MORABLES alt grubunda gösterdiği 10 puanlık doğruluk artışı, daha geniş bir MORABLES örnekleminde tekrarlanmamıştır. Bu örneklemde yöntem ile temel istem arasındaki fark sıfıra inmiştir. Doğrulama deneyindeki 152 sorunun tamamı değerlendirildiğinde, üç modelden elde edilen 456 yanıt çiftinde bu yöntemle toplam iki ek doğru yanıt alınmıştır. Bu fark +0.4 yüzde puanına karşılık gelmektedir (%95 GA [−1.5, 2.4]).

**[5.1-P2]** Genel amaçlı, bağlaç tabanlı ve hedefli yöntemler ile düşünce zincirini kapsayan 32 karşılaştırmanın hiçbirinde Holm düzeltmesinden sonra temel isteme göre istatistiksel olarak anlamlı bir doğruluk artışı saptanmamıştır. İlişkisel soyutlama için dengeli soru ve doğrulama deneylerinin verilerinden elde edilen ortak betimsel tahmin +0.9 puandır (%95 GA [−1.0, 2.7]). Güven aralığı hem küçük bir düşüşle hem de küçük bir artışla uyumludur. Bu değerlendirme çalışmada kullanılan kural tabanlı yöntemler ve küçük ölçekli çözümleyicilerle sınırlıdır.

### 5.2 Yanıltıcı Kazanımlar: Seçim Etkisi, Taban–Tavan Asimetrisi ve Kazananın Laneti

**[5.2-P1]** İlk ölçümlerde gözlenen artışların sonraki deneylerde neden tekrarlanmadığı incelenirken soru seçimi, başlangıç doğruluğu ve karşılaştırılan alt grup sayısı birlikte ele alınmalıdır.

**[5.2-P2]** Seçim etkisi ve ortalamaya dönüş. Zor soru kümesi, özgün istemle doğruluğun %20’yi aşmadığı sorulardan oluşturulmuştur. İlk ölçümde rastlantısal olarak düşük doğruluk gösteren soruların da bu kümeye girmesi mümkündür. Bu durumda yöntem aynı kalsa bile sonraki ölçümde ortalamaya dönüş nedeniyle doğruluk yükselebilir. Ana verideki özgün istem ortalaması (%6.0) ile düşünce zinciri doğruluğu (%12.4) arasındaki farkın bir bölümü bu süreçle ilişkili olabilir. Eleme deneyinin zor soru grubunda aynı temel istemle %28.1 ve %18.8 doğruluk elde edilmesi, ölçümler arasındaki değişkenliğe örnektir. Zor soru deneyinde ise önceki temel istem ölçümü ile eşzamanlı tekrar arasındaki doğruluk farkı 0.0 puandır. Bu deneyde yöntemlerin, eşzamanlı alınan temel istem yanıtlarına göre belirgin bir üstünlüğü görülmemiştir.

**[5.2-P3]** Taban–tavan asimetrisi. Başlangıç doğruluğu, gözlenebilecek değişimin yönünü ve büyüklüğünü sınırlar. Doğruluk sıfıra yaklaştıkça düşüş, %100’e yaklaştıkça artış için kalan pay azalır. Bu nedenle yanıtlardaki doğal değişkenlik, zor sorularda kazanım ve kolay sorularda kayıp izlenimi verebilir. Dengeli soru deneyinde amaç–sonuç yöntemi için doğruluk farkı zor sorularda +9.1, orta güçlükteki sorularda −4.2 puandır. Uyarlanabilir yönlendirme için aynı gruplardaki farklar sırasıyla +3.0 ve −6.2 puandır (Şekil 5.1).

**[5.2-P4]** Kazananın laneti. Yöntem, veri seti, zorluk düzeyi ve modele göre çok sayıda alt grup karşılaştırıldığında, en büyük farkın gözlendiği grubun seçilmesi etki büyüklüğünün olduğundan yüksek tahmin edilmesine yol açabilir. Dengeli soru deneyinde MORABLES için gözlenen 10 puanlık fark, 30 gözlemde üç ek doğru yanıta karşılık gelmektedir. Üç kat genişletilmiş bağımsız MORABLES örnekleminde ise ilişkisel soyutlama ile temel istem arasındaki fark 0.0 puan olarak ölçülmüştür (%95 GA [−1.9, 2.2]). Model düzeyinde de benzer bir durum görülmüştür. DeepSeek-R1’de aynı fark, dengeli soru deneyinin 43 sorusunda +7.0 puan (üç net doğru yanıt) iken doğrulama deneyinin 152 yeni sorusunda 0.0 puandır (%95 GA [−2.6, 2.6]; Çizelge 4.5). Daha büyük örneklemde güven aralığı daralmış, ancak başlangıçta gözlenen artış doğrulanmamıştır. İki deneyin soruları ve veri seti dağılımları farklı olduğundan bu değişimin tamamı seçim etkisine bağlanamaz. Küçük bir etkinin varlığı da bu verilerle dışlanamaz.

> *Şekil 5.1 Dengeli soru deneyinde zorluk düzeyine göre doğruluk farkı. Parantez içinde temel istemin doğruluğu verilmiştir*

### 5.3 Yöntem Ailelerinin Karşılaştırılması

**[5.3-P1]** Yöntem aileleri, isteme eklenen bilginin türü ve uzunluğu ile elde edilen sonuçlar bakımından Çizelge 5.1’de karşılaştırılmıştır.

> *Çizelge 5.1 Yöntem ailelerinin karşılaştırması*

| Aile | Eklenen bilgi | Modeller | Δ aralığı | Gözlem |
| --- | --- | --- | --- | --- |
| Genel amaçlı | Üst kavram, anlam ayrımı, bağımlılık, rol, söylem, dönüm noktası | 2 pilot | −13.8 … −5.0 | En büyük fark uzun ve yoğun bloklarda; rehber cümle kontrolünde de benzer örüntü; hiçbiri anlamlı değil |
| Düşünce zinciri | Yapılandırılmış akıl yürütme talimatı | 6 tez | +5.2 | Yanıtların %78’i aynı yanlış |
| Bağlaç tabanlı | Bağlaç, söylem ilişkisi, eş anlamlılar | 3–5 tez | −2.3 … +1.9 | Yanıtların %83–89’u temel istemle aynı |
| Hedefli anlatı | Amaç–sonuç, kırılma, durum geçişi, ilişki, yönlendirme | 3 tez | −1.9 … +2.3 | Hedefsiz kontrolden belirgin farkı yok |
| Doğrulama deneyi | İlişkisel soyutlama | 3 tez | +0.4 | İstemin değişmediği sorularda fark 0.0 |

**[5.3-P2]** Pilot modellerde ölçülen doğruluk, temel isteme göre 5 ile 14 puan daha düşüktür. Bu farklar Holm düzeltmesinden sonra istatistiksel olarak anlamlı değildir. Ana deneylerde kullanılan modellerde ise bağlaç tabanlı ve hedefli yöntemlerin doğruluk farkları −2.3 ile +2.3 puan arasında kalmış, yanıtların %83–95’i değişmemiştir. Bu farkları yorumlarken aynı istemin tekrarları arasındaki değişimi de dikkate almak gerekir. Dengeli soru deneyinde yöntemlerle temel istem arasında yanıtların %12–16’sı değişirken aynı istemin tekrarında bu oran %16.3’tür. Doğrulama deneyinde karşılık gelen oranlar yaklaşık %5 ve %3.8’dir. Hedefli yöntemlerin sonuçlarında, belirli bir hata türüne odaklanmayan hedefsiz kontrol karşısında da belirgin bir üstünlük gözlenmemiştir. Rehber cümle kontrolü pilot modellerde uygulandığından hedefli yöntemlerle karşılaştırılamamıştır.

**[5.3-P3]** Bağlaç tabanlı ve hedefli yöntemler aynı 35 zor soru ve aynı üç modelde (GPT-5.2, Llama-4-Scout, DeepSeek-R1) sınandığından doğrudan karşılaştırılabilmektedir (Çizelge 5.2). Her koşul, aynı deney adımında alınan ya da o adımla eşleştirilen temel istem yanıtlarıyla karşılaştırılmıştır. İki temel istem ölçümünün her birinde 105 yanıtın 5’i doğrudur. Beş veya altı modelle yürütülen deneylerden yalnızca ortak üç modelin yanıtları alındığı için değerler Çizelge 5.1’dekilerden farklı olabilir. Genel amaçlı yöntemler pilot modellerde sınandığından bu karşılaştırmaya alınmamıştır.

> *Çizelge 5.2 Bağlaç tabanlı ve hedefli yöntemlerin ortak kümede karşılaştırması (35 zor soru × 3 model, 105 yanıt çifti)*

| Aile | Yöntem | Doğru yanıt | Δ [%95 GA] | Düzelen / bozulan | Temel istemle aynı yanıt (%) |
| --- | --- | --- | --- | --- | --- |
| Bağlaç tabanlı | Söylem ilişkisi | 6 | +1.0 [−3.8, 6.7] | 4 / 3 | 86 |
|  | Bağlaç NER | 2 | −2.9 [−6.7, 1.0] | 1 / 4 | 89 |
|  | Bağlaç NER+W2V | 3 | −1.9 [−6.7, 2.9] | 2 / 4 | 89 |
|  | Bağlaç eş anlamlısı | 7 | +1.9 [0.0, 4.8] | 5 / 3 | 85 |
|  | Eş anlamlı seçenek önceliği | 4 | −1.0 [−6.7, 5.7] | 4 / 5 | 83 |
|  | Bağlaç çözümleme: temel | 3 | −1.9 [−6.7, 2.9] | 2 / 4 | 83 |
|  | Bağlaç çözümleme: açıklamalı | 4 | −1.0 [−4.8, 2.9] | 2 / 3 | 88 |
|  | Bağlaç çözümleme: genişletilmiş | 4 | −1.0 [−4.8, 2.9] | 2 / 3 | 87 |
|  | Aile ortalaması | – | −0.8 [−4.4, 2.5] | – | – |
| Hedefli anlatı | Amaç–sonuç | 5 | 0.0 [−4.8, 3.8] | 2 / 2 | 93 |
|  | Kırılma noktası | 3 | −1.9 [−7.6, 2.9] | 3 / 5 | 87 |
|  | Durum geçişi | 3 | −1.9 [−7.6, 2.9] | 2 / 4 | 90 |
|  | İlişkisel soyutlama | 3 | −1.9 [−7.6, 2.9] | 2 / 4 | 90 |
|  | Uyarlanabilir yönlendirme | 6 | +1.0 [−6.7, 8.6] | 6 / 5 | 85 |
|  | Aile ortalaması | – | −1.0 [−6.3, 3.4] | – | – |
| Kontrol | Hedefsiz kontrol | 6 | +1.0 [−5.7, 7.6] | 4 / 3 | 84 |
| Teşhis | Düşünce zinciri | 13 | +7.6 [0.0, 16.2] | 12 / 4 | 76 |

**[5.3-P4]** Ortalama doğruluk farkı bağlaç tabanlı yöntemlerde −0.8 [−4.4, 2.5], hedefli yöntemlerde −1.0 [−6.3, 3.4] puandır. İki aile arasındaki fark −0.1 [−4.2, 3.4] puan olarak hesaplanmıştır. Holm düzeltmesinden sonra hiçbir koşulda temel isteme göre istatistiksel olarak anlamlı bir fark saptanmamıştır (tüm düzeltilmiş p = 1.0). Bu analiz önceden kaydedilmemiştir ve keşifsel niteliktedir.

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| 5.1-P1 | 10, 152, 456, +0.4, %95, −1.5, 2.4 | – |
| 5.1-P2 | 32, +0.9, %95, −1.0, 2.7 | – |
| 5.2-P2 | %20, %6.0, %12.4, %28.1, %18.8, 0.0 | – |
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

**[5.1-P1]** İlişkisel soyutlama yönteminin dengeli soru deneyinde MORABLES alt grubunda gösterdiği 10 puanlık doğruluk artışı, daha geniş bir MORABLES örnekleminde tekrarlanmamıştır. Bu örneklemde yöntem ile temel istem arasındaki fark sıfıra inmiştir. Doğrulama deneyindeki 152 sorunun tamamı değerlendirildiğinde, üç modelden elde edilen 456 yanıt çiftinde bu yöntemle toplam iki ek doğru yanıt alınmıştır. Bu fark +0.4 yüzde puanına karşılık gelmektedir (%95 GA [−1.5, 2.4]).


**[5.1-P2]** Genel amaçlı, bağlaç tabanlı ve hedefli yöntemler ile düşünce zincirini kapsayan 32 karşılaştırmanın hiçbirinde Holm düzeltmesinden sonra temel isteme göre istatistiksel olarak anlamlı bir doğruluk artışı saptanmamıştır. İlişkisel soyutlama için dengeli soru ve doğrulama deneylerinin verilerinden elde edilen ortak betimsel tahmin +0.9 puandır (%95 GA [−1.0, 2.7]). Güven aralığı hem küçük bir düşüşle hem de küçük bir artışla uyumludur. Bu değerlendirme çalışmada kullanılan kural tabanlı yöntemler ve küçük ölçekli çözümleyicilerle sınırlıdır.


### 5.2 Yanıltıcı Kazanımlar: Seçim Etkisi, Taban–Tavan Asimetrisi ve Kazananın Laneti

**[5.2-P1]** İlk ölçümlerde gözlenen artışların sonraki deneylerde neden tekrarlanmadığı incelenirken soru seçimi, başlangıç doğruluğu ve karşılaştırılan alt grup sayısı birlikte ele alınmalıdır.


**[5.2-P2]** **Seçim etkisi ve ortalamaya dönüş.** Zor soru kümesi, özgün istemle doğruluğun %20’yi aşmadığı sorulardan oluşturulmuştur. İlk ölçümde rastlantısal olarak düşük doğruluk gösteren soruların da bu kümeye girmesi mümkündür. Bu durumda yöntem aynı kalsa bile sonraki ölçümde ortalamaya dönüş nedeniyle doğruluk yükselebilir. Ana verideki özgün istem ortalaması (%6.0) ile düşünce zinciri doğruluğu (%12.4) arasındaki farkın bir bölümü bu süreçle ilişkili olabilir. Eleme deneyinin zor soru grubunda aynı temel istemle %28.1 ve %18.8 doğruluk elde edilmesi, ölçümler arasındaki değişkenliğe örnektir. Zor soru deneyinde ise önceki temel istem ölçümü ile eşzamanlı tekrar arasındaki doğruluk farkı 0.0 puandır. Bu deneyde yöntemlerin, eşzamanlı alınan temel istem yanıtlarına göre belirgin bir üstünlüğü görülmemiştir.


**[5.2-P3]** **Taban–tavan asimetrisi.** Başlangıç doğruluğu, gözlenebilecek değişimin yönünü ve büyüklüğünü sınırlar. Doğruluk sıfıra yaklaştıkça düşüş, %100’e yaklaştıkça artış için kalan pay azalır. Bu nedenle yanıtlardaki doğal değişkenlik, zor sorularda kazanım ve kolay sorularda kayıp izlenimi verebilir. Dengeli soru deneyinde amaç–sonuç yöntemi için doğruluk farkı zor sorularda +9.1, orta güçlükteki sorularda −4.2 puandır. Uyarlanabilir yönlendirme için aynı gruplardaki farklar sırasıyla +3.0 ve −6.2 puandır (Şekil 5.1).


**[5.2-P4]** **Kazananın laneti.** Yöntem, veri seti, zorluk düzeyi ve modele göre çok sayıda alt grup karşılaştırıldığında, en büyük farkın gözlendiği grubun seçilmesi etki büyüklüğünün olduğundan yüksek tahmin edilmesine yol açabilir. Dengeli soru deneyinde MORABLES için gözlenen 10 puanlık fark, 30 gözlemde üç ek doğru yanıta karşılık gelmektedir. Üç kat genişletilmiş bağımsız MORABLES örnekleminde ise ilişkisel soyutlama ile temel istem arasındaki fark 0.0 puan olarak ölçülmüştür (%95 GA [−1.9, 2.2]). Model düzeyinde de benzer bir durum görülmüştür. DeepSeek-R1’de aynı fark, dengeli soru deneyinin 43 sorusunda +7.0 puan (üç net doğru yanıt) iken doğrulama deneyinin 152 yeni sorusunda 0.0 puandır (%95 GA [−2.6, 2.6]; Çizelge 4.5). Daha büyük örneklemde güven aralığı daralmış, ancak başlangıçta gözlenen artış doğrulanmamıştır. İki deneyin soruları ve veri seti dağılımları farklı olduğundan bu değişimin tamamı seçim etkisine bağlanamaz. Küçük bir etkinin varlığı da bu verilerle dışlanamaz.


### 5.3 Yöntem Ailelerinin Karşılaştırılması

**[5.3-P1]** Yöntem aileleri, isteme eklenen bilginin türü ve uzunluğu ile elde edilen sonuçlar bakımından Çizelge 5.1’de karşılaştırılmıştır.


**[5.3-P2]** Pilot modellerde ölçülen doğruluk, temel isteme göre 5 ile 14 puan daha düşüktür. Bu farklar Holm düzeltmesinden sonra istatistiksel olarak anlamlı değildir. Ana deneylerde kullanılan modellerde ise bağlaç tabanlı ve hedefli yöntemlerin doğruluk farkları −2.3 ile +2.3 puan arasında kalmış, yanıtların %83–95’i değişmemiştir. Bu farkları yorumlarken aynı istemin tekrarları arasındaki değişimi de dikkate almak gerekir. Dengeli soru deneyinde yöntemlerle temel istem arasında yanıtların %12–16’sı değişirken aynı istemin tekrarında bu oran %16.3’tür. Doğrulama deneyinde karşılık gelen oranlar yaklaşık %5 ve %3.8’dir. Hedefli yöntemlerin sonuçlarında, belirli bir hata türüne odaklanmayan hedefsiz kontrol karşısında da belirgin bir üstünlük gözlenmemiştir. Rehber cümle kontrolü pilot modellerde uygulandığından hedefli yöntemlerle karşılaştırılamamıştır.


**[5.3-P3]** Bağlaç tabanlı ve hedefli yöntemler aynı 35 zor soru ve aynı üç modelde (GPT-5.2, Llama-4-Scout, DeepSeek-R1) sınandığından doğrudan karşılaştırılabilmektedir (Çizelge 5.2). Her koşul, aynı deney adımında alınan ya da o adımla eşleştirilen temel istem yanıtlarıyla karşılaştırılmıştır. İki temel istem ölçümünün her birinde 105 yanıtın 5’i doğrudur. Beş veya altı modelle yürütülen deneylerden yalnızca ortak üç modelin yanıtları alındığı için değerler Çizelge 5.1’dekilerden farklı olabilir. Genel amaçlı yöntemler pilot modellerde sınandığından bu karşılaştırmaya alınmamıştır.


**[5.3-P4]** Ortalama doğruluk farkı bağlaç tabanlı yöntemlerde −0.8 [−4.4, 2.5], hedefli yöntemlerde −1.0 [−6.3, 3.4] puandır. İki aile arasındaki fark −0.1 [−4.2, 3.4] puan olarak hesaplanmıştır. Holm düzeltmesinden sonra hiçbir koşulda temel isteme göre istatistiksel olarak anlamlı bir fark saptanmamıştır (tüm düzeltilmiş p = 1.0). Bu analiz önceden kaydedilmemiştir ve keşifsel niteliktedir.
