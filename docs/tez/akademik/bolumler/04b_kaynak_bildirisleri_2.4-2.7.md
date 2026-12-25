# 2. Kaynak Bildirişleri (2.4–2.7)

9 paragraf, 627 kelime. Kaynak: `Tez_Taslak_v2.docx`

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
- Yöntem kodları (B00, C01, D04–D27, X01, CDPE) ve faz adları aynen kalır.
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

**[2.4-P1]** BIG-bench'in abstract_narrative_understanding görevi, kısa bir anlatıya en iyi uyan atasözünün beş seçenek arasından seçilmesini ister (Srivastava vd., 2023). ARN (Analogical Reasoning on Narratives), bir sorgu anlatısının iki aday anlatıdan hangisiyle analojik olduğunun belirlenmesini isteyen ikili bir görevdir. Veri seti yaklaşık 1100 üçlüden oluşur ve yakın (aynı alan) ile uzak (farklı alan) analojileri ayırır. Yazarlar, modellerin yakın analojileri büyük ölçüde tanıdığını, ancak uzak analojilerde en büyük modellerin bile zorlandığını bildirmiştir (Sourati vd., 2024).

**[2.4-P2]** AnaloBench, insanlar tarafından yazılmış 340 analojiden oluşan ve hikâye uzunluğu arttıkça analoji bulmanın nasıl değiştiğini ölçen bir veri setidir. Yazarlar, ölçek artışının kısa hikâyelerde yararlı olduğunu, uzun hikâyelerde ise insan ile en iyi model arasındaki farkın belirgin biçimde büyüdüğünü göstermiştir (Ye vd., 2024). MORABLES, çoğunluğu Batı edebiyatından 709 fabl ve kısa hikâyeden oluşur; her hikâyenin doğru dersi, hikâyenin bir alt olayından çıkan ders ya da sıfatlara dayalı ders gibi denetimli çeldiricilerle birlikte verilir. Yazarlar, büyük modellerin başarılı olduğunu ancak gerçek ahlaki çıkarım yerine hikâye olaylarıyla tema eşleştirmesine dayanabildiğini ileri sürmüştür (Marcuzzo vd., 2025).

### 2.5 DDİ Çıktılarıyla Girdi Zenginleştirme

**[2.5-P1]** Klasik DDİ işlem hatları sözcükleme, sözcük türü etiketleme, adlandırılmış varlık tanıma ve bağımlılık çözümlemesini bir arada sunar (Toutanova vd., 2003; Manning vd., 2014). Bu tezde aynı işlevler spaCy (Honnibal vd., 2020) ve NLTK (Bird vd., 2009) ile yerel olarak uygulanmıştır. Sözcüklerin üst kavramları ve anlam ilişkileri WordNet sözlüksel veritabanından (Miller, 1995), bağlama uygun anlam ise sözlük tanımlarının örtüşmesine dayanan Lesk algoritmasıyla (Lesk, 1986) elde edilebilir.

**[2.5-P2]** Anlamsal rol etiketleme, bir yüklemin kim tarafından, kime, ne amaçla gerçekleştirildiğini belirler (Gildea ve Jurafsky, 2002). Söylem düzeyinde ise Penn Discourse TreeBank, bağlaçlarla kurulan karşıtlık, neden ve zaman ilişkilerini iki argüman arasında tanımlar (Prasad vd., 2008). Tezdeki rol (D07-rb) ve söylem (D08) yöntemleri bu çerçevelerden esinlenmiş, ancak öğrenilmiş modeller yerine kurallarla uygulanmıştır; bu nedenle gerçek bir SRL ya da PDTB ayrıştırıcısı olarak değerlendirilmemelidir.

