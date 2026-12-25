# 4. Bulgular (4.10–4.11)

5 paragraf, 300 kelime. Kaynak: `Tez_Akademik.docx`

## 1. ChatGPT istemi

```text
Sen Türkçe akademik yazım konusunda deneyimli bir tez editörüsün. Aşağıda bir yüksek lisans tezinin "4. Bulgular (4.10–4.11)" bölümü var.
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
- Yalnız sonucu sunan cümleleri koru; yorum içeren cümle görürsen Tartışma'ya taşınması için işaretle.
- Şekil veya çizelgedeki sayıların metinde gereksiz tekrarlandığı yerleri göster.
- Karşılaştırmanın hangi gruplar arasında yapıldığı belirsizse soru olarak yaz.
- İlişki etiketleri bir dil modeline aittir ve insan doğrulaması yoktur; bu çekinceyi zayıflatma.
```

## 2. Mevcut metin

### 4.10 Mekanizma Analizleri: İlişki Denetimi ve D27

**[4.10-P1]** D22’nin isteme eklediği 154 ilişki G3 kayıtları üzerinden incelenmiştir (PUM 01). Kör değerlendirmeyi gerçekleştiren dil modeli, ilişkilerin 75’ini doğru, 65’ini yanlış ve 14’ünü belirsiz olarak sınıflandırmıştır (Şekil 4.11a). Bu incelemede hedef modellerden yeni yanıt alınmamıştır. İlişki etiketleri insan değerlendiriciler tarafından doğrulanmamıştır.

**[4.10-P2]** Dil modelinin tüm ilişkileri yanlış olarak etiketlediği 18 soruda (54 çift) doğruluk farkı +5.6 puandır (4 düzelen, 1 bozulan). Tüm ilişkilerin doğru olarak etiketlendiği 32 soruda (96 çift) ise fark 0.0 puandır (2 düzelen, 2 bozulan) (Şekil 4.11b). D22 ile düzelen 10 yanıtın 7’si ilişki eklenen sorularda, 3’ü ise istemin B00 ile aynı kaldığı sorularda gözlenmiştir. İlişki eklenen sorulardaki 7 düzelmenin 5’inde, isteme eklenen ilişkilerden en az biri yanlış olarak etiketlenmiştir. Llama-4-Scout’un 300007 numaralı soruya B00 ile verdiği yanıtta gerekçe A seçeneğini desteklerken son satırda C seçeneği belirtilmiştir.

> *Şekil 4.11 PUM 01: (a) gönderilen D22 ilişkilerinin denetim sonucu, (b) ilişki doğruluğuna göre G3 etkisi*

**[4.10-P3]** Yanlış ilişkileri elemek amacıyla D22’ye anlam, rol/kip ve önem süzgeçleri eklenerek bağlama duyarlı ilişkisel soyutlama yöntemi (D27) geliştirilmiştir. Aşırı süzmeyi azaltmak için daha sonra 1.1.0 adayları hazırlanmıştır (PUM 02). G3 kayıtları bu aşamada geliştirme verisi olarak kullanıldığından ön etiketlere dayalı ölçümler bağımsız doğrulama niteliği taşımamaktadır (Şekil 4.12). D27 1.0.0 ile doğru ve merkezî ilişkilerin %42’si korunmuş, yanlış ilişkilerin %69’u elenmiştir. Birleşik aday D27v11 için koruma oranı 0.79 [0.66, 0.91], eleme oranı 0.69 [0.59, 0.80] olarak hesaplanmıştır. Değiştirilmeden korunan yanlış ilişki sayısı 17’den 7’ye düşmüştür. D27’nin yanıt doğruluğuna etkisi deneysel olarak sınanmamıştır.

> *Şekil 4.12 PUM 02: D27 varyantlarında (a) doğru ve merkezi ilişkiyi koruma, (b) yanlış ilişkiyi eleme oranı. Dikey çizgiler önceden belirlenen kabul hedefleridir*

**[4.10-P4]** Ham yanıtlar incelendiğinde bir ayrıştırma farkı saptanmıştır. Llama-4-Scout’un 100782 numaralı soruya D22 ile verdiği yanıtta resmî kayda B seçeneği geçmiş, yanıtın açıkça belirtildiği son satırda ise A seçeneği yer almıştır. Llama-4-Scout’un yanıtlarında, gerekçenin son paragrafı ile bildirilen seçeneğin çeliştiği 10 durum belirlenmiştir. Resmî yanıt kayıtları değiştirilmemiştir.

### 4.11 Bütün Değerlendirmelerin Karşılaştırılması

**[4.11-P1]** Toplam 32 karşılaştırmada elde edilen doğruluk farkları Şekil 4.13’te ortak bir ölçekte gösterilmiştir. Holm düzeltmesinden sonra hiçbir yöntemde B00’a göre istatistiksel olarak anlamlı bir doğruluk artışı saptanmamıştır. Yöntem gruplarına göre sonuçlar Çizelge 4.5’te özetlenmiştir.

