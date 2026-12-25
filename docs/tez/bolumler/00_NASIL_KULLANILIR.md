# Tez dil çalışması: bölüm dosyaları

Her dosya tezin bir parçasıdır ve ChatGPT'ye tek seferde verilebilecek uzunluktadır.

## Çalışma sırası

1. Dosyadaki **1. ChatGPT istemi** ile **2. Mevcut metin** kısımlarını birlikte kopyalayıp yeni bir sohbete yapıştırın.
2. Gelen önerileri okuyun. Katılmadığınız öneriyi uygulamayın.
3. Öneri ekranını kapatıp paragrafı **kendi cümlelerinizle** `4. Benim metnim` altına yazın. Köşeli parantezli kimlikleri (`[5.7-P1]`) silmeyin; metin Word'e bu kimliklerle yerleştirilecek.
4. `3. Korunacak sayılar ve atıflar` listesiyle karşılaştırın.
5. Aşağıdaki çizelgede durumu işaretleyin.

Bir paragrafı değiştirmek istemiyorsanız altına `AYNI` yazın.

## Durum

| Dosya | Bölüm | Kelime | Durum |
|---|---|---|---|
| [01_ozet.md](01_ozet.md) | Özet | 233 | ☐ |
| [02_abstract.md](02_abstract.md) | Abstract | 281 | ☐ |
| [03_giris.md](03_giris.md) | 1. Giriş | 533 | ☐ |
| [04a_kaynak_bildirisleri_2.1-2.3.md](04a_kaynak_bildirisleri_2.1-2.3.md) | 2. Kaynak Bildirişleri (2.1–2.3) | 558 | ☐ |
| [04b_kaynak_bildirisleri_2.4-2.7.md](04b_kaynak_bildirisleri_2.4-2.7.md) | 2. Kaynak Bildirişleri (2.4–2.7) | 861 | ☐ |
| [05a_materyal_yontem_3.1-3.4.md](05a_materyal_yontem_3.1-3.4.md) | 3. Materyal ve Yöntem (3.1–3.4) | 670 | ☐ |
| [05b_materyal_yontem_3.5-3.8.md](05b_materyal_yontem_3.5-3.8.md) | 3. Materyal ve Yöntem (3.5–3.9) | 916 | ☐ |
| [06a_bulgular_4.1-4.3.md](06a_bulgular_4.1-4.3.md) | 4. Bulgular (4.1–4.3) | 466 | ☐ |
| [06b_bulgular_4.4-4.6.md](06b_bulgular_4.4-4.6.md) | 4. Bulgular (4.4–4.6) | 512 | ☐ |
| [06c_bulgular_4.7-4.9.md](06c_bulgular_4.7-4.9.md) | 4. Bulgular (4.7–4.9) | 571 | ☐ |
| [06d_bulgular_4.10-4.11.md](06d_bulgular_4.10-4.11.md) | 4. Bulgular (4.10–4.11) | 324 | ☐ |
| [07a_tartisma_5.1-5.3.md](07a_tartisma_5.1-5.3.md) | 5. Tartışma ve Sonuç (5.1–5.3) | 738 | ☐ |
| [07b_tartisma_5.4-5.5.md](07b_tartisma_5.4-5.5.md) | 5. Tartışma ve Sonuç (5.4–5.5) | 675 | ☐ |
| [07c_tartisma_5.6-5.7.md](07c_tartisma_5.6-5.7.md) | 5. Tartışma ve Sonuç (5.6–5.7) | 528 | ☐ |
| [08_ekler.md](08_ekler.md) | Ekler | 189 | ☐ |

Önerilen sıra: Giriş → Kaynak Bildirişleri → Materyal ve Yöntem → Bulgular → Tartışma ve Sonuç → Ekler. Özet ve Abstract en sona kalmalı, çünkü diğer bölümlerin son hâlini özetler.

## Dikkat

- ChatGPT'nin önerdiği yeni kaynağı veya sayıyı kullanmayın. Kaynakça ayrıca doğrulandı (`../03_KAYNAKCA_DOGRULAMA.md`).
- KAYNAKLAR, kapak, onay sayfaları ve formlar bilerek dışarıda bırakıldı.
- Yapay zekâ kullanımı tezin 3.9 bölümünde beyan edildi. Beyanın biçimi ve yeri için danışmanınıza ve enstitüye danışın.
- `scripts/bolum_md.py` var olan bölüm dosyasının üzerine yazmaz; yazdığınız metin korunur.
