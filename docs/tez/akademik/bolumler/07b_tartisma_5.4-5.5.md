# 5. Tartışma ve Sonuç (5.4–5.5)

9 paragraf, 501 kelime. Kaynak: `Tez_Taslak_v2.docx`

## 1. ChatGPT istemi

```text
Sen Türkçe akademik yazım konusunda deneyimli bir tez editörüsün. Aşağıda bir yüksek lisans tezinin "5. Tartışma ve Sonuç (5.4–5.5)" bölümü var.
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
- 5.4'teki açıklamalar olası nedenlerdir, kanıtlanmış neden değildir; kesinleştirme.
```

## 2. Mevcut metin

### 5.4 Neden Hiçbir Yöntem B00'ı Geçemedi?

**[5.4-P1]** Ek bilginin niteliği. Model, isteme eklenen ilişkilerin bir bölümünü anlatıdan kendisi çıkarabiliyorsa bu ilişkilerin tekrarlanması sınırlı yarar sağlayabilir. Deneylerde modelin iç temsilleri doğrudan incelenmediği için bu açıklama bir varsayım olarak kalmaktadır. Öte yandan eklenen bilginin doğruluğu da değişkendir. Kör denetimde D22’nin ürettiği 154 ilişkinin 65’i (%42) yanlış olarak etiketlenmiştir.

**[5.4-P2]** Çeldirici seçimi. Birden fazla modelin yanıldığı sorularda yanlış yanıtların aynı çeldiricide toplanma oranı 0.87 ile 0.90 arasında değişmiştir. Sözcük benzerliği ve incelenen 14 anlatı özelliği bu örüntüyü açıklamakta yetersiz kalmıştır. Yapılandırılmış düşünce zinciriyle elde edilen yanıtların %78’inde de özgün istemde çoğunluğun seçtiği yanlış seçenek tekrarlanmıştır.

**[5.4-P3]** İlişkilerin önem sırası. Bir hikâyede birden fazla neden–sonuç ilişkisi bulunabilir. Bunlardan biri yalnızca bir olayın sonucunu açıklarken bir diğeri hikâyenin bütününden çıkarılacak dersi belirleyebilir. D22, saptadığı ilişkileri önem sırasına koymadan sunar. Bu nedenle ilişkileri doğru çıkardığı durumlarda bile hangi ilişkinin anlatının ana iletisini taşıdığı konusunda modele sınırlı ipucu vermiş olabilir.

**[5.4-P4]** Etiket belirsizliği. Kodlama için kullanılan dil modeli, 35 zor sorunun 19’unda seçilen yanıtı en az yanıt anahtarındaki seçenek kadar savunulabilir bulmuştur. Bu değerlendirme, bazı sorularda birden fazla yorumun mümkün olduğuna işaret eder. İnsan değerlendirmesi tamamlanmadığından bu 19 sorunun kaçında yanıt anahtarının hatalı olduğu bilinmemektedir.

**[5.4-P5]** İstatistiksel güç. Deney tasarımına bağlı olarak %80 güçle saptanabilen en küçük fark 3.5 ile 8.4 puan arasında değişmektedir. Dolayısıyla 1–2 puanlık bir artış bu deneylerde gözden kaçabilir. G3’te daha geniş bir örneklem kullanılmasının gerekçesi bu sınırlılığı azaltmaktır.

### 5.5 Literatürle Karşılaştırma

**[5.5-P1]** Çok adımlı akıl yürütme görevlerinde düşünce zinciri kullanımının başarıyı artırabildiği bildirilmiştir (Wei vd., 2022; Suzgun vd., 2023). Bu çalışmada zor sorularda B00 ile eşleştirilen 172 çiftte artış +5.2 puandır. Ancak güven aralığının alt sınırı sıfırdır ve yanıtların %78’i özgün istemde çoğunluğun seçtiği yanlış seçenekle aynıdır. Bu bulgu, bazı sorularda güçlüğün hangi seçeneğin anlatının ana iletisini en iyi yansıttığına karar verme aşamasında ortaya çıkabileceğini düşündürmektedir.

**[5.5-P2]** Sclar vd. (2024), anlamı koruyan biçim değişikliklerinin de model yanıtlarını etkileyebildiğini göstermiştir. Bu çalışmada yalnızca rehber cümle ekleyen C01 ile DDİ yöntemleri benzer yönde ve büyüklükte değişimlere yol açmıştır. Üstelik G2’de yöntemlerin B00’dan farklı yanıt üretme oranı, B00’ın kendi tekrarları arasındaki değişim oranına yakındır. Bu koşullarda gözlenen farkı yalnızca ek bilginin içeriğine bağlamak güçtür.

