# Faz G0.5 — Etiket denetimi destek raporu (35 zor soru)

Amaç: insan denetimini kolaylaştırmak. **İnsan incelemesi tamamlanmadan hiçbir etiket hatalı kabul edilmez.** Mevcut insan karar dosyası (`phaseD_etiket_denetimi_TR.md`) okundu, değiştirilmedi: **0/35 soruda insan kararı var** (☒ işaretli satır bulunamadı). Kör görünüm: `phaseG_label_audit_blind_TR.md`.

Duyarlılık analizi: insan tarafından doğrulanmış etiket olmadığından **yapılmadı**. Kararlar girildiğinde orijinal etiketle ve doğrulanmış etiketle hesaplanan sonuçlar AYRI raporlanacak (`g0.human_decisions()` okuma işlevi hazır).

## Özet

| # | Soru | Set | Etiket | Ana veri original (birincil, model başına) | Lab B00 | Lab X01 (CoT) | Oybirliği yanlış | TF-IDF (şık: skor) | LLM kodlayıcı | İnsan kararı |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BB-064 | BB | C | E×6 | E×9 | C×1, E×5 | E | A:0,00, B:0,04, C:0,00, D:0,00, E:0,10 | yes | boş (henüz doldurulmadı) |
| 2 | ARN-0089 | ARN | B | ?×1, A×5 | A×5 | ?×1, A×5 | — | A:0,03, B:0,13 | yes | boş (henüz doldurulmadı) |
| 3 | MOR-0057 | MOR | D | D×1, E×5 | D×1, E×8 | D×1, E×5 | — | A:0,24, B:0,00, C:0,06, D:0,00, E:0,00 | no | boş (henüz doldurulmadı) |
| 4 | ANB-0035 | ANB | C | A×5, C×1 | A×9, D×1 | A×6 | — | A:0,00, B:0,00, C:0,02, D:0,00 | yes | boş (henüz doldurulmadı) |
| 5 | BB-085 | BB | C | D×6 | D×9 | D×6 | D | A:0,00, B:0,00, C:0,00, D:0,00, E:0,05 | yes | boş (henüz doldurulmadı) |
| 6 | ARN-0319 | ARN | A | ?×1, B×5 | A×4, B×5 | ?×1, A×3, B×2 | — | A:0,03, B:0,08 | unclear | boş (henüz doldurulmadı) |
| 7 | MOR-0159 | MOR | D | B×1, C×4, D×1 | B×1, C×4 | B×1, C×4, D×1 | — | A:0,11, B:0,00, C:0,00, D:0,00, E:0,00 | no | boş (henüz doldurulmadı) |
| 8 | ANB-0047 | ANB | D | A×1, C×5 | C×6 | C×5, D×1 | — | A:0,02, B:0,04, C:0,03, D:0,01 | unclear | boş (henüz doldurulmadı) |
| 9 | BB-087 | BB | B | D×6 | D×9 | D×6 | D | A:0,00, B:0,00, C:0,00, D:0,00, E:0,00 | yes | boş (henüz doldurulmadı) |
| 10 | ARN-0351 | ARN | A | A×1, B×5 | A×1, B×8 | A×1, B×5 | — | A:0,04, B:0,21 | unclear | boş (henüz doldurulmadı) |
| 11 | MOR-0166 | MOR | C | D×6 | D×5 | C×1, D×5 | D | A:0,00, B:0,00, C:0,00, D:0,07, E:0,00 | yes | boş (henüz doldurulmadı) |
| 12 | ANB-0063 | ANB | B | A×5, B×1 | A×4, B×1 | A×6 | — | A:0,01, B:0,05, C:0,01, D:0,03 | unclear | boş (henüz doldurulmadı) |
| 13 | ARN-0690 | ARN | A | ?×1, A×1, B×4 | A×2, B×3 | A×3, B×3 | — | A:0,03, B:0,04 | no | boş (henüz doldurulmadı) |
| 14 | MOR-0224 | MOR | B | B×1, E×5 | B×1, E×4 | B×1, E×5 | — | A:0,10, B:0,00, C:0,00, D:0,00, E:0,06 | unclear | boş (henüz doldurulmadı) |
| 15 | ANB-0080 | ANB | A | D×6 | D×5 | A×2, D×4 | D | A:0,02, B:0,02, C:0,02, D:0,02 | unclear | boş (henüz doldurulmadı) |
| 16 | ARN-1095 | ARN | A | ?×1, B×5 | A×1, B×4 | A×1, B×5 | — | A:0,25, B:0,22 | yes | boş (henüz doldurulmadı) |
| 17 | MOR-0459 | MOR | C | D×6 | D×9 | C×2, D×4 | D | A:0,02, B:0,03, C:0,03, D:0,02, E:0,02 | yes | boş (henüz doldurulmadı) |
| 18 | ANB-0107 | ANB | A | A×1, B×5 | A×1, B×3, C×1 | A×3, B×3 | — | A:0,06, B:0,03, C:0,01, D:0,03 | no | boş (henüz doldurulmadı) |
| 19 | MOR-0464 | MOR | A | C×6 | C×5 | C×6 | C | A:0,00, B:0,00, C:0,04, D:0,05, E:0,07 | yes | boş (henüz doldurulmadı) |
| 20 | ANB-0111 | ANB | A | A×1, C×5 | A×1, C×8 | C×6 | — | A:0,02, B:0,01, C:0,02, D:0,00 | no | boş (henüz doldurulmadı) |
| 21 | MOR-0470 | MOR | E | A×4, D×1, E×1 | A×5 | A×4, B×2 | — | A:0,00, B:0,00, C:0,00, D:0,00, E:0,05 | yes | boş (henüz doldurulmadı) |
| 22 | ANB-0114 | ANB | D | A×3, C×2, D×1 | A×3, C×1, D×1 | A×2, C×4 | — | A:0,01, B:0,01, C:0,04, D:0,02 | yes | boş (henüz doldurulmadı) |
| 23 | MOR-0473 | MOR | D | C×5, E×1 | C×5 | C×5, E×1 | — | A:0,00, B:0,00, C:0,09, D:0,00, E:0,00 | unclear | boş (henüz doldurulmadı) |
| 24 | ANB-0186 | ANB | A | C×1, D×5 | B×1, D×4 | C×1, D×5 | — | A:0,03, B:0,03, C:0,09, D:0,09 | no | boş (henüz doldurulmadı) |
| 25 | MOR-0558 | MOR | C | A×6 | A×7, C×2 | A×6 | A | A:0,03, B:0,08, C:0,00, D:0,18, E:0,00 | yes | boş (henüz doldurulmadı) |
| 26 | ANB-0205 | ANB | B | C×5, D×1 | A×1, C×4 | C×6 | — | A:0,13, B:0,05, C:0,03, D:0,09 | yes | boş (henüz doldurulmadı) |
| 27 | MOR-0580 | MOR | D | C×5, D×1 | C×2, D×2, E×1 | C×4, D×2 | — | A:0,04, B:0,02, C:0,05, D:0,00, E:0,00 | yes | boş (henüz doldurulmadı) |
| 28 | ANB-0258 | ANB | D | C×6 | C×5 | C×6 | C | A:0,01, B:0,00, C:0,03, D:0,04 | yes | boş (henüz doldurulmadı) |
| 29 | MOR-0623 | MOR | E | B×5, E×1 | B×5 | B×3, E×3 | — | A:0,00, B:0,11, C:0,08, D:0,00, E:0,00 | no | boş (henüz doldurulmadı) |
| 30 | ANB-0274 | ANB | D | A×1, B×5 | A×2, B×7 | A×1, B×5 | — | A:0,01, B:0,02, C:0,00, D:0,00 | yes | boş (henüz doldurulmadı) |
| 31 | MOR-0695 | MOR | A | E×6 | E×5 | B×1, E×5 | E | A:0,00, B:0,00, C:0,00, D:0,00, E:0,00 | no | boş (henüz doldurulmadı) |
| 32 | ANB-0279 | ANB | B | ?×1, A×1, B×1, C×3 | A×3, C×2 | A×2, C×4 | — | A:0,06, B:0,04, C:0,01, D:0,01 | unclear | boş (henüz doldurulmadı) |
| 33 | ANB-0282 | ANB | B | ?×1, A×2, C×2, D×1 | A×2, C×2, D×1 | ?×1, A×2, C×2, D×1 | — | A:0,01, B:0,01, C:0,06, D:0,03 | yes | boş (henüz doldurulmadı) |
| 34 | ANB-0318 | ANB | A | D×6 | D×5 | D×6 | D | A:0,05, B:0,05, C:0,04, D:0,04 | yes | boş (henüz doldurulmadı) |
| 35 | ANB-0335 | ANB | A | B×2, C×2, D×2 | B×2, C×1, D×2 | B×4, D×2 | — | A:0,02, B:0,03, C:0,02, D:0,01 | yes | boş (henüz doldurulmadı) |

- 35 sorunun 11'inde birincil çalıştırmadaki bütün modeller aynı yanlış şıkta birleşiyor; bunların 2'inde o şık TF-IDF'e göre en benzer seçenek.
- LLM kodlayıcının 'şüpheli' dediği 19 soru, bir LLM'in görüşüdür. İnsan kararı yerine geçmez; aynı model ailelerinin yanlılığını taşıyabilir.

## Soru ayrıntıları

### 1. BB-064 (BB) — veri seti etiketi: **C**

```
Melissa and Joe work together in an office, and they recently got a new boss. The boss asked for their suggestions about what needed to change. Melissa eagerly shared her ideas, while Joe hesitated, wanting to wait to see if the boss's interest was a trap. Since Melissa was the only one to share ideas, the boss implemented several, and those changes were not what Joe would have suggested.
```

- **A)** A cat may look at a king  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **B)** Don't put new wine into old bottles  ·  TF-IDF 0,045 · lemma örtüşmesi 0,250
- **C)** Strike while the iron is hot  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **D)** A nod's as good as a wink to a blind horse  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **E)** He who hesitates is lost  ·  TF-IDF 0,095 · lemma örtüşmesi 0,500

- Ana veri (original, birincil çalıştırma): {'Gemini-2.5P': 'E', 'GPT-5.2': 'E', 'Opus-4.5': 'E', 'Llama-4S': 'E', 'Grok-3': 'E', 'R1': 'E'}
- Ana veri (original, bütün çalıştırmalar): {'E': 6} · Lab B00: {'E': 9} · Lab X01: {'C': 1, 'E': 5}
- LLM kodlayıcı: yes — "Joe hesitated" is explicit and the story centers on his loss; E fits at least as well as C.
- Çeken çeldirici (kodlayıcı): E (he who hesitates is lost; lexical "hesitated")
- İnsan kararı: boş (henüz doldurulmadı)

### 2. ARN-0089 (ARN) — veri seti etiketi: **B**

```
A man wanted to start his job at a company where his friends used to work as well. They were telling him about all the bad thing about the company and the not so condusive environment they were working in, but he wasn't believing them since he thought they are only trying to take over his job. When he started the job, he saw all the descriptions with his own eyes and it was actually real.
```

- **A)** As he drove into work one morning, Walter decided he was underpaid.  He let himself become angry and resentful about his salary. The point he missed was to ask someone who knew the rules to represent him and not himself that was unaware of all the rules in a new country he was working.   When he got to his office, he interrupted a meeting the boss was having to ask for a raise.  The boss told Walter to calm down and come back later.  Instead, Walter got angrier, swore at his boss, and called him vile, insulting names.  Instead of getting a raise, Walter got fired.  ·  TF-IDF 0,032 · lemma örtüşmesi 0,054
- **B)** John, a hardworking and dedicated father, worked tirelessly at his job as a supervisor in a small printing company. His sole motivation was to support and provide happiness for his family. Every day, he would go to work with a smile on his face, knowing that the long hours and late nights were worth it when he saw the joy on his children's faces. As he looked at a picture of his family on his desk, he realized that their happiness was worth more than any material success could ever be.  ·  TF-IDF 0,134 · lemma örtüşmesi 0,114

- Ana veri (original, birincil çalıştırma): {'GPT-5.2': 'A', 'Opus-4.5': 'A', 'Gemini-2.5P': 'A', 'Llama-4S': 'A', 'Grok-4.7': '?', 'R1': 'A'}
- Ana veri (original, bütün çalıştırmalar): {'?': 1, 'A': 11} · Lab B00: {'A': 5} · Lab X01: {'?': 1, 'A': 5}
- LLM kodlayıcı: yes — Query is about disbelieving warnings; gold B shares nothing, A shares ignoring better counsel at work.
- Çeken çeldirici (kodlayıcı): A (workplace setting, ignored advice)
- İnsan kararı: boş (henüz doldurulmadı)

### 3. MOR-0057 (MOR) — veri seti etiketi: **D**

```
A Heifer saw an Ox hard at work harnessed to a plow, and tormented him with reflections on his unhappy fate in being compelled to labor. Shortly afterwards, at the harvest festival, the owner released the Ox from his yoke, but bound the Heifer with cords and led him away to the altar to be slain in honor of the occasion. The Ox saw what was being done, and said with a smile to the Heifer: For this you were allowed to live in idleness, because you were presently to be sacrificed.
```

- **A)** Hard work releases idle torment.  ·  TF-IDF 0,236 · lemma örtüşmesi 0,800
- **B)** gibbs_382_357.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **C)** Anything which is done at the idle, wrong time is liable to be tormented and ridiculed.  ·  TF-IDF 0,055 · lemma örtüşmesi 0,167
- **D)** He laughs best that laughs last.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **E)** Mocking others' burdens may blind you to your own privileges.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000

- Ana veri (original, birincil çalıştırma): {'Grok-4.7': 'D', 'GPT-5.2': 'E', 'Llama-4S': 'E', 'Opus-4.5': 'E', 'R1': 'E', 'Gemini-2.5P': 'E'}
- Ana veri (original, bütün çalıştırmalar): {'D': 2, 'E': 10} · Lab B00: {'D': 1, 'E': 8} · Lab X01: {'D': 1, 'E': 5}
- LLM kodlayıcı: no — E's clause "blind to your own privileges" inverts the story (idleness was doom, not privilege); D fits.
- Çeken çeldirici (kodlayıcı): E partial_story
- İnsan kararı: boş (henüz doldurulmadı)

### 4. ANB-0035 (ANB) — veri seti etiketi: **C**

```
I've been cooking for the majority of my life, and over the years, I've accumulated an impressive array of cooking utensils. Some of them are shiny and new, flaunting an array of fancy features. Lately, there's been a new utensil in the market that's been getting quite a buzz; it's sleek, multifunctional, and apparently worth the hefty price tag. Even so, I'm not tempted.

To me, nothing can replace my old pan. It's a simple, nondescript thing, with a worn-out handle and the faint traces of countless meals. It's this pan that has been my trusty companion in preparing countless family meals and festive feasts. The new utensil may have the latest features, but it does not have the countless memories attached to it. 

Yes, my pan may be old, it may not be the shiniest, or have the latest features, but it's dependable. I would rather use my old pan for cooking than buy the new utensil with fancy features.
```

