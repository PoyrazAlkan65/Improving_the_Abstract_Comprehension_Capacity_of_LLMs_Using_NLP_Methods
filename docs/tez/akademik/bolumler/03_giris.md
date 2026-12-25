# 1. Giriş

10 paragraf, 424 kelime. Kaynak: `Tez_Taslak_v2.docx`

## 1. ChatGPT istemi

```text
Sen Türkçe akademik yazım konusunda deneyimli bir tez editörüsün. Aşağıda bir yüksek lisans tezinin "1. Giriş" bölümü var.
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
- Akış genelden özele olmalı: problem, boşluk, amaç, araştırma soruları, kapsam, tez planı. Kopuk geçişleri göster.
- Araştırma sorularının (AS1–AS4) anlamını değiştirme; yalnız açıklık önerisi ver.
- Karşılaştırmalı analiz amacının yeterince açık olup olmadığını değerlendir.
```

## 2. Mevcut metin

### 1. GİRİŞ

**[1-P1]** İki hikâyenin kahramanları, geçtiği yer ve anlatılan olaylar birbirinden bütünüyle farklı olabilir. Yine de her ikisinden aynı ders çıkarılabilir. Bir hikâyeye uygun atasözünü seçerken de benzer bir çıkarım gerekir. Okur, olaylar arasındaki ilişkiyi belirler ve bu ilişkinin başka durumlara nasıl genellenebileceğini değerlendirir. Bu tezde “soyut anlatı anlama” terimi bu beceriyi ifade eder. Tez başlığındaki “soyut konuşma anlama” ifadesi de çalışmanın kapsamı gereği yazılı anlatıların örtük iletisini kavrama anlamında kullanılmıştır.

**[1-P2]** Büyük dil modelleri (BDM) soru yanıtlama, özetleme, çeviri ve metin üretiminde yüksek başarı göstermektedir (Brown vd., 2020; Bommasani vd., 2021). Ancak bu modeller kimi anlatılarda olay örgüsünü izlemekte ve örtük anlamı yorumlamakta güçlük çekmektedir (Zhu vd., 2023; Ichien vd., 2024). Başarının hem göreve hem de istemin biçimine göre değişmesi (Srivastava vd., 2023; Wei vd., 2022; Sclar vd., 2024), bu güçlüğün bir bölümünün girdiyi düzenleyerek giderilip giderilemeyeceği sorusunu doğurur. Bu tezin amacı, söz konusu güçlüğü azaltmak için geliştirilen kural tabanlı doğal dil işleme (DDİ) yöntemlerini karşılaştırmalı olarak analiz etmektir. Yöntemler anlatıdaki varlıkları, dilbilimsel ilişkileri ve olaylar arasındaki bağlantıları belirleyip isteme eklemektedir. Her yöntemin yanıt doğruluğuna etkisi, ek bilgi içermeyen temel isteme (B00) göre değerlendirilmiştir.

**[1-P3]** Karşılaştırmalı analiz dört araştırma sorusu etrafında yürütülmüştür.

**[1-P4]** AS1. Genel amaçlı dilbilimsel zenginleştirme (varlık, WordNet, bağımlılık, rol, söylem) BDM'lerin soyut anlatı anlama doğruluğunu artırır mı?

**[1-P5]** AS2. Bağlaç tabanlı yöntemler ve anlatının belirli bir yapısını hedefleyen yöntemler (amaç–sonuç, kırılma noktası, durum geçişi, ilişkisel soyutlama) doğruluğu artırır mı?

**[1-P6]** AS3. Modellerin yanlış yanıtları sözcük benzerliği, anlatının yorumu ve doğru kabul edilen seçeneğin belirsizliğiyle ne ölçüde açıklanabilir?

**[1-P7]** AS4. Gözlenen kazanımlar, aynı istemin tekrarındaki doğal yanıt değişiminden (gürültü tabanı) ayırt edilebilir mi?

