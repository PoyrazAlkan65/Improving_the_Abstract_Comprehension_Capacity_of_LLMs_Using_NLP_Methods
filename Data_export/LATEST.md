# Data_export — GÜNCEL GİRİŞ NOKTASI

**Güncel türetilmiş koşu:** [`pum/20261220T014956Z-71d5e1a`](pum/20261220T014956Z-71d5e1a/README.md) (PUM 02: D27 filtre denetimi, D27 1.1.0 adayları, F01 biçim kontrolü, deney hazırlığı)
· başlangıç `71d5e1a` · kod `8c861f9` · referans `0a94afd` · girdi: PUM 01 koşusu + ham döküm `7a0e5c3` (değişmedi, SHA-256 doğrulandı)
· **yeni model çağrısı: 0** · ücretli koşu: 0 · canlı DB: yok · ham Excel yenilenmedi

Önceki koşu: [`pum/20261220T001555Z-6c00905`](pum/20261220T001555Z-6c00905/README.md) (PUM 01; aşağıda). Ham döküm → [`README_VERI_SOZLUGU.md`](README_VERI_SOZLUGU.md), klasör düzeni → [`README.md`](README.md).

## PUM 02 özeti (G3 = geliştirme verisi; etiketler LLM **ön etiketi**, insan doğrulaması yok)

