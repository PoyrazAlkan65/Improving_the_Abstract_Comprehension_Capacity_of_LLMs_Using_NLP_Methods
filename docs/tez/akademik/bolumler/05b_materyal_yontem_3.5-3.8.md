# 3. Materyal ve Yöntem (3.5–3.9)

20 paragraf, 916 kelime. Kaynak: `Tez_Akademik.docx`

## 1. ChatGPT istemi

```text
Sen Türkçe akademik yazım konusunda deneyimli bir tez editörüsün. Aşağıda bir yüksek lisans tezinin "3. Materyal ve Yöntem (3.5–3.9)" bölümü var.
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
- Yöntem açıklamalarında ne yapıldığı ile neden yapıldığını ayır.
- İstatistik terimlerini (eşleştirilmiş fark, bootstrap, McNemar, Holm, MDE80) ve formülleri değiştirme.
- Listelerde maddelerin dilbilgisi yapısını birbirine uydur.
```

## 2. Mevcut metin

### 3.5 DDİ Zenginleştirme Yöntemleri

**[3.5-P1]** İstemleri zenginleştiren yöntemlerin tümü yerel ortamda ve aynı girdiye aynı çıktıyı verecek biçimde uygulanmıştır. Bu amaçla spaCy en_core_web_sm modeli, NLTK WordNet, GloVe sözcük vektörleri ve elle hazırlanan sözlükler kullanılmıştır. Zenginleştirme aşamasında üretken dil modeli, bilgi getirme veya ince ayardan yararlanılmamıştır. Yöntemler, çıkarmayı amaçladıkları bilginin türüne göre genel amaçlı, bağlaç tabanlı ve hedefli anlatı yöntemleri olmak üzere üç ailede sınıflandırılmıştır. Çizelge 3.2’de bu ailelerin yanı sıra temel ölçümde kullanılan istemler ile kontrol ve teşhis koşulları da gösterilmiştir. Yöntemlerin ve deneylerin kod deposundaki kimlikleri Ek 3’te verilmiştir.

> *Çizelge 3.2 Zenginleştirme yöntemleri*

| Aile | Yöntem | Eklenen bilgi |
| --- | --- | --- |
| Temel ölçüm | NER; NER+W2V | Varlık ve sözcük türü etiketleri; bunlara ek olarak GloVe komşu sözcükleri |
| Genel amaçlı | Üst kavram | Sözcüğün WordNet’teki üst kavramı (en sık anlam) |
|  | Anlam ayrımı | Lesk ile seçilen anlamın üst kavramı; belirsiz durumda bilgi eklenmez |
|  | Bağımlılık | Yüklem, özne, nesne ve olumsuzluk ilişkileri |
|  | Kural tabanlı rol | Eden, etkilenen, amaç, zaman ve yer |
|  | Söylem ilişkisi | Açık bağlaçla kurulan ilişki ve bağladığı bölümler (bağlaç deneylerinde de kullanılmıştır) |
|  | Seçici birleşim; yoğun birleşim | Rol ve söylem bilgisinin en çok 8 çerçeveyle sınırlı ve sınırsız birleşimi |
|  | Dönüm noktası | Anlatının gidişini değiştiren bölümün işaretlenmesi |
| Bağlaç tabanlı | Bağlaç NER; bağlaç NER+W2V; bağlaç eş anlamlısı; eş anlamlı seçenek önceliği | Yalnız bağlacın bağladığı yan cümlelerin etiketleri ve komşu sözcükleri; eş anlamlı bağlaçlar; bağlaç sınıfına göre seçenek önceliği |
|  | Bağlaç çözümleme (temel, açıklamalı, genişletilmiş) | Hikâye ve seçeneklerdeki bağlaçların olası ilişkileri, giderek artan ayrıntıyla |
| Hedefli anlatı | Amaç–sonuç | Amacın sonucu (ulaşıldı / ulaşılamadı / belirsiz) |
|  | Kırılma noktası; durum geçişi | Sonucu belirleyen tek gelişme; başlangıç ve bitiş durumu |
|  | İlişkisel soyutlama | Güven (TRUST), zarar (HARM), aldatma (DECEIVE) gibi ilişkiler ve genelleştirilmiş katılımcıları |
|  | Uyarlanabilir yönlendirme | Kurala göre soru başına tek yöntem; uygun yöntem yoksa temel istem |
| Kontrol ve teşhis | Rehber cümle kontrolü; hedefsiz kontrol; düşünce zinciri | Yalnız rehber cümle; numaralı olay listesi; adım adım akıl yürütme talimatı |
| Yalnız incelenen | Süzgeçli ilişkisel soyutlama | İlişkilerin anlam, rol/kip ve önem süzgeçlerinden geçirilmesi (modellerle sınanmamıştır) |

