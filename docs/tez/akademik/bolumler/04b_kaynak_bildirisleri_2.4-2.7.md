# 2. Kaynak Bildirişleri (2.4–2.7)

11 paragraf, 861 kelime. Kaynak: `Tez_Akademik.docx`

## 1. ChatGPT istemi

```text
Sen Türkçe akademik yazım konusunda deneyimli bir tez editörüsün. Aşağıda bir yüksek lisans tezinin "2. Kaynak Bildirişleri (2.4–2.7)" bölümü var.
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
- Literatürden araştırma boşluğuna geçişin mantığını denetle.
- 2.7'deki "rastlanmamıştır" ifadesi incelenen literatürle sınırlıdır; bunu genelleme.
- Yeni kaynak önerme.
```

## 2. Mevcut metin

### 2.4 Kullanılan Veri Setleri

**[2.4-P1]** Bu çalışmada kullanılan veri setleri, anlatıdaki ortak anlamı farklı görevlerle ölçmektedir. BIG-bench’in abstract_narrative_understanding görevinde kısa bir anlatıya en uygun atasözünün beş seçenek arasından seçilmesi istenir (Srivastava vd., 2023). ARN (Analogical Reasoning on Narratives) görevinde ise iki aday anlatıdan hangisinin verilen anlatıyla analoji oluşturduğunun belirlenmesi beklenir. Yaklaşık 1100 anlatı üçlüsünden oluşan veri setinde aynı alandaki analojiler yakın, farklı alanlardaki analojiler uzak olarak sınıflandırılmıştır. Modellerin yakın analojileri büyük ölçüde tanıdığı, uzak analojilerde ise en büyük modellerin bile zorlandığı bildirilmiştir (Sourati vd., 2024).

**[2.4-P2]** AnaloBench, anlatı uzunluğunun analojiyi belirleme başarısıyla ilişkisini incelemek üzere insanlar tarafından yazılmış 340 analojiden oluşturulmuştur. Kısa hikâyelerde model ölçeği büyüdükçe başarının arttığı, uzun hikâyelerde ise insanlarla en başarılı model arasındaki farkın belirgin biçimde açıldığı bildirilmiştir (Ye vd., 2024). MORABLES veri setinde ise çoğu Batı edebiyatından alınmış 709 fabl ve kısa hikâye yer almaktadır. Her anlatı için doğru dersin yanı sıra yalnızca bir alt olaydan ya da anlatıdaki sıfatlardan türetilen dersler gibi denetimli çeldiriciler sunulmuştur. Yazarlar, büyük modellerin yüksek başarısının bazı durumlarda ahlaki çıkarımdan çok olaylarla temaların eşleştirilmesine dayanabileceğini ileri sürmüştür (Marcuzzo vd., 2025).

### 2.5 DDİ Çıktılarıyla Girdi Zenginleştirme

**[2.5-P1]** Bir anlatıdan isteme eklenecek bilgilerin çıkarılmasında klasik DDİ işlemlerinden yararlanılabilir. Bu işlemler arasında sözcükleme, sözcük türü etiketleme, adlandırılmış varlık tanıma ve bağımlılık çözümlemesi yer alır (Toutanova vd., 2003; Manning vd., 2014). Bu tezde söz konusu işlemler spaCy (Honnibal vd., 2020) ve Natural Language Toolkit (NLTK) (Bird vd., 2009) kullanılarak yerel ortamda gerçekleştirilmiştir. Sözcüklerin üst kavramlarına ve anlam ilişkilerine WordNet sözlüksel veri tabanından erişilebilir (Miller, 1995). Bir sözcüğün bağlama uygun anlamı ise sözlük tanımlarındaki örtüşmeyi temel alan Lesk algoritmasıyla belirlenebilir (Lesk, 1986).

**[2.5-P2]** Anlatıdaki ilişkiler hem cümle hem de söylem düzeyinde incelenebilir. Anlamsal rol etiketleme (SRL), bir eylemi kimin, kime yönelik ve hangi amaçla gerçekleştirdiğini belirlemeye yöneliktir (Gildea ve Jurafsky, 2002). Söylem düzeyinde Penn Discourse TreeBank (PDTB), bağlaçların iki metin parçası arasında kurduğu karşıtlık, neden ve zaman ilişkilerini tanımlar (Prasad vd., 2008). Bu tezdeki kural tabanlı rol ve söylem ilişkisi yöntemleri bu yaklaşımlardan yararlanılarak kurallarla uygulanmıştır. Bu nedenle kapsamları, eğitilmiş bir SRL ya da PDTB ayrıştırıcısının işlevleriyle sınırlı ölçüde örtüşmektedir.