> *Şekil 4.13 Bütün değerlendirmelerde B00'a göre doğruluk farkı ve %95 güven aralığı (32 değerlendirme)*

> *Çizelge 4.5 Değerlendirme gruplarının özeti*

| Grup | Değerlendirme | En iyi Δ | En kötü Δ | Anlamlı (Holm) |
| --- | --- | --- | --- | --- |
| Faz 1 genel (pilot; C01, -ng ve D11 dahil) | 13 | −5.0 | −13.8 | 0 |
| Faz D düşünce zinciri | 1 | +5.2 | — | 0 |
| Bağlaç (E, D15/D16, CDPE) | 8 | +1.9 | −2.3 | 0 |
| Faz G hedefli (G1 6, G2 3, G3 1) | 10 | +2.3 | −1.9 | 0 |
| Toplam | 32 |  |  | 0 |

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| 4.10-P1 | 154, 01, 75, 65, 14, 4.11 | – |
| 4.10-P2 | 18, 54, +5.6, 4, 1, 32, 96, 0.0, 2, 2, 4.11, 10, 7, 3, 7, 5, 300007 | – |
| 4.10-P3 | 1.1.0, 02, 4.12, 1.0.0, %42, %69, 0.79, 0.66, 0.91, 0.69, 0.59, 0.80, 17, 7 | – |
| 4.10-P4 | 100782, 10 | – |
| 4.11-P1 | 32, 4.13, 4.5 | – |

## 4. Benim metnim

### 4.10 Mekanizma Analizleri: İlişki Denetimi ve D27

**[4.10-P1]** D22’nin isteme eklediği 154 ilişki G3 kayıtları üzerinden incelenmiştir (PUM 01). Kör değerlendirmeyi gerçekleştiren dil modeli, ilişkilerin 75’ini doğru, 65’ini yanlış ve 14’ünü belirsiz olarak sınıflandırmıştır (Şekil 4.11a). Bu incelemede hedef modellerden yeni yanıt alınmamıştır. İlişki etiketleri insan değerlendiriciler tarafından doğrulanmamıştır.


**[4.10-P2]** Dil modelinin tüm ilişkileri yanlış olarak etiketlediği 18 soruda (54 çift) doğruluk farkı +5.6 puandır (4 düzelen, 1 bozulan). Tüm ilişkilerin doğru olarak etiketlendiği 32 soruda (96 çift) ise fark 0.0 puandır (2 düzelen, 2 bozulan) (Şekil 4.11b). D22 ile düzelen 10 yanıtın 7’si ilişki eklenen sorularda, 3’ü ise istemin B00 ile aynı kaldığı sorularda gözlenmiştir. İlişki eklenen sorulardaki 7 düzelmenin 5’inde, isteme eklenen ilişkilerden en az biri yanlış olarak etiketlenmiştir. Llama-4-Scout’un 300007 numaralı soruya B00 ile verdiği yanıtta gerekçe A seçeneğini desteklerken son satırda C seçeneği belirtilmiştir.


**[4.10-P3]** Yanlış ilişkileri elemek amacıyla D22’ye anlam, rol/kip ve önem süzgeçleri eklenerek bağlama duyarlı ilişkisel soyutlama yöntemi (D27) geliştirilmiştir. Aşırı süzmeyi azaltmak için daha sonra 1.1.0 adayları hazırlanmıştır (PUM 02). G3 kayıtları bu aşamada geliştirme verisi olarak kullanıldığından ön etiketlere dayalı ölçümler bağımsız doğrulama niteliği taşımamaktadır (Şekil 4.12). D27 1.0.0 ile doğru ve merkezî ilişkilerin %42’si korunmuş, yanlış ilişkilerin %69’u elenmiştir. Birleşik aday D27v11 için koruma oranı 0.79 [0.66, 0.91], eleme oranı 0.69 [0.59, 0.80] olarak hesaplanmıştır. Değiştirilmeden korunan yanlış ilişki sayısı 17’den 7’ye düşmüştür. D27’nin yanıt doğruluğuna etkisi deneysel olarak sınanmamıştır.


**[4.10-P4]** Ham yanıtlar incelendiğinde bir ayrıştırma farkı saptanmıştır. Llama-4-Scout’un 100782 numaralı soruya D22 ile verdiği yanıtta resmî kayda B seçeneği geçmiş, yanıtın açıkça belirtildiği son satırda ise A seçeneği yer almıştır. Llama-4-Scout’un yanıtlarında, gerekçenin son paragrafı ile bildirilen seçeneğin çeliştiği 10 durum belirlenmiştir. Resmî yanıt kayıtları değiştirilmemiştir.


### 4.11 Bütün Değerlendirmelerin Karşılaştırılması

**[4.11-P1]** Toplam 32 karşılaştırmada elde edilen doğruluk farkları Şekil 4.13’te ortak bir ölçekte gösterilmiştir. Holm düzeltmesinden sonra hiçbir yöntemde B00’a göre istatistiksel olarak anlamlı bir doğruluk artışı saptanmamıştır. Yöntem gruplarına göre sonuçlar Çizelge 4.5’te özetlenmiştir.