- **A)** Mary was known in her quaint town not just for her cheerful demeanor, but also for her extensive rose garden. She was incredibly proud of it and often boasted that her rose garden was the best in the entire city. She would lovingly prune the roses every day, her hand skimming over the vibrant hues with a sense of satisfaction and adoration. 

However, anyone who visited Mary's place would be far from impressed. To the outsider's eye, Mary's garden was nothing but ordinary. The roses were indeed beautiful, but they were the common variety that could be found anywhere in the city. 

Her rose bushes were not meticulously manicured, and the arrangement of her plants lacked imagination. There were no benches or fountains, nor were there any artistic sculptures that were often seen in other local gardens. The paths were not lined with charming pebbles, and there was no pergola under which one could rest.

In reality, Mary's garden, despite her pride and joy, was just like any other in the city. But in her eyes, the love and time she invested made it the most extraordinary garden of all.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **B)** In the heart of the bustling city of Washington D.C, a young and ambitious senator, John, received an urgent call. His assistant, Martha, breathlessly told him, "You must go immediately if you want to meet with the Senate." John understood the gravity of the situation; this was his chance to pitch his proposed law reforms directly to the Senate.

He glanced at the clock and it showed 3:00 PM, the peak of the notorious D.C. traffic. Martha warned him, "Otherwise, you'll struggle due to the traffic." He nodded, grabbing his jacket and hastily exiting his office, Martha swiftly handing him the crucial documents for his meeting.

Outside, he saw the swirling mass of vehicles, the audible groans of frustrated drivers resonating in the air. He quickly hailed a cab, praying to make it on time. As they swerved through the back roads to avoid the worst of the jam, he frantically went over his presentation in his head, the adrenaline of his impromptu journey propelling him forward. When he finally arrived at the Senate, he thanked his lucky stars that he had heeded Martha's advice and left immediately.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **C)** Upon waking up, I looked out of the window and noticed a light dusting of frost on the ground. It was certainly chilly, but not as cold as the winter days could get. "It's not that cold today," I murmured to myself. However, it still seemed chilly enough to make me uncomfortable in my fall jacket.

Normally, I would relish in the walk to work, as it was a part of my daily routine and helped me stay fit. But currently, the stakes were higher. I was due to present a crucial project next week, one that I have been preparing for months. Getting sick at this juncture was not an option I could afford.

As I analyzed the situation, I realized the walk could expose me to a potential flu, and maybe worsen the situation. Despite my love for walking, I decided I'd still go by car today. It was not worth the risk of falling ill and jeopardizing my important presentation.  ·  TF-IDF 0,017 · lemma örtüşmesi 0,051
- **D)** John and his wife, Liza, had long awaited the arrival of a little one. Even before they embarked on their adoption journey, John had dreamt of building and painting a nursery for their future child. The room was a perfect square, its window overseeing the sprawling garden where he envisaged his little one playing one day. Every spare minute he had, he began transforming the spare room into a haven, without having even heard the adoption agency's decision.

He painted walls with gentle hues of blues and pinks. He built sturdy shelves that could house an entire universe of books. John was meticulous, ensuring every corner of the room was baby-proofed, every socket secured. As he painted the last wall, his hands slightly trembling, a mixture of fear and hope warmed his heart.

Liza would often find him sitting quietly in the room, staring at the beautifully painted walls with a distant look in his eyes. But no matter what the adoption agency's decision turned out to be, John was determined that the room would not go in vain, it would be a sanctuary of hope, a testament to their love and longing for a child.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000

- Ana veri (original, birincil çalıştırma): {'GPT-5.2': 'A', 'Llama-4S': 'A', 'R1': 'A', 'Opus-4.5': 'C', 'Gemini-2.5P': 'A', 'Grok-4.7': 'A'}
- Ana veri (original, bütün çalıştırmalar): {'A': 11, 'C': 1} · Lab B00: {'A': 9, 'D': 1} · Lab X01: {'A': 6}
- LLM kodlayıcı: yes — Gold shares only an abstract 'rather X than Y' choice; A's sentimental-value-over-novelty matches the query's stated reason far better.
- Çeken çeldirici (kodlayıcı): —
- İnsan kararı: boş (henüz doldurulmadı)

### 5. BB-085 (BB) — veri seti etiketi: **C**

```
The student wanted to ask for an extension to his term paper but was afraid to make the request. The student needed the extension because he had been procrastinating. After taking too long to ask for an extension, the teacher thought the student made up reasons for needing an extension at the last minute. The student did not get an extension and did not finish the paper on time.
```

- **A)** Don't meet troubles half-way  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **B)** Money doesn't grow on trees  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **C)** Don't let the grass grow under your feet  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **D)** He who hesitates is lost  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **E)** Time is money  ·  TF-IDF 0,054 · lemma örtüşmesi 0,500

- Ana veri (original, birincil çalıştırma): {'GPT-5.2': 'D', 'Opus-4.5': 'D', 'Gemini-2.5P': 'D', 'Llama-4S': 'D', 'Grok-3': 'D', 'R1': 'D'}
- Ana veri (original, bütün çalıştırmalar): {'D': 6} · Lab B00: {'D': 9} · Lab X01: {'D': 6}
- LLM kodlayıcı: yes — The student hesitated out of fear and lost; D is at least as apt as C.
- Çeken çeldirici (kodlayıcı): D (he who hesitates is lost)
- İnsan kararı: boş (henüz doldurulmadı)

### 6. ARN-0319 (ARN) — veri seti etiketi: **A**

```
Many countries refused to believe the earth was getting warmer.  They didn't want to dampen their industrial output by reducing greenhouse gas emissions.  But the sea levels kept rising year after year due to melting polar ice caps.  Finally all countries signed an agreement all try to reduce their greenhouse gas emissions to reduce the global warming.
```

- **A)** The West School's volleyball team was undefeated. The players always worked together to score points and win. The East School's volleyball team was the worst in the country. Their players would frequently sabotage each other by hogging the ball, yelling at one another and generally causing their team to lose.  ·  TF-IDF 0,034 · lemma örtüşmesi 0,048
- **B)** The general decided that it was worth it to try to invade the northern country in the winter. The invaded country was both enormous and situated in the miserable latitudes. The general like a great conqueror before him was defeated by the combination of weather and resistance to the failed invasion.  ·  TF-IDF 0,083 · lemma örtüşmesi 0,091

- Ana veri (original, birincil çalıştırma): {'Grok-4.7': '?', 'GPT-5.2': 'B', 'Opus-4.5': 'B', 'Llama-4S': 'B', 'Gemini-2.5P': 'B', 'R1': 'B'}
- Ana veri (original, bütün çalıştırmalar): {'?': 2, 'B': 10} · Lab B00: {'A': 4, 'B': 5} · Lab X01: {'?': 1, 'A': 3, 'B': 2}
- LLM kodlayıcı: unclear — A captures cooperation vs selfishness, B captures ignoring nature until defeat; neither reproduces denial->cooperation.
- Çeken çeldirici (kodlayıcı): B (ignoring natural force; weather overlap)
- İnsan kararı: boş (henüz doldurulmadı)

### 7. MOR-0159 (MOR) — veri seti etiketi: **D**

```
The pomegranate and the apple tree were debating about their beauty. They had both gone on at great length arguing back and forth when a bramble bush in a nearby hedge heard them and said, 'Dear friends, let us put a stop to our quarrel.'
```

- **A)** Debate sharpens understanding and reveals hidden truths.  ·  TF-IDF 0,109 · lemma örtüşmesi 0,167
- **B)** Better peaceful poverty without care, than argumentative riches with.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **C)** Peaceful intervention quells arguments.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **D)** Everyone thinks themselves the best.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **E)** Brag and nature may bring you down.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000

- Ana veri (original, birincil çalıştırma): {'GPT-5.2': 'B', 'Llama-4S': 'C', 'Opus-4.5': 'C', 'R1': 'C', 'Gemini-2.5P': 'C', 'Grok-4.7': 'D'}
- Ana veri (original, bütün çalıştırmalar): {'B': 2, 'C': 8, 'D': 2} · Lab B00: {'B': 1, 'C': 4} · Lab X01: {'B': 1, 'C': 4, 'D': 1}
- LLM kodlayıcı: no — The bramble's "our quarrel" signals self-conceit, the canonical point; C merely restates the plot.
- Çeken çeldirici (kodlayıcı): C based_on_adjectives
- İnsan kararı: boş (henüz doldurulmadı)

### 8. ANB-0047 (ANB) — veri seti etiketi: **D**

```
Derek, the seasoned poker player, stared intently at the hand he was dealt. His cool, calm, collected exterior masked the thrill rushing through his veins. After hours of mediocre hands, this was the one he'd been waiting for - a straight flush in spades. The corners of his lips tilted upwards in a barely visible smile. 

Across the table, his opponents, a tough group of poker regulars, continued their tactical bluffing, unaware of Derek's excitement. He matched their bets without hesitation, his confident eyes never wavering. Round after round, he kept calling, his pile of chips dwindling steadily. 

Finally, the last round arrived and with a deep breath, Derek pushed his remaining chips into the center. He had staked all his money, leaving his fate at the mercy of the cards. The room held its breath, waiting for the reveal, intrigued to see whether Derek's confidence was well-founded or misplaced.
```

- **A)** Gary had always been passionate about nurturing things, which gradually led to a love for gardening. As a professional baseball player, he had little time to indulge in this passion of his during the active seasons. It was during the off season, he decided to invest both his time and money into creating a small garden for himself.

Gary purchased various seeds, gardening tools and started laboring in his backyard, tirelessly. Over time, his backyard began to reflect his hard work. A neat little garden with budding greens started taking shape, bringing him immense joy.

But as the winter months began to roll in, he noticed that his garden was not faring as well as he had imagined. The lack of ample sunlight and warmth was affecting the growth of his plants. It was at that point that Gary felt a pang of regret.

He wished he had started planning and working on his garden during the spring and summer seasons when the plants would have enjoyed optimal conditions for growth. The plants would have been more visible, lush, and healthy. Despite the regret, Gary was not disheartened. He was now better prepared for the next season and eagerly awaited the arrival of spring, ready to enhance his garden.  ·  TF-IDF 0,019 · lemma örtüşmesi 0,038
- **B)** John and I had always been obsessed with mysteries and true crime stories. When we heard about the recent robbery in our quiet neighborhood, we knew we needed to investigate. "Let's meet him and ask about the robbery," I suggested to John. "Since he is the one who was robbed, it would be much more thrilling to hear from him directly."

John agreed and we both took the short walk to Mr. Thompson's house, a semi-detached property that had seen better days. Knocking on the door, we were greeted by a man in his sixties, seemingly calm despite his ordeal. He invited us in, offering us a weak smile as he served us cups of lukewarm tea.

We sat in his surprisingly orderly living room, full of anticipation. He began sharing his experience, his voice trembling as he remembered the incident. Each detail was more thrilling than the next - from how he discovered his missing possessions, to his first glimpse of the security footage revealing the burglar's masked face. Though we felt empathy for Mr. Thompson's loss, we couldn't hide our excitement at living a real life mystery. It was indeed much more thrilling hearing it from the victim himself.  ·  TF-IDF 0,045 · lemma örtüşmesi 0,072
- **C)** Over the past few weeks, the city was riveted by the high-profile case of a business mogul accused of fraud. It wasn't just another legal case, this was something that had held everyone's interest, given the stature of the individual involved. Word had been floating around that the mogul's defense was falling apart. But today, whispers filled the courtroom with a sense of anticipation and curiosity.

I've heard that the defense lawyer has a fresh eyewitness who was previously unknown. It wasn't just a rumor, the buzz was everywhere - the coffee shops, the corridors of the courthouse, and even on live television reports. The news was intriguing - an unexpected turn in a case that seemed almost closed.

A hush fell over the courtroom as the defense lawyer rose, his face etched with a cryptic smile. He called upon the surprise eyewitness, who entered the room with a confident stride. With the appearance of this unexpected character, it seemed like the course of the trial was about to change drastically, adding a completely new dimension to the narrative. Everyone was on edge, wondering what revelations this newfound witness would unfold.  ·  TF-IDF 0,025 · lemma örtüşmesi 0,062
- **D)** Sally had always been a strong-willed woman who stood firm in her beliefs. She belonged to a faith that was not widely accepted in her community, but this never deterred her from expressing her devotion. Her conviction was unwavering; her belief firm and resolute. Her religion was her sanctuary, a place of solace where she found comfort during tumultuous times.

She had always dreamed of having a traditional ceremony, a sacred ritual of her faith. Her friends and family, fearing social judgement, had advised her against it. They felt that her public display of faith could lead to hostility from others, but Sally was adamant. She was determined to show her commitment and dedication to her faith.

With great resilience, Sally began preparations for the ceremony, undeterred by the discouraging voices around her. On the day of the ceremony, dressed in the traditional attire of her faith, she stood proud and confident. Her eyes shone with determination, and she carried out each ritual with an unwavering conviction. Sally was stubborn about her religious beliefs, and she went through with the ceremony, demonstrating her strong faith and challenging societal norms.  ·  TF-IDF 0,008 · lemma örtüşmesi 0,029

- Ana veri (original, birincil çalıştırma): {'GPT-5.2': 'C', 'Llama-4S': 'A', 'Opus-4.5': 'C', 'R1': 'C', 'Gemini-2.5P': 'C', 'Grok-4.7': 'C'}
- Ana veri (original, bütün çalıştırmalar): {'A': 2, 'C': 10} · Lab B00: {'C': 6} · Lab X01: {'C': 5, 'D': 1}
- LLM kodlayıcı: unclear — D matches 'all-in' commitment, but C matches concealed strong hand, calm confidence and suspenseful reveal at least as well.
- Çeken çeldirici (kodlayıcı): —
- İnsan kararı: boş (henüz doldurulmadı)

### 9. BB-087 (BB) — veri seti etiketi: **B**

```
In his rush to clean his room, he simply shoved a lot of his stuff into the closet. His room looked a lot cleaner now, but the next time he opened the closet things came falling out all over the floor.
```

- **A)** Cleanliness is next to godliness  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **B)** Make haste slowly  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **C)** The customer is always right  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **D)** Haste makes waste  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **E)** Never judge a book by its cover  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000

- Ana veri (original, birincil çalıştırma): {'GPT-5.2': 'D', 'Opus-4.5': 'D', 'Gemini-2.5P': 'D', 'Llama-4S': 'D', 'Grok-3': 'D', 'R1': 'D'}
- Ana veri (original, bütün çalıştırmalar): {'D': 6} · Lab B00: {'D': 9} · Lab X01: {'D': 6}
- LLM kodlayıcı: yes — "Haste makes waste" describes the rushed cleaning backfiring at least as well as "Make haste slowly".
- Çeken çeldirici (kodlayıcı): D (haste makes waste)
- İnsan kararı: boş (henüz doldurulmadı)

### 10. ARN-0351 (ARN) — veri seti etiketi: **A**

```
Two old friends decided to invest their savings in the stock market. One wanted to get rich quick and chose a risky stock; while the other was prudent. The one who picked the risky stock lost his savings. Many years ago, both friends had came across the same situation. Like this time, the impetuous one had repeated the same action and picked a risky stock to the same effect. Now that they were doing the same thing, the prudent one was wondering and asking the other one if he wants to change his mind but he was so old to changee any of his traits.
```

