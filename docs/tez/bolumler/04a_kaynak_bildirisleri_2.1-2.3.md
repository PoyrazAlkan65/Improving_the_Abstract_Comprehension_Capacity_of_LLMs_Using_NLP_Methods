# 2. Kaynak Bildirişleri (2.1–2.3)

8 paragraf, 503 kelime. Kaynak: `Tez_Taslak_v2.docx`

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
- Yöntem kodları (B00, C01, D04–D27, X01, CDPE) ve faz adları aynen kalır.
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

**[2-P1]** Bu bölümde literatür genelden özele doğru ele alınmıştır: önce dil modellerinin gelişimi ve istem tasarımı, ardından soyut anlatı anlama ve analoji, kullanılan veri setleri, DDİ çıktılarıyla girdi zenginleştirme ve son olarak BDM değerlendirmesinin güvenilirliği özetlenmiştir.

### 2.1 Dil Modellerinin Gelişimi

**[2.1-P1]** Sinirsel dil modelleme çalışmaları, sözcükleri sürekli vektör uzaylarında temsil ederek alanın temelini oluşturmuştur (Bengio vd., 2003; Collobert ve Weston, 2008). Sözcük gömme yöntemleri anlamsal yakınlığı vektör uzayında temsil etmiş (Mikolov vd., 2013; Pennington vd., 2014); diziden diziye öğrenme ve dikkat düzeneği bağlamın modellenmesini güçlendirmiştir (Sutskever vd., 2014; Bahdanau vd., 2015). Dönüştürücü mimarisi dikkati merkezî bileşen hâline getirmiş (Vaswani vd., 2017), çift yönlü ön eğitim ve metinden metne çerçeve dil anlama görevlerinde güçlü sonuçlar vermiştir (Devlin vd., 2019; Liu vd., 2019; Raffel vd., 2020).

**[2.1-P2]** Ölçeklenen üretici modeller az örnekli ve sıfır örnekli öğrenme davranışlarını görünür kılmış (Brown vd., 2020); model büyüklüğü, veri ve hesaplama arasındaki ilişkiler ölçekleme yasalarıyla tanımlanmıştır (Kaplan vd., 2020; Hoffmann vd., 2022). Temel model literatürü ise ölçek artışının güvenilirlik, açıklanabilirlik ve önyargı sorunlarını kendiliğinden çözmediğini vurgulamıştır (Bommasani vd., 2021; Bender vd., 2021). Bu tezde kullanılan altı model de bu ölçeklenmiş üretici model ailesindendir.

### 2.2 Akıl Yürütme ve İstem Tasarımı

**[2.2-P1]** BIG-bench, 200'den fazla görevle BDM yeteneklerinin görev türüne göre büyük farklılık gösterdiğini ortaya koymuştur (Srivastava vd., 2023). Bu görevlerin zor alt kümesinde düşünce zinciriyle istem vermenin başarımı artırdığı gösterilmiştir (Suzgun vd., 2023). Ara akıl yürütme adımlarının istemde örneklenmesi (Wei vd., 2022), örnek vermeden adım adım düşünmeye yönlendirme (Kojima vd., 2022), birden çok akıl yürütme yolunun oylanması (Wang vd., 2023) ve akıl yürütmeyle eylemin birleştirilmesi (Yao vd., 2023) bu çizginin başlıca yöntemleridir. Bazı yeteneklerin yalnız belirli bir ölçeğin üzerinde ortaya çıktığı da tartışılmıştır (Wei vd., 2022).

**[2.2-P2]** İsteme bilgi eklendiğinde metnin biçimi de değişir. Ayırıcılar, harflerin büyük ya da küçük yazılması ve boşluklar bile anlamı değiştirmeden modelin doğruluğunu etkileyebilir (Sclar vd., 2024). Bu nedenle gözlenen bir artışın ne kadarının eklenen bilgiden kaynaklandığını belirlemek güçtür. Bu çalışmada, yalnızca rehber cümle ekleyen C01 ile belirli bir hata türünü hedeflemeyen D24 bu ayrımı incelemek için kullanılmıştır.

### 2.3 Soyut Anlatı Anlama ve Analoji

