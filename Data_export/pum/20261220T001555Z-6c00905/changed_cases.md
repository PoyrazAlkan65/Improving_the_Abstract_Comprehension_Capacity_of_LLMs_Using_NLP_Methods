# Değişen çiftler — vaka kartları (G3, `20261220T001555Z-6c00905`)

G3'te B00 ile D22 arasında şıkkı değişen **her** (soru, model) çifti. Önce D22'nin uygulandığı, sonra fallback çiftleri (prompt B00 ile birebir aynı → değişim yalnız örnekleme değişkenliği). Kaynak: `pairs.part*.jsonl`, `relations.part*.jsonl`, `responses.part*.jsonl`. Mekanizma notları araştırma amaçlı nitel yorumdur (sonuçlar görülerek yazıldı, kör DEĞİL); insan doğrulaması yok.

| # | Çift | Veri seti | Geçiş | D22 uygulandı | B00 → D22 | Doğru |
|---|---|---|---|---|---|---|
| 1 | [G3-100769-LLAMA](#g3-100769-llama) | ARN | fixed | evet | A → B | B |
| 2 | [G3-101083-GPT](#g3-101083-gpt) | ARN | fixed | evet | B → A | A |
| 3 | [G3-200068-R1](#g3-200068-r1) | MOR | fixed | evet | B → E | E |
| 4 | [G3-200422-R1](#g3-200422-r1) | MOR | fixed | evet | D → E | E |
| 5 | [G3-200488-LLAMA](#g3-200488-llama) | MOR | fixed | evet | E → A | A |
| 6 | [G3-300007-LLAMA](#g3-300007-llama) | ANB | fixed | evet | C → A | A |
| 7 | [G3-300007-GPT](#g3-300007-gpt) | ANB | fixed | evet | C → A | A |
| 8 | [G3-100373-R1](#g3-100373-r1) | ARN | broken | evet | A → B | A |
| 9 | [G3-200118-LLAMA](#g3-200118-llama) | MOR | broken | evet | C → B | C |
| 10 | [G3-200266-GPT](#g3-200266-gpt) | MOR | broken | evet | C → E | C |
| 11 | [G3-200311-LLAMA](#g3-200311-llama) | MOR | broken | evet | D → E | D |
| 12 | [G3-200447-LLAMA](#g3-200447-llama) | MOR | broken | evet | C → B | C |
| 13 | [G3-200626-R1](#g3-200626-r1) | MOR | wrong_both_changed | evet | C → D | A |
| 14 | [G3-300163-R1](#g3-300163-r1) | ANB | wrong_both_changed | evet | B → A | D |
| 15 | [G3-300163-LLAMA](#g3-300163-llama) | ANB | wrong_both_changed | evet | A → B | D |
| 16 | [G3-100272-GPT](#g3-100272-gpt) | ARN | fixed | hayır | B → A | A |
| 17 | [G3-100610-LLAMA](#g3-100610-llama) | ARN | fixed | hayır | A → B | B |
| 18 | [G3-200158-LLAMA](#g3-200158-llama) | MOR | fixed | hayır | A → D | D |
| 19 | [G3-100474-LLAMA](#g3-100474-llama) | ARN | broken | hayır | B → A | B |
| 20 | [G3-100922-R1](#g3-100922-r1) | ARN | broken | hayır | A → B | A |
| 21 | [G3-100922-GPT](#g3-100922-gpt) | ARN | broken | hayır | A → B | A |
| 22 | [G3-200271-LLAMA](#g3-200271-llama) | MOR | wrong_both_changed | hayır | B → D | A |
| 23 | [G3-200598-LLAMA](#g3-200598-llama) | MOR | wrong_both_changed | hayır | B → D | E |

## G3-100769-LLAMA

- **Soru / model:** 100769 (ARN) · `meta/llama-4-scout` · sonuç kimlikleri B00 `4198`, D22 `4202`
- **Geçiş:** `fixed` · B00 **A** → D22 **B** · doğru etiket **B** · D22 uygulandı: evet
- **Prompt hash:** B00 `5ae8060fc12a8fe4` · D22 `0ee5968a7e9f3832`

**D22 eki (gönderilen blok):**

```
SUCCEED(I, some)
```

**İlişkiler ve kör denetim:**

| İlişki | Satır | Gönderildi | Kaynak ifade | Anlam | Önem | Hata | Otomatik işaret |
|---|---|---|---|---|---|---|---|
| G3-100769-R00 | `SUCCEED(I, some)` | sent | "I achieved some of my dreams in life" | doğru | merkezi |  | PRONOUN:unresolved(I,some) |

**Kaynak cümleler:**

> [2] but I was able to finished my studies and achieved some of my dreams in life.

**B00 seçimi (A):** Somehow I thought that having turned fourty a few weeks back, I was past correction. Most of my ideas and views had crystallized into habits. If there was anything I wasn't doing, then I probably would never do it. But watching my two-old nephew play with a butterfly, and show me how many wings it has, something I had never bothered to check, makes me wonder if I am as knowledgeable as I thought I am.

**D22 seçimi (B):** A young dancer was trying her hardest to win the dance contest.  As she practiced every day, she noticed she would trip when she started with her left foot.  Wanting to help her to be in her best shape for the contest, her dance partner said she should always start with her right foot! The day of the contest arrived, and the dancer and her partner won the contest!

**Doğru etiket (B):** A young dancer was trying her hardest to win the dance contest.  As she practiced every day, she noticed she would trip when she started with her left foot.  Wanting to help her to be in her best shape for the contest, her dance partner said she should always start with her right foot! The day of the contest arrived, and the dancer and her partner won the contest!

**Anlatı:** I remember how hard our life before and even now. I have to work and school at the same time but I was able to finished my studies and achieved some of my dreams in life. The personal goal that I had to be satisfied doing anything I wanted to touch was to prepare extremely well for it and see what will be the outcome. This was making me do everything as perfect as possible.

<details><summary>B00 ham yanıt (son 500 karakter)</summary>

```
hasizes hard work, striving for perfection, and achieving goals despite challenges. Candidate narrative A is more about humility and openness to new knowledge, while candidate narrative B is about perseverance and the benefit of advice in achieving success.

## 6: Determine the analogous narrative
Candidate narrative B directly relates to striving for excellence and overcoming challenges through hard work and adaptation, which aligns with the message of the query narrative.

The best answer is A
```
</details>
<details><summary>D22 ham yanıt (son 500 karakter)</summary>

```
rectly relates to these themes by showing how hard work and a strategic adjustment lead to success, mirroring the query narrative's emphasis on preparation and striving for perfection.

## 6: Choose the correct option
Given the analysis, candidate narrative B is more directly analogous to the query narrative because it explicitly discusses achieving success through hard work and strategic effort, similar to the themes of perseverance and striving for perfection in the query narrative.

Answer: B
```
</details>

**Olası mekanizma:** Gözlem: tek satır SUCCEED(I, some) ('I achieved some of my dreams'), kör denetim: doğru, merkezi. Llama yanlış A'dan doğru B'ye geçti. Olası açıklama: merkezi başarı/olay vurgusu atasözü seçiminde ilgili kavramı öne çıkarmış olabilir.
**Belirsizlik:** Tek çekiliş; argüman 'some' bilgi taşımıyor (eksik argüman).
**Karşı açıklama:** 100769 G3 dışı bir sorunun seçeneğinde geçiyor (overlaps.csv: story_appears_as_choice). Değişim gürültü düzeyinde.

## G3-101083-GPT

- **Soru / model:** 101083 (ARN) · `openai/gpt-5.2` · sonuç kimlikleri B00 `4275`, D22 `4277`
- **Geçiş:** `fixed` · B00 **B** → D22 **A** · doğru etiket **A** · D22 uygulandı: evet
- **Prompt hash:** B00 `f891948c37170fae` · D22 `cb87830acd478edc`

**D22 eki (gönderilen blok):**

```
GIVE(they, PERSON_1, ENTITY_1) [modal]
GIVE(ENTITY_2, ENTITY_1) [modal]
Arguments: ENTITY_1 = ticket; ENTITY_2 = person; PERSON_1 = passenger
```

**İlişkiler ve kör denetim:**

| İlişki | Satır | Gönderildi | Kaynak ifade | Anlam | Önem | Hata | Otomatik işaret |
|---|---|---|---|---|---|---|---|
| G3-101083-R00 | `GIVE(they, PERSON_1, ENTITY_1) [modal]` | sent | "they would give two tickets" | doğru | ikincil |  | PRONOUN:unresolved(they), ARG:generic_type, MOD:modal |
| G3-101083-R01 | `GIVE(ENTITY_2, ENTITY_1) [modal]` | sent | "person would be given two tickets in first class" | yanlış | merkezi | rol_yön | ROLE:passive_voice, ARG:give_incomplete, ARG:generic_type, MOD:modal |

**Kaynak cümleler:**

> [1] The airline people at the gate announced over the PA that they would give two tickets to any passenger that would take a later flight.
> [3] After five minutes, the airline employees announced that any person who took a later flight would be given two tickets in first class, and $500 in cash.

**B00 seçimi (B):** A Harvard experiment found that airline passengers tend to have bad feelings towards individual airline gate agents that announced boarding will be delayed, even if the delay was due to bad weather.  The study also confirmed this was not a halo effect where the delay caused bad moods that resulted in bad feelings towards all airline employees present.  Bad feelings were only targeted towards the individuals who made the delay announcements.

**D22 seçimi (A):** At the entrance of the lavish hotel, two agents, disguised as fellow travelers, confidently approached the employees, eager to gain access to classified information. With a sly smile, they whispered coded words, exchanged envelopes, and discreetly slipped cash into the palms of the unsuspecting employees.

**Doğru etiket (A):** At the entrance of the lavish hotel, two agents, disguised as fellow travelers, confidently approached the employees, eager to gain access to classified information. With a sly smile, they whispered coded words, exchanged envelopes, and discreetly slipped cash into the palms of the unsuspecting employees.

**Anlatı:** The man was standing in an airport waiting to board an overbooked flight.  The airline people at the gate announced over the PA that they would give two tickets to any passenger that would take a later flight.  No one moved out of line.  After five minutes, the airline employees announced that any person who took a later flight would be given two tickets in first class, and $500 in cash.  The man moved out of line to talk to the employees.

<details><summary>B00 ham yanıt (son 500 karakter)</summary>

```
Answer: B
```
</details>
<details><summary>D22 ham yanıt (son 500 karakter)</summary>

```
Answer: A
```
</details>

**Olası mekanizma:** Gözlem: iki GIVE satırı; ikincisi GIVE(ENTITY_2, ENTITY_1) [modal] rol/yön hatalı (kör denetim: yanlış, merkezi). GPT yanlış B'den doğru A'ya geçti. Olası açıklama: 'bilet verme' vaadinin [modal] etiketiyle vurgulanması, gerçekleşmemiş vaat temasını belirginleştirmiş olabilir.
**Belirsizlik:** Kazanımda yanlış satır var: 'yanlış NLP ile kazanım' örneği. Hangi satırın etkili olduğu bilinemez.
**Karşı açıklama:** İlk satır doğru ve aynı bilgiyi taşıyor; yanlış satır etkisiz olabilir. Gürültü (%3,8 taban) dışlanamaz.

## G3-200068-R1

- **Soru / model:** 200068 (MOR) · `deepseek/deepseek-r1` · sonuç kimlikleri B00 `4341`, D22 `4346`
- **Geçiş:** `fixed` · B00 **B** → D22 **E** · doğru etiket **E** · D22 uygulandı: evet
- **Prompt hash:** B00 `291d43f4156df205` · D22 `5d71b80ad8b3ec2f`

**D22 eki (gönderilen blok):**

```
HARM(they)
```

**İlişkiler ve kör denetim:**

| İlişki | Satır | Gönderildi | Kaynak ifade | Anlam | Önem | Hata | Otomatik işaret |
|---|---|---|---|---|---|---|---|
| G3-200068-R00 | `HARM(they)` | sent | "that they had killed into one large heap" | doğru | ikincil |  | LESK:abstain, PRONOUN:unresolved(they), ARG:missing_object |

**Kaynak cümleler:**

> [5] The Fox accumulated all that they had killed into one large heap and left to himself the smallest possible morsel.

**B00 seçimi (B):** In partnerships, fairness is tested by power.

**D22 seçimi (E):** Happy is the man who learns from the misfortunes of others.

**Doğru etiket (E):** Happy is the man who learns from the misfortunes of others.

**Anlatı:** The Lion, the Fox and the Ass entered into an agreement to assist each other in the chase. Having secured a large booty, the Lion on their return from the forest asked the Ass to allot his due portion to each of the three partners in the treaty. The Ass carefully divided the spoil into three equal shares and modestly requested the two others to make the first choice. The Lion, bursting out into a great rage, devoured the Ass. Then he requested the Fox to do him the favor to make a division. The Fox accumulated all that they had killed into one large heap and left to himself the smallest possible morsel. The Lion said, Who has taught you, my very excellent fellow, the art of division? You are perfect to a fraction. He replied, I learned it from the Ass, by witnessing his fate.

<details><summary>B00 ham yanıt (son 500 karakter)</summary>

```
Answer: B
```
</details>
<details><summary>D22 ham yanıt (son 500 karakter)</summary>

```
Answer: E
```
</details>

**Olası mekanizma:** Gözlem: tek satır HARM(they) — nesnesiz, kör denetim: doğru, ikincil. R1 yanlış B'den doğru E'ye geçti. Olası açıklama: blok içerik açısından çok zayıf (tek argüman); mekanizmadan çok prompt biçim değişikliğinin (STRUCT başlığı) tetiklediği yeniden akıl yürütme olası.
**Belirsizlik:** Bilgi içeriği neredeyse sıfır bir blokla değişim → biçim/yeniden örnekleme etkisi açıklaması daha güçlü.
**Karşı açıklama:** Saf örnekleme değişkenliği.

## G3-200422-R1

- **Soru / model:** 200422 (MOR) · `deepseek/deepseek-r1` · sonuç kimlikleri B00 `4620`, D22 `4617`
- **Geçiş:** `fixed` · B00 **D** → D22 **E** · doğru etiket **E** · D22 uygulandı: evet
- **Prompt hash:** B00 `a1b5e13806c4ea3a` · D22 `482461577bcb2825`

**D22 eki (gönderilen blok):**

```
DECEIVE(PERSON_1, ENTITY_1)
TRUST(he)
Arguments: ENTITY_1 = lurk; PERSON_1 = Wolf
```

**İlişkiler ve kör denetim:**

| İlişki | Satır | Gönderildi | Kaynak ifade | Anlam | Önem | Hata | Otomatik işaret |
|---|---|---|---|---|---|---|---|
| G3-200422-R00 | `DECEIVE(PERSON_1, ENTITY_1)` | sent | "who lay lurking" | yanlış | ikincil | çok_anlamlı_fiil | SENSE:lie_posture, LESK:abstain, ARG:generic_type |
| G3-200422-R01 | `TRUST(he)` | sent | "to be trusted" | yanlış | merkezi | kapsam_olumsuzluk | LESK:abstain, ROLE:passive_voice, PRONOUN:unresolved(he), ARG:missing_object |

**Kaynak cümleler:**

> [1] The Wolf, who lay lurking just by, heard this charge given; and soon after came and knocked at the door, counterfeiting the voice of the Goat, and desiring to be admitted.
> [2] The Kid, looking out at a window, and finding the cheat, bid him go about his business; for, however he might imitate a Goat's voice, yet he appeared too much like a Wolf to be trusted.

**B00 seçimi (D):** Caring hearts can see through counterfeit desires.

**D22 seçimi (E):** A hypocrite can usually be found out.

**Doğru etiket (E):** A hypocrite can usually be found out.

**Anlatı:** The Goat, going abroad to feed, shut up her young Kid at borne, charging him to bolt the door fast, and open it to nobody, till she herself should return. The Wolf, who lay lurking just by, heard this charge given; and soon after came and knocked at the door, counterfeiting the voice of the Goat, and desiring to be admitted. The Kid, looking out at a window, and finding the cheat, bid him go about his business; for, however he might imitate a Goat's voice, yet he appeared too much like a Wolf to be trusted.

<details><summary>B00 ham yanıt (son 500 karakter)</summary>

```
Answer: D
```
</details>
<details><summary>D22 ham yanıt (son 500 karakter)</summary>

```
Answer: E
```
</details>

**Olası mekanizma:** Gözlem: iki satır da kör denetimde yanlış: DECEIVE(PERSON_1, ENTITY_1) 'who lay lurking' ('lie' = pusuda yatmak, aldatmak değil) ve TRUST(he) 'too much like a Wolf to be trusted' (olumsuzluk kapsamı kaçmış: güvenilmez → TRUST). R1 yanlış D'den doğru E'ye ('ikiyüzlü genellikle ortaya çıkar') geçti. Olası açıklama: anlam olarak yanlış DECEIVE satırı, anlatının gerçek teması olan aldatmaya (kurt keçinin sesini taklit ediyor) TESADÜFEN uyuyor; bu, 'yanlış NLP ile kazanım' olgusunun net örneğidir.
**Belirsizlik:** R1 yanıtı yalnız 'Answer: X'. Kazanç tek çekiliş.
**Karşı açıklama:** Anlatı zaten aldatma içeriyor; GPT ve Llama B00'da zaten E'yi (doğru) seçmişti; blok olmadan da E'ye ulaşılabiliyor. Kazanç, yöntemin doğruluğuyla değil tesadüfi tema örtüşmesiyle ilgili: güvenilir bir mekanizma değildir.

## G3-200488-LLAMA

- **Soru / model:** 200488 (MOR) · `meta/llama-4-scout` · sonuç kimlikleri B00 `4666`, D22 `4668`
- **Geçiş:** `fixed` · B00 **E** → D22 **A** · doğru etiket **A** · D22 uygulandı: evet
- **Prompt hash:** B00 `6882cc05546e90dc` · D22 `813c6550f1113c58`

**D22 eki (gönderilen blok):**

```
LOSE(ENTITY_1, ENTITY_2)
Arguments: ENTITY_1 = donkey; ENTITY_2 = footing
```

**İlişkiler ve kör denetim:**

| İlişki | Satır | Gönderildi | Kaynak ifade | Anlam | Önem | Hata | Otomatik işaret |
|---|---|---|---|---|---|---|---|
| G3-200488-R00 | `LOSE(ENTITY_1, ENTITY_2)` | sent | "At a certain moment the donkey lost his footing" | yanlış | ikincil | deyim | SENSE:lose_idiom, LESK:abstain, ARG:generic_type |

**Kaynak cümleler:**

> [2] At a certain moment, the donkey accidentally lost his footing and fell straight into a stream.

**B00 seçimi (E):** Cunning minds see wicked traps.

**D22 seçimi (A):** You can fool someone only so many times.

**Doğru etiket (A):** You can fool someone only so many times.

**Anlatı:** A merchant who owned a donkey heard that salt was cheaper by the seashore, so he decided to go into the salt business. He went and loaded his donkey with salt and then headed back home. At a certain moment, the donkey accidentally lost his footing and fell straight into a stream. This caused the salt to dissolve, making his load lighter. The donkey was thus able to rise easily to his feet and enjoy a less taxing journey home. The merchant sold what was left of the salt and led the donkey back again to load him with an even greater cargo than before. As the donkey made his way with difficulty back to the stream where he had fallen before, he sank to his knees on purpose this time. Then, after his cargo had dissolved in the water, he leaped nimbly to his feet, delighted to have turned the situation to his advantage, or so he thought. The merchant realized what was happening and decided tha … [kesildi; tam metin questions.jsonl, 1225 karakter]

<details><summary>B00 ham yanıt (son 500 karakter)</summary>

```
 be used to outwit others, which aligns with the merchant's actions in response to the donkey's cunning.

## 4: Choose the best option
The story highlights the cleverness of both the donkey and the merchant. The donkey tries to find a way to make its task easier through cunning, and the merchant, not being outsmarted, turns the situation to his advantage. The best moral that represents the lesson of this fable seems to be related to cunning and the consequences of actions.

The best answer is E.
```
</details>
<details><summary>D22 ham yanıt (son 500 karakter)</summary>

```
aution against overconfidence in one's cunning.
- Option E: "Cunning minds see wicked traps." This suggests that cleverness can lead to trouble, which aligns with the donkey's situation.

## 4: Choose the best option
The story highlights the donkey's cunning and how it ultimately leads to a worse situation for him, thanks to the merchant's clever response. The best moral that represents the lesson of this fable seems to be related to the consequences of cunning and deceit.

The best answer is A.
```
</details>

**Olası mekanizma:** Gözlem: LOSE(ENTITY_1, ENTITY_2) 'the donkey lost his footing' — deyim ('ayağı kaydı'), mal kaybı değil (kör denetim: yanlış, deyim). Llama yanlış E'den doğru A'ya geçti. Olası açıklama: yanlış satırın taşıdığı 'kayıp' teması dersle tesadüfen uyumlu olabilir; ya da biçim etkisi.
**Belirsizlik:** 'Yanlış NLP ile kazanım' örneği.
**Karşı açıklama:** Gürültü (%3,8 taban).

## G3-300007-LLAMA

- **Soru / model:** 300007 (ANB) · `meta/llama-4-scout` · sonuç kimlikleri B00 `3920`, D22 `3923`
- **Geçiş:** `fixed` · B00 **C** → D22 **A** · doğru etiket **A** · D22 uygulandı: evet
- **Prompt hash:** B00 `60dade1cb4b8eaf1` · D22 `2c96f5cc3c676996`

**D22 eki (gönderilen blok):**

```
DECEIVE(OBJECT_1, you)
Arguments: OBJECT_1 = clothes
```

**İlişkiler ve kör denetim:**

| İlişki | Satır | Gönderildi | Kaynak ifade | Anlam | Önem | Hata | Otomatik işaret |
|---|---|---|---|---|---|---|---|
| G3-300007-R00 | `DECEIVE(OBJECT_1, you)` | sent | "his clothes fool you" | yanlış | merkezi | kip_inanç | PRONOUN:unresolved(you) |

**Kaynak cümleler:**

> [0] Don't let his clothes fool you.

**B00 seçimi (C):** I've been cooking for the majority of my life, and over the years, I've accumulated an impressive array of cooking utensils. Some of them are shiny and new, flaunting an array of fancy features. Lately, there's been a new utensil in the market that's been getting quite a buzz; it's sleek, multifunctional, and apparently worth the hefty price tag. Even so, I'm not tempted.

To me, nothing can replace my old pan. It's a simple, nondescript thing, with a worn-out handle and the faint traces of countless meals. It's this pan that has been my trusty companion in preparing countless family meals and festive feasts. The new utensil may have the latest features, but it does not have the countless me … [kesildi; tam metin questions.jsonl, 914 karakter]

**D22 seçimi (A):** From the outside looking in, the life of royals seems absolutely enchanting. The lavish parties, glamorous clothing, and adoring public give off an impression of a fairy-tale existence. Yet, behind the golden palace gates and beneath the jewel-encrusted crowns, the reality is far from this romantic image.

In truth, the daily life of a royal is dictated by endless duties and responsibilities. They are constantly under public scrutiny, with every action dissected and discussed by media across the globe. Personal privacy is a luxury they cannot afford, and the pressures can be truly crippling.

At times, the royal life is a lonely one. It is not often that they can form genuine, trusting relat … [kesildi; tam metin questions.jsonl, 1129 karakter]

**Doğru etiket (A):** From the outside looking in, the life of royals seems absolutely enchanting. The lavish parties, glamorous clothing, and adoring public give off an impression of a fairy-tale existence. Yet, behind the golden palace gates and beneath the jewel-encrusted crowns, the reality is far from this romantic image.

In truth, the daily life of a royal is dictated by endless duties and responsibilities. They are constantly under public scrutiny, with every action dissected and discussed by media across the globe. Personal privacy is a luxury they cannot afford, and the pressures can be truly crippling.

At times, the royal life is a lonely one. It is not often that they can form genuine, trusting relat … [kesildi; tam metin questions.jsonl, 1129 karakter]

**Anlatı:** Don't let his clothes fool you. He may dress himself in simple clothes without logos, but he is actually a millionaire. Meet James Harrison, a self-made millionaire who lives in New York City. He made his fortune in the tech industry but chose to remain humble and unassuming despite his wealth. 

Every morning, he puts on the same attire: a plain black t-shirt, khaki pants, and worn-out sneakers. To the average eye, he appears to be just another face in the crowd. He spends his days not in opulent boardrooms, but rather in quaint cafes, where he is always absorbed in either a novel or his laptop, ever curious and eager to learn. 

James prefers solitude and discretion over the fanfare associated with high society. He believes that true worth isn't measured by the price tag on your clothes but by the richness of your character and the value you bring to society. At the end of the day, Jam … [kesildi; tam metin questions.jsonl, 1002 karakter]

<details><summary>B00 ham yanıt (son 500 karakter)</summary>

```
d responsibility.
- Candidate story C highlights the preference for reliability and sentimental value over new, flashy items.
- Candidate story D is about honesty and resilience.

## 8: Determine the most analogous story
The query story emphasizes looking beyond surface appearances to the true worth of a person. Candidate story A similarly looks beyond the glamour of royal life to its drawbacks, emphasizing that true worth or happiness isn't found in luxury or appearances.

The best answer is C.
```
</details>
<details><summary>D22 ham yanıt (son 500 karakter)</summary>

```
eme of not judging based on appearances or material wealth.

## 7: Determine the analogous story
The story that best aligns with the query story's message about not judging by appearances and understanding the value of inner qualities over external ones is candidate story A. It directly addresses the idea that what appears glamorous or desirable might not reflect the true nature of a situation, similar to how James Harrison's simple appearance belies his wealth and values.

The best answer is A.
```
</details>

**Olası mekanizma:** Gözlem: tek satır DECEIVE(OBJECT_1, you) 'Don't let his clothes fool you' — olumsuz emir kipi kaçmış, gerçekleşmiş aldatma gibi sunulmuş (kör denetim: yanlış, kip/inanç). Llama C'den doğru A'ya geçti. ÖNEMLİ: Llama'nın B00 yanıtı akıl yürütmede 'Candidate story A similarly looks beyond the glamour…' diyerek A'yı gerekçelendirip son satırda 'The best answer is C.' yazıyor; yani B00 hatası bir son-satır tutarsızlığıdır (akıl yürütme A'yı seçmiş). D22 yanıtı tutarlı biçimde A diyor.
**Belirsizlik:** Bu vakada kazanç büyük olasılıkla bloktan değil, B00 çekilişindeki cevap-satırı tutarsızlığından geliyor. Ayrıştırıcı doğru çalışıyor (son satırı okuyor).
**Karşı açıklama:** Görünüş/aldatma teması, yanlış kipte bile, anlatının ana temasıyla örtüşüyor. 300007 ayrıca başka bir AnaloBench sorusunun (300035) seçeneği olarak ana kümede geçiyor (overlaps.csv).

## G3-300007-GPT

- **Soru / model:** 300007 (ANB) · `openai/gpt-5.2` · sonuç kimlikleri B00 `3917`, D22 `3918`
- **Geçiş:** `fixed` · B00 **C** → D22 **A** · doğru etiket **A** · D22 uygulandı: evet
- **Prompt hash:** B00 `60dade1cb4b8eaf1` · D22 `2c96f5cc3c676996`

**D22 eki (gönderilen blok):**

```
DECEIVE(OBJECT_1, you)
Arguments: OBJECT_1 = clothes
```

**İlişkiler ve kör denetim:**

| İlişki | Satır | Gönderildi | Kaynak ifade | Anlam | Önem | Hata | Otomatik işaret |
|---|---|---|---|---|---|---|---|
| G3-300007-R00 | `DECEIVE(OBJECT_1, you)` | sent | "his clothes fool you" | yanlış | merkezi | kip_inanç | PRONOUN:unresolved(you) |

**Kaynak cümleler:**

> [0] Don't let his clothes fool you.

**B00 seçimi (C):** I've been cooking for the majority of my life, and over the years, I've accumulated an impressive array of cooking utensils. Some of them are shiny and new, flaunting an array of fancy features. Lately, there's been a new utensil in the market that's been getting quite a buzz; it's sleek, multifunctional, and apparently worth the hefty price tag. Even so, I'm not tempted.

To me, nothing can replace my old pan. It's a simple, nondescript thing, with a worn-out handle and the faint traces of countless meals. It's this pan that has been my trusty companion in preparing countless family meals and festive feasts. The new utensil may have the latest features, but it does not have the countless me … [kesildi; tam metin questions.jsonl, 914 karakter]

**D22 seçimi (A):** From the outside looking in, the life of royals seems absolutely enchanting. The lavish parties, glamorous clothing, and adoring public give off an impression of a fairy-tale existence. Yet, behind the golden palace gates and beneath the jewel-encrusted crowns, the reality is far from this romantic image.

In truth, the daily life of a royal is dictated by endless duties and responsibilities. They are constantly under public scrutiny, with every action dissected and discussed by media across the globe. Personal privacy is a luxury they cannot afford, and the pressures can be truly crippling.

At times, the royal life is a lonely one. It is not often that they can form genuine, trusting relat … [kesildi; tam metin questions.jsonl, 1129 karakter]

**Doğru etiket (A):** From the outside looking in, the life of royals seems absolutely enchanting. The lavish parties, glamorous clothing, and adoring public give off an impression of a fairy-tale existence. Yet, behind the golden palace gates and beneath the jewel-encrusted crowns, the reality is far from this romantic image.

In truth, the daily life of a royal is dictated by endless duties and responsibilities. They are constantly under public scrutiny, with every action dissected and discussed by media across the globe. Personal privacy is a luxury they cannot afford, and the pressures can be truly crippling.

At times, the royal life is a lonely one. It is not often that they can form genuine, trusting relat … [kesildi; tam metin questions.jsonl, 1129 karakter]

**Anlatı:** Don't let his clothes fool you. He may dress himself in simple clothes without logos, but he is actually a millionaire. Meet James Harrison, a self-made millionaire who lives in New York City. He made his fortune in the tech industry but chose to remain humble and unassuming despite his wealth. 

Every morning, he puts on the same attire: a plain black t-shirt, khaki pants, and worn-out sneakers. To the average eye, he appears to be just another face in the crowd. He spends his days not in opulent boardrooms, but rather in quaint cafes, where he is always absorbed in either a novel or his laptop, ever curious and eager to learn. 

James prefers solitude and discretion over the fanfare associated with high society. He believes that true worth isn't measured by the price tag on your clothes but by the richness of your character and the value you bring to society. At the end of the day, Jam … [kesildi; tam metin questions.jsonl, 1002 karakter]

<details><summary>B00 ham yanıt (son 500 karakter)</summary>

```
Answer: C
```
</details>
<details><summary>D22 ham yanıt (son 500 karakter)</summary>

```
Answer: A
```
</details>

**Olası mekanizma:** Gözlem: aynı yanlış kipli DECEIVE satırı. GPT C'den doğru A'ya geçti. Olası açıklama: 'görünüş aldatır' teması bu yanlış kipli satırla da öne çıkıyor; tema anlatının asıl dersiyle uyumlu olduğundan yanlış satır tesadüfen yardım ediyor olabilir.
**Belirsizlik:** GPT yanıtı yalnız 'Answer: X'. R1 iki koşulda da C (yanlış) seçti. 300007 tek başına H1 farkını +0,4'ten 0,0'a indiriyor (leave_one_out.csv): toplam etki tek bir soruya bağlı.
**Karşı açıklama:** Uzun AnaloBench seçeneklerinde (A ve C görünüş/gerçeklik temalı) model zaten sınırda; gürültü dışlanamaz. CR geri kurulumu bu soruda doğrulandı (prompt hash eşleşiyor).

## G3-100373-R1

- **Soru / model:** 100373 (ARN) · `deepseek/deepseek-r1` · sonuç kimlikleri B00 `4105`, D22 `4113`
- **Geçiş:** `broken` · B00 **A** → D22 **B** · doğru etiket **A** · D22 uygulandı: evet
- **Prompt hash:** B00 `b57812cc0702ddc0` · D22 `9ea0844b6b4979f9`

**D22 eki (gönderilen blok):**

```
SUCCEED(she, RESOURCE_1)
RECEIVE(she, ENTITY_1)
Arguments: ENTITY_1 = proposal; RESOURCE_1 = funds
```

**İlişkiler ve kör denetim:**

| İlişki | Satır | Gönderildi | Kaynak ifade | Anlam | Önem | Hata | Otomatik işaret |
|---|---|---|---|---|---|---|---|
| G3-100373-R00 | `SUCCEED(she, RESOURCE_1)` | sent | "managing her own funds" | yanlış | ikincil | çok_anlamlı_fiil | SENSE:manage_administer, LESK:abstain, PRONOUN:unresolved(she) |
| G3-100373-R01 | `RECEIVE(she, ENTITY_1)` | sent | "she received a marriage proposal" | doğru | ikincil |  | LESK:lexname_mismatch(verb.stative), PRONOUN:unresolved(she), ARG:generic_type |

**Kaynak cümleler:**

> [2] As she grew up and started managing her own funds, she soon realized that the small packages were the ones that cost more money.
> [3] This was particularly clear when she received a marriage proposal and her boyfriend showed her an expensive diamond ring housed in a small box.

**B00 seçimi (A):** Jim was surprised that just a small change in his routine resulted in a massive improvement to his productivity.

**D22 seçimi (B):** Sue went on vacation, and met Matt. She was so excited. He was good looking, fun to be with, and he had a good job. They seemed to fall in love right away, and decided to get married. But as their day to day married life began to unfold, she realized she was miserable. Matt was not very attentive to her, and he liked to spend the weekends golfing with his friends. This was not the life she wanted.

**Doğru etiket (A):** Jim was surprised that just a small change in his routine resulted in a massive improvement to his productivity.

**Anlatı:** Ellie loved looking at the packages under the Christmas tree each year.  She would open the biggest one first, then work her way down.  As she grew up and started managing her own funds, she soon realized that the small packages were the ones that cost more money.  This was particularly clear when she received a marriage proposal and her boyfriend showed her an expensive diamond ring housed in a small box.

<details><summary>B00 ham yanıt (son 500 karakter)</summary>

```
Answer: A
```
</details>
<details><summary>D22 ham yanıt (son 500 karakter)</summary>

```
Answer: B
```
</details>

**Olası mekanizma:** Gözlem: D22 'managing her own funds' ifadesini SUCCEED(she, RESOURCE_1) yazdı (kör denetim: yanlış, çok anlamlı fiil — 'manage' burada 'yönetmek', 'başarmak' değil). İkinci satır RECEIVE(she, ENTITY_1) (evlilik teklifi) doğru. R1 doğru A'dan (küçük değişiklik → büyük etki) B'ye (evlilik/hayal kırıklığı hikâyesi) geçti. Olası açıklama: RECEIVE(evlilik teklifi) ve SUCCEED satırları, anlatının yüzeysel 'evlilik' içeriğini öne çıkarıp evlilik geçen B seçeneğine yüzey benzerliğini artırmış olabilir.
**Belirsizlik:** R1 yanıtı yalnız 'Answer: X' satırını içeriyor (akıl yürütme izi yok); hangi satırın etkili olduğu gözlenemez.
**Karşı açıklama:** Karşı kanıt: GPT ve Llama aynı blokla değişmedi. Yanlış satır (SUCCEED) yerine doğru satırın (RECEIVE) yüzey içeriği etkili olmuş olabilir; o durumda kayıp 'yanlış NLP' değil 'doğru ama ikincil NLP' kaynaklıdır.

## G3-200118-LLAMA

- **Soru / model:** 200118 (MOR) · `meta/llama-4-scout` · sonuç kimlikleri B00 `4381`, D22 `4385`
- **Geçiş:** `broken` · B00 **C** → D22 **B** · doğru etiket **C** · D22 uygulandı: evet
- **Prompt hash:** B00 `2bb1525883e103e8` · D22 `bc1b33a0cc2864cd`

**D22 eki (gönderilen blok):**

```
DECEIVE(something, ENTITY_1)
Arguments: ENTITY_1 = snow
```

**İlişkiler ve kör denetim:**

| İlişki | Satır | Gönderildi | Kaynak ifade | Anlam | Önem | Hata | Otomatik işaret |
|---|---|---|---|---|---|---|---|
| G3-200118-R00 | `DECEIVE(something, ENTITY_1)` | sent | "something black lying on the snow" | yanlış | ikincil | çok_anlamlı_fiil | SENSE:lie_posture, LESK:abstain, PRONOUN:unresolved(something), ARG:generic_type |

**Kaynak cümleler:**

> [0] One wintry day a Woodman was tramping home from his work when he saw something black lying on the snow.

**B00 seçimi (C):** No gratitude from the wicked.

**D22 seçimi (B):** Compassion can reveal hidden dangers.

**Doğru etiket (C):** No gratitude from the wicked.

**Anlatı:** One wintry day a Woodman was tramping home from his work when he saw something black lying on the snow. When he came closer he saw it was a Serpent to all appearance dead. But he took it up and put it in his bosom to warm while he hurried home. As soon as he got indoors he put the Serpent down on the hearth before the fire. The children watched it and saw it slowly come to life again. Then one of them stooped down to stroke it, but the Serpent raised its head and put out its fangs and was about to sting the child to death. So the Woodman seized his axe, and with one stroke cut the Serpent in two.

<details><summary>B00 ham yanıt (son 500 karakter)</summary>

```
rous force is not enough, deceptive cleverness must be used instead." There's no indication that cleverness was used; the Woodman simply reacted to protect his child.
- Option E: "Honor the customs of the household you enter." This doesn't relate to the story.

## 5: Choose the best option
The story clearly illustrates that the serpent, being wicked, showed no gratitude for the Woodman's kindness and instead sought to harm him. This directly aligns with Option C.

The final answer is: 
Answer: C
```
</details>
<details><summary>D22 ham yanıt (son 500 karakter)</summary>

```
eme.

## 6: Final decision
Between B and C, B ("Compassion can reveal hidden dangers.") seems to capture the essence of what happens when the Woodman shows kindness to the serpent, only to have it reveal its true nature. C ("No gratitude from the wicked.") is also a strong candidate because it highlights the serpent's lack of gratitude. However, B is more directly related to the events of the story and the lesson learned about dealing with potentially dangerous situations.

The best answer is B.
```
</details>

**Olası mekanizma:** Gözlem: D22 'something black lying on the snow' ifadesini DECEIVE(something, ENTITY_1) yazdı — 'lie' fiilinin 'uzanmak' anlamı 'yalan söylemek' sanıldı (kör denetim: yanlış, çok anlamlı fiil). Llama doğru C'den ('kötüden şükran beklenmez') B'ye ('şefkat gizli tehlikeleri açığa çıkarır') geçti. D22 yanıtı açıkça 'gizli tehlike / gerçek doğasını gösterme' temasına kaydı. Olası açıklama: sahte DECEIVE satırı aldatma/gizlilik temasını anlatıya enjekte etti; A ('merak aldatmacayı ortaya çıkarır') ve B ('gizli tehlike') bu temaya yakın.
**Belirsizlik:** Llama B00 yanıtında da B ve C'yi tartıştı; D22 yanıtı 'C de güçlü aday' diyor — sınırda bir karar.
**Karşı açıklama:** Diğer iki model aynı blokla doğru kaldı. Seçim B/C arasında kararsız bir modelde gürültüyle de devrilebilirdi. Yine de anlamca yanlış ve temaya yön veren tek satırın varlığı 'yanlış NLP ile kayıp' açıklamasını destekleyen en net vakadır.

## G3-200266-GPT

- **Soru / model:** 200266 (MOR) · `openai/gpt-5.2` · sonuç kimlikleri B00 `4478`, D22 `4481`
- **Geçiş:** `broken` · B00 **C** → D22 **E** · doğru etiket **C** · D22 uygulandı: evet
- **Prompt hash:** B00 `40aef9906de05f3b` · D22 `735afba033021005`

**D22 eki (gönderilen blok):**

```
GAIN(he, ANIMAL_1)
HARM(ANIMAL_2, him)
Arguments: ANIMAL_1 = lion; ANIMAL_2 = crocodile
```

**İlişkiler ve kör denetim:**

| İlişki | Satır | Gönderildi | Kaynak ifade | Anlam | Önem | Hata | Otomatik işaret |
|---|---|---|---|---|---|---|---|
| G3-200266-R00 | `GAIN(he, ANIMAL_1)` | sent | "he found a lion" | yanlış | ikincil | çok_anlamlı_fiil | SENSE:find_encounter_or_judge, LESK:lexname_mismatch(verb.perception), PRONOUN:unresolved(he), PRONOUN:multiple_candidates |
| G3-200266-R01 | `HARM(ANIMAL_2, him)` | sent | "a crocodile devoured him" | doğru | merkezi |  | LESK:abstain, PRONOUN:unresolved(him), PRONOUN:multiple_candidates |

**Kaynak cümleler:**

> [1] He reached the river Nile and when he found a lion there, he was afraid and climbed up a tree; in the tree, he saw a snake and was practically scared to death, so he threw himself into the river, where a crocodile devoured him.

**B00 seçimi (C):** Those who commit grave wrongs cannot escape justice.

**D22 seçimi (E):** In haste to escape fear, one may fall into greater danger.

**Doğru etiket (C):** Those who commit grave wrongs cannot escape justice.

**Anlatı:** A man had committed a murder and was being pursued by the victim's relatives. He reached the river Nile and when he found a lion there, he was afraid and climbed up a tree; in the tree, he saw a snake and was practically scared to death, so he threw himself into the river, where a crocodile devoured him.

<details><summary>B00 ham yanıt (son 500 karakter)</summary>

```
Answer: C
```
</details>
<details><summary>D22 ham yanıt (son 500 karakter)</summary>

```
Answer: E
```
</details>

**Olası mekanizma:** Gözlem: D22 'he found a lion' ifadesini GAIN(he, ANIMAL_1) yazdı — 'find' burada 'rastlamak', 'edinmek' değil (kör denetim: yanlış, çok anlamlı fiil); ikinci satır HARM(ANIMAL_2, him) (timsah onu yuttu) doğru ve merkezi. GPT doğru C'den ('ağır suç işleyen adaletten kaçamaz') E'ye ('korkudan kaçarken daha büyük tehlikeye düşmek') geçti. Olası açıklama: blok suç/kovalanma (cinayet) bilgisini içermiyor, yalnız aslan ve timsah olaylarını öne çıkarıyor; bu, anlatıyı 'tehlikeden tehlikeye düşme' olarak çerçeveleyip E'yi güçlendiriyor. Hata salt anlam hatası değil, önem seçimi hatası: merkezi olay (cinayet → kaçış → ceza) blokta yok.
**Belirsizlik:** GPT yanıtı yalnız 'Answer: X'. E seçeneği anlatının yüzeyiyle de güçlü örtüşüyor (çeldirici kuvvetli).
**Karşı açıklama:** Doğru HARM satırı tek başına da E'yi destekler; yani kayıp 'doğru ama seçici NLP' ile de açıklanabilir. Llama ve R1 değişmedi.

## G3-200311-LLAMA

- **Soru / model:** 200311 (MOR) · `meta/llama-4-scout` · sonuç kimlikleri B00 `4527`, D22 `4530`
- **Geçiş:** `broken` · B00 **D** → D22 **E** · doğru etiket **D** · D22 uygulandı: evet
- **Prompt hash:** B00 `8cbc65ec9f61b6dc` · D22 `b4416ebe6b0fc7b8`

**D22 eki (gönderilen blok):**

```
GAIN(ENTITY_1)
Arguments: ENTITY_1 = other
```

**İlişkiler ve kör denetim:**

| İlişki | Satır | Gönderildi | Kaynak ifade | Anlam | Önem | Hata | Otomatik işaret |
|---|---|---|---|---|---|---|---|
| G3-200311-R00 | `GAIN(ENTITY_1)` | sent | "that others earn" | doğru | ikincil |  | LESK:abstain, ARG:missing_object, ARG:generic_type |

**Kaynak cümleler:**

> [6] Since he didn't teach me how to work, I only know how to eat the food that others earn.'

**B00 seçimi (D):** Do not blame others for the circumstances of their upbringing.

**D22 seçimi (E):** Responsibility outshines negligence.

**Doğru etiket (D):** Do not blame others for the circumstances of their upbringing.

**Anlatı:** There was a man who had two dogs. He taught one to hunt and the other to be a watchdog. Whenever the hunting dog caught something, the watchdog would also share in the spoils. This made the hunting dog angry at the watchdog, since he had to work for everything he had while the watchdog lived off the fruits of his labour without doing anything. The watchdog retorted, 'Don't blame me! It's our master's fault. Since he didn't teach me how to work, I only know how to eat the food that others earn.'

<details><summary>B00 ham yanıt (son 500 karakter)</summary>

```
 issue of the hunting dog's work ethic versus the watchdog's lack of effort and the master's role in their upbringing.

## 5: Choose the best moral
The fable essentially teaches that one's circumstances or behavior can be a result of how they were taught or the opportunities they were given. The watchdog's situation is a result of the master's actions (or lack thereof), and this points towards a moral about responsibility and the consequences of one's actions or inactions.

The best answer is D.
```
</details>
<details><summary>D22 ham yanıt (son 500 karakter)</summary>

```
ther does not, highlighting the value of responsibility.

## 5: Choose the best option.
The fable seems to highlight the importance of teaching or training (responsibility) and the consequences of not doing so (negligence). The watchdog's response shifts the blame to the master, implying that with proper training, the watchdog could have contributed. Thus, the moral that best fits is related to responsibility and not blaming others for one's own lack of effort or training.

The best answer is E.
```
</details>

**Olası mekanizma:** Gözlem: tek satır GAIN(ENTITY_1) ('the food that others earn'), özne eksik, kör denetim: doğru, ikincil. Llama doğru D'den ('başkalarını yetiştirilme koşulları için suçlama') E'ye ('sorumluluk ihmalden üstündür') geçti. D22 yanıtı sorumluluk/emek temasına kaydı. Olası açıklama: 'kazanmak' satırı emek-kazanç karşıtlığını öne çıkarıp sorumluluk temasını (E) güçlendirmiş olabilir; anlatının ana noktası (suçu efendiye atma) blokta yok.
**Belirsizlik:** Doğru ama ikincil ve eksik argümanlı tek satır: 'doğru NLP ile kayıp' örneği.
**Karşı açıklama:** Llama B00 yanıtında da sorumluluk temasını tartışıyor; D ve E arasında sınırda. Gürültü dışlanamaz.

## G3-200447-LLAMA

- **Soru / model:** 200447 (MOR) · `meta/llama-4-scout` · sonuç kimlikleri B00 `4635`, D22 `4640`
- **Geçiş:** `broken` · B00 **C** → D22 **B** · doğru etiket **C** · D22 uygulandı: evet
- **Prompt hash:** B00 `8858d042960f9265` · D22 `f2dba41f217f4ab4`

**D22 eki (gönderilen blok):**

```
HARM(PERSON_1, them)
GAIN(PERSON_1, RESOURCE_1)
LOSE(ANIMAL_1, RESOURCE_2)
NOT LOSE(I)
Arguments: ANIMAL_1 = mule; PERSON_1 = robber; RESOURCE_1 = money; RESOURCE_2 = riches
```

**İlişkiler ve kör denetim:**

| İlişki | Satır | Gönderildi | Kaynak ifade | Anlam | Önem | Hata | Otomatik işaret |
|---|---|---|---|---|---|---|---|
| G3-200447-R00 | `HARM(PERSON_1, them)` | sent | "who attacked them from an ambush" | doğru | merkezi |  | PRONOUN:unresolved(them), PRONOUN:multiple_candidates |
| G3-200447-R01 | `GAIN(PERSON_1, RESOURCE_1)` | sent | "the robbers stole his money" | doğru | merkezi |  | LESK:abstain, NEG:scope_risk |
| G3-200447-R02 | `LOSE(ANIMAL_1, RESOURCE_2)` | sent | "who had lost all his riches" | doğru | merkezi |  | POLYSEMY_RISK:lose, LESK:abstain |
| G3-200447-R03 | `NOT LOSE(I)` | sent | "I lost none of my possessions" | doğru | merkezi |  | POLYSEMY_RISK:lose, LESK:abstain, PRONOUN:unresolved(I), PRONOUN:multiple_candidates |

**Kaynak cümleler:**

> [2] All of a sudden, the mules were set upon by robbers who attacked them from an ambush.
> [3] In the violent struggle, the rich mule was slashed with a sword and the robbers stole his money, yet they paid no attention at all to the worthless barley.
> [4] When the mule who had lost all his riches began to complain, the other mule declared, 'As for me, I am quite content to have been treated with contempt: it means that I suffered no injury and lost none of my possessions!'

**B00 seçimi (C):** There is little risk in being poor, while being rich can get you into trouble.

**D22 seçimi (B):** Pride often precedes injury.

**Doğru etiket (C):** There is little risk in being poor, while being rich can get you into trouble.

**Anlatı:** Two mules were walking along, weighed down by two different loads: one mule was laden with bags full of money, while the other mule was carrying sacks stuffed with barley. The mule who was flush with money proudly lifted his head, tossing the little bell on his neck back and forth, while his companion simply followed along at a calm and quiet pace. All of a sudden, the mules were set upon by robbers who attacked them from an ambush. In the violent struggle, the rich mule was slashed with a sword and the robbers stole his money, yet they paid no attention at all to the worthless barley. When the mule who had lost all his riches began to complain, the other mule declared, 'As for me, I am quite content to have been treated with contempt: it means that I suffered no injury and lost none of my possessions!'

<details><summary>B00 ham yanıt (son 500 karakter)</summary>

```
ts one's experience but doesn't directly address the risk aspect.
- Option E: "Courage in words means nothing if you flee in danger." This doesn't apply to the story, as neither mule's courage is being questioned.

## 5: Choose the best option
The story highlights that having valuable possessions (like money) can attract trouble and lead to loss, while having less valuable possessions (like barley) results in less risk and trouble. This aligns best with option C.

The final answer is: 
Answer: C
```
</details>
<details><summary>D22 ham yanıt (son 500 karakter)</summary>

```
 having valuable possessions can lead to trouble.

## 6: Final evaluation
Option B, "Pride often precedes injury," seems to directly relate to the moral lesson of the fable, as the mule with the money is portrayed as proud and subsequently suffers. Option C also captures a truth from the story but let's ensure it's the best fit. The story does imply that being rich (and proud of it) led to trouble, but it's more about the visibility and attractiveness of wealth to thieves.

The best answer is B.
```
</details>

**Olası mekanizma:** Gözlem: dört satırın hepsi kör denetimde doğru ve merkezi (saldırı, para çalınması, servet kaybı, 'hiçbir şey kaybetmedim'). Llama doğru C'den ('yoksul olmakta risk azdır, zenginlik başa dert açar') B'ye ('kibir yaralanmadan önce gelir') geçti; D22 yanıtı 'gururlu katır sonunda zarar gördü' dedi. Olası açıklama: blok kayıp/zarar olaylarını yoğun biçimde vurguluyor; 'kibir → zarar' zinciri (anlatıda gururlu katır baş kaldırıyor) bu vurgu ile daha belirgin hale geliyor ve B çeldiricisini güçlendiriyor.
**Belirsizlik:** Bu 'doğru NLP ile kayıp' örneği: ilişki çıkarımı doğru, ama hangi olayların vurgulandığı (zarar) ders seçimini çeldiriciye kaydırıyor. Sorun anlam değil, önem/çerçeve.
**Karşı açıklama:** Llama D22 yanıtında C'yi de güçlü aday olarak andı (sınırda karar). GPT ve R1 değişmedi.

## G3-200626-R1

- **Soru / model:** 200626 (MOR) · `deepseek/deepseek-r1` · sonuç kimlikleri B00 `4776`, D22 `4774`
- **Geçiş:** `wrong_both_changed` · B00 **C** → D22 **D** · doğru etiket **A** · D22 uygulandı: evet
- **Prompt hash:** B00 `55a12af43eec6832` · D22 `fb5525044004f632`

**D22 eki (gönderilen blok):**

```
NOT HARM(she, PERSON_1) [reported, not asserted]
NOT HARM(he, her) [modal]
Arguments: PERSON_1 = man
```

**İlişkiler ve kör denetim:**

| İlişki | Satır | Gönderildi | Kaynak ifade | Anlam | Önem | Hata | Otomatik işaret |
|---|---|---|---|---|---|---|---|
| G3-200626-R00 | `NOT HARM(she, PERSON_1) [reported, not asserted]` | sent | "she never harmed the Country-man" | doğru | merkezi |  | PRONOUN:unresolved(she), PRONOUN:multiple_candidates, NEG:negated, MOD:reported |
| G3-200626-R01 | `NOT HARM(he, her) [modal]` | sent | "he wouldn't harm her" | doğru | ikincil |  | PRONOUN:unresolved(he,her), PRONOUN:multiple_candidates, NEG:negated, MOD:modal |

**Kaynak cümleler:**

> [1] The Hawk begged for her life, saying she never harmed the Country-man, so she hoped he wouldn't harm her.

**B00 seçimi (C):** The conflicts of the wicked are the protection of the good.

**D22 seçimi (D):** Pay attention to innocent deeds, not predatory words.

**Doğru etiket (A):** It's wise to think before we speak.

**Anlatı:** A Country Fellow had the luck to catch a Hawk chasing a Pigeon. The Hawk begged for her life, saying she never harmed the Country-man, so she hoped he wouldn't harm her. The Country-man replied, 'And what harm did the Pigeon ever do to you?' By your own reasoning, you should expect to be treated the same way you would have treated this Pigeon.

<details><summary>B00 ham yanıt (son 500 karakter)</summary>

```
Answer: C
```
</details>
<details><summary>D22 ham yanıt (son 500 karakter)</summary>

```
Answer: D
```
</details>

**Olası mekanizma:** Gözlem: iki satır da doğru (biri merkezi). R1 yanlış C'den yine yanlış D'ye geçti (doğru A). Olası açıklama yok; yanlış kalan çift içinde şık değişimi.
**Belirsizlik:** Doğruluk etkisi yok.
**Karşı açıklama:** Gürültü.

## G3-300163-R1

- **Soru / model:** 300163 (ANB) · `deepseek/deepseek-r1` · sonuç kimlikleri B00 `3978`, D22 `3973`
- **Geçiş:** `wrong_both_changed` · B00 **B** → D22 **A** · doğru etiket **D** · D22 uygulandı: evet
- **Prompt hash:** B00 `d6734fa5aa430d07` · D22 `a7891f25267967fd`

**D22 eki (gönderilen blok):**

```
PREVENT(PERSON_1, ENTITY_1) [intended, not stated as done]
Arguments: ENTITY_1 = fight; PERSON_1 = brother
```

**İlişkiler ve kör denetim:**

| İlişki | Satır | Gönderildi | Kaynak ifade | Anlam | Önem | Hata | Otomatik işaret |
|---|---|---|---|---|---|---|---|
| G3-300163-R00 | `PREVENT(PERSON_1, ENTITY_1) [intended, not stated as done]` | sent | "to stop the fight" | belirsiz | merkezi | çok_anlamlı_fiil | LESK:lexname_mismatch(verb.stative), ARG:generic_type, MOD:unrealized_goal |

**Kaynak cümleler:**

> [7] With a newfound understanding, the brother and sister decided to stop the fight and decided to be cordial again.

**B00 seçimi (B):** After a harsh and unforgiving defeat in the last season, the Panthers were left heartbroken. Team morale hit an all-time low, and the players knew something needed to change. On one fateful day, the team collectively agreed to fire their manager, believing that this was the first step to change their fate. The decision was indeed a difficult one, but they decided to prioritize the survival of the team.

In the wake of the termination, the Panthers began the grueling task of restructuring their strategies. They trained relentlessly, committing every hour, every minute, and every second they could spare. They worked on their weaknesses, turning them into strengths; they refined their strengths … [kesildi; tam metin questions.jsonl, 1110 karakter]

**D22 seçimi (A):** Growing up, Tom and Emily, though siblings, never seemed to get along. They were as different as night and day, always finding a reason to argue about anything. The summer before they left for different colleges, however, an all-out fight broke out over their shared car.

It was a small disagreement about who would get the car for the weekend but it escalated into a major brawl. Years of pent-up frustrations were laid bare, harsh words were spoken, and the fight ended with both of them not talking to each other for weeks.

It was their mother who finally forced them to sit down and talk about their issues, making it clear that they should deal with their differences. They started to realize  … [kesildi; tam metin questions.jsonl, 1149 karakter]

**Doğru etiket (D):** Upon the release of the school's basketball team list, Tim was devastated to find his name absent from the roster. His hopes had been high, his dreams of playing as a power forward crashing down as reality set in - he hadn't made the cut. As he stood there in front of the gym, the basketball in his hand felt like a weight. His friends, other aspiring athletes, tried to console him, but their words were like hollow echoes in his disappointed mind. 

Barry, an older and wise friend who had graduated two years prior, happened to be visiting the school that day. He noticed Tim's gloomy expression and inquired about his sorrow. After hearing Tim's story, he shared his sympathetic understanding. H … [kesildi; tam metin questions.jsonl, 1036 karakter]

**Anlatı:** Growing up, Tom and Emily, though siblings, never seemed to get along. They were as different as night and day, always finding a reason to argue about anything. The summer before they left for different colleges, however, an all-out fight broke out over their shared car.

It was a small disagreement about who would get the car for the weekend but it escalated into a major brawl. Years of pent-up frustrations were laid bare, harsh words were spoken, and the fight ended with both of them not talking to each other for weeks.

It was their mother who finally forced them to sit down and talk about their issues, making it clear that they should deal with their differences. They started to realize that their fights were not worth the love they shared as siblings. 

With a newfound understanding, the brother and sister decided to stop the fight and decided to be cordial again. It was a conscious … [kesildi; tam metin questions.jsonl, 1149 karakter]

<details><summary>B00 ham yanıt (son 500 karakter)</summary>

```
Answer: B
```
</details>
<details><summary>D22 ham yanıt (son 500 karakter)</summary>

```
Answer: A
```
</details>

**Olası mekanizma:** Gözlem: PREVENT(PERSON_1, ENTITY_1) [intended, not stated as done] 'to stop the fight' (kör denetim: belirsiz). R1 yanlış B'den yanlış A'ya geçti (doğru D).
**Belirsizlik:** Doğruluk etkisi yok.
**Karşı açıklama:** Gürültü.

## G3-300163-LLAMA

- **Soru / model:** 300163 (ANB) · `meta/llama-4-scout` · sonuç kimlikleri B00 `3966`, D22 `3969`
- **Geçiş:** `wrong_both_changed` · B00 **A** → D22 **B** · doğru etiket **D** · D22 uygulandı: evet
- **Prompt hash:** B00 `d6734fa5aa430d07` · D22 `a7891f25267967fd`

**D22 eki (gönderilen blok):**

```
PREVENT(PERSON_1, ENTITY_1) [intended, not stated as done]
Arguments: ENTITY_1 = fight; PERSON_1 = brother
```

**İlişkiler ve kör denetim:**

| İlişki | Satır | Gönderildi | Kaynak ifade | Anlam | Önem | Hata | Otomatik işaret |
|---|---|---|---|---|---|---|---|
| G3-300163-R00 | `PREVENT(PERSON_1, ENTITY_1) [intended, not stated as done]` | sent | "to stop the fight" | belirsiz | merkezi | çok_anlamlı_fiil | LESK:lexname_mismatch(verb.stative), ARG:generic_type, MOD:unrealized_goal |

**Kaynak cümleler:**

> [7] With a newfound understanding, the brother and sister decided to stop the fight and decided to be cordial again.

**B00 seçimi (A):** Growing up, Tom and Emily, though siblings, never seemed to get along. They were as different as night and day, always finding a reason to argue about anything. The summer before they left for different colleges, however, an all-out fight broke out over their shared car.

It was a small disagreement about who would get the car for the weekend but it escalated into a major brawl. Years of pent-up frustrations were laid bare, harsh words were spoken, and the fight ended with both of them not talking to each other for weeks.

It was their mother who finally forced them to sit down and talk about their issues, making it clear that they should deal with their differences. They started to realize  … [kesildi; tam metin questions.jsonl, 1149 karakter]

**D22 seçimi (B):** After a harsh and unforgiving defeat in the last season, the Panthers were left heartbroken. Team morale hit an all-time low, and the players knew something needed to change. On one fateful day, the team collectively agreed to fire their manager, believing that this was the first step to change their fate. The decision was indeed a difficult one, but they decided to prioritize the survival of the team.

In the wake of the termination, the Panthers began the grueling task of restructuring their strategies. They trained relentlessly, committing every hour, every minute, and every second they could spare. They worked on their weaknesses, turning them into strengths; they refined their strengths … [kesildi; tam metin questions.jsonl, 1110 karakter]

**Doğru etiket (D):** Upon the release of the school's basketball team list, Tim was devastated to find his name absent from the roster. His hopes had been high, his dreams of playing as a power forward crashing down as reality set in - he hadn't made the cut. As he stood there in front of the gym, the basketball in his hand felt like a weight. His friends, other aspiring athletes, tried to console him, but their words were like hollow echoes in his disappointed mind. 

Barry, an older and wise friend who had graduated two years prior, happened to be visiting the school that day. He noticed Tim's gloomy expression and inquired about his sorrow. After hearing Tim's story, he shared his sympathetic understanding. H … [kesildi; tam metin questions.jsonl, 1036 karakter]

**Anlatı:** Growing up, Tom and Emily, though siblings, never seemed to get along. They were as different as night and day, always finding a reason to argue about anything. The summer before they left for different colleges, however, an all-out fight broke out over their shared car.

It was a small disagreement about who would get the car for the weekend but it escalated into a major brawl. Years of pent-up frustrations were laid bare, harsh words were spoken, and the fight ended with both of them not talking to each other for weeks.

It was their mother who finally forced them to sit down and talk about their issues, making it clear that they should deal with their differences. They started to realize that their fights were not worth the love they shared as siblings. 

With a newfound understanding, the brother and sister decided to stop the fight and decided to be cordial again. It was a conscious … [kesildi; tam metin questions.jsonl, 1149 karakter]

<details><summary>B00 ham yanıt (son 500 karakter)</summary>

```
s essentially the same story, so it's not a candidate for analogy but rather an identical story.

## 8: Conclusion
Since Candidate story A is the same as the query story, it does not serve as an analogy but as a repeat. None of the other stories (B, C, D) directly address the theme of improving a strained family relationship through communication and understanding. However, the task requires selecting the best analogous story, and given that A is not considered for analogy:

The best answer is A
```
</details>
<details><summary>D22 ham yanıt (son 500 karakter)</summary>

```
and not a different story, we look for a story that conveys a similar message of improvement through effort and reconciliation, but in a different context. Actually, the task is to find a story that conveys the same underlying message or lesson. Since A is identical and not an option for "analogous" in the context of different stories, we must consider if any of B, C, or D offer a similar message of reconciliation, effort, or improvement in relationships or personal growth.

The best answer is B
```
</details>

**Olası mekanizma:** Gözlem: aynı blok; Llama yanlış A'dan yanlış B'ye geçti (doğru D).
**Belirsizlik:** Doğruluk etkisi yok.
**Karşı açıklama:** Gürültü.

## G3-100272-GPT

- **Soru / model:** 100272 (ARN) · `openai/gpt-5.2` · sonuç kimlikleri B00 `4071`, D22 `4074`
- **Geçiş:** `fixed` · B00 **B** → D22 **A** · doğru etiket **A** · D22 uygulandı: hayır (fallback: no_relation)
- **Prompt hash:** B00 `8896cdd720379402` · D22 `8896cdd720379402` (aynı prompt)


**B00 seçimi (B):** Phil was having a bad day at work. Mark, his boss, came around to hand everyone their paychecks for the week and when Phil saw how little he made he yelled at Mark and accused him of being cheap. Mark said he didn't appreciate Phil talking to him like that and fired him on the spot.

**D22 seçimi (A):** in a  office located in the heart of the city, a hardworking employee named John dedicated his time and skills to serve his boss faithfully. However, unbeknownst to John, his boss had secretly been doing the same work as the employees and leaving no job for them to do for no apparent reasons. One fateful day, the boss swiftly executed the last part of his plan, dismissing John from his job without any warning, leaving him shocked and bewildered since he wasn't doing his job, but this wasn't the case.

**Doğru etiket (A):** in a  office located in the heart of the city, a hardworking employee named John dedicated his time and skills to serve his boss faithfully. However, unbeknownst to John, his boss had secretly been doing the same work as the employees and leaving no job for them to do for no apparent reasons. One fateful day, the boss swiftly executed the last part of his plan, dismissing John from his job without any warning, leaving him shocked and bewildered since he wasn't doing his job, but this wasn't the case.

**Anlatı:** When the owner realized that he was spending more time doing the employee's job than the employee, he fired said employee

<details><summary>B00 ham yanıt (son 500 karakter)</summary>

```
Answer: B
```
</details>
<details><summary>D22 ham yanıt (son 500 karakter)</summary>

```
Answer: A
```
</details>

**Olası mekanizma:** Prompt B00 ile birebir aynı; değişim yöntemden değil örnekleme değişkenliğinden (gürültü).
**Belirsizlik:** Tek çekiliş; aynı prompt tekrarında değişim %3,8 (G3 fallback).

## G3-100610-LLAMA

- **Soru / model:** 100610 (ARN) · `meta/llama-4-scout` · sonuç kimlikleri B00 `4185`, D22 `4193`
- **Geçiş:** `fixed` · B00 **A** → D22 **B** · doğru etiket **B** · D22 uygulandı: hayır (fallback: no_relation)
- **Prompt hash:** B00 `c36e47c6a478f62f` · D22 `c36e47c6a478f62f` (aynı prompt)


**B00 seçimi (A):** The man had a son who was disabled and unable to walk. The man had trouble accepting the boy's new state and even tried to bring him to a faith healer. The faith healer, though a scammer, had his life once saved by the man's wife. He refused to take the man's money and tried to heal the boy but failed.

**D22 seçimi (B):** had to paint my house, my 2 story large house. I had 3 days before the rain was supposed to start. About 2 hours in my first day, my neighbor came over and offered to help. We finished a day early!!

**Doğru etiket (B):** had to paint my house, my 2 story large house. I had 3 days before the rain was supposed to start. About 2 hours in my first day, my neighbor came over and offered to help. We finished a day early!!

**Anlatı:** Becky was upset; she had made a date with Tad and with Chester, both on the same night. She felt just awful when Jenny walked into the room. After pouring her heart out to Jenny she was much more at ease and more confident on what she should do with Tad and Chester.

<details><summary>B00 ham yanıt (son 500 karakter)</summary>

```
elp doesn't ultimately succeed as hoped. It mirrors the emotional journey and decision-making process of the query narrative more closely than Candidate B, which focuses on a practical problem-solving scenario.

## 8: Conclusion
Given the focus on emotional resolution and seeking help in the face of a difficult situation, Candidate A seems to align more closely with the themes of personal struggle, seeking help, and the emotional journey of the query narrative.

The best answer is A. 

Answer: A
```
</details>
<details><summary>D22 ham yanıt (son 500 karakter)</summary>

```
 doesn't explicitly convey the emotional aspect of sharing.

## 7: Conclusion
Upon reflection, it seems that the task is to find a narrative that aligns with the theme of finding relief or solution through some form of interaction or realization that comes from sharing or seeking help. Candidate B directly shows a problem being alleviated through assistance, which can be seen as a form of "sharing" the burden, even though it's not emotional sharing in the traditional sense.

The best answer is B
```
</details>

**Olası mekanizma:** Prompt B00 ile birebir aynı; değişim yöntemden değil örnekleme değişkenliğinden (gürültü).
**Belirsizlik:** Tek çekiliş; aynı prompt tekrarında değişim %3,8 (G3 fallback).

## G3-200158-LLAMA

- **Soru / model:** 200158 (MOR) · `meta/llama-4-scout` · sonuç kimlikleri B00 `4430`, D22 `4433`
- **Geçiş:** `fixed` · B00 **A** → D22 **D** · doğru etiket **D** · D22 uygulandı: hayır (fallback: no_relation)
- **Prompt hash:** B00 `3f5ae6e3bb97694f` · D22 `3f5ae6e3bb97694f` (aynı prompt)


**B00 seçimi (A):** True change comes from within, not from altering appearances.

**D22 seçimi (D):** Some things you cannot change.

**Doğru etiket (D):** Some things you cannot change.

**Anlatı:** Someone saw a black man from India washing himself in a river and said to him, 'You better keep still and not stir up the mud in the water, or you are never going to turn that body of yours white!'

<details><summary>B00 ham yanıt (son 500 karakter)</summary>

```
 from altering appearances") more broadly encompasses the idea that external actions (like washing) won't change one's inherent nature, suggesting a need for internal change or acceptance. Option D ("Some things you cannot change") directly states the idea that there are aspects of ourselves that are unchangeable. Between these, option A provides a more nuanced moral lesson that can be applied more broadly, emphasizing the importance of internal change and self-acceptance.

The best answer is A.
```
</details>
<details><summary>D22 ham yanıt (son 500 karakter)</summary>

```
ver, option A ("True change comes from within, not from altering appearances") more broadly encompasses the idea that external actions (like washing) won't change one's inherent nature, suggesting a need for internal change or acceptance. Option D ("Some things you cannot change") directly states the idea that there are aspects of ourselves that are unchangeable. Between these, option A provides a more nuanced moral lesson about the nature of change and identity.

The final answer is: 
Answer: D
```
</details>

**Olası mekanizma:** Prompt B00 ile birebir aynı; değişim yöntemden değil örnekleme değişkenliğinden (gürültü).
**Belirsizlik:** Tek çekiliş; aynı prompt tekrarında değişim %3,8 (G3 fallback).

## G3-100474-LLAMA

- **Soru / model:** 100474 (ARN) · `meta/llama-4-scout` · sonuç kimlikleri B00 `4143`, D22 `4144`
- **Geçiş:** `broken` · B00 **B** → D22 **A** · doğru etiket **B** · D22 uygulandı: hayır (fallback: no_relation)
- **Prompt hash:** B00 `4441c06eb0f68ff2` · D22 `4441c06eb0f68ff2` (aynı prompt)


**B00 seçimi (B):** Upper management at work is so dumb, the son said to his father.  I really want to ask them why they won't let me automate these manual software tests, he lamented.  Don't do that.  Back when I worked for a Fortune 500 corporation, I realized that managers are trained to treat their personal unproven assumptions as facts, replied the crowdsourced micro worker.  They will just say your suggestion is absolutely impossible, he added.

**D22 seçimi (A):** Katie had a math test and she was very nervous about. While she had never even cheated before, she was strongly considering it now. And as much as she felt guilty about it, she went ahead and cheated. Her friend Sue, who was notorious for cheating, found out about it, and read her the riot act. Katie reminded Sue that as a cheater herself, she had no room to talk.

**Doğru etiket (B):** Upper management at work is so dumb, the son said to his father.  I really want to ask them why they won't let me automate these manual software tests, he lamented.  Don't do that.  Back when I worked for a Fortune 500 corporation, I realized that managers are trained to treat their personal unproven assumptions as facts, replied the crowdsourced micro worker.  They will just say your suggestion is absolutely impossible, he added.

**Anlatı:** Katie was so excited when she saw that her son had gotten an A on his most recent math test. The trouble was that he normally wasn't very good in math. He usually got low B's or even C's. As proud as she was of the A, she was also suspicious. She really wanted to ask about it, but she was a bit afraid of the answer.

<details><summary>B00 ham yanıt (son 500 karakter)</summary>

```
date narrative B, while not directly about academic performance, involves skepticism towards an idea (automating tests) based on past experiences with management, which parallels the skepticism towards the son's unexpectedly good grade.

## 6: Choose the correct option
Given the analysis, candidate narrative B is more closely aligned with the theme of skepticism towards unexpected outcomes or suggestions based on past experiences, even though the contexts differ.

The final answer is: 
Answer: B
```
</details>
<details><summary>D22 ham yanıt (son 500 karakter)</summary>

```
Given the details, Candidate A is more closely related to the theme of suspecting someone might have cheated (or considering cheating themselves) and the consequences or implications of such actions. However, the task is to find a narrative that conveys the same underlying message or lesson as the query narrative, which is about suspicion and potential illegitimacy of achievement. Candidate A directly deals with cheating, which is a similar theme of questioning legitimacy.

The best answer is A.
```
</details>

**Olası mekanizma:** Prompt B00 ile birebir aynı; değişim yöntemden değil örnekleme değişkenliğinden (gürültü).
**Belirsizlik:** Tek çekiliş; aynı prompt tekrarında değişim %3,8 (G3 fallback).

## G3-100922-R1

- **Soru / model:** 100922 (ARN) · `deepseek/deepseek-r1` · sonuç kimlikleri B00 `4252`, D22 `4262`
- **Geçiş:** `broken` · B00 **A** → D22 **B** · doğru etiket **A** · D22 uygulandı: hayır (fallback: no_relation)
- **Prompt hash:** B00 `5c5d63967163f268` · D22 `5c5d63967163f268` (aynı prompt)


**B00 seçimi (A):** He has a family to take care of, he is hard working but it just seems like nothing is working for him. He has tried so many thing, just to make sure he is able to provide the best for his family, and get the best for himself. He believed if he is consistent with his actions it will pay off. He was called out of the blue on a particular to come and start his dream job when he was almost giving up.

**D22 seçimi (B):** When the cool kids asked Thomas to hang out, he was overjoyed. First thing they did was head to the corner store to get some after school snacks. Thomas's mother had given him five dollars and he paid for a bag of chips. Outside, the other boys laughed at him, and said they stole their chips. He wasted his five bucks. Next day, Thomas went back to the corner store. This time he kept his money in his pocket, and grabbed the chips without paying.

**Doğru etiket (A):** He has a family to take care of, he is hard working but it just seems like nothing is working for him. He has tried so many thing, just to make sure he is able to provide the best for his family, and get the best for himself. He believed if he is consistent with his actions it will pay off. He was called out of the blue on a particular to come and start his dream job when he was almost giving up.

**Anlatı:** James runs up to his room in anger. He wanted ice cream so bad, and the fact that his mother would not take him to get any upset him greatly. Thinking endlessly on what to do, he came up with an idea. The closest ice cream shop was a three mile walk away, but he would do anything to get some ice cream. He sprinted downstairs and grabbed his bike. He ran out the door and rode his bike all the way to the ice cream shop.

<details><summary>B00 ham yanıt (son 500 karakter)</summary>

```
Answer: A
```
</details>
<details><summary>D22 ham yanıt (son 500 karakter)</summary>

```
Answer: B
```
</details>

**Olası mekanizma:** Prompt B00 ile birebir aynı; değişim yöntemden değil örnekleme değişkenliğinden (gürültü).
**Belirsizlik:** Tek çekiliş; aynı prompt tekrarında değişim %3,8 (G3 fallback).

## G3-100922-GPT

- **Soru / model:** 100922 (ARN) · `openai/gpt-5.2` · sonuç kimlikleri B00 `4250`, D22 `4254`
- **Geçiş:** `broken` · B00 **A** → D22 **B** · doğru etiket **A** · D22 uygulandı: hayır (fallback: no_relation)
- **Prompt hash:** B00 `5c5d63967163f268` · D22 `5c5d63967163f268` (aynı prompt)


**B00 seçimi (A):** He has a family to take care of, he is hard working but it just seems like nothing is working for him. He has tried so many thing, just to make sure he is able to provide the best for his family, and get the best for himself. He believed if he is consistent with his actions it will pay off. He was called out of the blue on a particular to come and start his dream job when he was almost giving up.

**D22 seçimi (B):** When the cool kids asked Thomas to hang out, he was overjoyed. First thing they did was head to the corner store to get some after school snacks. Thomas's mother had given him five dollars and he paid for a bag of chips. Outside, the other boys laughed at him, and said they stole their chips. He wasted his five bucks. Next day, Thomas went back to the corner store. This time he kept his money in his pocket, and grabbed the chips without paying.

**Doğru etiket (A):** He has a family to take care of, he is hard working but it just seems like nothing is working for him. He has tried so many thing, just to make sure he is able to provide the best for his family, and get the best for himself. He believed if he is consistent with his actions it will pay off. He was called out of the blue on a particular to come and start his dream job when he was almost giving up.

**Anlatı:** James runs up to his room in anger. He wanted ice cream so bad, and the fact that his mother would not take him to get any upset him greatly. Thinking endlessly on what to do, he came up with an idea. The closest ice cream shop was a three mile walk away, but he would do anything to get some ice cream. He sprinted downstairs and grabbed his bike. He ran out the door and rode his bike all the way to the ice cream shop.

<details><summary>B00 ham yanıt (son 500 karakter)</summary>

```
Answer: A
```
</details>
<details><summary>D22 ham yanıt (son 500 karakter)</summary>

```
Answer: B
```
</details>

**Olası mekanizma:** Prompt B00 ile birebir aynı; değişim yöntemden değil örnekleme değişkenliğinden (gürültü).
**Belirsizlik:** Tek çekiliş; aynı prompt tekrarında değişim %3,8 (G3 fallback).

## G3-200271-LLAMA

- **Soru / model:** 200271 (MOR) · `meta/llama-4-scout` · sonuç kimlikleri B00 `4489`, D22 `4491`
- **Geçiş:** `wrong_both_changed` · B00 **B** → D22 **D** · doğru etiket **A** · D22 uygulandı: hayır (fallback: no_relation)
- **Prompt hash:** B00 `ea074b0f481c7ee9` · D22 `ea074b0f481c7ee9` (aynı prompt)


**B00 seçimi (B):** True beauty is found in embracing one's own uniqueness.

**D22 seçimi (D):** Wise worth should be measured by graceful character and deeds, not by outward appearances.

**Doğru etiket (A):** Do not boast to have something you do not.

**Anlatı:** There was a crow who saw that she was ugly and black, so she complained to the eagle. The eagle told her to borrow some feathers from her fellow birds. The crow did as the eagle suggested, taking feathers from the tail of the peacock, from the wings of the dove, and so on and so forth, appropriating the other birds' feathers. When the crow decided that she was sufficiently well-dressed, she began to laugh at the other birds and yell at them. The other birds then went and complained to the eagle about the boastful crow. The eagle replied, 'Let every bird take back her feathers, and thus humiliate the crow.' This is what they did, and so the crow was left ugly and naked.

<details><summary>B00 ham yanıt (son 500 karakter)</summary>

```
 a strong case as it emphasizes the importance of inner qualities. However, the story specifically illustrates the crow's attempt to change herself and the negative outcome, making B a very fitting choice. Between B and D, B is more directly related to the story's focus on appearance and self-acceptance.

The best answer is B. 

The best answer is B, but also D seems very relevant, however, B is more straightforward and directly related to the moral of being comfortable with oneself.


Answer: B
```
</details>
<details><summary>D22 ham yanıt (son 500 karakter)</summary>

```
entral theme of the fable. Option D also offers a relevant perspective on inner worth versus outer appearance. However, Option B ("True beauty is found in embracing one's own uniqueness") and Option D ("Wise worth should be measured by graceful character and deeds, not by outward appearances") both capture important aspects of the moral. Between these, Option D emphasizes the importance of character and deeds over appearance, which is a broader and more encompassing moral.

The best answer is D.
```
</details>

**Olası mekanizma:** Prompt B00 ile birebir aynı; değişim yöntemden değil örnekleme değişkenliğinden (gürültü).
**Belirsizlik:** Tek çekiliş; aynı prompt tekrarında değişim %3,8 (G3 fallback).

## G3-200598-LLAMA

- **Soru / model:** 200598 (MOR) · `meta/llama-4-scout` · sonuç kimlikleri B00 `4755`, D22 `4756`
- **Geçiş:** `wrong_both_changed` · B00 **B** → D22 **D** · doğru etiket **E** · D22 uygulandı: hayır (fallback: no_relation)
- **Prompt hash:** B00 `7fce2f0a339ca9c5` · D22 `7fce2f0a339ca9c5` (aynı prompt)


**B00 seçimi (B):** Boastfulness can extinguish bright potential.

**D22 seçimi (D):** Excess can lead to downfall, even when it seems to shine the brightest.

**Doğru etiket (E):** Do not boast lest you be taken down.

**Anlatı:** A lamp, soaked with too much oil and flaring brightly, boasted that it gave more light than the sun. Then a sudden puff of wind arose, and the Lamp was immediately extinguished. Its owner lit it again, and said: 'Boast no more, but henceforth be content to give thy light in silence. Know that not even the stars need to be relit'

<details><summary>B00 ham yanıt (son 500 karakter)</summary>

```
mmediate consequence, making Option B a strong candidate. Option D, however, captures the essence of the lamp's situation (excessive oil and brightness) and its downfall, making it also a strong candidate.

## 7: Final decision
Considering the explicit mention of boastfulness and its direct consequence (being extinguished), and the broader theme of excess, the most fitting moral seems to be related to how the lamp's behavior (boastfulness and excess) leads to its downfall.

The best answer is B.
```
</details>
<details><summary>D22 ham yanıt (son 500 karakter)</summary>

```
ich is also a strong candidate. Option E is straightforward but doesn't capture the nuance of excess as well as D does.

## 6: Select the best answer
Given the details of the fable, the moral that best represents the lesson is related to the dangers of excess and boastfulness. Option D, "Excess can lead to downfall, even when it seems to shine the brightest," directly addresses the issue of excess (too much oil) and its consequence (being extinguished), making it a very fitting moral.

Answer: D
```
</details>

**Olası mekanizma:** Prompt B00 ile birebir aynı; değişim yöntemden değil örnekleme değişkenliğinden (gürültü).
**Belirsizlik:** Tek çekiliş; aynı prompt tekrarında değişim %3,8 (G3 fallback).
