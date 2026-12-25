# Kaynakça doğrulaması (2026-12-22)

Tezde atıf yapılan 58 kaynak tek tek yayıncı ya da birincil dizin kayıtlarıyla karşılaştırıldı. Kullanılan kaynaklar:
- ACL Anthology `.bib`
- NeurIPS proceedings (sayfa, BibTeX, Metadata.json)
- JMLR, PMLR, AAAI OJS
- OpenReview API
- arXiv API
- Crossref
- PubMed, OpenLibrary, Zenodo

DBLP otomatik erişimi engellediği için kullanılamadı.

Doğrulanmış künyeler `docs/tez/scripts/tez_metin.py` içindeki `DOGRULANMIS` sözlüğündedir. Kaynakça bu sözlükten üretilir.

## Özet

| Durum | Sayı |
|---|---|
| Bulunamayan / uydurma kaynak | 0 |
| İçerik düzeltmesi (başlık, yayın yeri, yıl, yazar adı) | 10 (aşağıdaki tablo) |
| Yazar listesi tamamlanan ("vd." kaldırıldı) | 29 |
| Yalnız DOI/URL ya da yayın yeri tam adı eklenen | 17 |

Bir kaynak birden fazla satırda sayılabilir.

Bu çalışmadan önce, makale kaynakçasındaki `liub2021` (Liu, Xu, Sun 2021, ACM TIST) doğrulanamadığı için tezden çıkarılmıştı.

## İçerik düzeltmeleri

| Anahtar | Eski | Doğrulanmış | Kaynak |
|---|---|---|---|
| akhtar2026 | arXiv ön baskısı | ICML 2026, PMLR 306, 1602–1629 (37 yazar) | https://proceedings.mlr.press/v306/akhtar26a.html |
| zhou2025 | arXiv 2025 | AAAI 2026, 40(41), 35085–35093. Yıl 2026 oldu, metin içi atıf da "Zhou vd., 2026" | https://doi.org/10.1609/aaai.v40i41.40814 |
| wei2022a | arXiv | Transactions on Machine Learning Research (2022) | https://openreview.net/forum?id=yzkSU5zdwD |
| zhu2023 | "…Good at **Tracking** Thoughts? …" | "Are NLP Models Good at **Tracing** Thoughts: An Overview of Narrative Understanding"; 4. yazar He, Y. | https://aclanthology.org/2023.findings-emnlp.677 |
| sap2019 | "SocialIQA" | "Social IQa"; yazarlar Le Bras, R. ve Choi, Y. eklendi | https://aclanthology.org/D19-1454 |
| brown2020, kojima2022 | "… Are …" | Resmî başlıktaki küçük "are" | proceedings.neurips.cc |
| vaswani2017 | "Attention is all you need" | "Attention is All you Need" (NeurIPS başlığı) | proceedings.neurips.cc |
| reimers2019 | "… Using Siamese …" | "… using Siamese …" | https://aclanthology.org/D19-1410 |
| levesque2012 | Levesque, H. | Levesque, H. J.; tam yayın yeri: KR 2012, AAAI Press | aaai.org/ocs KR12/4492 |

Başlık büyük-küçük harf düzeltmeleri de yayıncıdaki biçime göre yapıldı:
- MORABLES → Morables
- ARN, AnaloBench
- Sclar, McNemar, Gildea, Holm, Ioannidis
- spaCy

## Eksik yazar listeleri tamamlananlar

kaynaklar.yaml yalnız ilk üç yazarı tutuyordu, bu yüzden "vd." kullanılmıştı. Artık bütün kaynaklarda yazar listesi tamdır. 20'den fazla yazarlı eserlerde APA 7 kuralı uygulandı: ilk 19 yazar, ardından "…" ve son yazar.