**[3.5-P2]** Hedefli yöntemler, ilk incelemelerde belirlenen hata türleri temel alınarak tasarlanmıştır. Amaç–sonuç yöntemiyle tek bir olaydan çıkarılan dersin anlatının bütününe genellenmesi (partial_story) ele alınmıştır. Kırılma noktası yöntemiyle olayların seyrini değiştiren son gelişme vurgulanmıştır. İlişkisel soyutlamayla anlatıların, içerdikleri ilişkiler üzerinden eşleştirilmesi amaçlanmıştır (Gentner, 1983). Belirli bir hata türü hedeflenmeden yapı bilgisi eklenmesinin etkisini incelemek üzere hedefsiz kontrol koşulu kullanılmıştır. Bilgi bloğunun yalnızca biçiminden kaynaklanabilecek etkiyi ayırmak için, anlatıya ilişkin bilgi içermeyen boş alanlardan oluşan bir nötr biçim kontrolü de hazırlanmış, ancak bu koşul modellerle sınanmamıştır.

### 3.6 Sızıntı Önleme ve Kalite Denetimi

**[3.6-P1]** Yöntemlere girdi olarak yalnızca metin verilmiştir. Doğru yanıtın, soru kimliğinin ve meta verinin yöntemlere aktarılmadığı, yöntem arayüzü (enrich(metin, ayar)) ve kaynak kodu üzerinde yürütülen otomatik testlerle denetlenmiştir. Ön denetimde, eleme deneyinde kullanılacak yedi DDİ yöntemi 400 sorunun tamamına uygulanmıştır. İşleme hatası saptanmamış ve tüm istemlerde anlatı metninin korunduğu doğrulanmıştır. Doğrulama deneyinde ilişkisel soyutlamayla modele sunulan ilişkiler ayrıca bir BDM (Claude) tarafından, seçenekler, doğru yanıt ve model yanıtları gösterilmeden doğru, yanlış veya belirsiz olarak sınıflandırılmıştır. Bu etiketler insan değerlendirmesiyle doğrulanmamıştır.

### 3.7 Deney Tasarımı

**[3.7-P1]** Deneyler aşamalı olarak yürütülmüştür. Her aşamanın raporu onaylandıktan sonra bir sonraki aşamaya geçilmiştir. Karşılaştırmalarda her deney koşulu, aynı soru ve model çiftine ait temel istem koşuluyla eşleştirilmiştir. Aşamaların kapsamı aşağıda açıklanmıştır.

**[3.7-P2]** Temel ölçümde 400 soru altı modele üç istem türüyle yöneltilmiştir. Bunlar özgün istem, adlandırılmış varlık tanıma ve sözcük türü etiketlerini içeren istem (NER) ve bu etiketlere GloVe komşu sözcüklerinin eklendiği istemdir (NER+W2V). BIG-bench’te yalnızca anlatı zenginleştirilmiş, diğer üç veri setinde anlatının ve seçeneklerin zenginleştirildiği iki ayrı koşu yapılmıştır. Böylece her biri 100 soruluk 7 koşuda toplam 12600 yanıt elde edilmiştir (7 koşu × 100 soru × 6 model × 3 istem).

**[3.7-P3]** Eleme deneyinde zorluk düzeyine göre katmanlandırılmış 40 soru × 2 pilot model kullanılmıştır. Her veri setinden 2 kolay, 4 orta ve 4 zor soru seçilmiştir. Soru zorluğu, altı modelin ilgili soruda özgün istemle elde ettiği ortalama doğruluk üzerinden belirlenmiştir.

**[3.7-P4]** Teşhis deneyinde altı modelin özgün istemle ortalama doğruluğunun %20 veya altında kaldığı 35 soru seçilmiştir. Zor soru kümesi olarak adlandırılan bu kümede 6 modelden yapılandırılmış düşünce zinciriyle yanıt alınmış ve hatalar Claude ile kodlanmıştır.

**[3.7-P5]** Bağlaç deneylerinde bağlaç tabanlı yöntemler üç ayrı koşuda zor soru kümesinde değerlendirilmiştir.

