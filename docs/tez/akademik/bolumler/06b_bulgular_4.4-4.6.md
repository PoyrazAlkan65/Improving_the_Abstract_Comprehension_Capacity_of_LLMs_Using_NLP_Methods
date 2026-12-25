# 4. Bulgular (4.4–4.6)

5 paragraf, 444 kelime. Kaynak: `Tez_Akademik.docx`

## 1. ChatGPT istemi

```text
Sen Türkçe akademik yazım konusunda deneyimli bir tez editörüsün. Aşağıda bir yüksek lisans tezinin "4. Bulgular (4.4–4.6)" bölümü var.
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
- Yalnız sonucu sunan cümleleri koru; yorum içeren cümle görürsen Tartışma'ya taşınması için işaretle.
- Şekil veya çizelgedeki sayıların metinde gereksiz tekrarlandığı yerleri göster.
- Karşılaştırmanın hangi gruplar arasında yapıldığı belirsizse soru olarak yaz.
- 4.5'te %12.4, %6.0 ve +5.2 farklı karşılaştırma gruplarından gelir; bu ayrımı bozma veya birleştirme.
```

## 2. Mevcut metin

### 4.4 Faz 1: Genel Amaçlı Dilbilimsel Zenginleştirme

**[4.4-P1]** Faz 1’de 8 kolay, 16 orta ve 16 zor sorudan oluşan 40 soruluk örneklemde iki pilot model kullanılmıştır. Yedi DDİ yöntemi (D04–D10), yalnızca rehber cümle eklenen kontrol koşulu (C01), rehber cümlesiz (-ng) varyantlar ve dönüm noktası yöntemi (D11) değerlendirilmiştir. B00 ile doğruluk %53.8 olarak ölçülmüştür. Tüm koşullarda doğruluk farkı (Δ) negatif bulunmuştur. En küçük düşüş D04 ve D05’te (−5.0), en büyük düşüş D09’da (−13.8) gözlenmiştir (Şekil 4.4). Holm düzeltmesinden sonra farkların hiçbiri istatistiksel olarak anlamlı bulunmamıştır (en küçük düzeltilmiş p = 0.40).

> *Şekil 4.4 Faz 1 yöntemlerinin B00'a göre doğruluk farkı ve %95 güven aralığı (40 soru × 2 pilot model)*

**[4.4-P2]** Veri setleri ayrı ayrı incelendiğinde tüm yöntemlerde doğruluk farkı MORABLES’ta pozitif, diğer üç veri setinde ise negatif ya da sıfırdır (Şekil 4.5). DDİ çıktısı içermeyen C01 koşulunda da aynı örüntü gözlenmiştir (MORABLES +10, AnaloBench −20). Her veri setindeki 10 soru iki pilot model için birlikte değerlendirildiğinde, tek bir yanıtın değişmesi doğrulukta 5 puanlık farka karşılık gelmektedir. D11 deneyinin zor soru katmanında B00 doğruluğu iki ayrı ölçümde %28.1 ve %18.8, D11 doğruluğu ise %15.6 olarak bulunmuştur.

> *Şekil 4.5 Faz 1'de veri seti bazında doğruluk farkı (puan; her hücrede 10 soru × 2 model)*

### 4.5 Faz D: Zor Sorularda Düşünce Zinciri Teşhisi

**[4.5-P1]** Hatanın hangi aşamada ortaya çıktığını incelemek amacıyla zor 35 soru altı tez modeline yapılandırılmış düşünce zinciri istemiyle yöneltilmiştir (X01: öz → seçenek analizi → karar). Tüm yanıtlar üzerinden hesaplanan X01 doğruluğu %12.4’tür (26/210). Aynı sorular için ana verideki özgün istem doğruluğu ortalama %6.0’dır. Bu oranlar farklı ölçümlerden elde edildiği için yöntem etkisi yalnızca deney ortamında B00 ile eşleştirilebilen 172 soru ve model çifti üzerinden hesaplanmıştır. Eşleştirilmiş çiftlerde doğruluk temel istemle %6.4 (11/172), yapılandırılmış düşünce zinciriyle %11.6 (20/172) olarak ölçülmüştür (Δ +5.2 [0.0, 11.1], Holm p = 1.0). Grok-4.7 için yalnızca bir çift eşleştirilebilmiştir. Toplam 210 yanıtın 163’ü (%78) özgün istemde modellerin çoğunluğunun seçtiği yanlış seçenekle aynıdır (Şekil 4.6a).

