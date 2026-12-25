# 3. Materyal ve Yöntem (3.1–3.4)

10 paragraf, 777 kelime. Kaynak: `Tez_Akademik.docx`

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
- Yöntem ve deney adları (ör. temel istem, ilişkisel soyutlama, doğrulama deneyi) aynen kalır; eş anlamlısını kullanma.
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

**[3.1-P1]** Ana soru havuzu, dört veri setinin her birinden 100’er soru seçilerek oluşturulmuştur (Çizelge 3.1). Seçimin tekrarlanabilmesi için rastgele sayı üretecinin başlangıç değeri 42 olarak belirlenmiştir. Havuzdaki 400 sorunun tamamı çoktan seçmelidir. Temel istemde modelden seçtiği seçeneğin harfini belirtmesi istenmiştir. AnaloBench’in yaklaşık 10 cümlelik hikâyelerden oluşan alt kümesi (S10) kullanılmıştır. Bu alt kümeden seçilen sorgu hikâyelerinin ortanca uzunluğu 186 sözcüktür. Sonradan yapılan incelemede iki MORABLES sorusunda bozuk metin saptanmıştır. 200032 numaralı soruda iki fablın metni iç içe geçmiştir. Zor soru kümesinde de yer alan 200057 numaralı soruda ise çeldiricilerden biri yerine bir dosya kimliği bulunmaktadır. Karşılaştırılan koşullarda aynı metin kullanıldığından bu sorular çıkarılmamıştır.

> *Çizelge 3.1 Kullanılan veri setleri*

| Veri seti | Görev | Seçenek | Soru (ana / doğrulama) | Kaynak |
| --- | --- | --- | --- | --- |
| BIG-bench (BB) | Anlatıya uyan atasözünü seçme | 5 | 100 / — | Srivastava vd. (2023) |
| ARN | Analojik anlatıyı seçme | 2 | 100 / 50 | Sourati vd. (2024) |
| MORABLES (MOR) | Fablın dersini seçme | 5 | 100 / 90 | Marcuzzo vd. (2025) |
| AnaloBench (ANB) | Hikâyede analojik eşi seçme | 4 | 100 / 12 | Ye vd. (2024) |

**[3.1-P2]** MORABLES veri setindeki çeldiriciler, dersin nasıl türetildiğine göre sınıflandırılmıştır. Bu sınıflar hikâyenin bir alt olayından çıkarılan dersi (partial_story), hikâyedeki sıfatlara dayanan dersi (based_on_adjectives), ilgisiz sıfatlar eklenmiş dersi (injected_adjectives) ve benzer karakterlerin yer aldığı başka bir fablın dersini (similar_characters) kapsamaktadır. Hata çözümlemesinde modellerin yöneldiği çeldirici türleri bu sınıflar üzerinden belirlenmiştir.

**[3.1-P3]** Doğrulama deneyinde ana havuzun dışında kalan 152 soru kullanılmıştır. Sorular aynı kaynak dosyalardan, ana havuz için uygulanan dönüştürme işlemiyle elde edilmiştir. Ana havuzdaki sorularla kaynak kimliği, sorgu anlatısı, doğru seçenek ya da örtük ders bakımından örtüşen sorular dışlanmıştır. Bu dışlama yalnızca aynı veri seti içinde yapılmıştır. Sonradan yapılan denetimde, üç ARN sorusundaki hikâyenin ana havuzdaki BIG-bench sorularında da yer aldığı belirlenmiştir. Anlatı metni düzeyindeki örtüşmeler 17 doğrulama sorusunu, ortak çeldirici metinler de sayıldığında 66 soruyu kapsamaktadır. Bu örtüşmelerin sonuca etkisi duyarlılık analizleriyle incelenmiştir (Bölüm 4.9). Seçimde başlangıç değeri 2026 olarak belirlenmiş, yöntem çıktıları, soru zorluğu ve model yanıtları dikkate alınmamıştır. Görev dosyası depoda bulunmadığı için BIG-bench doğrulama deneyine alınmamıştır. AnaloBench’te ise dışlama ölçütleri uygulandıktan sonra 12 uygun soru kalmıştır.

### 3.2 Modeller ve Erişim

**[3.2-P1]** Ana veri altı BDM’den elde edilmiştir. Kullanılan modeller Claude Opus 4.5, Gemini 2.5 Pro, GPT-5.2, Grok-4.7 (BIG-bench’in ilk koşusunda Grok-3), DeepSeek-R1 ve Llama-4-Scout’tur. Yöntemlerin ilk elemesi iki pilot modelle (gpt-6-luna ve nemotron-3.5-lightning-free) gerçekleştirilmiştir. Teşhis deneyinde altı modelin tamamı, bağlaç deneylerinin ilk koşusunda Grok-4.7 dışındaki beş model kullanılmıştır. Bağlaç deneylerinin sonraki koşularında ve hedefli yöntemlerin deneylerinde GPT-5.2, Llama-4-Scout ve DeepSeek-R1 ile çalışılmıştır.

