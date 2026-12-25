# 4. Bulgular (4.10–4.11)

5 paragraf, 385 kelime. Kaynak: `Tez_Akademik.docx`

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
- Yöntem ve deney adları (ör. temel istem, ilişkisel soyutlama, doğrulama deneyi) aynen kalır; eş anlamlısını kullanma.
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

### 4.10 Mekanizma Analizleri: İlişki Denetimi ve Süzgeçli Yöntem

**[4.10-P1]** İlişkisel soyutlamanın isteme eklediği 154 ilişki, doğrulama deneyinin kayıtları üzerinden incelenmiştir. Kör değerlendirmeyi gerçekleştiren dil modeli (Claude), ilişkilerin 75’ini doğru, 65’ini yanlış ve 14’ünü belirsiz olarak sınıflandırmıştır (Şekil 4.11a). Bu incelemede hedef modellerden yeni yanıt alınmamıştır. İkinci kodlayıcı olan ChatGPT 65 ilişkiyi doğru, 77 ilişkiyi yanlış, 12 ilişkiyi belirsiz bulmuştur. İki kodlama arasındaki uyum %83.8’dir (κ = 0.72 [0.61, 0.81]). İlişki etiketleri insan değerlendiriciler tarafından doğrulanmamıştır.

**[4.10-P2]** Dil modelinin tüm ilişkileri yanlış olarak etiketlediği 18 soruda (54 çift) doğruluk farkı +5.6 puandır (4 düzelen, 1 bozulan). Tüm ilişkilerin doğru olarak etiketlendiği 32 soruda (96 çift) ise fark 0.0 puandır (2 düzelen, 2 bozulan) (Şekil 4.11b). İkinci kodlayıcının etiketleri kullanıldığında da benzer bir örüntü gözlenmiştir. Fark, tüm ilişkilerin yanlış bulunduğu 25 soruda (75 çift) +4.0, tümünün doğru bulunduğu 22 soruda (66 çift) 0.0 puandır. Düzelen ve bozulan yanıt sayıları çok küçük olduğundan bu farklardan ilişkilerin doğruluğunun etkisi hakkında sonuç çıkarılamaz. İlişkisel soyutlamayla düzelen 10 yanıtın 7’si ilişki eklenen sorularda, 3’ü ise istemin temel istemle aynı kaldığı sorularda gözlenmiştir. İlişki eklenen sorulardaki 7 düzelmenin 5’inde, isteme eklenen ilişkilerden en az biri yanlış olarak etiketlenmiştir. Llama-4-Scout’un 300007 numaralı soruya temel istemle verdiği yanıtta gerekçe A seçeneğini desteklerken son satırda C seçeneği belirtilmiştir.

> *Şekil 4.11 İlişki denetimi: (a) isteme eklenen ilişkilerin denetim sonucu, (b) ilişki doğruluğuna göre doğruluk farkı*

**[4.10-P3]** Yanlış ilişkileri elemek amacıyla ilişkisel soyutlamaya anlam, rol/kip ve önem süzgeçleri eklenerek süzgeçli ilişkisel soyutlama yöntemi geliştirilmiştir. Aşırı süzmeyi azaltmak için daha sonra yeni aday sürümler hazırlanmıştır. Doğrulama deneyinin kayıtları bu aşamada geliştirme verisi olarak kullanıldığından ön etiketlere dayalı ölçümler bağımsız doğrulama niteliği taşımamaktadır (Şekil 4.12). İlk sürümde doğru ve merkezî ilişkilerin %42’si korunmuş, yanlış ilişkilerin %69’u elenmiştir. Birleşik aday için koruma oranı 0.79 [0.66, 0.91], eleme oranı 0.69 [0.59, 0.80] olarak hesaplanmıştır. Değiştirilmeden korunan yanlış ilişki sayısı 17’den 7’ye düşmüştür. Süzgeçli yöntemin yanıt doğruluğuna etkisi deneysel olarak sınanmamıştır.

