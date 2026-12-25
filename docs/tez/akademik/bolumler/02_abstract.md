# Abstract

2 paragraf, 280 kelime. Kaynak: `Tez_Akademik.docx`

## 1. ChatGPT istemi

```text
You are an experienced editor of academic English. Below is the Abstract of a Turkish master's thesis.
I will write the final version in my own words; I want language suggestions with reasons.

For each paragraph, quote its [id] and give:
1. Language problems (ambiguity, long sentences, repetition, awkward phrasing).
2. A clearer suggestion.
3. A warning wherever the suggestion might change the meaning.

Rules:
- Keep every number, confidence interval and method name (relational abstraction) unchanged.
- Do not add information, interpretation or references.
- Do not change the strength of any claim: "no statistically significant improvement" must not become "no effect".
- Use British spelling, past tense for methods and results, and an impersonal style.

For this section:
- It must stay a single paragraph that fits on one page.
- It must match the Turkish Özet in content; do not add or drop findings.
```

## 2. Mevcut metin

### ABSTRACT

**[ABSTRACT-P1]** Selecting a proverb that fits a story, inferring the moral of a fable and recognising analogies across narratives require abstract comprehension, that is, interpreting relationships between events. The aim of this study was to conduct a comparative analysis of natural language processing (NLP) methods designed to improve the accuracy of large language models (LLMs) on these tasks by adding information to prompts. Six models generated 12,600 responses to 400 questions from BIG-bench, ARN, MORABLES and AnaloBench. In the initial evaluation, adding named entity tags and information derived from word vectors did not consistently improve accuracy. Twenty rule-based methods were subsequently evaluated and grouped into general-purpose, connective-based and targeted narrative methods. Across 4,828 calls, each method was compared with the baseline prompt on matched question–model pairs. Identical prompts were repeated to measure response variability. Accuracy differences relative to baseline ranged from −13.8 to −5.0 percentage points for general-purpose methods tested on two pilot models, from −2.3 to +1.9 for connective-based methods and from −1.9 to +2.3 for targeted methods. None of the 32 comparisons showed a statistically significant improvement after Holm correction. In a preregistered evaluation, relational abstraction was tested on 152 new questions using three models. Of the 456 response pairs, 10 changed from incorrect to correct and 8 from correct to incorrect. The difference in accuracy was +0.4 percentage points (95% confidence interval, −1.5 to +2.4). When models answered incorrectly, they tended to select the same distractor. Lexical similarity did not account for this pattern. The findings provide insufficient evidence that adding information extracted by rule-based methods to prompts consistently improves accuracy on the tasks examined.

**[ABSTRACT-P2]** Keywords: Abstract narrative understanding, Large language models, Natural language processing, Preregistration, Prompt enrichment

## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

| Paragraf | Sayılar | Atıflar |
|---|---|---|
| ABSTRACT-P1 | 12,600, 400, 4,828, −13.8, −5.0, −2.3, +1.9, −1.9, +2.3, 32, 152, 456, 10, 8, +0.4, 95, −1.5, +2.4 | – |

## 4. Benim metnim

### ABSTRACT

**[ABSTRACT-P1]** Selecting a proverb that fits a story, inferring the moral of a fable and recognising analogies across narratives require abstract comprehension, that is, interpreting relationships between events. The aim of this study was to conduct a comparative analysis of natural language processing (NLP) methods designed to improve the accuracy of large language models (LLMs) on these tasks by adding information to prompts. Six models generated 12,600 responses to 400 questions from BIG-bench, ARN, MORABLES and AnaloBench. In the initial evaluation, adding named entity tags and information derived from word vectors did not consistently improve accuracy. Twenty rule-based methods were subsequently evaluated and grouped into general-purpose, connective-based and targeted narrative methods. Across 4,828 calls, each method was compared with the baseline prompt on matched question–model pairs. Identical prompts were repeated to measure response variability. Accuracy differences relative to baseline ranged from −13.8 to −5.0 percentage points for general-purpose methods tested on two pilot models, from −2.3 to +1.9 for connective-based methods and from −1.9 to +2.3 for targeted methods. None of the 32 comparisons showed a statistically significant improvement after Holm correction. In a preregistered evaluation, relational abstraction was tested on 152 new questions using three models. Of the 456 response pairs, 10 changed from incorrect to correct and 8 from correct to incorrect. The difference in accuracy was +0.4 percentage points (95% confidence interval, −1.5 to +2.4). When models answered incorrectly, they tended to select the same distractor. Lexical similarity did not account for this pattern. The findings provide insufficient evidence that adding information extracted by rule-based methods to prompts consistently improves accuracy on the tasks examined.


**[ABSTRACT-P2]** Keywords: Abstract narrative understanding, Large language models, Natural language processing, Preregistration, Prompt enrichment