**[5.5-P3]** MORABLES'ı tanıtan çalışmada, büyük modellerin dersi gerçek ahlaki çıkarımdan çok hikâye olaylarıyla tema eşleştirmesine dayanarak bulabildiği ileri sürülmüştür (Marcuzzo vd., 2025). Bu çalışmada MORABLES yanlışlarının %79'unun hikâyenin bir alt olayından çıkan ders ve sıfatlara dayanan ders çeldiricilerine gitmesi bu yorumla tutarlıdır; ancak yüzeysel sözcük benzerliği yanlışları açıklamamaktadır. AnaloBench'te uzun hikâyelerin modeller için daha zor olduğu bildirilmiştir (Ye vd., 2024); bu çalışmada da en düşük özgün doğruluk AnaloBench'te (%71.1) ölçülmüştür. BIG-bench görevinde ise ortalama doğruluk %89.5 ve modeller arası uyuşma 0.88'dir. Bu, yaşlanan veri setlerinin üst sıradaki modelleri ayırt edemez hâle geldiği gözlemiyle (Akhtar vd., 2026) uyumludur ve iyileştirme için sınırlı bir pay bırakmaktadır.

**[5.5-P4]** Küçük alt gruplarda görülen büyük etkilerin bağımsız tekrarda kaybolması (G2'de MORABLES +10.0, G3'te 0.0), düşük güçlü çalışmalarda anlamlı bulunan etkilerin şişirilmiş olmasına ilişkin uyarılarla (Ioannidis, 2005; Button vd., 2013), zor sorularda ortaya çıkan kendiliğinden artış ise ortalamaya dönüşle (Barnett vd., 2005) örtüşmektedir. Bu nedenle çalışmada ön kayıt ve bağımsız doğrulama kümesi kullanılmıştır (Nosek vd., 2018).

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| 5.4-P1 | 154, 65, %42 | – |
| 5.4-P2 | 0.87, 0.90, 14, %78 | – |
| 5.4-P4 | 35, 19, 19 | – |
| 5.4-P5 | %80, 3.5, 8.4, 1–2 | – |
| 5.5-P1 | 172, +5.2, %78 | (Wei vd., 2022; Suzgun vd., 2023) |
| 5.5-P2 | – | Sclar vd. (2024) |
| 5.5-P3 | %79, %71.1, %89.5, 0.88 | (Marcuzzo vd., 2025); (Ye vd., 2024); (Akhtar vd., 2026) |
| 5.5-P4 | +10.0, 0.0 | (Ioannidis, 2005; Button vd., 2013); (Barnett vd., 2005); (Nosek vd., 2018) |

## 4. Benim metnim

### 5.4 Neden Hiçbir Yöntem B00'ı Geçemedi?

**[5.4-P1]** Ek bilginin sağlayabileceği katkı, modelin anlatıdan hangi ilişkileri çıkarabildiğine ve isteme eklenen ilişkilerin doğruluğuna bağlı olabilir. Modelin zaten belirleyebildiği bir ilişkinin istemde tekrarlanması sınırlı yarar sağlayabilir. Modellerin iç temsilleri doğrudan incelenmediğinden bu olasılık sınanamamıştır. Ek bilginin doğruluğuna ilişkin kör denetimde ise değerlendirmeyi yapan dil modeli D22’nin ürettiği 154 ilişkinin 65’ini (%42) yanlış olarak etiketlemiştir.


**[5.4-P2]** Birden fazla modelin yanıldığı sorularda yanlış yanıtların aynı çeldiricide toplanma oranı 0.87 ile 0.90 arasında değişmiştir. Sözcük benzerliği ve incelenen 14 anlatı özelliği, modellerin neden aynı seçeneğe yöneldiğini açıklamakta yetersiz kalmıştır. Yapılandırılmış düşünce zinciri kullanıldığında da yanıtların %78’inde özgün istemde çoğunluğun seçtiği yanlış seçenek tekrarlanmıştır.


**[5.4-P3]** Bir anlatıdaki neden–sonuç ilişkileri, ana ileti açısından farklı önem taşıyabilir. Örneğin bir ilişki tek bir olayın sonucunu açıklarken bir diğeri anlatının bütününden çıkarılacak dersi belirleyebilir. D22, belirlediği ilişkileri önem sırasına koymadan sunmaktadır. Bu nedenle doğru çıkarılan ilişkiler bile ana iletiyi hangi ilişkinin taşıdığı konusunda modele sınırlı ipucu vermiş olabilir.


