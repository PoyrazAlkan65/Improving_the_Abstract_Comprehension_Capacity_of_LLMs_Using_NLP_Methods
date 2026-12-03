# Faz 0 — Örnek zenginleştirilmiş prompt'lar

## D08 · bigbench_abstract_narrative · BB-001 (2 annotation)

```text
Abstract Narrative Understanding Test

Below is an abstract narrative. Read it carefully and choose the option from the five multiple-choice answers that best represents the underlying meaning of the narrative.

Narrative:
"""
A man died in a car accident on the beltway. It was a quick death that occurred on impact. After the police cleared the scene of the accident, they found the next of kin contacts in the man's wallet and promptly called them even though they dreaded the process.
"""

Which of the following interpretations best represents the meaning of this narrative?

A) Live for today for tomorrow never comes
B) Don't shoot the messenger
C) Dead men tell no tales
D) Bad news travels fast
E) Don't meet troubles half-way

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the narrative; they may contain errors):
[Narrative]
- TEMPORAL ("After"): Arg1: "they found the next of kin contacts in the man's wallet and promptly called them even though they dreaded the process" | Arg2: "the police cleared the scene of the accident"
- CONCESSION ("even though"): Arg1: "promptly called them" | Arg2: "they dreaded the process"

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A, B, C, D or E), in exactly this format:
Answer: <letter>
```

## D08 · arn · ARN-0014 (3 annotation)

```text
Analogical Reasoning on Narratives Test

Below is a query narrative followed by two candidate narratives. Exactly one of the candidates is analogous to the query narrative: it conveys the same underlying message or lesson, even though its surface details (characters, setting, events) may differ. Read all narratives carefully and choose the candidate that is analogous to the query narrative.

Query Narrative:
"""
Harry moved into an assisted living facility.  He met Anna, who also lived in the facility.  They fell madly in love and could be seen walking the halls with their walkers holding hands and loving each other's company. This was odd for all the staff and also for their relatives and children but they couldn't do anything about it since they were just old and they could do anything they wanted to.
"""

Which of the following candidate narratives is analogous to the query narrative?

A) Marie had been married five times. Each relationship had been better than the last, but ultimately, the relationships had all failed - not due to Marie. By the time she was 74, she had been divorced five times, had not a penny to her name and had given up on finding 'the one'. When the time came for her to move into a retirement home, she did so begrudgingly. That afternoon, when walking down a corridor, she bumped into a resident and fell instantly for him. Suddenly, everything that had led to that moment felt worth it.

B) In a small but lively Assisted Living Facility (ALF), a group of elderly residents sought togetherness and affection amidst their daily routines. Among them was Henry, a charming yet impulsive gentleman in his late 80s, who found himself entangled in a love affair with Anna, a free-spirited and vivacious resident. Despite the skeptical glances and whispers from their fellow residents and cohabitants, Henry and Anna would secretly redezvous in secluded corners of the ALF, cherishing stolen moments of happiness, although all people were having consensus that this is not reasonable.

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the query narrative; they may contain errors):
[Query Narrative]
- CONTRAST ("but"): Arg1: "This was odd for all the staff and also for their relatives and children" | Arg2: "they couldn't do anything about it since they were just old and they could do anything they wanted to"
- NEGATION: "n't" → do
- CAUSE ("since"): Arg1: "they couldn't do anything about it and they could do anything they wanted to" | Arg2: "they were just old"

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A or B), in exactly this format:
Answer: <letter>
```

## D08 · morables · MOR-0006 (2 annotation)

```text
Fable Moral Understanding Test

Below is a fable. Read it carefully and choose the option from the five multiple-choice answers that best represents the moral (underlying lesson) of the fable.

Fable:
"""
A farmer went to the stables to see to his beasts of burden; among them was his favorite Ass, that was always well fed and often carried his master. With the farmer came his Lapdog, who danced about and licked his hand and frisked about. The farmer gave the Lapdog some food, and sat down. The Lapdog jumped into his master's lap, and lay there while the farmer stroked his ears. The Ass, seeing this, broke loose from his halter and commenced prancing about in imitation of the Lapdog. The farmer could not hold his sides with laughter, so the Ass went up to him, and attempted to climb into his lap. The farmer's servants rushed up with sticks and pitchforks and drove the Ass back to the stables.
"""

Which of the following morals best represents the lesson of this fable?

A) Clumsy jesting is no joke.
B) Joyful spirits can inspire even the hardest workers.
C) A jealous reward for one might be aggressive destruction for another.
D) Jealousy can overshadow kindness.
E) An ounce of prevention is worth a pound of cure.

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the fable; they may contain errors):
[Fable]
- NEGATION: "not" → hold
- RESULT ("so"): Arg1: "The farmer could not hold his sides with laughter" | Arg2: "the Ass went up to him, and attempted to climb into his lap"

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A, B, C, D or E), in exactly this format:
Answer: <letter>
```

## D08 · analobench · ANB-0003 (3 annotation)

```text
Analogical Reasoning on Stories Test

Below is a query story followed by four candidate stories. Exactly one of the candidates is analogous to the query story: it conveys the same underlying message or lesson, even though its surface details (characters, setting, events) may differ. Read all stories carefully and choose the candidate that is analogous to the query story.

Query Story:
"""
Once a highly reputed multinational company decided to collaborate with a promising startup. The startup was headed by a charismatic man who went by the title of CEO. This CEO was a young, dynamic man, full of charm and intelligence, he promised to bring fresh and innovative ideas to the collaboration. His persuasive speeches and highly ambitious goals attracted everyone. All were fascinated by his remarkable persona. 

The deal was signed amidst great fanfare, with hopes of groundbreaking success. However, as months passed, the progress of the joint venture was not as expected. The so-called innovative ideas proved to be unworkable in practical terms. The charming so-called CEO's assurances turned out to be nothing more than empty words. The multinational company soon realized they had made the wrong choice, and that the flashy CEO's charm and charisma had blinded them to his real lack of substance.
"""

Which of the following candidate stories is analogous to the query story?

A) Seeing my old friend Mark after so long, I was ecstatic to hear that his child had reached a significant milestone. "Wow, your kid just graduated middle school!" I exclaimed, hardly believing how much time had passed since our own school days. 

Mark beamed with pride, his face radiating warmth as he nodded. "Yes, he did! Can't believe he's growing up so fast," he sighed, a hint of nostalgia evident in his voice. It made me realise the magnitude of his son's achievement. 

I could only imagine what a myriad of emotions Mark was going through. "You must be filled with pride and joy," I suggested, acknowledging the rewarding aspects of being a parent. He laughed a hearty laugh, the sound echoing down the corridor of the school where we had our reunion.

"I am," he confirmed, his gaze distant as if he was already imagining his son's future. Seeing the pride in his eyes, I could imagine how gratifying it must have felt to see his child walk down the aisle to collect his diploma. Graduating from middle school was indeed a major stepping stone to greater achievements.

But, along with pride, I could see a twinge of sadness as well. Perhaps, it was the inevitable sadness a parent feels watching their child grow up, step by step, ready to face the world on their own. Yet, there was joy too, a kind of joy that only a parent can understand. A joy that comes from seeing your child succeed and become their own person. 

In the face of such paternal love, I found myself feeling inexplicably happy for Mark and his son. This was a big moment for them and I was honored to witness it. Indeed, seeing the pride and joy in my friend's eyes was enough to make my day special.

B) Jacob sat down next to me at our favorite local café, an anxious look stretched across his face. He was contemplating a big decision - an opportunity to move across the country for a new job. I looked at him, sipping my coffee, and said, "You wouldn't have these options once you move across the country, so work hard while you are here."

He looked puzzled, not fully understanding what I meant. I explained further, "Think about it, Jacob. Here, you know the market, you have your network, and the comfort of your home. This familiarity provides you with more options and opportunities." 

Suddenly, his anxious look eased a bit. He knew the decision wouldn't be easy, but the wisdom behind the advice resonated with him. Jacob decided to dedicate himself to the opportunities at hand, vowing to work harder and seize every chance before making the big move. He understood then that once he moved, everything would change, and he needed to prepare for that inevitability.

C) Ever since she got her first smartphone, Emily had spent countless hours scrolling through endless social media feeds. There, she often found herself submerged in a world where everyone was seemingly living a life far more exciting than hers. Glimpses of friends traveling the world, acquaintances reveling in expensive parties and distant relatives flaunting their possessions filled her screen, creating a feeling of envy and inadequacy. 

However, one day, she stumbled upon an article with the title: "Don't trust everything on social media." Intrigued, Emily delved deeper. The article pointed out that many posts on social media are often enhanced, staged, or even completely fake. It pointed out the ubiquity of photo-editing apps and deceitful captions used by people to portray a better version of their lives. The realization hit Emily like a ton of bricks.

From that day forward, Emily took every glamorous post she saw with a grain of salt, knowing they could be far removed from reality. She no longer allowed herself to be bogged down by the apparent euphoria exhibited by others online, instead focusing on building her own contentment in the real world. It was a simple reminder, but one that brought her a great deal of peace: social media is a deceptive lens, and life behind the screen isn't always as perfect as it seems.

D) The presentation was such a mess, it was painfully obvious to everyone in the room. The presenters, two bright-eyed interns, had been tasked with delivering an overview of the company's annual financial reports. Unfortunately, their endeavor turned out to be a chaotic whirlwind of facts and figures, crammed into a brief 30-minute slot.

They dashed through slides, spewing numbers and data with reckless abandon. The pace was far too frenetic; audience members shot each other bewildered glances, completely lost. There was a wealth of information on display but without context, it was impossible to glean any real value from it.  

The interns seemed completely oblivious to the lack of clarity their presentation provided. The room grew increasingly tense as their speech went on. At last, when they concluded with a rushed thanks to the baffled audience, the sighs of relief were audible. A general consensus was reached - never again should so much information be attempted to be conveyed in such a short time.

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the query story; they may contain errors):
[Query Story]
- CONTRAST ("However"): Arg1: "The deal was signed amidst great fanfare, with hopes of groundbreaking success" | Arg2: "as months passed, the progress of the joint venture was not as expected"
- NEGATION: "not" → was
- NEGATION: "nothing" → be

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A, B, C or D), in exactly this format:
Answer: <letter>
```

