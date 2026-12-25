# 3. Materyal ve Yöntem (3.1–3.4)

10 paragraf, 599 kelime. Kaynak: `Tez_Akademik.docx`

## 1. ChatGPT istemi

```text
Sen Türkçe akademik yazım konusunda deneyimli bir tez editörüsün. Aşağıda bir yüksek lisans tezinin "3. Materyal ve Yöntem (3.1–3.4)" bölümü var.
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
- Ölçüt tekrarlanabilirliktir: başka bir araştırmacının deneyi yinelemesi için belirsiz kalan yeri soru olarak yaz.
- Teknik adları (Vercel AI Gateway, PostgreSQL, tablo ve şablon adları) değiştirme.
- Geçmiş zamanlı edilgen anlatımı koru.
```

## 2. Mevcut metin

### 3. MATERYAL VE YÖNTEM

**[3-P1]** Deneylerde gözlem birimi, bir modelin belirli bir deney koşulunda tek bir soruya verdiği yanıt olarak tanımlanmıştır. İstemin hazırlanmasından yanıtın değerlendirilmesine kadar izlenen adımlar Şekil 3.1’de gösterilmiştir.

> *Şekil 3.1 Bir gözlemin işlem akışı. Doğru yanıt yalnız 5. adımda, ayrıştırılan yanıtla karşılaştırmak için kullanılır*

### 3.1 Veri Setleri

**[3.1-P1]** Ana soru havuzu, dört veri setinin her birinden 100’er soru seçilerek oluşturulmuştur (Çizelge 3.1). Seçimin tekrarlanabilmesi için rastgele sayı üretecinin başlangıç değeri 42 olarak belirlenmiştir. Havuzdaki 400 sorunun tamamı çoktan seçmelidir. Temel istemde modelden seçtiği şıkkın harfini belirtmesi istenmiştir.

> *Çizelge 3.1 Kullanılan veri setleri*

| Veri seti | Görev | Seçenek | Soru (ana / G3) | Kaynak |
| --- | --- | --- | --- | --- |
| BIG-bench (BB) | Anlatıya uyan atasözünü seçme | 5 | 100 / — | Srivastava vd. (2023) |
| ARN | Analojik anlatıyı seçme | 2 | 100 / 50 | Sourati vd. (2024) |
| MORABLES (MOR) | Fablın dersini seçme | 5 | 100 / 90 | Marcuzzo vd. (2025) |
| AnaloBench (ANB) | Uzun hikâyede analojik eşi seçme | 4 | 100 / 12 | Ye vd. (2024) |

**[3.1-P2]** MORABLES veri setindeki çeldiriciler, dersin nasıl türetildiğine göre sınıflandırılmıştır. Bu sınıflar hikâyenin bir alt olayından çıkarılan dersi (partial_story), hikâyedeki sıfatlara dayanan dersi (based_on_adjectives), ilgisiz sıfatlar eklenmiş dersi (injected_adjectives) ve benzer karakterlerin yer aldığı başka bir fablın dersini (similar_characters) kapsamaktadır. Hata çözümlemesinde modellerin yöneldiği çeldirici türleri bu sınıflar üzerinden belirlenmiştir.

**[3.1-P3]** Bağımsız doğrulama aşamasında (Faz G3) ana havuzun dışında kalan 152 soru kullanılmıştır. Sorular aynı kaynak dosyalardan, ana havuz için uygulanan dönüştürme işlemiyle elde edilmiştir. Ana havuzdaki sorularla kaynak kimliği, sorgu anlatısı, doğru seçenek ya da örtük ders bakımından örtüşen sorular dışlanmıştır. Seçimde başlangıç değeri 2026 olarak belirlenmiş, yöntem çıktıları, soru zorluğu ve model yanıtları dikkate alınmamıştır. Görev dosyası depoda bulunmadığı için BIG-bench G3’e alınmamıştır. AnaloBench’te ise dışlama ölçütleri uygulandıktan sonra 12 uygun soru kalmıştır.

### 3.2 Modeller ve Erişim