**[3.2-P2]** Özgün istemle ana havuzdaki 400 sorunun 217’si altı model tarafından bütün koşularda doğru yanıtlanmıştır. Bu sorularda doğruluk artışı gözlenemeyeceğinden, eleme deneyinin ardından bağlaç tabanlı ve hedefli yöntemler öncelikle modellerin en çok zorlandığı 35 soruda sınanmıştır (Bölüm 3.7). Araştırma kaynaklarının sınırlı olması nedeniyle bağlaç deneylerinin ilk koşusundan sonraki deneyler üç modelle yürütülmüştür. Bu modellerden Llama-4-Scout ve DeepSeek-R1, özgün istemle genel doğruluğu en düşük iki modeldir. GPT-5.2 ise düşünce zinciri denemesinde en çok doğru yanıt veren iki modelden biridir (35 soruda 6). Böylece yöntemlerin etkisi, hem genel doğruluğu düşük modellerde hem de düşünce zinciriyle görece yüksek sonuç veren bir modelde incelenebilmiştir. Üç modelle yapılan deneylerde anlamlı bir doğruluk artışı saptanmamış ve deneyler altı modele genişletilmemiştir.

**[3.2-P3]** Tüm modellere Vercel AI Gateway üzerinden erişilmiştir. Her istekte sistem istemi kullanılmadan tek bir kullanıcı iletisi gönderilmiştir. İsteklerde sıcaklık değeri 0 olarak belirtilmiş, çıktı sınırı modele göre 2048–8192 belirteç arasında ayarlanmıştır. Bu ayarlarda da aynı istem tekrarlandığında yanıtların değişebildiği gözlenmiştir. Bu değişim gürültü tabanı olarak ayrıca ölçülmüştür (Bölüm 4.3).

### 3.3 Deney Altyapısı

**[3.3-P1]** Sorular, istemler, yanıtlar ve belirteç kullanımları PostgreSQL veri tabanında saklanmıştır. Ana veriyi içeren questions ve model_responses tabloları salt okunur tutulmuş, deney kayıtları yalnızca lab_\* tablolarına yazılmıştır. Örneklem manifestlerinin değiştirilmesi veri tabanı tetikleyicileriyle engellenmiştir. Her istek için istem özeti, üretim ayarları, yöntem sürümü ve tekrar numarasından bir anahtar türetilmiştir. Bu anahtar aracılığıyla önbellekten alınan yanıtlar ile yeni çağrılardan elde edilen yanıtlar ayırt edilmiştir. Sonuçlar salt okunur bir panelden izlenmiştir.

### 3.4 İstem Şablonu

**[3.4-P1]** Bu tezde “özgün istem” temel ölçümde kullanılan istemi, “temel istem” ise sonraki deneylerde kullanılan ve ek bilgi içermeyen istemi ifade etmektedir. İki istemin şablonu farklıdır. Özgün istemde modelden, seçtiği seçeneğin harfiyle birlikte kısa bir gerekçe yazması istenmiştir. Temel istemde yalnızca harf istenmiştir. Temel ölçümden sonraki deneylerin tümünde istemler aynı şablondan (v2.0) üretilmiş ve anlatı metni değiştirilmeden korunmuştur. Temel istemde veri setine ait görev talimatına, anlatıya, seçeneklere ve “Answer: \<harf>” biçimindeki yanıt talimatına yer verilmiştir. İstem değişikliğinin etkisini DDİ çıktısının etkisinden ayırabilmek için rehber cümle kontrolünde temel isteme yalnızca bir rehber cümle eklenmiştir. DDİ yöntemlerinde seçeneklerin ardından “otomatik olarak çıkarılmıştır, hata içerebilir” uyarısıyla başlayan ayrı bir bilgi bloğu sunulmuştur. Eleme deneyinde bu blokla birlikte bir rehber cümle kullanılmış, “rehbersiz” olarak adlandırılan varyantlarda ve sonraki deneylerin yöntemlerinde bu cümleye yer verilmemiştir. Hedefli yöntemlerin deneylerinde “adım adım düşün” gibi yönlendirici ifadelerin istemde yer alması testlerle engellenmiştir. Temel istem ve ilişkisel soyutlama için örnek istemler Ek 1’de sunulmuştur.

