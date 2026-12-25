# 4. Bulgular (4.4–4.6)

5 paragraf, 512 kelime. Kaynak: `Tez_Akademik.docx`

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
- Yöntem ve deney adları (ör. temel istem, ilişkisel soyutlama, doğrulama deneyi) aynen kalır; eş anlamlısını kullanma.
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

### 4.4 Eleme Deneyi: Genel Amaçlı Dilbilimsel Zenginleştirme

**[4.4-P1]** Eleme deneyinde 8 kolay, 16 orta ve 16 zor sorudan oluşan 40 soruluk örneklemde iki pilot model kullanılmıştır. Yedi DDİ yöntemi, yalnızca rehber cümle eklenen kontrol koşulu, rehbersiz varyantlar ve dönüm noktası yöntemi değerlendirilmiştir. Temel istemle doğruluk %53.8 olarak ölçülmüştür. Tüm koşullarda doğruluk farkı (Δ) negatif bulunmuştur. En küçük düşüş üst kavram ve anlam ayrımı yöntemlerinde (−5.0), en büyük düşüş seçici birleşimde (−13.8) gözlenmiştir (Şekil 4.4). Holm düzeltmesinden sonra farkların hiçbiri istatistiksel olarak anlamlı bulunmamıştır (en küçük düzeltilmiş p = 0.40).

> *Şekil 4.4 Eleme deneyindeki yöntemlerin temel isteme göre doğruluk farkı ve %95 güven aralığı (40 soru × 2 pilot model)*

**[4.4-P2]** Veri setleri ayrı ayrı incelendiğinde tüm yöntemlerde doğruluk farkı MORABLES’ta pozitif, diğer üç veri setinde ise negatif ya da sıfırdır (Şekil 4.5). DDİ çıktısı içermeyen rehber cümle kontrolünde da aynı örüntü gözlenmiştir (MORABLES +10, AnaloBench −20). Her veri setindeki 10 soru iki pilot model için birlikte değerlendirildiğinde, tek bir yanıtın değişmesi doğrulukta 5 puanlık farka karşılık gelmektedir. Zor soru katmanında temel istemin doğruluğu iki ayrı ölçümde %28.1 ve %18.8, dönüm noktası yönteminin doğruluğu ise %15.6 olarak bulunmuştur.

> *Şekil 4.5 Eleme deneyinde veri seti bazında doğruluk farkı (puan; her hücrede 10 soru × 2 model)*

### 4.5 Teşhis Deneyi: Zor Sorularda Düşünce Zinciri

**[4.5-P1]** Hatanın hangi aşamada ortaya çıktığını incelemek amacıyla 35 zor soru altı tez modeline yapılandırılmış düşünce zinciri istemiyle yöneltilmiştir (öz → seçenek analizi → karar). Tüm yanıtlar üzerinden hesaplanan düşünce zinciri doğruluğu %12.4’tür (26/210). Aynı sorular için ana verideki özgün istem doğruluğu ortalama %6.0’dır. Bu oranlar farklı ölçümlerden elde edildiği için yöntem etkisi yalnızca deney ortamında temel istemle eşleştirilebilen 172 soru ve model çifti üzerinden hesaplanmıştır. Eşleştirilmiş çiftlerde doğruluk temel istemle %6.4 (11/172), yapılandırılmış düşünce zinciriyle %11.6 (20/172) olarak ölçülmüştür (Δ +5.2 [0.0, 11.1], Holm p = 1.0). Grok-4.7 için yalnızca bir çift eşleştirilebilmiştir. Toplam 210 yanıtın 163’ü (%78) özgün istemde modellerin çoğunluğunun seçtiği yanlış seçenekle aynıdır (Şekil 4.6a).

**[4.5-P2]** Yanıtlar bir BDM (Claude) tarafından hata türlerine göre kodlanmıştır (Şekil 4.6b). Kodlar insan değerlendiriciler tarafından doğrulanmadığından aşağıdaki dağılım keşifsel niteliktedir. Yanıtların 116’sında doğru yanıt etiketine ilişkin şüphe, 32’sinde anlatının özünü yanlış çıkarma, 13’ünde doğru seçeneği yanlış okuma, 13’ünde doğru seçeneği belirlediği hâlde başka bir seçeneği tercih etme ve 7’sinde yüzeysel eşleşme kaydedilmiştir. Kalan yanıtların 26’sı doğrudur, 3’ünden ise seçenek bilgisi elde edilememiştir. Soru düzeyindeki etiket değerlendirmesinde 19 soru “evet”, 8 soru “belirsiz”, 8 soru ise “sağlam” olarak sınıflandırılmıştır. İkinci kodlayıcı olan ChatGPT ile uyum, 181 yanlış yanıtın hata türünde %65.2 (κ = 0.20 [0.01, 0.41]), 35 sorunun yanıt anahtarı değerlendirmesinde %51.4 (κ = 0.03 [−0.18, 0.26]) olarak hesaplanmıştır. ChatGPT, yanlış yanıtların 157’sini doğru yanıt etiketine ilişkin şüphe olarak kodlamıştır. Uyumun düşük olması nedeniyle hata türlerinin oranları hakkında kesin bir sonuca varılamamıştır.

