# PUM 02 koşusu `20261220T014956Z-71d5e1a` — D27 filtre denetimi, 1.1.0 adayları, F01 biçim kontrolü

**Yeni model çağrısı: 0** · ücretli koşu: 0 · DB yazımı: 0 · PUM 01 girdisi: [`20261220T001555Z-6c00905`](../20261220T001555Z-6c00905/README.md) (yeniden kopyalanmadı; sorular/yanıtlar oradan). Başlangıç `71d5e1a`, kod `8c861f9`, referans `0a94afd`.

Etiketler kör LLM denetiminin **ön etiketleridir** (insan doğrulaması yok). G3 geliştirme verisidir; aşağıdaki iyileşmeler bağımsız kanıt değildir. Doğruluk alanları `null`, durum `not_run`.

## Varyantlar (G3, D22'nin gönderdiği ilişkiler)

| Varyant | Uygulanan soru | Doğru-merkezi korunan (değişmeden) | Koruma [GA] | Yanlış elenen | Eleme [GA] | Yanlış tutulan | pending_review | Ek token (ort.) |
|---|---|---|---|---|---|---|---|---|
| D22 | 82/152 | 43/43 (+0 pend.) | 1.0 [1.0, 1.0] | 0/65 | 0.0 [0.0, 0.0] | 65 | 0 | 27.9 |
| D27 | 45/152 | 18/43 (+2 pend.) | 0.419 [0.275, 0.571] | 45/65 | 0.692 [0.565, 0.812] | 17 | 6 | 24.2 |
| D27v11-sal | 65/152 | 30/43 (+2 pend.) | 0.698 [0.558, 0.829] | 34/65 | 0.523 [0.4, 0.644] | 23 | 12 | 25.5 |
| D27v11-sr | 41/152 | 22/43 (+3 pend.) | 0.512 [0.35, 0.667] | 54/65 | 0.831 [0.72, 0.932] | 1 | 16 | 24.9 |
| D27v11 | 63/152 | 34/43 (+4 pend.) | 0.791 [0.658, 0.906] | 45/65 | 0.692 [0.586, 0.803] | 7 | 24 | 25.5 |
| D27v11[order] | 63/152 | 34/43 (+4 pend.) | 0.791 [0.658, 0.906] | 43/65 | 0.662 [0.556, 0.772] | 9 | 24 | 26.1 |

F01: 63/152 soruda blok (D27v11 ile aynı sorular), ort. 25.5 ek token (tahmin).
Önem süzgeci kapatılınca geri gelen 20 sorunun 7'inde blokta değişmemiş doğru-merkezi ilişki var; 3'inde yanlış ilişki var.

## Dosyalar

- [overfilter_cases.md](overfilter_cases.md) · [underfilter_cases.md](underfilter_cases.md) — vaka kartları
- [variant_metrics.csv](variant_metrics.csv) · [ablation.csv](ablation.csv) — ölçüler, 16 kombinasyon
- İz: [filter_trace.part001.jsonl](filter_trace.part001.jsonl), [filter_trace.part002.jsonl](filter_trace.part002.jsonl), [filter_trace.part003.jsonl](filter_trace.part003.jsonl) · önizleme: [d27_preview.part001.jsonl](d27_preview.part001.jsonl), [d27_preview.part002.jsonl](d27_preview.part002.jsonl)
- [blind_review.csv](blind_review.csv) — bağımsız (G3 dışı) insan denetim formu + G3 pending_review satırları; anlatılar: [audit_narratives.part001.jsonl](audit_narratives.part001.jsonl)
- [overlaps.csv](overlaps.csv) · [response_conflicts.csv](response_conflicts.csv)
- Kontrol prompt'ları (B00/F01/D27C[/D22], birebir metin + hash): [control_prompts.part001.jsonl](control_prompts.part001.jsonl), [control_prompts.part002.jsonl](control_prompts.part002.jsonl), [control_prompts.part003.jsonl](control_prompts.part003.jsonl), [control_prompts.part004.jsonl](control_prompts.part004.jsonl), [control_prompts.part005.jsonl](control_prompts.part005.jsonl), [control_prompts.part006.jsonl](control_prompts.part006.jsonl), [control_prompts.part007.jsonl](control_prompts.part007.jsonl), [control_prompts.part008.jsonl](control_prompts.part008.jsonl), [control_prompts.part009.jsonl](control_prompts.part009.jsonl)
- [preregistration_draft.md](preregistration_draft.md) · [dry_run_plan.json](dry_run_plan.json)
- [summary.json](summary.json) · [next_actions.json](next_actions.json) · [integrity.json](integrity.json) · [manifest.json](manifest.json)

Dry-run: birincil 807 çağrı, tahmini $1.875 (isteğe bağlılarla $3.384); **çalıştırılmadı**.

## Yeniden üretim

```
cd 2026_Tez
python -m lab.pum.cli run02 --input ../Data_export --pum-root ../Data_export/pum \
    --start-sha 71d5e1a --code-sha <kod commit> --sources-root ..
```
Aynı girdi + aynı kod → aynı içerik (run_id, zaman damgası ve süre alanları dışında).

## Sınırlılıklar

- Ön etiketler tek LLM denetçisine ait; insan kararı yok → hiçbir sonuç 'doğrulandı' değildir.
- 1.1.0 kuralları G3'e bakılarak yazıldı (aşırı uyum riski); bağımsız denetim seti bu yüzden hazırlandı.
- Düzeltilen satırların doğruluğu bilinmiyor (`pending_review`).
- Yanıt çelişkisi taraması düzenli ifade sezgiseldir; gerekçe metni modelin karar sürecinin kanıtı değildir.