**[3.7-P6]** Geçmiş yanıtların analizinde ana verideki yanıtlar yeni model çağrısı yapılmadan incelenmiştir. Modeller arası uyuşma, aynı yanlış seçenekte birleşme, sözcüklerin düz anlamına bağlı kalma (literalizm), anlatı öznitelikleri ve istatistiksel güç ele alınmıştır.

**[3.7-P7]** Zor soru ve dengeli soru deneylerinde hedefli yöntemler önceden kaydedilen hipotezler doğrultusunda sınanmıştır. İlkinde 35 soruluk zor soru kümesi, ikincisinde daha önce kullanılmamış ve zorluk düzeyine göre dengelenmiş 43 soru kullanılmıştır. Her koşuda temel istem yanıtları, yöntem yanıtlarıyla eşzamanlı olarak yeniden alınmıştır.

**[3.7-P8]** Doğrulama deneyinde önceki deneylerde öne çıkan ilişkisel soyutlama, önceden kaydedilen iki hipotez doğrultusunda 152 yeni soruda sınanmıştır.

**[3.7-P9]** Mekanizma analizlerinde ilişkisel soyutlamanın nasıl işlediği, yeni model çağrısı yapılmadan mevcut kayıtlar üzerinden incelenmiştir.

**[3.7-P10]** Zor soru, dengeli soru ve doğrulama deneylerinde hipotezler, analiz planı ve karar kuralları her koşudan önce sürüm denetim sistemine kaydedilmiştir (Nosek vd., 2018). Ön kayıtta yer almayan tüm alt grup sonuçları keşifsel bulgular olarak raporlanmıştır.

### 3.8 İstatistiksel Çözümleme

**[3.8-P1]** Her yöntemin temel isteme göre doğruluk farkı (Δ), n eşleştirilmiş gözlem üzerinden yüzde puanı cinsinden hesaplanmıştır.

**[3.8-P2]** Δ = 100 × (1/n) Σ (yᵢᴰ − yᵢᴮ)

**[3.8-P3]** Eşitlikte yᵢᴰ ve yᵢᴮ, i. soru ve model çiftinde sırasıyla yöntemle ve temel istemle elde edilen yanıtın doğruluğunu göstermektedir. Doğru yanıtlar 1, yanlış yanıtlar 0 olarak kodlanmıştır. Aynı soruya ait model yanıtları arasındaki bağımlılığı korumak amacıyla yeniden örnekleme soru düzeyinde yapılmıştır. %95 güven aralıkları, 10000 tekrarlı bootstrap yöntemiyle hesaplanmıştır (Efron, 1979). Farkın istatistiksel anlamlılığı, yanıtın doğruluk durumunun değiştiği uyumsuz çiftler üzerinden kesin McNemar testiyle sınanmıştır (McNemar, 1947). Bu test soru ve model çiftlerini bağımsız kabul ettiğinden, aynı sorunun birden fazla modele yöneltilmesinden doğan bağımlılığı hesaba katmamaktadır. Aynı aşamadaki çoklu karşılaştırmalara Holm düzeltmesi uygulanmıştır (Holm, 1979).

**[3.8-P4]** Gürültü tabanı, aynı istemin aynı modele iki kez gönderildiği çiftler içinde yanıtın değiştiği çiftlerin oranı olarak hesaplanmıştır. Modeller arası uyuşma Fleiss kappa katsayısıyla ölçülmüştür (Fleiss, 1971). Eşleştirilmiş tasarımda %80 güçle saptanabilecek en küçük etki (MDE80) hesaplanmıştır. Doğrulama deneyi için bu değer, ön kayıtta yaklaşık 3.5 puan olarak öngörülmüştür. Tüm analizler betiklerle yürütülmüş ve sonuçlar rapor dosyalarına kaydedilmiştir.

### 3.9 Yapay Zekâ Araçlarının Kullanımı

**[3.9-P1]** Bu tezin hazırlanmasında ve verilerin işlenmesinde üretken yapay zekâ araçlarından yararlanılmıştır. Claude (Anthropic), DDİ yöntemlerinin ve deney altyapısının kodlanmasında, verilerin işlenmesinde, istatistiksel analiz betiklerinin ve şekillerin hazırlanmasında, kaynak taramasında ve tez metninin taslağının oluşturulup düzenlenmesinde kullanılmıştır. ChatGPT’den (OpenAI) dil ve anlatım önerileri için yararlanılmıştır. Deney aşamalarına yazarın onayıyla geçilmiştir.

