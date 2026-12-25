# 2. Kaynak Bildirişleri (2.1–2.3)

8 paragraf, 558 kelime. Kaynak: `Tez_Akademik.docx`

## 1. ChatGPT istemi

```text
Sen Türkçe akademik yazım konusunda deneyimli bir tez editörüsün. Aşağıda bir yüksek lisans tezinin "2. Kaynak Bildirişleri (2.1–2.3)" bölümü var.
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
- Kaynakların art arda sıralandığı, aralarındaki ilişkinin kurulmadığı yerleri göster.
- Bir atfın hangi iddiayı desteklediği belirsizse soru olarak yaz; atfın yerini değiştirme.
- Yeni kaynak önerme.
```

## 2. Mevcut metin

### 2. KAYNAK BİLDİRİŞLERİ

**[2-P1]** Bu bölümde dil modellerinin gelişimi ve istem tasarımı ele alınmış, ardından soyut anlatı anlama ile analojik akıl yürütme arasındaki ilişki incelenmiştir. Bu becerileri ölçmek için kullanılan veri setleri tanıtıldıktan sonra DDİ çıktılarıyla istemlerin nasıl zenginleştirilebildiği ve doğruluk farklarının hangi koşullarda güvenilir biçimde değerlendirilebildiği tartışılmıştır.

### 2.1 Dil Modellerinin Gelişimi

**[2.1-P1]** Sinirsel dil modellemenin ilk çalışmalarında sözcükler sürekli vektör uzaylarında temsil edilmiştir (Bengio vd., 2003; Collobert ve Weston, 2008). Sözcük gömme yöntemleriyle sözcükler arasındaki anlamsal yakınlık bu uzayda ifade edilmiştir (Mikolov vd., 2013; Pennington vd., 2014). Diziden diziye öğrenme ve dikkat mekanizması, sözcüklerin içinde bulundukları bağlamla birlikte modellenmesine katkı sağlamıştır (Sutskever vd., 2014; Bahdanau vd., 2015). Dönüştürücü mimarisinde dikkat mekanizması modelin temel bileşeni hâline gelmiştir (Vaswani vd., 2017). Çift yönlü ön eğitim ve metinden metne modelleme yaklaşımlarıyla dil anlama görevlerinde yüksek başarı elde edilmiştir (Devlin vd., 2019; Liu vd., 2019; Raffel vd., 2020).

**[2.1-P2]** Üretken modellerin ölçeği büyüdükçe modellerin az sayıda örnekle ya da örnek verilmeden görevleri yerine getirebildiği gözlenmiştir (Brown vd., 2020). Model büyüklüğü, eğitim verisi miktarı ve hesaplama gereksinimi arasındaki ilişkiler ölçekleme yasalarıyla açıklanmıştır (Kaplan vd., 2020; Hoffmann vd., 2022). Bununla birlikte, ölçeğin büyütülmesinin güvenilirlik, açıklanabilirlik ve önyargıyla ilgili sorunları tek başına gidermediği belirtilmiştir (Bommasani vd., 2021; Bender vd., 2021). Bu tezde incelenen altı model de büyük ölçekli üretken modeller arasında yer almaktadır.

### 2.2 Akıl Yürütme ve İstem Tasarımı

**[2.2-P1]** BIG-bench kapsamında 200’den fazla görevde yapılan değerlendirmeler, BDM başarısının görev türüne göre önemli ölçüde değiştiğini göstermiştir (Srivastava vd., 2023). Bu görevlerin zor olarak sınıflandırılan alt kümesinde düşünce zinciri istemleriyle başarı artışı gözlenmiştir (Suzgun vd., 2023). Akıl yürütme sürecini yönlendirmek için istemde ara adımlar örneklenebilmekte (Wei vd., 2022b) veya örnek verilmeden modelden adım adım düşünmesi istenebilmektedir (Kojima vd., 2022). Diğer yaklaşımlarda birden çok akıl yürütme yoluyla ulaşılan yanıtlar oylanmış (Wang vd., 2023) ya da akıl yürütme ile eylem bir arada ele alınmıştır (Yao vd., 2023). Bazı becerilerin yalnızca belirli bir model ölçeği aşıldığında ortaya çıkıp çıkmadığı da tartışılmıştır (Wei vd., 2022a).

**[2.2-P2]** İsteme bilgi eklenmesi, içeriğin yanı sıra metnin biçimini de değiştirir. Anlam korunduğunda bile ayırıcıların, büyük ve küçük harflerin ya da boşlukların kullanımı yanıt doğruluğunu etkileyebilir (Sclar vd., 2024). Bu durum, gözlenen doğruluk artışında ek bilginin payını belirlemeyi güçleştirir. Bu çalışmada söz konusu ayrımı incelemek üzere iki kontrol koşulu kullanılmıştır. Bunlardan birinde isteme yalnızca bir rehber cümle, diğerinde belirli bir hata türünü hedeflemeyen bir yapı bilgisi eklenmiştir.