**[3.2-P1]** Ana veri altı BDM’den elde edilmiştir. Kullanılan modeller Claude Opus 4.5, Gemini 2.5 Pro, GPT-5.2, Grok-4.7 (BIG-bench’in ilk koşusunda Grok-3), DeepSeek-R1 ve Llama-4-Scout’tur. Faz D’de altı modelin tamamı, bağlaç deneylerinde beş model, sonraki aşamalarda ise GPT-5.2, Llama-4-Scout ve DeepSeek-R1 kullanılmıştır. Yöntemlerin ilk elemesi (Faz 1) iki pilot modelle gerçekleştirilmiştir.

**[3.2-P2]** Özgün istemle ana havuzdaki 400 sorunun 217’si altı model tarafından bütün koşularda doğru yanıtlanmıştır. Bu sorularda doğruluk artışı gözlenemeyeceğinden, Faz 1’in ardından bağlaç tabanlı ve hedefli yöntemler öncelikle modellerin en çok zorlandığı 35 soruda sınanmıştır (Bölüm 3.7). Araştırma kaynaklarının sınırlı olması nedeniyle Faz E’den sonraki aşamalar üç modelle yürütülmüştür. Bu modellerden Llama-4-Scout ve DeepSeek-R1, özgün istemle genel doğruluğu en düşük iki modeldir. GPT-5.2 ise düşünce zinciri denemesinde en çok doğru yanıt veren iki modelden biridir (35 soruda 6). Böylece yöntemlerin etkisi, hem genel doğruluğu düşük modellerde hem de düşünce zinciriyle görece yüksek sonuç veren bir modelde incelenebilmiştir. Üç modelle yapılan deneylerde anlamlı bir doğruluk artışı saptanmamış ve deneyler altı modele genişletilmemiştir.

**[3.2-P3]** Tüm modellere Vercel AI Gateway üzerinden erişilmiştir. Her istekte sistem istemi kullanılmadan tek bir kullanıcı iletisi gönderilmiştir. İsteklerde sıcaklık değeri 0 olarak belirtilmiş, çıktı sınırı modele göre 2048–8192 belirteç arasında ayarlanmıştır. Bu ayarlarda da aynı istem tekrarlandığında yanıtların değişebildiği gözlenmiştir. Bu değişim gürültü tabanı olarak ayrıca ölçülmüştür (Bölüm 4.3).

### 3.3 Deney Altyapısı

**[3.3-P1]** Sorular, istemler, yanıtlar ve belirteç kullanımları PostgreSQL veri tabanında saklanmıştır. Ana veriyi içeren questions ve model_responses tabloları salt okunur tutulmuş, deney kayıtları yalnızca lab_\* tablolarına yazılmıştır. Örneklem manifestlerinin değiştirilmesi veri tabanı tetikleyicileriyle engellenmiştir. Her istek için istem özeti, üretim ayarları, yöntem sürümü ve tekrar numarasından bir anahtar türetilmiştir. Bu anahtar aracılığıyla önbellekten alınan yanıtlar ile yeni çağrılardan elde edilen yanıtlar ayırt edilmiştir. Sonuçlar salt okunur bir panelden izlenmiştir.

### 3.4 İstem Şablonu

**[3.4-P1]** Deney koşullarının tümünde istemler aynı şablondan (v2.0) üretilmiş ve anlatı metni değiştirilmeden korunmuştur. Temel istemde (B00) veri setine ait görev talimatına, anlatıya, seçeneklere ve “Answer: \<harf>” biçimindeki yanıt talimatına yer verilmiştir. İstem değişikliğinin etkisini DDİ çıktısının etkisinden ayırabilmek için C01 koşulunda B00’a yalnızca bir rehber cümle eklenmiştir. Dxx yöntemlerinde seçeneklerin ardından “otomatik olarak çıkarılmıştır, hata içerebilir” uyarısıyla başlayan ayrı bir bilgi bloğu sunulmuştur. Faz 1’de bu blokla birlikte bir rehber cümle kullanılmış, -ng varyantlarında ise bu cümle çıkarılmıştır. Faz G’de “adım adım düşün” gibi yönlendirici ifadelerin istemde yer alması testlerle engellenmiştir. B00 ve D22 için örnek istemler EK 1’de sunulmuştur.