**[4.5-P2]** Yanıtlar bir BDM tarafından hata türlerine göre kodlanmıştır (Şekil 4.6b). Kodlar insan değerlendiriciler tarafından doğrulanmamıştır. Yanıtların 116’sında doğru yanıt etiketine ilişkin şüphe, 32’sinde anlatının özünü yanlış çıkarma (S1), 13’ünde doğru seçeneği yanlış okuma (S2), 13’ünde doğru seçeneği belirlediği hâlde başka bir seçeneği tercih etme (S4) ve 7’sinde yüzeysel eşleşme (S3) kaydedilmiştir. Kalan yanıtların 26’sı doğrudur, 3’ünden ise seçenek bilgisi elde edilememiştir. Soru düzeyindeki etiket değerlendirmesinde 19 soru “evet”, 8 soru “belirsiz”, 8 soru ise “sağlam” olarak sınıflandırılmıştır.

> *Şekil 4.6 Faz D: (a) düşünce zinciri yanıtlarının dağılımı, (b) LLM kodlayıcıya göre hata türleri*

### 4.6 Bağlaç Yöntemleri: Faz E, D15/D16 ve CDPE

**[4.6-P1]** Zor 35 soru kümesinde bağlaç ve söylem ilişkilerine dayalı sekiz koşul değerlendirilmiştir (Şekil 4.7). B00 doğruluğu beş modelin kullanıldığı Faz E’de %6.3, üç modelin kullanıldığı koşularda %4.8 olarak ölçülmüştür. Doğruluk farkları −2.3 (D13-ng) ile +1.9 (D15-ng, [0.0, 4.8]) puan arasında değişmiş, tüm güven aralıkları sıfırı içermiştir. Yanıtların %83–89’u B00 yanıtlarıyla aynıdır. D15 ile bazı sorularda bir modelin yanlış yanıtı düzelirken başka bir modelin doğru yanıtı bozulmuştur. Hiçbir modelin doğru yanıtlayamadığı soruların oranı B00’da 30/35, CDPE varyantlarında 31–32/35 olarak bulunmuştur. D16’nın eş anlamlı bağlaç içeren seçeneğe öncelik veren kuralı, model çağrısı yapılmayan ön kontrolde şans düzeyine yakın sonuç vermiştir (%33, şans düzeyi %35).

> *Şekil 4.7 Bağlaç yöntemlerinin B00'a göre doğruluk farkı ve %95 güven aralığı (zor 35 soru)*

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| 4.4-P1 | 1, 8, 16, 16, 40, %53.8, −5.0, −13.8, 4.4, 0.40 | – |
| 4.4-P2 | 4.5, +10, −20, 10, 5, %28.1, %18.8, %15.6 | – |
| 4.5-P1 | 35, %12.4, 26, 210, %6.0, 172, %6.4, 11, 172, %11.6, 20, 172, +5.2, 0.0, 11.1, 1.0, 210, 163, %78, 4.6 | – |
| 4.5-P2 | 4.6, 116, 32, 13, 13, 7, 26, 3, 19, 8, 8 | – |
| 4.6-P1 | 35, 4.7, %6.3, %4.8, −2.3, +1.9, 0.0, 4.8, %83–89, 30, 35, 31–32, 35, %33, %35 | – |

## 4. Benim metnim

### 4.4 Faz 1: Genel Amaçlı Dilbilimsel Zenginleştirme

**[4.4-P1]** Faz 1’de 8 kolay, 16 orta ve 16 zor sorudan oluşan 40 soruluk örneklemde iki pilot model kullanılmıştır. Yedi DDİ yöntemi (D04–D10), yalnızca rehber cümle eklenen kontrol koşulu (C01), rehber cümlesiz (-ng) varyantlar ve dönüm noktası yöntemi (D11) değerlendirilmiştir. B00 ile doğruluk %53.8 olarak ölçülmüştür. Tüm koşullarda doğruluk farkı (Δ) negatif bulunmuştur. En küçük düşüş D04 ve D05’te (−5.0), en büyük düşüş D09’da (−13.8) gözlenmiştir (Şekil 4.4). Holm düzeltmesinden sonra farkların hiçbiri istatistiksel olarak anlamlı bulunmamıştır (en küçük düzeltilmiş p = 0.40).