> *Şekil 4.6 Teşhis deneyi: (a) düşünce zinciri yanıtlarının dağılımı, (b) BDM kodlamasına göre hata türleri*

### 4.6 Bağlaç Deneyleri: Bağlaç Tabanlı Yöntemler

**[4.6-P1]** Zor soru kümesinde bağlaç ve söylem ilişkilerine dayalı sekiz koşul değerlendirilmiştir (Şekil 4.7). Yöntemlerin tümü rehbersiz biçimleriyle uygulanmıştır. Temel istemin doğruluğu beş modelin kullanıldığı ilk koşuda %6.3, üç modelin kullanıldığı sonraki koşularda %4.8 olarak ölçülmüştür. Doğruluk farkları −2.3 (bağlaç NER) ile +1.9 (bağlaç eş anlamlısı, [0.0, 4.8]) puan arasında değişmiş, tüm güven aralıkları sıfırı içermiştir. Yanıtların %83–89’u temel istem yanıtlarıyla aynıdır. Bağlaç eş anlamlısı yöntemiyle bazı sorularda bir modelin yanlış yanıtı düzelirken başka bir modelin doğru yanıtı bozulmuştur. Hiçbir modelin doğru yanıtlayamadığı soruların oranı temel istemde 30/35, bağlaç çözümleme varyantlarında 31–32/35 olarak bulunmuştur. Eş anlamlı bağlaç içeren seçeneğe öncelik veren kural, model çağrısı yapılmayan ön kontrolde şans düzeyine yakın sonuç vermiştir (%33, şans düzeyi %35).

> *Şekil 4.7 Bağlaç tabanlı yöntemlerin temel isteme göre doğruluk farkı ve %95 güven aralığı (35 zor soru)*

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| 4.4-P1 | 8, 16, 16, 40, %53.8, −5.0, −13.8, 4.4, 0.40 | – |
| 4.4-P2 | 4.5, +10, −20, 10, 5, %28.1, %18.8, %15.6 | – |
| 4.5-P1 | 35, %12.4, 26, 210, %6.0, 172, %6.4, 11, 172, %11.6, 20, 172, +5.2, 0.0, 11.1, 1.0, 210, 163, %78, 4.6 | – |
| 4.5-P2 | 4.6, 116, 32, 13, 13, 7, 26, 3, 19, 8, 8, 181, %65.2, 0.20, 0.01, 0.41, 35, %51.4, 0.03, −0.18, 0.26, 157 | – |
| 4.6-P1 | 4.7, %6.3, %4.8, −2.3, +1.9, 0.0, 4.8, %83–89, 30, 35, 31–32, 35, %33, %35 | – |

## 4. Benim metnim

### 4.4 Eleme Deneyi: Genel Amaçlı Dilbilimsel Zenginleştirme

**[4.4-P1]** Eleme deneyinde 8 kolay, 16 orta ve 16 zor sorudan oluşan 40 soruluk örneklemde iki pilot model kullanılmıştır. Yedi DDİ yöntemi, yalnızca rehber cümle eklenen kontrol koşulu, rehbersiz varyantlar ve dönüm noktası yöntemi değerlendirilmiştir. Temel istemle doğruluk %53.8 olarak ölçülmüştür. Tüm koşullarda doğruluk farkı (Δ) negatif bulunmuştur. En küçük düşüş üst kavram ve anlam ayrımı yöntemlerinde (−5.0), en büyük düşüş seçici birleşimde (−13.8) gözlenmiştir (Şekil 4.4). Holm düzeltmesinden sonra farkların hiçbiri istatistiksel olarak anlamlı bulunmamıştır (en küçük düzeltilmiş p = 0.40).