| Ölçü (D22'nin gönderdiği 154 ilişki) | D27 1.0.0 | **D27v11** (birleşik aday) | D27v11-sal | D27v11-sr |
|---|---|---|---|---|
| Doğru-merkezi korunan (değişmeden) / 43 | 18 (0,42 [0,28; 0,57]) | **34 (0,79 [0,66; 0,91])** | 30 (0,70) | 22 (0,51) |
| Yanlış elenen / 65 | 45 (0,69 [0,57; 0,81]) | 45 (0,69 [0,59; 0,80]) | 34 (0,52) | 54 (0,83) |
| Yanlış, değişmeden tutulan | 17 | **7** | 23 | 1 |
| Düzeltilen satır (`pending_review`, eski etiket aktarılmaz) | 6 | 24 | 12 | 16 |
| Blok üreten soru / 152 | 45 | 63 | 65 | 41 |
| D27 1.0.0'a göre: kurtarılan doğru-merkezi / yeni tutulan yanlış | — | 18 / 7 | 12 / 6 | 5 / 1 |

- **1.0.0'ın tuttuğu 20 yanlış ilişki:** D27v11 bunların 9'unu siliyor ve 11'ini düzeltiyor (`pending_review`). Hiçbiri olduğu gibi kalmıyor.
- **1.0.0'ın elediği 23 doğru-merkezi ilişki:** 18'i geri geliyor.
- **Önem süzgeci kapatılınca geri gelen 20 soru:** yalnız 7'sinin bloğunda doğru-merkezi bilgi var.
- **Kabul ölçütleri** (bağımsız, insan etiketli sette doğru-merkezi koruma ≥ %80 ve yanlış eleme ≥ %70): **null / pending_human_labels**.
- **Doğruluk:** `not_run`. Üretim varsayılanı değişmedi (D27 1.0.0).

**F01 biçim kontrolü ve deney hazırlığı:**
- Kollar B00 / F01 / D27C; değerlendirme seti 139 örtüşmesiz soru × 3 model.
- **807 çağrı, tahmini 1,88 $**. İsteğe bağlı D22 ve B00 tekrarıyla 3,38 $. Çalıştırılmadı.
- En küçük saptanabilir fark yaklaşık 3,0 puan (toplam) ve 4,4 puan (uygulanabilir); örnek büyük olasılıkla yetersiz.
- Dosyalar: [`preregistration_draft.md`](pum/20261220T014956Z-71d5e1a/preregistration_draft.md), [`dry_run_plan.json`](pum/20261220T014956Z-71d5e1a/dry_run_plan.json), kontrol prompt'ları `control_prompts.part*.jsonl`.

**Ham yanıtlar** ([`response_conflicts.csv`](pum/20261220T014956Z-71d5e1a/response_conflicts.csv)):
- 100782-Llama-D22: resmi şık B, ama son açık cevap satırı "Answer: A" (= doğru etiket). Ayrıştırma farkı.
- 10 Llama yanıtında gerekçe ile son şık çelişiyor; 300007-B00 bunlardan biri. Sezgisel bir taramadır.
- Resmi şıklar değiştirilmedi.

Rapor: [`docs/reports/PUM_02_D27_FILTRE_PROMPT_KONTROLU_RAPORU_2026-12-20.md`](../docs/reports/PUM_02_D27_FILTRE_PROMPT_KONTROLU_RAPORU_2026-12-20.md).

### Vaka kartları

- [`overfilter_cases.md`](pum/20261220T014956Z-71d5e1a/overfilter_cases.md): 23 doğru-merkezi kayıp. Her kartta tetiklenen bütün kurallar, önce/sonra tablosu, kod yolu ve test.
- [`underfilter_cases.md`](pum/20261220T014956Z-71d5e1a/underfilter_cases.md): 20 yanlış ilişki. Her kartta hata türü, kaçıran fonksiyon, genel kural, karşı örnek, test ve 1.1.0 sonucu.
- Ölçüler: [`variant_metrics.csv`](pum/20261220T014956Z-71d5e1a/variant_metrics.csv), [`ablation.csv`](pum/20261220T014956Z-71d5e1a/ablation.csv) (16 kombinasyon), iz `filter_trace.part*.jsonl`.

### Açık sorunlar ve insan kararları

- [`next_actions.json`](pum/20261220T014956Z-71d5e1a/next_actions.json): önceki 17 madde korundu ve 6 yeni madde eklendi.
  - P1: `AUDIT-HUMAN-PENDING`, `D27-NOT-RUN`, `D27-OVERFILTER` (geliştirme verisinde iyileşti, bağımsız değerlendirme bekliyor), `D27V11-DEV-OVERFIT`, `FORMAT-CONTROL-NOT-RUN`, `EVAL-SET-POWER`, `D22-SENSE-POLYSEMY`, `D22-ROLE-DIRECTION`, `DATA-OVERLAP-BB-ARN`, `DATA-EXPORT-CRLF`.
- **Bekleyen insan kararları:**
  - [`blind_review.csv`](pum/20261220T014956Z-71d5e1a/blind_review.csv): 80 bağımsız madde (62 soru, G3 dışı) ve 29 G3 `pending_review` maddesi. Formda yöntem adı, altın cevap ve model sonucu yok.
  - Kalıcı karar dosyaları: [`human_decisions/d27_relations_v1.csv`](pum/human_decisions/d27_relations_v1.csv) ve [`human_decisions/d22_g3_relations.csv`](pum/human_decisions/d22_g3_relations.csv), ikisi de boş.

### Yeniden üretim

```
cd 2026_Tez
python -m lab.pum.cli run02 --input ../Data_export --pum-root ../Data_export/pum \
    --start-sha 71d5e1a --code-sha 8c861f9 --sources-root ..
python -m pytest -q tests        # 540 passed
```

---

# Önceki koşu: PUM 01 (`20261220T001555Z-6c00905`)

### Sonuçlar (G3, `PG3-20261219-012853`, 152 soru × 3 model, B00 vs D22)

| Ölçü | Değer |
|---|---|
| Çağrı / çift | 912 / 456 (beklenen sayıların hepsi tuttu) |
| Doğru kalan / yanlış kalan / düzelen / bozulan | 337 / 101 (5'i şık değiştirdi) / 10 / 8 |
| D22 uygulanan: 246 çift, 82 soru | düzelen 7 / bozulan 5 · Δ +0,8 pp [−2,0, 4,1] |
| Fallback (prompt = B00): 210 çift, 70 soru | düzelen 3 / bozulan 3 · Δ 0,0 pp [−2,9, 2,4] |
| H1 (tümü), resmi analiz yeniden üretildi | 75,7 → 76,1 · Δ +0,4 pp [−1,5, 2,4] · McNemar p 0,81 · Holm 1,0 · **pozitif ama sonuçsuz** |
| H2 (MORABLES) | 78,5 → 78,5 · Δ 0,0 [−1,9, 2,2] · Holm 1,0 · **doğrulanmadı** |
| 300007 hariç | Δ 0,0 pp [−2,0, 1,8] (+0,4'ün tamamı tek soruya bağlı) |
| Girdi düzeyinde örtüşen 17 soru hariç | Δ −0,2 pp [−2,2, 1,7] |
| Gönderilen 154 ilişkinin kör denetimi | doğru 75 · **yanlış 65** · belirsiz 14 · merkezi 77 / ikincil 73 / ilgisiz 4 |
| Bütün gönderilen ilişkileri yanlış olan 18 soru | Δ +5,6 pp (4 düzelen / 1 bozulan) |
| Bütün gönderilen ilişkileri doğru olan 32 soru | Δ 0,0 pp (2 / 2) |

**Okuma:** D22'nin küçük ve anlamsız (CI sıfırı kapsıyor) farkı ilişki doğruluğuyla açıklanmıyor. Kazanımlar daha çok yanlış ilişki içeren sorularda (7 kazanımın 5'i), kayıpların 2'si ise tamamen doğru ilişkili sorularda. En büyük kazanç (300007, 2 model) yanlış kipli tek bir satırdan geliyor. Llama'nın B00 yanıtında akıl yürütme A'yı seçip son satır C diyor. Mekanizma yerine biçim etkisi, tesadüfi tema örtüşmesi ve örnekleme gürültüsü (aynı prompt tekrarında %3,8 şık değişimi) daha olası açıklamalar. Ayrıntı: [`docs/reports/PUM_01_D22_D27_RAPORU_2026-12-20.md`](../docs/reports/PUM_01_D22_D27_RAPORU_2026-12-20.md).

### Değişen vakalar

Şıkkı değişen 23 çiftin her biri ayrı kartta (kaynak cümle, gönderilen blok, ilişki başına kör etiket, seçenekler, ham yanıt, mekanizma, karşı açıklama): [`changed_cases.md`](pum/20261220T001555Z-6c00905/changed_cases.md).
Odak vakalar: 300007 (GPT, LLAMA), 100373-R1, 200118-LLAMA, 200266-GPT, 200311-LLAMA, 200422-R1, 200447-LLAMA.

### D27 (CARA) önizlemesi (doğruluk **not_run**)

| Varyant | Uygulanan / 152 | Güvenilir ilişki kalmadı → B00 | Ort. ek token |
|---|---|---|---|
| D22 | 82 | — | 27,9 |
| D27 | 45 | 37 | 24,2 |
| D27-xsense (anlam süzgeci kapalı) | 49 | 33 | 26,5 |
| D27-xrole (rol/kip kapalı) | 54 | 28 | 24,8 |
| D27-xsal (önem kapalı) | 65 | 17 | 26,0 |

Kör denetimde yanlış bulunan 65 gönderilmiş ilişkinin 45'ini (%69) D27 eliyor. Doğru bulunan 75 ilişkinin ise yalnız 36'sını (%48) tutuyor, yani aşırı süzme var (doğru ve merkezi 23 ilişki elendi). Bu oranlar yalnız betimseldir: G3 artık D27'nin geliştirme verisi. Dosyalar: [`d27_preview`](pum/20261220T001555Z-6c00905/README.md#dosyalar), [`d27_variants.csv`](pum/20261220T001555Z-6c00905/d27_variants.csv), [`dry_run_plan.json`](pum/20261220T001555Z-6c00905/dry_run_plan.json). Bu plan bağımsız 139 soru, 834 çağrı ve tahmini 1,88 $ öngörüyor. Ücretli koşu yapılmadı, onay gerekiyor.

### Sınırlılıklar

- Kör denetim, 3 bağımsız LLM alt ajanının yargısıdır. Her ilişkiyi tek denetçi etiketledi ve insan doğrulaması henüz yok ([`human_decisions/d22_g3_relations.csv`](pum/human_decisions/d22_g3_relations.csv) boş şablon). Ana oturum G3 sonuçlarını önceden biliyordu, bu yüzden tam körlük iddia edilmez.
- Excel dökümü `\r` karakterini kaybetmiş. 12 AnaloBench sorusu ve 20 prompt, kayıtlı hash ile doğrulanarak geri kuruldu. Ham Excel dosyalarına dokunulmadı. Kalıcı düzeltme: `export_xlsx` artık `_x000D_` kaçışı kullanıyor, taze döküm gerekiyor.
- Alt gruplar küçük, aynı sorunun üç model çifti birbirine bağımlı. Fallback grubu farklı sorulardan oluştuğu için nedensel bir kontrol değildir.

### Sıradaki işler

[`next_actions.json`](pum/20261220T001555Z-6c00905/next_actions.json): 17 madde (öncelik P1–P3, kanıt, ilgili dosya/fonksiyon, düzeltme, regresyon testi, kabul ölçütü, durum). P1 maddeleri: `AUDIT-HUMAN-PENDING`, `D27-OVERFILTER`, `D22-SENSE-POLYSEMY`, `D22-ROLE-DIRECTION`, `DATA-OVERLAP-BB-ARN`, `DATA-EXPORT-CRLF`, `D27-NOT-RUN`.