## D07-rb · bigbench_abstract_narrative · BB-001 (6 annotation)

```text
Abstract Narrative Understanding Test

Below is an abstract narrative. Read it carefully and choose the option from the five multiple-choice answers that best represents the underlying meaning of the narrative.

Narrative:
"""
A man died in a car accident on the beltway. It was a quick death that occurred on impact. After the police cleared the scene of the accident, they found the next of kin contacts in the man's wallet and promptly called them even though they dreaded the process.
"""

Which of the following interpretations best represents the meaning of this narrative?

A) Live for today for tomorrow never comes
B) Don't shoot the messenger
C) Dead men tell no tales
D) Bad news travels fast
E) Don't meet troubles half-way

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the narrative; they may contain errors):
[Narrative]
- died: Theme="A man"
- occurred: Theme="that"
- cleared: Agent="the police" | Patient="the scene of the accident"
- found: Agent="they" | Patient="the next"
- called: Patient="them"
- dreaded: Agent="they" | Patient="the process"

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A, B, C, D or E), in exactly this format:
Answer: <letter>
```

## D07-rb · arn · ARN-0014 (10 annotation)

```text
Analogical Reasoning on Narratives Test

Below is a query narrative followed by two candidate narratives. Exactly one of the candidates is analogous to the query narrative: it conveys the same underlying message or lesson, even though its surface details (characters, setting, events) may differ. Read all narratives carefully and choose the candidate that is analogous to the query narrative.

Query Narrative:
"""
Harry moved into an assisted living facility.  He met Anna, who also lived in the facility.  They fell madly in love and could be seen walking the halls with their walkers holding hands and loving each other's company. This was odd for all the staff and also for their relatives and children but they couldn't do anything about it since they were just old and they could do anything they wanted to.
"""

Which of the following candidate narratives is analogous to the query narrative?

A) Marie had been married five times. Each relationship had been better than the last, but ultimately, the relationships had all failed - not due to Marie. By the time she was 74, she had been divorced five times, had not a penny to her name and had given up on finding 'the one'. When the time came for her to move into a retirement home, she did so begrudgingly. That afternoon, when walking down a corridor, she bumped into a resident and fell instantly for him. Suddenly, everything that had led to that moment felt worth it.

B) In a small but lively Assisted Living Facility (ALF), a group of elderly residents sought togetherness and affection amidst their daily routines. Among them was Henry, a charming yet impulsive gentleman in his late 80s, who found himself entangled in a love affair with Anna, a free-spirited and vivacious resident. Despite the skeptical glances and whispers from their fellow residents and cohabitants, Henry and Anna would secretly redezvous in secluded corners of the ALF, cherishing stolen moments of happiness, although all people were having consensus that this is not reasonable.

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the query narrative; they may contain errors):
[Query Narrative]
- moved: Agent="Harry"
- met: Agent="He" | Patient="Anna, who also lived in the facility"
- lived: Agent="who"
- fell: Theme="They"
- walking: Patient="the halls"
- holding: Agent="their walkers" | Patient="hands"
- loving: Patient="each other's company"
- do: Agent="they" | Patient="anything about it" | Negation="n't"
- do: Agent="they" | Patient="anything they wanted to"
- wanted: Agent="they"

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A or B), in exactly this format:
Answer: <letter>
```

## D07-rb · morables · MOR-0006 (14 annotation)

```text
Fable Moral Understanding Test

Below is a fable. Read it carefully and choose the option from the five multiple-choice answers that best represents the moral (underlying lesson) of the fable.

Fable:
"""
A farmer went to the stables to see to his beasts of burden; among them was his favorite Ass, that was always well fed and often carried his master. With the farmer came his Lapdog, who danced about and licked his hand and frisked about. The farmer gave the Lapdog some food, and sat down. The Lapdog jumped into his master's lap, and lay there while the farmer stroked his ears. The Ass, seeing this, broke loose from his halter and commenced prancing about in imitation of the Lapdog. The farmer could not hold his sides with laughter, so the Ass went up to him, and attempted to climb into his lap. The farmer's servants rushed up with sticks and pitchforks and drove the Ass back to the stables.
"""

Which of the following morals best represents the lesson of this fable?

A) Clumsy jesting is no joke.
B) Joyful spirits can inspire even the hardest workers.
C) A jealous reward for one might be aggressive destruction for another.
D) Jealousy can overshadow kindness.
E) An ounce of prevention is worth a pound of cure.

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the fable; they may contain errors):
[Fable]
- went: Theme="A farmer" | Purpose="to see to his beasts of burden"
- carried: Patient="his master"
- came: Theme="the farmer"
- danced: Agent="who"
- licked: Patient="his hand"
- gave: Agent="The farmer" | Theme="some food" | Recipient="the Lapdog"
- jumped: Agent="The Lapdog"
- stroked: Agent="the farmer" | Patient="his ears"
- seeing: Patient="this"
- broke: Agent="The Ass"
- hold: Agent="The farmer" | Patient="his sides" | Negation="not"
- went: Theme="the Ass"
- rushed: Agent="The farmer's servants"
- drove: Patient="the Ass"

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A, B, C, D or E), in exactly this format:
Answer: <letter>
```

## D07-rb · analobench · ANB-0003 (15 annotation)

```text
Analogical Reasoning on Stories Test

Below is a query story followed by four candidate stories. Exactly one of the candidates is analogous to the query story: it conveys the same underlying message or lesson, even though its surface details (characters, setting, events) may differ. Read all stories carefully and choose the candidate that is analogous to the query story.

Query Story:
"""
Once a highly reputed multinational company decided to collaborate with a promising startup. The startup was headed by a charismatic man who went by the title of CEO. This CEO was a young, dynamic man, full of charm and intelligence, he promised to bring fresh and innovative ideas to the collaboration. His persuasive speeches and highly ambitious goals attracted everyone. All were fascinated by his remarkable persona. 

The deal was signed amidst great fanfare, with hopes of groundbreaking success. However, as months passed, the progress of the joint venture was not as expected. The so-called innovative ideas proved to be unworkable in practical terms. The charming so-called CEO's assurances turned out to be nothing more than empty words. The multinational company soon realized they had made the wrong choice, and that the flashy CEO's charm and charisma had blinded them to his real lack of substance.
"""

Which of the following candidate stories is analogous to the query story?

A) Seeing my old friend Mark after so long, I was ecstatic to hear that his child had reached a significant milestone. "Wow, your kid just graduated middle school!" I exclaimed, hardly believing how much time had passed since our own school days. 

Mark beamed with pride, his face radiating warmth as he nodded. "Yes, he did! Can't believe he's growing up so fast," he sighed, a hint of nostalgia evident in his voice. It made me realise the magnitude of his son's achievement. 

I could only imagine what a myriad of emotions Mark was going through. "You must be filled with pride and joy," I suggested, acknowledging the rewarding aspects of being a parent. He laughed a hearty laugh, the sound echoing down the corridor of the school where we had our reunion.

"I am," he confirmed, his gaze distant as if he was already imagining his son's future. Seeing the pride in his eyes, I could imagine how gratifying it must have felt to see his child walk down the aisle to collect his diploma. Graduating from middle school was indeed a major stepping stone to greater achievements.

But, along with pride, I could see a twinge of sadness as well. Perhaps, it was the inevitable sadness a parent feels watching their child grow up, step by step, ready to face the world on their own. Yet, there was joy too, a kind of joy that only a parent can understand. A joy that comes from seeing your child succeed and become their own person. 

In the face of such paternal love, I found myself feeling inexplicably happy for Mark and his son. This was a big moment for them and I was honored to witness it. Indeed, seeing the pride and joy in my friend's eyes was enough to make my day special.

B) Jacob sat down next to me at our favorite local café, an anxious look stretched across his face. He was contemplating a big decision - an opportunity to move across the country for a new job. I looked at him, sipping my coffee, and said, "You wouldn't have these options once you move across the country, so work hard while you are here."

He looked puzzled, not fully understanding what I meant. I explained further, "Think about it, Jacob. Here, you know the market, you have your network, and the comfort of your home. This familiarity provides you with more options and opportunities." 

Suddenly, his anxious look eased a bit. He knew the decision wouldn't be easy, but the wisdom behind the advice resonated with him. Jacob decided to dedicate himself to the opportunities at hand, vowing to work harder and seize every chance before making the big move. He understood then that once he moved, everything would change, and he needed to prepare for that inevitability.

C) Ever since she got her first smartphone, Emily had spent countless hours scrolling through endless social media feeds. There, she often found herself submerged in a world where everyone was seemingly living a life far more exciting than hers. Glimpses of friends traveling the world, acquaintances reveling in expensive parties and distant relatives flaunting their possessions filled her screen, creating a feeling of envy and inadequacy. 

However, one day, she stumbled upon an article with the title: "Don't trust everything on social media." Intrigued, Emily delved deeper. The article pointed out that many posts on social media are often enhanced, staged, or even completely fake. It pointed out the ubiquity of photo-editing apps and deceitful captions used by people to portray a better version of their lives. The realization hit Emily like a ton of bricks.

From that day forward, Emily took every glamorous post she saw with a grain of salt, knowing they could be far removed from reality. She no longer allowed herself to be bogged down by the apparent euphoria exhibited by others online, instead focusing on building her own contentment in the real world. It was a simple reminder, but one that brought her a great deal of peace: social media is a deceptive lens, and life behind the screen isn't always as perfect as it seems.

D) The presentation was such a mess, it was painfully obvious to everyone in the room. The presenters, two bright-eyed interns, had been tasked with delivering an overview of the company's annual financial reports. Unfortunately, their endeavor turned out to be a chaotic whirlwind of facts and figures, crammed into a brief 30-minute slot.

They dashed through slides, spewing numbers and data with reckless abandon. The pace was far too frenetic; audience members shot each other bewildered glances, completely lost. There was a wealth of information on display but without context, it was impossible to glean any real value from it.  

The interns seemed completely oblivious to the lack of clarity their presentation provided. The room grew increasingly tense as their speech went on. At last, when they concluded with a rushed thanks to the baffled audience, the sighs of relief were audible. A general consensus was reached - never again should so much information be attempted to be conveyed in such a short time.

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the query story; they may contain errors):
[Query Story]
- decided: Agent="a highly reputed multinational company" | Time="Once"
- headed: Agent="a charismatic man" | Patient="The startup"
- went: Theme="who"
- promised: Agent="he"
- bring: Patient="fresh and innovative ideas"
- attracted: Agent="His persuasive speeches and highly ambitious goals" | Patient="everyone"
- fascinated: Agent="his remarkable persona" | Patient="All"
- signed: Patient="The deal"
- groundbreaking: Patient="success"
- passed: Theme="months"
- proved: Theme="The so-called innovative ideas"
- turned: Theme="The charming so-called CEO's assurances"
- realized: Agent="The multinational company" | Time="soon"
- made: Agent="they" | Patient="the wrong choice"
- blinded: Agent="the flashy CEO's charm and charisma" | Patient="them"

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A, B, C or D), in exactly this format:
Answer: <letter>
```