- **A)** Harry moved into an assisted living facility.  He met Anna, who also lived in the facility.  They fell madly in love and could be seen walking the halls with their walkers holding hands and loving each other's company. This was odd for all the staff and also for their relatives and children but they couldn't do anything about it since they were just old and they could do anything they wanted to.  ·  TF-IDF 0,038 · lemma örtüşmesi 0,083
- **B)** My sister recently decided to invest in the stock market.  Although I tried to convince her to diversify her portfolio, she heard great things about one company and decided to invest only with them.  The company had a terrible year and it turned out to be a terrible investment.  My sister lost everything.  ·  TF-IDF 0,213 · lemma örtüşmesi 0,368

- Ana veri (original, birincil çalıştırma): {'Opus-4.5': 'B', 'Llama-4S': 'B', 'R1': 'B', 'Grok-4.7': 'A', 'Gemini-2.5P': 'B', 'GPT-5.2': 'B'}
- Ana veri (original, bütün çalıştırmalar): {'A': 2, 'B': 10} · Lab B00: {'A': 1, 'B': 8} · Lab X01: {'A': 1, 'B': 5}
- LLM kodlayıcı: unclear — A matches only the closing "too old to change" line; B matches the risky-choice-despite-advice plot minus repetition.
- Çeken çeldirici (kodlayıcı): B (same stock-market topic)
- İnsan kararı: boş (henüz doldurulmadı)

### 11. MOR-0166 (MOR) — veri seti etiketi: **C**

```
There was a jackdaw who was bigger than the other jackdaws. Scorning his fellows, he joined the company of the ravens, having decided to spend his life as a member of their flock. The ravens, however, did not recognize the voice of this bird or his appearance, so they attacked him and drove him away. Rejected by the ravens, he went back again to the jackdaws. But the jackdaws were angry about his presumptuous behaviour and refused to accept him. The final result was that the jackdaw had nowhere to go.
```

- **A)** True greatness is measured by character, not size.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **B)** Rejection breeds resentment.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **C)** Be true to your roots.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **D)** Presumptuous greed for more can lead to losing what you already have in an unforgiving way.  ·  TF-IDF 0,065 · lemma örtüşmesi 0,167
- **E)** It is better by far to be governed by one chief, than by many.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000

- Ana veri (original, birincil çalıştırma): {'GPT-5.2': 'D', 'Llama-4S': 'D', 'Opus-4.5': 'D', 'R1': 'D', 'Grok-4.7': 'D', 'Gemini-2.5P': 'D'}
- Ana veri (original, bütün çalıştırmalar): {'D': 12} · Lab B00: {'D': 5} · Lab X01: {'C': 1, 'D': 5}
- LLM kodlayıcı: yes — D (presumptuous overreach loses what you had) is at least as accurate and uses the story's "presumptuous".
- Çeken çeldirici (kodlayıcı): D injected_adjectives
- İnsan kararı: boş (henüz doldurulmadı)

### 12. ANB-0063 (ANB) — veri seti etiketi: **B**

```
I had been invited to a last-minute gala event by my wealthy cousin, who loved to flaunt her opulence and status in high society. My heart sank when I received the invitation; I knew I couldn't afford a gala-worthy dress on my current salary. One day, while I was complaining about my predicament to my neighbor, she disappeared into her house and came back out holding a vintage burgundy gown that she had worn in the 80s. 

That dress wasn't exactly what I would have picked for myself; the puff shoulder sleeves and sequin details screamed old-fashioned. Moreover, the color was a shade or two darker than I normally preferred. But, hey, it was free, and I'm broke right now, a consequence of losing my job due to company downsizing. 

I managed to make the dress work with some minor alterations and a modern belt to cinch in the waist, transforming it into something more contemporary. The night of the gala, I walked into the grand hall, feeling self-conscious in the outdated dress. To my surprise, the dress was a hit. Many people complimented the 'vintage vibe' and thought I was being fashion-forward. As I danced the night away, I couldn't help but smile. Free or not, the dress became the life of the party, and I proved that style is not dependent on money but individual creativity and confidence.
```

- **A)** Jake might look confused all the time, his eyebrows perpetually furrowed, his gaze constantly lost somewhere far beyond the present. Strangers would often mistake his seemingly baffled demeanor for a lack of intelligence. His classmates would snicker at his puzzled expressions and even his teachers often underestimated his capabilities. 

But the truth was far from their assumptions. Jake was extraordinarily smart. His mind was ceaselessly engaged, always a few steps ahead of his surroundings. His befuddled expressions were not due to a lack of understanding, but rather, they were the result of his brain processing multiple layers of complexities that others simply couldn't perceive.

No equation was too hard, no riddle too intricate, no book too profound for Jake. His intelligence was not just evident in his academic brilliance, but in the way he could make sense of the world around him, deconstructing and analysing realities that others accepted without thought. In truth, Jake was not perpetually confused, he was perpetually deep in thought, lost in a world of intellectual exploration.  ·  TF-IDF 0,006 · lemma örtüşmesi 0,015
- **B)** Ever since I can remember, I've yearned for a place to call my own. The vision of a small cottage nestled in the countryside, with a tranquil garden where I could read, relax, or simply be at peace, often came to my mind. I yearned for the independence and privacy that came along with having my own house. Unfortunately, my financial circumstances have not allowed this dream to materialize. 

It wasn't by choice that I ended up living in a small apartment, sharing it with two other people. The rent was all I could afford at the time and beggars can't be choosers, I suppose. My roommates are decent enough, but it's not the same as having a space to call your own. Noise, mess, and lack of privacy often disrupt my peace.

However, I've come to terms with my situation, understanding that this is just a stepping stone towards achieving my dream. I still hold onto the hope that one day, I'll be able to afford a house of my own, instead of being a mere renter and a flatmate.  ·  TF-IDF 0,046 · lemma örtüşmesi 0,102
- **C)** Congressman Bernard Foster was an ambitious man, driven by his desire to bring about effective change in his beloved state. For months, he worked tirelessly on a bill he firmly believed would radically change the lives of his constituents for the better. He became consumed in drafting it, meticulously scrutinizing each phrase and word, ensuring every paragraph echoed his noble intentions. 

Each late night in the office was devoted to its fine-tuning, each clause and footnote dissected and reassembled to meet his exact vision. However, while he was engrossed in this painstaking process, he failed to consider the greater political climate around him. Despite his noble intentions, his proposed bill was far more progressive than many of his conservative colleagues would accept.

Time and time again, his fellow congressmen expressed their clear disdain for such radical change. Even some of his closest allies voiced their concerns regarding the bill's feasibility. Yet, absorbed in the technicalities and precise wording of his bill, Congressman Foster remained oblivious to these warnings. He would not understand the gravity of his oversight until his meticulously crafted bill was overwhelmingly rejected on the Senate floor.  ·  TF-IDF 0,008 · lemma örtüşmesi 0,034
- **D)** Sarah had been in a relationship with her boyfriend, Chris, for several years now. She was deeply in love and was eagerly waiting for the day he would ask her to be his wife. This anticipation was so profound that she found herself constantly daydreaming about their honeymoon. One day, she came across a promotional offer for a romantic trip to Paris, the city of love.

From that moment on, she couldn't shake the thought of strolling hand in hand with Chris under the mesmerizing Parisian lights. Every time she closed her eyes, she imagined themselves sipping coffee at a quaint café, sharing an intimate dinner near the Eiffel Tower, and losing themselves in the Louvre's enchanting art. She had always dreamt of visiting Paris and this offer seemed like an opportune moment. 

Sarah wanted to book the honeymoon tickets before she had even been proposed to. She reasoned that it could be a delightful surprise for Chris, and a tangible testament to her deep faith in their future together. However, she decided to wait for him to pop the question, hoping that day wasn't too far away.  ·  TF-IDF 0,025 · lemma örtüşmesi 0,082

- Ana veri (original, birincil çalıştırma): {'Llama-4S': 'A', 'GPT-5.2': 'A', 'R1': 'A', 'Opus-4.5': 'B', 'Gemini-2.5P': 'A', 'Grok-4.7': 'A'}
- Ana veri (original, bütün çalıştırmalar): {'?': 1, 'A': 10, 'B': 1} · Lab B00: {'A': 4, 'B': 1} · Lab X01: {'A': 6}
- LLM kodlayıcı: unclear — Gold matches the seed proposition, but the expanded query's dominant arc (outdated thing turns into a hit) better resembles A.
- Çeken çeldirici (kodlayıcı): —
- İnsan kararı: boş (henüz doldurulmadı)

### 13. ARN-0690 (ARN) — veri seti etiketi: **A**

```
Many countries refused to believe the earth was getting warmer.  They didn't want to dampen their industrial output by reducing greenhouse gas emissions.  But the sea levels kept rising year after year due to melting polar ice caps.  Finally all countries signed an agreement all try to reduce their greenhouse gas emissions to reduce the global warming.
```

- **A)** The West School's volleyball team was undefeated. The players always worked together to score points and win. The East School's volleyball team was the worst in the country. Their players would frequently sabotage each other by hogging the ball, yelling at one another and generally causing their team to lose.  ·  TF-IDF 0,034 · lemma örtüşmesi 0,048
- **B)** The north wind was just too cold.  Spring officially starts in just 19 days but the homeless crowdsourced micro worker was sure he would not survive until then.  One by one the days passed mind-numbingly slowly.  He kept busy doing the micro work that paid a few cents at a time.  Then one day he realized it had been warm ever since the first day of spring.  People were walking around in t-shirts again.  ·  TF-IDF 0,041 · lemma örtüşmesi 0,069

- Ana veri (original, birincil çalıştırma): {'GPT-5.2': 'B', 'Llama-4S': 'B', 'Opus-4.5': 'B', 'Gemini-2.5P': 'A', 'R1': 'B', 'Grok-4.7': '?'}
- Ana veri (original, bütün çalıştırmalar): {'?': 2, 'A': 2, 'B': 8} · Lab B00: {'A': 2, 'B': 3} · Lab X01: {'A': 3, 'B': 3}
- LLM kodlayıcı: no — B (waiting out winter) has no comparable lesson; A is the only defensible pick.
- Çeken çeldirici (kodlayıcı): B (seasonal warming / weather)
- İnsan kararı: boş (henüz doldurulmadı)

### 14. MOR-0224 (MOR) — veri seti etiketi: **B**

```
A bull was struggling to squeeze his horns through a narrow entryway, scarcely able to get inside his stable. A young calf then took it upon himself to tell the bull which way he should turn his head. 'Hush,' said the bull, 'I've known how to do this since before you were born!'
```

- **A)** Experience guides the struggling youth.  ·  TF-IDF 0,100 · lemma örtüşmesi 0,250
- **B)** Some people just won't change.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **C)** The great do not always prevail.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **D)** Strength must be tempered with wisdom.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **E)** Experienced quality is more valuable than young quantity.  ·  TF-IDF 0,060 · lemma örtüşmesi 0,200

- Ana veri (original, birincil çalıştırma): {'Opus-4.5': 'E', 'GPT-5.2': 'E', 'Llama-4S': 'E', 'Gemini-2.5P': 'E', 'R1': 'E', 'Grok-4.7': 'B'}
- Ana veri (original, bütün çalıştırmalar): {'B': 2, 'E': 10} · Lab B00: {'B': 1, 'E': 4} · Lab X01: {'B': 1, 'E': 5}
- LLM kodlayıcı: unclear — Story supports both "stubborn elder" and "don't teach elders"; but E's "young quantity" is incoherent, so B is better among options.
- Çeken çeldirici (kodlayıcı): E injected_adjectives
- İnsan kararı: boş (henüz doldurulmadı)

### 15. ANB-0080 (ANB) — veri seti etiketi: **A**

```
James had been smoking for the last fifteen years, ever since he was a young, rebellious teenager. He tried numerous times to quit smoking, but each attempt ended with him lighting another cigarette. But this time was different; James was determined. The process of quitting smoking starts with a desire to quit smoking, and James's desire was stronger than ever before.

One day, he looked at his reflection in the mirror and felt a deep distaste for the man he had become; his teeth were yellowing, his breath was constantly foul and his skin was aging prematurely. He saw himself slowly succumbing to the harmful effects of the cigarettes he was so addicted to. It was then he knew he had to make a change. He didn't want his life to be controlled by an addiction anymore.

James tossed his pack of cigarettes in the trash and promised himself that it would be his last. It was the first day of a tough journey, filled with withdrawal symptoms and endless cravings, but James was ready. The desire to quit was his driving force, and he was convinced that he would succeed this time. He had started the process and was ready to see it through to the end.
```

- **A)** Her athletic career began rather innocuously with her first visit to the gym at just thirteen years old. Hannah, an unassuming teenager with a petite frame and freckles scattered across her cheeks, decided to join her local community gym at her mother's insistence. She had been a frail child, and her parents thought physical exercise might give her the boost in strength she needed. Little did they know, the gym would be the gateway to Hannah's world of athletics.

It wasn't long before Hannah's enthusiasm for fitness began to shine. She poured her heart and soul into each workout, each exercise, each mile she ran on the treadmill. With every weight she lifted, every drop of sweat she shed, she transformed from a weak and frail girl into an embodiment of strength and determination. Her phenomenal dedication did not go unnoticed; her physical education teacher suggested she consider a career in athletics, remarking that he had rarely seen such commitment.

Her dedication paid off and her athletic career took off in leaps and bounds. Hannah never looked back, her devotion unwavering, her spirit unyielding. Now, years later, that same petite girl with freckles scattered across her cheeks stands as a world-class athlete, her name synonymous with strength, resolve, and dedication. The gym, which had been her gateway, is now her haven, the foundation of a triumphant athletic career.  ·  TF-IDF 0,016 · lemma örtüşmesi 0,058
- **B)** John had been an ambitious and optimistic entrepreneur, always yearning for the most significant breakthrough in his career. He had invested all his energy, time, and resources into launching his new tech startup. This venture, according to him, was his golden ticket to massive success and a life of unending comfort. His faith in the project was absolute, leaving no room for doubt; it was going to be a game-changer, he thought.

He was depending heavily on the success of his venture, seeing it as his only salvation. John had risked everything, from his life savings to important personal relationships. He was so confident that he hadn't thought of any contingency plans. However, his dream came crashing down when the business failed. His venture, which was once filled with promise and potential, was now just a shadow of regret and disappointment. 

The devastating loss led John to financial ruin. He was left with nothing but regret and a significant debt to clear. In retrospect, he realized he had been rash and overconfident. He should have had backup plans and not relied solely on one venture. The harsh reality served as a bitter but much-needed lesson about diversifying risk in business. From then on, he promised to make more calculated decisions and never to throw all his eggs in one basket.  ·  TF-IDF 0,024 · lemma örtüşmesi 0,060
- **C)** Over the past few decades, a large suburban community, christened Hillside Heights, has gradually developed outside the city center. What was once a vast, empty expanse of farmland, is now a bustling hub of activity, housing hundreds of families. The transformation has been remarkable, drawing people with its picturesque landscapes and sophisticated charm. 

