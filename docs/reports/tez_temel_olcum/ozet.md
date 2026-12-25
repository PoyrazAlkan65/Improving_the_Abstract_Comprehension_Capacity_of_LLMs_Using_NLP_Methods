# Temel ölçüm: NER ve NER+W2V farkları, okunamayan yanıtlar

Keşifsel analiz, API çağrısı yok. Betik: `docs/tez/scripts/temel_olcum_testi.py`.

| Koşu | İstem | n | Δ [%95 GA] | Düzelen / bozulan | p | Holm p |
|---|---|---:|---|---|---:|---:|
| analobench_v1_choices_2026-12-02 | ner | 600 | -2.67 [-5.50, 0.00] | 24 / 40 | 0.0599 | 0.779 |
| analobench_v1_choices_2026-12-02 | nerw2v | 600 | -4.00 [-6.50, -1.67] | 23 / 47 | 0.0056 | 0.078 |
| analobench_v2_question_2026-12-02 | ner | 600 | +0.17 [-2.50, 2.83] | 29 / 28 | 1.0000 | 1.000 |
| analobench_v2_question_2026-12-02 | nerw2v | 600 | -0.33 [-3.50, 2.83] | 38 / 40 | 0.9099 | 1.000 |
| arn_v1_2026-12-02 | ner | 600 | -0.33 [-2.33, 1.67] | 17 / 19 | 0.8679 | 1.000 |
| arn_v1_2026-12-02 | nerw2v | 600 | +0.00 [-2.33, 2.50] | 25 / 25 | 1.0000 | 1.000 |
| arn_v2_choices_2026-12-02 | ner | 600 | -1.33 [-3.83, 1.17] | 28 / 36 | 0.3817 | 1.000 |
| arn_v2_choices_2026-12-02 | nerw2v | 600 | -2.17 [-5.17, 0.67] | 31 / 44 | 0.1654 | 1.000 |
| morables_v1_choices_2026-12-02 | ner | 600 | -0.17 [-2.67, 2.50] | 31 / 32 | 1.0000 | 1.000 |
| morables_v1_choices_2026-12-02 | nerw2v | 600 | -1.50 [-4.33, 1.50] | 32 / 41 | 0.3492 | 1.000 |
| morables_v2_question_2026-12-02 | ner | 600 | -0.17 [-2.33, 2.00] | 22 / 23 | 1.0000 | 1.000 |
| morables_v2_question_2026-12-02 | nerw2v | 600 | -0.33 [-2.50, 1.83] | 22 / 24 | 0.8830 | 1.000 |
| v1_bigbench_2026-04 | ner | 600 | +0.33 [-1.00, 1.67] | 12 / 10 | 0.8318 | 1.000 |
| v1_bigbench_2026-04 | nerw2v | 600 | -0.17 [-1.83, 1.50] | 10 / 11 | 1.0000 | 1.000 |
| tüm koşular | ner | 4200 | -0.60 [-1.48, 0.29] | 163 / 188 | 0.2001 | 0.200 |
| tüm koşular | nerw2v | 4200 | -1.21 [-2.23, -0.14] | 181 / 232 | 0.0138 | 0.028 |
| tüm koşular, okunamayanlar hariç | ner | 4122 | -0.56 [-1.45, 0.32] | 152 / 175 | 0.2237 | 0.224 |
| tüm koşular, okunamayanlar hariç | nerw2v | 4120 | -1.24 [-2.26, -0.17] | 166 / 217 | 0.0105 | 0.021 |

Seçenek okunamayan yanıt: 171 (API hatası 4); modele göre {'grok-3': 6, 'grok-4.7': 162, 'gpt-5.2': 3}.

| Model (özgün istem) | n | Okunamayan | Doğruluk (%) | Okunan yanıtlarda (%) |
|---|---:|---:|---:|---:|
| gpt-5.2 | 700 | 1 | 79.9 | 80.0 |
| claude-opus-4.5 | 700 | 0 | 82.6 | 82.6 |
| gemini-2.5-pro | 700 | 0 | 80.4 | 80.4 |
| llama-4-scout | 700 | 0 | 67.0 | 67.0 |
| grok-3 | 100 | 2 | 88.0 | 89.8 |
| grok (3 / 4.7) | 700 | 60 | 79.6 | 87.0 |
| deepseek-r1 | 700 | 0 | 74.7 | 74.7 |
| grok-4.7 | 600 | 58 | 78.2 | 86.5 |

Zor soru kümesi: {'soru': 35, 'okunamayan_iceren': 8, 'esik_disi_kalan_okunanlarda': [], 'en_yuksek': 16.666666666666668}
