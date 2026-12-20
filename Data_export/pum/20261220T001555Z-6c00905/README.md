# PUM 01 koşusu `20261220T001555Z-6c00905` — D22 denetimi, kazanım/kayıp, D27 önizlemesi

Deney `PG3-20261219-012853` · **yeni model çağrısı: 0** · ücretli koşu: 0 · canlı DB: yok (Excel dökümü). Başlangıç commit `6c00905`, kod commit `207aa23`, referans döküm `7a0e5c3`. Önceki koşu: yok.

## Kesin sayılar

| Ölçü | Değer |
|---|---|
| Çağrı / çift | 912 / 456 |
| Doğru kalan / yanlış kalan / düzelen / bozulan | 337 / 101 (şık değiştiren 5) / 10 / 8 |
| D22 uygulanan: çift (soru) · düzelen/bozulan | 246 (82) · 7/5 |
| Fallback: çift (soru) · düzelen/bozulan | 210 (70) · 3/3 |
| H1 (tümü) | 75.7 → 76.1 · Δ 0.4 [-1.5, 2.4] · McNemar 0.8145 · Holm 1.0 · **Pozitif ama sonuçsuz** |
| H2 (MORABLES) | 78.5 → 78.5 · Δ 0.0 [-1.9, 2.2] · Holm 1.0 · **Doğrulanmadı** |
| Uygulanan / fallback Δ | 0.8 [-2.0, 4.1] / 0.0 [-2.9, 2.4] |
| Düzeltme oranı (B00 yanlışlar içinde) / bozma oranı (B00 doğrular içinde) | 10/111 = 0.0901 / 8/345 = 0.0232 |
| İlişki envanteri | 160 aday, gönderilen 154 |
| Kör denetim (gönderilen) | {'doğru': 75, 'yanlış': 65, 'belirsiz': 14} · önem {'merkezi': 77, 'ilgisiz': 4, 'ikincil': 73} |
| D27 kapsam (önizleme) | 45/152 (%29.6); D22 82/152 · doğruluk: **not_run** |
| Bütünlük denetimi | ok 23 · warn 1 · fail 0 |
| Beklenen sayılarla fark | yok |

## Farklılıklar (pum_prompt'taki beklentilere ve referans döküme göre)

- **Excel CR kaybı:** 12 G3 sorusu ve 20 prompt metninde Excel dökümü `\r\n`'i `\n`'e çevirmiş. Metinler kayıtlı prompt hash'i ve önbellek text_hash'i ile birebir doğrulanarak geri kuruldu (`d22_audit.restore_crlf`). Kaynak Excel'ler değiştirilmedi.
- **Önbellek bağlantısı:** {'ok': 151, 'linked_by_text_hash_other_question_id': 1}. 100838'in D22 çıktısı metni aynı olan ana soru 42 kimliğiyle önbelleklenmiş; bağlantı text_hash + yöntem + sürüm + config + alan ile kuruldu ve işaretlendi.
- **Örtüşme:** {'same_story_different_task': 3, 'shared_choice_text': 134, 'story_appears_as_choice': 17}.

## Dosyalar