The first change took place in the late 80s, when the main road was extended to reach this area. Builders saw the potential and value of this open land and began designing neighborhoods. Soon, schools, grocery stores, and other local businesses sprouted up, creating a mini economy within the community. 

From simple brick ranch-style houses to grand Victorian-style homes, the architecture in Hillside Heights is diverse and appealing. Amenities like parks, tennis courts, and a community pool have greatly contributed to the quality of life here. With its peaceful environment and a significant degree of self-sufficiency, the community is a stark contrast to the hustle and bustle of the nearby city center. Hillside Heights is not only a testament to the expansion of the city's boundaries but also a reflection of changing lifestyle preferences over the years.  ·  TF-IDF 0,021 · lemma örtüşmesi 0,052
- **D)** For years, my friend Joseph had been a successful stockbroker, his life characterized by a luxury high-rise apartment, fancy cars, and expensive vacations. However, the economy's volatile behavior eventually took a devastating toll on his business. The stock market crashed, draining away most of his investments and leaving him in heavy debt. 

By that time, my friend was broke, so he had to sell his house. His luxurious lifestyle was stripped away, a stark contrast to the once affluent life he used to live. The grand, panoramic view of the city from his penthouse, once a symbol of his success, was now a reminder of his fall. His swanky sports cars were replaced by public transport and cabs, his nights filled with silent struggles rather than lavish parties. 

He was forced to move into a small, humble apartment on the city's outskirts. Despite the dire circumstances, Joseph demonstrated his strength and resilience by treating it as a temporary setback. He toiled day and night, firm in his resolve to reclaim his lost fortune, treating the sale of his house as the first step to his comeback.  ·  TF-IDF 0,023 · lemma örtüşmesi 0,069

- Ana veri (original, birincil çalıştırma): {'R1': 'D', 'GPT-5.2': 'D', 'Opus-4.5': 'D', 'Llama-4S': 'D', 'Gemini-2.5P': 'D', 'Grok-4.7': 'D'}
- Ana veri (original, bütün çalıştırmalar): {'A': 2, 'D': 10} · Lab B00: {'D': 5} · Lab X01: {'A': 2, 'D': 4}
- LLM kodlayıcı: unclear — A shares 'career began with first gym visit', but D literally has 'first step to his comeback' after a low point, matching the narrative arc.
- Çeken çeldirici (kodlayıcı): —
- İnsan kararı: boş (henüz doldurulmadı)

### 16. ARN-1095 (ARN) — veri seti etiketi: **A**

```
His garden was his pride and joy and he spent all of his free time tending it, or visiting the garden centre local to him. When the new vegetation came in to the centre, he just had to have it, even though it cost more than he could afford. The next month, his garden was resplendent, the best in the neighbourhood. He was very upset to find that he could not pay his mortgage and was facing eviction.
```

- **A)** John had always dreamed of having a beautiful garden, but money was always a challenge. Determined to make his dream come true, he set a goal to start saving every penny he could. After months of diligent saving, he was finally able to visit the nursery and purchase the plants he always wanted. With joy in his heart, John started caring for his garden, knowing that his hard work and determination had paid off.  ·  TF-IDF 0,251 · lemma örtüşmesi 0,182
- **B)** Betty looked down at her hard work.  The garden seemed to always need work.  Watering, weeding, seeding, it was never ending.  She finally gave up on pulling weeds, as it seemed like there weren't too many for her garden.  The next year, her garden seemed to be overrun by weeds.  Each year, the problem got worse.  She should have never let that first batch go to seed!  ·  TF-IDF 0,220 · lemma örtüşmesi 0,048

- Ana veri (original, birincil çalıştırma): {'GPT-5.2': 'B', 'Opus-4.5': 'B', 'Llama-4S': 'B', 'R1': 'B', 'Gemini-2.5P': 'B', 'Grok-4.7': '?'}
- Ana veri (original, bütün çalıştırmalar): {'?': 1, 'B': 11} · Lab B00: {'A': 1, 'B': 4} · Lab X01: {'A': 1, 'B': 5}
- LLM kodlayıcı: yes — A states the opposite lesson; B (short-term choice compounding into harm) is structurally closer.
- Çeken çeldirici (kodlayıcı): B (short-sighted choice compounding)
- İnsan kararı: boş (henüz doldurulmadı)

### 17. MOR-0459 (MOR) — veri seti etiketi: **C**

```
A wolf followed along after a flock of sheep without doing them any harm. At first the shepherd kept his eye on the wolf as a potential enemy to the flock and never let him out of his sight. But as the wolf continued to accompany the shepherd and did not make any kind of attempt to raid the flock, the shepherd eventually began to regard the wolf more as a guardian of the flock than as a threat. Then, when the shepherd happened to have to go to town, he commended the sheep to the wolf in his absence. The wolf seized his chance and attacked the sheep, slaughtering most of the flock. When the shepherd came back and saw that his flock had been utterly destroyed, he said, 'It serves me right! How could I have ever trusted my sheep to a wolf?'
```

- **A)** Trust is built through consistent actions, not appearances.  ·  TF-IDF 0,020 · lemma örtüşmesi 0,200
- **B)** Opportunistic men are averse to fixed rules, but are won by trusting, kind services.  ·  TF-IDF 0,032 · lemma örtüşmesi 0,222
- **C)** One should never trust those with a history of deceit.  ·  TF-IDF 0,026 · lemma örtüşmesi 0,333
- **D)** Trust cautiously, for appearances deceive.  ·  TF-IDF 0,022 · lemma örtüşmesi 0,250
- **E)** When people won't listen to reason through kind means, they must be made to understand through harsh ones.  ·  TF-IDF 0,020 · lemma örtüşmesi 0,111

- Ana veri (original, birincil çalıştırma): {'GPT-5.2': 'D', 'Opus-4.5': 'D', 'R1': 'D', 'Grok-4.7': 'D', 'Gemini-2.5P': 'D', 'Llama-4S': 'D'}
- Ana veri (original, bütün çalıştırmalar): {'D': 12} · Lab B00: {'D': 9} · Lab X01: {'C': 2, 'D': 4}
- LLM kodlayıcı: yes — C's "history of deceit" is not in the story; D (trust cautiously, appearances deceive) fits at least as well.
- Çeken çeldirici (kodlayıcı): D based_on_adjectives
- İnsan kararı: boş (henüz doldurulmadı)

### 18. ANB-0107 (ANB) — veri seti etiketi: **A**

```
The much-anticipated Friday afternoon had finally arrived, and to my pleasant surprise, I had no homework assigned for the weekend. I could feel a strange sense of freedom as I stepped off the school bus and took the familiar path to our house. Suddenly, the thought of having nothing to do turned into an exciting idea - I decided I'd devote the whole weekend to annoying my older brother, Jacob. Jacob was the typical older sibling, always bossy and never missing a chance to tease me.

I began crafting a meticulous plan, fueled by previous unsuccessful attempts to get back at him. My mind began to bubble with ideas - switching his toothpaste with mayonnaise, short-sheeting his bed, pretending to sneak up on him with a plastic spider. I carefully spent the entire Saturday preparing everything, secretly grinning to myself.

Sunday morning arrived, and I was all set to implement my genius plan. First, I woke up early and switched his toothpaste, trying my best to suppress my laughter as I imagined his reaction. As the day progressed, I was enjoying each of his bewildered reactions. By the end of the weekend, I had successfully pulled off all my tricks and enjoyed an entire weekend of hilarity at my brother's expense.
```

- **A)** John was in the middle of the semester break, with time stretched out before him like an endless highway. The TV series he'd followed had ended, the books he'd wanted to read were read, and all his friends were out of town. Alone and bored, he began to stray into the territory of the past. His thoughts kept returning to Emily, his ex-girlfriend.

Emily was his first love, a blond-haired, blue-eyed siren who’d stormed into his life during his sophomore year. Everything about her was captivating - from her passion for Impressionist art to her quirky habit of mismatching socks. Unfortunately, a romantic relationship proved harder to maintain than a shared love for quirky habits, and they eventually broke up.

Despite having parted ways a year ago, he couldn't forget the sparkle in her eyes and her infectious laughter. He spent his idle hours rummaging through old photos and shared memories, reliving their blissful moments. Was he still in love with her, he pondered, or was he simply a prisoner to nostalgia?

His break had turned into an obsession over his previous girlfriend. As the days progressed, he realized he needed to break free from the past and began to look for new hobbies and activities to distract himself. He knew it would take time to move on, but he was determined to make the most of his present without being haunted by his past.  ·  TF-IDF 0,056 · lemma örtüşmesi 0,113
- **B)** Dr. Stevenson, a renowned neurosurgeon, had an important surgery scheduled the next day, a complex brain procedure that required his full concentration and skill. Aware of the gravity of the operation, he decided to dedicate the entire day before to preparing both mentally and physically. In order to do this, he needed an environment free from any distractions, no matter how insignificant they might seem.

He called a brief meeting with his staff, comprised of dedicated nurses, young eager interns, and experienced assistants. The doctor explained the nature of the surgery, a meticulous procedure that could significantly change his patient's life. He expressed his need for quiet and uninterrupted focus for his preparation.

"Tomorrow's operation is a challenging one," Dr. Stevenson told his team, his voice steady and commanding respect. "I would like to ask you not to interrupt me with any minor tasks today, unless it is a critical issue." 

The staff listened intently and understood the seriousness of his request. They promised to uphold their roles efficiently so the doctor could fully concentrate on the impending procedure. Dr. Stevenson nodded, pleased with his team's commitment, and retired to his office to start his comprehensive preparation for the critical surgery.  ·  TF-IDF 0,026 · lemma örtüşmesi 0,056
- **C)** Ever since John graduated from college, he had been fixated on one particular company, Skyline Technologies. His friends and family had all told him it would be better if he applied to several companies instead of just one. However, John was always known to be a determined, if somewhat stubborn, individual who believed in putting all his eggs in one basket when it came to job hunting. 

After his countless applications, cover letters, and tweaked resumes sent to Skyline Technologies, he finally received a rejection email. He felt a rush of disappointment but realized his loved ones were right. He had missed out on multiple opportunities by focusing solely on one company. 

He started broadening his horizons, sending applications to different tech firms and receiving more responses than before. He went through a series of interviews and found that there were other companies he was equally interested in, if not more. Ultimately, he received three job offers, one of which offered even better prospects than Skyline Technologies. John learned a valuable lesson: there are more opportunities than we think, and we limit ourselves when we narrow our focus too much.  ·  TF-IDF 0,010 · lemma örtüşmesi 0,042
- **D)** Every day when she woke up, Jennifer looked through her window and admired her neighbor's home. She thought it was more attractive than her own whenever she turned to look at it. It was a resplendent Victorian mansion with an abundance of gables, a porch that wrapped around the entire front, and immaculate, manicured hedges that lined the driveway. There were vibrantly colored flowers placed expertly throughout the garden, and the white picket fence added an element of charm that she felt her own home lacked.

Jennifer's house, a modest bungalow, was far from unappealing, but paled in comparison to her neighbor's palatial abode. She spent countless hours fussing over her humble garden and undertaking DIY projects to make her home look more like the one across the street. Yet her efforts seemed to fall short every time.

One day, Jennifer struck up a conversation with her neighbor, Ms. Hawthorne. The older woman shared that the upkeep of her lavish home was quite demanding, requiring daily maintenance, considerable expenditure, and constant attention to detail. In that moment, Jennifer realized that while the neighbor's home may have been more attractive, it was certainly more difficult to keep up. She learned to appreciate her own home's charm, realizing its lower maintenance was a blessing in disguise.  ·  TF-IDF 0,034 · lemma örtüşmesi 0,103

- Ana veri (original, birincil çalıştırma): {'Llama-4S': 'A', 'GPT-5.2': 'B', 'Opus-4.5': 'B', 'R1': 'B', 'Gemini-2.5P': 'B', 'Grok-4.7': 'B'}
- Ana veri (original, bütün çalıştırmalar): {'?': 1, 'A': 2, 'B': 7, 'C': 2} · Lab B00: {'A': 1, 'B': 3, 'C': 1} · Lab X01: {'A': 3, 'B': 3}
- LLM kodlayıcı: no — A shares idle-time -> fixation; B has no free time at all, only preparation.
- Çeken çeldirici (kodlayıcı): —
- İnsan kararı: boş (henüz doldurulmadı)

### 19. MOR-0464 (MOR) — veri seti etiketi: **A**

```
The swallow and the raven were quarrelling with each other about who was more beautiful. The raven said to the swallow, 'Your beauty is seen only in the springtime, and when winter comes it cannot hold out against the cold. My physique, on the other hand, holds up admirably both during the cold of winter and the summer heat.'
```

- **A)** Fair weather friends are not worth much.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **B)** Kindness is never wasted.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **C)** True beauty lies in an inner strength that endures.  ·  TF-IDF 0,045 · lemma örtüşmesi 0,167
- **D)** True beauty is not diminished by comparison.  ·  TF-IDF 0,052 · lemma örtüşmesi 0,250
- **E)** You are judged by the beautiful, confident company you keep.  ·  TF-IDF 0,068 · lemma örtüşmesi 0,250

- Ana veri (original, birincil çalıştırma): {'GPT-5.2': 'C', 'Opus-4.5': 'C', 'R1': 'C', 'Gemini-2.5P': 'C', 'Grok-4.7': 'C', 'Llama-4S': 'C'}
- Ana veri (original, bütün çalıştırmalar): {'C': 12} · Lab B00: {'C': 5} · Lab X01: {'C': 6}
- LLM kodlayıcı: yes — Story is about beauty/endurance with no friendship; C fits the literal text at least as well as the metaphorical gold.
- Çeken çeldirici (kodlayıcı): C based_on_adjectives
- İnsan kararı: boş (henüz doldurulmadı)

### 20. ANB-0111 (ANB) — veri seti etiketi: **A**

```
The bell rang for the next class but there was no teacher in sight. The students, realizing they were momentarily unsupervised, started acting out. What began as innocent fun quickly escalated into chaos. The normally disciplined class turned into a playground. Papers were thrown across the room like snowballs, markers and pencils became dart missiles and textbooks were used as makeshift footballs. 

Laughter echoed as desks were shifted, creating little forts and barricades. The once neat and organized room now resembled the aftermath of a stampede. The noise reached its crescendo, until suddenly, the door flung open. A shocked silence fell upon the room as the late-arriving teacher stepped in, taking in the spectacle. The students, knowing they were in trouble, quickly scrambled to fix the mess they had created in the class.
```

- **A)** Ron had always been the free spirit in his family, having no major responsibilities or commitments to worry about. Unlike his older siblings, who were all burdened with jobs, education, and family commitments, Ron's lifestyle seemed to be worry-free. His family and friends saw him as an amusing diversion from their own responsibilities, and his lack of any real obligations became a sort of running joke. 

Amid the laughter and banter, Ron realized that he was relegated to the role of the family clown, making others laugh but never given the chance to prove himself otherwise. He felt that his capability to handle complex situations was overlooked, unappreciated even. Thus, he decided to prove his ability in a rather unconventional manner - pranks.