### 2.3 Soyut Anlatı Anlama ve Analoji

**[2.3-P1]** Soyut anlatı anlama, bağlam içindeki ilişkileri belirlemeyi gerektiren bir akıl yürütme becerisidir. Modellerin bu tür ilişkileri ne ölçüde kurabildiğini değerlendirmek için Winograd şemaları (Levesque vd., 2012), hikâye tamamlama (Mostafazadeh vd., 2016), sağduyuya dayalı soru yanıtlama (Talmor vd., 2019), olayların devamını tahmin etme (Zellers vd., 2019) ve sosyal çıkarım (Sap vd., 2019) görevleri geliştirilmiştir. Anlatı anlama çalışmalarını inceleyen bir derlemede, karakterleri ve olay örgüsünü izlemenin DDİ modelleri açısından güçlüğünü koruduğu belirtilmiştir (Zhu vd., 2023).

**[2.3-P2]** Mecazların ve atasözlerinin yorumlanmasında soyut anlamın kavramsal ve kültürel boyutları öne çıkar. Kavramsal mecaz kuramına göre soyut kavramlar somut deneyim alanları aracılığıyla anlaşılır (Lakoff ve Johnson, 1980). DDİ alanında mecazları modellemeye yönelik yaklaşımlar sistematik olarak incelenmiştir (Shutova, 2010). Daha sonraki bir çalışmada, incelenen BDM’nin yeni mecazları yorumlamada insanlarınkine yakın bir başarı gösterdiği bildirilmiştir (Ichien vd., 2024).

**[2.3-P3]** Farklı anlatılarda ortak bir ilkenin nasıl belirlendiği, yapı eşleme kuramıyla açıklanabilir. Bu kurama göre analoji, iki durumdaki nesneler arasındaki ilişkilerin birbiriyle eşlenmesine dayanır (Gentner, 1983). Örneğin bir fabldan çıkarılacak ders, karakterlerin adları değişse de aralarındaki güven, aldatma ya da zarar verme ilişkileri korunduğunda aynı kalabilir. Bu tezde ilişkisel soyutlama yöntemi söz konusu kuram temel alınarak tasarlanmıştır.

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| 2.1-P1 | – | (Bengio vd., 2003; Collobert ve Weston, 2008); (Mikolov vd., 2013; Pennington vd., 2014); (Sutskever vd., 2014; Bahdanau vd., 2015); (Vaswani vd., 2017); (Devlin vd., 2019; Liu vd., 2019; Raffel vd., 2020) |
| 2.1-P2 | – | (Brown vd., 2020); (Kaplan vd., 2020; Hoffmann vd., 2022); (Bommasani vd., 2021; Bender vd., 2021) |
| 2.2-P1 | 200 | (Srivastava vd., 2023); (Suzgun vd., 2023); (Wei vd., 2022b); (Kojima vd., 2022); (Wang vd., 2023); (Yao vd., 2023); (Wei vd., 2022a) |
| 2.2-P2 | – | (Sclar vd., 2024) |
| 2.3-P1 | – | (Levesque vd., 2012); (Mostafazadeh vd., 2016); (Talmor vd., 2019); (Zellers vd., 2019); (Sap vd., 2019); (Zhu vd., 2023) |
| 2.3-P2 | – | (Lakoff ve Johnson, 1980); (Shutova, 2010); (Ichien vd., 2024) |
| 2.3-P3 | – | (Gentner, 1983) |

## 4. Benim metnim

### 2. KAYNAK BİLDİRİŞLERİ

**[2-P1]** Bu bölümde dil modellerinin gelişimi ve istem tasarımı ele alınmış, ardından soyut anlatı anlama ile analojik akıl yürütme arasındaki ilişki incelenmiştir. Bu becerileri ölçmek için kullanılan veri setleri tanıtıldıktan sonra DDİ çıktılarıyla istemlerin nasıl zenginleştirilebildiği ve doğruluk farklarının hangi koşullarda güvenilir biçimde değerlendirilebildiği tartışılmıştır.


### 2.1 Dil Modellerinin Gelişimi

**[2.1-P1]** Sinirsel dil modellemenin ilk çalışmalarında sözcükler sürekli vektör uzaylarında temsil edilmiştir (Bengio vd., 2003; Collobert ve Weston, 2008). Sözcük gömme yöntemleriyle sözcükler arasındaki anlamsal yakınlık bu uzayda ifade edilmiştir (Mikolov vd., 2013; Pennington vd., 2014). Diziden diziye öğrenme ve dikkat mekanizması, sözcüklerin içinde bulundukları bağlamla birlikte modellenmesine katkı sağlamıştır (Sutskever vd., 2014; Bahdanau vd., 2015). Dönüştürücü mimarisinde dikkat mekanizması modelin temel bileşeni hâline gelmiştir (Vaswani vd., 2017). Çift yönlü ön eğitim ve metinden metne modelleme yaklaşımlarıyla dil anlama görevlerinde yüksek başarı elde edilmiştir (Devlin vd., 2019; Liu vd., 2019; Raffel vd., 2020).


