# Yöntem ve deney adları

Tezde ve şekillerde açıklayıcı adlar kullanılır. Kodda, veritabanında, `Data_export/` dosyalarında ve ön kayıt belgelerinde kısa kimlikler kalır.

**Kimlikler neden değiştirilmedi?** Önbellek ve istek anahtarları yöntem kimliğine bağlıdır, `lab_*` kayıtları bu kimliklerle tutulur ve ön kayıtlar bu adlarla commit edilmiştir. Kimlik değişirse kayıtların izlenebilirliği bozulur.

## Yöntemler

| Yöntem adı | Kod |
|---|---|
| Özgün istem; NER; NER+W2V | `D01`; `D02`; `D03` |
| Temel istem | `B00` |
| Rehber cümle kontrolü | `C01` |
| Üst kavram | `D04` |
| Anlam ayrımı | `D05` |
| Bağımlılık | `D06` |
| Kural tabanlı rol | `D07-rb` |
| Söylem ilişkisi | `D08` |
| Seçici birleşim; yoğun birleşim | `D09`; `D10` |
| Dönüm noktası | `D11` |
| Bağlaç NER; bağlaç NER+W2V | `D13`; `D14` |
| Bağlaç eş anlamlısı; eş anlamlı seçenek önceliği | `D15`; `D16` |
| Bağlaç çözümleme: temel, açıklamalı, genişletilmiş | `CDPE_V1_MINIMAL`; `_SEMANTIC`; `_EXTENDED` |
| Amaç–sonuç; kırılma noktası; durum geçişi | `D18`; `D19`; `D21` |
| İlişkisel soyutlama | `D22` |
| Hedefsiz kontrol; uyarlanabilir yönlendirme | `D24`; `D25` |
| Süzgeçli ilişkisel soyutlama (ilk sürüm; adaylar) | `D27`; `D27v11`; `D27v11-sal`; `D27v11-sr` |
| Nötr biçim kontrolü | `F01` |
| Düşünce zinciri (teşhis) | `X01` |
| Rehbersiz varyant | `-ng eki` |

## Deneyler

| Deney adı | Koddaki aşama |
|---|---|
| Ön denetim | Faz 0 |
| Eleme deneyi | Faz 1, Faz 1b, B00 tekrarı, D11 pilotu |
| Teşhis deneyi | Faz D |
| Bağlaç deneyleri (1., 2. ve 3. koşu) | Faz E; D15/D16 koşusu (Faz F); CDPE koşusu |
| Geçmiş yanıtların analizi | Faz G0, G6 |
| Zor soru deneyi | Faz G1 |
| Dengeli soru deneyi | Faz G2 |
| Doğrulama deneyi | Faz G3 |
| Mekanizma analizleri | PUM 01, PUM 02 |

Tezde kullanılmayan kimlikler: D12, D17, D20, D23, D26 (geliştirildi ya da tasarlandı, tezde sonuç olarak raporlanmadı).

Yeni metinde soldaki adları kullanın. Aynı çizelge tezin Ek 3'ündedir.