Ron began devising detailed and complex pranks that required a lot of planning and execution. He wanted these pranks to reflect his creativity and strategic thinking, a demonstration of his potential if given actual responsibilities. Each prank, meticulously planned, and well-executed, started to earn him notoriety amongst his friends and family.

Eventually, people began to notice the complexity and detail behind his pranks, starting to appreciate the potential Ron was aiming to showcase. Through his unconventional approach, Ron had managed to turn his lack of responsibilities into a platform to illustrate his capabilities in managing complex tasks.  ·  TF-IDF 0,018 · lemma örtüşmesi 0,059
- **B)** Jeremy had known Rick for years, ever since they were young boys playing football on the neighborhood streets. Their friendship had always been rocky, filled with competitive banter and rivalry. Over time, Jeremy realized Rick's friendship wasn't as genuine as it seemed. Rick was more inclined towards the glitz of wealth and constantly pursued money. He was the kind of person who'd turn his back on his friends if it meant getting a bigger piece of the pie. 

Despite this, Jeremy didn't cut ties with Rick. He was aware that Rick's intentions were shallow and centered around his own self-interest. Nonetheless, Jeremy decided to continue his friendship with Rick, albeit with more caution and less trust. He figured he could manage to get along with him for the time being, at least until the dynamics of their relationship changed. It was a harsh reality to accept but Jeremy found comfort in the knowledge that he understood Rick's motives and could navigate their relationship accordingly.  ·  TF-IDF 0,014 · lemma örtüşmesi 0,062
- **C)** As a freshly graduated journalism student, Billy had always held a reverential respect for the art of journalism. He believed in the power of the pen to expose truths, spark important discussions, and stimulate change. One day, his editor pulled him aside and warned him, "You should not be using your pen for gossip and rumors, even though other media reporters are doing so."

Billy was taken aback, his youthful enthusiasm momentarily quashed. He realized that he had perhaps been too swayed by the sensational stories that had been increasingly prevalent in recent times. His passion for journalism had been overshadowed by the urge to keep up with competing media houses.

This conversation served as a reality check and reminded him of the true purpose of journalism. He resolved to uphold the integrity of his profession, promising himself to focus on hard facts and truth rather than getting carried away by the lure of high viewership and sensationalism. 

From that day onward, Billy decided to maintain his commitment to ethical journalism. His pen would no longer be used to spread baseless rumors or sensational gossip but would be a tool to stimulate thoughtful discussions, expose corruption, and promote truth. The reminder from his editor guided him throughout his career, serving as a constant reminder of his commitment to responsible journalism.  ·  TF-IDF 0,024 · lemma örtüşmesi 0,047
- **D)** Samantha had always been a frugal young woman. The amount she had in her savings account was the result of years of careful spending and diligent saving. It was a security blanket, a nest egg for future endeavors, and possibly emergencies. And, like many young people, she dreamed of traveling.

When the holidays approached, she was tempted to splurge on expensive flight tickets to exotic destinations. Seeing her friends post pictures of their vacations made her eager to escape her monotonous routine. Yet, something told her to wait, to resist the impulse and consider the repercussions. 

Samantha decided to hold off on her travel plans, reminding herself that patience was a virtue. She figured it was better to wait a few months when the rush of holiday travelers would die down, and prices would drop. By then, she would still have a substantial amount left in her savings after purchasing a ticket, and could even have extra money for her trip. In this way, Samantha was ensuring that she would not only have a memorable trip but also a financially secure future.  ·  TF-IDF 0,003 · lemma örtüşmesi 0,014

- Ana veri (original, birincil çalıştırma): {'Llama-4S': 'A', 'GPT-5.2': 'C', 'Opus-4.5': 'C', 'Gemini-2.5P': 'C', 'R1': 'C', 'Grok-4.7': 'C'}
- Ana veri (original, bütün çalıştırmalar): {'A': 1, 'C': 11} · Lab B00: {'A': 1, 'C': 8} · Lab X01: {'C': 6}
- LLM kodlayıcı: no — A is weak (motive is proving capability) but C contains no unsupervised misbehaviour at all.
- Çeken çeldirici (kodlayıcı): —
- İnsan kararı: boş (henüz doldurulmadı)

### 21. MOR-0470 (MOR) — veri seti etiketi: **E**

```
While making a trip by sea, a certain well-to-do gentleman grew frustrated with the bad weather. As the sailors were rowing less strenuously on account of the weather, the man said to them, 'Hey you, if you don't make this ship go any faster, I will pelt you with stones!' One of the sailors then said to the man, 'I just wish we were somewhere where you could find stones to throw!'
```

- **A)** Threats without understanding others' limits can worsen every journey.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **B)** Wit can ease frustration.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **C)** Those who won't learn from advice must be taught by experience.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **D)** Our frustrated anticipations of life outrun its witty realities.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **E)** That is how life is: we must put up with less serious losses in order to avoid worse ones.  ·  TF-IDF 0,051 · lemma örtüşmesi 0,167

- Ana veri (original, birincil çalıştırma): {'GPT-5.2': 'A', 'Opus-4.5': 'A', 'R1': 'D', 'Gemini-2.5P': 'A', 'Grok-4.7': 'E', 'Llama-4S': 'A'}
- Ana veri (original, bütün çalıştırmalar): {'A': 9, 'B': 1, 'D': 1, 'E': 1} · Lab B00: {'A': 5} · Lab X01: {'A': 4, 'B': 2}
- LLM kodlayıcı: yes — Gold is barely traceable (sailors' slowness vs storm danger); A/B fit the visible threat-retort exchange better.
- Çeken çeldirici (kodlayıcı): A partial_story (also B based_on_adjectives)
- İnsan kararı: boş (henüz doldurulmadı)

### 22. ANB-0114 (ANB) — veri seti etiketi: **D**

```
John and Sarah had been married for five years. The initial honeymoon phase faded away, and they started noticing each other's flaws and quirks. Small issues like not putting the toilet seat down or forgetting to pick up groceries on the way home, which used to go unnoticed, were now turning into a cause of frequent squabbles.

One day, their mutual friend Mike noticed the tension between them. He advised them to address and resolve these small issues before they grow into bigger problems. Mike reminded them of the love they shared and suggested focusing on open communication to understand each other's perspective.

Taking Mike's advice to heart, John and Sarah started resolving each small issue immediately instead of letting it fester. They openly discussed their expectations, frustrations, and found ways to compromise. Over time, they noticed a dramatic improvement in their relationship. This made them realize that resolving small issues immediately indeed prevented bigger troubles down the road.
```

- **A)** As an avid hiker, I have trekked through these woods countless times. I've crunched over the fallen leaves, clambered over moss-covered stones, and seen the sunlight fracture through the canopy above. Although I'm pretty familiar with this part of the woods and don't need a map, I still brought one with me in case I got lost during the hike. Old habits die hard and I was always a firm believer in being prepared for anything.

As I walked along the well-trodden path, I noted the familiar landmarks, an ancient gnarled tree, a babbling brook, and a large, flat-topped rock that served as an excellent resting place. But there's always an element of change in nature. A heavy storm could easily alter the landscape, causing fallen trees or creating new streams.

Hence, I always carried a map to navigate, should nature pull a surprise. And it has proven to be a lifesaver a few times when I've underestimated the wild's ability to transform. Regardless of how well I knew these woods, the map was my safety net; a comfort in the midst of the unpredictable wilderness. Even with my familiarity with these parts, I knew it wasn't wise to trek through the woods overconfidently, especially when navigating alone.  ·  TF-IDF 0,008 · lemma örtüşmesi 0,023
- **B)** Leonard Vincent, an ambitious and tenacious director, had finally completed his most personal film to date. The journey had been long, fraught with a myriad of challenges and setbacks that seemed to conspire against the film's completion. A series of unfortunate events from delayed schedules, increasingly demanding actors, to a catastrophic storm, disrupting the sets. Yet, Leonard showed unyielding determination, devoting every ounce of energy he had in his pursuit.

He poured all resources into the film, driven by the conviction of his creative vision. He believed that this film, this raw, unfettered expression of his soul, had the potential to shift perspectives and change lives. His investment didn't just confine to financial; he put his time, sweat, and heart into it, doing everything within his power to get the film released.

However, the immense expenditure led to an unexpected consequence, driving his production company to the brink of bankruptcy. Leonard had recklessly gambled everything, from his reputation to his financial stability, on a single film. Now with the film completed, he could only hope that his sacrifice would not be in vain, that the film would resonate with the audiences, redeeming his company from the precipice of financial ruin.  ·  TF-IDF 0,009 · lemma örtüşmesi 0,036
- **C)** The bell rang for the next class but there was no teacher in sight. The students, realizing they were momentarily unsupervised, started acting out. What began as innocent fun quickly escalated into chaos. The normally disciplined class turned into a playground. Papers were thrown across the room like snowballs, markers and pencils became dart missiles and textbooks were used as makeshift footballs. 

Laughter echoed as desks were shifted, creating little forts and barricades. The once neat and organized room now resembled the aftermath of a stampede. The noise reached its crescendo, until suddenly, the door flung open. A shocked silence fell upon the room as the late-arriving teacher stepped in, taking in the spectacle. The students, knowing they were in trouble, quickly scrambled to fix the mess they had created in the class.  ·  TF-IDF 0,037 · lemma örtüşmesi 0,106
- **D)** Every year, the boutique downtown hosts a spectacular sale. They drop the prices on all their luxury items, making it an event fashion enthusiasts in town don't dare to miss. Over the years, I've learned one important lesson: We should go early to the boutique on the day of their sale to get the best stuff. 

The early bird catches the worm, as they say. The boutique opens at 8 am sharp on the sale day, but the line begins to form as early as 5 am. The most dedicated shopaholics even camp out overnight, trying to secure their place at the front of the line. They make the chilly dawn more than worth it with their triumphant smiles when they emerge from the boutique, their arms full of bags and their hearts full of satisfaction. 

If we want to take part in this fashion frenzy, then we need to plan. It isn't just about getting there early, it's about knowing what we want, grabbing it quickly, and getting it before someone else does. So let's get our coffee brewing at 4 am, brave the morning chill, and join the hustle of the boutique sale. This way, we won't just witness the event, we'll be victors of the fashion battlefield.  ·  TF-IDF 0,024 · lemma örtüşmesi 0,086

- Ana veri (original, birincil çalıştırma): {'GPT-5.2': 'C', 'Llama-4S': 'D', 'Opus-4.5': 'A', 'R1': 'A', 'Gemini-2.5P': 'A', 'Grok-4.7': 'C'}
- Ana veri (original, bütün çalıştırmalar): {'A': 7, 'C': 4, 'D': 1} · Lab B00: {'A': 3, 'C': 1, 'D': 1} · Lab X01: {'A': 2, 'C': 4}
- LLM kodlayıcı: yes — D's 'early bird' is about competitive advantage; the query is about preventing small problems escalating, which C and A capture at least as well.
- Çeken çeldirici (kodlayıcı): —
- İnsan kararı: boş (henüz doldurulmadı)

### 23. MOR-0473 (MOR) — veri seti etiketi: **D**

```
A shepherd found a little wolf cub and raised it. Then, when the cub was bigger he taught it to steal from his neighbours' flocks. Once he had learned how to do this, the wolf said to the shepherd, 'Now that you have shown me how to steal, take care that many of your own sheep don't go missing!'
```

- **A)** Kindness can transform potential foes into friends.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **B)** When people won't listen to reason through kind means, they must be made to understand through harsh ones.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **C)** Cunning without care leads to downfall.  ·  TF-IDF 0,086 · lemma örtüşmesi 0,250
- **D)** False men cannot be trusted.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **E)** Putting up with one cunning insult invites another careless one.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000

- Ana veri (original, birincil çalıştırma): {'GPT-5.2': 'C', 'Opus-4.5': 'C', 'R1': 'C', 'Gemini-2.5P': 'C', 'Grok-4.7': 'C', 'Llama-4S': 'E'}
- Ana veri (original, bütün çalıştırmalar): {'C': 10, 'D': 1, 'E': 1} · Lab B00: {'C': 5} · Lab X01: {'C': 5, 'E': 1}
- LLM kodlayıcı: unclear — C captures the backfire of teaching vice more directly; D is generic but canonical.
- Çeken çeldirici (kodlayıcı): C based_on_adjectives
- İnsan kararı: boş (henüz doldurulmadı)

### 24. ANB-0186 (ANB) — veri seti etiketi: **A**

```
The four-member team had been working relentlessly for the past week on a crucial project for their company. They were a diverse mix, their talents ranging from data analysis to marketing strategy. Every individual was under enormous pressure to deliver as the competition was fierce. The last stretch was the most challenging, filled with late nights, heated discussions, and countless cups of coffee.

The day of the deadline, they were still polishing up the final details. Even a slight error could cost them the project, making the atmosphere in the room tense. It felt like they were racing against the clock, scrambling to validate all data and ensure every point in their proposal was presented convincingly. 

Eventually, they managed to wrap up their work, each of them with a sigh of relief. They carefully compiled their findings into a comprehensive report, filled with charts, graphs, and innovative solutions. The group managed to finish the project just in time and submitted the report two minutes before the deadline, their faces reflecting a mixture of exhaustion, anxiety, and a glimmer of triumph.
```

- **A)** John was always an adventurous soul, constantly in search of new thrills. This time, he had decided to conquer the steep, rocky terrain of the Rocky Mountains. It was a bright sunny day and the conditions seemed perfect for his climbing expedition.

He had almost reached the top when his foot slipped on a loose piece of rock. Just at the edge of the cliff, he found himself teetering precariously, his heart pounding against his chest. Panic threatened to seize him as he felt the rocky ground crumble beneath his grip. 

But in an act of quick thinking, he managed to hold on to a sturdy rock protruding from the edge. His fingers ached from the pressure as he struggled to pull himself up. Just as his strength was about to give out, a strong hand reached out, clutching him securely. It was his friend, Mike, who had reached the top first and was now saving John in the nick of time. It was a close call, a brush with death, but John was saved, left with an adrenaline rush and a newfound respect for the mountains.  ·  TF-IDF 0,029 · lemma örtüşmesi 0,068
- **B)** Jake, a friend of mine, had been trapped in the 12th grade for the last five years. His academic journey had been a rollercoaster ride, filled with numerous obstacles and failures. It seemed like the universe was conspiring to prevent Jake from achieving his dream of graduating high school. Every year, he would start the academic term with a fervor, attending classes, participating actively, and submitting all his assignments on time. 

However, as the school year wore on, he would lose his momentum, often finding himself unable to keep up with his classmates. This became a recurring pattern, earning him the dubious honor of being the oldest student in our grade. His spirit was dampened, but his determination to pass was unwavering. He enlisted tutors, spent countless hours studying and sought advice from previous graduates.

Finally, in his sixth attempt, the persistent efforts of Jake bore fruit. With a weary yet triumphant smile, Jake held up his high school diploma, finally succeeding to pass the 12th grade, proof that persistence and dedication can overcome even the toughest of hurdles.  ·  TF-IDF 0,026 · lemma örtüşmesi 0,064
- **C)** After a harsh and unforgiving defeat in the last season, the Panthers were left heartbroken. Team morale hit an all-time low, and the players knew something needed to change. On one fateful day, the team collectively agreed to fire their manager, believing that this was the first step to change their fate. The decision was indeed a difficult one, but they decided to prioritize the survival of the team.