**[2.5-P3]** Dilsel yapının isteme doğrudan eklenmesine ilişkin bulgular görevlere göre değişmektedir. Jin vd. (2024), soyut anlam gösterimini (AMR) düşünce zinciri istemine eklemenin beş DDİ görevinde başarıyı artırmaktan çok düşürdüğünü bildirmiştir. An vd. (2025), anlamsal çözümleme sonuçlarının isteme doğrudan eklenmesinin BDM başarısını azalttığını, buna karşılık modeli anlamsal bilgiyi kullanmaya yönelten ipuçlarının başarıyı artırdığını göstermiştir. Raut vd. (2025), AMR eklenmesinin kısa bağlamlı görevlerde çoğunlukla başarıyı düşürdüğünü, uzun bağlamlı görevlerde ise artırabildiğini bildirmiştir. Li ve Peng (2026) ise diller arası bir açımlama tanıma görevinde bağımlılık yapısının modele aktarılmasının yararlı olabildiğini belirtmiştir. İsteme eklenen bilginin görevle ilgisiz olması da başarıyı belirgin biçimde düşürebilir (Shi vd., 2023).

**[2.5-P4]** Anlatılar arası analojide, insan etiketli 24 bin hikâye çiftinden oluşan StoryAnalogy veri setiyle yapılan değerlendirmede BDM’lerin analojiyi belirlemekte zorlandığı görülmüştür (Jiayang vd., 2023). Khojasteh vd. (2026), anlatıları BDM’lerle birimlere ayırıp soyutlayan ve bu birimleri yapı eşlemeyle karşılaştıran bir yaklaşım önermiş, soyutlamaların başarıyı artırdığını bildirmiştir. Bu tezde ise soyutlama üretken model kullanılmadan, kurallarla yapılmıştır.

**[2.5-P5]** İstem aracılığıyla modele ek bilgi sunulması, model ağırlıklarının değiştirilmesini gerektirmez. Anlamsal benzerliğe dayalı yaklaşımlarda ilgili bilgi, cümle gömmeleri (Reimers ve Gurevych, 2019) ve yaklaşık en yakın komşu aramasıyla seçilebilir (Malkov ve Yashunin, 2020; Johnson vd., 2021). Seçilen bilgilerin çeşitliliğini korumak için ilgililik ile yenilik arasında denge kurulabilir (Carbonell ve Goldstein, 1998). Bu tezde vektör veri tabanı ve bilgi getirme kapsam dışında tutulmuştur. İsteme yalnızca anlatının kendisinden kurallarla çıkarılan yapı eklenmiştir. Böylece ek bilginin kaynağı denetlenmiş ve doğru yanıtın dışarıdan isteme aktarılması önlenmiştir.

### 2.6 BDM Değerlendirmesinin Güvenilirliği

**[2.6-P1]** İstemde yapılan değişikliğin etkisini belirleyebilmek için kullanılan veri setinin başarı düzeyleri arasındaki farkları ayırt edebilmesi gerekir. Yaygın veri setlerinin zamanla doygunluğa ulaştığı ve yüksek başarı gösteren modelleri birbirinden ayırmakta yetersiz kaldığı bildirilmiştir (Akhtar vd., 2026). Madde tepki kuramına dayalı incelemelerde de veri setlerinin ölçme niteliğine ilişkin sorunlar saptanmıştır (Zhou vd., 2026).

**[2.6-P2]** Aynı soru ve model çiftinin iki istem koşulunda değerlendirilmesiyle eşleştirilmiş gözlemler elde edilir. Doğru ve yanlış biçiminde sınıflandırılan bu tür yanıtlar McNemar testiyle karşılaştırılabilir (McNemar, 1947). Belirli bir dağılım varsaymadan güven aralığı hesaplamak için yeniden örnekleme (bootstrap) yöntemi kullanılabilir (Efron, 1979). Çoklu karşılaştırmalarda birinci tür hata olasılığı Holm düzeltmesiyle denetlenebilir (Holm, 1979). Bu çalışmada olduğu gibi birden çok modelin değerlendirici olarak ele alındığı durumlarda, değerlendiriciler arasındaki uyum Fleiss kappa katsayısıyla ölçülebilir (Fleiss, 1971).

