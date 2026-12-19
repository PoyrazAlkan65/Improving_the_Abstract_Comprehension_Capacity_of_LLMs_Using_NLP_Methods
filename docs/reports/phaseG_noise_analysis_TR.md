# Faz G0.4 — Gürültü tabanı (aynı prompt'un tekrarları)

## Kaynaklar

| Kaynak | Çift | Soru | Değişim oranı [%95 GA] | Doğru→Yanlış | Yanlış→Doğru | Yanlış→Başka yanlış | Doğruluk A → B | Doğruluk farkı [%95 GA] | McNemar p | Prompt eşitliği |
|---|---|---|---|---|---|---|---|---|---|---|
| ana veri ARN original: arn_v1_2026-12-02 × arn_v2_choices_2026-12-02 | 600 | 100 | %5,5 [3,3, 7,7] | 11 | 18 | 4 | %79,3 → %80,5 | 1,2 [-0,7, 3,0] | 0,265 | 0/600 |
| ana veri MOR original: morables_v1_choices_2026-12-02 × morables_v2_question_2026-12-02 | 600 | 100 | %4,7 [2,8, 6,8] | 14 | 10 | 4 | %75,3 → %74,7 | -0,7 [-2,3, 0,8] | 0,541 | 600/600 |
| ana veri ANB original: analobench_v1_choices_2026-12-02 × analobench_v2_question_2026-12-02 | 600 | 100 | %7,8 [5,3, 10,3] | 22 | 15 | 10 | %71,7 → %70,5 | -1,2 [-3,0, 0,7] | 0,324 | 600/600 |
| lab B00 repeat 0 × 1 (Faz 1, pilot modeller) | 80 | 40 | %22,5 [13,8, 32,5] | 9 | 5 | 4 | %53,8 → %48,8 | -5,0 [-15,0, 5,0] | 0,424 | aynı prompt_hash (request_key yalnız repeat_id ile ayrışır) |

Ana veri havuzu (ARN+MOR+ANB, 6 model): 1800 çift, değişim %6,0 [4,8, 7,3], doğruluk farkı -0,2 [-1,2, 0,8] puan.
Yalnız zor sorular (original doğruluğu ≤ %20): 192 çift, değişim %13,5 [8,3, 19,3]; değişimlerin 11/26'i yanlıştan başka bir yanlışa.

ARN v1 çalıştırmasında `prompt_text` kaydı tutulmadığından ARN çiftlerinde prompt eşitliği **doğrulanamadı** (0/600). MORABLES ve AnaloBench'te 600/600 çiftte original prompt birebir aynı (md5). Çalıştırmalar aynı gün yapıldı. Her çalıştırmadaki o anki sağlayıcı yönlendirmesi kayıtlı değil, bu yüzden 'tekrar' burada aynı prompt'un aynı model adıyla iki çekilişi anlamına geliyor.

## Model bazında (ana veri havuzu)

| Model | Değişim | Doğru→Yanlış | Yanlış→Doğru | Yanlış→Başka yanlış | Doğruluk farkı |
|---|---|---|---|---|---|
| Opus-4.5 | %2,7 | 4 | 4 | 0 | 0,0 |
| R1 | %8,3 | 12 | 8 | 5 | -1,3 |
| Gemini-2.5P | %7,0 | 8 | 11 | 2 | 1,0 |
| Llama-4S | %6,3 | 9 | 6 | 4 | -1,0 |
| GPT-5.2 | %3,0 | 5 | 4 | 0 | -0,3 |
| Grok-4.7 | %8,7 | 9 | 10 | 7 | 0,3 |

Lab pilot modelleri (Faz 1): gpt-6-luna ve nemotron-free (40 soru):

| Model | Değişim | D→Y | Y→D | Y→Y' | Doğruluk farkı |
|---|---|---|---|---|---|
| nvidia/nemotron-3.5-lightning-free | %27,5 | 5 | 2 | 4 | -7,5 |
| openai/gpt-6-luna | %17,5 | 4 | 3 | 0 | -2,5 |

## %20 cevap değişimi neden %20 doğruluk değişimi değildir

Bir cevabın değişmesi üç farklı olaydır: doğru→yanlış (−1), yanlış→doğru (+1) ve yanlış→başka yanlış (0). Doğruluk farkı yalnız ilk ikisinin **net** farkıdır: Δ = (Y→D − D→Y) / n. Faz 1 pilotunda 80 çiftte 18 değişim (%22,5) var: 9 D→Y, 5 Y→D, 4 Y→Y'. Net etki (5 − 9)/80 = −5,0 puan. Değişimlerin yalnız %22'si net farka yansıdı. Ana veride 1.800 çiftte 108 değişim (%6,0) var: 47 D→Y, 43 Y→D, 18 Y→Y'. Net etki −0,2 puan. Değişimler iki yöne neredeyse eşit dağıldığı için toplamda birbirini götürüyor. Yine de aynı değişimler, tek bir koşuda **±(birkaç) puanlık** rastgele doğruluk oynamasının kaynağıdır. Küçük örneklemde (40–35 soru) bu oynama 5 puana kadar çıkabiliyor.

## Belirsizlik ve uyarılar

- Lab'daki B00 tekrarı tek bir çiftten ibaret (Faz 1, pilot modeller). **Evrensel bir gürültü eşiği üretilmedi.** Değişim oranı modele (Opus %2,7 … Grok-4.7 %8,7), soru zorluğuna (tüm sorular %6,0, zor sorular %13,5) ve örnekleme (pilot %22,5) güçlü biçimde bağlı.
- Zor sorularda değişimin yarısına yakını yanlış→başka yanlış. Doğruluk tabanı ≈ %5–7 olduğu için bu sorularda bir yöntemin 'doğruluğu düşürme' alanı da çok dar. Etki asimetrik ölçülür.

## Minimum saptanabilir etki (MDE)

Aynı prompt'un iki çekilişi arasındaki farkın, 35 soru × 3 model (GPT-5.2, Llama-4-Scout, R1) örnekleminde soru-kümeli yeniden örneklemeyle dağılımı (H0: gerçek etki yok); MDE ≈ 2,80 × SE (α = 0,05 iki yönlü, %80 güç).

| Havuz | Havuzdaki soru | Gözlem | SE (puan) | MDE80 (puan) | H0 altında %95 aralık | Uyuşmazlık |
|---|---|---|---|---|---|---|
| tüm sorular | 300 | 105 | 2,25 | **6,3** | [-5,7, 2,9] | %4,9 |
| zor sorular (≤ %20) | 32 | 105 | 2,99 | **8,4** | [-4,8, 6,7] | %7,3 |

35 soruluk pilotun anlamı: zor sorularda gerçek iyileşmenin %80 olasılıkla saptanabilmesi için etkinin **≈ +8 puan** olması gerekir. Bu, 105 cevaptan yaklaşık 9 net düzeltme demek. Daha küçük gerçek etkiler (+2–5 puan) bu tasarımda çoğunlukla 'pozitif ama sonuçsuz' görünür. Tasarım yalnız büyük etkileri yakalamaya ve hiç çalışmayan yöntemleri elemeye uygundur.