**[3.9-P2]** Claude ayrıca araştırma verisinin bir bölümünü etiketlemiştir. Teşhis deneyindeki yanıtların hata türleri, zor soruların yanıt anahtarına ilişkin belirsizlikler ve doğrulama deneyinde isteme eklenen ilişkilerin doğruluğu Claude ile kodlanmıştır. Aynı kayıtlar ikinci kodlayıcı olarak ChatGPT ile de etiketlenmiş ve iki kodlama arasındaki uyum Cohen κ katsayısıyla hesaplanmıştır (Cohen, 1960). İkinci kodlama tam kör değildir. ChatGPT önceki kodlamanın toplu sonuçlarını bilmektedir. Claude’un etiketleri ChatGPT’ye ayrıca verilmemiştir, ancak ChatGPT’nin erişebildiği proje deposunda yer almaktadır. Etiketler insan değerlendiriciler tarafından doğrulanmamıştır. Yöntemlerin doğruluk oranları ve temel istemle karşılaştırmaları ise bu etiketlere değil, veri setlerindeki yanıt anahtarlarına dayanmaktadır.

**[3.9-P3]** Bu kullanım, sınanan yöntemlerin çalışma biçiminden ayrıdır. DDİ yöntemleri kural tabanlıdır ve isteme eklenen bilgileri üretken model kullanmadan çıkarır. Tezin içeriğine ilişkin sorumluluk yazara aittir.

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| 3.5-P1 | 3.2, 3 | – |
| 3.5-P2 | – | (Gentner, 1983) |
| 3.6-P1 | 400 | – |
| 3.7-P2 | 400, 100, 7, 12600, 7, 100, 6, 3 | – |
| 3.7-P3 | 40, 2, 2, 4, 4 | – |
| 3.7-P4 | %20, 35, 6 | – |
| 3.7-P7 | 35, 43 | – |
| 3.7-P8 | 152 | – |
| 3.7-P10 | – | (Nosek vd., 2018) |
| 3.8-P2 | 100, 1 | – |
| 3.8-P3 | 1, 0, %95, 10000 | (Efron, 1979); (McNemar, 1947); (Holm, 1979) |
| 3.8-P4 | %80, 3.5 | (Fleiss, 1971) |
| 3.9-P2 | – | (Cohen, 1960) |

## 4. Benim metnim

### 3.5 DDİ Zenginleştirme Yöntemleri

**[3.5-P1]** İstemleri zenginleştiren yöntemlerin tümü yerel ortamda ve aynı girdiye aynı çıktıyı verecek biçimde uygulanmıştır. Bu amaçla spaCy en_core_web_sm modeli, NLTK WordNet, GloVe sözcük vektörleri ve elle hazırlanan sözlükler kullanılmıştır. Zenginleştirme aşamasında üretken dil modeli, bilgi getirme veya ince ayardan yararlanılmamıştır. Yöntemler, çıkarmayı amaçladıkları bilginin türüne göre genel amaçlı, bağlaç tabanlı ve hedefli anlatı yöntemleri olmak üzere üç ailede sınıflandırılmıştır. Çizelge 3.2’de bu ailelerin yanı sıra temel ölçümde kullanılan istemler ile kontrol ve teşhis koşulları da gösterilmiştir. Yöntemlerin ve deneylerin kod deposundaki kimlikleri Ek 3’te verilmiştir.


**[3.5-P2]** Hedefli yöntemler, ilk incelemelerde belirlenen hata türleri temel alınarak tasarlanmıştır. Amaç–sonuç yöntemiyle tek bir olaydan çıkarılan dersin anlatının bütününe genellenmesi (partial_story) ele alınmıştır. Kırılma noktası yöntemiyle olayların seyrini değiştiren son gelişme vurgulanmıştır. İlişkisel soyutlamayla anlatıların, içerdikleri ilişkiler üzerinden eşleştirilmesi amaçlanmıştır (Gentner, 1983). Belirli bir hata türü hedeflenmeden yapı bilgisi eklenmesinin etkisini incelemek üzere hedefsiz kontrol koşulu kullanılmıştır. Bilgi bloğunun yalnızca biçiminden kaynaklanabilecek etkiyi ayırmak için, anlatıya ilişkin bilgi içermeyen boş alanlardan oluşan bir nötr biçim kontrolü de hazırlanmış, ancak bu koşul modellerle sınanmamıştır.


### 3.6 Sızıntı Önleme ve Kalite Denetimi