## D06 · bigbench_abstract_narrative · BB-001 (7 annotation)

```text
Abstract Narrative Understanding Test

Below is an abstract narrative. Read it carefully and choose the option from the five multiple-choice answers that best represents the underlying meaning of the narrative.

Narrative:
"""
A man died in a car accident on the beltway. It was a quick death that occurred on impact. After the police cleared the scene of the accident, they found the next of kin contacts in the man's wallet and promptly called them even though they dreaded the process.
"""

Which of the following interpretations best represents the meaning of this narrative?

A) Live for today for tomorrow never comes
B) Don't shoot the messenger
C) Dead men tell no tales
D) Bad news travels fast
E) Don't meet troubles half-way

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the narrative; they may contain errors):
[Narrative]
- predicate="died": subject="A man"
- predicate="was": subject="It" | complement="a quick death that occurred on impact"
- predicate="occurred": subject="that" [clausal modifier of "death"]
- predicate="cleared": subject="the police" | object="the scene of the accident" [adverbial clause of "found"]
- predicate="found": subject="they" | object="the next"
- predicate="called": object="them"
- predicate="dreaded": subject="they" | object="the process" [adverbial clause of "called"]

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A, B, C, D or E), in exactly this format:
Answer: <letter>
```

## D06 · arn · ARN-0014 (13 annotation)

```text
Analogical Reasoning on Narratives Test

Below is a query narrative followed by two candidate narratives. Exactly one of the candidates is analogous to the query narrative: it conveys the same underlying message or lesson, even though its surface details (characters, setting, events) may differ. Read all narratives carefully and choose the candidate that is analogous to the query narrative.

Query Narrative:
"""
Harry moved into an assisted living facility.  He met Anna, who also lived in the facility.  They fell madly in love and could be seen walking the halls with their walkers holding hands and loving each other's company. This was odd for all the staff and also for their relatives and children but they couldn't do anything about it since they were just old and they could do anything they wanted to.
"""

Which of the following candidate narratives is analogous to the query narrative?

A) Marie had been married five times. Each relationship had been better than the last, but ultimately, the relationships had all failed - not due to Marie. By the time she was 74, she had been divorced five times, had not a penny to her name and had given up on finding 'the one'. When the time came for her to move into a retirement home, she did so begrudgingly. That afternoon, when walking down a corridor, she bumped into a resident and fell instantly for him. Suddenly, everything that had led to that moment felt worth it.

B) In a small but lively Assisted Living Facility (ALF), a group of elderly residents sought togetherness and affection amidst their daily routines. Among them was Henry, a charming yet impulsive gentleman in his late 80s, who found himself entangled in a love affair with Anna, a free-spirited and vivacious resident. Despite the skeptical glances and whispers from their fellow residents and cohabitants, Henry and Anna would secretly redezvous in secluded corners of the ALF, cherishing stolen moments of happiness, although all people were having consensus that this is not reasonable.

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the query narrative; they may contain errors):
[Query Narrative]
- predicate="moved": subject="Harry"
- predicate="met": subject="He" | object="Anna, who also lived in the facility"
- predicate="lived": subject="who" [clausal modifier of "Anna"]
- predicate="fell": subject="They"
- predicate="seen": complement="walking the halls with their walkers holding hands…"
- predicate="walking": object="the halls"
- predicate="holding": subject="their walkers" | object="hands"
- predicate="loving": object="each other's company"
- predicate="was": subject="This" | complement="odd"
- predicate="do": subject="they" | object="anything about it" | negation="n't"
- predicate="were": subject="they" | complement="just old" [adverbial clause of "do"]
- predicate="do": subject="they" | object="anything they wanted to"
- predicate="wanted": subject="they" | complement="to" [clausal modifier of "anything"]

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A or B), in exactly this format:
Answer: <letter>
```

## D06 · morables · MOR-0006 (18 annotation)

```text
Fable Moral Understanding Test

Below is a fable. Read it carefully and choose the option from the five multiple-choice answers that best represents the moral (underlying lesson) of the fable.

Fable:
"""
A farmer went to the stables to see to his beasts of burden; among them was his favorite Ass, that was always well fed and often carried his master. With the farmer came his Lapdog, who danced about and licked his hand and frisked about. The farmer gave the Lapdog some food, and sat down. The Lapdog jumped into his master's lap, and lay there while the farmer stroked his ears. The Ass, seeing this, broke loose from his halter and commenced prancing about in imitation of the Lapdog. The farmer could not hold his sides with laughter, so the Ass went up to him, and attempted to climb into his lap. The farmer's servants rushed up with sticks and pitchforks and drove the Ass back to the stables.
"""

Which of the following morals best represents the lesson of this fable?

A) Clumsy jesting is no joke.
B) Joyful spirits can inspire even the hardest workers.
C) A jealous reward for one might be aggressive destruction for another.
D) Jealousy can overshadow kindness.
E) An ounce of prevention is worth a pound of cure.

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the fable; they may contain errors):
[Fable]
- predicate="went": subject="A farmer"
- predicate="was": complement="A farmer went to the stables to see…"
- predicate="was": subject="that" | complement="well fed and often carried his master" [clausal modifier of "Ass"]
- predicate="carried": object="his master"
- predicate="came": subject="the farmer"
- predicate="danced": subject="who" [clausal modifier of "Lapdog"]
- predicate="licked": object="his hand"
- predicate="gave": subject="The farmer" | object="the Lapdog" | object2="some food"
- predicate="jumped": subject="The Lapdog"
- predicate="stroked": subject="the farmer" | object="his ears" [adverbial clause of "lay"]
- predicate="seeing": object="this" [adverbial clause of "broke"]
- predicate="broke": subject="The Ass"
- predicate="commenced": complement="prancing about in imitation of the Lapdog"
- predicate="hold": subject="The farmer" | object="his sides" | negation="not"
- predicate="went": subject="the Ass" | complement="The farmer could not hold his sides with…"
- predicate="attempted": complement="to climb into his lap"
- predicate="rushed": subject="The farmer's servants"
- predicate="drove": object="the Ass"

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A, B, C, D or E), in exactly this format:
Answer: <letter>
```

## D06 · analobench · ANB-0003 (19 annotation)