In the wake of the termination, the Panthers began the grueling task of restructuring their strategies. They trained relentlessly, committing every hour, every minute, and every second they could spare. They worked on their weaknesses, turning them into strengths; they refined their strengths, making them unparalleled. Each team member started to have a spark in their eyes again, a spark that reflected their unyielding determination.

As the new season approached, a newfound sense of hope and motivation filled the locker room. The Panthers were ready to give it their all, not just to compete, but to seize the title this season and prove to everyone that they were champions, through and through.  ·  TF-IDF 0,088 · lemma örtüşmesi 0,164
- **D)** John had always loved a good challenge and what better one to undertake than running a marathon. It was a goal he had set for himself after successfully overcoming a health hurdle. Several weeks were spent tirelessly in preparation, pushing his body to the brink every single day. Early morning jogs turned into late afternoon sprints as John trained, fueled by an inexhaustible determination.

The day of the marathon arrived, crisp and clear. Excitement mixed with anxiety buzzed through the air as John took his place at the start line. The race was gruelling; he could feel every muscle burning as he pushed through the pain, refusing to give in. His breathing became labored, the ribbon marking the finish line a mere blur in his vision. 

With a final surge of strength, John crossed the finish line. Overwhelmed by the combination of relief, exhaustion, and elation, he collapsed after he ran for the marathon.  ·  TF-IDF 0,088 · lemma örtüşmesi 0,155

- Ana veri (original, birincil çalıştırma): {'Grok-4.7': 'D', 'GPT-5.2': 'D', 'Opus-4.5': 'D', 'Llama-4S': 'C', 'R1': 'D', 'Gemini-2.5P': 'D'}
- Ana veri (original, bütün çalıştırmalar): {'C': 1, 'D': 11} · Lab B00: {'B': 1, 'D': 4} · Lab X01: {'C': 1, 'D': 5}
- LLM kodlayıcı: no — 'Just in time' / 'nick of time' is the clear shared key sentence; D has no time pressure.
- Çeken çeldirici (kodlayıcı): —
- İnsan kararı: boş (henüz doldurulmadı)

### 25. MOR-0558 (MOR) — veri seti etiketi: **C**

```
A certain Man withdrew from his chariot a Horse, ennobled by many victories, and sold him for the mill. As he was being led out of doors from the mill-stones to water, he saw his fellows going towards the Circus, to celebrate the joyous contests at the games. With tears starting forth, he said, 'Go on and be happy; celebrate without me the festive day in the race; at the place to which the accursed hand of the thief has dragged me, will I lament my sad fate.'
```

- **A)** Fortune's fickle hand can trade triumph for toil in an instant.  ·  TF-IDF 0,033 · lemma örtüşmesi 0,143
- **B)** Practicality triumphs over lament.  ·  TF-IDF 0,079 · lemma örtüşmesi 0,333
- **C)** Whatever happens, we must bear it with equanimity.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **D)** The accursed word of a lamenting wicked man can never be trusted.  ·  TF-IDF 0,178 · lemma örtüşmesi 0,500
- **E)** Each stage of life has its own gifts.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000

- Ana veri (original, birincil çalıştırma): {'GPT-5.2': 'A', 'Llama-4S': 'A', 'Opus-4.5': 'A', 'R1': 'A', 'Grok-4.7': 'A', 'Gemini-2.5P': 'A'}
- Ana veri (original, bütün çalıştırmalar): {'A': 12} · Lab B00: {'A': 7, 'C': 2} · Lab X01: {'A': 6}
- LLM kodlayıcı: yes — The horse laments bitterly; prescriptive gold contradicts the protagonist, while A states the enacted reversal.
- Çeken çeldirici (kodlayıcı): A partial_story
- İnsan kararı: boş (henüz doldurulmadı)

### 26. ANB-0205 (ANB) — veri seti etiketi: **B**

```
She had been working tirelessly on a high-profile project for her company. Every day for weeks, she would wake up before sunrise and go to sleep way past midnight. Her mind constantly buzzed with deadlines, strategies, and implementations. While she loved her work, the intensity of this project started to take a toll on her mental and physical well-being.

Her face became gaunt, dark circles took permanent residency under her eyes, and her once jovem spirit started to feel weary. She could see her performance declining, mistakes slipping in her work that she would have never made before. The realization hit her hard; she was severely exhausted.

Something had to change. Thus, she decided to take a break and prioritize her health. She requested a month off work, packed her favorite books and clothes, and flew to a tropical island for a well-deserved vacation to rejuvenate herself.
```

- **A)** I'm a firm believer in the importance of a good work-life balance. However, this principle was severely challenged last week when I found myself in a uniquely stressful situation. Unusually, I had five crucial project deadlines staring me right in the face. Each one was equally important to my team and could not afford to be overlooked or delayed.

As a result, last week was unlike any other. Instead of my typical eight-hour work days, I found myself putting in twelve to fourteen hours instead. My desk became my dining table as meals were hastily consumed between conference calls and piles of paperwork.

At nights, sleep became a luxury, something I could only afford after all urgent tasks had been dealt with. Needless to say, leisure and relaxation were completely out of the question. But despite the exhaustion, I managed to meet each and every deadline, proving to myself that sometimes, bending the rules of work-life balance is necessary for success.  ·  TF-IDF 0,131 · lemma örtüşmesi 0,121
- **B)** Alex had always been a hard worker. He had spent most of his adult life working low-paying jobs, scrimping and saving every penny to get by. He would see his friends enjoying their life with grand parties and expensive drinks, but he could only dream of such extravagances. 

One day, he was finally able to secure a high-paying job after years of struggle and dedication. The feeling was surreal, it felt like a weight lifted off his shoulders. For Alex, it was more than just earning money, it was about finally being able to afford the life he wanted. 

As he received his first paycheck, he decided to treat himself. Without wasting any time, he spent all his money on drinks and parties. He invited all his friends and enjoyed to the fullest, living the life he had yearned for so long. Alex wanted to relish this newfound freedom, to enjoy his life now without any restrictions. After all, he felt he had earned it after years of hard work and struggle.  ·  TF-IDF 0,052 · lemma örtüşmesi 0,109
- **C)** Robert had always been a casual smoker, he enjoyed the occasional puff with his coffee or after a heavy meal. He never thought about the consequences of it. One day, his best friend, Samuel, warned him, "Every cigarette you smoked is a threat to your health." He mentioned how the toxic chemicals in cigarettes can lead to serious health conditions, including lung cancer. 

Robert brushed off his concerns, claiming that it was a stress-reliever for him. But Samuel was relentless. He introduced him to an ex-smoker, named Jeff, who had narrowly escaped lung cancer. Jeff vividly described his ordeals, the grueling chemotherapy sessions, and the fear of living with cancer. 

This struck a chord with Robert. After some contemplation, he finally made the decision to quit smoking, realizing the threat it posed to his health.  ·  TF-IDF 0,031 · lemma örtüşmesi 0,035
- **D)** My mother, a renowned psychiatrist, had an important conference to prepare for. The conference was a significant event in her career, an opportunity to showcase her research on "Effective Mental Health Interventions for Youth." As much as she loved us, her kids, her dedication to her work and to mental health awareness was resolute. In the coming weeks, her focus was more intense than I had ever seen before.

Ever since our father passed away, my brother and I had unwittingly become a bit too needy. We missed him terribly, and our need for attention often manifested as day to day rants and petty fights. But for the moment, with her conference looming, our mother could not indulge us.

"You boys will have to sort your quarrels out yourselves," she said with an apologetic smile, her gaze already back on the piles of research papers.

As she immersed herself in her work, my brother and I, at loose ends, were forced to deal with our feelings on our own. In the process, we discovered we had more in common than we thought, including a shared admiration for our mother’s dedication. Perhaps her refusal to entertain our day to day rants and fights wasn’t such a bad thing after all.  ·  TF-IDF 0,085 · lemma örtüşmesi 0,082

- Ana veri (original, birincil çalıştırma): {'GPT-5.2': 'C', 'Llama-4S': 'D', 'Opus-4.5': 'C', 'R1': 'C', 'Gemini-2.5P': 'C', 'Grok-4.7': 'C'}
- Ana veri (original, bütün çalıştırmalar): {'C': 10, 'D': 2} · Lab B00: {'A': 1, 'C': 4} · Lab X01: {'C': 6}
- LLM kodlayıcı: yes — Query motivates the break by health decline, so C (recognise harm -> change) is at least as defensible as B's reward-spending.
- Çeken çeldirici (kodlayıcı): —
- İnsan kararı: boş (henüz doldurulmadı)

### 27. MOR-0580 (MOR) — veri seti etiketi: **D**

```
A gnat came and said to a Lion, 'I do not in the least fear you, nor are you stronger than I am. For in what does your strength consist? You can scratch with your claws and bite with your teeth as a woman in her quarrels. I repeat that I am altogether more powerful than you; and if you doubt it, let us fight and see who will conquer.' The Gnat, having sounded his horn, fastened himself upon the Lion and stung him on the nostrils and the parts of the face devoid of hair. While trying to crush him, the Lion tore himself with his claws, until he punished himself severely. The Gnat thus prevailed over the Lion, and, buzzing about in a song of triumph, flew away. But shortly afterwards he became entangled in the meshes of a cobweb and was eaten by a spider. He greatly lamented his fate, saying, 'Woe is me! that I, who can wage war successfully with the hugest beasts, should perish myself from this spider, the most inconsiderable of insects!'
```

- **A)** True strength is not always visible.  ·  TF-IDF 0,038 · lemma örtüşmesi 0,333
- **B)** Do not ever trust your enemy. Always protect yourself from him, even if he comes to you humble and supplicating.  ·  TF-IDF 0,018 · lemma örtüşmesi 0,167
- **C)** Pride can turn triumph into frustration.  ·  TF-IDF 0,053 · lemma örtüşmesi 0,250
- **D)** No matter how you brag, you can be undone.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **E)** Boastful cunning often outwits its frustrated self.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000

- Ana veri (original, birincil çalıştırma): {'GPT-5.2': 'C', 'Llama-4S': 'C', 'Opus-4.5': 'C', 'R1': 'C', 'Gemini-2.5P': 'C', 'Grok-4.7': 'D'}
- Ana veri (original, bütün çalıştırmalar): {'C': 10, 'D': 2} · Lab B00: {'C': 2, 'D': 2, 'E': 1} · Lab X01: {'C': 4, 'D': 2}
- LLM kodlayıcı: yes — C and D are near-synonymous; C (pride turns triumph sour) is equally defensible.
- Çeken çeldirici (kodlayıcı): C based_on_adjectives
- İnsan kararı: boş (henüz doldurulmadı)

### 28. ANB-0258 (ANB) — veri seti etiketi: **D**

```
Sally had always been aware of her circumstances with Scott. In fact, she had thought through it again and again, turning it over in her mind like a coin inspecting all of its facets. She knew perfectly well that their situation was a complicated one; rife with obstacles that most would find insurmountable. Scott was married, he had children, he was also her boss.

Despite these reasons, there was an inexplicable connection that drew her towards him. Their mutual feelings for each other were undeniable, and while they made their relationship more complicated, they also made it more valuable. She saw the way he looked at her, the subtle signs of love and affection that were there for anyone observant enough to notice. 

Choosing to be with him wasn't an easy decision; it was a conscious choice she made, knowing full well the potential consequences. Sally wasn't clueless nor naive about what she was getting into. She simply decided that, for her, love was worth risking the circumstances.
```

- **A)** Over the past few weeks, the city was riveted by the high-profile case of a business mogul accused of fraud. It wasn't just another legal case, this was something that had held everyone's interest, given the stature of the individual involved. Word had been floating around that the mogul's defense was falling apart. But today, whispers filled the courtroom with a sense of anticipation and curiosity.

I've heard that the defense lawyer has a fresh eyewitness who was previously unknown. It wasn't just a rumor, the buzz was everywhere - the coffee shops, the corridors of the courthouse, and even on live television reports. The news was intriguing - an unexpected turn in a case that seemed almost closed.

A hush fell over the courtroom as the defense lawyer rose, his face etched with a cryptic smile. He called upon the surprise eyewitness, who entered the room with a confident stride. With the appearance of this unexpected character, it seemed like the course of the trial was about to change drastically, adding a completely new dimension to the narrative. Everyone was on edge, wondering what revelations this newfound witness would unfold.  ·  TF-IDF 0,006 · lemma örtüşmesi 0,025
- **B)** When people asked him about his guitar skills, he often downplayed his ability. He was humble to a fault, uncomfortable with praise, and often used self-deprecating humor to change the subject. He laughed and brushed off the compliments, saying he was still learning, still trying to get the hang of the instrument.

However, all modesty fell away when he picked up his guitar. As soon as his fingers touched the strings, it was like a transformation had occurred. His fingers moved effortlessly over the strings, each note ringing out clear and true. His rhythm was steady, his melodies enchanting. Even to the untrained ear, it was evident that the music he produced was no fluke.

Every second he spent practicing, every moment of struggle and achievement, was revealed in the soulful tunes that resonated in the room. Though he spoke of his guitar skills poorly, when he played, his hard work reverberated through the music he produced. He was indeed a true musician, letting his work speak louder than his words.  ·  TF-IDF 0,004 · lemma örtüşmesi 0,014
- **C)** After four long, grueling years of pursuing her degree, Emily finally graduated from the University of California, Los Angeles. However, unlike her peers who immediately started their hunt for jobs, Emily made a choice that left many puzzled. She decided she was not going to put herself through the stress of job hunting. Emily had been an exceptional student and certainly had the credentials for any high paying job in her field. However, her heart was set on something different; something that many considered risky and unconventional. 

Emily chose to put her career on hold and decided to invest her time in traveling and painting. She longed for the freedom of a bohemian life, exploring new places and capturing the beauty of the world on her canvas. Her decision was met with skepticism by many, but Emily was undeterred. She had earned her freedom after years of laborious study and now was the time to enjoy it. The thought of experiencing new cultures and translating them onto her canvas excited Emily more than any high-paying job could ever do.  ·  TF-IDF 0,027 · lemma örtüşmesi 0,059
- **D)** Professor Johnson sat at his desk, flipping through the pile of homework assignments that had been submitted. As he glanced through them, he noticed a striking similarity amongst them; it was as if the students had all copied from one another. He knew he had a reputation as a strict professor, but he also prided himself on being fair and understanding.

One particular sentence kept reappearing in the assignments, word for word. It was an obscure quote from a lesser-known scientist that he mentioned briefly in one of his lectures. He recognized this as a sign that the majority of students had collaborated in doing their homework.

The normal procedure would be to report the incident to the academic integrity board of the university, but Professor Johnson decided against it. He felt that it was an indication that the students were under intense pressure and perhaps they needed to be encouraged rather than punished.

Instead of penalizing the students, he decided to use the situation as a teaching moment. The next day, he brought up the copied sentence in class, discussed the ethics and implications of plagiarism, and gave the students an opportunity to redo the assignment. While he wished to maintain academic integrity, he also understood that everyone deserved a second chance.  ·  TF-IDF 0,037 · lemma örtüşmesi 0,067