**[2.6-P3]** Örneklem küçük ve karşılaştırma sayısı fazla olduğunda, istatistiksel olarak anlamlı bulunan sonuçların yanlış pozitif olma ya da etki büyüklüğünü olduğundan yüksek gösterme riski vardır (Ioannidis, 2005; Button vd., 2013). İlk ölçümde uç değerler gösterdiği için seçilen grupların sonraki ölçümde ortalamaya yaklaşması da müdahalenin etkisi olarak yorumlanabilir. Bu olgu ortalamaya dönüş olarak adlandırılır (Barnett vd., 2005). Keşifsel bulgularla doğrulayıcı bulguları ayırabilmek için hipotezlerin ve analiz planının veriler toplanmadan önce kaydedilmesi, diğer bir ifadeyle ön kayıt yapılması önerilmektedir (Nosek vd., 2018).

### 2.7 Araştırma Boşluğu

**[2.7-P1]** Zenginleştirilmiş bir istemle gözlenen doğruluk artışının ne ölçüde ek bilgiden kaynaklandığını belirlemek için iki değişim kaynağının incelenmesi gerekir. Bunlardan ilki aynı istem tekrarlandığında yanıtlarda görülen değişim, ikincisi ise yalnızca istemin biçimi değiştirildiğinde ortaya çıkan farktır. Bölüm 2.5’te değinilen çalışmalarda dilsel yapının isteme eklenmesi farklı görevlerde incelenmiş, anlatılar arası analojide ise yapı bilgisi BDM’lerle çıkarılmıştır. Ulaşılabilen kaynaklar arasında, kural tabanlı DDİ çıktılarının soyut anlatı anlama üzerindeki etkisini bu iki denetimle birlikte değerlendiren ve öne çıkan yöntemi önceden kaydedilmiş hipotezlerle yeni sorularda sınayan bir çalışmaya rastlanmamıştır. Bu değerlendirme sistematik bir literatür taramasına dayanmamaktadır.

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| 2.4-P1 | 1100 | (Srivastava vd., 2023); (Sourati vd., 2024) |
| 2.4-P2 | 340, 709 | (Ye vd., 2024); (Marcuzzo vd., 2025) |
| 2.5-P1 | – | (Toutanova vd., 2003; Manning vd., 2014); (Honnibal vd., 2020); (Bird vd., 2009); (Miller, 1995); (Lesk, 1986) |
| 2.5-P2 | – | (Gildea ve Jurafsky, 2002); (Prasad vd., 2008) |
| 2.5-P3 | – | Jin vd. (2024); An vd. (2025); Raut vd. (2025); Li ve Peng (2026); (Shi vd., 2023) |
| 2.5-P4 | 24 | (Jiayang vd., 2023); Khojasteh vd. (2026) |
| 2.5-P5 | – | (Reimers ve Gurevych, 2019); (Malkov ve Yashunin, 2020; Johnson vd., 2021); (Carbonell ve Goldstein, 1998) |
| 2.6-P1 | – | (Akhtar vd., 2026); (Zhou vd., 2026) |
| 2.6-P2 | – | (McNemar, 1947); (Efron, 1979); (Holm, 1979); (Fleiss, 1971) |
| 2.6-P3 | – | (Ioannidis, 2005; Button vd., 2013); (Barnett vd., 2005); (Nosek vd., 2018) |
| 2.7-P1 | 2.5 | – |

## 4. Benim metnim

### 2.4 Kullanılan Veri Setleri

**[2.4-P1]** Bu çalışmada kullanılan veri setleri, anlatıdaki ortak anlamı farklı görevlerle ölçmektedir. BIG-bench’in abstract_narrative_understanding görevinde kısa bir anlatıya en uygun atasözünün beş seçenek arasından seçilmesi istenir (Srivastava vd., 2023). ARN (Analogical Reasoning on Narratives) görevinde ise iki aday anlatıdan hangisinin verilen anlatıyla analoji oluşturduğunun belirlenmesi beklenir. Yaklaşık 1100 anlatı üçlüsünden oluşan veri setinde aynı alandaki analojiler yakın, farklı alanlardaki analojiler uzak olarak sınıflandırılmıştır. Modellerin yakın analojileri büyük ölçüde tanıdığı, uzak analojilerde ise en büyük modellerin bile zorlandığı bildirilmiştir (Sourati vd., 2024).


