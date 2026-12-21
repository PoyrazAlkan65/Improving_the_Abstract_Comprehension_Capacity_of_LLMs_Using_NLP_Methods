# Tez ana hattı ve bölüm planı (taslak, 2026-12-21; şablona uyarlandı)

**Başlık (kullanıcı):** *Büyük Dil Modellerinin Soyut Konuşma Anlama Yeteneğinin Doğal Dil İşleme Yöntemleri ile İyileştirilmesi*
**Dil:** Türkçe ana metin + Türkçe Özet + İngilizce Abstract
**Kurum:** Van Yüzüncü Yıl Üniversitesi, Fen Bilimleri Enstitüsü, Yapay Zeka ve Robotik ABD · Danışman: Dr. Öğr. Üyesi Taner UÇKAN (tez önerisi sunumuna göre)
**Biçim:** enstitü şablonu `Van_YYU_FBE_Tez_Sablonu_30_10_25(5).docx`. Kurallar: [`02_YAZIM_KURALLARI_OZETI.md`](02_YAZIM_KURALLARI_OZETI.md). Bilgisayardaki ilgili dosyalar: [`01_KAYNAK_ENVANTERI.md`](01_KAYNAK_ENVANTERI.md).
**Bölüm yapısı (şablon):** GİRİŞ · KAYNAK BİLDİRİŞLERİ · MATERYAL VE YÖNTEM · BULGULAR · TARTIŞMA VE SONUÇ · KAYNAKLAR · EKLER · ÖZ GEÇMİŞ. Tablolar "Çizelge" adıyla verilir; ondalık ayırıcı nokta; anlatım edilgen; atıf soyadı–yıl ("vd.").
**Durum:** onay bekliyor. Onaylandıktan sonra bölüm bölüm yazıma geçilecek.

> **Karar bekleyen iki nokta**
> 1. **"Konuşma" mı, "anlatı" mı?** Resmî öneride başlık "Soyut Konuşma", makalede "Soyut Anlatı". Danışmanla karar verilene kadar resmî başlıkla devam edilir; Giriş'te kavram, anlatı metinlerini kapsayacak biçimde tanımlanır. Bütün veri setleri anlatı (hikâye, fabl, analoji) metni. Diyalog ya da konuşma verisi yok. İngilizce çalışma başlığı da *abstract (narrative) comprehension*. Başlık "Soyut **Anlatı** Anlama" olursa içerikle birebir örtüşür. "Konuşma" kalırsa jüri, konuşma/diyalog verisi bekleyebilir.
> 2. **Başlık "iyileştirilmesi" diyor, ana bulgu ise olumsuz.** 32 değerlendirmenin hiçbiri B00'ı anlamlı biçimde geçmedi. Başlık korunabilir: tez, iyileştirmenin *mümkün olup olmadığını* sistematik olarak sınar. Ancak özet, giriş ve sonuç bölümleri bulguyu açıkça söylemeli. Önerilen ana iddia (Yön B): *"Kural tabanlı NLP yapı bilgisinin prompt'a eklenmesi, güçlü LLM'lerin soyut anlatı anlama doğruluğunu ölçülebilir biçimde değiştirmiyor; hatalar sistematik ve yüzey dil özellikleriyle açıklanmıyor."* Bu, "NLP hiçbir koşulda işe yaramaz" iddiası değildir.

---

## Ön kısım
Kapak · iç kapak · kabul ve onay · etik beyan · **ÖZET** · **ABSTRACT** (en az 3 anahtar kelime, alfabetik) · TEŞEKKÜR · İÇİNDEKİLER · ÇİZELGELER LİSTESİ · ŞEKİLLER LİSTESİ · SİMGELER VE KISALTMALAR (alfabetik; B00, Dxx, GA, MDE, McNemar, Holm…) · EKLER DİZİNİ. Etik kurul sayfası çıkarılır (insan katılımcı yok).
*Özet ve Abstract en son yazılacak.*

---

## 1. GİRİŞ
| Alt bölüm | İçerik | Kaynak (repo) |
|---|---|---|
| 1.1 Problem | LLM'ler yüzey okumada güçlü; hikâyeden ders, atasözü ve analoji çıkarmada (soyut anlatı anlama) sistematik hatalar yapıyor | `TEZ_GENEL_DURUM_RAPORU` §0, §2.3 |
| 1.2 Motivasyon | Kural tabanlı, şeffaf, ucuz NLP çıktısı prompt'a eklenerek bu hata giderilebilir mi? | `RESEARCH_METHODOLOGY.md` |
| 1.3 Araştırma soruları | AS1: Genel amaçlı dilbilimsel zenginleştirme (NER, WordNet, bağımlılık, rol, söylem) doğruluğu artırır mı? AS2: Hedefli anlatı yapısı (amaç–sonuç, dönüm noktası, ilişkisel soyutlama) artırır mı? AS3: Hatalar hangi düzeyde (dil yüzeyi / yorum / etiket)? AS4: Gözlenen "kazançlar" gürültü tabanından ayırt edilebilir mi? | — |
| 1.4 Katkılar | (i) 4 benchmark × 6 model temel ölçüm (12.600 yanıt); (ii) 25+ kural tabanlı yöntem; (iii) gürültü tabanı ölçülmüş, ön kayıtlı, bağımsız doğrulamalı değerlendirme protokolü; (iv) ortak hata ve etiket belirsizliği analizi; (v) açık veri ve kod | `Data_export`, repo |
| 1.5 Kapsam ve sınırlar | Yalnız İngilizce, çoktan seçmeli; üretken LLM, RAG ve ince ayar yok | CLAUDE.md kuralları |
| 1.6 Tezin düzeni | Bölüm özetleri | — |

