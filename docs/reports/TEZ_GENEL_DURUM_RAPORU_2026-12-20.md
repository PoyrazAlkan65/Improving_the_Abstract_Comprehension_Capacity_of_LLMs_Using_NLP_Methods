# Tez Genel Durum Raporu — Tüm Deneyler, İstatistik ve Yorum (2026-12-20)

> **Bu belge, başka bir yapay zekâya (ör. ChatGPT) tek parça olarak yüklenip bağımsız değerlendirme yaptırmak için hazırlandı.** Kendi içinde tamamdır: tezin amacı, veri, modeller, denenen her yöntem, her deneyin istatistiği, harcama, gözlenen örüntüler ve bunların olası açıklamaları burada. Sayıların kaynağı proje deposundaki raporlar ve PostgreSQL kayıtlarıdır (dosya adları her bölümde verildi). Son bölümde dış değerlendirme için sorular var.

---

## 0. Bir paragrafta durum

Tezin sorusu: *Kural tabanlı (üretken LLM içermeyen) NLP yöntemleriyle prompt'a dilbilimsel bilgi eklemek, güçlü LLM'lerin soyut anlatı anlama (hikâyeden ders/atasözü/analoji çıkarma) başarısını artırır mı?* 2026-12-03 ile 2026-12-19 arasında **8 deney fazında 4.828 ücretli lab çağrısı ($16,90)** yapıldı ve **32 (koşu × yöntem) değerlendirmesi** üretildi. **Hiçbiri, hiçbir şey eklenmemiş temel prompt'u (B00) istatistiksel olarak anlamlı biçimde geçmedi** (Holm düzeltmesi sonrası en küçük p = 0,40). Bazı alt gruplarda görülen kazançlar (pilotta MORABLES, zor sorularda NER/CoT, G2'de D22 MORABLES +10 puan) bağımsız tekrarda kayboldu. En umut verici aday D22, önceden kayıtlı bağımsız 152 soruluk testte **+0,4 puan [−1,5, +2,4]** verdi. Ana bulgu şu: modellerin yanlışları sistematik (aynı yanlış şıkta birleşiyorlar), yüzey dil özellikleriyle açıklanmıyor ve zor soruların önemli bir kısmında etiketin kendisi tartışmalı. Tez yönü kararı bekleniyor; öneri "B: önceden kayıtlı, gürültü tabanı ölçülmüş negatif sonuç + hata analizi".

---

## 1. Kavramlar ve kısaltmalar

