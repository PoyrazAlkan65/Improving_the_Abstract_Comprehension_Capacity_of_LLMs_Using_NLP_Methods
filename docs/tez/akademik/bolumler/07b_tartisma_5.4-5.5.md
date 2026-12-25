# 5. Tartışma ve Sonuç (5.4–5.5)

10 paragraf, 686 kelime. Kaynak: `Tez_Akademik.docx`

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
- Yöntem ve deney adları (ör. temel istem, ilişkisel soyutlama, doğrulama deneyi) aynen kalır; eş anlamlısını kullanma.
- Terimler: istem, temel istem, yanıt, doğruluk, puan, çeldirici, gürültü tabanı, anlatı, DDİ, BDM. "Cevap", "prompt", "tablo" kullanma; "çizelge" kullan.
- Edilgen ve nesnel anlatım kullan; "ben/biz" kullanma. Süslü ve abartılı ifadelerden kaçın.
- Şekil ve çizelge başlıkları ile çizelge içerikleri yalnız bağlam içindir, onları yeniden yazma.

Bu bölüme özel:
- Bulguyu tekrarlayan cümle ile yorumlayan cümleyi ayırt et; gereksiz tekrarı göster.
- Nedensellik bildiren ifadeleri denetle; veriyle desteklenmeyen kesinlik varsa uyar.
- 5.4'teki açıklamalar olası nedenlerdir, kanıtlanmış neden değildir; kesinleştirme.
```

## 2. Mevcut metin

### 5.4 Anlamlı Bir Artış Saptanmamasının Olası Nedenleri

**[5.4-P1]** Ek bilginin niteliği. Ek bilginin sağlayabileceği katkı, modelin anlatıdan hangi ilişkileri çıkarabildiğine ve isteme eklenen ilişkilerin doğruluğuna bağlı olabilir. Modelin zaten belirleyebildiği bir ilişkinin istemde tekrarlanması sınırlı yarar sağlayabilir. Modellerin iç temsilleri doğrudan incelenmediğinden bu olasılık sınanamamıştır. Ek bilginin doğruluğuna ilişkin kör denetimde ise değerlendirmeyi yapan dil modeli ilişkisel soyutlamanın ürettiği 154 ilişkinin 65’ini (%42) yanlış olarak etiketlemiştir. İkinci kodlayıcıda bu oran %50’dir (77/154).

**[5.4-P2]** Çeldirici seçimi. Birden fazla modelin yanıldığı sorularda yanlış yanıtların aynı çeldiricide toplanma oranı 0.87 ile 0.90 arasında değişmiştir. Sözcük benzerliği ve incelenen 14 anlatı özelliği, modellerin neden aynı seçeneğe yöneldiğini açıklamakta yetersiz kalmıştır. Yapılandırılmış düşünce zinciri kullanıldığında da yanıtların %78’inde özgün istemde çoğunluğun seçtiği yanlış seçenek tekrarlanmıştır.

**[5.4-P3]** İlişkilerin önem sırası. Bir anlatıdaki neden–sonuç ilişkileri, ana ileti açısından farklı önem taşıyabilir. Örneğin bir ilişki tek bir olayın sonucunu açıklarken bir diğeri anlatının bütününden çıkarılacak dersi belirleyebilir. İlişkisel soyutlama, belirlediği ilişkileri önem sırasına koymadan sunmaktadır. Bu nedenle doğru çıkarılan ilişkiler bile ana iletiyi hangi ilişkinin taşıdığı konusunda modele sınırlı ipucu vermiş olabilir.

**[5.4-P4]** Etiket belirsizliği. Bazı sorularda anlatının birden fazla yoruma elverişli olması da değerlendirmeyi güçleştirebilir. Kodlamayı yapan dil modeli (Claude), 35 zor sorunun 19’unda seçilen yanıtı en az yanıt anahtarındaki seçenek kadar savunulabilir bulmuştur. İkinci kodlayıcı ise 35 sorunun 30’unda yanıt anahtarını tartışmalı veya yanlış bulmuştur. İki kodlama arasındaki uyum düşük olduğundan (κ = 0.03) ve sorular insan değerlendiriciler tarafından incelenmediğinden bu soruların kaçında yanıt anahtarının hatalı olduğu bilinmemektedir.

**[5.4-P5]** İstatistiksel güç. Küçük doğruluk farklarının saptanabilmesi deneyin istatistiksel gücüyle sınırlıdır. Deney tasarımına göre %80 güçle saptanabilecek en küçük fark 3.5 ile 8.4 puan arasında değişmektedir (Bölüm 3.8 ve 4.7). Bu nedenle 1–2 puanlık bir artış gözden kaçmış olabilir. Doğrulama deneyinde daha geniş bir örneklem kullanılarak bu sınırlılığın azaltılması amaçlanmıştır.

### 5.5 Literatürle Karşılaştırma

**[5.5-P1]** Çok adımlı akıl yürütme görevlerinde düşünce zinciri kullanımının başarıyı artırabildiği bildirilmiştir (Wei vd., 2022b; Suzgun vd., 2023). Bu çalışmada zor sorular için temel istemle eşleştirilen 172 çiftte +5.2 puanlık bir doğruluk farkı gözlenmiştir. Ancak güven aralığının alt sınırı sıfırdır. Ayrıca tüm düşünce zinciri yanıtlarının %78’inde özgün istemde çoğunluğun seçtiği yanlış seçenek tekrarlanmıştır. Bu örüntü, bazı sorularda güçlüğün anlatının ana iletisini en iyi yansıtan seçeneği belirleme aşamasında ortaya çıkabileceğini düşündürmektedir.

**[5.5-P2]** Sclar vd. (2024), anlam korunduğunda bile istemin biçimindeki değişikliklerin model yanıtlarını etkileyebildiğini göstermiştir. Bu çalışmada yalnızca rehber cümle eklenen kontrol koşulu ile DDİ yöntemlerinde benzer yönde ve büyüklükte değişimler gözlenmiştir. Dengeli soru deneyinde yöntemlerle temel istem arasındaki yanıt değişim oranı da temel istemin kendi tekrarları arasındaki orana yakındır. Dolayısıyla gözlenen farkın ne kadarının ek bilginin içeriğinden kaynaklandığını belirlemek güçtür.

**[5.5-P3]** Dilsel yapının isteme eklenmesiyle doğrulukta artış saptanmaması, AMR ve anlamsal çözümleme sonuçlarını isteme ekleyen çalışmaların bulgularıyla genel olarak uyumludur (Jin vd., 2024; An vd., 2025). Ancak bu çalışmalarda görevler, modeller ve eklenen gösterimler farklıdır. Raut vd. (2025) kısa bağlamlarda başarının çoğunlukla düştüğünü bildirmiştir. Bu tezdeki anlatılar da çoğunlukla kısa olmakla birlikte, bağlam uzunluğunun etkisi ayrıca sınanmamıştır. Khojasteh vd. (2026) anlatılar arası analojide soyutlamanın başarıyı artırdığını bildirmiştir. Söz konusu çalışmada soyutlamalar BDM’lerle üretilmiş ve ayrı bir eşleme bileşeninde kullanılmış, bu tezde ise kurallarla çıkarılan ilişkiler yalnızca isteme eklenmiştir. Sonuçlardaki ayrışma bu tasarım farkıyla ilişkili olabilir.

**[5.5-P4]** MORABLES’ı tanıtan çalışmada, büyük modellerin ahlaki çıkarım yapmadan da olayları temalarla eşleştirerek doğru dersi bulabildiği ileri sürülmüştür (Marcuzzo vd., 2025). Bu çalışmada MORABLES’taki yanlış yanıtların %79’unda bir alt olaya veya hikâyedeki sıfatlara dayanan derslerin seçilmesi bu yorumla uyumludur. Ancak incelenen sözcük benzerliği ölçüleri bu seçimleri açıklamakta yetersiz kalmıştır. AnaloBench’te uzun hikâyelerin modeller açısından daha zor olduğu bildirilmiştir (Ye vd., 2024). Bu çalışmada özgün istemle en düşük doğruluk AnaloBench’te (%71.1) ölçülmüştür. Ancak yalnızca 10 cümlelik alt küme kullanıldığından hikâye uzunluğunun etkisi incelenmemiştir. BIG-bench görevinde ise ortalama doğruluk %89.5, modeller arası uyuşma 0.88’dir. Yüksek başlangıç doğruluğu, iyileştirme için sınırlı pay bırakmaktadır. Bu bulgu, yaygın veri setlerinin zamanla yüksek başarı gösteren modelleri ayırt etmekte zorlandığı yönündeki gözlemle uyumludur (Akhtar vd., 2026).

**[5.5-P5]** MORABLES alt grubunda dengeli soru deneyinde +10.0 puan olan fark, doğrulama deneyinde 0.0 puana inmiştir. Bu sonuç, istatistiksel gücü düşük çalışmalarda anlamlı bulunan etkilerin olduğundan büyük tahmin edilebileceğine ilişkin uyarılarla uyumludur (Ioannidis, 2005; Button vd., 2013). Zor sorularda yöntem değişmeden gözlenen artışlar da ortalamaya dönüşle ilişkili olabilir (Barnett vd., 2005). Keşifsel bulguları doğrulayıcı bulgulardan ayırmak için ön kayıt ve bağımsız doğrulama kümesi kullanılmıştır (Nosek vd., 2018).

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| 5.4-P1 | 154, 65, %42, %50, 77, 154 | – |
| 5.4-P2 | 0.87, 0.90, 14, %78 | – |
| 5.4-P4 | 35, 19, 35, 30, 0.03 | – |
| 5.4-P5 | %80, 3.5, 8.4, 3.8, 4.7, 1–2 | – |
| 5.5-P1 | 172, +5.2, %78 | (Wei vd., 2022b; Suzgun vd., 2023) |
| 5.5-P2 | – | Sclar vd. (2024) |
| 5.5-P3 | – | (Jin vd., 2024; An vd., 2025); Raut vd. (2025); Khojasteh vd. (2026) |
| 5.5-P4 | %79, %71.1, 10, %89.5, 0.88 | (Marcuzzo vd., 2025); (Ye vd., 2024); (Akhtar vd., 2026) |
| 5.5-P5 | +10.0, 0.0 | (Ioannidis, 2005; Button vd., 2013); (Barnett vd., 2005); (Nosek vd., 2018) |

## 4. Benim metnim

### 5.4 Anlamlı Bir Artış Saptanmamasının Olası Nedenleri

**[5.4-P1]** **Ek bilginin niteliği.** Ek bilginin sağlayabileceği katkı, modelin anlatıdan hangi ilişkileri çıkarabildiğine ve isteme eklenen ilişkilerin doğruluğuna bağlı olabilir. Modelin zaten belirleyebildiği bir ilişkinin istemde tekrarlanması sınırlı yarar sağlayabilir. Modellerin iç temsilleri doğrudan incelenmediğinden bu olasılık sınanamamıştır. Ek bilginin doğruluğuna ilişkin kör denetimde ise değerlendirmeyi yapan dil modeli ilişkisel soyutlamanın ürettiği 154 ilişkinin 65’ini (%42) yanlış olarak etiketlemiştir. İkinci kodlayıcıda bu oran %50’dir (77/154).


**[5.4-P2]** **Çeldirici seçimi.** Birden fazla modelin yanıldığı sorularda yanlış yanıtların aynı çeldiricide toplanma oranı 0.87 ile 0.90 arasında değişmiştir. Sözcük benzerliği ve incelenen 14 anlatı özelliği, modellerin neden aynı seçeneğe yöneldiğini açıklamakta yetersiz kalmıştır. Yapılandırılmış düşünce zinciri kullanıldığında da yanıtların %78’inde özgün istemde çoğunluğun seçtiği yanlış seçenek tekrarlanmıştır.


**[5.4-P3]** **İlişkilerin önem sırası.** Bir anlatıdaki neden–sonuç ilişkileri, ana ileti açısından farklı önem taşıyabilir. Örneğin bir ilişki tek bir olayın sonucunu açıklarken bir diğeri anlatının bütününden çıkarılacak dersi belirleyebilir. İlişkisel soyutlama, belirlediği ilişkileri önem sırasına koymadan sunmaktadır. Bu nedenle doğru çıkarılan ilişkiler bile ana iletiyi hangi ilişkinin taşıdığı konusunda modele sınırlı ipucu vermiş olabilir.


**[5.4-P4]** **Etiket belirsizliği.** Bazı sorularda anlatının birden fazla yoruma elverişli olması da değerlendirmeyi güçleştirebilir. Kodlamayı yapan dil modeli (Claude), 35 zor sorunun 19’unda seçilen yanıtı en az yanıt anahtarındaki seçenek kadar savunulabilir bulmuştur. İkinci kodlayıcı ise 35 sorunun 30’unda yanıt anahtarını tartışmalı veya yanlış bulmuştur. İki kodlama arasındaki uyum düşük olduğundan (κ = 0.03) ve sorular insan değerlendiriciler tarafından incelenmediğinden bu soruların kaçında yanıt anahtarının hatalı olduğu bilinmemektedir.


**[5.4-P5]** **İstatistiksel güç.** Küçük doğruluk farklarının saptanabilmesi deneyin istatistiksel gücüyle sınırlıdır. Deney tasarımına göre %80 güçle saptanabilecek en küçük fark 3.5 ile 8.4 puan arasında değişmektedir (Bölüm 3.8 ve 4.7). Bu nedenle 1–2 puanlık bir artış gözden kaçmış olabilir. Doğrulama deneyinde daha geniş bir örneklem kullanılarak bu sınırlılığın azaltılması amaçlanmıştır.


### 5.5 Literatürle Karşılaştırma

**[5.5-P1]** Çok adımlı akıl yürütme görevlerinde düşünce zinciri kullanımının başarıyı artırabildiği bildirilmiştir (Wei vd., 2022b; Suzgun vd., 2023). Bu çalışmada zor sorular için temel istemle eşleştirilen 172 çiftte +5.2 puanlık bir doğruluk farkı gözlenmiştir. Ancak güven aralığının alt sınırı sıfırdır. Ayrıca tüm düşünce zinciri yanıtlarının %78’inde özgün istemde çoğunluğun seçtiği yanlış seçenek tekrarlanmıştır. Bu örüntü, bazı sorularda güçlüğün anlatının ana iletisini en iyi yansıtan seçeneği belirleme aşamasında ortaya çıkabileceğini düşündürmektedir.


**[5.5-P2]** Sclar vd. (2024), anlam korunduğunda bile istemin biçimindeki değişikliklerin model yanıtlarını etkileyebildiğini göstermiştir. Bu çalışmada yalnızca rehber cümle eklenen kontrol koşulu ile DDİ yöntemlerinde benzer yönde ve büyüklükte değişimler gözlenmiştir. Dengeli soru deneyinde yöntemlerle temel istem arasındaki yanıt değişim oranı da temel istemin kendi tekrarları arasındaki orana yakındır. Dolayısıyla gözlenen farkın ne kadarının ek bilginin içeriğinden kaynaklandığını belirlemek güçtür.


**[5.5-P3]** Dilsel yapının isteme eklenmesiyle doğrulukta artış saptanmaması, AMR ve anlamsal çözümleme sonuçlarını isteme ekleyen çalışmaların bulgularıyla genel olarak uyumludur (Jin vd., 2024; An vd., 2025). Ancak bu çalışmalarda görevler, modeller ve eklenen gösterimler farklıdır. Raut vd. (2025) kısa bağlamlarda başarının çoğunlukla düştüğünü bildirmiştir. Bu tezdeki anlatılar da çoğunlukla kısa olmakla birlikte, bağlam uzunluğunun etkisi ayrıca sınanmamıştır. Khojasteh vd. (2026) anlatılar arası analojide soyutlamanın başarıyı artırdığını bildirmiştir. Söz konusu çalışmada soyutlamalar BDM’lerle üretilmiş ve ayrı bir eşleme bileşeninde kullanılmış, bu tezde ise kurallarla çıkarılan ilişkiler yalnızca isteme eklenmiştir. Sonuçlardaki ayrışma bu tasarım farkıyla ilişkili olabilir.


**[5.5-P4]** MORABLES’ı tanıtan çalışmada, büyük modellerin ahlaki çıkarım yapmadan da olayları temalarla eşleştirerek doğru dersi bulabildiği ileri sürülmüştür (Marcuzzo vd., 2025). Bu çalışmada MORABLES’taki yanlış yanıtların %79’unda bir alt olaya veya hikâyedeki sıfatlara dayanan derslerin seçilmesi bu yorumla uyumludur. Ancak incelenen sözcük benzerliği ölçüleri bu seçimleri açıklamakta yetersiz kalmıştır. AnaloBench’te uzun hikâyelerin modeller açısından daha zor olduğu bildirilmiştir (Ye vd., 2024). Bu çalışmada özgün istemle en düşük doğruluk AnaloBench’te (%71.1) ölçülmüştür. Ancak yalnızca 10 cümlelik alt küme kullanıldığından hikâye uzunluğunun etkisi incelenmemiştir. BIG-bench görevinde ise ortalama doğruluk %89.5, modeller arası uyuşma 0.88’dir. Yüksek başlangıç doğruluğu, iyileştirme için sınırlı pay bırakmaktadır. Bu bulgu, yaygın veri setlerinin zamanla yüksek başarı gösteren modelleri ayırt etmekte zorlandığı yönündeki gözlemle uyumludur (Akhtar vd., 2026).


**[5.5-P5]** MORABLES alt grubunda dengeli soru deneyinde +10.0 puan olan fark, doğrulama deneyinde 0.0 puana inmiştir. Bu sonuç, istatistiksel gücü düşük çalışmalarda anlamlı bulunan etkilerin olduğundan büyük tahmin edilebileceğine ilişkin uyarılarla uyumludur (Ioannidis, 2005; Button vd., 2013). Zor sorularda yöntem değişmeden gözlenen artışlar da ortalamaya dönüşle ilişkili olabilir (Barnett vd., 2005). Keşifsel bulguları doğrulayıcı bulgulardan ayırmak için ön kayıt ve bağımsız doğrulama kümesi kullanılmıştır (Nosek vd., 2018).
