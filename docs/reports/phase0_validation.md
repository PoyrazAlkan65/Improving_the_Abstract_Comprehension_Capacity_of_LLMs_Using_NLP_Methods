# Faz 0 — Offline NLP Doğrulama Raporu

Hedef: `question_only` · Soru: 400 · Süre: 4.6 sn · B00 prompt ≈ 667 token, C01 ≈ 713 token (yaklaşık token: kelime/noktalama × 1.3)

## Yöntem özeti (4 benchmark ağırlıklı)

| Yöntem | NLP hata | Coverage | Boş | Ort. annotation | Prompt token | +token vs B00 | Medyan gecikme (ms) | Olumsuzluk korunumu | Orijinal metin korunumu | Span hatası |
|---|---|---|---|---|---|---|---|---|---|---|
| D08 | 0.0% | 91.2% | 8.8% | 3.4 | 893 | +227 (50%) | 1.2 | 100.0% | 100.0% | 0 |
| D07-rb | 0.0% | 100.0% | 0.0% | 12.7 | 968 | +301 (63%) | 0.6 | 75.7% | 100.0% | 0 |
| D06 | 0.0% | 100.0% | 0.0% | 16.0 | 1190 | +523 (104%) | 0.5 | 79.4% | 100.0% | 0 |
| D04 | 0.0% | 100.0% | 0.0% | 22.7 | 888 | +221 (45%) | 2.2 | — | 100.0% | 0 |
| D05 | 0.0% | 97.0% | 3.0% | 6.6 | 800 | +133 (30%) | 2.8 | — | 100.0% | 0 |
| D09 | 0.0% | 100.0% | 0.0% | 9.1 | 1005 | +338 (75%) | 1.9 | 100.0% | 100.0% | 0 |
| D10 | 0.0% | 100.0% | 0.0% | 16.0 | 1111 | +444 (92%) | 1.8 | 100.0% | 100.0% | 0 |

## Benchmark × yöntem

| Yöntem | Benchmark | Coverage | Ort. annotation | +token % | p95 gecikme (ms) | Olumsuzluk | Uyarılar |
|---|---|---|---|---|---|---|---|
| D08 | bigbench_abstract_narrative | 87.0% | 2.2 | 67% | 1.3 | 100.0% (54) | ambiguous_connective=43, empty_annotation=13, no_args=2 |
| D08 | arn | 86.0% | 2.4 | 41% | 1.4 | 100.0% (58) | ambiguous_connective=45, empty_annotation=14, no_args=6 |
| D08 | morables | 93.0% | 4.2 | 75% | 3.1 | 100.0% (72) | ambiguous_connective=96, empty_annotation=7, no_args=9 |
| D08 | analobench | 99.0% | 4.6 | 17% | 3.5 | 100.0% (83) | ambiguous_connective=76, empty_annotation=1, no_args=23 |
| D07-rb | bigbench_abstract_narrative | 100.0% | 7.6 | 85% | 0.8 | 74.1% (54) | — |
| D07-rb | arn | 100.0% | 8.5 | 52% | 0.9 | 74.1% (58) | — |
| D07-rb | morables | 100.0% | 13.8 | 86% | 1.6 | 83.3% (72) | — |
| D07-rb | analobench | 100.0% | 20.9 | 27% | 2.4 | 71.1% (83) | — |
| D06 | bigbench_abstract_narrative | 100.0% | 9.8 | 135% | 0.6 | 70.4% (54) | — |
| D06 | arn | 100.0% | 10.8 | 85% | 0.7 | 75.9% (58) | — |
| D06 | morables | 100.0% | 17.2 | 147% | 1.7 | 83.3% (72) | — |
| D06 | analobench | 100.0% | 26.2 | 50% | 2.2 | 84.3% (83) | — |
| D04 | bigbench_abstract_narrative | 100.0% | 12.3 | 63% | 7.6 | — (0) | — |
| D04 | arn | 100.0% | 12.1 | 37% | 3.8 | — (0) | — |
| D04 | morables | 100.0% | 21.9 | 59% | 5.8 | — (0) | — |
| D04 | analobench | 100.0% | 44.3 | 21% | 5.7 | — (0) | — |
| D05 | bigbench_abstract_narrative | 96.0% | 3.7 | 46% | 3.3 | — (0) | empty_annotation=4, wsd_abstain=1116 |
| D05 | arn | 93.0% | 3.6 | 27% | 3.7 | — (0) | empty_annotation=7, wsd_abstain=1141 |
| D05 | morables | 99.0% | 6.6 | 37% | 6.8 | — (0) | empty_annotation=1, wsd_abstain=1891 |
| D05 | analobench | 100.0% | 12.4 | 10% | 9.3 | — (0) | wsd_abstain=3934 |
| D09 | bigbench_abstract_narrative | 100.0% | 6.9 | 104% | 2.1 | 100.0% (54) | ambiguous_connective=43, no_args=2 |
| D09 | arn | 100.0% | 7.2 | 63% | 2.3 | 100.0% (58) | ambiguous_connective=45, no_args=6 |
| D09 | morables | 100.0% | 10.4 | 106% | 5.3 | 100.0% (72) | ambiguous_connective=96, no_args=9 |
| D09 | analobench | 100.0% | 11.8 | 26% | 5.7 | 100.0% (83) | ambiguous_connective=76, no_args=23 |
| D10 | bigbench_abstract_narrative | 100.0% | 9.8 | 119% | 2.0 | 100.0% (54) | ambiguous_connective=43, no_args=2 |
| D10 | arn | 100.0% | 10.9 | 74% | 2.0 | 100.0% (58) | ambiguous_connective=45, no_args=6 |
| D10 | morables | 100.0% | 18.0 | 137% | 4.7 | 100.0% (72) | ambiguous_connective=96, no_args=9 |
| D10 | analobench | 100.0% | 25.5 | 38% | 5.2 | 100.0% (83) | ambiguous_connective=76, no_args=23 |

Uyarı anahtarları: `ambiguous_connective` = bağlamı yetersiz çok anlamlı bağlaç (etiketlenmedi), `wsd_abstain` = Lesk belirsiz (zenginleştirme yapılmadı), `no_args` = bağlaç bulundu ama argüman çıkarılamadı, `empty_annotation` = metinde annotation yok.