**[4.4-P2]** Veri setleri ayrı ayrı incelendiğinde tüm yöntemlerde doğruluk farkı MORABLES’ta pozitif, diğer üç veri setinde ise negatif ya da sıfırdır (Şekil 4.5). DDİ çıktısı içermeyen rehber cümle kontrolünde da aynı örüntü gözlenmiştir (MORABLES +10, AnaloBench −20). Her veri setindeki 10 soru iki pilot model için birlikte değerlendirildiğinde, tek bir yanıtın değişmesi doğrulukta 5 puanlık farka karşılık gelmektedir. Zor soru katmanında temel istemin doğruluğu iki ayrı ölçümde %28.1 ve %18.8, dönüm noktası yönteminin doğruluğu ise %15.6 olarak bulunmuştur.


### 4.5 Teşhis Deneyi: Zor Sorularda Düşünce Zinciri

**[4.5-P1]** Hatanın hangi aşamada ortaya çıktığını incelemek amacıyla 35 zor soru altı tez modeline yapılandırılmış düşünce zinciri istemiyle yöneltilmiştir (öz → seçenek analizi → karar). Tüm yanıtlar üzerinden hesaplanan düşünce zinciri doğruluğu %12.4’tür (26/210). Aynı sorular için ana verideki özgün istem doğruluğu ortalama %6.0’dır. Bu oranlar farklı ölçümlerden elde edildiği için yöntem etkisi yalnızca deney ortamında temel istemle eşleştirilebilen 172 soru ve model çifti üzerinden hesaplanmıştır. Eşleştirilmiş çiftlerde doğruluk temel istemle %6.4 (11/172), yapılandırılmış düşünce zinciriyle %11.6 (20/172) olarak ölçülmüştür (Δ +5.2 [0.0, 11.1], Holm p = 1.0). Grok-4.7 için yalnızca bir çift eşleştirilebilmiştir. Toplam 210 yanıtın 163’ü (%78) özgün istemde modellerin çoğunluğunun seçtiği yanlış seçenekle aynıdır (Şekil 4.6a).


**[4.5-P2]** Yanıtlar bir BDM (Claude) tarafından hata türlerine göre kodlanmıştır (Şekil 4.6b). Kodlar insan değerlendiriciler tarafından doğrulanmadığından aşağıdaki dağılım keşifsel niteliktedir. Yanıtların 116’sında doğru yanıt etiketine ilişkin şüphe, 32’sinde anlatının özünü yanlış çıkarma, 13’ünde doğru seçeneği yanlış okuma, 13’ünde doğru seçeneği belirlediği hâlde başka bir seçeneği tercih etme ve 7’sinde yüzeysel eşleşme kaydedilmiştir. Kalan yanıtların 26’sı doğrudur, 3’ünden ise seçenek bilgisi elde edilememiştir. Soru düzeyindeki etiket değerlendirmesinde 19 soru “evet”, 8 soru “belirsiz”, 8 soru ise “sağlam” olarak sınıflandırılmıştır. İkinci kodlayıcı olan ChatGPT ile uyum, 181 yanlış yanıtın hata türünde %65.2 (κ = 0.20 [0.01, 0.41]), 35 sorunun yanıt anahtarı değerlendirmesinde %51.4 (κ = 0.03 [−0.18, 0.26]) olarak hesaplanmıştır. ChatGPT, yanlış yanıtların 157’sini doğru yanıt etiketine ilişkin şüphe olarak kodlamıştır. Uyumun düşük olması nedeniyle hata türlerinin oranları hakkında kesin bir sonuca varılamamıştır.


### 4.6 Bağlaç Deneyleri: Bağlaç Tabanlı Yöntemler

**[4.6-P1]** Zor soru kümesinde bağlaç ve söylem ilişkilerine dayalı sekiz koşul değerlendirilmiştir (Şekil 4.7). Yöntemlerin tümü rehbersiz biçimleriyle uygulanmıştır. Temel istemin doğruluğu beş modelin kullanıldığı ilk koşuda %6.3, üç modelin kullanıldığı sonraki koşularda %4.8 olarak ölçülmüştür. Doğruluk farkları −2.3 (bağlaç NER) ile +1.9 (bağlaç eş anlamlısı, [0.0, 4.8]) puan arasında değişmiş, tüm güven aralıkları sıfırı içermiştir. Yanıtların %83–89’u temel istem yanıtlarıyla aynıdır. Bağlaç eş anlamlısı yöntemiyle bazı sorularda bir modelin yanlış yanıtı düzelirken başka bir modelin doğru yanıtı bozulmuştur. Hiçbir modelin doğru yanıtlayamadığı soruların oranı temel istemde 30/35, bağlaç çözümleme varyantlarında 31–32/35 olarak bulunmuştur. Eş anlamlı bağlaç içeren seçeneğe öncelik veren kural, model çağrısı yapılmayan ön kontrolde şans düzeyine yakın sonuç vermiştir (%33, şans düzeyi %35).
