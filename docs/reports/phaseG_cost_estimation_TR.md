# Faz G6 — Maliyet tahmini ve dry-run senaryoları

Kaynak: `python -m lab.phaseg.design`. API çağrısı yok, DB'ye yazma yok: manifest ve deney kaydı **oluşturulmadı**. Prompt'lar gerçek V2 şablonuyla kuruldu; istek anahtarları pipeline formülüyle hesaplanıp mevcut `lab_results` ile karşılaştırıldı.

- Harcanan (lab toplam): **$10,7680** · geliştirme bütçesi $12,75 · **kalan $1,9820** (bildirilen değerle aynı).
- Modeller: GPT-5.2, Llama-4-Scout (deepinfra), DeepSeek-R1. Bu üçü D15/D16 ve CDPE koşularında kullanıldı ve zor 35 soruda B00 önbelleği var. 'Düşük maliyetli' nitelemesi göreli: çağrı maliyetinin ≈ %80'i R1'in akıl yürütme token'larından geliyor.
- Fiyatlar (`lab_model_prices`, 2026-12-03 anlık görüntüsü; $/1M in/out): openai/gpt-5.2: 1.75/14.0; meta/llama-4-scout: 0.17/0.66; deepseek/deepseek-r1: 1.35/5.4
- Gözlenen çağrı maliyeti (aynı modellerin yalnız-cevap koşuları, PE-175100/182430/221555): openai/gpt-5.2: ort. $0,00188, p95 $0,00433 (n = 300); meta/llama-4-scout: ort. $0,00025, p95 $0,00040 (n = 301); deepseek/deepseek-r1: ort. $0,00839, p95 $0,02173 (n = 301)

Tahmin türleri: **token** = yaklaşık token × liste fiyatı (output: config `est_output_tokens`); **gözlenen** = çağrı başına önceki ortalama maliyet; **muhafazakâr üst** = max(her çağrı p95 toplamı, 1,5 × max(token, gözlenen)).

| Plan | Soru | Yöntem(ler) | Yeni çağrı (yöntem + B00) | B00 önbelleği | Input / output token | Token tahmini | Gözlenen tahmin | Muhafazakâr üst | Üst sonrası kalan | Fallback çağrısı |
|---|---|---|---|---|---|---|---|---|---|---|
| **A** | 35 | D25 | 105 (105 + 0) | 105/105 yeniden kullanılır | 97.995 / 54.250 | $0,299 | $0,368 | $0,926 | $1,056 | {'D25': 27} |
| **B** | 35 | D25, D22 | 210 (210 + 0) | 105/105 yeniden kullanılır | 192.489 / 108.500 | $0,594 | $0,736 | $1,853 | $0,130 | {'D25': 27, 'D22': 57} |
| **C** | 35 | D25 | 210 (105 + 105) | yeni B00 (repeat 1) | 189.909 / 108.500 | $0,591 | $0,736 | $1,853 | $0,130 | {'D25': 27} |
| **D** | 43 | D25 | 258 (129 + 129) | yeni B00 (repeat 1) | 190.164 / 133.300 | $0,679 | $0,904 | $2,276 | $-0,294 | {'D25': 27} |

Plan D örneklemi: benchmark başına 4 kolay + 4 orta + 4 zor, geliştirmede kullanılmış 74 soru hariç. Zor stratumda yeterli soru yok (BB: 1, ARN: 7, MOR: 2, ANB: 8), bu yüzden toplam 43 soru.

## Bilimsel avantaj ve risk

| Plan | Avantaj | Risk |
|---|---|---|
| A | En ucuz; tarihsel B00 (105/105 önbellekte) ile karşılaştırma. | B00 6 Aralık'ta çekildi. Model sürümü / sağlayıcı yönlendirmesi değişmişse fark yöntemden değil zamandan gelebilir. Tek B00 çekilişine karşı karar (verdict'in iki-çekiliş sağlamlık denetimi yapılamaz). |
| B | İki yöntem aynı B00'a karşı. Yöntemler birbirleriyle de karşılaştırılabilir. | A'nın zaman kayması riski aynen geçerli. İki test olduğu için Holm düzeltmesi gerekir; MDE büyür. Üst tahmin bütçeyi neredeyse tüketiyor. |
| C | Eşzamanlı yeni B00 (repeat 1) zaman kaymasını kontrol eder. Eski B00 ile birlikte ikinci B00 çekilişi elde edilir (verdict sağlamlık denetimi + gürültü ölçümü). Fallback soruları (D25'te 7/35) B00 ile birebir aynı prompt'u ikinci kez çeker ve doğal bir gürültü kontrolü sağlar. | Tek yöntem. Maliyet B ile aynı. Zor kümede MDE ≈ 8 puan; daha küçük etkiler sonuçsuz kalır. |
| D | Kolay / orta / zor dengeli, daha önce geliştirmede kullanılmamış sorular. Genellenebilirlik ve 'kolay soruları bozuyor mu?' sorusunu yanıtlar. | BB'de zor stratum 1 soru, MOR'da 2 (doldurma yapılmadı, toplam 43). Üst tahmin kalan bütçeyi AŞIYOR. Model sayısı (R1 hariç) azaltılmadan ya da bütçe artırılmadan çalıştırılamaz. |

## Önbellekteki B00 ile yeni B00 farkı

Önbellekteki B00 (repeat 0) aynı prompt ve aynı generation ayarlarıyla 6 Aralık 2026'da çekildi. İstek anahtarı eşleştiği için Plan A/B'de yeniden kullanılır. Ancak (a) sağlayıcı arkasındaki model sürümü kayıtlı değil (`model_version` çoğu satırda boş), (b) Llama deepinfra'ya sabitli ama diğer modellerin yönlendirmesi değişebilir, (c) aynı prompt'un tekrarı tek başına %3–9 (zor sorularda %13,5) cevap değiştiriyor. Tarihsel B00 ile karşılaştırma, yöntem etkisini zaman / sürüm kaymasından ayıramaz. Eşzamanlı yeni B00 (Plan C/D) bunu kontrol eder. Eski B00 ile birlikte ikinci bir B00 çekilişi de verir.

## Onaydan sonra çalıştırma (bu raporda ÇALIŞTIRILMADI)

```
# 1) dry-run planı (çağrı yok; lab_experiments'e 'planned' kaydı + G1 manifesti yazar)
docker compose --profile eval run --rm lab python -m lab.cli plan --phase G1 --methods D25 --repeat-id 1 </dev/null
# 2) yalnız açık kullanıcı onayıyla
docker compose --profile eval run --rm lab python -m lab.cli run --experiment-id <PG1-...> --confirm-paid </dev/null
# 3) karar paneli
docker compose --profile eval run --rm lab python -m lab.verdict </dev/null
```

Not: Plan C'de `--repeat-id 1` hem B00'ı hem yöntemi repeat 1 ile çeker (yeni B00). Eski B00 (repeat 0), verdict'in iki-çekiliş sağlamlık denetiminde ikinci karşılaştırma olarak otomatik kullanılır.