| Terim | Anlamı |
|---|---|
| **B00** | Temel prompt (V2 şablonu): hikâye + şıklar + "cevabı harfle ver". Ek bilgi yok. Bütün yöntemler buna göre ölçülür. |
| **C01** | B00 + yalnız bir "rehber cümle" (NLP çıktısı yok). Prompt değişikliğinin etkisini NLP etkisinden ayırmak için. |
| **Dxx** | NLP yöntemi: B00 + "Additional linguistic annotations/structure" bloğu (+ Faz 1'de rehber cümle). |
| **Dxx-ng** | "no guidance": rehber cümle olmadan yalnız annotation bloğu. |
| **Δ (puan)** | Yöntem doğruluğu − B00 doğruluğu, yüzde puanı. Aynı (soru, model) çiftleri eşleştirilerek hesaplanır. |
| **%95 GA** | Soru-kümeli bootstrap güven aralığı (10.000 yeniden örnekleme). GA sıfırı kapsıyorsa etki ayırt edilemez. |
| **McNemar / Holm** | Eşleştirilmiş doğru/yanlış değişimi için kesin test; Holm çoklu karşılaştırma düzeltmesi. |
| **Düzelen / bozulan** | B00'da yanlış, yöntemde doğru (Y→D) / B00'da doğru, yöntemde yanlış (D→Y). |
| **Fallback** | Yöntem hikâyede işleyeceği yapıyı bulamazsa blok boş kalır ve prompt **birebir B00** olur. |
| **Gürültü tabanı** | Aynı prompt'un aynı modele iki kez sorulmasında cevabın değişme oranı (temperature/varsayılan ayarlarda deterministik değil). |
| **MDE80** | %80 güçle saptanabilecek en küçük etki. |
| **Zor 35** | 6 tez modelinin original prompt doğruluğu ≤ %20 olan 35 soru (Faz D/E/CDPE/G1'de kullanıldı). |

---

## 2. Veri, modeller, altyapı

### 2.1 Benchmark'lar (ana veri: 4 × 100 soru, seed 42)

| Benchmark | Görev | Şık | Original doğruluk (6 model ort.) |
|---|---|---|---|
| BIG-bench abstract_narrative_understanding (BB) | Hikâyeye uyan atasözü | 5 | %89,5 |
| ARN (Analogical Reasoning on Narratives) | Hangi hikâye analojik | 2 | %79,9 |
| MORABLES | Fabl → ahlak dersi | 5 | %75,0 |
| AnaloBench (T1-S10) (ANB) | Uzun hikâyede analojik eş | 4 | %71,1 |

MORABLES şıkları çeldirici sınıflı: `partial_story` (hikâyenin bir alt olayından çıkan ders), `based_on_adjectives`, `injected_adjectives`, `similar_characters`.

### 2.2 Modeller

- **Tez modelleri (ana veri, 6):** Claude Opus 4.5, Gemini 2.5 Pro, GPT-5.2, Grok-4.7, DeepSeek-R1, Llama-4-Scout. (BIG-bench'in eski koşusunda Grok-3 de var.)
- **Lab'da maliyet nedeniyle kullanılanlar:** Faz D tüm 6 model; Faz E 5 model (Grok çok pahalı/yavaş olduğu için çıkarıldı); D15/D16, CDPE, Faz G: GPT-5.2, Llama-4-Scout, DeepSeek-R1.
- **Pilot modeller (Faz 1, ucuz):** gpt-6-luna, nemotron-3.5-lightning-free.
- Erişim: Vercel AI Gateway. Sistem prompt'u yok, tek user mesajı, sağlayıcı varsayılan ayarları.

### 2.3 Ana veri (dashboard) — eski NER / NER+W2V deneyi

Tezin başlangıç deneyi: 12.600 cevap (7 koşu × 1.800). Üç prompt türü: `original`, `ner` (spaCy NER/POS etiketleri), `nerw2v` (NER + GloVe komşu kelimeleri). Hedef soru metni ya da şıklar.

| Model | original | NER | NER+W2V |
|---|---|---|---|
| Opus-4.5 | %81,0 | %79,5 | %80,2 |
| Gemini-2.5-Pro | %80,4 | %80,6 | %79,1 |
| GPT-5.2 | %79,9 | %78,9 | %77,9 |
| Grok-4.7 | %78,2 | %78,2 | %78,8 |
| DeepSeek-R1 | %74,7 | %75,1 | %74,9 |
| Llama-4-Scout | %64,2 | %62,0 | %60,3 |

Koşu bazında NER/NER+W2V etkisi −4 ile +0,3 puan arasında. Tek tutarlı örüntü AnaloBench **şık** zenginleştirmesi: NER+W2V %71,7 → %67,7. Yanlışların en benzer çeldiriciye gitme oranı da %41,5 → %46,2'ye çıkıyor. Şıklara eklenen GloVe komşuları yüzey örtüşmesini yapay olarak artırıyor olabilir. **Tez bu noktadan, "daha iyi tasarlanmış NLP bilgisi işe yarar mı?" sorusuyla lab aşamasına (Tez V2/V3) geçti.**

---

## 3. Kronolojik deney özeti ve harcama

| # | Faz / deney | Tarih | Soru × model | Koşullar | Çağrı | Harcama | Sonuç (kısa) |
|---|---|---|---|---|---|---|---|
| 0 | Faz 0 doğrulama | 12-03 | 400 soru, API yok | D04–D10 NLP çıktısı | 0 | $0 | NLP hatası %0, metin korunumu %100 |
| 1 | Faz 1 pilot `P1-…233540` (+durdurulan ilk deneme) | 12-04 | 40 × 2 pilot | B00, C01, D04–D10 | 739 | $0,054 | Hiçbiri B00'ı geçmedi; −5 … −14 puan |
| 2 | Faz 1b `P1-…194509` | 12-04 | 40 × 2 | D04-ng, D05-ng, D07-rb-ng | 240 | $0,017 | Rehber cümleyi çıkarmak kaybı gidermedi |
| 3 | B00 tekrarı `P1-…064336` | 12-05 | 40 × 2 | B00 repeat 1 | 80 | $0,005 | Aynı prompt'ta cevapların %22,5'i değişti |
| 4 | D11 pilotu `P1-…112440` | 12-05 | 40 × 2 | D11, D11-ng | 160 | $0,011 | −10 / −7,5 puan |
| 5 | Faz D teşhis `PD-…` (+kalibrasyon) | 12-05 | zor 35 × 6 | X01 (yapılandırılmış CoT) | 210 | $3,376 | %6 → %12,4 ama %78 aynı yanlış |
| 6 | Faz E bağlaç `PE-…` (kalibrasyon + durdurulan + tam) | 12-06 | zor 35 × 5 | B00, D08-ng, D13-ng, D14-ng | 711 | $5,378 | Hepsi GA içinde, −0,6 … −2,3 |
| 7 | Danışman önerisi D15/D16 `PE-…182430` | 12-06 | zor 35 × 3 | D15-ng, D16-ng | 210 | $0,768 | D15 +1,9 (sonuçsuz), D16 −1,0 |
| 8 | CDPE `PE-…221555` | 12-07 | zor 35 × 3 | 3 CDPE varyantı | 315 | $1,159 | −1 … −1,9 |
| 9 | Faz G0 + G6 (tarihsel analiz, kalite) | 12-19 | API yok | — | 0 | $0 | Literalizm ve öznitelik hipotezleri desteklenmedi |
| 10 | Faz G1 `PG1-…` | 12-19 | zor 35 × 3 | B00 r1, D18, D19, D21, D22, D24, D25 | 735 | $2,357 | Hiçbiri ayrışmadı |
| 11 | Faz G2 `PG2-…` | 12-19 | 43 dengeli × 3 | B00, D18, D22, D25 | 516 | $1,719 | H1 (D25) desteklenmedi; D22 +2,3 (sonuçsuz) |
| 12 | Faz G3 `PG3-…` | 12-19 | 152 bağımsız × 3 | B00, D22 | 912 | $2,060 | D22 doğrulanmadı: +0,4 |
| | **Toplam lab** | | | | **4.828** | **$16,904** | 32 değerlendirme, 0 başarı |

**Bütçe:** başlangıç $0,50 (pilot) → $5 → $10 → $11,50 → $12,75 → $20,75 (her artış kullanıcı onaylı). Harcanan $16,90; kalan $3,85. Ana verinin (12.600 cevap) maliyeti lab'dan önce ve bu tabloda yok.

**Faz bazında:** Faz 1 (pilot, hepsi) $0,087 · Faz D $3,376 · Faz E + D15/16 $6,146 · CDPE $1,159 · Faz G $6,136.

---

## 4. Denenen yöntemlerin tam listesi

Bütün yöntemler deterministik ve yereldir: spaCy `en_core_web_sm`, NLTK WordNet, GloVe, elle yazılmış sözlükler. Üretken LLM, RAG ve fine-tuning yok. Orijinal hikâye değiştirilmez (D17 replace kipi hariç); NLP çıktısı ayrı blokta verilir.

### 4.1 Genel amaçlı (Faz 1)
| Kimlik | Yöntem | Ne ekliyor |
|---|---|---|
| D01–D03 | original / NER / NER+W2V (eski) | Varlık/POS etiketi, GloVe komşu kelimeleri |
| D04 | WordNet hypernym | `apple → edible fruit` (en sık anlam) |
| D05 | Lesk WSD + WordNet | D04 + anlam ayrımı; belirsizse çekimser |
| D06 | Bağımlılık ilişkileri | `predicate="learn": subject=… negation=…` |
| D07-rb | Kural tabanlı anlamsal rol | Agent/Patient/Theme/Recipient/Purpose/Time/Location/Negation |
| D08 | Söylem ilişkisi (açık bağlaç) | `CONTRAST ("but"): Arg1 … Arg2 …` (PDTB'den esinlenme) |
| D09 | SRPE seçici (D07-rb + D08) | En fazla 8 puanlı çerçeve |
| D10 | Yoğun kontrol | D09'un filtresiz hâli (seçiciliğin etkisini ölçmek için) |

### 4.2 Teşhis sonrası (Faz D)
| Kimlik | Yöntem | Hedef |
|---|---|---|
| X01 | Yapılandırılmış düşünce zinciri (öz → şık analizi → karar) | Hatanın hangi adımda olduğunu görmek (yöntem değil, teşhis) |
| D11 | Anlatı dönüm noktası (son cümle, karşıtlık sonrası, kapanış konuşması) | Son kıvrımı atlama (S1) |
| D12 | Yüzeysel örtüşme işareti (hikâye × şık) | Literalizm. Ön kontrolde sinyal yok, ücretli koşulmadı. |

### 4.3 Bağlaç ailesi (Faz E/F, CDPE)
| Kimlik | Yöntem |
|---|---|
| D13 | Yalnız bağlaç yan cümlelerine NER/POS |
| D14 | D13 + GloVe komşuları |
| D15 | Hikâyedeki bağlaçlar + yalnız onların eş anlamlıları (danışman önerisi) |
| D16 | D15 + hikâyeyle ortak bağlaç sınıfı olan şıkka "öncelik ver" notu |
| CDPE_V1 MINIMAL / SEMANTIC / EXTENDED | Kullanıcının bağlaç analizörü; hikâye + şık söylem ilişkisi analizi (ort. +328 / +709 / +999 token) |

### 4.4 Hedefli anlatı soyutlama (Faz G, "Tez V3")
| Kimlik | Yöntem | Hedeflenen hata | Kapsam (400 soru) |
|---|---|---|---|
| D17 / D17-sup | Kişi adlarını `PERSON_1` yapmak | Ada/karaktere takılma | %31 |
| D18 | Amaç–sonuç (ACHIEVED / NOT_ACHIEVED / UNKNOWN) | Kısmi olaydan ders çıkarma (`partial_story`) | %51 |
| D19 | Tek kırılma noktası (öncesi / dönüm / sonrası) | Son kıvrımı atlama | %51 |
| D20 | Gerçek kronoloji (geri dönüşler) | Zaman sırası karışıklığı | %16 |
| D21 | Durum geçişi (zengin → yoksul) | Sonucu kaçırma | %55 |
| **D22** | **İlişkisel soyutlama:** `NOT TRUST(PERSON_1, them)`, `HARM(...)`, `ATTEMPT(...) [intended]`, argüman türleri | Kelime yerine ilişki düzeyinde eşleme (yapı eşleme kuramı) | %51 |
| D23 | Beklenti karşıtlığı | İroniyi kaçırma | %1 (kullanılmadı) |
| D24 | Yapısal sıkıştırma (numaralı SVO olaylar) | **Kontrol:** hedefsiz yapı | %100 |
| D25 | Uyarlanabilir yönlendirme: her soruya kurala göre tek yöntem, yoksa B00 | "Doğru bilgi doğru soruya" | %70 |
| D26 | Hibrit + ablation | Ön kayıt kuralı gereği koşulmadı | — |

Faz G'de prompt'a yönlendirici ifade konmadı ("think step by step", "hidden moral" vb. testle yasaklandı).

---

## 5. Sonuçlar — faz faz istatistik

### 5.1 Faz 1 pilot (40 soru × 2 pilot model, zor ağırlıklı örneklem)
B00 doğruluğu %53,8.

| Yöntem | Δ [%95 GA] | Düzelen / bozulan | BB | ARN | MOR | ANB |
|---|---|---|---|---|---|---|
| D04 | −5,0 [−12,5, 2,5] | 3 / 7 | −10 | −15 | **+5** | 0 |
| D05 | −5,0 [−13,8, 3,8] | 5 / 9 | −10 | −15 | **+10** | −5 |
| D07-rb | −7,5 [−17,5, 2,5] | 4 / 10 | −10 | −20 | **+15** | −15 |
| D08 | −8,8 [−17,5, −1,2] | 2 / 9 | −25 | −10 | **+5** | −5 |
| D06 | −10,0 [−21,2, 0,0] | 3 / 11 | −15 | −5 | **+5** | −25 |
| D10 | −12,5 [−23,8, −1,2] | 3 / 13 | −15 | −20 | **+5** | −20 |
| D09 | −13,8 [−25,0, −3,8] | 4 / 15 | −10 | −25 | **+5** | −25 |
| C01 (yalnız rehber cümle) | −6,2 [−17,5, 5,0] | 5 / 10 | −10 | −5 | **+10** | −20 |
| D04-ng / D05-ng / D07-rb-ng | −5,0 / −6,2 / −11,2 | | | | | |
| D11 / D11-ng | −10,0 [−20, 0] / −7,5 | | | | +5 (D11) | |

- **Her koşulda MORABLES pozitif, diğer üç benchmark negatif.** Bu örüntüye **C01 (NLP'siz, yalnız rehber cümle) de uyuyor.** Yani MORABLES'taki artış NLP bilgisinden değil, prompt'un değişmesinden ya da gürültüden geliyor (her hücre 10 cevap; ±5 puan = 1 cevap).
- B00 tekrarı: aynı prompt %53,8 → %48,8 (−5,0). Cevapların %22,5'i değişti. Pilot modellerdeki farklar büyük ölçüde bu gürültü içinde.
- D11'de zor katman: B00 %28,1, B00 tekrarı %18,8 (aynı prompt'ta 9 puan fark!), D11 %15,6.
- Holm sonrası hiçbir bozulma bile anlamlı değil (en küçük Holm p = 0,40).

### 5.2 Faz D — zor 35 soruda CoT teşhisi (6 tez modeli)
- X01 doğruluğu %12,4 (26/210); aynı sorularda original %6,0. Eşleştirilmiş Δ **+5,2 [0,0, 11,1]**, Holm 1,0.
- **210 cevabın 163'ü (%78) orijinaldeki çoğunluk yanlış şıkkının aynısı.** Düşünce zinciri hatayı düzeltmiyor.
- Hata kodlaması (LLM kodlayıcı, insan doğrulaması yok): etiket şüphesi 116 cevap, S1 öz yanlış 32, doğru 26, S2 doğru şıkkı yanlış okuma 13, S4 sıralama 13, S3 yüzeysel 7.
- **Soru düzeyinde etiket şüphesi: 19 evet / 8 belirsiz / 8 sağlam.** Etiketi sağlam 8 soruda baskın hatalar: S1 (son kıvrım/ironi atlanıyor) ve S4 (doğru şık görülüyor ama başkası tercih ediliyor).

### 5.3 Faz E / F / CDPE — zor 35 soruda bağlaç yöntemleri
| Koşul | Modeller | B00 | Yöntem | Δ [%95 GA] | Düzelen / bozulan | B00 ile aynı cevap |
|---|---|---|---|---|---|---|
| D08-ng | 5 | %6,3 | | −0,6 [−4,0, 3,4] | 5 / 6 | %87–89 |
| D14-ng | 5 | %6,3 | | −1,1 [−4,6, 2,3] | 5 / 7 | |
| D13-ng | 5 | %6,3 | | −2,3 [−5,7, 1,1] | 4 / 8 | |
| D15-ng | 3 | %4,8 | %6,7 | +1,9 [0,0, 4,8] | 5 / 3 | %83–85 |
| D16-ng | 3 | %4,8 | %3,8 | −1,0 [−6,7, 5,7] (ARN −13,3) | | |
| CDPE MINIMAL | 3 | %4,8 | %2,9 | −1,9 [−6,7, 2,9] | 2 / 4 | %83–88 |
| CDPE SEMANTIC | 3 | %4,8 | %3,8 | −1,0 [−4,8, 2,9] | 2 / 3 | |
| CDPE EXTENDED | 3 | %4,8 | %3,8 | −1,0 [−4,8, 2,9] | 2 / 3 | |

- D15'in düzelttiği ve bozduğu sorular örtüşüyor: aynı soru bir modelde düzeliyor, başka modelde bozuluyor. Bu, gürültüyle tutarlı bir tablo.
- Hiçbir modelin çözemediği soru: B00 30/35 → CDPE 31–32/35.
- D16'nın "eş anlamlı bağlaçlı şıkka öncelik" kuralı ücretsiz ön kontrolde şans düzeyindeydi (%33; şans %35).

### 5.4 Faz G0 — ücretsiz tarihsel analizler (12.600 cevap)
1. **Gürültü tabanı yeniden ölçüldü:** tez modellerinde aynı original prompt'un iki çekilişinde değişim **%6,0 [4,8, 7,3]**, doğruluk farkı −0,2. Model bazında Opus %2,7, GPT-5.2 %3,0, Llama %6,3, Gemini %7,0, R1 %8,3, Grok %8,7. **Zor sorularda %13,5.** "%20" yalnız pilot modellere aitti.
2. **Model uyuşması:** Fleiss κ 0,71–0,88. **Yanlışlar tek bir çeldiricide toplanıyor: gözlenen 0,87–0,90, şans 0,54–0,60.** Modeller yanıldıklarında aynı yanlışı seçiyor.
3. **Literalizm (kelime düzeyi) desteklenmedi:** yanlış cevabın en benzer çeldirici olma fazlası +3,8 [−4,1, 12,1] puan (TF-IDF). Lemma, Jaccard ve bigram ölçülerinde de anlamlı değil. MORABLES yanlışlarının %79'u `partial_story` (64) ve `based_on_adjectives` (53) çeldiricilerine gidiyor. `partial_story`'nin hikâyeyle kelime benzerliği doğru dersten bile düşük (0,018 / 0,025). Çekim kelime düzeyinde değil, **olay/öz düzeyinde.**
4. **14 anlatı özniteliği** (uzunluk, olay sayısı, olumsuzluk, karşıtlık, zaman işareti, bağımlılık derinliği…) ile soru hata oranı arasında Holm sonrası **0/70 anlamlı ilişki.** Keşifsel olarak: açık neden-sonuç işareti (because/so) GPT-5.2, Gemini ve R1'de hatayla küçük pozitif ilişkide (ρ ≈ 0,15–0,19).
5. **MDE:** 35 soru × 3 model tasarımında zor havuzda MDE80 ≈ **8,4 puan**, tüm havuzda 6,3. Daha küçük gerçek etkiler bu tasarımlarda görünmez.

### 5.5 Faz G1 — zor 35 × 3 model (ön kayıtlı, eşzamanlı yeni B00)
| Koşul | B00 → yöntem | Δ [%95 GA] | Düzelen / bozulan | Holm p |
|---|---|---|---|---|
| D25 | %4,8 → %5,7 | +1,0 [−5,7, 8,6] | 6 / 5 | 1,0 |
| D18 | %4,8 → %4,8 | 0,0 [−4,8, 3,8] | 2 / 2 | 1,0 |
| D19 | → %2,9 | −1,9 [−7,6, 2,9] | 3 / 5 | 1,0 |
| D21 | → %2,9 | −1,9 | 2 / 4 | 1,0 |
| D22 | → %2,9 | −1,9 | 2 / 4 | 1,0 |
| D24 (hedefsiz kontrol) | → %5,7 | +1,0 [−5,7, 6,7] | 4 / 3 | 1,0 |

Hedefli yöntemler ile hedefsiz kontrol (D24) arasında fark yok. Eski B00 (12-06) ile yeni B00 arasındaki değişim %6,5, Δ 0,0, yani zaman kayması yok. ARN'de bütün yöntemler −13,3 (15 cevapta 2 cevap). Çözülemeyen soru: 31/35 → 30–32.

### 5.6 Faz G2 — 43 dengeli, daha önce kullanılmamış soru × 3 model (birincil hipotez H1: D25 > B00)
| Koşul | B00 → yöntem | Δ [%95 GA] | Düzelen / bozulan | Holm p |
|---|---|---|---|---|
| D25 | %58,9 → %58,1 | **−0,8** [−5,4, 4,7] | 6 / 7 | 1,0 → **H1 desteklenmedi** |
| D18 | %58,9 → %58,9 | 0,0 [−4,7, 4,7] | 6 / 6 | 1,0 |
| D22 | %58,9 → %61,2 | **+2,3** [−2,3, 7,0] | 9 / 6 | 1,0 |

**Alt gruplar (keşifsel; tek tek hücreler çok küçük):**

| Koşul | BB | ARN | MOR | ANB | kolay | orta | zor |
|---|---|---|---|---|---|---|---|
| D25 | 0 | −2,8 | 0 | 0 | +2,1 | −6,2 | +3,0 |
| D18 | 0 | +2,8 | −3,3 | 0 | −2,1 | −4,2 | **+9,1** |
| D22 | 0 | −2,8 | **+10,0 (n = 30)** | +2,8 | +2,1 | +4,2 | 0 |

Eşzamanlı gürültü: fallback sorularında yöntem prompt'u B00 ile birebir aynı. Bu 141 çiftte cevap değişimi **%16,3** [7,8, 25,2]. Yöntemlerin "B00'dan farklı cevap" oranı %12–16, yani **aynı prompt'un kendi tekrarından farksız.**

### 5.7 Faz G3 — D22'nin bağımsız, önceden kayıtlı doğrulaması
- 152 tamamen yeni soru (ARN 50, MORABLES 90, AnaloBench 12; mevcut sorularla aynı hikâye/doğru cevap/ders paylaşanlar dışlandı) × 3 model × (B00 + D22) = 912 çağrı, $2,06.
- Ön kayıt koşudan önce commit edildi.

| Hipotez | n | B00 → D22 | Δ [%95 GA] | Düzelen / bozulan | Holm p | Karar |
|---|---|---|---|---|---|---|
| H1: tümü | 456 | %75,7 → %76,1 | **+0,4** [−1,5, 2,4] | 10 / 8 | 1,0 | Doğrulanmadı |
| H2: MORABLES | 270 | %78,5 → %78,5 | **0,0** [−1,9, 2,2] | 4 / 4 | 1,0 | Doğrulanmadı |

- D22 cevapların %95'ini değiştirmiyor; eşzamanlı aynı-prompt değişimi %3,8.
- G2 + G3 birleşik (betimsel): +0,9 [−1,0, 2,7]. Gerçek etki varsa bile büyük olasılıkla **< 2,5 puan.** Dar GA'lı, "bilgilendirici bir sıfır".
- AnaloBench +5,6 (36 gözlem, 2/0): betimsel, karar vermez.

### 5.8 Bütün değerlendirmelerin özeti
| Grup | Değerlendirme | En iyi Δ | En kötü Δ | Anlamlı (Holm) |
|---|---|---|---|---|
| Faz 1 genel (pilot; C01, -ng ve D11 dahil) | 13 | −5,0 | −14,1 | 0 |
| Faz D CoT | 1 | +5,2 | — | 0 |
| Bağlaç (E, F, CDPE) | 8 | +1,9 | −2,3 | 0 |
| Faz G hedefli | 10 (G1 6 + G2 3 + G3 1) | +2,3 | −1,9 | 0 |
| **Toplam** | **32** | | | **0** |

---

## 6. Neden? Gözlenen örüntülerin açıklamaları

### 6.1 Neden bazı yöntemler zor sorularda ya da tek bir benchmark'ta "işe yaramış" göründü?

**(a) Seçim etkisi ve ortalamaya dönüş.** Zor 35, original doğruluğu ≤ %20 olduğu için seçildi. Bu sorularda B00 doğruluğu %4–6. Bir soruyu "zor" olarak seçmek, o çekilişteki şanssız cevapları da seçmek demek. Aynı soruyu yeniden sormak (hangi prompt'la olursa olsun) doğruluğu kendiliğinden yukarı çeker. Örnekler:
- X01'in %6,0 → %12,4'ünün bir kısmı bu.
- Dashboard'da aynı 35 soruda NER +5,7 / NER+W2V +6,7 görünüyor; tüm veride NER'in etkisi ≈ 0.
- Faz 1'de zor katmanda aynı B00 iki çekilişte %28,1 ve %18,8 çıktı.

Bu yüzden G1'de eşzamanlı yeni B00 çekildi. O karşılaştırmada kazanç kayboldu (eski ↔ yeni B00 Δ 0,0; yöntemler ±2).

**(b) Taban/tavan asimetrisi.** Doğruluğu %5 olan bir soruda gürültü çoğunlukla yalnız yukarı yönde (Y→D) etki edebilir, çünkü bozulacak doğru cevap neredeyse yok. Doğruluğu %94 olan kolay soruda ise gürültü yalnız aşağı (D→Y) etki edebilir. Hiçbir gerçek etkisi olmayan bir müdahale bile **zor sorularda "onarıyor", kolay sorularda "bozuyor" gibi görünür.** Kullanıcının gözlediği "zor sorularda işe yarıyor, normal soruları bozuyor" örüntüsünün en olası açıklaması budur. Kanıtlar:
- G2 zorluk stratumları: D18 zor +9,1 / orta −4,2.
- D25 zor +3,0 / orta −6,2.
- Gürültü çalışmasında zor sorulardaki değişimlerin yarısı yanlış → başka yanlış.

**(c) Küçük alt gruplarda kazananın laneti.** G2'de D22 MORABLES +10,0 puan, 30 gözlem, yani **3 net cevap.** 3 yöntem × 4 benchmark × 3 strata × 3 model = onlarca hücreden en iyisi seçildiğinde, gerçek etki sıfır olsa da birinin +10 çıkması beklenir. 3 kat büyük bağımsız MORABLES örnekleminde sonuç 0,0 [−1,9, 2,2] oldu. Faz 1'de "her yöntem MORABLES'ta pozitif" görünmesi de aynı türden: her hücre 10 cevap, ve NLP'siz C01 de aynı artışı gösteriyor.

**(d) Model bazında zıt yönler.** Örneğin D15: aynı soru bir modelde düzeliyor, başkasında bozuluyor. Genel ortalama birbirini götürüyor.

### 6.2 Neden "normal" (kolay/orta) sorularda ve pilotta bozma görüldü?

**(a)** Yukarıdaki tavan asimetrisi.

**(b) Gerçek dikkat dağıtma ve çerçeve kayması, özellikle zayıf modellerde.** Faz 1'de en uzun ve en yoğun bloklar en kötüsüydü: D09 −13,8, D10 −12,5, D06 −10. Nemotron (ücretsiz reasoning modeli) en çok etkilenendi (D09 −20, D08 −17,5). Uzun ve kısmen hatalı otomatik annotation (yanlış WordNet anlamı, ör. *walkers → four-minute man*; spaCy bağımlılık hataları) zayıf modelin dikkatini hikâyenin özünden kayan ayrıntılara çekebilir. Ancak:
- Bu bozulma bile Holm sonrası anlamlı değil (p ≥ 0,40).
- Güçlü tez modellerinde (Faz E, G) bozulma ±2 puana iniyor.

Kayıp modele bağlı: güçlü modeller ekstra bloğu büyük ölçüde görmezden geliyor (cevapların %84–95'i aynı).

**(c) Rehber cümle de kendi başına zararlı olabilir.** C01 −6,2. Fakat -ng varyantları da kaybı gidermedi. Kayıp tek bir bileşene atfedilemiyor ve gürültü tabanı içinde.

**(d) ARN'ye özgü sistematik eksi.** G1'de 6 yöntemin 5'i ARN'de −13,3, D16 ve CDPE MINIMAL de −13,3. ARN iki şıklı, zor küme yalnız 15 gözlem (2 cevap = 13,3 puan). Olası mekanizma: annotation, kaynak hikâyenin yüzey konusunu öne çıkarıyor. Modeller yapısal analoji yerine **konu benzerliği** taşıyan şıkka kayıyor (Faz D'de "ARN konu çekimi" olarak kodlandı). Küçük n nedeniyle yalnız hipotez.

### 6.3 Neden hiçbir yöntem B00'dan anlamlı derecede daha iyi bir sonuç üretemedi?

1. **Eklenen bilgi, güçlü modellerin zaten çıkardığı bilgi.** NER, POS, bağımlılık, eş anlamlı, bağlaç ilişkisi, olay sırası… Bunlar, milyarlarca parametreli modellerin metni okurken içsel olarak zaten temsil ettiği katmanlar. spaCy `en_core_web_sm` ve elle yazılmış sözlükler bu modellerden **daha zayıf** bir çözümleyici. Ekleyebilecekleri en iyi şey gereksiz bilgi, en kötüsü hatalı bilgi.
   Kanıt:
   - Cevapların %84–95'i değişmiyor.
   - Değişim oranı, aynı prompt'un kendi tekrarındaki değişimle aynı.
   - Hedefli yöntemler hedefsiz kontrolden (D24) farklı değil.
2. **Hatalar dilbilimsel yüzeyde değil, yorum/yargı düzeyinde.** Modeller hikâyeyi yanlış ayrıştırmıyor; **hangi dersin "doğru" sayılacağı** konusunda veri setinin yazarından ayrışıyor.
   - Yanlışlar aynı çeldiricide toplanıyor (0,87–0,90).
   - Yüzey benzerlikle (literalizm) ve 14 metin özniteliğiyle açıklanmıyor.
   - CoT bile cevapların %78'ini değiştirmiyor. Model gerekçesini açıkça yazdığında da aynı şıkkı savunuyor.
3. **Etiket belirsizliği ve gürültüsü.** Zor 35'in 19'unda LLM kodlayıcıya göre modelin seçimi en az altın cevap kadar savunulabilir.
   - BIG-bench'te neredeyse eş anlamlı atasözleri var.
   - AnaloBench'te altın eş, uzun hikâyede görünmeyen bir kaynak cümleye dayanıyor.
   - MORABLES'ta bir şık bozuk ("gibbs_382_357.").

   Etiket yanlışsa, hiçbir NLP yöntemi "doğru" cevaba götüremez; ancak modeli yanlış etikete doğru kaydırabilir. (**Uyarı:** insan denetimi 0/35, bu yüzden bu iddia henüz doğrulanmadı.)
4. **İstatistiksel güç sınırı.** Tasarımların MDE'si 3,5–8 puan. Gerçek bir etki varsa bile 1–2 puan düzeyinde ve bu ölçeklerde görünmez. G3 bunu sınırlandırdı: D22 için etki büyük olasılıkla < 2,4 puan.
5. **Tavan ve taban.** Kolay sorular %90+ doğrulukta (artacak yer yok). Zor sorular ise çoğunlukla etiketi tartışmalı ya da tüm modellerde ortak, yerleşik bir yorum farkı. "Orta" bant küçük ve en gürültülü bant (G2'de aynı-prompt değişimi %16,3).
6. **Bilgi verme ≠ akıl yürütmeyi değiştirme.** Annotation, modelin kararını belirleyen öncülü (ör. "bu hikâyenin dersi metinde açıkça görülen olaydır") değiştirmiyor. D18/D19/D21 doğru yapıyı (amaç–sonuç, dönüm noktası) gösterse bile model aynı yapıyı görüp yine aynı şıkkı seçiyor (Faz D, S4 sıralama hatası: "doğru şıkkın uyduğunu görüyor ama başkasını tercih ediyor").

### 6.4 D22 neden en umut verici görünüyordu?
- Mevcut yöntemlerden en farklı bilgi türüydü: ilişki sözlüğüyle soyutlama (TRUST/HARM/DECEIVE…), argümanlar tür kimliğine indiriliyor, kiplik işaretli.
- En kısa bloktu (ort. 26 token), bu yüzden dikkat dağıtma riski düşüktü. Olumsuzluk korunumu 54/54'tü.
- G2'de tek pozitif yöntemdi (+2,3; MORABLES +10; uygulandığı sorularda +4,5).
- Kuramsal dayanağı vardı: yapı eşleme kuramı (Gentner), analoji ve fabl dersinin ilişkisel olduğu fikri.

**Neden tutmadı:** G2'deki +10, 3 net cevaptı ve G1'de D22 −1,9 idi. Bağımsız veride etki 0'a indi. Kapsam yalnız %51: soruların yarısında blok boş (B00). Bloğun olduğu sorularda bile Δ +0,8 [−2,0, 4,1]. İlişki listesi, modelin hikâyeden zaten çıkardığı ilişkileri tekrar ediyor. Analojinin zor kısmı ilişkiyi görmek değil, **hangi ilişkinin merkezî olduğuna** karar vermek. D22 bu seçimi yapmıyor, tüm ilişkileri eşit veriyor.

---

## 7. Metodolojik güçlü yanlar (tezde savunulabilecek)
- Bütün koşullar aynı (soru, model) çiftlerinde eşleştirilmiş; soru-kümeli bootstrap, McNemar, Holm.
- Gürültü tabanı ayrıca ölçüldü: aynı prompt tekrarları, eşzamanlı B00 ve fallback "doğal tekrar" çiftleri.
- Faz G'de **ön kayıt** (hipotez, analiz, kurallar ve D25 kuralları SHA ile donduruldu, koşudan önce commit) ve **bağımsız doğrulama kümesi** (G3).
- Kontrol koşulları: C01 (NLP'siz prompt değişikliği), D10 (seçicilik kontrolü), D24 (hedefsiz yapı kontrolü).
- Sızıntı testleri: yöntemlere doğru cevap, ID ve meta verilmediği test edildi. 478/478 test geçiyor.
- Bütün prompt'lar, cevaplar, token ve maliyetler DB'de; tam yedek mevcut.

## 8. Sınırlılıklar
- Lab'da çoğunlukla 3 model (GPT-5.2, Llama-4-Scout, R1); Opus, Gemini ve Grok Faz G'de yok.
- spaCy küçük modeli ve elle yazılmış sözlükler. Daha güçlü bir çözümleyici farklı sonuç verebilir; bu sonuç kural tabanlı NLP için bir alt sınırdır.
- Zor 35 küme birçok fazda yeniden kullanıldı (çoklu karşılaştırma).
- Etiket denetimi insan tarafından yapılmadı (0/35).
- BIG-bench G3'te yok; AnaloBench'te bağımsız soru yalnız 12.
- Model sürümleri sağlayıcı tarafında kayıtlı değil; varsayılan sampling ayarları kullanıldı.

---

## 9. Tez yönü seçenekleri (karar bekliyor)

| | A — Hedefli NLP (devam) | **B — Negatif sonuç + hata analizi** | C — Benchmark / etiket kalitesi |
|---|---|---|---|
| Ana iddia | Seçici, hedefli yapı bilgisi soyut anlamayı iyileştirir | Kural tabanlı NLP zenginleştirmesi (genel, bağlaç, hedefli, uyarlanabilir) güçlü LLM'lerin soyut anlatı anlama doğruluğunu ≈ 2–3 puandan fazla değiştirmiyor; hatalar sistematik, ortak ve yüzeyle açıklanmıyor | Modellerin ortak "hata"larının bir kısmı benchmark etiket belirsizliği |
| Kanıt | Yok, D22 de düştü | **Güçlü:** 32 değerlendirme, ön kayıt, bağımsız doğrulama, gürültü tabanı | Orta: 19 LLM-şüpheli; insan denetimi yok |
| Gereken | Yeni yöntem + yeni bağımsız veri | Ücretsiz; yazım | İnsan etiket denetimi (35 soru) + duyarlılık analizi |

**Mevcut öneri:** B ana çerçeve; C, insan denetimi tamamlanırsa güçlü bir bölüm; A'nın son testi (D22) zaten yapıldı ve olumsuz.

Doğru ifade biçimi: *"Hedefli, kural tabanlı NLP yapı bilgisinin prompt'a eklenmesi, güçlü LLM'lerin soyut anlatı anlama doğruluğunu ölçülebilir biçimde değiştirmiyor."* Bu, "NLP hiçbir koşulda işe yaramaz" iddiası **değildir.**

## 10. Bekleyen işler
1. Tez yönü kararı (kullanıcı + danışman).
2. İnsan etiket denetimi: `docs/reports/phaseD_etiket_denetimi_TR.md` (35 soru Türkçe çevrili; Claude önerisi 17 doğru / 12 tartışmalı / 6 yanlış). Sonra etiket-düzeltilmiş duyarlılık analizi.
3. Tez yazımı. Kalan bütçe ≈ $3,85; ek ücretli koşu planlanmadı.

---

## 11. Dış değerlendirme için sorular (ChatGPT'ye)

1. Bu kanıt seti "kural tabanlı NLP zenginleştirmesi güçlü LLM'lerde işe yaramıyor" negatif sonucunu bir yüksek lisans/doktora tezi için yeterince güçlü destekliyor mu? Hangi itirazlar gelir ve nasıl karşılanır?
2. "Zor sorularda iyileşme, kolay sorularda bozulma" örüntüsünü ortalamaya dönüş + taban/tavan asimetrisiyle açıklamak doğru mu? Bunu tezde göstermek için hangi ek analiz (ör. gürültü simülasyonu, zorluk-koşullu beklenen Δ) yapılmalı?
3. Modellerin yanlışlarının aynı çeldiricide toplanması (0,87–0,90) ortak model yanlılığı mı, etiket gürültüsü mü? Bu ikisini ücretsiz ya da düşük maliyetle ayırt eden bir tasarım var mı?
4. Tez yönü A / B / C arasında hangisi akademik olarak daha değerli ve yayımlanabilir? B + C birleşimi nasıl kurgulanmalı?
5. Kalan ≈ $3,85 ile tezin iddiasını en çok güçlendirecek tek deney ne olurdu (ör. Opus/Gemini ile G3 tekrarı, etiket-düzeltilmiş alt küme, D22 + CoT birleşimi)?
6. Literatürde NLP ile prompt zenginleştirme / "linguistic annotation prompting" ve LLM'lerde negatif sonuçlarla ilgili hangi çalışmalarla karşılaştırma yapılmalı?

---

## Ek A — Kaynak dosyalar (depo içi)
- Günlük: `docs/EXPERIMENT_LOG.md`
- Faz 1: `docs/reports/phase1_report_P1-20261203-233540.md`, `…194509.md`, `…112440.md`
- Faz D: `phaseD_ozet_2026-12-05.md`, `phaseD_diagnosis_PD-20261205-065740.md`, `phaseD_etiket_denetimi_TR.md`
- Faz E/F/CDPE: `phaseE_report_PE-20261206-175100.md`, `phaseE_report_PE-20261206-182430.md`, `phaseF_baglac_es_anlamli_onkontrol.md`, `cdpe/E_report_PE-20261206-221555.md`
- Faz G: `phaseG_historical_analysis_TR.md`, `phaseG_noise_analysis_TR.md`, `phaseG_literalism_analysis_TR.md`, `phaseG_nlp_methods_TR.md`, `phaseG_preregistration_TR.md`, `phaseG_results_TR.md`, `phaseG_conclusion_TR.md`, `phaseG3_preregistration_TR.md`, `phaseG3_conclusion_TR.md`, `phaseG_research_recommendation_TR.md`
- Yöntem kararları (resmi): `lab_yontem_kararlari.md`
- Yöntem tanımları: `docs/NLP_METHODS.md`, `docs/CDPE.md`
