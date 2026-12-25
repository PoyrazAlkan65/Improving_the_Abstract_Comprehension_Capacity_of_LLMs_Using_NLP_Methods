# Ekler

6 paragraf, 189 kelime. Kaynak: `Tez_Akademik.docx`

## 1. ChatGPT istemi

```text
Sen Türkçe akademik yazım konusunda deneyimli bir tez editörüsün. Aşağıda bir yüksek lisans tezinin "Ekler" bölümü var.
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
- İngilizce istem örneklerini aynen bırak; bunlar deneyde kullanılan özgün metinlerdir.
- Yalnız Türkçe açıklama cümleleri için öneri ver.
```

## 2. Mevcut metin

### EKLER

#### Ek 1. Temel istem ve ilişkisel soyutlama örneği

**[EKLER-P1]** Aşağıda BIG-bench görevinden seçilen bir soru için temel istemin tam metni verilmiştir. İlişkisel soyutlama koşulunda aynı metne, seçenekler ile yanıt talimatı arasına bir ilişki bloğu eklenmiştir. Bu örnekte otomatik olarak çıkarılan ilişki anlatıyı doğru yansıtmamaktadır. Çıkarılan bilgilerin hata içerebileceği istemde de belirtilmiştir.

    Abstract Narrative Understanding Test

    Below is an abstract narrative. Read it carefully and choose the option from the five multiple-choice answers that best represents the underlying meaning of the narrative.

    Narrative:

    """

    A man died in a car accident on the beltway. It was a quick death that occurred on impact. After the police cleared the scene of the accident, they found the next of kin contacts in the man's wallet and promptly called them even though they dreaded the process.

    """

    Which of the following interpretations best represents the meaning of this narrative?

    A) Live for today for tomorrow never comes

    B) Don't shoot the messenger

    C) Dead men tell no tales

    D) Bad news travels fast

    E) Don't meet troubles half-way

    Respond with only the letter of the correct option (A, B, C, D or E), in exactly this format:

    Answer: <letter>

**[EKLER-P2]** Aşağıda ilişkisel soyutlamayla çıkarılan ilişki bloğu verilmiştir. Bu blok yalnızca bu yöntemin isteminde, yanıt talimatından hemen önce yer almıştır.

    Additional linguistic structure (automatically extracted from the narrative by NLP tools; it may contain errors):

    GAIN(they, ENTITY_1)

    Arguments: ENTITY_1 = next

#### Ek 2. Veri, kod ve yeniden üretim

**[EKLER-P3]** Çalışmada kullanılan kodlara, istemlere, model yanıtlarına ve raporlara github.com/PoyrazAlkan65/Improving_the_Abstract_Comprehension_Capacity_of_LLMs_Using_NLP_Methods adresindeki açık depodan erişilebilir.

**[EKLER-P4]** Data_export klasöründe veri tabanındaki tüm tablolar Excel biçiminde, veri sözlüğüyle (README_VERI_SOZLUGU.md) birlikte sunulmuştur. Klasörde ana havuzdaki 400 soru, bağımsız doğrulamada kullanılan 152 soru ve ana verideki 12600 yanıt yer almaktadır. Deney sonuçları 4828 çağrıya ait istem özeti, yanıt ve belirteç kullanımı bilgilerini içermektedir. İstem metinleri, zenginleştirme çıktıları, örneklem manifestleri ile yöntem ve model kayıtları da aynı klasördedir.

**[EKLER-P5]** Deney raporları ve ön kayıt belgeleri docs/reports klasöründe yer almaktadır. Tezdeki şekilleri ve Word belgesini oluşturmak için kullanılan betikler docs/tez/scripts klasöründedir. Tüm testler uygulama programlama arayüzü (API) çağrısı yapılmadan çalıştırılabilir.

#### Ek 3. Yöntem ve deney adlarının kod deposundaki karşılıkları

**[EKLER-P6]** Tezde yöntemler ve deneyler açıklayıcı adlarla anılmıştır. Kod deposunda, veri tabanında ve ön kayıt belgelerinde ise kısa kimlikler kullanılmaktadır. Kayıtların izlenebilmesi için bu kimlikler değiştirilmemiş, karşılıkları aşağıda verilmiştir.