```text
Analogical Reasoning on Stories Test

Below is a query story followed by four candidate stories. Exactly one of the candidates is analogous to the query story: it conveys the same underlying message or lesson, even though its surface details (characters, setting, events) may differ. Read all stories carefully and choose the candidate that is analogous to the query story.

Query Story:
"""
Once a highly reputed multinational company decided to collaborate with a promising startup. The startup was headed by a charismatic man who went by the title of CEO. This CEO was a young, dynamic man, full of charm and intelligence, he promised to bring fresh and innovative ideas to the collaboration. His persuasive speeches and highly ambitious goals attracted everyone. All were fascinated by his remarkable persona. 

The deal was signed amidst great fanfare, with hopes of groundbreaking success. However, as months passed, the progress of the joint venture was not as expected. The so-called innovative ideas proved to be unworkable in practical terms. The charming so-called CEO's assurances turned out to be nothing more than empty words. The multinational company soon realized they had made the wrong choice, and that the flashy CEO's charm and charisma had blinded them to his real lack of substance.
"""

Which of the following candidate stories is analogous to the query story?

A) Seeing my old friend Mark after so long, I was ecstatic to hear that his child had reached a significant milestone. "Wow, your kid just graduated middle school!" I exclaimed, hardly believing how much time had passed since our own school days. 

Mark beamed with pride, his face radiating warmth as he nodded. "Yes, he did! Can't believe he's growing up so fast," he sighed, a hint of nostalgia evident in his voice. It made me realise the magnitude of his son's achievement. 

I could only imagine what a myriad of emotions Mark was going through. "You must be filled with pride and joy," I suggested, acknowledging the rewarding aspects of being a parent. He laughed a hearty laugh, the sound echoing down the corridor of the school where we had our reunion.

"I am," he confirmed, his gaze distant as if he was already imagining his son's future. Seeing the pride in his eyes, I could imagine how gratifying it must have felt to see his child walk down the aisle to collect his diploma. Graduating from middle school was indeed a major stepping stone to greater achievements.

But, along with pride, I could see a twinge of sadness as well. Perhaps, it was the inevitable sadness a parent feels watching their child grow up, step by step, ready to face the world on their own. Yet, there was joy too, a kind of joy that only a parent can understand. A joy that comes from seeing your child succeed and become their own person. 

In the face of such paternal love, I found myself feeling inexplicably happy for Mark and his son. This was a big moment for them and I was honored to witness it. Indeed, seeing the pride and joy in my friend's eyes was enough to make my day special.

B) Jacob sat down next to me at our favorite local café, an anxious look stretched across his face. He was contemplating a big decision - an opportunity to move across the country for a new job. I looked at him, sipping my coffee, and said, "You wouldn't have these options once you move across the country, so work hard while you are here."

He looked puzzled, not fully understanding what I meant. I explained further, "Think about it, Jacob. Here, you know the market, you have your network, and the comfort of your home. This familiarity provides you with more options and opportunities." 

Suddenly, his anxious look eased a bit. He knew the decision wouldn't be easy, but the wisdom behind the advice resonated with him. Jacob decided to dedicate himself to the opportunities at hand, vowing to work harder and seize every chance before making the big move. He understood then that once he moved, everything would change, and he needed to prepare for that inevitability.

C) Ever since she got her first smartphone, Emily had spent countless hours scrolling through endless social media feeds. There, she often found herself submerged in a world where everyone was seemingly living a life far more exciting than hers. Glimpses of friends traveling the world, acquaintances reveling in expensive parties and distant relatives flaunting their possessions filled her screen, creating a feeling of envy and inadequacy. 

However, one day, she stumbled upon an article with the title: "Don't trust everything on social media." Intrigued, Emily delved deeper. The article pointed out that many posts on social media are often enhanced, staged, or even completely fake. It pointed out the ubiquity of photo-editing apps and deceitful captions used by people to portray a better version of their lives. The realization hit Emily like a ton of bricks.

From that day forward, Emily took every glamorous post she saw with a grain of salt, knowing they could be far removed from reality. She no longer allowed herself to be bogged down by the apparent euphoria exhibited by others online, instead focusing on building her own contentment in the real world. It was a simple reminder, but one that brought her a great deal of peace: social media is a deceptive lens, and life behind the screen isn't always as perfect as it seems.

D) The presentation was such a mess, it was painfully obvious to everyone in the room. The presenters, two bright-eyed interns, had been tasked with delivering an overview of the company's annual financial reports. Unfortunately, their endeavor turned out to be a chaotic whirlwind of facts and figures, crammed into a brief 30-minute slot.

They dashed through slides, spewing numbers and data with reckless abandon. The pace was far too frenetic; audience members shot each other bewildered glances, completely lost. There was a wealth of information on display but without context, it was impossible to glean any real value from it.  

The interns seemed completely oblivious to the lack of clarity their presentation provided. The room grew increasingly tense as their speech went on. At last, when they concluded with a rushed thanks to the baffled audience, the sighs of relief were audible. A general consensus was reached - never again should so much information be attempted to be conveyed in such a short time.

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the query story; they may contain errors):
[Query Story]
- predicate="decided": subject="a highly reputed multinational company" | complement="to collaborate with a promising startup"
- predicate="headed": subject="The startup"
- predicate="went": subject="who" [clausal modifier of "man"]
- predicate="was": subject="This CEO" | complement="a young, dynamic man"
- predicate="promised": subject="he" | complement="This CEO was a young, dynamic man…"
- predicate="bring": object="fresh and innovative ideas"
- predicate="attracted": subject="His persuasive speeches and highly ambitious goals" | object="everyone"
- predicate="fascinated": subject="All"
- predicate="signed": subject="The deal"
- predicate="groundbreaking": object="success"
- predicate="passed": subject="months" [adverbial clause of "was"]
- predicate="was": subject="the progress of the joint venture" | negation="not"
- predicate="proved": subject="The so-called innovative ideas" | complement="to be unworkable in practical terms"
- predicate="be": complement="unworkable"
- predicate="turned": subject="The charming so-called CEO's assurances" | complement="to be nothing more than empty words"
- predicate="be": complement="nothing more than empty words"
- predicate="realized": subject="The multinational company" | complement="they had made the wrong choice, and…"
- predicate="made": subject="they" | object="the wrong choice"
- predicate="blinded": subject="the flashy CEO's charm and charisma" | object="them"

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A, B, C or D), in exactly this format:
Answer: <letter>
```

## D04 · bigbench_abstract_narrative · BB-001 (12 annotation)

```text
Abstract Narrative Understanding Test

Below is an abstract narrative. Read it carefully and choose the option from the five multiple-choice answers that best represents the underlying meaning of the narrative.

Narrative:
"""
A man died in a car accident on the beltway. It was a quick death that occurred on impact. After the police cleared the scene of the accident, they found the next of kin contacts in the man's wallet and promptly called them even though they dreaded the process.
"""

Which of the following interpretations best represents the meaning of this narrative?

A) Live for today for tomorrow never comes
B) Don't shoot the messenger
C) Dead men tell no tales
D) Bad news travels fast
E) Don't meet troubles half-way

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the narrative; they may contain errors):
[Narrative]
- man → adult
- died → change state
- car → motor vehicle
- accident → mishap
- beltway → highway
- impact → contact
- police → law enforcement agency
- scene → area
- contacts → interaction
- wallet → case
- called → label
- process → activity

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A, B, C, D or E), in exactly this format:
Answer: <letter>
```

## D04 · arn · ARN-0014 (14 annotation)

```text
Analogical Reasoning on Narratives Test

Below is a query narrative followed by two candidate narratives. Exactly one of the candidates is analogous to the query narrative: it conveys the same underlying message or lesson, even though its surface details (characters, setting, events) may differ. Read all narratives carefully and choose the candidate that is analogous to the query narrative.

Query Narrative:
"""
Harry moved into an assisted living facility.  He met Anna, who also lived in the facility.  They fell madly in love and could be seen walking the halls with their walkers holding hands and loving each other's company. This was odd for all the staff and also for their relatives and children but they couldn't do anything about it since they were just old and they could do anything they wanted to.
"""

Which of the following candidate narratives is analogous to the query narrative?

A) Marie had been married five times. Each relationship had been better than the last, but ultimately, the relationships had all failed - not due to Marie. By the time she was 74, she had been divorced five times, had not a penny to her name and had given up on finding 'the one'. When the time came for her to move into a retirement home, she did so begrudgingly. That afternoon, when walking down a corridor, she bumped into a resident and fell instantly for him. Suddenly, everything that had led to that moment felt worth it.

B) In a small but lively Assisted Living Facility (ALF), a group of elderly residents sought togetherness and affection amidst their daily routines. Among them was Henry, a charming yet impulsive gentleman in his late 80s, who found himself entangled in a love affair with Anna, a free-spirited and vivacious resident. Despite the skeptical glances and whispers from their fellow residents and cohabitants, Henry and Anna would secretly redezvous in secluded corners of the ALF, cherishing stolen moments of happiness, although all people were having consensus that this is not reasonable.

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the query narrative; they may contain errors):
[Query Narrative]
- assisted → support
- living → experience
- facility → artifact
- fell → travel
- love → emotion
- seen → perceive
- walking → travel
- halls → corridor
- walkers → four-minute man
- hands → extremity
- company → institution
- staff → force
- relatives → person
- children → juvenile

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A or B), in exactly this format:
Answer: <letter>
```

## D04 · morables · MOR-0006 (28 annotation)

```text
Fable Moral Understanding Test

Below is a fable. Read it carefully and choose the option from the five multiple-choice answers that best represents the moral (underlying lesson) of the fable.

Fable:
"""
A farmer went to the stables to see to his beasts of burden; among them was his favorite Ass, that was always well fed and often carried his master. With the farmer came his Lapdog, who danced about and licked his hand and frisked about. The farmer gave the Lapdog some food, and sat down. The Lapdog jumped into his master's lap, and lay there while the farmer stroked his ears. The Ass, seeing this, broke loose from his halter and commenced prancing about in imitation of the Lapdog. The farmer could not hold his sides with laughter, so the Ass went up to him, and attempted to climb into his lap. The farmer's servants rushed up with sticks and pitchforks and drove the Ass back to the stables.
"""

Which of the following morals best represents the lesson of this fable?

A) Clumsy jesting is no joke.
B) Joyful spirits can inspire even the hardest workers.
C) A jealous reward for one might be aggressive destruction for another.
D) Jealousy can overshadow kindness.
E) An ounce of prevention is worth a pound of cure.

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the fable; they may contain errors):
[Fable]
- farmer → creator
- stables → farm building
- beasts → organism
- burden → concern
- carried → move
- master → artist
- danced → move
- licked → beat
- hand → extremity
- frisked → play
- food → substance
- jumped → move
- lap → thigh
- stroked → touch
- ears → sense organ
- seeing → perceive
- broke → end
- halter → headgear
- prancing → walk
- imitation → doctrine
- sides → region
- laughter → utterance
- climb → rise
- servants → worker
- rushed → travel
- sticks → implement
- pitchforks → hand tool
- drove → operate

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A, B, C, D or E), in exactly this format:
Answer: <letter>
```

## D04 · analobench · ANB-0003 (38 annotation)