**[2.5-P3]** Dış bilginin modele istem düzeyinde verilmesi, model ağırlıklarını değiştirmeden uygulanabildiği için çekici bir seçenektir. Anlamsal benzerliğe dayalı yaklaşımlar ise cümle gömmeleri (Reimers ve Gurevych, 2019) ve yaklaşık en yakın komşu aramasıyla (Malkov ve Yashunin, 2020; Johnson vd., 2021) ilgili bilgiyi seçer; seçilen bilginin hem ilgili hem çeşitli olması için ilgililik ile yenilik dengelenebilir (Carbonell ve Goldstein, 1998). Bu tezde vektör veritabanı ve bilgi getirme kapsam dışında tutulmuş, yalnız anlatının kendisinden kural tabanlı olarak çıkarılan yapı kullanılmıştır. Bu tercih, eklenen bilginin kaynağını denetlenebilir kılmakta ve doğru yanıtın dışarıdan sızmasını engellemektedir.

### 2.6 BDM Değerlendirmesinin Güvenilirliği

**[2.6-P1]** Bir istem müdahalesinin etkisi, ölçme aracının ayırt ediciliğine de bağlıdır. Yaygın veri setlerinin zamanla doygunluğa ulaştığı ve üst sıradaki modelleri ayıramaz hâle geldiği gösterilmiştir (Akhtar vd., 2026); madde tepki kuramına dayalı çözümlemeler de veri setlerinin ölçme niteliğinde sorunlar bulunduğunu ortaya koymuştur (Zhou vd., 2026).

**[2.6-P2]** Aynı soru ve model çiftlerinde iki koşulun karşılaştırılması eşleştirilmiş veri üretir. Eşleştirilmiş ikili sonuçlar için McNemar testi (McNemar, 1947), dağılım varsayımı gerektirmeyen güven aralıkları için bootstrap (Efron, 1979), çok sayıda karşılaştırmada birinci tür hatayı denetlemek için Holm düzeltmesi (Holm, 1979) kullanılmaktadır. Birden çok değerlendiricinin (bu çalışmada modellerin) uyuşması Fleiss kappa ile ölçülebilir (Fleiss, 1971).

**[2.6-P3]** Küçük örneklemli ve çok sayıda karşılaştırma içeren çalışmalarda yayımlanan etkilerin abartılı çıkması beklenir: istatistiksel gücü düşük çalışmalarda anlamlı bulunan etkilerin önemli bir kısmı yanlış pozitif ya da şişirilmiş tahmindir (Ioannidis, 2005; Button vd., 2013). Uç değerlere göre seçilen gruplarda ikinci ölçümün ortalamaya yaklaşması (ortalamaya dönüş) da bir müdahale etkisi gibi görünebilir (Barnett vd., 2005). Hipotezlerin ve analiz planının veriden önce kayıt altına alınması (ön kayıt), keşifsel bulguların doğrulayıcı bulgulardan ayrılması için önerilmektedir (Nosek vd., 2018).

### 2.7 Araştırma Boşluğu

**[2.7-P1]** Bir model, ek bilgi içeren istemle daha fazla soruyu doğru yanıtladığında bu farkın ne kadarı eklenen bilgiye bağlanabilir? Bu soruyu yanıtlamak için modelin aynı isteme verdiği yanıtların ne ölçüde değiştiğini ve yalnızca istem biçimi değiştiğinde ne olduğunu da bilmek gerekir. İncelenen literatürde, kural tabanlı DDİ çıktılarının soyut anlatı anlama üzerindeki etkisini bu iki denetimle birlikte ele alan ve öne çıkan yöntemi önceden kaydedilmiş hipotezlerle bağımsız bir soru kümesinde sınayan bir çalışmaya rastlanmamıştır.

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| 2.4-P1 | 1100 | (Srivastava vd., 2023); (Sourati vd., 2024) |
| 2.4-P2 | 340, 709 | (Ye vd., 2024); (Marcuzzo vd., 2025) |
| 2.5-P1 | – | (Toutanova vd., 2003; Manning vd., 2014); (Honnibal vd., 2020); (Bird vd., 2009); (Miller, 1995); (Lesk, 1986) |
| 2.5-P2 | – | (Gildea ve Jurafsky, 2002); (Prasad vd., 2008) |
| 2.5-P3 | – | (Reimers ve Gurevych, 2019); (Malkov ve Yashunin, 2020; Johnson vd., 2021); (Carbonell ve Goldstein, 1998) |
| 2.6-P1 | – | (Akhtar vd., 2026); (Zhou vd., 2026) |
| 2.6-P2 | – | (McNemar, 1947); (Efron, 1979); (Holm, 1979); (Fleiss, 1971) |
| 2.6-P3 | – | (Ioannidis, 2005; Button vd., 2013); (Barnett vd., 2005); (Nosek vd., 2018) |