**[2.4-P2]** AnaloBench, anlatı uzunluğunun analojiyi belirleme başarısıyla ilişkisini incelemek üzere insanlar tarafından yazılmış 340 analojiden oluşturulmuştur. Kısa hikâyelerde model ölçeği büyüdükçe başarının arttığı, uzun hikâyelerde ise insanlarla en başarılı model arasındaki farkın belirgin biçimde açıldığı bildirilmiştir (Ye vd., 2024). MORABLES veri setinde ise çoğu Batı edebiyatından alınmış 709 fabl ve kısa hikâye yer almaktadır. Her anlatı için doğru dersin yanı sıra yalnızca bir alt olaydan ya da anlatıdaki sıfatlardan türetilen dersler gibi denetimli çeldiriciler sunulmuştur. Yazarlar, büyük modellerin yüksek başarısının bazı durumlarda ahlaki çıkarımdan çok olaylarla temaların eşleştirilmesine dayanabileceğini ileri sürmüştür (Marcuzzo vd., 2025).


### 2.5 DDİ Çıktılarıyla Girdi Zenginleştirme

**[2.5-P1]** Bir anlatıdan isteme eklenecek bilgilerin çıkarılmasında klasik DDİ işlemlerinden yararlanılabilir. Bu işlemler arasında sözcükleme, sözcük türü etiketleme, adlandırılmış varlık tanıma ve bağımlılık çözümlemesi yer alır (Toutanova vd., 2003; Manning vd., 2014). Bu tezde söz konusu işlemler spaCy (Honnibal vd., 2020) ve Natural Language Toolkit (NLTK) (Bird vd., 2009) kullanılarak yerel ortamda gerçekleştirilmiştir. Sözcüklerin üst kavramlarına ve anlam ilişkilerine WordNet sözlüksel veri tabanından erişilebilir (Miller, 1995). Bir sözcüğün bağlama uygun anlamı ise sözlük tanımlarındaki örtüşmeyi temel alan Lesk algoritmasıyla belirlenebilir (Lesk, 1986).


**[2.5-P2]** Anlatıdaki ilişkiler hem cümle hem de söylem düzeyinde incelenebilir. Anlamsal rol etiketleme (SRL), bir eylemi kimin, kime yönelik ve hangi amaçla gerçekleştirdiğini belirlemeye yöneliktir (Gildea ve Jurafsky, 2002). Söylem düzeyinde Penn Discourse TreeBank (PDTB), bağlaçların iki metin parçası arasında kurduğu karşıtlık, neden ve zaman ilişkilerini tanımlar (Prasad vd., 2008). Bu tezdeki kural tabanlı rol ve söylem ilişkisi yöntemleri bu yaklaşımlardan yararlanılarak kurallarla uygulanmıştır. Bu nedenle kapsamları, eğitilmiş bir SRL ya da PDTB ayrıştırıcısının işlevleriyle sınırlı ölçüde örtüşmektedir.


**[2.5-P3]** Dilsel yapının isteme doğrudan eklenmesine ilişkin bulgular görevlere göre değişmektedir. Jin vd. (2024), soyut anlam gösterimini (AMR) düşünce zinciri istemine eklemenin beş DDİ görevinde başarıyı artırmaktan çok düşürdüğünü bildirmiştir. An vd. (2025), anlamsal çözümleme sonuçlarının isteme doğrudan eklenmesinin BDM başarısını azalttığını, buna karşılık modeli anlamsal bilgiyi kullanmaya yönelten ipuçlarının başarıyı artırdığını göstermiştir. Raut vd. (2025), AMR eklenmesinin kısa bağlamlı görevlerde çoğunlukla başarıyı düşürdüğünü, uzun bağlamlı görevlerde ise artırabildiğini bildirmiştir. Li ve Peng (2026) ise diller arası bir açımlama tanıma görevinde bağımlılık yapısının modele aktarılmasının yararlı olabildiğini belirtmiştir. İsteme eklenen bilginin görevle ilgisiz olması da başarıyı belirgin biçimde düşürebilir (Shi vd., 2023).


**[2.5-P4]** Anlatılar arası analojide, insan etiketli 24 bin hikâye çiftinden oluşan StoryAnalogy veri setiyle yapılan değerlendirmede BDM’lerin analojiyi belirlemekte zorlandığı görülmüştür (Jiayang vd., 2023). Khojasteh vd. (2026), anlatıları BDM’lerle birimlere ayırıp soyutlayan ve bu birimleri yapı eşlemeyle karşılaştıran bir yaklaşım önermiş, soyutlamaların başarıyı artırdığını bildirmiştir. Bu tezde ise soyutlama üretken model kullanılmadan, kurallarla yapılmıştır.


