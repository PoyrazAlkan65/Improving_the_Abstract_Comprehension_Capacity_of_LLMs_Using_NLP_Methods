# Faz G — Ücretli koşu sonuçları (ön kayıtlı analiz)

Ön kayıt: `docs/reports/phaseG_preregistration_TR.md` (koşudan önce commit edildi). Analiz: `python -m lab.phaseg.results`. Soru-kümeli bootstrap 10000 yeniden örnekleme; McNemar kesin; Holm her deney ailesi içinde. Kategori, bootstrap GA'ya göre 5'li tamamlayıcı sınıflamadır. Mevcut `lab.verdict` kararları ayrıca panelde (`/lab/methods`).

## G2 — Dengeli doğrulama (birincil hipotez H1: D25 > B00)

Deney `PG2-20261219-002951` · 43 soru × 3 model · 516 çağrı · API hatası 0 · harcama **$1,719** · repeat 0 (B00 aynı anda çekildi).

### Bütün sorular (birincil)

| Koşul | n | Doğruluk B00 → yöntem | Δ puan [%95 GA] | Düzelen / bozulan (net) | McNemar p | Holm p | Kategori | Net düzeltme başına maliyet |
|---|---|---|---|---|---|---|---|---|
| D25 | 129 | %58,9 → %58,1 | **-0,8** [-5,4, 4,7] | 6 / 7 (-1) | 1,000 | 1,000 | Negatif ama sonuçsuz | — |
| D18 | 129 | %58,9 → %58,9 | **0,0** [-4,7, 4,7] | 6 / 6 (+0) | 1,000 | 1,000 | Sonuçsuz | — |
| D22 | 129 | %58,9 → %61,2 | **2,3** [-2,3, 7,0] | 9 / 6 (+3) | 0,607 | 1,000 | Pozitif ama sonuçsuz | $0,135 |

### Yalnız yöntemin uygulandığı sorular (betimsel; seçim yanlılığı uyarısı)

| Koşul | n | Doğruluk B00 → yöntem | Δ puan [%95 GA] | Düzelen / bozulan (net) | McNemar p | Holm p | Kategori | Net düzeltme başına maliyet |
|---|---|---|---|---|---|---|---|---|
| D25 (fallback 9 soru) | 102 | %58,8 → %56,9 | **-2,0** [-6,9, 2,9] | 3 / 5 (-2) | 0,727 | — | Negatif ama sonuçsuz | — |
| D18 (fallback 17 soru) | 78 | %52,6 → %52,6 | **0,0** [-5,1, 5,1] | 3 / 3 (+0) | 1,000 | — | Sonuçsuz | — |
| D22 (fallback 21 soru) | 66 | %48,5 → %53,0 | **4,5** [-1,5, 10,6] | 5 / 2 (+3) | 0,453 | — | Pozitif ama sonuçsuz | $0,085 |

### Model bazında Δ (puan) [%95 GA]

| Koşul | GPT-5.2 | Llama-4-Scout | R1 |
|---|---|---|---|
| D25 | -4,7 [-14,0, 4,7] | 2,3 [-4,7, 9,3] | 0,0 [-11,6, 11,6] |
| D18 | 2,3 [-4,7, 11,6] | -4,7 [-11,6, 0,0] | 2,3 [-9,3, 14,0] |
| D22 | -2,3 [-9,3, 4,7] | 2,3 [-4,7, 11,6] | 7,0 [-7,0, 20,9] |

### Benchmark bazında Δ (puan)

| Koşul | BB | ARN | MOR | ANB |
|---|---|---|---|---|
| D25 | 0,0 (n=27) | -2,8 (n=36) | 0,0 (n=30) | 0,0 (n=36) |
| D18 | 0,0 (n=27) | 2,8 (n=36) | -3,3 (n=30) | 0,0 (n=36) |
| D22 | 0,0 (n=27) | -2,8 (n=36) | 10,0 (n=30) | 2,8 (n=36) |

### Zorluk stratumu bazında (B00 → yöntem doğruluğu, Δ)

| Koşul | kolay | orta | zor |
|---|---|---|---|
| D25 | %93,8 → %95,8 (2,1) | %52,1 → %45,8 (-6,2) | %18,2 → %21,2 (3,0) |
| D18 | %93,8 → %91,7 (-2,1) | %52,1 → %47,9 (-4,2) | %18,2 → %27,3 (9,1) |
| D22 | %93,8 → %95,8 (2,1) | %52,1 → %56,2 (4,2) | %18,2 → %18,2 (0,0) |

### D25 — seçilen yönteme göre alt gruplar (betimsel)