**[5.4-P4]** Bazı sorularda anlatının birden fazla yoruma elverişli olması da değerlendirmeyi güçleştirebilir. Kodlamayı yapan dil modeli, 35 zor sorunun 19’unda seçilen yanıtı en az yanıt anahtarındaki seçenek kadar savunulabilir bulmuştur. İnsan değerlendirmesi tamamlanmadığından bu 19 sorunun kaçında yanıt anahtarının hatalı olduğu bilinmemektedir.


**[5.4-P5]** Küçük doğruluk farklarının saptanabilmesi deneyin istatistiksel gücüyle sınırlıdır. Deney tasarımına göre %80 güçle saptanabilecek en küçük fark 3.5 ile 8.4 puan arasında değişmektedir. Bu nedenle 1–2 puanlık bir artış gözden kaçmış olabilir. G3’te daha geniş bir örneklem kullanılarak bu sınırlılığın azaltılması amaçlanmıştır.


### 5.5 Literatürle Karşılaştırma

**[5.5-P1]** Çok adımlı akıl yürütme görevlerinde düşünce zinciri kullanımının başarıyı artırabildiği bildirilmiştir (Wei vd., 2022b; Suzgun vd., 2023). Bu çalışmada zor sorular için B00 ile eşleştirilen 172 çiftte +5.2 puanlık bir doğruluk farkı gözlenmiştir. Ancak güven aralığının alt sınırı sıfırdır. Ayrıca tüm düşünce zinciri yanıtlarının %78’inde özgün istemde çoğunluğun seçtiği yanlış seçenek tekrarlanmıştır. Bu örüntü, bazı sorularda güçlüğün anlatının ana iletisini en iyi yansıtan seçeneği belirleme aşamasında ortaya çıkabileceğini düşündürmektedir.


**[5.5-P2]** Sclar vd. (2024), anlam korunduğunda bile istemin biçimindeki değişikliklerin model yanıtlarını etkileyebildiğini göstermiştir. Bu çalışmada yalnızca rehber cümle eklenen C01 koşulu ile DDİ yöntemlerinde benzer yönde ve büyüklükte değişimler gözlenmiştir. G2’de yöntemlerle B00 arasındaki yanıt değişim oranı da B00’ın kendi tekrarları arasındaki orana yakındır. Dolayısıyla gözlenen farkın ne kadarının ek bilginin içeriğinden kaynaklandığını belirlemek güçtür.


**[5.5-P3]** MORABLES’ı tanıtan çalışmada, büyük modellerin ahlaki çıkarım yapmadan da olayları temalarla eşleştirerek doğru dersi bulabildiği ileri sürülmüştür (Marcuzzo vd., 2025). Bu çalışmada MORABLES’taki yanlış yanıtların %79’unda bir alt olaya veya hikâyedeki sıfatlara dayanan derslerin seçilmesi bu yorumla uyumludur. Ancak incelenen sözcük benzerliği ölçüleri bu seçimleri açıklamakta yetersiz kalmıştır. AnaloBench’te uzun hikâyelerin modeller açısından daha zor olduğu bildirilmiştir (Ye vd., 2024). Bu çalışmada özgün istemle en düşük doğruluk AnaloBench’te (%71.1) ölçülmüştür. BIG-bench görevinde ise ortalama doğruluk %89.5, modeller arası uyuşma 0.88’dir. Yüksek başlangıç doğruluğu, iyileştirme için sınırlı pay bırakmaktadır. Bu bulgu, yaygın veri setlerinin zamanla yüksek başarı gösteren modelleri ayırt etmekte zorlandığı yönündeki gözlemle uyumludur (Akhtar vd., 2026).


**[5.5-P4]** MORABLES alt grubunda G2’de +10.0 puan olan fark G3’te 0.0 puana inmiştir. Bu sonuç, istatistiksel gücü düşük çalışmalarda anlamlı bulunan etkilerin olduğundan büyük tahmin edilebileceğine ilişkin uyarılarla uyumludur (Ioannidis, 2005; Button vd., 2013). Zor sorularda yöntem değişmeden gözlenen artışlar da ortalamaya dönüşle ilişkili olabilir (Barnett vd., 2005). Keşifsel bulguları doğrulayıcı bulgulardan ayırmak için ön kayıt ve bağımsız doğrulama kümesi kullanılmıştır (Nosek vd., 2018).
