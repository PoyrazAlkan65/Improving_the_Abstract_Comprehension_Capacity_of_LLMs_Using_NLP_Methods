# Data_export — GÜNCEL GİRİŞ NOKTASI

**Güncel türetilmiş koşu:** [`pum/20261220T001555Z-6c00905`](pum/20261220T001555Z-6c00905/README.md) (PUM 01: D22 denetimi + kazanım/kayıp + D27 önizlemesi)
· başlangıç commit `6c00905` · kod commit `207aa23` · ham döküm `7a0e5c3` (değişmedi, SHA-256 doğrulandı)
· **yeni model çağrısı: 0** · ücretli koşu: 0 · canlı DB erişimi: yok

Ham döküm (Excel, salt-okunur) ve türetilmiş çıktılar ayrıdır: ham → [`README_VERI_SOZLUGU.md`](README_VERI_SOZLUGU.md), türetilmiş → `pum/<run_id>/`. Klasör düzeni ve yenileme: [`README.md`](README.md).

## Sonuçlar (G3, `PG3-20261219-012853`, 152 soru × 3 model, B00 vs D22)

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

## Değişen vakalar

Şıkkı değişen 23 çiftin her biri ayrı kartta (kaynak cümle, gönderilen blok, ilişki başına kör etiket, seçenekler, ham yanıt, mekanizma, karşı açıklama): [`changed_cases.md`](pum/20261220T001555Z-6c00905/changed_cases.md).
Odak vakalar: 300007 (GPT, LLAMA), 100373-R1, 200118-LLAMA, 200266-GPT, 200311-LLAMA, 200422-R1, 200447-LLAMA.

## D27 (CARA) önizlemesi (doğruluk **not_run**)

| Varyant | Uygulanan / 152 | Güvenilir ilişki kalmadı → B00 | Ort. ek token |
|---|---|---|---|
| D22 | 82 | — | 27,9 |
| D27 | 45 | 37 | 24,2 |
| D27-xsense (anlam süzgeci kapalı) | 49 | 33 | 26,5 |
| D27-xrole (rol/kip kapalı) | 54 | 28 | 24,8 |
| D27-xsal (önem kapalı) | 65 | 17 | 26,0 |

Kör denetimde yanlış bulunan 65 gönderilmiş ilişkinin 45'ini (%69) D27 eliyor. Doğru bulunan 75 ilişkinin ise yalnız 36'sını (%48) tutuyor, yani aşırı süzme var (doğru ve merkezi 23 ilişki elendi). Bu oranlar yalnız betimseldir: G3 artık D27'nin geliştirme verisi. Dosyalar: [`d27_preview`](pum/20261220T001555Z-6c00905/README.md#dosyalar), [`d27_variants.csv`](pum/20261220T001555Z-6c00905/d27_variants.csv), [`dry_run_plan.json`](pum/20261220T001555Z-6c00905/dry_run_plan.json). Bu plan bağımsız 139 soru, 834 çağrı ve tahmini 1,88 $ öngörüyor. Ücretli koşu yapılmadı, onay gerekiyor.

## Sınırlılıklar

- Kör denetim, 3 bağımsız LLM alt ajanının yargısıdır. Her ilişkiyi tek denetçi etiketledi ve insan doğrulaması henüz yok ([`human_decisions/d22_g3_relations.csv`](pum/human_decisions/d22_g3_relations.csv) boş şablon). Ana oturum G3 sonuçlarını önceden biliyordu, bu yüzden tam körlük iddia edilmez.
- Excel dökümü `\r` karakterini kaybetmiş. 12 AnaloBench sorusu ve 20 prompt, kayıtlı hash ile doğrulanarak geri kuruldu. Ham Excel dosyalarına dokunulmadı. Kalıcı düzeltme: `export_xlsx` artık `_x000D_` kaçışı kullanıyor, taze döküm gerekiyor.
- Alt gruplar küçük, aynı sorunun üç model çifti birbirine bağımlı. Fallback grubu farklı sorulardan oluştuğu için nedensel bir kontrol değildir.

## Sıradaki işler

[`next_actions.json`](pum/20261220T001555Z-6c00905/next_actions.json): 17 madde (öncelik P1–P3, kanıt, ilgili dosya/fonksiyon, düzeltme, regresyon testi, kabul ölçütü, durum). P1 maddeleri: `AUDIT-HUMAN-PENDING`, `D27-OVERFILTER`, `D22-SENSE-POLYSEMY`, `D22-ROLE-DIRECTION`, `DATA-OVERLAP-BB-ARN`, `DATA-EXPORT-CRLF`, `D27-NOT-RUN`.