| Yöntem adı | Kod |
| --- | --- |
| Özgün istem; NER; NER+W2V | D01; D02; D03 |
| Temel istem | B00 |
| Rehber cümle kontrolü | C01 |
| Üst kavram | D04 |
| Anlam ayrımı | D05 |
| Bağımlılık | D06 |
| Kural tabanlı rol | D07-rb |
| Söylem ilişkisi | D08 |
| Seçici birleşim; yoğun birleşim | D09; D10 |
| Dönüm noktası | D11 |
| Bağlaç NER; bağlaç NER+W2V | D13; D14 |
| Bağlaç eş anlamlısı; eş anlamlı seçenek önceliği | D15; D16 |
| Bağlaç çözümleme: temel, açıklamalı, genişletilmiş | CDPE_V1_MINIMAL, _SEMANTIC, _EXTENDED |
| Amaç–sonuç; kırılma noktası; durum geçişi | D18; D19; D21 |
| İlişkisel soyutlama | D22 |
| Hedefsiz kontrol; uyarlanabilir yönlendirme | D24; D25 |
| Süzgeçli ilişkisel soyutlama (ilk sürüm; adaylar) | D27; D27v11, D27v11-sal, D27v11-sr |
| Nötr biçim kontrolü | F01 |
| Düşünce zinciri (teşhis) | X01 |
| Rehbersiz varyant | -ng eki |

| Deney adı | Koddaki aşama |
| --- | --- |
| Ön denetim | Faz 0 |
| Eleme deneyi | Faz 1, Faz 1b, B00 tekrarı, D11 pilotu |
| Teşhis deneyi | Faz D |
| Bağlaç deneyleri (1., 2. ve 3. koşu) | Faz E; D15/D16 koşusu (Faz F); CDPE koşusu |
| Geçmiş yanıtların analizi | Faz G0, G6 |
| Zor soru deneyi | Faz G1 |
| Dengeli soru deneyi | Faz G2 |
| Doğrulama deneyi | Faz G3 |
| Mekanizma analizleri | PUM 01, PUM 02 |

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| EKLER-P4 | 400, 152, 12600, 4828 | – |

## 4. Benim metnim

### EKLER

**[EKLER-P1]** Aşağıda BIG-bench görevinden seçilen bir soru için temel istemin tam metni verilmiştir. İlişkisel soyutlama koşulunda aynı metne, seçenekler ile yanıt talimatı arasına bir ilişki bloğu eklenmiştir. Bu örnekte otomatik olarak çıkarılan ilişki anlatıyı doğru yansıtmamaktadır. Çıkarılan bilgilerin hata içerebileceği istemde de belirtilmiştir.


**[EKLER-P2]** Aşağıda ilişkisel soyutlamayla çıkarılan ilişki bloğu verilmiştir. Bu blok yalnızca bu yöntemin isteminde, yanıt talimatından hemen önce yer almıştır.


**[EKLER-P3]** Çalışmada kullanılan kodlara, istemlere, model yanıtlarına ve raporlara github.com/PoyrazAlkan65/Improving_the_Abstract_Comprehension_Capacity_of_LLMs_Using_NLP_Methods adresindeki açık depodan erişilebilir.


**[EKLER-P4]** Data_export klasöründe veri tabanındaki tüm tablolar Excel biçiminde, veri sözlüğüyle (README_VERI_SOZLUGU.md) birlikte sunulmuştur. Klasörde ana havuzdaki 400 soru, bağımsız doğrulamada kullanılan 152 soru ve ana verideki 12600 yanıt yer almaktadır. Deney sonuçları 4828 çağrıya ait istem özeti, yanıt ve belirteç kullanımı bilgilerini içermektedir. İstem metinleri, zenginleştirme çıktıları, örneklem manifestleri ile yöntem ve model kayıtları da aynı klasördedir.


**[EKLER-P5]** Deney raporları ve ön kayıt belgeleri docs/reports klasöründe yer almaktadır. Tezdeki şekilleri ve Word belgesini oluşturmak için kullanılan betikler docs/tez/scripts klasöründedir. Tüm testler uygulama programlama arayüzü (API) çağrısı yapılmadan çalıştırılabilir.


**[EKLER-P6]** Tezde yöntemler ve deneyler açıklayıcı adlarla anılmıştır. Kod deposunda, veri tabanında ve ön kayıt belgelerinde ise kısa kimlikler kullanılmaktadır. Kayıtların izlenebilmesi için bu kimlikler değiştirilmemiş, karşılıkları aşağıda verilmiştir.