| Yazar sayısı | Kaynaklar |
|---|---|
| 4 | bender2021, bengio2003, devlin2019, mikolov2013, talmor2019, toutanova2003, zhu2023 |
| 5 | kojima2022, sap2019, zellers2019 |
| 6 | manning2014 |
| 7 | button2013, yao2023 |
| 8 | mostafazadeh2016, vaswani2017, wang2023 |
| 9 | raffel2020, wei2022b, ye2024 |
| 10 | kaplan2020, liuy2019 |
| 11 | suzgun2023 |
| 13 | zhou2025 |
| 16 | wei2022a |
| 22 | hoffmann2022 |
| 31 | brown2020 |
| 37 | akhtar2026 |
| 114 | bommasani2021 |
| 450 | srivastava2023 |

## Değişiklik gerekmeyenler

DOI/URL eklenmesi dışında hiçbir alanı değişmeyen kaynaklar:
- bahdanau2015, barnett2005, carbonell1998, collobert2008, efron1979
- fleiss1971, gentner1983, ichien2024, johnson2021, lakoff1980
- malkov2020, miller1995, nosek2018, pennington2014, prasad2008
- sutskever2014, lesk1986

## Düşük güvenli alanlar (danışmanla bakılabilir)

- **levesque2012:** 552–561 sayfa aralığı yayıncı sayfasında yok. Yalnız ikincil kaynaklarda (atıf yapan makaleler) geçiyor.
- **prasad2008:** 2961–2968 sayfa aralığı ACL Anthology'de yok. Edinburgh Üniversitesi araştırma portalından alındı.
- **toutanova2003:** ACL Anthology 252–259 veriyor (tezde bu kullanıldı). ACM DL/Crossref kaydında (DOI 10.3115/1073445.1073478) sayfalar 173–180.
- **lesk1986:** Crossref başlığında alt başlık ("How to tell a pine cone…") yok. Alt başlık makalenin kendisinde bulunuyor; ACM sayfası erişime kapalıydı.
- **srivastava2023:** OpenReview (TMLR) sayfası otomatik erişime kapalıydı. Başlık arXiv biçimiyle yazıldı.
- **hoffmann2022:** arXiv sürümü kullanıldı. NeurIPS 2022'de farklı başlıkla yayımlanmış hâli de var: "An empirical analysis of compute-optimal large language model training", 35, 30016–30030.
- **honnibal2020:** Zenodo kavram DOI'si en yeni sürüme yönleniyor. Kullanılan spaCy sürümü (repoda `requirements`) künyeye eklenebilir.
- **bommasani2021, kaplan2020, liuy2019, mikolov2013:** hakemli sürümleri yok, arXiv olarak bırakıldı. Mikolov'un ICLR 2013 Workshop'ta sunulduğu DBLP'de kayıtlı.

## Ek kaynaklar (2026-12-25)

Yedi kaynak eklendi. Künye ve özetler ACL Anthology, PMLR ve arXiv sayfalarından doğrulandı; tam metinler okunmadı, atıflar yalnız özetlerdeki bulgulara dayanıyor.

| Kaynak | Tezde kullanılan bulgu | Yer |
|---|---|---|
| Jin vd. (2024), NAACL | AMR'yi düşünce zinciri istemine eklemek beş görevde yarardan çok zarar veriyor | 2.5, 5.5 |
| An vd. (2025), ACL (kısa) | Anlamsal çözümlemeyi doğrudan eklemek BDM başarısını düşürüyor, ipuçları artırıyor | 2.5, 5.5 |
| Raut vd. (2025), arXiv | AMR kısa bağlamda çoğunlukla düşürüyor, uzun bağlamda artırabiliyor | 2.5, 5.5 |
| Li ve Peng (2026), ACL | Bağımlılık yapısı diller arası açımlama görevinde yararlı olabiliyor | 2.5 |
| Shi vd. (2023), ICML | İlgisiz bağlam başarıyı belirgin düşürüyor | 2.5 |
| Jiayang vd. (2023), EMNLP | StoryAnalogy: hikâye analojisi BDM'ler için zor | 2.5 |
| Khojasteh vd. (2026), arXiv | BDM ile üretilen soyutlamalar anlatı analojisinde başarıyı artırıyor | 2.5, 5.5 |
| Cohen (1960), Educational and Psychological Measurement | Uyum katsayısı κ (künye Crossref'ten doğrulandı) | 3.9 |