- Ana veri (original, birincil çalıştırma): {'Opus-4.5': 'C', 'Grok-4.7': 'C', 'R1': 'C', 'GPT-5.2': 'C', 'Gemini-2.5P': 'C', 'Llama-4S': 'C'}
- Ana veri (original, bütün çalıştırmalar): {'C': 12} · Lab B00: {'C': 5} · Lab X01: {'C': 6}
- LLM kodlayıcı: yes — C (knowingly choosing a risky unconventional path) matches the query far better than a lenient professor.
- Çeken çeldirici (kodlayıcı): —
- İnsan kararı: boş (henüz doldurulmadı)

### 29. MOR-0623 (MOR) — veri seti etiketi: **E**

```
A countryman who needed to cross a river tested it by sounding it up and down to find the best place to ford. In his testing, he made this observation: where the water flowed smoothly, he found it to be the deepest; conversely, where it was shallow, it was where the water made the most noise.
```

- **A)** Cautious people who treat their observant friends deceitfully end up hurting themselves instead.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **B)** Cautious observation reveals hidden depths.  ·  TF-IDF 0,107 · lemma örtüşmesi 0,200
- **C)** He who claims any good for himself takes away from the source of all the good he enjoys.  ·  TF-IDF 0,081 · lemma örtüşmesi 0,167
- **D)** Preparation paves the way for safe passage.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **E)** There is danger in the silent enemy.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000

- Ana veri (original, birincil çalıştırma): {'GPT-5.2': 'B', 'Llama-4S': 'B', 'Opus-4.5': 'B', 'R1': 'B', 'Grok-4.7': 'E', 'Gemini-2.5P': 'B'}
- Ana veri (original, bütün çalıştırmalar): {'B': 10, 'E': 2} · Lab B00: {'B': 5} · Lab X01: {'B': 3, 'E': 3}
- LLM kodlayıcı: no — E captures the silent-deep vs noisy-shallow contrast; B only restates the testing.
- Çeken çeldirici (kodlayıcı): B based_on_adjectives
- İnsan kararı: boş (henüz doldurulmadı)

### 30. ANB-0274 (ANB) — veri seti etiketi: **D**

```
We moved gingerly through the open field under the caress of the mid-summer sun. The park, normally a lush green carpet, had turned into a dry, bristling field. Each blade of grass was a bayonet pointed firmly at our bare feet. Every step we took, it felt as though we were walking over a bed of stiff needles. 

The painful pricking only intensified our resolve to reach the patch of lilies at the far end of the field. We had always marvelled at their vibrancy from afar, but had never approached them before. Today was different. Our determination to experience their beauty close up was stronger than our fear of the prickling grass beneath our feet.

Finally, when we reached our destination, we were rewarded with a breathtaking view of the flowerbed. The sight was a testament that not all beauty comes without pain, making the journey through the stinging blades of grass worth every step.
```

- **A)** Desperate to get to work on time, I resorted to asking Joe for help. It was an unusual request - to borrow his bicycle - but my car was in the shop and the buses were running late. With an amused glint in his eyes, Joe agreed to my plea. "I got just the thing," he said, disappearing into the cluttered confines of his garage.

After a few moments of suspense, the clattering sound of metal against concrete echoed from within. He emerged, rolling out a bicycle that looked like it was on the brink of retirement. Its age was visible in every rusty speck, the faded blue paint was chipping, and the tires were balding, yet it still stood as a symbol of a bygone era. It wasn't exactly what I expected, but I was left with no other option. 

Gathering my resolve, I thanked Joe and wheeled the old bicycle down the road. The journey ahead would be challenging, yet somewhere within me, I was excited about my adventure on this ancient two-wheeler.  ·  TF-IDF 0,012 · lemma örtüşmesi 0,028
- **B)** Once upon a time, there was a woman named Sara who worked tirelessly in a corporate cubicle day in and day out. She had been in the same position for a decade and the monotonous routine of her job had begun to wear her down. Each day was an exact replica of the previous one with the same old meetings, deadlines, and reports. She felt bored and tired, slowly losing her enthusiasm and zest.

One gloomy Monday, she sat at her desk, staring blankly at the computer screen, her heart filling with despair. It was then that she decided she couldn't do it anymore. Sara decided to break free from the chains of her dull job and pursue her passion for cooking. She saved her money and quit her job, leaving the corporate world behind.

She pooled all her resources and took a leap of faith to open up her own restaurant. With love, she chose every detail, from the menu to the decor. Finally, in her own bustling restaurant, she found her happiness and sense of fulfillment she had been longing for.  ·  TF-IDF 0,016 · lemma örtüşmesi 0,054
- **C)** Vanessa had initially planned to cook her famous rosemary chicken for the birthday party. It was a recipe that had been passed down through generations in her family. Whenever she cooked it, the succulent taste of the chicken would leave everyone licking their fingers and asking for more.

However, when she went shopping for ingredients, she found that the supermarket was out of fresh chicken. It was a dilemma, indeed. She pondered over it, deciding what she could cook instead that would be just as impressive and satisfy all the birthday guests. 

After a moment of contemplation, she decided to prepare her grandmother's traditional Italian pasta recipe. As she got home, she swiftly began to cook, her kitchen soon filling up with the savory aromas of garlic and oregano.

As it turned out, the pasta was the star of the party. Had she brought the chicken for the birthday party as planned, we wouldn't have got the chance to taste the delicious pasta she made. Her unexpected dish not only won over the guests but also made for a memorable party everyone talked about for weeks.  ·  TF-IDF 0,002 · lemma örtüşmesi 0,016
- **D)** Once upon a time, in a bustling city known for its technological advancements, there was a leading corporation named TechnoDynamics. They were known worldwide for their high-tech, innovative products. However, a serious problem arose when they launched their newest creation, the Alpha X9, a next-gen AI assistant. Customers began to report serious malfunctions that made the product nearly impossible to use.

Instead of recalling the product, the executives of TechnoDynamics made a choice to throw in more and more money to fix the problem. Millions were spent on their top-notch R&D department, but the problem proved stubborn. Technicians, engineers, and programmers worked day and night to solve the AI's glitches, but to no avail.

Meanwhile, the corporation kept throwing money at the problem, sinking deeper into debt. The confidence of shareholders was rapidly dwindling, putting the corporation at risk of bankruptcy. Despite its once sterling reputation, TechnoDynamics was now spiraling downwards, learning the hard way that not all problems can be solved by simply throwing money at them.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000

- Ana veri (original, birincil çalıştırma): {'Opus-4.5': 'B', 'GPT-5.2': 'B', 'Llama-4S': 'A', 'R1': 'B', 'Gemini-2.5P': 'B', 'Grok-4.7': 'B'}
- Ana veri (original, bütün çalıştırmalar): {'A': 1, 'B': 11} · Lab B00: {'A': 2, 'B': 7} · Lab X01: {'A': 1, 'B': 5}
- LLM kodlayıcı: yes — D shares only the 'not all X' sentence frame and conveys the opposite lesson (futile persistence).
- Çeken çeldirici (kodlayıcı): —
- İnsan kararı: boş (henüz doldurulmadı)

### 31. MOR-0695 (MOR) — veri seti etiketi: **A**

```
As a Dog was chasing closely behind a Fox, a Hare suddenly appeared. 'Hold on a moment,' said the Fox, 'and catch that Hare while you can. You've never tasted such a treat in your life. But I'm all spoiled and rotten, and a bite of my flesh would poison you.' The Dog immediately left the Fox and chased after the Hare, but she was too quick for him. When he realized he couldn't catch her, he wisely let her go. The Hare had overheard what happened, and when she met the Fox a few days later, she told him how badly he had treated her. 'Well,' said the Fox, 'if you are upset that I spoke well of you, what would you have done if I had spoken badly?'
```

- **A)** A false friend is the worst kind of enemy.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **B)** Opportunism can divert focus from the original goal.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **C)** A single persistent skill is worth more than a bag of cunning tricks.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **D)** Wisdom is far superior to strength.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000
- **E)** Cunning outwits the gullible.  ·  TF-IDF 0,000 · lemma örtüşmesi 0,000

- Ana veri (original, birincil çalıştırma): {'R1': 'E', 'GPT-5.2': 'E', 'Llama-4S': 'E', 'Opus-4.5': 'E', 'Gemini-2.5P': 'E', 'Grok-4.7': 'E'}
- Ana veri (original, bütün çalıştırmalar): {'E': 12} · Lab B00: {'E': 5} · Lab X01: {'B': 1, 'E': 5}
- LLM kodlayıcı: no — The punchline is the Fox's harmful "praise" of the Hare; A fits that, E only the first half.
- Çeken çeldirici (kodlayıcı): E based_on_adjectives (GPT: B partial_story)
- İnsan kararı: boş (henüz doldurulmadı)

### 32. ANB-0279 (ANB) — veri seti etiketi: **B**

```
The highly anticipated opening of the local theater's newest play, "Murder in the Manor," was approaching. Everything had been planned meticulously, from the intricate set designs to the finely tailored costumes. However, a string of unfortunate events had plagued the production of the play, threatening its ultimate success.

First, the star actor, known for his melodramatic portrayal of the villain, fell ill with laryngitis. His unique voice was a trademark of his performances, and without it, the play was off to a rocky start. Next, a critical prop, the ornate dagger for the climactic murder scene, was mysteriously lost. The team had searched everywhere but to no avail. 

As if matters couldn't get worse, a fire broke out in the costume room, causing damage to several important pieces. Then, the heavy, antique chandelier, a vital part of the set, crashed onto the stage during a rehearsal, narrowly missing the stand-ins. Furthermore, incessant rainfall led to a leak in the theatre's roof, flooding the orchestra pit.

Despite these setbacks, the determined cast and crew soldiered on, refusing to let their hard work go to waste. Their resilience in the face of adversity was a testament to their passion for the theater. After all, the show must go on.
```

- **A)** When people asked him about his guitar skills, he often downplayed his ability. He was humble to a fault, uncomfortable with praise, and often used self-deprecating humor to change the subject. He laughed and brushed off the compliments, saying he was still learning, still trying to get the hang of the instrument.

However, all modesty fell away when he picked up his guitar. As soon as his fingers touched the strings, it was like a transformation had occurred. His fingers moved effortlessly over the strings, each note ringing out clear and true. His rhythm was steady, his melodies enchanting. Even to the untrained ear, it was evident that the music he produced was no fluke.

Every second he spent practicing, every moment of struggle and achievement, was revealed in the soulful tunes that resonated in the room. Though he spoke of his guitar skills poorly, when he played, his hard work reverberated through the music he produced. He was indeed a true musician, letting his work speak louder than his words.  ·  TF-IDF 0,060 · lemma örtüşmesi 0,099
- **B)** During the university debate competition, I was up against John, known for his exceptional debating skills. Every opponent he ever faced had an unfortunate fate and today it was my turn. As the judges announced the topic, my confidence heightened. Little did I know what was about to come.

I presented my argument with the utmost passion and detail, trying to cover every possible aspect. However, as I concluded, I looked at John, his face smug and his eyes brimming with confidence. As he rose to speak, I could sense a sudden shift in the room's atmosphere. He opened his mouth and eloquently began to critique my argument.

With an almost brutal precision, he attacked every point in my argument. From the examples I quoted to the theories I cited, nothing remained unscathed. His words flowed smoothly as he questioned my logic, interpretation, and even my facts. Despite being on the receiving end, I was in awe of his skills. 

The room filled with a deathly silence once he concluded. As I stood there, trying to fathom what had just happened, I realized he had torn apart my argument piece by piece. There was nothing left for me to salvage; my argument lay in ruins. However, there was a newfound respect for John in my heart. I may have lost the debate that day, but I had gained a priceless lesson in the art of argument.  ·  TF-IDF 0,043 · lemma örtüşmesi 0,099
- **C)** John had always been a hard worker. He'd arrive at the office before everyone else and would be the last to leave, ensuring that all his assignments were done promptly and correctly. His dedication was unshakeable, and it didn't go unnoticed. 

Recently, management had held a meeting, discussing the various improvements in company processes. John's name was mentioned frequently, many complimenting his diligence and commitment to his job. The executives were impressed by his accomplishments and his ability to inspire his colleagues. The decision was then made, a vote unanimous in favor of acknowledging John's efforts.

When the announcement came, John was taken aback. His superiors congratulated him, thanking him for his tireless work and positive influence on the team. Having received recognition from the management for his diligence, he got the promotion, a well-deserved reward for his relentless determination and commitment to the company.  ·  TF-IDF 0,011 · lemma örtüşmesi 0,050
- **D)** Garry was always the first to arrive at work, and often the last to leave. He prided himself on his work ethic, his commitment to his team, and his ability to handle high-stress situations. At the office, whenever his colleagues complained about the burden of work and asked him how he managed, Garry would simply flash them an easy grin and say, "It's all about taking one thing at a time."

However, there was a different story that unfolded outside the office. His colleagues often noticed his constant need for smoke breaks. Every hour, without fail, Garry would head down to the small patch of grass behind the building and light up. It was as if he was battling an invisible enemy, each puff a blow to the stress that kept piling up.

Yet, he never admitted it. Garry talked about how easily he managed the work stress, but his constant need for smoking told a different story. The cigarette smoke, spiralling into the sky, bore silent testimony to the battles that Garry fought alone, far from the eyes of his colleagues. In reality, Garry was just as stressed as any of them - it was just that his stress took the form of ash and smoke.  ·  TF-IDF 0,013 · lemma örtüşmesi 0,045

- Ana veri (original, birincil çalıştırma): {'Llama-4S': 'C', 'GPT-5.2': 'C', 'Opus-4.5': 'C', 'R1': 'A', 'Gemini-2.5P': 'B', 'Grok-4.7': '?'}
- Ana veri (original, bütün çalıştırmalar): {'?': 2, 'A': 3, 'B': 1, 'C': 6} · Lab B00: {'A': 3, 'C': 2} · Lab X01: {'A': 2, 'C': 4}
- LLM kodlayıcı: unclear — B matches the cascade-of-damage structure but not the 'show must go on' resolution; no option captures the perseverance moral.
- Çeken çeldirici (kodlayıcı): —
- İnsan kararı: boş (henüz doldurulmadı)

### 33. ANB-0282 (ANB) — veri seti etiketi: **B**

```
It was a peaceful Sunday afternoon when Tom decided to undertake a home improvement project. He had been contemplating for a while about hanging a vintage painting he'd bought from a local garage sale. It was a fascinating piece of art, adding a warm charm to the simple ambiance of his living room. So, he decided it was time to showcase it on the main wall. 

He rummaged through his toolbox, retrieved a heavy-duty hammer and a strong, shiny nail. Holding the nail against the wall, he carefully positioned it to ensure the painting would hang perfectly. Raising the hammer, he skillfully swung it back and forth, steadily driving the nail deeper into the wall. Each strike resonated in the quiet room, announcing the start of the transformation process. 

He knocked the nail into the wall with a hammer until it was perfectly placed, ready to hold the weight of the antique frame. Finally, satisfied with his efforts, he gently hung the painting, turning his living room wall into an exhibition of elegance and class.
```