| Seçilen | n | B00 → D25 | Δ | düzelen / bozulan |
|---|---|---|---|---|
| B00 | 27 | %59,3 → %63,0 | 3,7 | 3 / 2 |
| D18 | 15 | %66,7 → %73,3 | 6,7 | 1 / 0 |
| D19 | 60 | %56,7 → %55,0 | -1,7 | 2 / 3 |
| D20 | 15 | %53,3 → %46,7 | -6,7 | 0 / 1 |
| D21 | 3 | %0,0 → %0,0 | 0,0 | 0 / 0 |
| D22 | 9 | %88,9 → %77,8 | -11,1 | 0 / 1 |

### Diğer ölçüler

| Koşul | B00 ile aynı cevap | Hiçbir modelin çözemediği soru | Geçersiz cevap |
|---|---|---|---|
| B00 | — | 7 / 43 | 0 |
| D25 | %87,6 | 7 / 43 | 0 |
| D18 | %86,8 | 6 / 43 | 0 |
| D22 | %84,5 | 7 / 43 | 0 |

**Eşzamanlı gürültü (fallback soruları, yöntem prompt'u = B00 prompt'u):** 141 çift, cevap değişimi %16,3 [7,8, 25,2], doğruluk farkı 0,7 [-5,9, 7,3] puan.

## G1 — Tanısal zor küme (35 soru)

Deney `PG1-20261219-002935` · 35 soru × 3 model · 735 çağrı · API hatası 0 · harcama **$2,357** · repeat 1 (B00 aynı anda çekildi).

### Bütün sorular (birincil)

| Koşul | n | Doğruluk B00 → yöntem | Δ puan [%95 GA] | Düzelen / bozulan (net) | McNemar p | Holm p | Kategori | Net düzeltme başına maliyet |
|---|---|---|---|---|---|---|---|---|
| D25 | 105 | %4,8 → %5,7 | **1,0** [-5,7, 8,6] | 6 / 5 (+1) | 1,000 | 1,000 | Pozitif ama sonuçsuz | $0,322 |
| D18 | 105 | %4,8 → %4,8 | **0,0** [-4,8, 3,8] | 2 / 2 (+0) | 1,000 | 1,000 | Sonuçsuz | — |
| D19 | 105 | %4,8 → %2,9 | **-1,9** [-7,6, 2,9] | 3 / 5 (-2) | 0,727 | 1,000 | Negatif ama sonuçsuz | — |
| D21 | 105 | %4,8 → %2,9 | **-1,9** [-7,6, 2,9] | 2 / 4 (-2) | 0,688 | 1,000 | Negatif ama sonuçsuz | — |
| D22 | 105 | %4,8 → %2,9 | **-1,9** [-7,6, 2,9] | 2 / 4 (-2) | 0,688 | 1,000 | Negatif ama sonuçsuz | — |
| D24 | 105 | %4,8 → %5,7 | **1,0** [-5,7, 6,7] | 4 / 3 (+1) | 1,000 | 1,000 | Pozitif ama sonuçsuz | $0,356 |

### Yalnız yöntemin uygulandığı sorular (betimsel; seçim yanlılığı uyarısı)

| Koşul | n | Doğruluk B00 → yöntem | Δ puan [%95 GA] | Düzelen / bozulan (net) | McNemar p | Holm p | Kategori | Net düzeltme başına maliyet |
|---|---|---|---|---|---|---|---|---|
| D25 (fallback 9 soru) | 78 | %5,1 → %7,7 | **2,6** [-6,4, 12,8] | 6 / 4 (+2) | 0,754 | — | Pozitif ama sonuçsuz | $0,112 |
| D18 (fallback 17 soru) | 54 | %5,6 → %5,6 | **0,0** [-9,3, 7,4] | 2 / 2 (+0) | 1,000 | — | Sonuçsuz | — |
| D19 (fallback 17 soru) | 54 | %7,4 → %3,7 | **-3,7** [-13,0, 3,7] | 2 / 4 (-2) | 0,688 | — | Negatif ama sonuçsuz | — |
| D21 (fallback 18 soru) | 51 | %2,0 → %3,9 | **2,0** [-3,9, 7,8] | 2 / 1 (+1) | 1,000 | — | Pozitif ama sonuçsuz | $0,153 |
| D22 (fallback 19 soru) | 48 | %6,2 → %4,2 | **-2,1** [-14,6, 8,3] | 2 / 3 (-1) | 1,000 | — | Negatif ama sonuçsuz | — |
| D24 (fallback 0 soru) | 105 | %4,8 → %5,7 | **1,0** [-5,7, 6,7] | 4 / 3 (+1) | 1,000 | — | Pozitif ama sonuçsuz | $0,356 |