**[1-P8]** Bu soruları yanıtlamak için dört veri seti ve altı modelden oluşan bir temel ölçüm yapılmış, elde edilen 12600 yanıt model hatalarının ve olası etiket belirsizliklerinin incelenmesine de olanak sağlamıştır. Üretken model kullanmadan geliştirilen 25’ten fazla yöntem, aynı soru ve model çiftlerinde temel istemle karşılaştırılmıştır. Yöntemler genel amaçlı, bağlaç tabanlı ve hedefli anlatı yöntemleri olarak gruplandırılmış, sonuçlar hem tek tek yöntemler hem de yöntem aileleri düzeyinde ele alınmıştır. Ayrıca aynı istemle yapılan tekrarlar arasındaki değişim ölçülmüş ve ilk deneylerde öne çıkan yöntem, hipotezler önceden kaydedildikten sonra ayrı bir soru kümesinde sınanmıştır. İstemler, yanıtlar ve maliyet kayıtları açık veri olarak sunulmuştur.

**[1-P9]** Araştırma İngilizce çoktan seçmeli sorularla sınırlıdır. Her soru için her yöntem uygulandığında hedef modele tek bir çağrı yapılmıştır. İstemi zenginleştirme aşamasında üretken model, bilgi getirme (RAG), ajan veya ince ayar kullanılmamıştır. DDİ yöntemlerinin hiçbirine doğru yanıt bilgisi verilmemiştir.

**[1-P10]** Tezin ikinci bölümünde ilgili literatür, üçüncü bölümünde veri setleri, modeller, yöntemler ve deney tasarımı anlatılmıştır. Dördüncü bölümde bütün deneylerin bulguları verilmiş, beşinci bölümde bulgular değerlendirilip karşılaştırılmış ve sonuçlar özetlenmiştir.

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| 1-P2 | – | (Brown vd., 2020; Bommasani vd., 2021); (Zhu vd., 2023; Ichien vd., 2024); (Srivastava vd., 2023; Wei vd., 2022; Sclar vd., 2024) |
| 1-P8 | 12600, 25 | – |

## 4. Benim metnim

### 1. GİRİŞ

**[1-P1]** Bir anlatının örtük iletisini kavramak, olaylar arasındaki ilişkileri belirlemeyi ve bu ilişkilerin başka durumlarda da geçerli olup olmadığını değerlendirmeyi gerektirir. Örneğin kahramanları, geçtiği yer ve olay örgüsü farklı olan iki hikâyeden aynı ders çıkarılabilir. Bir hikâyeye uygun atasözünü seçerken de olayların ardındaki ortak ilke aranır. Bu tezde “soyut konuşma”, asıl iletisi açıkça söylenmeyen ve olaylardan ya da sözlerden çıkarılması beklenen dil kullanımını ifade eder. Masallar, fabllar, diyaloglar ve soyut konuları ele alan metinler bu kapsamdadır. Bu tür metinlerin örtük iletisini kavrama becerisi “soyut konuşma anlama” olarak adlandırılmıştır. Deneylerde bu beceri yazılı kısa anlatılar üzerinden ölçülmüş, diyaloglar anlatıların içinde yer aldıkları ölçüde değerlendirilmiştir. Bu nedenle deneylerdeki görevler için “soyut anlatı anlama” terimi kullanılmıştır.