- [summary.json](summary.json) · [manifest.json](manifest.json) · [integrity.json](integrity.json) · [next_actions.json](next_actions.json)
- [changed_cases.md](changed_cases.md) — değişen çiftlerin vaka kartları
- Sorular (etiketsiz, kör): [questions.part001.jsonl](questions.part001.jsonl), [questions.part002.jsonl](questions.part002.jsonl) · Etiketler (ayrı): [labels.part001.jsonl](labels.part001.jsonl)
- İlişkiler: [relations.part001.jsonl](relations.part001.jsonl) · Kör denetim tablosu: [blind_review.csv](blind_review.csv)
- Çiftler: [pairs.part001.jsonl](pairs.part001.jsonl), [pairs.part002.jsonl](pairs.part002.jsonl), [pairs.part003.jsonl](pairs.part003.jsonl), [pairs.part004.jsonl](pairs.part004.jsonl)
- Prompt'lar: [prompts.part001.jsonl](prompts.part001.jsonl), [prompts.part002.jsonl](prompts.part002.jsonl), [prompts.part003.jsonl](prompts.part003.jsonl) · Yanıtlar: [responses.part001.jsonl](responses.part001.jsonl), [responses.part002.jsonl](responses.part002.jsonl), [responses.part003.jsonl](responses.part003.jsonl), [responses.part004.jsonl](responses.part004.jsonl), [responses.part005.jsonl](responses.part005.jsonl), [responses.part006.jsonl](responses.part006.jsonl)
- D22–D27 önizleme: [d27_preview.part001.jsonl](d27_preview.part001.jsonl), [d27_preview.part002.jsonl](d27_preview.part002.jsonl) · [d27_variants.csv](d27_variants.csv) · [dry_run_plan.json](dry_run_plan.json)
- [overlaps.csv](overlaps.csv) · [sensitivity.csv](sensitivity.csv) · [quality_by_group.csv](quality_by_group.csv) · [leave_one_out.csv](leave_one_out.csv)

## Alan sözlüğü (kısa)

- `pairs`: `pair_id` = G3-<soru>-<GPT|LLAMA|R1>; `transition` ∈ correct_both · wrong_both_same · wrong_both_changed · fixed · broken; `applied` = D22 bloğu gönderildi; `prompts_identical` = fallback; `*_result_id` → `responses.result_id`; `*_prompt_hash` → `prompts.prompt_hash`; `question_error_class` / `question_importance_class` = gönderilen ilişkilerin kör denetim özeti (soru düzeyi; model cevabı çoğaltılmaz).
- `relations`: `relation_id` = G3-<soru>-R<sıra>; `send_status` ∈ sent · not_sent_max_relations · not_sent_duplicate_of_Rxx · not_sent_budget; `*_char` = özgün (CR'li) anlatıdaki karakter aralığı; `auto_flags` = kural işareti (karar değil); `qual_*` = kör nitel denetim; `human_*` = insan kararı (boş).
- `d27_preview`: her varyant için blok, fallback, ek token, prompt hash; `D27_trace` aday başına anlam / rol / önem kararı ve nedenleri; `d27_accuracy` = null, `d27_status` = not_run.
- `responses`: tekrarlı yanıt metni bir kez saklanır (`response_ref_result_id`).

## Çalıştırma

```
cd 2026_Tez
python -m lab.pum.cli run --input ../Data_export --pum-root ../Data_export/pum \
    --start-sha 6c00905 --code-sha <kod commit> --sources-root ..
```
Aynı girdi + aynı kod → aynı içerik (zaman damgası ve run_id dışında). Testler: `python -m pytest -q tests` (sonuç: summary.json → tests).

## Sınırlılıklar

- Kör denetim LLM yargısıdır (3 bağımsız alt ajan, her ilişki tek denetçi); insan doğrulaması yok. Ana oturum G3 toplu sonuçlarını önceden biliyordu; pum_prompt bazı vakaları adıyla anıyor → tam körlük iddia edilmez.
- Vaka kartlarındaki mekanizma notları sonuçlar görülerek yazıldı.
- Alt gruplar küçük; aynı sorunun 3 model çifti bağımlıdır (bootstrap soru düzeyinde kümelenir).
- Fallback çiftleri farklı sorulardır; nedensel kontrol değil, gürültü göstergesi.
- D27 yalnız önizlendi; G3 artık D27 için geliştirme verisi.

## Takip sırası

1. [changed_cases.md](changed_cases.md) → 2. [next_actions.json](next_actions.json) → 3. [summary.json](summary.json) → 4. [blind_review.csv](blind_review.csv) → 5. [d27_variants.csv](d27_variants.csv) ve d27_preview → 6. [sensitivity.csv](sensitivity.csv) → 7. [manifest.json](manifest.json) ile hash doğrulama.