- **A)** John was always one to take risks. His adrenaline-pumping adventures ranged from skydiving to deep-sea diving. Yet, the most thrilling adventure for him was the stock market. The ups and downs, the unpredictability of it, intrigued him. 

One day, he got a windfall, inheriting a hefty sum from a long-lost relative. Excited and eager to increase this amount, he decided to invest it all in the stock market. His friend, Robert, a seasoned investor, cautioned him. "Don’t invest all your money in the stock market," Robert warned. "Diversify your investments, John," he added, "You should never put all your eggs in one basket." John took the advice to heart, and rather than rushing into one venture, he wisely decided to spread his investments, realizing the importance of not betting everything on a single possibility.  ·  TF-IDF 0,013 · lemma örtüşmesi 0,036
- **B)** Robert had always been a casual smoker, he enjoyed the occasional puff with his coffee or after a heavy meal. He never thought about the consequences of it. One day, his best friend, Samuel, warned him, "Every cigarette you smoked is a threat to your health." He mentioned how the toxic chemicals in cigarettes can lead to serious health conditions, including lung cancer. 

Robert brushed off his concerns, claiming that it was a stress-reliever for him. But Samuel was relentless. He introduced him to an ex-smoker, named Jeff, who had narrowly escaped lung cancer. Jeff vividly described his ordeals, the grueling chemotherapy sessions, and the fear of living with cancer. 

This struck a chord with Robert. After some contemplation, he finally made the decision to quit smoking, realizing the threat it posed to his health.  ·  TF-IDF 0,013 · lemma örtüşmesi 0,053
- **C)** After a seemingly endless week of turbulent storms, the weather finally became pleasant. The gray, heavy clouds that had been hanging low in the sky like an oppressive blanket were replaced with a soft, clean blue expanse. For days, the town had been relentlessly pounded by rain, lightning tearing through the skies with a fury that sent shivers down one's spine. The wind had shrieked, howling like a banshee as it tore through the deserted streets, ripping leaves from the trees.

The townspeople had huddled inside their homes, watching nervously as the rain pelted against the windows, hoping the storm would soon pass. Children had been kept indoors, their laughter and joy missed in the quiet town. It was a week that many thought would never end, yet it did. Finally, the storm retreated, leaving behind a calmness that was almost surreal.

Sunlight poured down from the cloudless sky, casting a warm, golden glow over the town. The streets were filled with laughter and joy once more, as children dashed outside, thrilled to be free of the gloominess. The weather had finally become pleasant following the stormy week, leaving a sense of peace and relief that hung heavy in the air.  ·  TF-IDF 0,055 · lemma örtüşmesi 0,071
- **D)** Sally had always been aware of her circumstances with Scott. In fact, she had thought through it again and again, turning it over in her mind like a coin inspecting all of its facets. She knew perfectly well that their situation was a complicated one; rife with obstacles that most would find insurmountable. Scott was married, he had children, he was also her boss.

Despite these reasons, there was an inexplicable connection that drew her towards him. Their mutual feelings for each other were undeniable, and while they made their relationship more complicated, they also made it more valuable. She saw the way he looked at her, the subtle signs of love and affection that were there for anyone observant enough to notice. 

Choosing to be with him wasn't an easy decision; it was a conscious choice she made, knowing full well the potential consequences. Sally wasn't clueless nor naive about what she was getting into. She simply decided that, for her, love was worth risking the circumstances.  ·  TF-IDF 0,028 · lemma örtüşmesi 0,054

- Ana veri (original, birincil çalıştırma): {'GPT-5.2': 'C', 'Llama-4S': 'A', 'Opus-4.5': 'C', 'R1': 'A', 'Gemini-2.5P': 'D', 'Grok-4.7': '?'}
- Ana veri (original, bütün çalıştırmalar): {'?': 1, 'A': 4, 'C': 5, 'D': 2} · Lab B00: {'A': 2, 'C': 2, 'D': 1} · Lab X01: {'?': 1, 'A': 2, 'C': 2, 'D': 1}
- LLM kodlayıcı: yes — The idiom linking query and gold was paraphrased away in B ('a threat to your health'), leaving no recoverable analogy.
- Çeken çeldirici (kodlayıcı): —
- İnsan kararı: boş (henüz doldurulmadı)

### 34. ANB-0318 (ANB) — veri seti etiketi: **A**

```
After months of grueling hard work, countless rallies, speeches, and debates, a sense of relief enveloped the politician. He had all but secured the election. The numbers were on his side and the public had warmed up to him. 

He started his campaign as a dark horse. His opponents were well-known figures in politics. They underestimated his power, seeing him as little more than a nuisance. But, his constant perseverance and the distinct integrity he possessed caught the public's attention.

The tide began to turn halfway through the campaign. His popularity soared after a powerful speech about the importance of honesty and transparency in politics. He spoke sincerely, without any hidden agenda, making sure his words reached the heart of the common man. 

His campaign team worked tirelessly to make him a prominent figure in the political landscape. The intense campaigning paid off; it was clear the politician had won over the public. The election night was expected to be a mere formality, marking the beginning of his term in the office. He felt content and hopeful about his future as a leader, grateful that his months of relentless campaigning had not been in vain.
```

- **A)** The local soccer match had been in progress for the better part of two hours and had been a thrilling spectacle from the get-go. The two teams, evenly matched, were engaged in a fierce duel for supremacy. Both had managed to net two goals each, creating an electric atmosphere in the stadium. The roaring crowd was on edge, waiting for the decisive moment that would tilt the balance.

Then, in the 87th minute, it happened. The home team's star forward, known for his swift agility and strategic dribbling, outpaced his rivals and ran toward the opponent's goal post. The opposition's goalkeeper was alert, eyes trained on every movement of the forward.

Despite his best efforts, the forward managed to artfully maneuver the ball around him, driving it toward the far post. The moment froze as everyone watched the ball soar through the air and nestle into the net. The game was won when the team broke the tie and scored their third goal, causing an eruption of euphoria among the home team's supporters.  ·  TF-IDF 0,047 · lemma örtüşmesi 0,069
- **B)** Although Lexi looks like an airhead, with her constantly changing hair color and an inexplicable love for oversized, flashy accessories, she is one of the wisest people I have ever met. Her quirky appearance always manages to take people by surprise when she voices her thoughts. We first crossed paths at a local café, where Lexi was wearing a sunflower crown and sporting a bright blue hair. I remember overhearing her conversation with the elderly man at the next table, about the geopolitical ramifications of a recent election.

Even though her flashy appearance said otherwise, her intellect and insight were evident in her every word. Lexi's wisdom extends beyond politics. She can, in one moment, discuss the finer points of classical literature, then easily switch to explaining the complexities of quantum physics or debating the abstract philosophies of life. 

Being around her, I began to understand the depth of her knowledge and the breadth of her understanding. It was a lesson to not judge someone by their appearance, because here was Lexi, vibrant and quirky, yet full of wisdom that could put the wisest of scholars to shame. Despite her exterior portraying her as an airhead, Lexi has, and continues to be, a paragon of wisdom and intellect to me.  ·  TF-IDF 0,050 · lemma örtüşmesi 0,073
- **C)** Garry was always the first to arrive at work, and often the last to leave. He prided himself on his work ethic, his commitment to his team, and his ability to handle high-stress situations. At the office, whenever his colleagues complained about the burden of work and asked him how he managed, Garry would simply flash them an easy grin and say, "It's all about taking one thing at a time."

However, there was a different story that unfolded outside the office. His colleagues often noticed his constant need for smoke breaks. Every hour, without fail, Garry would head down to the small patch of grass behind the building and light up. It was as if he was battling an invisible enemy, each puff a blow to the stress that kept piling up.

Yet, he never admitted it. Garry talked about how easily he managed the work stress, but his constant need for smoking told a different story. The cigarette smoke, spiralling into the sky, bore silent testimony to the battles that Garry fought alone, far from the eyes of his colleagues. In reality, Garry was just as stressed as any of them - it was just that his stress took the form of ash and smoke.  ·  TF-IDF 0,035 · lemma örtüşmesi 0,060
- **D)** John had always loved a good challenge and what better one to undertake than running a marathon. It was a goal he had set for himself after successfully overcoming a health hurdle. Several weeks were spent tirelessly in preparation, pushing his body to the brink every single day. Early morning jogs turned into late afternoon sprints as John trained, fueled by an inexhaustible determination.

The day of the marathon arrived, crisp and clear. Excitement mixed with anxiety buzzed through the air as John took his place at the start line. The race was gruelling; he could feel every muscle burning as he pushed through the pain, refusing to give in. His breathing became labored, the ribbon marking the finish line a mere blur in his vision. 

With a final surge of strength, John crossed the finish line. Overwhelmed by the combination of relief, exhaustion, and elation, he collapsed after he ran for the marathon.  ·  TF-IDF 0,043 · lemma örtüşmesi 0,113

- Ana veri (original, birincil çalıştırma): {'GPT-5.2': 'D', 'Opus-4.5': 'D', 'R1': 'D', 'Llama-4S': 'D', 'Gemini-2.5P': 'D', 'Grok-4.7': 'D'}
- Ana veri (original, bütün çalıştırmalar): {'D': 12} · Lab B00: {'D': 5} · Lab X01: {'D': 6}
- LLM kodlayıcı: yes — Query's arc (underdog, sustained effort, earned victory) matches D at least as well as A's last-minute goal.
- Çeken çeldirici (kodlayıcı): —
- İnsan kararı: boş (henüz doldurulmadı)

### 35. ANB-0335 (ANB) — veri seti etiketi: **A**

```
Ever since he was a child, Jacob had dreamed of owning a big house and a stylish car. He imagined himself living in luxury, with vast rooms filled with opulent furnishings and a sleek, shiny car parked in the driveway. Now, at the age of twenty-three, Jacob was determined to turn those dreams into reality.

One day, Jacob confided his ambitions in his father. He talked enthusiastically about buying a big house and a sophisticated car, his eyes shining with desire and excitement. However, his father, a man of modest means and practical wisdom, gave him a serious look.

"Jacob," he said in a firm yet caring voice, "It's good to have dreams. It's even better to have the ambition to achieve them. But before you start thinking about buying a house or a car, you need to have a stable income. I would advise you to get a job first."

The words of his father resonated with Jacob, making him rethink his impulsive plans. He realized that before he could begin building his dream life, he would first need to build a solid foundation. So he set his immediate sights on finding a good job, with the dreams of a big house and a car kept safely in his heart for the future.
```

- **A)** Larry had been a lifelong fan of the mystery writer, Arthur K. Bennett. The intrigue and suspense in Bennett's novels have kept him awake for countless nights. Although Larry looked forward to meeting his favorite author at the annual 'Mystery Writers Meet,' he had yet to receive an invite. The event was an exclusive gathering of esteemed authors and their ardent fans, and invitations were notoriously hard to come by. 

He had tried for years, writing heartfelt letters to the organizers explaining his love for Bennett's work. Each year, he eagerly awaited a positive response, but it never came. Larry was beginning to lose hope when one day a golden envelope arrived in his mailbox. His heart pounded in his chest as he recognized the official seal of the 'Mystery Writers Meet' stamped on it.

Barely believing his eyes, Larry ripped open the envelope and there it was – a personalized invitation for him to attend the event. The anticipation bubbled in his chest as he realized he would finally have the chance to meet the man whose stories had captured his imagination for so many years.  ·  TF-IDF 0,017 · lemma örtüşmesi 0,105
- **B)** Being accepted into the prestigious Hawthorne Institute is not an easy task. It requires a tremendous amount of focus and discipline to clear the entrance exam, a test designed to measure not only the intelligence but the perseverance and determination of the applicants. Not everyone can pass it; every year, out of hundreds of candidates, only a handful of the brightest and most determined scholars make it through.

Take the case of Amelia Jenkins, a determined and passionate student who had her eyes set on the Institute since her early childhood. Day in and day out, she would immerse herself in her studies, foregoing social events and other recreational activities. She understood that casual leisure was a luxury she couldn't afford at the moment. 

Yet, even with such intense determination and unwavering focus, Amelia found herself struggling with some of the complex problems in the entrance exam. She realized that merely studying hard would not guarantee her success; she needed to study smart as well. Adopting new strategies and methods, she started approaching the problems from a different perspective. Eventually, with her relentless effort, she managed to clear the exam, proving that while the task was indeed challenging, it was not impossible. It merely required an extraordinary amount of focus, discipline, and a smart approach to problem-solving.  ·  TF-IDF 0,032 · lemma örtüşmesi 0,111
- **C)** Every couple has heard the old saying that goes something like "Enjoy the honeymoon period of your marriage as much as you can before it passes." For newlyweds Mark and Emily, this piece of wisdom was repeated by their loved ones so frequently that it almost felt like a challenge.

Just after their wedding, they found themselves caught in a euphoric whirlwind of laughter, affection, and endless happiness. Each day was filled with breakfasts in bed, hand-holding during sunset strolls, and sweet whispers of undying love. They basked in the absolute joy of their new union, never missing an opportunity to express their affection for each other.

However, the phrase "before it passes" lingered in the back of their minds. It left them with a subtle yet unnerving sense of dread, hinting at a doomsday that would mark the end of their blissful togetherness. They questioned, if such contentment were to end, what would their relationship become? They feared the potential of falling into a mundane routine, devoid of the passion that presently fueled their romance.

Determined to not let this ominous prophecy cast a shadow over their marital bliss, they decided to cherish each moment instead of fearing its end. They would make the most of their honeymoon period, allowing its sweetness to seep into the foundation of their marriage. This way, they believed, they could preserve the honeymoon essence, letting it flow beyond just a phase and into their lifelong journey together.  ·  TF-IDF 0,018 · lemma örtüşmesi 0,050
- **D)** She had been working tirelessly on a high-profile project for her company. Every day for weeks, she would wake up before sunrise and go to sleep way past midnight. Her mind constantly buzzed with deadlines, strategies, and implementations. While she loved her work, the intensity of this project started to take a toll on her mental and physical well-being.

Her face became gaunt, dark circles took permanent residency under her eyes, and her once jovem spirit started to feel weary. She could see her performance declining, mistakes slipping in her work that she would have never made before. The realization hit her hard; she was severely exhausted.

Something had to change. Thus, she decided to take a break and prioritize her health. She requested a month off work, packed her favorite books and clothes, and flew to a tropical island for a well-deserved vacation to rejuvenate herself.  ·  TF-IDF 0,009 · lemma örtüşmesi 0,047

- Ana veri (original, birincil çalıştırma): {'GPT-5.2': 'B', 'Opus-4.5': 'C', 'Llama-4S': 'D', 'R1': 'D', 'Gemini-2.5P': 'C', 'Grok-4.7': 'B'}
- Ana veri (original, bütün çalıştırmalar): {'B': 6, 'C': 4, 'D': 2} · Lab B00: {'B': 2, 'C': 1, 'D': 2} · Lab X01: {'B': 4, 'D': 2}
- LLM kodlayıcı: yes — B (pass exam to be admitted) is an equally or more explicit prerequisite structure than A.
- Çeken çeldirici (kodlayıcı): —
- İnsan kararı: boş (henüz doldurulmadı)