**[1-P2]** Büyük dil modelleri (BDM) soru yanıtlama, özetleme, çeviri ve metin üretimi gibi görevlerde yüksek başarı göstermektedir (Brown vd., 2020; Bommasani vd., 2021). Bununla birlikte, anlatılarda karakterleri ve olay örgüsünü izlemenin güçlüğünü koruduğu belirtilmiştir (Zhu vd., 2023). Mecaz yorumlamada ise incelenen bir modelin insanlarınkine yakın başarı gösterdiği bildirilmiştir (Ichien vd., 2024). Model başarısının göreve ve istemin biçimine göre değişmesi (Srivastava vd., 2023; Wei vd., 2022b; Sclar vd., 2024), anlatıdaki ilişkilerin istemde açıkça belirtilmesinin bu güçlükleri azaltıp azaltamayacağı sorusunu gündeme getirmektedir. Bu soruyu incelemek üzere kural tabanlı doğal dil işleme (DDİ) yöntemleri karşılaştırılmıştır. Yöntemlerle anlatıdaki varlıklar, dilbilimsel ilişkiler ve olaylar arasındaki bağlantılar belirlenerek isteme eklenmiştir. Her yöntemle elde edilen yanıtların doğruluğu, ek bilgi içermeyen temel istemle (B00) elde edilen doğrulukla karşılaştırılmıştır.


**[1-P3]** Karşılaştırmada aşağıdaki dört araştırma sorusu ele alınmıştır.


**[1-P4]** AS1. İstemin varlık etiketleri, WordNet’ten elde edilen bilgiler, bağımlılık ilişkileri, anlamsal roller ve söylem ilişkileriyle zenginleştirilmesi, BDM’lerin soyut anlatı anlama görevlerindeki doğruluğunu artırır mı?


**[1-P5]** AS2. Bağlaç tabanlı yöntemler ile anlatının belirli yapılarını hedefleyen yöntemler (amaç–sonuç, kırılma noktası, durum geçişi, ilişkisel soyutlama) yanıt doğruluğunu artırır mı?


**[1-P6]** AS3. Modellerin yanlış yanıtları sözcük benzerliği, anlatının yorumlanma biçimi ve doğru kabul edilen seçeneğe ilişkin belirsizlikle ne ölçüde açıklanabilir?


**[1-P7]** AS4. Gözlenen doğruluk artışları, aynı istem tekrarlandığında yanıtlarda ortaya çıkan doğal değişimden (gürültü tabanı) ayırt edilebilir mi?


**[1-P8]** İlk aşamada dört veri seti ve altı model kullanılarak temel ölçüm yapılmıştır. Elde edilen 12600 yanıt üzerinden model hataları ve doğru yanıt etiketlerindeki olası belirsizlikler incelenmiştir. Ardından üretken model kullanılmadan geliştirilen 25’ten fazla yöntem, aynı soru ve model çiftlerinde temel istemle karşılaştırılmıştır. Sonuçlar hem her yöntem için ayrı ayrı hem de genel amaçlı, bağlaç tabanlı ve hedefli anlatı yöntemleri olmak üzere üç grupta değerlendirilmiştir. Aynı istem tekrarlandığında yanıtların ne ölçüde değiştiği de belirlenmiştir. İlk deneylerde öne çıkan yöntem için hipotezler önceden kaydedilmiş ve yöntem ayrı bir soru kümesinde sınanmıştır. İstemler, yanıtlar ve maliyet kayıtları açık veri olarak sunulmuştur.


**[1-P9]** Araştırmanın kapsamı İngilizce çoktan seçmeli sorularla sınırlandırılmıştır. Her soru ve yöntem için hedef modele tek bir çağrı yapılmıştır. İstemlerin zenginleştirilmesinde üretken model, bilgi getirmeyle desteklenmiş üretim (RAG), ajan veya ince ayar kullanılmamıştır. DDİ yöntemlerine doğru yanıt bilgisi verilmemiştir.


**[1-P10]** Tezin ikinci bölümünde ilgili çalışmalar, üçüncü bölümünde ise veri setleri, modeller, yöntemler ve deney tasarımı ele alınmıştır. Dördüncü bölümde deneylerden elde edilen bulgular sunulmuştur. Beşinci bölümde bu bulgular araştırma soruları çerçevesinde karşılaştırılarak değerlendirilmiş ve çalışmanın sonuçları özetlenmiştir.