## 2. KAYNAK BİLDİRİŞLERİ
*Danışman kuralı: genelden özele; en az 40 atıf, atıfların çoğu burada. Çekirdek: makalenin `kaynaklar.yaml` dosyasındaki 41 kaynak (bkz. envanter §B), eksikler eklenecek.*
- 2.1 Soyut anlatı anlama: anlatı kavrayışı, ahlaki ders ve atasözü, analojik akıl yürütme; yapı eşleme kuramı (Gentner)
- 2.2 Benchmark'lar: BIG-bench abstract_narrative_understanding, ARN, MORABLES, AnaloBench; bilinen zayıflıklar ve etiket belirsizliği
- 2.3 Büyük dil modelleri ve prompt mühendisliği: sıfır-örnek, düşünce zinciri, yapılandırılmış prompt
- 2.4 NLP çıktısıyla prompt zenginleştirme: NER/POS, WordNet, SRL, söylem ilişkileri (PDTB), bilgi enjeksiyonu; olumlu ve olumsuz bulgular
- 2.5 LLM değerlendirmesinde güvenilirlik: deterministik olmama, ön kayıt, çoklu karşılaştırma, bağımsız tekrar, olumsuz sonuçların değeri
- 2.6 Araştırma boşluğu: güçlü LLM'lerde kural tabanlı yapı bilgisinin etkisini gürültü tabanıyla sınayan sistematik çalışma eksikliği

## 3. MATERYAL VE YÖNTEM
| Alt bölüm | İçerik | Kaynak (repo) |
|---|---|---|
| 3.1 Veri setleri | 4 × 100 soru (seed 42), görev, şık sayısı, MORABLES çeldirici sınıfları; G3 bağımsız 152 soru seçimi | `TEZ_GENEL_DURUM` §2.1, `SAMPLING_STRATEGY.md`, `phaseG3_preregistration_TR.md` |
| 3.2 Modeller ve erişim | 6 tez modeli, pilot modeller, Vercel AI Gateway, tek user mesajı, varsayılan ayarlar | §2.2 |
| 3.3 Deney altyapısı | PostgreSQL, `lab_*` tabloları, önbellek ve istek anahtarı, maliyet kaydı, panel | `docs/`, `tez_deploy` |
| 3.4 Prompt şablonu | B00, C01, blok yerleşimi, -ng varyantları, STRUCT koşulu | `EXPERIMENT_PROTOCOL.md` |
| 3.5 NLP yöntemleri | 4 aile: genel (D04–D10), teşhis sonrası (D11–D12), bağlaç (D13–D16, CDPE), hedefli anlatı (D17–D26, D27 CARA); her biri için girdi → çıktı örneği | `NLP_METHODS.md`, `CDPE.md`, `phaseG_nlp_methods_TR.md`, `lab/nlp/` |
| 3.6 Sızıntı önleme | `enrich(text, config)`, doğru cevap ve ID yok, AST testleri | `tests/test_prompts_leakage.py` |
| 3.7 Deney tasarımı | Fazlar (0, 1, D, E/F, CDPE, G0–G3, PUM), eşleştirilmiş tasarım, zor 35, eşzamanlı B00, ön kayıt, bağımsız doğrulama | `EXPERIMENT_LOG.md`, `phaseG_preregistration_TR.md` |
| 3.8 İstatistik | Δ, soru-kümeli bootstrap, McNemar, Holm, MDE, gürültü tabanı (aynı prompt tekrarı) | `STATISTICAL_ANALYSIS.md`, `phaseG_noise_analysis_TR.md` |
| 3.9 Kalite denetimi | NLP çıktı kalitesi, ilişki denetimi (PUM 01), filtre denetimi (PUM 02) | `phase0_validation.md`, PUM raporları |