**[4.4-P2]** Veri setleri ayrı ayrı incelendiğinde tüm yöntemlerde doğruluk farkı MORABLES’ta pozitif, diğer üç veri setinde ise negatif ya da sıfırdır (Şekil 4.5). DDİ çıktısı içermeyen C01 koşulunda da aynı örüntü gözlenmiştir (MORABLES +10, AnaloBench −20). Her veri setindeki 10 soru iki pilot model için birlikte değerlendirildiğinde, tek bir yanıtın değişmesi doğrulukta 5 puanlık farka karşılık gelmektedir. D11 deneyinin zor soru katmanında B00 doğruluğu iki ayrı ölçümde %28.1 ve %18.8, D11 doğruluğu ise %15.6 olarak bulunmuştur.


### 4.5 Faz D: Zor Sorularda Düşünce Zinciri Teşhisi

**[4.5-P1]** Hatanın hangi aşamada ortaya çıktığını incelemek amacıyla zor 35 soru altı tez modeline yapılandırılmış düşünce zinciri istemiyle yöneltilmiştir (X01: öz → seçenek analizi → karar). Tüm yanıtlar üzerinden hesaplanan X01 doğruluğu %12.4’tür (26/210). Aynı sorular için ana verideki özgün istem doğruluğu ortalama %6.0’dır. Bu oranlar farklı ölçümlerden elde edildiği için yöntem etkisi yalnızca deney ortamında B00 ile eşleştirilebilen 172 soru ve model çifti üzerinden hesaplanmıştır. Eşleştirilmiş çiftlerde doğruluk temel istemle %6.4 (11/172), yapılandırılmış düşünce zinciriyle %11.6 (20/172) olarak ölçülmüştür (Δ +5.2 [0.0, 11.1], Holm p = 1.0). Grok-4.7 için yalnızca bir çift eşleştirilebilmiştir. Toplam 210 yanıtın 163’ü (%78) özgün istemde modellerin çoğunluğunun seçtiği yanlış seçenekle aynıdır (Şekil 4.6a).


**[4.5-P2]** Yanıtlar bir BDM tarafından hata türlerine göre kodlanmıştır (Şekil 4.6b). Kodlar insan değerlendiriciler tarafından doğrulanmamıştır. Yanıtların 116’sında doğru yanıt etiketine ilişkin şüphe, 32’sinde anlatının özünü yanlış çıkarma (S1), 13’ünde doğru seçeneği yanlış okuma (S2), 13’ünde doğru seçeneği belirlediği hâlde başka bir seçeneği tercih etme (S4) ve 7’sinde yüzeysel eşleşme (S3) kaydedilmiştir. Kalan yanıtların 26’sı doğrudur, 3’ünden ise seçenek bilgisi elde edilememiştir. Soru düzeyindeki etiket değerlendirmesinde 19 soru “evet”, 8 soru “belirsiz”, 8 soru ise “sağlam” olarak sınıflandırılmıştır.


### 4.6 Bağlaç Yöntemleri: Faz E, D15/D16 ve CDPE

**[4.6-P1]** Zor 35 soru kümesinde bağlaç ve söylem ilişkilerine dayalı sekiz koşul değerlendirilmiştir (Şekil 4.7). B00 doğruluğu beş modelin kullanıldığı Faz E’de %6.3, üç modelin kullanıldığı koşularda %4.8 olarak ölçülmüştür. Doğruluk farkları −2.3 (D13-ng) ile +1.9 (D15-ng, [0.0, 4.8]) puan arasında değişmiş, tüm güven aralıkları sıfırı içermiştir. Yanıtların %83–89’u B00 yanıtlarıyla aynıdır. D15 ile bazı sorularda bir modelin yanlış yanıtı düzelirken başka bir modelin doğru yanıtı bozulmuştur. Hiçbir modelin doğru yanıtlayamadığı soruların oranı B00’da 30/35, CDPE varyantlarında 31–32/35 olarak bulunmuştur. D16’nın eş anlamlı bağlaç içeren seçeneğe öncelik veren kuralı, model çağrısı yapılmayan ön kontrolde şans düzeyine yakın sonuç vermiştir (%33, şans düzeyi %35).