**[2.3-P1]** Soyut anlatı anlama, akıl yürütme literatürünün özel bir alt alanıdır. Winograd şemaları (Levesque vd., 2012), hikâye tamamlama (Mostafazadeh vd., 2016), sağduyu soru yanıtlama (Talmor vd., 2019), olay devamı tahmini (Zellers vd., 2019) ve sosyal çıkarım (Sap vd., 2019) veri setleri, modellerin yüzeysel örüntülerin ötesinde bağlamsal ilişki kurma kapasitesini ölçmek için geliştirilmiştir. Anlatı anlama üzerine yapılan bir derlemede, karakterlerin ve olay örgüsünün izlenmesinin DDİ modelleri için hâlâ açık bir sorun olduğu belirtilmiştir (Zhu vd., 2023).

**[2.3-P2]** Mecaz ve atasözü yorumlama, soyut anlamanın kavramsal ve kültürel boyutunu öne çıkarır. Kavramsal mecaz kuramı, soyut kavramların somut deneyim alanları üzerinden anlaşıldığını ileri sürmüştür (Lakoff ve Johnson, 1980). DDİ'de mecaz modelleri sistematik olarak derlenmiş (Shutova, 2010), güncel bir çalışmada ise bir BDM'nin yeni mecazları yorumlamada insanlara yakın başarım gösterdiği bildirilmiştir (Ichien vd., 2024).

**[2.3-P3]** Analojik akıl yürütmenin kuramsal temelini yapı eşleme kuramı oluşturur. Bu kurama göre iki durum arasındaki analoji, nesnelerin yüzeysel özelliklerinin değil, aralarındaki ilişkilerin eşlenmesiyle kurulur (Gentner, 1983). Bir fablın dersi de büyük ölçüde ilişkiseldir: karakterlerin adları değil, aralarındaki güven, aldatma ya da zarar ilişkisi dersi belirler. Bu tezdeki ilişkisel soyutlama yöntemi (D22) bu kurama dayanılarak tasarlanmıştır.

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| 2.1-P1 | – | (Bengio vd., 2003; Collobert ve Weston, 2008); (Mikolov vd., 2013; Pennington vd., 2014); (Sutskever vd., 2014; Bahdanau vd., 2015); (Vaswani vd., 2017); (Devlin vd., 2019; Liu vd., 2019; Raffel vd., 2020) |
| 2.1-P2 | – | (Brown vd., 2020); (Kaplan vd., 2020; Hoffmann vd., 2022); (Bommasani vd., 2021; Bender vd., 2021) |
| 2.2-P1 | 200 | (Srivastava vd., 2023); (Suzgun vd., 2023); (Wei vd., 2022); (Kojima vd., 2022); (Wang vd., 2023); (Yao vd., 2023); (Wei vd., 2022) |
| 2.2-P2 | – | (Sclar vd., 2024) |
| 2.3-P1 | – | (Levesque vd., 2012); (Mostafazadeh vd., 2016); (Talmor vd., 2019); (Zellers vd., 2019); (Sap vd., 2019); (Zhu vd., 2023) |
| 2.3-P2 | – | (Lakoff ve Johnson, 1980); (Shutova, 2010); (Ichien vd., 2024) |
| 2.3-P3 | – | (Gentner, 1983) |

## 4. Benim metnim

### 2. KAYNAK BİLDİRİŞLERİ

**[2-P1]**

<!-- kendi cümleleriniz -->


### 2.1 Dil Modellerinin Gelişimi

**[2.1-P1]**

<!-- kendi cümleleriniz -->


**[2.1-P2]**

<!-- kendi cümleleriniz -->


### 2.2 Akıl Yürütme ve İstem Tasarımı

**[2.2-P1]**

<!-- kendi cümleleriniz -->


**[2.2-P2]**

<!-- kendi cümleleriniz -->


### 2.3 Soyut Anlatı Anlama ve Analoji

**[2.3-P1]**

<!-- kendi cümleleriniz -->


**[2.3-P2]**

<!-- kendi cümleleriniz -->


**[2.3-P3]**

<!-- kendi cümleleriniz -->