```text
Analogical Reasoning on Stories Test

Below is a query story followed by four candidate stories. Exactly one of the candidates is analogous to the query story: it conveys the same underlying message or lesson, even though its surface details (characters, setting, events) may differ. Read all stories carefully and choose the candidate that is analogous to the query story.

Query Story:
"""
Once a highly reputed multinational company decided to collaborate with a promising startup. The startup was headed by a charismatic man who went by the title of CEO. This CEO was a young, dynamic man, full of charm and intelligence, he promised to bring fresh and innovative ideas to the collaboration. His persuasive speeches and highly ambitious goals attracted everyone. All were fascinated by his remarkable persona. 

The deal was signed amidst great fanfare, with hopes of groundbreaking success. However, as months passed, the progress of the joint venture was not as expected. The so-called innovative ideas proved to be unworkable in practical terms. The charming so-called CEO's assurances turned out to be nothing more than empty words. The multinational company soon realized they had made the wrong choice, and that the flashy CEO's charm and charisma had blinded them to his real lack of substance.
"""

Which of the following candidate stories is analogous to the query story?

A) Seeing my old friend Mark after so long, I was ecstatic to hear that his child had reached a significant milestone. "Wow, your kid just graduated middle school!" I exclaimed, hardly believing how much time had passed since our own school days. 

Mark beamed with pride, his face radiating warmth as he nodded. "Yes, he did! Can't believe he's growing up so fast," he sighed, a hint of nostalgia evident in his voice. It made me realise the magnitude of his son's achievement. 

I could only imagine what a myriad of emotions Mark was going through. "You must be filled with pride and joy," I suggested, acknowledging the rewarding aspects of being a parent. He laughed a hearty laugh, the sound echoing down the corridor of the school where we had our reunion.

"I am," he confirmed, his gaze distant as if he was already imagining his son's future. Seeing the pride in his eyes, I could imagine how gratifying it must have felt to see his child walk down the aisle to collect his diploma. Graduating from middle school was indeed a major stepping stone to greater achievements.

But, along with pride, I could see a twinge of sadness as well. Perhaps, it was the inevitable sadness a parent feels watching their child grow up, step by step, ready to face the world on their own. Yet, there was joy too, a kind of joy that only a parent can understand. A joy that comes from seeing your child succeed and become their own person. 

In the face of such paternal love, I found myself feeling inexplicably happy for Mark and his son. This was a big moment for them and I was honored to witness it. Indeed, seeing the pride and joy in my friend's eyes was enough to make my day special.

B) Jacob sat down next to me at our favorite local café, an anxious look stretched across his face. He was contemplating a big decision - an opportunity to move across the country for a new job. I looked at him, sipping my coffee, and said, "You wouldn't have these options once you move across the country, so work hard while you are here."

He looked puzzled, not fully understanding what I meant. I explained further, "Think about it, Jacob. Here, you know the market, you have your network, and the comfort of your home. This familiarity provides you with more options and opportunities." 

Suddenly, his anxious look eased a bit. He knew the decision wouldn't be easy, but the wisdom behind the advice resonated with him. Jacob decided to dedicate himself to the opportunities at hand, vowing to work harder and seize every chance before making the big move. He understood then that once he moved, everything would change, and he needed to prepare for that inevitability.

C) Ever since she got her first smartphone, Emily had spent countless hours scrolling through endless social media feeds. There, she often found herself submerged in a world where everyone was seemingly living a life far more exciting than hers. Glimpses of friends traveling the world, acquaintances reveling in expensive parties and distant relatives flaunting their possessions filled her screen, creating a feeling of envy and inadequacy. 

However, one day, she stumbled upon an article with the title: "Don't trust everything on social media." Intrigued, Emily delved deeper. The article pointed out that many posts on social media are often enhanced, staged, or even completely fake. It pointed out the ubiquity of photo-editing apps and deceitful captions used by people to portray a better version of their lives. The realization hit Emily like a ton of bricks.

From that day forward, Emily took every glamorous post she saw with a grain of salt, knowing they could be far removed from reality. She no longer allowed herself to be bogged down by the apparent euphoria exhibited by others online, instead focusing on building her own contentment in the real world. It was a simple reminder, but one that brought her a great deal of peace: social media is a deceptive lens, and life behind the screen isn't always as perfect as it seems.

D) The presentation was such a mess, it was painfully obvious to everyone in the room. The presenters, two bright-eyed interns, had been tasked with delivering an overview of the company's annual financial reports. Unfortunately, their endeavor turned out to be a chaotic whirlwind of facts and figures, crammed into a brief 30-minute slot.

They dashed through slides, spewing numbers and data with reckless abandon. The pace was far too frenetic; audience members shot each other bewildered glances, completely lost. There was a wealth of information on display but without context, it was impossible to glean any real value from it.  

The interns seemed completely oblivious to the lack of clarity their presentation provided. The room grew increasingly tense as their speech went on. At last, when they concluded with a rushed thanks to the baffled audience, the sighs of relief were audible. A general consensus was reached - never again should so much information be attempted to be conveyed in such a short time.

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the query story; they may contain errors):
[Query Story]
- reputed → think
- company → institution
- collaborate → work
- startup → beginning
- headed → proceed
- man → adult
- title → heading
- CEO → corporate executive
- charm → attractiveness
- intelligence → ability
- promised → declare
- bring → transport
- ideas → content
- collaboration → cooperation
- speeches → speech act
- goals → content
- attracted → pull
- fascinated → matter to
- persona → portrayal
- deal → transaction
- signed → write
- fanfare → display
- hopes → anticipation
- success → happening
- months → time period
- passed → travel
- progress → development
- venture → undertaking
- expected → evaluate
- called → label
- terms → word
- assurances → certainty
- turned → move
- words → language unit
- realized → know
- choice → decision making
- charisma → attractiveness
- lack → need

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A, B, C or D), in exactly this format:
Answer: <letter>
```

## D05 · bigbench_abstract_narrative · BB-001 (6 annotation)

```text
Abstract Narrative Understanding Test

Below is an abstract narrative. Read it carefully and choose the option from the five multiple-choice answers that best represents the underlying meaning of the narrative.

Narrative:
"""
A man died in a car accident on the beltway. It was a quick death that occurred on impact. After the police cleared the scene of the accident, they found the next of kin contacts in the man's wallet and promptly called them even though they dreaded the process.
"""

Which of the following interpretations best represents the meaning of this narrative?

A) Live for today for tomorrow never comes
B) Don't shoot the messenger
C) Dead men tell no tales
D) Bad news travels fast
E) Don't meet troubles half-way

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the narrative; they may contain errors):
[Narrative]
- beltway → highway
- police → law enforcement agency
- cleared → pass
- scene → area
- wallet → case
- called → order

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A, B, C, D or E), in exactly this format:
Answer: <letter>
```

## D05 · arn · ARN-0014 (2 annotation)

```text
Analogical Reasoning on Narratives Test

Below is a query narrative followed by two candidate narratives. Exactly one of the candidates is analogous to the query narrative: it conveys the same underlying message or lesson, even though its surface details (characters, setting, events) may differ. Read all narratives carefully and choose the candidate that is analogous to the query narrative.

Query Narrative:
"""
Harry moved into an assisted living facility.  He met Anna, who also lived in the facility.  They fell madly in love and could be seen walking the halls with their walkers holding hands and loving each other's company. This was odd for all the staff and also for their relatives and children but they couldn't do anything about it since they were just old and they could do anything they wanted to.
"""

Which of the following candidate narratives is analogous to the query narrative?

A) Marie had been married five times. Each relationship had been better than the last, but ultimately, the relationships had all failed - not due to Marie. By the time she was 74, she had been divorced five times, had not a penny to her name and had given up on finding 'the one'. When the time came for her to move into a retirement home, she did so begrudgingly. That afternoon, when walking down a corridor, she bumped into a resident and fell instantly for him. Suddenly, everything that had led to that moment felt worth it.

B) In a small but lively Assisted Living Facility (ALF), a group of elderly residents sought togetherness and affection amidst their daily routines. Among them was Henry, a charming yet impulsive gentleman in his late 80s, who found himself entangled in a love affair with Anna, a free-spirited and vivacious resident. Despite the skeptical glances and whispers from their fellow residents and cohabitants, Henry and Anna would secretly redezvous in secluded corners of the ALF, cherishing stolen moments of happiness, although all people were having consensus that this is not reasonable.

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the query narrative; they may contain errors):
[Query Narrative]
- walking → travel
- hands → collection

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A or B), in exactly this format:
Answer: <letter>
```

## D05 · morables · MOR-0006 (7 annotation)

```text
Fable Moral Understanding Test

Below is a fable. Read it carefully and choose the option from the five multiple-choice answers that best represents the moral (underlying lesson) of the fable.

Fable:
"""
A farmer went to the stables to see to his beasts of burden; among them was his favorite Ass, that was always well fed and often carried his master. With the farmer came his Lapdog, who danced about and licked his hand and frisked about. The farmer gave the Lapdog some food, and sat down. The Lapdog jumped into his master's lap, and lay there while the farmer stroked his ears. The Ass, seeing this, broke loose from his halter and commenced prancing about in imitation of the Lapdog. The farmer could not hold his sides with laughter, so the Ass went up to him, and attempted to climb into his lap. The farmer's servants rushed up with sticks and pitchforks and drove the Ass back to the stables.
"""

Which of the following morals best represents the lesson of this fable?

A) Clumsy jesting is no joke.
B) Joyful spirits can inspire even the hardest workers.
C) A jealous reward for one might be aggressive destruction for another.
D) Jealousy can overshadow kindness.
E) An ounce of prevention is worth a pound of cure.

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the fable; they may contain errors):
[Fable]
- stables → farm building
- carried → nourish
- licked → stroke
- gave → provide
- food → substance
- hold → refer
- pitchforks → hand tool

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A, B, C, D or E), in exactly this format:
Answer: <letter>
```

## D05 · analobench · ANB-0003 (6 annotation)