**[3.4-P2]** Aranan yapının anlatıda bulunamadığı durumlarda bilgi bloğu boş bırakılmıştır. Bu durumda modele gönderilen metin B00 ile aynı olduğundan, ilgili yanıt çiftleri deney sırasında aynı isteme verilen yanıtların ne sıklıkla değiştiğini ölçmek için de kullanılmıştır.

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| 3-P1 | 3.1 | – |
| 3.1-P1 | 100, 3.1, 42, 400 | – |
| 3.1-P3 | 152, 2026, 12 | – |
| 3.2-P1 | 4.5, 2.5, 1 | – |
| 3.2-P2 | 400, 217, 1, 35, 3.7, 35, 6 | – |
| 3.2-P3 | 0, 2048–8192, 4.3 | – |
| 3.4-P1 | 1, 1 | – |

## 4. Benim metnim

### 3. MATERYAL VE YÖNTEM

**[3-P1]** Deneylerde gözlem birimi, bir modelin belirli bir deney koşulunda tek bir soruya verdiği yanıt olarak tanımlanmıştır. İstemin hazırlanmasından yanıtın değerlendirilmesine kadar izlenen adımlar Şekil 3.1’de gösterilmiştir.


### 3.1 Veri Setleri

**[3.1-P1]** Ana soru havuzu, dört veri setinin her birinden 100’er soru seçilerek oluşturulmuştur (Çizelge 3.1). Seçimin tekrarlanabilmesi için rastgele sayı üretecinin başlangıç değeri 42 olarak belirlenmiştir. Havuzdaki 400 sorunun tamamı çoktan seçmelidir. Temel istemde modelden seçtiği şıkkın harfini belirtmesi istenmiştir.


**[3.1-P2]** MORABLES veri setindeki çeldiriciler, dersin nasıl türetildiğine göre sınıflandırılmıştır. Bu sınıflar hikâyenin bir alt olayından çıkarılan dersi (partial_story), hikâyedeki sıfatlara dayanan dersi (based_on_adjectives), ilgisiz sıfatlar eklenmiş dersi (injected_adjectives) ve benzer karakterlerin yer aldığı başka bir fablın dersini (similar_characters) kapsamaktadır. Hata çözümlemesinde modellerin yöneldiği çeldirici türleri bu sınıflar üzerinden belirlenmiştir.


**[3.1-P3]** Bağımsız doğrulama aşamasında (Faz G3) ana havuzun dışında kalan 152 soru kullanılmıştır. Sorular aynı kaynak dosyalardan, ana havuz için uygulanan dönüştürme işlemiyle elde edilmiştir. Ana havuzdaki sorularla kaynak kimliği, sorgu anlatısı, doğru seçenek ya da örtük ders bakımından örtüşen sorular dışlanmıştır. Seçimde başlangıç değeri 2026 olarak belirlenmiş, yöntem çıktıları, soru zorluğu ve model yanıtları dikkate alınmamıştır. Görev dosyası depoda bulunmadığı için BIG-bench G3’e alınmamıştır. AnaloBench’te ise dışlama ölçütleri uygulandıktan sonra 12 uygun soru kalmıştır.


### 3.2 Modeller ve Erişim

**[3.2-P1]** Ana veri altı BDM’den elde edilmiştir. Kullanılan modeller Claude Opus 4.5, Gemini 2.5 Pro, GPT-5.2, Grok-4.7 (BIG-bench’in ilk koşusunda Grok-3), DeepSeek-R1 ve Llama-4-Scout’tur. Faz D’de altı modelin tamamı, bağlaç deneylerinde beş model, sonraki aşamalarda ise GPT-5.2, Llama-4-Scout ve DeepSeek-R1 kullanılmıştır. Yöntemlerin ilk elemesi (Faz 1) iki pilot modelle gerçekleştirilmiştir.