## 4. Benim metnim

### 2.4 Kullanılan Veri Setleri

**[2.4-P1]** Bu çalışmada kullanılan veri setleri, anlatıdaki ortak anlamı farklı görevlerle ölçmektedir. BIG-bench’in abstract_narrative_understanding görevinde kısa bir anlatıya en uygun atasözünün beş seçenek arasından seçilmesi istenir (Srivastava vd., 2023). ARN (Analogical Reasoning on Narratives) görevinde ise iki aday anlatıdan hangisinin verilen anlatıyla analoji oluşturduğunun belirlenmesi beklenir. Yaklaşık 1100 anlatı üçlüsünden oluşan veri setinde aynı alandaki analojiler yakın, farklı alanlardaki analojiler uzak olarak sınıflandırılmıştır. Modellerin yakın analojileri büyük ölçüde tanıdığı, uzak analojilerde ise en büyük modellerin bile zorlandığı bildirilmiştir (Sourati vd., 2024).


**[2.4-P2]** AnaloBench, anlatı uzunluğunun analojiyi belirleme başarısıyla ilişkisini incelemek üzere insanlar tarafından yazılmış 340 analojiden oluşturulmuştur. Kısa hikâyelerde model ölçeği büyüdükçe başarının arttığı, uzun hikâyelerde ise insanlarla en başarılı model arasındaki farkın belirgin biçimde açıldığı bildirilmiştir (Ye vd., 2024). MORABLES veri setinde ise çoğu Batı edebiyatından alınmış 709 fabl ve kısa hikâye yer almaktadır. Her anlatı için doğru dersin yanı sıra yalnızca bir alt olaydan ya da anlatıdaki sıfatlardan türetilen dersler gibi denetimli çeldiriciler sunulmuştur. Yazarlar, büyük modellerin yüksek başarısının bazı durumlarda ahlaki çıkarımdan çok olaylarla temaların eşleştirilmesine dayanabileceğini ileri sürmüştür (Marcuzzo vd., 2025).


### 2.5 DDİ Çıktılarıyla Girdi Zenginleştirme

**[2.5-P1]** Bir anlatıdan isteme eklenecek bilgilerin çıkarılmasında klasik DDİ işlemlerinden yararlanılabilir. Bu işlemler arasında sözcükleme, sözcük türü etiketleme, adlandırılmış varlık tanıma ve bağımlılık çözümlemesi yer alır (Toutanova vd., 2003; Manning vd., 2014). Bu tezde söz konusu işlemler spaCy (Honnibal vd., 2020) ve Natural Language Toolkit (NLTK) (Bird vd., 2009) kullanılarak yerel ortamda gerçekleştirilmiştir. Sözcüklerin üst kavramlarına ve anlam ilişkilerine WordNet sözlüksel veri tabanından erişilebilir (Miller, 1995). Bir sözcüğün bağlama uygun anlamı ise sözlük tanımlarındaki örtüşmeyi temel alan Lesk algoritmasıyla belirlenebilir (Lesk, 1986).


**[2.5-P2]** Anlatıdaki ilişkiler hem cümle hem de söylem düzeyinde incelenebilir. Anlamsal rol etiketleme (SRL), bir eylemi kimin, kime yönelik ve hangi amaçla gerçekleştirdiğini belirlemeye yöneliktir (Gildea ve Jurafsky, 2002). Söylem düzeyinde Penn Discourse TreeBank (PDTB), bağlaçların iki metin parçası arasında kurduğu karşıtlık, neden ve zaman ilişkilerini tanımlar (Prasad vd., 2008). Bu tezdeki rol (D07-rb) ve söylem (D08) yöntemleri bu yaklaşımlardan yararlanılarak kurallarla uygulanmıştır. Bu nedenle kapsamları, eğitilmiş bir SRL ya da PDTB ayrıştırıcısının işlevleriyle sınırlı ölçüde örtüşmektedir.