**[2.1-P2]** Üretken modellerin ölçeği büyüdükçe modellerin az sayıda örnekle ya da örnek verilmeden görevleri yerine getirebildiği gözlenmiştir (Brown vd., 2020). Model büyüklüğü, eğitim verisi miktarı ve hesaplama gereksinimi arasındaki ilişkiler ölçekleme yasalarıyla açıklanmıştır (Kaplan vd., 2020; Hoffmann vd., 2022). Bununla birlikte, ölçeğin büyütülmesinin güvenilirlik, açıklanabilirlik ve önyargıyla ilgili sorunları tek başına gidermediği belirtilmiştir (Bommasani vd., 2021; Bender vd., 2021). Bu tezde incelenen altı model de büyük ölçekli üretken modeller arasında yer almaktadır.


### 2.2 Akıl Yürütme ve İstem Tasarımı

**[2.2-P1]** BIG-bench kapsamında 200’den fazla görevde yapılan değerlendirmeler, BDM başarısının görev türüne göre önemli ölçüde değiştiğini göstermiştir (Srivastava vd., 2023). Bu görevlerin zor olarak sınıflandırılan alt kümesinde düşünce zinciri istemleriyle başarı artışı gözlenmiştir (Suzgun vd., 2023). Akıl yürütme sürecini yönlendirmek için istemde ara adımlar örneklenebilmekte (Wei vd., 2022b) veya örnek verilmeden modelden adım adım düşünmesi istenebilmektedir (Kojima vd., 2022). Diğer yaklaşımlarda birden çok akıl yürütme yoluyla ulaşılan yanıtlar oylanmış (Wang vd., 2023) ya da akıl yürütme ile eylem bir arada ele alınmıştır (Yao vd., 2023). Bazı becerilerin yalnızca belirli bir model ölçeği aşıldığında ortaya çıkıp çıkmadığı da tartışılmıştır (Wei vd., 2022a).


**[2.2-P2]** İsteme bilgi eklenmesi, içeriğin yanı sıra metnin biçimini de değiştirir. Anlam korunduğunda bile ayırıcıların, büyük ve küçük harflerin ya da boşlukların kullanımı yanıt doğruluğunu etkileyebilir (Sclar vd., 2024). Bu durum, gözlenen doğruluk artışında ek bilginin payını belirlemeyi güçleştirir. Bu çalışmada söz konusu ayrımı incelemek üzere iki kontrol koşulu kullanılmıştır. Bunlardan birinde isteme yalnızca bir rehber cümle, diğerinde belirli bir hata türünü hedeflemeyen bir yapı bilgisi eklenmiştir.


### 2.3 Soyut Anlatı Anlama ve Analoji

**[2.3-P1]** Soyut anlatı anlama, bağlam içindeki ilişkileri belirlemeyi gerektiren bir akıl yürütme becerisidir. Modellerin bu tür ilişkileri ne ölçüde kurabildiğini değerlendirmek için Winograd şemaları (Levesque vd., 2012), hikâye tamamlama (Mostafazadeh vd., 2016), sağduyuya dayalı soru yanıtlama (Talmor vd., 2019), olayların devamını tahmin etme (Zellers vd., 2019) ve sosyal çıkarım (Sap vd., 2019) görevleri geliştirilmiştir. Anlatı anlama çalışmalarını inceleyen bir derlemede, karakterleri ve olay örgüsünü izlemenin DDİ modelleri açısından güçlüğünü koruduğu belirtilmiştir (Zhu vd., 2023).


**[2.3-P2]** Mecazların ve atasözlerinin yorumlanmasında soyut anlamın kavramsal ve kültürel boyutları öne çıkar. Kavramsal mecaz kuramına göre soyut kavramlar somut deneyim alanları aracılığıyla anlaşılır (Lakoff ve Johnson, 1980). DDİ alanında mecazları modellemeye yönelik yaklaşımlar sistematik olarak incelenmiştir (Shutova, 2010). Daha sonraki bir çalışmada, incelenen BDM’nin yeni mecazları yorumlamada insanlarınkine yakın bir başarı gösterdiği bildirilmiştir (Ichien vd., 2024).


**[2.3-P3]** Farklı anlatılarda ortak bir ilkenin nasıl belirlendiği, yapı eşleme kuramıyla açıklanabilir. Bu kurama göre analoji, iki durumdaki nesneler arasındaki ilişkilerin birbiriyle eşlenmesine dayanır (Gentner, 1983). Örneğin bir fabldan çıkarılacak ders, karakterlerin adları değişse de aralarındaki güven, aldatma ya da zarar verme ilişkileri korunduğunda aynı kalabilir. Bu tezde ilişkisel soyutlama yöntemi söz konusu kuram temel alınarak tasarlanmıştır.
