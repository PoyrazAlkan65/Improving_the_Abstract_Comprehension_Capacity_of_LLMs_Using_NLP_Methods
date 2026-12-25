# Tez incelemesi için yapay zekâ ön etiketleri

25 Aralık 2026 · ChatGPT · [Kaynak sürüm](https://github.com/PoyrazAlkan65/Improving_the_Abstract_Comprehension_Capacity_of_LLMs_Using_NLP_Methods/commit/bd205e4e88bdca3105c7409639a09a1253a7a8da)

Bu kayıtlar insan doğrulaması veya tez yazarının kişisel kararı olarak kullanılamaz. Bağımsız insan değerlendirmesi yapacak kişilerin etiketlemeden önce bu sonuçları görmemesi gerekir. Özgün inceleme formları ve insan kararları değiştirilmemiştir.

## Hata türleri

[35 soru ve gerekçeleri](sorular.csv) · [210 yanıt](yanitlar.csv) · [Birleşik JSON](hata_turu_ai.json)

[Hata türü formundaki](../hata_turu_inceleme.html) İngilizce anlatılar ve seçenekler üzerinden ilk seçimler, anahtar ve model yanıtları karşılaştırılmadan önce kaydedildi. Uzun örneklerde metin kesitlerinden yararlanıldı. Sonraki aşamada seçenekler ve model gerekçeleri anahtarla karşılaştırıldı. Önceki çalışmanın toplu sonuçları bilindiğinden tam körlük iddiası yoktur.

| Anahtar değerlendirmesi | Soru |
|---|---:|
| Doğru | 3 |
| Tartışmalı | 26 |
| Yanlış | 4 |
| Emin değilim | 2 |

Yanıtların 26’sı anahtarla eşleşti. Üçünde geçerli seçenek bulunmadı. Bu 29 kayıtta kod alanı boş bırakıldı. Diğer 181 kayıt için aşağıdaki dağılım elde edildi.

| Kod | Karar | Yanıt |
|---|---|---:|
| S1 | Anlatının özü yanlış ya da eksik çıkarılmış | 8 |
| S2 | Anahtardaki seçeneğin anlamı yanlış yorumlanmış | 1 |
| S3 | Yüzeysel eşleme yapılmış | 2 |
| S4 | Anahtardaki seçeneğin uygunluğu kabul edilip başka seçenek tercih edilmiş | 6 |
| S5 | Seçilen yanıt en az anahtardaki kadar savunulabilir | 157 |
| ? | Hata türü belirsiz | 7 |

S5 kararı anahtarın hatalı olduğunu kanıtlamaz. Aynı sorudaki birden çok model benzer gerekçeler sunabildiğinden 157 yanıt bağımsız soru sayısı gibi yorumlanamaz. Bu inceleme düşük doğrulukla seçilmiş sorularla sınırlıdır.

## D22 ilişkileri

[154 ilişki ve gerekçeleri](iliskiler.csv) · [JSON](iliski_ai.json)

[İlişki formundaki](../iliski_inceleme.html) 82 anlatı için [denetim kuralları](../../../../2026_Tez/lab/pum/annotations/AUDIT_RULES_v1.md) esas alındı. Kaynak alanı formdaki ilgili ifadeyi içerir. İlişkinin anlamı ile olayın anlatıdaki önemi ayrı ayrı değerlendirildi.

| Anlam | Merkezi | İkincil | İlgisiz | Toplam |
|---|---:|---:|---:|---:|
| doğru | 45 | 20 | 0 | 65 |
| yanlış | 49 | 27 | 1 | 77 |
| belirsiz | 8 | 4 | 0 | 12 |
| Toplam | 102 | 51 | 1 | 154 |

Belirsiz ilişkiler doğru sayılmadı. Yanlış ve belirsiz ilişkilerde tek birincil hata kodu kullanıldı. Sonuçlar model doğruluğundaki değişimle birleştirilmedi.

## Kullanım

Soru ve yanıt dosyaları `soru_id` üzerinden bağlanır. Yanıtların tekil anahtarı `yanit_id`, ilişkilerin tekil anahtarı `iliski_id` alanıdır. JSON dosyaları, insan incelemesini raporlayan `--oku` komutlarına veya form yedeklerine karışmaması için ayrı bir şema kullanır.