> *Şekil 4.12 Süzgeçli yöntemin sürümlerinde (a) doğru ve merkezi ilişkiyi koruma, (b) yanlış ilişkiyi eleme oranı. Dikey çizgiler önceden belirlenen kabul hedefleridir*

**[4.10-P4]** Ham yanıtlar incelendiğinde bir ayrıştırma farkı saptanmıştır. Llama-4-Scout’un 100782 numaralı soruya ilişkisel soyutlamayla verdiği yanıtta resmî kayda B seçeneği geçmiş, yanıtın açıkça belirtildiği son satırda ise A seçeneği yer almıştır. Llama-4-Scout’un yanıtlarında, gerekçenin son paragrafı ile bildirilen seçeneğin çeliştiği 10 durum belirlenmiştir. Resmî yanıt kayıtları değiştirilmemiştir.

### 4.11 Bütün Değerlendirmelerin Karşılaştırılması

**[4.11-P1]** Toplam 32 karşılaştırmada elde edilen doğruluk farkları Şekil 4.13’te ortak bir ölçekte gösterilmiştir. Temel ölçümdeki NER ve NER+W2V karşılaştırmaları farklı bir istem şablonuyla yapıldığından bu sayıya dahil değildir (Bölüm 4.2). Holm düzeltmesinden sonra hiçbir yöntemde temel isteme göre istatistiksel olarak anlamlı bir doğruluk artışı saptanmamıştır. Yöntem gruplarına göre sonuçlar Çizelge 4.6’da özetlenmiştir.

> *Şekil 4.13 Bütün değerlendirmelerde temel isteme göre doğruluk farkı ve %95 güven aralığı (32 değerlendirme)*

> *Çizelge 4.6 Değerlendirme gruplarının özeti*

| Grup | Değerlendirme | En iyi Δ | En kötü Δ | Anlamlı (Holm) |
| --- | --- | --- | --- | --- |
| Genel amaçlı (eleme; kontrol ve rehbersiz biçimler dahil) | 13 | −5.0 | −13.8 | 0 |
| Düşünce zinciri (teşhis) | 1 | +5.2 | — | 0 |
| Bağlaç tabanlı (üç koşu) | 8 | +1.9 | −2.3 | 0 |
| Hedefli (zor soru 6, dengeli soru 3, doğrulama 1) | 10 | +2.3 | −1.9 | 0 |
| Toplam | 32 |  |  | 0 |

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| 4.10-P1 | 154, 75, 65, 14, 4.11, 65, 77, 12, %83.8, 0.72, 0.61, 0.81 | – |
| 4.10-P2 | 18, 54, +5.6, 4, 1, 32, 96, 0.0, 2, 2, 4.11, 25, 75, +4.0, 22, 66, 0.0, 10, 7, 3, 7, 5, 300007 | – |
| 4.10-P3 | 4.12, %42, %69, 0.79, 0.66, 0.91, 0.69, 0.59, 0.80, 17, 7 | – |
| 4.10-P4 | 100782, 10 | – |
| 4.11-P1 | 32, 4.13, 4.2, 4.6 | – |

## 4. Benim metnim

### 4.10 Mekanizma Analizleri: İlişki Denetimi ve Süzgeçli Yöntem

**[4.10-P1]** İlişkisel soyutlamanın isteme eklediği 154 ilişki, doğrulama deneyinin kayıtları üzerinden incelenmiştir. Kör değerlendirmeyi gerçekleştiren dil modeli (Claude), ilişkilerin 75’ini doğru, 65’ini yanlış ve 14’ünü belirsiz olarak sınıflandırmıştır (Şekil 4.11a). Bu incelemede hedef modellerden yeni yanıt alınmamıştır. İkinci kodlayıcı olan ChatGPT 65 ilişkiyi doğru, 77 ilişkiyi yanlış, 12 ilişkiyi belirsiz bulmuştur. İki kodlama arasındaki uyum %83.8’dir (κ = 0.72 [0.61, 0.81]). İlişki etiketleri insan değerlendiriciler tarafından doğrulanmamıştır.