**[3.6-P1]** Yöntemlere girdi olarak yalnızca metin verilmiştir. Doğru yanıtın, soru kimliğinin ve meta verinin yöntemlere aktarılmadığı, yöntem arayüzü (enrich(metin, ayar)) ve kaynak kodu üzerinde yürütülen otomatik testlerle denetlenmiştir. Ön denetimde, eleme deneyinde kullanılacak yedi DDİ yöntemi 400 sorunun tamamına uygulanmıştır. İşleme hatası saptanmamış ve tüm istemlerde anlatı metninin korunduğu doğrulanmıştır. Doğrulama deneyinde ilişkisel soyutlamayla modele sunulan ilişkiler ayrıca bir BDM (Claude) tarafından, seçenekler, doğru yanıt ve model yanıtları gösterilmeden doğru, yanlış veya belirsiz olarak sınıflandırılmıştır. Bu etiketler insan değerlendirmesiyle doğrulanmamıştır.


### 3.7 Deney Tasarımı

**[3.7-P1]** Deneyler aşamalı olarak yürütülmüştür. Her aşamanın raporu onaylandıktan sonra bir sonraki aşamaya geçilmiştir. Karşılaştırmalarda her deney koşulu, aynı soru ve model çiftine ait temel istem koşuluyla eşleştirilmiştir. Aşamaların kapsamı aşağıda açıklanmıştır.


**[3.7-P2]** Temel ölçümde 400 soru altı modele üç istem türüyle yöneltilmiştir. Bunlar özgün istem, adlandırılmış varlık tanıma ve sözcük türü etiketlerini içeren istem (NER) ve bu etiketlere GloVe komşu sözcüklerinin eklendiği istemdir (NER+W2V). BIG-bench’te yalnızca anlatı zenginleştirilmiş, diğer üç veri setinde anlatının ve seçeneklerin zenginleştirildiği iki ayrı koşu yapılmıştır. Böylece her biri 100 soruluk 7 koşuda toplam 12600 yanıt elde edilmiştir (7 koşu × 100 soru × 6 model × 3 istem).


**[3.7-P3]** **Eleme deneyinde** zorluk düzeyine göre katmanlandırılmış 40 soru × 2 pilot model kullanılmıştır. Her veri setinden 2 kolay, 4 orta ve 4 zor soru seçilmiştir. Soru zorluğu, altı modelin ilgili soruda özgün istemle elde ettiği ortalama doğruluk üzerinden belirlenmiştir.


**[3.7-P4]** **Teşhis deneyinde** altı modelin özgün istemle ortalama doğruluğunun %20 veya altında kaldığı 35 soru seçilmiştir. Zor soru kümesi olarak adlandırılan bu kümede 6 modelden yapılandırılmış düşünce zinciriyle yanıt alınmış ve hatalar Claude ile kodlanmıştır.


**[3.7-P5]** **Bağlaç deneylerinde** bağlaç tabanlı yöntemler üç ayrı koşuda zor soru kümesinde değerlendirilmiştir.


**[3.7-P6]** **Geçmiş yanıtların analizinde** ana verideki yanıtlar yeni model çağrısı yapılmadan incelenmiştir. Modeller arası uyuşma, aynı yanlış seçenekte birleşme, sözcüklerin düz anlamına bağlı kalma (literalizm), anlatı öznitelikleri ve istatistiksel güç ele alınmıştır.


**[3.7-P7]** **Zor soru ve dengeli soru deneylerinde** hedefli yöntemler önceden kaydedilen hipotezler doğrultusunda sınanmıştır. İlkinde 35 soruluk zor soru kümesi, ikincisinde daha önce kullanılmamış ve zorluk düzeyine göre dengelenmiş 43 soru kullanılmıştır. Her koşuda temel istem yanıtları, yöntem yanıtlarıyla eşzamanlı olarak yeniden alınmıştır.


**[3.7-P8]** **Doğrulama deneyinde** önceki deneylerde öne çıkan ilişkisel soyutlama, önceden kaydedilen iki hipotez doğrultusunda 152 yeni soruda sınanmıştır.


**[3.7-P9]** **Mekanizma analizlerinde** ilişkisel soyutlamanın nasıl işlediği, yeni model çağrısı yapılmadan mevcut kayıtlar üzerinden incelenmiştir.


**[3.7-P10]** Zor soru, dengeli soru ve doğrulama deneylerinde hipotezler, analiz planı ve karar kuralları her koşudan önce sürüm denetim sistemine kaydedilmiştir (Nosek vd., 2018). Ön kayıtta yer almayan tüm alt grup sonuçları keşifsel bulgular olarak raporlanmıştır.