### Model bazında Δ (puan) [%95 GA]

| Koşul | GPT-5.2 | Llama-4-Scout | R1 |
|---|---|---|---|
| D25 | 2,9 [-5,7, 11,4] | 2,9 [-8,6, 14,3] | -2,9 [-14,3, 5,7] |
| D18 | 0,0 [0,0, 0,0] | 0,0 [-8,6, 8,6] | 0,0 [-8,6, 8,6] |
| D19 | 0,0 [-8,6, 8,6] | 0,0 [-11,4, 11,4] | -5,7 [-14,3, 0,0] |
| D21 | -2,9 [-8,6, 0,0] | 2,9 [-5,7, 11,4] | -5,7 [-14,3, 0,0] |
| D22 | 0,0 [-8,6, 8,6] | -2,9 [-11,4, 5,7] | -2,9 [-8,6, 0,0] |
| D24 | 2,9 [0,0, 8,6] | 0,0 [-11,4, 11,4] | 0,0 [-8,6, 8,6] |

### Benchmark bazında Δ (puan)

| Koşul | BB | ARN | MOR | ANB |
|---|---|---|---|---|
| D25 | 0,0 (n=9) | -13,3 (n=15) | 0,0 (n=36) | 6,7 (n=45) |
| D18 | 0,0 (n=9) | -6,7 (n=15) | 0,0 (n=36) | 2,2 (n=45) |
| D19 | 0,0 (n=9) | -13,3 (n=15) | 0,0 (n=36) | 0,0 (n=45) |
| D21 | 0,0 (n=9) | -13,3 (n=15) | -2,8 (n=36) | 2,2 (n=45) |
| D22 | 0,0 (n=9) | -13,3 (n=15) | 2,8 (n=36) | -2,2 (n=45) |
| D24 | 0,0 (n=9) | -13,3 (n=15) | 2,8 (n=36) | 4,4 (n=45) |

### D25 — seçilen yönteme göre alt gruplar (betimsel)

| Seçilen | n | B00 → D25 | Δ | düzelen / bozulan |
|---|---|---|---|---|
| B00 | 27 | %3,7 → %0,0 | -3,7 | 0 / 1 |
| D17 | 6 | %0,0 → %0,0 | 0,0 | 0 / 0 |
| D18 | 12 | %0,0 → %0,0 | 0,0 | 0 / 0 |
| D19 | 36 | %11,1 → %13,9 | 2,8 | 5 / 4 |
| D20 | 18 | %0,0 → %5,6 | 5,6 | 1 / 0 |
| D22 | 6 | %0,0 → %0,0 | 0,0 | 0 / 0 |

### Diğer ölçüler

| Koşul | B00 ile aynı cevap | Hiçbir modelin çözemediği soru | Geçersiz cevap |
|---|---|---|---|
| B00 | — | 31 / 35 | 0 |
| D25 | %84,8 | 31 / 35 | 0 |
| D18 | %93,3 | 30 / 35 | 0 |
| D19 | %86,7 | 32 / 35 | 0 |
| D21 | %89,5 | 32 / 35 | 0 |
| D22 | %89,5 | 32 / 35 | 0 |
| D24 | %83,8 | 30 / 35 | 0 |

**Eşzamanlı gürültü (fallback soruları, yöntem prompt'u = B00 prompt'u):** 240 çift, cevap değişimi %6,7 [2,9, 11,5], doğruluk farkı -2,1 [-5,6, 0,4] puan.

**Eski B00 (2026-12-06, repeat 0) ↔ yeni B00 (repeat 1):** 93 çift, değişim %6,5 [2,2, 11,8]; doğruluk %4,3 → %4,3 (Δ 0,0 [-3,2, 3,2]); D→Y 1, Y→D 1, Y→Y' 4.

Tarihsel B00'a göre (Plan A tarzı; yalnız karşılaştırma, birincil DEĞİL):

