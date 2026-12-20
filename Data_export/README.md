# Data_export

Veritabanının (`tez_db`) dışa aktarımı ve ondan **türetilmiş**, yeniden üretilebilir analiz çıktıları. Tek giriş noktası: [`LATEST.md`](LATEST.md).

## Düzen

| Yol | Ne | Değişir mi |
|---|---|---|
| `00_OZET_tablolar.xlsx`, `01_…13_*.xlsx`, `export_manifest.json` | Ham Excel dökümü (commit `7a0e5c3`, `lab/export_xlsx.py`) | Hayır. Analizler salt-okunur kullanır, her koşu başta ve sonda SHA-256 doğrular. |
| [`README_VERI_SOZLUGU.md`](README_VERI_SOZLUGU.md) | Ham döküm veri sözlüğü (tablo, sütun, bölünmüş hücre kuralı) | Döküm yenilenince |
| `pum/<run_id>/` | PUM türetilmiş koşuları. `run_id` = `<UTC zaman>Z-<başlangıç kısa SHA>` | Hayır. Her koşu yeni klasör açar, eski koşular silinmez. |
| `pum/human_decisions/` | İnsan kararları (kalıcı). Koşular yalnız boş satır ekler, dolu değerleri korur. | Yalnız insan |
| [`LATEST.md`](LATEST.md) | Güncel koşu, sonuç tablosu, bağlantılar | Her yeni koşuda |

Ham döküm ve türetilmiş çıktılar karıştırılmaz. Türetilmiş dosyalar `pum/` dışına yazılmaz.

## Bir PUM koşusundaki dosyalar

`README.md`, `summary.json`, `manifest.json` (girdi/çıktı SHA-256, kod commit'i, bağımlılıklar, config, seed, satır sayıları, JSONL parça sırası ve kimlik aralıkları; kendi hash'ini içermez), `integrity.json`, `questions.partNNN.jsonl` (etiketsiz) + `labels.partNNN.jsonl` (doğru cevap ayrı), `relations.partNNN.jsonl`, `blind_review.csv` (sonuç/etiket yok), `pairs.partNNN.jsonl`, `prompts.partNNN.jsonl`, `responses.partNNN.jsonl` (kayıpsız; tekrarlı yanıt metni bir kez), `changed_cases.md`, `d27_preview.partNNN.jsonl`, `d27_variants.csv`, `dry_run_plan.json`, `overlaps.csv`, `sensitivity.csv`, `quality_by_group.csv`, `leave_one_out.csv`, `next_actions.json`.

**PUM 02 koşusu** (`run02`) ek olarak/yerine: `filter_trace.partNNN.jsonl` (G3 aday ilişki × varyant kararı, ilk ve bütün tetiklenen kurallar), `overfilter_cases.md`, `underfilter_cases.md`, `ablation.csv`, `variant_metrics.csv`, `d27_preview.partNNN.jsonl` (1.0.0 / 1.1.0 / F01 blokları + prompt hash), `blind_review.csv` (G3 dışı bağımsız insan denetim formu + G3 `pending_review` satırları; yöntem adı, altın cevap, model sonucu yok), `audit_narratives.partNNN.jsonl`, `overlaps.csv` (tam + normalize), `response_conflicts.csv`, `control_prompts.partNNN.jsonl` (B00/F01/D27C[/D22] birebir metin + hash), `preregistration_draft.md`, `dry_run_plan.json`. Sorular/yanıtlar yeniden kopyalanmaz; PUM 01 koşusuna göreli bağlantı verilir.

Büyük JSONL dosyaları kayıt sınırında yaklaşık 250 KB'lık numaralı parçalara bölünür. Kodlama UTF-8, satır sonu LF (`.gitattributes`: `Data_export/pum/** -text`, böylece hash'ler kararlı kalır). Alan açıklamaları her koşunun `README.md` dosyasında ve [`README_VERI_SOZLUGU.md` § PUM](README_VERI_SOZLUGU.md#pum-türetilmiş-çıktılar) bölümündedir.

## Yeniden üretme (API ve DB gerekmez)

```
cd 2026_Tez
python -m lab.pum.cli run --input ../Data_export --pum-root ../Data_export/pum \
    --start-sha <başlangıç kısa SHA> --code-sha <kod commit'i> --sources-root ..
python -m lab.pum.cli run02 --input ../Data_export --pum-root ../Data_export/pum \
    --start-sha <başlangıç kısa SHA> --code-sha <kod commit'i> --sources-root ..     # PUM 02
python -m pytest -q tests            # tests/test_pum.py, tests/test_pum02.py Data_export varsa gerçek dökümle de çalışır
```

Gerekenler: Python 3.11, spaCy `en_core_web_sm` 3.8, NLTK WordNet, openpyxl (sunucudaki `tez_lab` imajı). Aynı girdi ve aynı kod, `generated_at_utc` dışında bayt-bayt aynı çıktıyı verir (doğrulandı).

## Gelecekte döküm yenileme

1. `python -m lab.export_xlsx <geçici_klasör>` ile DB'yi **geçici** bir klasöre dök (sunucuda, salt-okuma). Yeni sürüm `\r` karakterini `_x000D_` olarak kaçışlar, `export_manifest.json` dosyasına `cr_escape` yazar.
2. Doğrula: satır sayıları `export_manifest.json` ile tutarlı olmalı. `python -m lab.pum.cli run --input <geçici_klasör> …` bütünlük denetiminde `fail` vermemeli ve `export.crlf_loss_restored_by_hash` onarım yapmak zorunda kalmamalı.
3. Ancak bundan sonra `Data_export/` altındaki ham dosyaları yeni dökümle değiştir, veri sözlüğünü yeniden üret ve yeni bir `pum/<run_id>/` koşusu al. Eski koşuları silme.
4. `LATEST.md` dosyasını yeni koşuya yönlendir. `next_actions.json` önceki koşuyla karşılaştırıp maddeleri `new`, `still_open` ve `resolved_since_previous` olarak işaretler.

PUM 01 ve PUM 02'de yeni DB sonucu üretilmedi, döküm yenilenmedi.