**[4.10-P2]** Dil modelinin tüm ilişkileri yanlış olarak etiketlediği 18 soruda (54 çift) doğruluk farkı +5.6 puandır (4 düzelen, 1 bozulan). Tüm ilişkilerin doğru olarak etiketlendiği 32 soruda (96 çift) ise fark 0.0 puandır (2 düzelen, 2 bozulan) (Şekil 4.11b). İkinci kodlayıcının etiketleri kullanıldığında da benzer bir örüntü gözlenmiştir. Fark, tüm ilişkilerin yanlış bulunduğu 25 soruda (75 çift) +4.0, tümünün doğru bulunduğu 22 soruda (66 çift) 0.0 puandır. Düzelen ve bozulan yanıt sayıları çok küçük olduğundan bu farklardan ilişkilerin doğruluğunun etkisi hakkında sonuç çıkarılamaz. İlişkisel soyutlamayla düzelen 10 yanıtın 7’si ilişki eklenen sorularda, 3’ü ise istemin temel istemle aynı kaldığı sorularda gözlenmiştir. İlişki eklenen sorulardaki 7 düzelmenin 5’inde, isteme eklenen ilişkilerden en az biri yanlış olarak etiketlenmiştir. Llama-4-Scout’un 300007 numaralı soruya temel istemle verdiği yanıtta gerekçe A seçeneğini desteklerken son satırda C seçeneği belirtilmiştir.


**[4.10-P3]** Yanlış ilişkileri elemek amacıyla ilişkisel soyutlamaya anlam, rol/kip ve önem süzgeçleri eklenerek süzgeçli ilişkisel soyutlama yöntemi geliştirilmiştir. Aşırı süzmeyi azaltmak için daha sonra yeni aday sürümler hazırlanmıştır. Doğrulama deneyinin kayıtları bu aşamada geliştirme verisi olarak kullanıldığından ön etiketlere dayalı ölçümler bağımsız doğrulama niteliği taşımamaktadır (Şekil 4.12). İlk sürümde doğru ve merkezî ilişkilerin %42’si korunmuş, yanlış ilişkilerin %69’u elenmiştir. Birleşik aday için koruma oranı 0.79 [0.66, 0.91], eleme oranı 0.69 [0.59, 0.80] olarak hesaplanmıştır. Değiştirilmeden korunan yanlış ilişki sayısı 17’den 7’ye düşmüştür. Süzgeçli yöntemin yanıt doğruluğuna etkisi deneysel olarak sınanmamıştır.


**[4.10-P4]** Ham yanıtlar incelendiğinde bir ayrıştırma farkı saptanmıştır. Llama-4-Scout’un 100782 numaralı soruya ilişkisel soyutlamayla verdiği yanıtta resmî kayda B seçeneği geçmiş, yanıtın açıkça belirtildiği son satırda ise A seçeneği yer almıştır. Llama-4-Scout’un yanıtlarında, gerekçenin son paragrafı ile bildirilen seçeneğin çeliştiği 10 durum belirlenmiştir. Resmî yanıt kayıtları değiştirilmemiştir.


### 4.11 Bütün Değerlendirmelerin Karşılaştırılması

**[4.11-P1]** Toplam 32 karşılaştırmada elde edilen doğruluk farkları Şekil 4.13’te ortak bir ölçekte gösterilmiştir. Temel ölçümdeki NER ve NER+W2V karşılaştırmaları farklı bir istem şablonuyla yapıldığından bu sayıya dahil değildir (Bölüm 4.2). Holm düzeltmesinden sonra hiçbir yöntemde temel isteme göre istatistiksel olarak anlamlı bir doğruluk artışı saptanmamıştır. Yöntem gruplarına göre sonuçlar Çizelge 4.6’da özetlenmiştir.