**[2.5-P5]** İstem aracılığıyla modele ek bilgi sunulması, model ağırlıklarının değiştirilmesini gerektirmez. Anlamsal benzerliğe dayalı yaklaşımlarda ilgili bilgi, cümle gömmeleri (Reimers ve Gurevych, 2019) ve yaklaşık en yakın komşu aramasıyla seçilebilir (Malkov ve Yashunin, 2020; Johnson vd., 2021). Seçilen bilgilerin çeşitliliğini korumak için ilgililik ile yenilik arasında denge kurulabilir (Carbonell ve Goldstein, 1998). Bu tezde vektör veri tabanı ve bilgi getirme kapsam dışında tutulmuştur. İsteme yalnızca anlatının kendisinden kurallarla çıkarılan yapı eklenmiştir. Böylece ek bilginin kaynağı denetlenmiş ve doğru yanıtın dışarıdan isteme aktarılması önlenmiştir.


### 2.6 BDM Değerlendirmesinin Güvenilirliği

**[2.6-P1]** İstemde yapılan değişikliğin etkisini belirleyebilmek için kullanılan veri setinin başarı düzeyleri arasındaki farkları ayırt edebilmesi gerekir. Yaygın veri setlerinin zamanla doygunluğa ulaştığı ve yüksek başarı gösteren modelleri birbirinden ayırmakta yetersiz kaldığı bildirilmiştir (Akhtar vd., 2026). Madde tepki kuramına dayalı incelemelerde de veri setlerinin ölçme niteliğine ilişkin sorunlar saptanmıştır (Zhou vd., 2026).


**[2.6-P2]** Aynı soru ve model çiftinin iki istem koşulunda değerlendirilmesiyle eşleştirilmiş gözlemler elde edilir. Doğru ve yanlış biçiminde sınıflandırılan bu tür yanıtlar McNemar testiyle karşılaştırılabilir (McNemar, 1947). Belirli bir dağılım varsaymadan güven aralığı hesaplamak için yeniden örnekleme (bootstrap) yöntemi kullanılabilir (Efron, 1979). Çoklu karşılaştırmalarda birinci tür hata olasılığı Holm düzeltmesiyle denetlenebilir (Holm, 1979). Bu çalışmada olduğu gibi birden çok modelin değerlendirici olarak ele alındığı durumlarda, değerlendiriciler arasındaki uyum Fleiss kappa katsayısıyla ölçülebilir (Fleiss, 1971).


**[2.6-P3]** Örneklem küçük ve karşılaştırma sayısı fazla olduğunda, istatistiksel olarak anlamlı bulunan sonuçların yanlış pozitif olma ya da etki büyüklüğünü olduğundan yüksek gösterme riski vardır (Ioannidis, 2005; Button vd., 2013). İlk ölçümde uç değerler gösterdiği için seçilen grupların sonraki ölçümde ortalamaya yaklaşması da müdahalenin etkisi olarak yorumlanabilir. Bu olgu ortalamaya dönüş olarak adlandırılır (Barnett vd., 2005). Keşifsel bulgularla doğrulayıcı bulguları ayırabilmek için hipotezlerin ve analiz planının veriler toplanmadan önce kaydedilmesi, diğer bir ifadeyle ön kayıt yapılması önerilmektedir (Nosek vd., 2018).


### 2.7 Araştırma Boşluğu

**[2.7-P1]** Zenginleştirilmiş bir istemle gözlenen doğruluk artışının ne ölçüde ek bilgiden kaynaklandığını belirlemek için iki değişim kaynağının incelenmesi gerekir. Bunlardan ilki aynı istem tekrarlandığında yanıtlarda görülen değişim, ikincisi ise yalnızca istemin biçimi değiştirildiğinde ortaya çıkan farktır. Bölüm 2.5’te değinilen çalışmalarda dilsel yapının isteme eklenmesi farklı görevlerde incelenmiş, anlatılar arası analojide ise yapı bilgisi BDM’lerle çıkarılmıştır. Ulaşılabilen kaynaklar arasında, kural tabanlı DDİ çıktılarının soyut anlatı anlama üzerindeki etkisini bu iki denetimle birlikte değerlendiren ve öne çıkan yöntemi önceden kaydedilmiş hipotezlerle yeni sorularda sınayan bir çalışmaya rastlanmamıştır. Bu değerlendirme sistematik bir literatür taramasına dayanmamaktadır.