**[2.5-P3]** İstem aracılığıyla modele ek bilgi sunulması, model ağırlıklarının değiştirilmesini gerektirmez. Anlamsal benzerliğe dayalı yaklaşımlarda ilgili bilgi, cümle gömmeleri (Reimers ve Gurevych, 2019) ve yaklaşık en yakın komşu aramasıyla seçilebilir (Malkov ve Yashunin, 2020; Johnson vd., 2021). Seçilen bilgilerin çeşitliliğini korumak için ilgililik ile yenilik arasında denge kurulabilir (Carbonell ve Goldstein, 1998). Bu tezde vektör veri tabanı ve bilgi getirme kapsam dışında tutulmuştur. İsteme yalnızca anlatının kendisinden kurallarla çıkarılan yapı eklenmiştir. Böylece ek bilginin kaynağı denetlenmiş ve doğru yanıtın dışarıdan isteme aktarılması önlenmiştir.


### 2.6 BDM Değerlendirmesinin Güvenilirliği

**[2.6-P1]** İstemde yapılan değişikliğin etkisini belirleyebilmek için kullanılan veri setinin başarı düzeyleri arasındaki farkları ayırt edebilmesi gerekir. Yaygın veri setlerinin zamanla doygunluğa ulaştığı ve yüksek başarı gösteren modelleri birbirinden ayırmakta yetersiz kaldığı bildirilmiştir (Akhtar vd., 2026). Madde tepki kuramına dayalı incelemelerde de veri setlerinin ölçme niteliğine ilişkin sorunlar saptanmıştır (Zhou vd., 2026).


**[2.6-P2]** Aynı soru ve model çiftinin iki istem koşulunda değerlendirilmesiyle eşleştirilmiş gözlemler elde edilir. Doğru ve yanlış biçiminde sınıflandırılan bu tür yanıtlar McNemar testiyle karşılaştırılabilir (McNemar, 1947). Belirli bir dağılım varsaymadan güven aralığı hesaplamak için yeniden örnekleme (bootstrap) yöntemi kullanılabilir (Efron, 1979). Çoklu karşılaştırmalarda birinci tür hata olasılığı Holm düzeltmesiyle denetlenebilir (Holm, 1979). Bu çalışmada olduğu gibi birden çok modelin değerlendirici olarak ele alındığı durumlarda, değerlendiriciler arasındaki uyum Fleiss kappa katsayısıyla ölçülebilir (Fleiss, 1971).


**[2.6-P3]** Örneklem küçük ve karşılaştırma sayısı fazla olduğunda, istatistiksel olarak anlamlı bulunan sonuçların yanlış pozitif olma ya da etki büyüklüğünü olduğundan yüksek gösterme riski vardır (Ioannidis, 2005; Button vd., 2013). İlk ölçümde uç değerler gösterdiği için seçilen grupların sonraki ölçümde ortalamaya yaklaşması da müdahalenin etkisi olarak yorumlanabilir. Bu olgu ortalamaya dönüş olarak adlandırılır (Barnett vd., 2005). Keşifsel bulgularla doğrulayıcı bulguları ayırabilmek için hipotezlerin ve analiz planının veriler toplanmadan önce kaydedilmesi, diğer bir ifadeyle ön kayıt yapılması önerilmektedir (Nosek vd., 2018).


### 2.7 Araştırma Boşluğu

**[2.7-P1]** Zenginleştirilmiş bir istemle gözlenen doğruluk artışının ne ölçüde ek bilgiden kaynaklandığını belirlemek için iki değişim kaynağının incelenmesi gerekir. Bunlardan ilki aynı istem tekrarlandığında yanıtlarda görülen değişim, ikincisi ise yalnızca istemin biçimi değiştirildiğinde ortaya çıkan farktır. İncelenen literatürde, kural tabanlı DDİ çıktılarının soyut anlatı anlama üzerindeki etkisini bu iki denetimle birlikte değerlendiren ve öne çıkan yöntemi önceden kaydedilmiş hipotezlerle bağımsız bir soru kümesinde sınayan bir çalışmaya rastlanmamıştır.