| Koşul | n | Doğruluk B00 → yöntem | Δ puan [%95 GA] | Düzelen / bozulan (net) | McNemar p | Holm p | Kategori | Net düzeltme başına maliyet |
|---|---|---|---|---|---|---|---|---|
| D25 | 93 | %4,3 → %5,4 | **1,1** [-5,4, 8,6] | 5 / 4 (+1) | 1,000 | — | Pozitif ama sonuçsuz | $0,290 |
| D18 | 93 | %4,3 → %4,3 | **0,0** [-3,2, 3,2] | 1 / 1 (+0) | 1,000 | — | Sonuçsuz | — |
| D19 | 93 | %4,3 → %3,2 | **-1,1** [-5,4, 3,2] | 3 / 4 (-1) | 1,000 | — | Negatif ama sonuçsuz | — |
| D21 | 93 | %4,3 → %3,2 | **-1,1** [-5,4, 3,2] | 2 / 3 (-1) | 1,000 | — | Negatif ama sonuçsuz | — |
| D22 | 93 | %4,3 → %3,2 | **-1,1** [-5,4, 3,2] | 2 / 3 (-1) | 1,000 | — | Negatif ama sonuçsuz | — |
| D24 | 93 | %4,3 → %5,4 | **1,1** [-5,4, 7,5] | 4 / 3 (+1) | 1,000 | — | Pozitif ama sonuçsuz | $0,311 |

## G3 — Bağımsız D22 doğrulaması (ön kayıt: `phaseG3_preregistration_TR.md`)

Deney `PG3-20261219-012853` · 152 yeni soru × 3 model · 912 çağrı · API hatası 0 · harcama **$2,060**.

### Doğrulayıcı hipotezler (Holm, 2 test)

| Hipotez | n | Doğruluk B00 → D22 | Δ puan [%95 GA] | Düzelen / bozulan (net) | McNemar p | Holm p | Ön kayıtlı karar |
|---|---|---|---|---|---|---|---|
| H1: G3 tümü | 456 | %75,7 → %76,1 | **0,4** [-1,5, 2,4] | 10 / 8 (+2) | 0,815 | 1,000 | **Pozitif ama sonuçsuz** |
| H2: MORABLES | 270 | %78,5 → %78,5 | **0,0** [-1,9, 2,2] | 4 / 4 (+0) | 1,000 | 1,000 | **Doğrulanmadı** |

### İkincil / keşifsel (karar vermez)

| Koşul | n | Doğruluk B00 → yöntem | Δ puan [%95 GA] | Düzelen / bozulan (net) | McNemar p | Holm p | Kategori | Net düzeltme başına maliyet |
|---|---|---|---|---|---|---|---|---|
| Uygulanan sorular (fallback 70 soru) | 246 | %72,4 → %73,2 | **0,8** [-2,0, 4,1] | 7 / 5 (+2) | 0,774 | — | Pozitif ama sonuçsuz | $0,268 |
| Fallback soruları (prompt = B00) | 210 | %79,5 → %79,5 | **0,0** [-2,9, 2,4] | 3 / 3 (+0) | 1,000 | — | Sonuçsuz | — |
| Model: GPT-5.2 | 152 | %80,3 → %80,9 | **0,7** [-2,0, 3,3] | 3 / 2 (+1) | 1,000 | — | Pozitif ama sonuçsuz | $0,127 |
| Model: Llama-4-Scout | 152 | %69,1 → %69,7 | **0,7** [-3,3, 4,6] | 5 / 4 (+1) | 1,000 | — | Pozitif ama sonuçsuz | $0,026 |
| Model: R1 | 152 | %77,6 → %77,6 | **0,0** [-2,6, 2,6] | 2 / 2 (+0) | 1,000 | — | Sonuçsuz | — |
| Benchmark: ANB | 36 | %58,3 → %63,9 | **5,6** [0,0, 16,7] | 2 / 0 (+2) | 0,500 | — | Pozitif ama sonuçsuz | $0,058 |
| Benchmark: ARN | 150 | %74,7 → %74,7 | **0,0** [-4,7, 4,0] | 4 / 4 (+0) | 1,000 | — | Sonuçsuz | — |
| Benchmark: MOR | 270 | %78,5 → %78,5 | **0,0** [-1,9, 2,2] | 4 / 4 (+0) | 1,000 | — | Sonuçsuz | — |
| G2 + G3 birleşik (betimsel) | 585 | %72,0 → %72,8 | **0,9** [-1,0, 2,7] | 19 / 14 (+5) | 0,487 | — | Pozitif ama sonuçsuz | $0,288 |
| G2 + G3 MORABLES (betimsel) | 300 | %76,3 → %77,3 | **1,0** [-1,0, 3,0] | 8 / 5 (+3) | 0,581 | — | Pozitif ama sonuçsuz | $0,185 |

Eşzamanlı gürültü (fallback soruları): 210 çift, cevap değişimi %3,8 [1,4, 6,7], doğruluk farkı 0,0 puan. D22'de B00 ile aynı cevap: %95,0. Hiçbir modelin çözemediği soru: B00 16 → D22 15 / 152.