```text
Analogical Reasoning on Stories Test

Below is a query story followed by four candidate stories. Exactly one of the candidates is analogous to the query story: it conveys the same underlying message or lesson, even though its surface details (characters, setting, events) may differ. Read all stories carefully and choose the candidate that is analogous to the query story.

Query Story:
"""
Once a highly reputed multinational company decided to collaborate with a promising startup. The startup was headed by a charismatic man who went by the title of CEO. This CEO was a young, dynamic man, full of charm and intelligence, he promised to bring fresh and innovative ideas to the collaboration. His persuasive speeches and highly ambitious goals attracted everyone. All were fascinated by his remarkable persona. 

The deal was signed amidst great fanfare, with hopes of groundbreaking success. However, as months passed, the progress of the joint venture was not as expected. The so-called innovative ideas proved to be unworkable in practical terms. The charming so-called CEO's assurances turned out to be nothing more than empty words. The multinational company soon realized they had made the wrong choice, and that the flashy CEO's charm and charisma had blinded them to his real lack of substance.
"""

Which of the following candidate stories is analogous to the query story?

A) Seeing my old friend Mark after so long, I was ecstatic to hear that his child had reached a significant milestone. "Wow, your kid just graduated middle school!" I exclaimed, hardly believing how much time had passed since our own school days. 

Mark beamed with pride, his face radiating warmth as he nodded. "Yes, he did! Can't believe he's growing up so fast," he sighed, a hint of nostalgia evident in his voice. It made me realise the magnitude of his son's achievement. 

I could only imagine what a myriad of emotions Mark was going through. "You must be filled with pride and joy," I suggested, acknowledging the rewarding aspects of being a parent. He laughed a hearty laugh, the sound echoing down the corridor of the school where we had our reunion.

"I am," he confirmed, his gaze distant as if he was already imagining his son's future. Seeing the pride in his eyes, I could imagine how gratifying it must have felt to see his child walk down the aisle to collect his diploma. Graduating from middle school was indeed a major stepping stone to greater achievements.

But, along with pride, I could see a twinge of sadness as well. Perhaps, it was the inevitable sadness a parent feels watching their child grow up, step by step, ready to face the world on their own. Yet, there was joy too, a kind of joy that only a parent can understand. A joy that comes from seeing your child succeed and become their own person. 

In the face of such paternal love, I found myself feeling inexplicably happy for Mark and his son. This was a big moment for them and I was honored to witness it. Indeed, seeing the pride and joy in my friend's eyes was enough to make my day special.

B) Jacob sat down next to me at our favorite local café, an anxious look stretched across his face. He was contemplating a big decision - an opportunity to move across the country for a new job. I looked at him, sipping my coffee, and said, "You wouldn't have these options once you move across the country, so work hard while you are here."

He looked puzzled, not fully understanding what I meant. I explained further, "Think about it, Jacob. Here, you know the market, you have your network, and the comfort of your home. This familiarity provides you with more options and opportunities." 

Suddenly, his anxious look eased a bit. He knew the decision wouldn't be easy, but the wisdom behind the advice resonated with him. Jacob decided to dedicate himself to the opportunities at hand, vowing to work harder and seize every chance before making the big move. He understood then that once he moved, everything would change, and he needed to prepare for that inevitability.

C) Ever since she got her first smartphone, Emily had spent countless hours scrolling through endless social media feeds. There, she often found herself submerged in a world where everyone was seemingly living a life far more exciting than hers. Glimpses of friends traveling the world, acquaintances reveling in expensive parties and distant relatives flaunting their possessions filled her screen, creating a feeling of envy and inadequacy. 

However, one day, she stumbled upon an article with the title: "Don't trust everything on social media." Intrigued, Emily delved deeper. The article pointed out that many posts on social media are often enhanced, staged, or even completely fake. It pointed out the ubiquity of photo-editing apps and deceitful captions used by people to portray a better version of their lives. The realization hit Emily like a ton of bricks.

From that day forward, Emily took every glamorous post she saw with a grain of salt, knowing they could be far removed from reality. She no longer allowed herself to be bogged down by the apparent euphoria exhibited by others online, instead focusing on building her own contentment in the real world. It was a simple reminder, but one that brought her a great deal of peace: social media is a deceptive lens, and life behind the screen isn't always as perfect as it seems.

D) The presentation was such a mess, it was painfully obvious to everyone in the room. The presenters, two bright-eyed interns, had been tasked with delivering an overview of the company's annual financial reports. Unfortunately, their endeavor turned out to be a chaotic whirlwind of facts and figures, crammed into a brief 30-minute slot.

They dashed through slides, spewing numbers and data with reckless abandon. The pace was far too frenetic; audience members shot each other bewildered glances, completely lost. There was a wealth of information on display but without context, it was impossible to glean any real value from it.  

The interns seemed completely oblivious to the lack of clarity their presentation provided. The room grew increasingly tense as their speech went on. At last, when they concluded with a rushed thanks to the baffled audience, the sighs of relief were audible. A general consensus was reached - never again should so much information be attempted to be conveyed in such a short time.

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the query story; they may contain errors):
[Query Story]
- reputed → think
- title → writing
- CEO → corporate executive
- turned → appeal
- charisma → attractiveness
- lack → need

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A, B, C or D), in exactly this format:
Answer: <letter>
```

## D09 · bigbench_abstract_narrative · BB-001 (7 annotation)

```text
Abstract Narrative Understanding Test

Below is an abstract narrative. Read it carefully and choose the option from the five multiple-choice answers that best represents the underlying meaning of the narrative.

Narrative:
"""
A man died in a car accident on the beltway. It was a quick death that occurred on impact. After the police cleared the scene of the accident, they found the next of kin contacts in the man's wallet and promptly called them even though they dreaded the process.
"""

Which of the following interpretations best represents the meaning of this narrative?

A) Live for today for tomorrow never comes
B) Don't shoot the messenger
C) Dead men tell no tales
D) Bad news travels fast
E) Don't meet troubles half-way

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the narrative; they may contain errors):
[Narrative]
Events (who did what to whom):
- died: Theme="A man"
- cleared: Agent="the police" | Patient="the scene of the accident"
- found: Agent="they" | Patient="the next"
- called: Patient="them"
- dreaded: Agent="they" | Patient="the process"
Relations between events:
- TEMPORAL ("After"): Arg1: "they found the next of kin contacts in the man's wallet and promptly called…" | Arg2: "the police cleared the scene of the accident"
- CONCESSION ("even though"): Arg1: "promptly called them" | Arg2: "they dreaded the process"

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A, B, C, D or E), in exactly this format:
Answer: <letter>
```

## D09 · arn · ARN-0014 (8 annotation)

```text
Analogical Reasoning on Narratives Test

Below is a query narrative followed by two candidate narratives. Exactly one of the candidates is analogous to the query narrative: it conveys the same underlying message or lesson, even though its surface details (characters, setting, events) may differ. Read all narratives carefully and choose the candidate that is analogous to the query narrative.

Query Narrative:
"""
Harry moved into an assisted living facility.  He met Anna, who also lived in the facility.  They fell madly in love and could be seen walking the halls with their walkers holding hands and loving each other's company. This was odd for all the staff and also for their relatives and children but they couldn't do anything about it since they were just old and they could do anything they wanted to.
"""

Which of the following candidate narratives is analogous to the query narrative?

A) Marie had been married five times. Each relationship had been better than the last, but ultimately, the relationships had all failed - not due to Marie. By the time she was 74, she had been divorced five times, had not a penny to her name and had given up on finding 'the one'. When the time came for her to move into a retirement home, she did so begrudgingly. That afternoon, when walking down a corridor, she bumped into a resident and fell instantly for him. Suddenly, everything that had led to that moment felt worth it.

B) In a small but lively Assisted Living Facility (ALF), a group of elderly residents sought togetherness and affection amidst their daily routines. Among them was Henry, a charming yet impulsive gentleman in his late 80s, who found himself entangled in a love affair with Anna, a free-spirited and vivacious resident. Despite the skeptical glances and whispers from their fellow residents and cohabitants, Henry and Anna would secretly redezvous in secluded corners of the ALF, cherishing stolen moments of happiness, although all people were having consensus that this is not reasonable.

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the query narrative; they may contain errors):
[Query Narrative]
Events (who did what to whom):
- moved: Agent="Harry"
- met: Agent="He" | Patient="Anna"
- holding: Agent="their walkers" | Patient="hands"
- do: Agent="they" | Patient="anything about it" | Negation="n't"
- do: Agent="they" | Patient="anything they wanted to"
- wanted: Agent="they"
Relations between events:
- CONTRAST ("but"): Arg1: "This was odd for all the staff and also for their relatives and children" | Arg2: "they couldn't do anything about it since they were just old and they could…"
- CAUSE ("since"): Arg1: "they couldn't do anything about it and they could do anything they wanted to" | Arg2: "they were just old"

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A or B), in exactly this format:
Answer: <letter>
```

## D09 · morables · MOR-0006 (9 annotation)