**[3.4-P2]** Hedefli yöntemlerde, aranan yapının anlatıda bulunamadığı durumlarda bilgi bloğu boş bırakılmıştır. Bu durumda modele gönderilen metin temel istemle aynı olduğundan, ilgili yanıt çiftleri deney sırasında aynı isteme verilen yanıtların ne sıklıkla değiştiğini ölçmek için de kullanılmıştır.

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| 3-P1 | 3.1 | – |
| 3.1-P1 | 100, 3.1, 42, 400, 10, 186, 200032, 200057 | – |
| 3.1-P3 | 152, 17, 66, 4.9, 2026, 12 | – |
| 3.2-P1 | 4.5, 2.5 | – |
| 3.2-P2 | 400, 217, 35, 3.7, 35, 6 | – |
| 3.2-P3 | 0, 2048–8192, 4.3 | – |
| 3.4-P1 | 1 | – |

## 4. Benim metnim

### 3. MATERYAL VE YÖNTEM

**[3-P1]** Deneylerde gözlem birimi, bir modelin belirli bir deney koşulunda tek bir soruya verdiği yanıt olarak tanımlanmıştır. İstemin hazırlanmasından yanıtın değerlendirilmesine kadar izlenen adımlar Şekil 3.1’de gösterilmiştir.


### 3.1 Veri Setleri

**[3.1-P1]** Ana soru havuzu, dört veri setinin her birinden 100’er soru seçilerek oluşturulmuştur (Çizelge 3.1). Seçimin tekrarlanabilmesi için rastgele sayı üretecinin başlangıç değeri 42 olarak belirlenmiştir. Havuzdaki 400 sorunun tamamı çoktan seçmelidir. Temel istemde modelden seçtiği seçeneğin harfini belirtmesi istenmiştir. AnaloBench’in yaklaşık 10 cümlelik hikâyelerden oluşan alt kümesi (S10) kullanılmıştır. Bu alt kümeden seçilen sorgu hikâyelerinin ortanca uzunluğu 186 sözcüktür. Sonradan yapılan incelemede iki MORABLES sorusunda bozuk metin saptanmıştır. 200032 numaralı soruda iki fablın metni iç içe geçmiştir. Zor soru kümesinde de yer alan 200057 numaralı soruda ise çeldiricilerden biri yerine bir dosya kimliği bulunmaktadır. Karşılaştırılan koşullarda aynı metin kullanıldığından bu sorular çıkarılmamıştır.


**[3.1-P2]** MORABLES veri setindeki çeldiriciler, dersin nasıl türetildiğine göre sınıflandırılmıştır. Bu sınıflar hikâyenin bir alt olayından çıkarılan dersi (partial_story), hikâyedeki sıfatlara dayanan dersi (based_on_adjectives), ilgisiz sıfatlar eklenmiş dersi (injected_adjectives) ve benzer karakterlerin yer aldığı başka bir fablın dersini (similar_characters) kapsamaktadır. Hata çözümlemesinde modellerin yöneldiği çeldirici türleri bu sınıflar üzerinden belirlenmiştir.


**[3.1-P3]** Doğrulama deneyinde ana havuzun dışında kalan 152 soru kullanılmıştır. Sorular aynı kaynak dosyalardan, ana havuz için uygulanan dönüştürme işlemiyle elde edilmiştir. Ana havuzdaki sorularla kaynak kimliği, sorgu anlatısı, doğru seçenek ya da örtük ders bakımından örtüşen sorular dışlanmıştır. Bu dışlama yalnızca aynı veri seti içinde yapılmıştır. Sonradan yapılan denetimde, üç ARN sorusundaki hikâyenin ana havuzdaki BIG-bench sorularında da yer aldığı belirlenmiştir. Anlatı metni düzeyindeki örtüşmeler 17 doğrulama sorusunu, ortak çeldirici metinler de sayıldığında 66 soruyu kapsamaktadır. Bu örtüşmelerin sonuca etkisi duyarlılık analizleriyle incelenmiştir (Bölüm 4.9). Seçimde başlangıç değeri 2026 olarak belirlenmiş, yöntem çıktıları, soru zorluğu ve model yanıtları dikkate alınmamıştır. Görev dosyası depoda bulunmadığı için BIG-bench doğrulama deneyine alınmamıştır. AnaloBench’te ise dışlama ölçütleri uygulandıktan sonra 12 uygun soru kalmıştır.


### 3.2 Modeller ve Erişim

**[3.2-P1]** Ana veri altı BDM’den elde edilmiştir. Kullanılan modeller Claude Opus 4.5, Gemini 2.5 Pro, GPT-5.2, Grok-4.7 (BIG-bench’in ilk koşusunda Grok-3), DeepSeek-R1 ve Llama-4-Scout’tur. Yöntemlerin ilk elemesi iki pilot modelle (gpt-6-luna ve nemotron-3.5-lightning-free) gerçekleştirilmiştir. Teşhis deneyinde altı modelin tamamı, bağlaç deneylerinin ilk koşusunda Grok-4.7 dışındaki beş model kullanılmıştır. Bağlaç deneylerinin sonraki koşularında ve hedefli yöntemlerin deneylerinde GPT-5.2, Llama-4-Scout ve DeepSeek-R1 ile çalışılmıştır.


