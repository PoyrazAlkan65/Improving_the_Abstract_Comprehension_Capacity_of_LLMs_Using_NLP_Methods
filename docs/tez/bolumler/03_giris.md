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

**[1-P1]**

<!-- kendi cümleleriniz -->


**[1-P2]**

<!-- kendi cümleleriniz -->


**[1-P3]**

<!-- kendi cümleleriniz -->


**[1-P4]**

<!-- kendi cümleleriniz -->


**[1-P5]**

<!-- kendi cümleleriniz -->


**[1-P6]**

<!-- kendi cümleleriniz -->


**[1-P7]**

<!-- kendi cümleleriniz -->


**[1-P8]**

<!-- kendi cümleleriniz -->


**[1-P9]**

<!-- kendi cümleleriniz -->


**[1-P10]**

<!-- kendi cümleleriniz -->
