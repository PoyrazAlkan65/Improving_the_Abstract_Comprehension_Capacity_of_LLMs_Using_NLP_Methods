# D16 ön kontrolü — şıklarda eş anlamlı bağlaç (API çağrısı yok)

Kural: hikâyeyle en çok ortak bağlaç sınıfını (aynı ya da eş anlamlı bağlaç) paylaşan şık, tek başına en yüksekse işaretlenir. Altın cevap yalnız bu değerlendirmede kullanılır.

| Set | Soru | Hikâyede bağlaç | Bağlaçlı şık oranı | İşaretli soru | İşaret = altın | Şans | Beraberlik dahil altın en üstte | Şans (beraberlik) |
|---|---|---|---|---|---|---|---|---|
| BB | 100 | 74 | 4% | 7 | 2 (29%) | 20% | 2/7 (29%) | 20% |
| ARN | 100 | 76 | 80% | 40 | 17 (42%) | 50% | 30/53 (57%) | 62% |
| MOR | 100 | 89 | 7% | 17 | 3 (18%) | 20% | 4/19 (21%) | 22% |
| ANB | 100 | 98 | 99% | 26 | 8 (31%) | 25% | 58/97 (60%) | 62% |
| **Toplam** | 400 | 337 | 38% | 90 | 30 (33%) | 35% | 94/176 (53%) | 56% |

## Faz D zor kümesi (35 soru)

- İşaretli: 7 · işaret = altın: 1 · işaret = modellerin çoğunluk yanlışı: 1

| Soru | Set | İşaret | Altın | Çoğunluk (X01) | Ortak sınıflar |
|---|---|---|---|---|---|
| 100089 | ARN | A | B | A | CONTRAST |
| 100319 | ARN | B | A | A | TEMPORAL |
| 100690 | ARN | B | A | A | CONTRAST, TEMPORAL |
| 101095 | ARN | A | A | B | CONTRAST |
| 200459 | MOR | B | C | D | CONTRAST |
| 200580 | MOR | B | D | C | CONDITION |
| 300205 | ANB | A | B | C | RESULT, TEMPORAL |