### 3.8 İstatistiksel Çözümleme

**[3.8-P1]** Her yöntemin temel isteme göre doğruluk farkı (Δ), n eşleştirilmiş gözlem üzerinden yüzde puanı cinsinden hesaplanmıştır.


**[3.8-P2]** Δ = 100 × (1/n) Σ (yᵢᴰ − yᵢᴮ)


**[3.8-P3]** Eşitlikte yᵢᴰ ve yᵢᴮ, i. soru ve model çiftinde sırasıyla yöntemle ve temel istemle elde edilen yanıtın doğruluğunu göstermektedir. Doğru yanıtlar 1, yanlış yanıtlar 0 olarak kodlanmıştır. Aynı soruya ait model yanıtları arasındaki bağımlılığı korumak amacıyla yeniden örnekleme soru düzeyinde yapılmıştır. %95 güven aralıkları, 10000 tekrarlı bootstrap yöntemiyle hesaplanmıştır (Efron, 1979). Farkın istatistiksel anlamlılığı, yanıtın doğruluk durumunun değiştiği uyumsuz çiftler üzerinden kesin McNemar testiyle sınanmıştır (McNemar, 1947). Bu test soru ve model çiftlerini bağımsız kabul ettiğinden, aynı sorunun birden fazla modele yöneltilmesinden doğan bağımlılığı hesaba katmamaktadır. Aynı aşamadaki çoklu karşılaştırmalara Holm düzeltmesi uygulanmıştır (Holm, 1979).


**[3.8-P4]** Gürültü tabanı, aynı istemin aynı modele iki kez gönderildiği çiftler içinde yanıtın değiştiği çiftlerin oranı olarak hesaplanmıştır. Modeller arası uyuşma Fleiss kappa katsayısıyla ölçülmüştür (Fleiss, 1971). Eşleştirilmiş tasarımda %80 güçle saptanabilecek en küçük etki (MDE80) hesaplanmıştır. Doğrulama deneyi için bu değer, ön kayıtta yaklaşık 3.5 puan olarak öngörülmüştür. Tüm analizler betiklerle yürütülmüş ve sonuçlar rapor dosyalarına kaydedilmiştir.


### 3.9 Yapay Zekâ Araçlarının Kullanımı

**[3.9-P1]** Bu tezin hazırlanmasında ve verilerin işlenmesinde üretken yapay zekâ araçlarından yararlanılmıştır. Claude (Anthropic), DDİ yöntemlerinin ve deney altyapısının kodlanmasında, verilerin işlenmesinde, istatistiksel analiz betiklerinin ve şekillerin hazırlanmasında, kaynak taramasında ve tez metninin taslağının oluşturulup düzenlenmesinde kullanılmıştır. ChatGPT’den (OpenAI) dil ve anlatım önerileri için yararlanılmıştır. Deney aşamalarına yazarın onayıyla geçilmiştir.


**[3.9-P2]** Claude ayrıca araştırma verisinin bir bölümünü etiketlemiştir. Teşhis deneyindeki yanıtların hata türleri, zor soruların yanıt anahtarına ilişkin belirsizlikler ve doğrulama deneyinde isteme eklenen ilişkilerin doğruluğu Claude ile kodlanmıştır. Aynı kayıtlar ikinci kodlayıcı olarak ChatGPT ile de etiketlenmiş ve iki kodlama arasındaki uyum Cohen κ katsayısıyla hesaplanmıştır (Cohen, 1960). İkinci kodlama tam kör değildir. ChatGPT önceki kodlamanın toplu sonuçlarını bilmektedir. Claude’un etiketleri ChatGPT’ye ayrıca verilmemiştir, ancak ChatGPT’nin erişebildiği proje deposunda yer almaktadır. Etiketler insan değerlendiriciler tarafından doğrulanmamıştır. Yöntemlerin doğruluk oranları ve temel istemle karşılaştırmaları ise bu etiketlere değil, veri setlerindeki yanıt anahtarlarına dayanmaktadır.


**[3.9-P3]** Bu kullanım, sınanan yöntemlerin çalışma biçiminden ayrıdır. DDİ yöntemleri kural tabanlıdır ve isteme eklenen bilgileri üretken model kullanmadan çıkarır. Tezin içeriğine ilişkin sorumluluk yazara aittir.