```text
Fable Moral Understanding Test

Below is a fable. Read it carefully and choose the option from the five multiple-choice answers that best represents the moral (underlying lesson) of the fable.

Fable:
"""
A farmer went to the stables to see to his beasts of burden; among them was his favorite Ass, that was always well fed and often carried his master. With the farmer came his Lapdog, who danced about and licked his hand and frisked about. The farmer gave the Lapdog some food, and sat down. The Lapdog jumped into his master's lap, and lay there while the farmer stroked his ears. The Ass, seeing this, broke loose from his halter and commenced prancing about in imitation of the Lapdog. The farmer could not hold his sides with laughter, so the Ass went up to him, and attempted to climb into his lap. The farmer's servants rushed up with sticks and pitchforks and drove the Ass back to the stables.
"""

Which of the following morals best represents the lesson of this fable?

A) Clumsy jesting is no joke.
B) Joyful spirits can inspire even the hardest workers.
C) A jealous reward for one might be aggressive destruction for another.
D) Jealousy can overshadow kindness.
E) An ounce of prevention is worth a pound of cure.

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the fable; they may contain errors):
[Fable]
Events (who did what to whom):
- went: Theme="A farmer" | Purpose="to see to his beasts of…"
- came: Theme="the farmer"
- gave: Agent="The farmer" | Theme="some food" | Recipient="the Lapdog"
- jumped: Agent="The Lapdog"
- broke: Agent="The Ass"
- hold: Agent="The farmer" | Patient="his sides" | Negation="not"
- went: Theme="the Ass"
- rushed: Agent="The farmer's servants"
Relations between events:
- RESULT ("so"): Arg1: "The farmer could not hold his sides with laughter" | Arg2: "the Ass went up to him, and attempted to climb into his lap"

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A, B, C, D or E), in exactly this format:
Answer: <letter>
```

## D09 · analobench · ANB-0003 (11 annotation)

```text
Analogical Reasoning on Stories Test

Below is a query story followed by four candidate stories. Exactly one of the candidates is analogous to the query story: it conveys the same underlying message or lesson, even though its surface details (characters, setting, events) may differ. Read all stories carefully and choose the candidate that is analogous to the query story.

Query Story:
"""
Once a highly reputed multinational company decided to collaborate with a promising startup. The startup was headed by a charismatic man who went by the title of CEO. This CEO was a young, dynamic man, full of charm and intelligence, he promised to bring fresh and innovative ideas to the collaboration. His persuasive speeches and highly ambitious goals attracted everyone. All were fascinated by his remarkable persona. 

The deal was signed amidst great fanfare, with hopes of groundbreaking success. However, as months passed, the progress of the joint venture was not as expected. The so-called innovative ideas proved to be unworkable in practical terms. The charming so-called CEO's assurances turned out to be nothing more than empty words. The multinational company soon realized they had made the wrong choice, and that the flashy CEO's charm and charisma had blinded them to his real lack of substance.
"""

Which of the following candidate stories is analogous to the query story?

A) Seeing my old friend Mark after so long, I was ecstatic to hear that his child had reached a significant milestone. "Wow, your kid just graduated middle school!" I exclaimed, hardly believing how much time had passed since our own school days. 

Mark beamed with pride, his face radiating warmth as he nodded. "Yes, he did! Can't believe he's growing up so fast," he sighed, a hint of nostalgia evident in his voice. It made me realise the magnitude of his son's achievement. 

I could only imagine what a myriad of emotions Mark was going through. "You must be filled with pride and joy," I suggested, acknowledging the rewarding aspects of being a parent. He laughed a hearty laugh, the sound echoing down the corridor of the school where we had our reunion.

"I am," he confirmed, his gaze distant as if he was already imagining his son's future. Seeing the pride in his eyes, I could imagine how gratifying it must have felt to see his child walk down the aisle to collect his diploma. Graduating from middle school was indeed a major stepping stone to greater achievements.

But, along with pride, I could see a twinge of sadness as well. Perhaps, it was the inevitable sadness a parent feels watching their child grow up, step by step, ready to face the world on their own. Yet, there was joy too, a kind of joy that only a parent can understand. A joy that comes from seeing your child succeed and become their own person. 

In the face of such paternal love, I found myself feeling inexplicably happy for Mark and his son. This was a big moment for them and I was honored to witness it. Indeed, seeing the pride and joy in my friend's eyes was enough to make my day special.

B) Jacob sat down next to me at our favorite local café, an anxious look stretched across his face. He was contemplating a big decision - an opportunity to move across the country for a new job. I looked at him, sipping my coffee, and said, "You wouldn't have these options once you move across the country, so work hard while you are here."

He looked puzzled, not fully understanding what I meant. I explained further, "Think about it, Jacob. Here, you know the market, you have your network, and the comfort of your home. This familiarity provides you with more options and opportunities." 

Suddenly, his anxious look eased a bit. He knew the decision wouldn't be easy, but the wisdom behind the advice resonated with him. Jacob decided to dedicate himself to the opportunities at hand, vowing to work harder and seize every chance before making the big move. He understood then that once he moved, everything would change, and he needed to prepare for that inevitability.

C) Ever since she got her first smartphone, Emily had spent countless hours scrolling through endless social media feeds. There, she often found herself submerged in a world where everyone was seemingly living a life far more exciting than hers. Glimpses of friends traveling the world, acquaintances reveling in expensive parties and distant relatives flaunting their possessions filled her screen, creating a feeling of envy and inadequacy. 

However, one day, she stumbled upon an article with the title: "Don't trust everything on social media." Intrigued, Emily delved deeper. The article pointed out that many posts on social media are often enhanced, staged, or even completely fake. It pointed out the ubiquity of photo-editing apps and deceitful captions used by people to portray a better version of their lives. The realization hit Emily like a ton of bricks.

From that day forward, Emily took every glamorous post she saw with a grain of salt, knowing they could be far removed from reality. She no longer allowed herself to be bogged down by the apparent euphoria exhibited by others online, instead focusing on building her own contentment in the real world. It was a simple reminder, but one that brought her a great deal of peace: social media is a deceptive lens, and life behind the screen isn't always as perfect as it seems.

D) The presentation was such a mess, it was painfully obvious to everyone in the room. The presenters, two bright-eyed interns, had been tasked with delivering an overview of the company's annual financial reports. Unfortunately, their endeavor turned out to be a chaotic whirlwind of facts and figures, crammed into a brief 30-minute slot.

They dashed through slides, spewing numbers and data with reckless abandon. The pace was far too frenetic; audience members shot each other bewildered glances, completely lost. There was a wealth of information on display but without context, it was impossible to glean any real value from it.  

The interns seemed completely oblivious to the lack of clarity their presentation provided. The room grew increasingly tense as their speech went on. At last, when they concluded with a rushed thanks to the baffled audience, the sighs of relief were audible. A general consensus was reached - never again should so much information be attempted to be conveyed in such a short time.

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the query story; they may contain errors):
[Query Story]
Events (who did what to whom):
- decided: Agent="a highly reputed multinational company" | Time="Once"
- headed: Agent="a charismatic man" | Patient="The startup"
- attracted: Agent="His persuasive speeches" | Patient="everyone"
- fascinated: Agent="his remarkable persona" | Patient="All"
- signed: Patient="The deal"
- groundbreaking: Patient="success"
- passed: Theme="months"
- realized: Agent="The multinational company" | Time="soon"
Relations between events:
- CONTRAST ("However"): Arg1: "The deal was signed amidst great fanfare, with hopes of groundbreaking success" | Arg2: "as months passed, the progress of the joint venture was not as expected"
Negations:
- "not" → was
- "nothing" → be

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A, B, C or D), in exactly this format:
Answer: <letter>
```

## D10 · bigbench_abstract_narrative · BB-001 (8 annotation)

```text
Abstract Narrative Understanding Test

Below is an abstract narrative. Read it carefully and choose the option from the five multiple-choice answers that best represents the underlying meaning of the narrative.

Narrative:
"""
A man died in a car accident on the beltway. It was a quick death that occurred on impact. After the police cleared the scene of the accident, they found the next of kin contacts in the man's wallet and promptly called them even though they dreaded the process.
"""

Which of the following interpretations best represents the meaning of this narrative?

A) Live for today for tomorrow never comes
B) Don't shoot the messenger
C) Dead men tell no tales
D) Bad news travels fast
E) Don't meet troubles half-way

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the narrative; they may contain errors):
[Narrative]
Events (who did what to whom):
- died: Theme="A man"
- occurred: Theme="that"
- cleared: Agent="the police" | Patient="the scene of the accident"
- found: Agent="they" | Patient="the next"
- called: Patient="them"
- dreaded: Agent="they" | Patient="the process"
Relations between events:
- TEMPORAL ("After"): Arg1: "they found the next of kin contacts in the man's wallet and promptly called them even though they dreaded the process" | Arg2: "the police cleared the scene of the accident"
- CONCESSION ("even though"): Arg1: "promptly called them" | Arg2: "they dreaded the process"

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A, B, C, D or E), in exactly this format:
Answer: <letter>
```

## D10 · arn · ARN-0014 (13 annotation)

```text
Analogical Reasoning on Narratives Test

Below is a query narrative followed by two candidate narratives. Exactly one of the candidates is analogous to the query narrative: it conveys the same underlying message or lesson, even though its surface details (characters, setting, events) may differ. Read all narratives carefully and choose the candidate that is analogous to the query narrative.

Query Narrative:
"""
Harry moved into an assisted living facility.  He met Anna, who also lived in the facility.  They fell madly in love and could be seen walking the halls with their walkers holding hands and loving each other's company. This was odd for all the staff and also for their relatives and children but they couldn't do anything about it since they were just old and they could do anything they wanted to.
"""

Which of the following candidate narratives is analogous to the query narrative?

A) Marie had been married five times. Each relationship had been better than the last, but ultimately, the relationships had all failed - not due to Marie. By the time she was 74, she had been divorced five times, had not a penny to her name and had given up on finding 'the one'. When the time came for her to move into a retirement home, she did so begrudgingly. That afternoon, when walking down a corridor, she bumped into a resident and fell instantly for him. Suddenly, everything that had led to that moment felt worth it.

B) In a small but lively Assisted Living Facility (ALF), a group of elderly residents sought togetherness and affection amidst their daily routines. Among them was Henry, a charming yet impulsive gentleman in his late 80s, who found himself entangled in a love affair with Anna, a free-spirited and vivacious resident. Despite the skeptical glances and whispers from their fellow residents and cohabitants, Henry and Anna would secretly redezvous in secluded corners of the ALF, cherishing stolen moments of happiness, although all people were having consensus that this is not reasonable.

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the query narrative; they may contain errors):
[Query Narrative]
Events (who did what to whom):
- moved: Agent="Harry"
- met: Agent="He" | Patient="Anna, who also lived in the facility"
- lived: Agent="who"
- fell: Theme="They"
- walking: Patient="the halls"
- holding: Agent="their walkers" | Patient="hands"
- loving: Patient="each other's company"
- do: Agent="they" | Patient="anything about it" | Negation="n't"
- do: Agent="they" | Patient="anything they wanted to"
- wanted: Agent="they"
Relations between events:
- CONTRAST ("but"): Arg1: "This was odd for all the staff and also for their relatives and children" | Arg2: "they couldn't do anything about it since they were just old and they could do anything they wanted to"
- CAUSE ("since"): Arg1: "they couldn't do anything about it and they could do anything they wanted to" | Arg2: "they were just old"
Negations:
- "n't" → do

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A or B), in exactly this format:
Answer: <letter>
```