**[3.2-P2]**

Özgün istemle ana havuzdaki 400 sorunun 217’si altı model tarafından bütün koşularda doğru yanıtlanmıştır. Bu sorularda doğruluk artışı gözlenemeyeceğinden, Faz 1’in ardından bağlaç tabanlı ve hedefli yöntemler öncelikle modellerin en çok zorlandığı 35 soruda sınanmıştır (Bölüm 3.7). Araştırma kaynaklarının sınırlı olması nedeniyle Faz E’den sonraki aşamalar üç modelle yürütülmüştür. Bu modellerden Llama-4-Scout ve DeepSeek-R1, özgün istemle genel doğruluğu en düşük iki modeldir. GPT-5.2 ise düşünce zinciri denemesinde en çok doğru yanıt veren iki modelden biridir (35 soruda 6). Böylece yöntemlerin etkisi, hem genel doğruluğu düşük modellerde hem de düşünce zinciriyle görece yüksek sonuç veren bir modelde incelenebilmiştir. Üç modelle yapılan deneylerde anlamlı bir doğruluk artışı saptanmamış ve deneyler altı modele genişletilmemiştir.

**[3.2-P3]** Tüm modellere Vercel AI Gateway üzerinden erişilmiştir. Her istekte sistem istemi kullanılmadan tek bir kullanıcı iletisi gönderilmiştir. İsteklerde sıcaklık değeri 0 olarak belirtilmiş, çıktı sınırı modele göre 2048–8192 belirteç arasında ayarlanmıştır. Bu ayarlarda da aynı istem tekrarlandığında yanıtların değişebildiği gözlenmiştir. Bu değişim gürültü tabanı olarak ayrıca ölçülmüştür (Bölüm 4.3).


### 3.3 Deney Altyapısı

**[3.3-P1]** Sorular, istemler, yanıtlar ve belirteç kullanımları PostgreSQL veri tabanında saklanmıştır. Ana veriyi içeren questions ve model_responses tabloları salt okunur tutulmuş, deney kayıtları yalnızca lab_\* tablolarına yazılmıştır. Örneklem manifestlerinin değiştirilmesi veri tabanı tetikleyicileriyle engellenmiştir. Her istek için istem özeti, üretim ayarları, yöntem sürümü ve tekrar numarasından bir anahtar türetilmiştir. Bu anahtar aracılığıyla önbellekten alınan yanıtlar ile yeni çağrılardan elde edilen yanıtlar ayırt edilmiştir. Sonuçlar salt okunur bir panelden izlenmiştir.


### 3.4 İstem Şablonu

**[3.4-P1]** Deney koşullarının tümünde istemler aynı şablondan (v2.0) üretilmiş ve anlatı metni değiştirilmeden korunmuştur. Temel istemde (B00) veri setine ait görev talimatına, anlatıya, seçeneklere ve “Answer: \<harf>” biçimindeki yanıt talimatına yer verilmiştir. İstem değişikliğinin etkisini DDİ çıktısının etkisinden ayırabilmek için C01 koşulunda B00’a yalnızca bir rehber cümle eklenmiştir. Dxx yöntemlerinde seçeneklerin ardından “otomatik olarak çıkarılmıştır, hata içerebilir” uyarısıyla başlayan ayrı bir bilgi bloğu sunulmuştur. Faz 1’de bu blokla birlikte bir rehber cümle kullanılmış, -ng varyantlarında ise bu cümle çıkarılmıştır. Faz G’de “adım adım düşün” gibi yönlendirici ifadelerin istemde yer alması testlerle engellenmiştir. B00 ve D22 için örnek istemler EK 1’de sunulmuştur.


**[3.4-P2]** Aranan yapının anlatıda bulunamadığı durumlarda bilgi bloğu boş bırakılmıştır. Bu durumda modele gönderilen metin B00 ile aynı olduğundan, ilgili yanıt çiftleri deney sırasında aynı isteme verilen yanıtların ne sıklıkla değiştiğini ölçmek için de kullanılmıştır.