**[3.2-P2]** Özgün istemle ana havuzdaki 400 sorunun 217’si altı model tarafından bütün koşularda doğru yanıtlanmıştır. Bu sorularda doğruluk artışı gözlenemeyeceğinden, eleme deneyinin ardından bağlaç tabanlı ve hedefli yöntemler öncelikle modellerin en çok zorlandığı 35 soruda sınanmıştır (Bölüm 3.7). Araştırma kaynaklarının sınırlı olması nedeniyle bağlaç deneylerinin ilk koşusundan sonraki deneyler üç modelle yürütülmüştür. Bu modellerden Llama-4-Scout ve DeepSeek-R1, özgün istemle genel doğruluğu en düşük iki modeldir. GPT-5.2 ise düşünce zinciri denemesinde en çok doğru yanıt veren iki modelden biridir (35 soruda 6). Böylece yöntemlerin etkisi, hem genel doğruluğu düşük modellerde hem de düşünce zinciriyle görece yüksek sonuç veren bir modelde incelenebilmiştir. Üç modelle yapılan deneylerde anlamlı bir doğruluk artışı saptanmamış ve deneyler altı modele genişletilmemiştir.


**[3.2-P3]** Tüm modellere Vercel AI Gateway üzerinden erişilmiştir. Her istekte sistem istemi kullanılmadan tek bir kullanıcı iletisi gönderilmiştir. İsteklerde sıcaklık değeri 0 olarak belirtilmiş, çıktı sınırı modele göre 2048–8192 belirteç arasında ayarlanmıştır. Bu ayarlarda da aynı istem tekrarlandığında yanıtların değişebildiği gözlenmiştir. Bu değişim gürültü tabanı olarak ayrıca ölçülmüştür (Bölüm 4.3).


### 3.3 Deney Altyapısı

**[3.3-P1]** Sorular, istemler, yanıtlar ve belirteç kullanımları PostgreSQL veri tabanında saklanmıştır. Ana veriyi içeren questions ve model_responses tabloları salt okunur tutulmuş, deney kayıtları yalnızca lab_* tablolarına yazılmıştır. Örneklem manifestlerinin değiştirilmesi veri tabanı tetikleyicileriyle engellenmiştir. Her istek için istem özeti, üretim ayarları, yöntem sürümü ve tekrar numarasından bir anahtar türetilmiştir. Bu anahtar aracılığıyla önbellekten alınan yanıtlar ile yeni çağrılardan elde edilen yanıtlar ayırt edilmiştir. Sonuçlar salt okunur bir panelden izlenmiştir.


### 3.4 İstem Şablonu

**[3.4-P1]** Bu tezde “özgün istem” temel ölçümde kullanılan istemi, “temel istem” ise sonraki deneylerde kullanılan ve ek bilgi içermeyen istemi ifade etmektedir. İki istemin şablonu farklıdır. Özgün istemde modelden, seçtiği seçeneğin harfiyle birlikte kısa bir gerekçe yazması istenmiştir. Temel istemde yalnızca harf istenmiştir. Temel ölçümden sonraki deneylerin tümünde istemler aynı şablondan (v2.0) üretilmiş ve anlatı metni değiştirilmeden korunmuştur. Temel istemde veri setine ait görev talimatına, anlatıya, seçeneklere ve “Answer: <harf>” biçimindeki yanıt talimatına yer verilmiştir. İstem değişikliğinin etkisini DDİ çıktısının etkisinden ayırabilmek için rehber cümle kontrolünde temel isteme yalnızca bir rehber cümle eklenmiştir. DDİ yöntemlerinde seçeneklerin ardından “otomatik olarak çıkarılmıştır, hata içerebilir” uyarısıyla başlayan ayrı bir bilgi bloğu sunulmuştur. Eleme deneyinde bu blokla birlikte bir rehber cümle kullanılmış, “rehbersiz” olarak adlandırılan varyantlarda ve sonraki deneylerin yöntemlerinde bu cümleye yer verilmemiştir. Hedefli yöntemlerin deneylerinde “adım adım düşün” gibi yönlendirici ifadelerin istemde yer alması testlerle engellenmiştir. Temel istem ve ilişkisel soyutlama için örnek istemler Ek 1’de sunulmuştur.


**[3.4-P2]** Hedefli yöntemlerde, aranan yapının anlatıda bulunamadığı durumlarda bilgi bloğu boş bırakılmıştır. Bu durumda modele gönderilen metin temel istemle aynı olduğundan, ilgili yanıt çiftleri deney sırasında aynı isteme verilen yanıtların ne sıklıkla değiştiğini ölçmek için de kullanılmıştır.