## 4. BULGULAR
*Danışman kuralı: yalnız bulgular; yorum ve çıkarım Tartışma'ya.*
| Alt bölüm | İçerik | Ana tablo/şekil |
|---|---|---|
| 4.1 Temel ölçüm | 6 model × 4 benchmark original / NER / NER+W2V | Tablo: model × prompt; şekil: benchmark bazında doğruluk |
| 4.2 Gürültü tabanı | Aynı prompt tekrarında değişim (%3,8–%22,5), zorluk bandına göre | Şekil: zorluk × değişim oranı |
| 4.3 Genel amaçlı yöntemler (Faz 1) | D04–D11, C01, -ng: −5 … −14 puan, anlamlı değil | Orman grafiği (Δ ve GA) |
| 4.4 Zor sorularda teşhis (Faz D) | CoT %6 → %12,4, %78 aynı yanlış; hata türleri S1/S4 | Tablo: hata kodları |
| 4.5 Bağlaç yöntemleri (E/F/CDPE) | 8 değerlendirme, −2,3 … +1,9 | Orman grafiği |
| 4.6 Tarihsel analiz (G0) | Literalizm ve 14 öznitelik desteklenmedi; aynı çeldiricide birleşme 0,87–0,90 | Tablo |
| 4.7 Hedefli yöntemler (G1, G2) | Ön kayıtlı; H1 (D25) desteklenmedi; D22 G2'de +2,3 | Orman grafiği |
| 4.8 Bağımsız doğrulama (G3) | D22 +0,4 [−1,5, 2,4]; MORABLES 0,0; uygulanan ve fallback alt kümeleri | Tablo + şekil |
| 4.9 Mekanizma analizi (PUM 01–02) | 154 ilişkinin 65'i yanlış; kazanç 300007'ye bağlı; D27 filtre denetimi; ayrıştırma ve gerekçe çelişkileri | Tablo: ilişki doğruluğu × geçiş |
| 4.10 Toplu özet | 32 değerlendirme, 0 anlamlı | Tek orman grafiği (bütün yöntemler) |

## 5. TARTIŞMA VE SONUÇ
*Şablonda tek bölüm. 5.1–5.6 tartışma; 5.7 sonuç (≤ 1 sayfa, özelden genele).*

- 5.1 Neden hiçbir yöntem işe yaramadı: güçlü modeller bilgiyi zaten çıkarıyor; hatalar yorum düzeyinde; bilgi vermek akıl yürütmeyi değiştirmiyor (`TEZ_GENEL_DURUM` §6.3)
- 5.2 Yanıltıcı "kazançlar": ortalamaya dönüş, taban/tavan asimetrisi, kazananın laneti (§6.1–6.2)
- 5.3 Etiket belirsizliği ve benchmark kalitesi (Yön C alt bölümü; insan denetimi tamamlanırsa güçlenir)
- 5.4 Literatürle karşılaştırma
- 5.5 Geçerlilik tehditleri ve sınırlılıklar (§8): 3 model, spaCy küçük model, zor 35 yeniden kullanımı, tek denetçi, model sürümü kaydı yok
- 5.6 Yöntemsel dersler: LLM değerlendirmesinde gürültü tabanı ve ön kaydın gerekliliği

- 5.7 Sonuç ve öneriler: araştırma sorularına tek tek cevap; katkılar; gelecek çalışmalar (öğrenilmiş çözümleyiciler, açık uçlu görevler, insan etiketli benchmark, B00/F01/D27C biçim kontrol deneyi).

## KAYNAKLAR · EKLER · ÖZ GEÇMİŞ
- Ek A: Bütün yöntemlerin prompt örnekleri
- Ek B: Ön kayıt belgeleri (SHA ile)
- Ek C: Faz bazında çağrı ve maliyet tablosu ($16,90 / 4.828 çağrı)
- Ek D: Veri sözlüğü ve yeniden üretim (`Data_export`)
- Ek E: Etiket denetimi örnekleri

---

## Yazımdan önce/sırasında eksik kanıt
| Eksik | Etkilediği bölüm | Maliyet | Gerekli mi? |
|---|---|---|---|
| Literatür: 41 kaynak hazır (makale), eksikler (veri setleri, Gentner, PDTB, SRL, WordNet, Holm, LLM gürültüsü) | 2, 5.4 | Zaman | **Evet** |
| İnsan etiket denetimi (zor 35; `phaseD_etiket_denetimi_TR.md`) | 4.6, 5.3 | Zaman (kullanıcı) | Yön C alt bölümü için evet |
| İnsan ilişki denetimi (`d27_relations_v1.csv`, `d22_g3_relations.csv`) | 4.9 | Zaman (kullanıcı) | Hayır; şimdilik "LLM ön etiketi" diye raporlanır |
| B00/F01/D27C deneyi (≈ $1,88, onay gerekli) | 4.9, 6 | Ücretli | Hayır; gelecek çalışma olarak yazılabilir |
| Şekiller (orman grafikleri, gürültü şekli) | 4 | $0 (DB'den) | Evet |
| Zorluk-koşullu beklenen Δ simülasyonu (ortalamaya dönüş kanıtı) | 5.2 | $0 | Önerilir |

## Önerilen yazım sırası
1. Bölüm 3 (Yöntem): en hazır kısım
2. Bölüm 4 (Bulgular) + şekiller
3. Bölüm 2 (Literatür), literatür taramasıyla birlikte
4. Bölüm 5 (Tartışma)
5. Bölüm 1 (Giriş) ve 5.7 (Sonuç)
6. Özet, Abstract, ön kısım, ekler
