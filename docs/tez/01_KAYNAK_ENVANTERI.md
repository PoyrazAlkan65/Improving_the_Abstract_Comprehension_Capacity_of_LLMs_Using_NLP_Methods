# Tez kaynak envanteri: bilgisayardaki tezle ilgili dosyalar (2026-12-21)

Tarama yalnız okuma amaçlıydı. Taranan yerler: Masaüstü, Belgeler, İndirilenler, OneDrive, WPS Cloud ve `G:\Drive'ım`.

**Bu repo herkese açık (public).** Bu yüzden aşağıdaki dosyaların kendisi repoya kopyalanmadı; burada yalnız yolları ve açıklamaları var. Kısaltmalar: `~` = `C:\Users\p`, `G:` = `G:\Drive'ım`.

## A. Resmî ve enstitü belgeleri (yazımı doğrudan belirler)
| Yol | İçerik | Kullanım |
|---|---|---|
| `~\Desktop\Van_YYU_FBE_Tez_Sablonu_30_10_25(5).docx` | Enstitü tez şablonu | Tezin Word dosyası bu şablondan üretilecek. Kurallar: [`02_YAZIM_KURALLARI_OZETI.md`](02_YAZIM_KURALLARI_OZETI.md) |
| `~\Desktop\Tez_Yazim_Kurallari(1).pdf` | Tez Yazım Kılavuzu (Van YYÜ FBE, 2023) | Özetlendi: `02_…` |
| `~\Desktop\Buyuk-Dil-Modellerinin-Soyut-Konusma-Anlama-Yeteneginin-Dogal-Dil-Isleme-Yontemleri-ile-Iyilestirilm.pdf` | Tez önerisi sunumu. Başlık, amaç, yöntem taslağı; danışman Dr. Öğr. Üyesi Taner UÇKAN | Kapak bilgileri ve Giriş'teki amaç ifadesi. Kopyaları: `~\Desktop\2Buyuk…pdf`, `3Buyuk…pdf`, `~\Documents\Buyuk…pdf`, `G:\makale-BuyukDilModelleri\Buyuk…pdf`, `~\Desktop\yapayzekasunumlar\Buyuk…(.pptx, 2.pptx, 3.pptx, .pdf, 2.pdf)` |
| `~\Documents\tezli_yuksek_lisans_el_karti.pdf` | YL el kartı (taranmış, metin çıkmıyor) | Süreç takvimi için kullanıcı bakacak |
| `~\Documents\Basvuru+Formu+Genel+(TAP,KAP,ÇAP,KBP,ÖNAP,TEZ)++(7) (1).docx` (+ `~\Downloads\` kopyaları) | BAP proje başvuru formu (boş) | Destek alındıysa kapaktaki proje satırı doldurulur, yoksa silinir |

## B. Önceki yazılı çalışma (metin ve kaynakça yeniden kullanılabilir)
| Yol | İçerik | Kullanım |
|---|---|---|
| `G:\makale-BuyukDilModelleri\` | Makale projesi (Alkan ve Uçkan, 2026): `makale.md` (Öz, Giriş, Alanyazın, Yöntem, Bulgular, Tartışma), `kaynaklar.yaml` (**41 kaynak**), `veriler.yaml`, `figures\` (5 şekil), `cikti\makale-v1.docx/pdf`, son sürüm `makale_2026-10-18_2146.docx` | **Taslak, gönderilmedi** (kullanıcı): metin teze aktarılabilir. Aktarılmadan önce ayıklanacak bkz. §F |
| `~\Desktop\Büyük_Dil_Modellerinde_Soyut_Anlatı_Anlamanın_Doğal_Dil_İşleme_Tabanlı_Girdi_Optimizasyonu_ile_İyileştirilmesi.docx/.pdf`, `~\Desktop\poyraz_makale_v1.pdf`, `~\Documents\makale_2026-10-18_2146.docx` | Aynı makalenin kopyaları | Kaynak: `G:\makale-BuyukDilModelleri\` |
| `~\Desktop\makale_notlar.txt` | Danışmanın yazım kuralları (bölüm içerikleri, ≥ 40 atıf, Bulgular'da yorum yok, Sonuç ≤ 1 sayfa) | `02_…` §7 |
| `~\Desktop\_baglacCamScanner 14.11.2026 13.08.pdf` | Taranmış not (bağlaç; muhtemelen danışmanın D15/D16 önerisi) | Metin çıkmıyor; görsel olarak okunmalı. Yöntem bölümünde D15/D16'nın gerekçesi için |

### Makaledeki 41 kaynak (`kaynaklar.yaml`), konularına göre
- **Benchmark ve değerlendirme:** srivastava2023 (BIG-bench), suzgun2023, zhou2025, akhtar2026
- **Dil modellerinin tarihi:** bengio2003, collobert2008, mikolov2013, pennington2014 (GloVe), sutskever2014, bahdanau2015, devlin2019, liuy2019, raffel2020, brown2020, kaplan2020, hoffmann2022, bommasani2021, bender2021
- **Akıl yürütme ve prompt:** wei2022a, wei2022b (CoT), kojima2022, wang2023, yao2023
- **Sağduyu ve anlatı:** levesque2012, mostafazadeh2016, talmor2019, zellers2019, sap2019, zhu2023 (narrative understanding)
- **Mecaz:** lakoff1980, shutova2010, ichien2024
- **Klasik NLP:** toutanova2003, manning2014, liub2021 (dış bilgiyle zenginleştirme)
- **İstatistik:** mcnemar1947, efron1979
- **Benzerlik araması (tezde büyük olasılıkla kullanılmayacak):** malkov2020, reimers2019, johnson2021, carbonell1998

**Eksik ve eklenmesi gereken kaynaklar:**
- Veri setleri: ARN, MORABLES, AnaloBench.
- Analoji ve ilişki: Gentner (yapı eşleme kuramı).
- Dilbilimsel kaynaklar ve araçlar: PDTB (söylem ilişkileri), SRL / PropBank, WordNet (Miller), Lesk, spaCy.
- İstatistik ve değerlendirme: Holm, LLM değerlendirmesinde deterministik olmama ve gürültü, ön kayıt.
- Prompt'a NLP çıktısı ekleme çalışmaları.

## C. Veri ve erken deneyler
| Yol | İçerik |
|---|---|
| `~\Desktop\ARN\`, `~\Desktop\AnaloBench\` (8 csv), `~\Desktop\morables\` (MCQA, Binary, varyantlar), `~\Desktop\abstract_understanding_100.json`, `~\Documents\AnaloBench-T1-Full-S10.csv` | Ham veri setleri (repoda da var: `ARN/`, `AnaloBench/`, `morables/`) |
| `G:\Colab Notebooks\TEZ.ipynb`, `promptNER_W2V.ipynb`, `CHATGPT_promptNER_W2V.ipynb`, `W2V.ipynb`, `processor.py`, sonuç dosyaları `2025-04-21…2026-02-12*.xlsx`, `sorular.xlsx` | İlk NER/W2V deneyleri (2025-04 → 2026-02). Yöntem bölümünde "çalışmanın gelişimi" kısmı için |
| `G:\2026TEZ\tez2026.ipynb`, `task.json` | 2026 başı deney defteri |
| `G:\Colab Notebooks\BIG-bench\docs\paper\BIG-bench.bib` | BIG-bench'in resmî kaynakça girdisi |
| `~\Desktop\tez_sonuclari.xlsx`, `tez_sonuclar_i.xlsx`, `tez_tum_veri_2026-12-02.xlsx`, `~\Documents\tez_tum_veri_2026-12-03.xlsx` | Eski dökümler; güncel hâli repodaki `Data_export/` |

## D. Şekil adayları
| Yol | Önerilen yer |
|---|---|
| `G:\süreçTEz.drawio` (örneklem seç → LLM'e sor → doğru mu akışı) | Materyal ve Yöntem: deney akış şeması (güncellenip yeniden çizilecek) |
| `G:\BIG-Bench-soyut anlama başarım yükselişi.drawio` | Kaynak Bildirişleri: BIG-bench'te model başarımının zaman içinde artışı |
| `~\Desktop\İlk-Bakış-Tez-Panel.png`, `Genel-Bakış-Tez-Panel.png`, `Sorgular-Tez-Panel.png` | Materyal ve Yöntem: deney altyapısı ve panel |
| `G:\makale-BuyukDilModelleri\figures\` (model karşılaştırma, koşul etkisi, zorluk katmanı) | Bulgular: temel ölçüm (verisi güncellenerek) |
| `~\Desktop\yapayzekasunumlar\` (Soyut Anlatı Anlama ve BDM, Transformer Mimarisi, Prompt Engineering, Çıkarımsal Metin Özetleme) | Kaynak Bildirişleri için arka plan anlatımı |

## E. İlgisiz bulunanlar (dışarıda bırakıldı)
- `G:\TEZ\`: görüntü işleme ve keramik, eski çalışma.
- `G:\Tez (1)\`: PBO-MediaStudio.
- `G:\Seminer.pptx`: 2019, insan–robot etkileşimi.
- `~\Downloads\Hayrullah Temel Tez Öneri Formu.docx`: başka bir kişinin formu.
- `G:\Ahmet Emin Baktır Tez.pdf`: başka bir kişinin tezi; taranmış. Yalnız biçim örneği olarak bakılabilir.

## F. Makaleden teze aktarırken dikkat
Makale tezin **erken bir aşamasını** anlatıyor (2026-10). Tezin güncel bulgularıyla şu farkları var:
1. **Çerçeve:** Makale "girdi optimizasyonu ile iyileştirme" ve enerji/maliyet verimliliği çerçevesinde yazılmış. Tezin güncel bulgusu, 32 değerlendirmede B00'ın anlamlı biçimde geçilmemesi. İyileşme iddiası aktarılmaz.
2. **HNSW yakın kavram seçimi:** Lab yöntemlerinde yok. Ya erken deney olarak anılır ya da çıkarılır.
3. **Sayılar:** Makaledeki bulgular eski BIG-bench/NER-W2V koşularından. Tezde her sayı repodaki güncel rapordan alınır (`docs/reports/TEZ_GENEL_DURUM_RAPORU_2026-12-20.md` ve sonrası).
4. **Ondalık ayırıcı:** Kılavuz nokta istiyor.

## G. Açık kararlar
| Karar | Varsayılan | Kim |
|---|---|---|
| Başlıkta "Konuşma" mı, "Anlatı" mı? Resmî öneri: *Soyut Konuşma Anlama*; makale: *Soyut Anlatı* | Resmî başlıkla devam; Giriş'te kavram, anlatı metinlerini kapsayacak biçimde tanımlanır | Kullanıcı + danışman |
| Proje desteği (BAP/TÜBİTAK) var mı? | Kapaktaki satır silinir | Kullanıcı |
| Etik kurul belgesi | Gerekmiyor (insan katılımcı yok), sayfa çıkarılır | Kullanıcı |
| Kaynak yönetimi: Mendeley mi, `kaynaklar.yaml`'dan dönüşüm mü? | `kaynaklar.yaml` genişletilir, enstitü stiline göre üretilir | Kullanıcı |
| `_baglacCamScanner` notunun içeriği | Görsel olarak okunacak | Claude (kullanıcı onayıyla) |
