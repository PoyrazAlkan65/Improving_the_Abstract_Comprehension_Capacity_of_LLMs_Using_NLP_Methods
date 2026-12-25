# Claude ve ChatGPT etiketlerinin uyumu

İki yapay zekâ kodlayıcısının uyumudur, insan doğrulaması değildir. ChatGPT depoya erişebildiğinden Claude etiketlerini görmüş olma olasılığı dışlanamaz; uyum olduğundan yüksek çıkmış olabilir.

| Etiket | n | Aynı | Uyum (%) | Cohen κ [%95 GA] |
|---|---:|---:|---:|---:|
| Hata türü (yanlış yanıtlar) | 181 | 118 | 65.2 | 0.20 [0.01, 0.41] |
| Hata türü, S5 ya da diğer | 181 | 126 | 69.6 | 0.23 [0.01, 0.47] |
| Yanıt anahtarı | 35 | 18 | 51.4 | 0.03 [-0.18, 0.26] |
| İlişkinin doğruluğu | 154 | 129 | 83.8 | 0.72 [0.61, 0.81] |
| İlişkinin önemi | 154 | 118 | 76.6 | 0.54 [0.40, 0.67] |

## Hata türü (yanlış yanıtlar)

| Claude \ ChatGPT | S1 | S2 | S3 | S4 | S5 | ? |
|---|---|---|---|---|---|---|
| S1 | 4 | 0 | 0 | 0 | 25 | 3 |
| S2 | 0 | 0 | 2 | 0 | 10 | 1 |
| S3 | 1 | 1 | 0 | 0 | 5 | 0 |
| S4 | 0 | 0 | 0 | 5 | 8 | 0 |
| S5 | 3 | 0 | 0 | 1 | 109 | 3 |
| ? | 0 | 0 | 0 | 0 | 0 | 0 |

## Hata türü, S5 ya da diğer

| Claude \ ChatGPT | S5 | diğer |
|---|---|---|
| S5 | 109 | 7 |
| diğer | 48 | 17 |

## Yanıt anahtarı

| Claude \ ChatGPT | şüpheli | belirsiz | sağlam |
|---|---|---|---|
| şüpheli | 16 | 2 | 1 |
| belirsiz | 8 | 0 | 0 |
| sağlam | 6 | 0 | 2 |

## İlişkinin doğruluğu

| Claude \ ChatGPT | doğru | yanlış | belirsiz |
|---|---|---|---|
| doğru | 61 | 6 | 8 |
| yanlış | 1 | 64 | 0 |
| belirsiz | 3 | 7 | 4 |

## İlişkinin önemi

| Claude \ ChatGPT | merkezi | ikincil | ilgisiz | belirsiz |
|---|---|---|---|---|
| merkezi | 73 | 4 | 0 | 0 |
| ikincil | 29 | 44 | 0 | 0 |
| ilgisiz | 0 | 3 | 1 | 0 |
| belirsiz | 0 | 0 | 0 | 0 |