## D10 · morables · MOR-0006 (16 annotation)

```text
Fable Moral Understanding Test

Below is a fable. Read it carefully and choose the option from the five multiple-choice answers that best represents the moral (underlying lesson) of the fable.

Fable:
"""
A farmer went to the stables to see to his beasts of burden; among them was his favorite Ass, that was always well fed and often carried his master. With the farmer came his Lapdog, who danced about and licked his hand and frisked about. The farmer gave the Lapdog some food, and sat down. The Lapdog jumped into his master's lap, and lay there while the farmer stroked his ears. The Ass, seeing this, broke loose from his halter and commenced prancing about in imitation of the Lapdog. The farmer could not hold his sides with laughter, so the Ass went up to him, and attempted to climb into his lap. The farmer's servants rushed up with sticks and pitchforks and drove the Ass back to the stables.
"""

Which of the following morals best represents the lesson of this fable?

A) Clumsy jesting is no joke.
B) Joyful spirits can inspire even the hardest workers.
C) A jealous reward for one might be aggressive destruction for another.
D) Jealousy can overshadow kindness.
E) An ounce of prevention is worth a pound of cure.

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the fable; they may contain errors):
[Fable]
Events (who did what to whom):
- went: Theme="A farmer" | Purpose="to see to his beasts of burden"
- carried: Patient="his master"
- came: Theme="the farmer"
- danced: Agent="who"
- licked: Patient="his hand"
- gave: Agent="The farmer" | Theme="some food" | Recipient="the Lapdog"
- jumped: Agent="The Lapdog"
- stroked: Agent="the farmer" | Patient="his ears"
- seeing: Patient="this"
- broke: Agent="The Ass"
- hold: Agent="The farmer" | Patient="his sides" | Negation="not"
- went: Theme="the Ass"
- rushed: Agent="The farmer's servants"
- drove: Patient="the Ass"
Relations between events:
- RESULT ("so"): Arg1: "The farmer could not hold his sides with laughter" | Arg2: "the Ass went up to him, and attempted to climb into his lap"
Negations:
- "not" → hold

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A, B, C, D or E), in exactly this format:
Answer: <letter>
```

## D10 · analobench · ANB-0003 (18 annotation)

```text
Analogical Reasoning on Stories Test

Below is a query story followed by four candidate stories. Exactly one of the candidates is analogous to the query story: it conveys the same underlying message or lesson, even though its surface details (characters, setting, events) may differ. Read all stories carefully and choose the candidate that is analogous to the query story.

Query Story:
"""
Once a highly reputed multinational company decided to collaborate with a promising startup. The startup was headed by a charismatic man who went by the title of CEO. This CEO was a young, dynamic man, full of charm and intelligence, he promised to bring fresh and innovative ideas to the collaboration. His persuasive speeches and highly ambitious goals attracted everyone. All were fascinated by his remarkable persona. 

The deal was signed amidst great fanfare, with hopes of groundbreaking success. However, as months passed, the progress of the joint venture was not as expected. The so-called innovative ideas proved to be unworkable in practical terms. The charming so-called CEO's assurances turned out to be nothing more than empty words. The multinational company soon realized they had made the wrong choice, and that the flashy CEO's charm and charisma had blinded them to his real lack of substance.
"""

Which of the following candidate stories is analogous to the query story?

A) Seeing my old friend Mark after so long, I was ecstatic to hear that his child had reached a significant milestone. "Wow, your kid just graduated middle school!" I exclaimed, hardly believing how much time had passed since our own school days. 

Mark beamed with pride, his face radiating warmth as he nodded. "Yes, he did! Can't believe he's growing up so fast," he sighed, a hint of nostalgia evident in his voice. It made me realise the magnitude of his son's achievement. 

I could only imagine what a myriad of emotions Mark was going through. "You must be filled with pride and joy," I suggested, acknowledging the rewarding aspects of being a parent. He laughed a hearty laugh, the sound echoing down the corridor of the school where we had our reunion.

"I am," he confirmed, his gaze distant as if he was already imagining his son's future. Seeing the pride in his eyes, I could imagine how gratifying it must have felt to see his child walk down the aisle to collect his diploma. Graduating from middle school was indeed a major stepping stone to greater achievements.

But, along with pride, I could see a twinge of sadness as well. Perhaps, it was the inevitable sadness a parent feels watching their child grow up, step by step, ready to face the world on their own. Yet, there was joy too, a kind of joy that only a parent can understand. A joy that comes from seeing your child succeed and become their own person. 

In the face of such paternal love, I found myself feeling inexplicably happy for Mark and his son. This was a big moment for them and I was honored to witness it. Indeed, seeing the pride and joy in my friend's eyes was enough to make my day special.

B) Jacob sat down next to me at our favorite local café, an anxious look stretched across his face. He was contemplating a big decision - an opportunity to move across the country for a new job. I looked at him, sipping my coffee, and said, "You wouldn't have these options once you move across the country, so work hard while you are here."

He looked puzzled, not fully understanding what I meant. I explained further, "Think about it, Jacob. Here, you know the market, you have your network, and the comfort of your home. This familiarity provides you with more options and opportunities." 

Suddenly, his anxious look eased a bit. He knew the decision wouldn't be easy, but the wisdom behind the advice resonated with him. Jacob decided to dedicate himself to the opportunities at hand, vowing to work harder and seize every chance before making the big move. He understood then that once he moved, everything would change, and he needed to prepare for that inevitability.

C) Ever since she got her first smartphone, Emily had spent countless hours scrolling through endless social media feeds. There, she often found herself submerged in a world where everyone was seemingly living a life far more exciting than hers. Glimpses of friends traveling the world, acquaintances reveling in expensive parties and distant relatives flaunting their possessions filled her screen, creating a feeling of envy and inadequacy. 

However, one day, she stumbled upon an article with the title: "Don't trust everything on social media." Intrigued, Emily delved deeper. The article pointed out that many posts on social media are often enhanced, staged, or even completely fake. It pointed out the ubiquity of photo-editing apps and deceitful captions used by people to portray a better version of their lives. The realization hit Emily like a ton of bricks.

From that day forward, Emily took every glamorous post she saw with a grain of salt, knowing they could be far removed from reality. She no longer allowed herself to be bogged down by the apparent euphoria exhibited by others online, instead focusing on building her own contentment in the real world. It was a simple reminder, but one that brought her a great deal of peace: social media is a deceptive lens, and life behind the screen isn't always as perfect as it seems.

D) The presentation was such a mess, it was painfully obvious to everyone in the room. The presenters, two bright-eyed interns, had been tasked with delivering an overview of the company's annual financial reports. Unfortunately, their endeavor turned out to be a chaotic whirlwind of facts and figures, crammed into a brief 30-minute slot.

They dashed through slides, spewing numbers and data with reckless abandon. The pace was far too frenetic; audience members shot each other bewildered glances, completely lost. There was a wealth of information on display but without context, it was impossible to glean any real value from it.  

The interns seemed completely oblivious to the lack of clarity their presentation provided. The room grew increasingly tense as their speech went on. At last, when they concluded with a rushed thanks to the baffled audience, the sighs of relief were audible. A general consensus was reached - never again should so much information be attempted to be conveyed in such a short time.

Before answering, consider the events described, who does what to whom, and how the events relate to each other (for example cause, result, contrast, purpose or time).

Additional linguistic annotations (automatically extracted by NLP tools from the query story; they may contain errors):
[Query Story]
Events (who did what to whom):
- decided: Agent="a highly reputed multinational company" | Time="Once"
- headed: Agent="a charismatic man" | Patient="The startup"
- went: Theme="who"
- promised: Agent="he"
- bring: Patient="fresh and innovative ideas"
- attracted: Agent="His persuasive speeches and highly ambitious goals" | Patient="everyone"
- fascinated: Agent="his remarkable persona" | Patient="All"
- signed: Patient="The deal"
- groundbreaking: Patient="success"
- passed: Theme="months"
- proved: Theme="The so-called innovative ideas"
- turned: Theme="The charming so-called CEO's assurances"
- realized: Agent="The multinational company" | Time="soon"
- made: Agent="they" | Patient="the wrong choice"
- blinded: Agent="the flashy CEO's charm and charisma" | Patient="them"
Relations between events:
- CONTRAST ("However"): Arg1: "The deal was signed amidst great fanfare, with hopes of groundbreaking success" | Arg2: "as months passed, the progress of the joint venture was not as expected"
Negations:
- "not" → was
- "nothing" → be

Select the best answer using the original text. Treat the annotations as supplementary information.

Respond with only the letter of the correct option (A, B, C or D), in exactly this format:
Answer: <letter>
```
