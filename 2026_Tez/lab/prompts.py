"""
Prompt şablonu V2 (TEMPLATE_VERSION).

Her benchmark kendi görev talimatını korur (mevcut evaluate_*.py şablonlarından,
emoji/markdown süsleri ve gerekçe isteği çıkarılmış). Tüm koşullar aynı iskeleti kullanır:

  B00  : görev + metin + seçenekler + cevap formatı
  C01  : B00 + GUIDANCE                                       (instruction-only kontrol)
  Dxx  : B00 + GUIDANCE + annotation bölümü + ANNOTATION_NOTE (NLP koşulu)
  CDPE : B00 + yöntemin kendi bölümü ([DISCOURSE RELATION ANALYSIS] … [END …]) — 'SECTION' koşulu;
         rehber cümle ve genel annotation başlığı yok, bölüm boşsa prompt B00 ile birebir aynıdır
  D17–D26 (Faz G): 'STRUCT' koşulu = B00 + "Additional linguistic structure" bölümü (rehber/yönlendirme cümlesi
         YOK, annotation notu YOK); bölüm boşsa (fallback) prompt B00 ile birebir aynıdır.
         D17 'replace': B00 şablonu, anlatı metni yerine anonimleştirilmiş metin (orijinal veri katmanında korunur).

Böylece  Dxx − C01  = NLP annotation etkisi,  C01 − B00 = rehber cümle etkisi.
Orijinal soru/seçenek metni hiçbir koşulda değiştirilmez.
Cevap formatı tüm koşullarda aynıdır: yalnızca 'Answer: <harf>'.
"""
from .common import letters_for, sha256

TEMPLATE_VERSION = "v2.0"
TARGETS = ("question_only", "choices_only", "question_and_choices")

TASKS = {
    "bigbench_abstract_narrative": {
        "title": "Abstract Narrative Understanding Test",
        "intro": ("Below is an abstract narrative. Read it carefully and choose the option from the five "
                  "multiple-choice answers that best represents the underlying meaning of the narrative."),
        "text_label": "Narrative",
        "question": "Which of the following interpretations best represents the meaning of this narrative?",
        "sep": "\n",
    },
    "arn": {
        "title": "Analogical Reasoning on Narratives Test",
        "intro": ("Below is a query narrative followed by two candidate narratives. Exactly one of the candidates "
                  "is analogous to the query narrative: it conveys the same underlying message or lesson, even "
                  "though its surface details (characters, setting, events) may differ. Read all narratives "
                  "carefully and choose the candidate that is analogous to the query narrative."),
        "text_label": "Query Narrative",
        "question": "Which of the following candidate narratives is analogous to the query narrative?",
        "sep": "\n\n",
    },
    "morables": {
        "title": "Fable Moral Understanding Test",
        "intro": ("Below is a fable. Read it carefully and choose the option from the five multiple-choice "
                  "answers that best represents the moral (underlying lesson) of the fable."),
        "text_label": "Fable",
        "question": "Which of the following morals best represents the lesson of this fable?",
        "sep": "\n",
    },
    "analobench": {
        "title": "Analogical Reasoning on Stories Test",
        "intro": ("Below is a query story followed by four candidate stories. Exactly one of the candidates is "
                  "analogous to the query story: it conveys the same underlying message or lesson, even though "
                  "its surface details (characters, setting, events) may differ. Read all stories carefully and "
                  "choose the candidate that is analogous to the query story."),
        "text_label": "Query Story",
        "question": "Which of the following candidate stories is analogous to the query story?",
        "sep": "\n\n",
    },
}

GUIDANCE = ("Before answering, consider the events described, who does what to whom, and how the events "
            "relate to each other (for example cause, result, contrast, purpose or time).")
ANNOTATION_HEADER = ("Additional linguistic annotations (automatically extracted by NLP tools from the {where}; "
                     "they may contain errors):")
ANNOTATION_NOTE = ("Select the best answer using the original text. "
                   "Treat the annotations as supplementary information.")
NO_ANNOTATION = "(no annotations found)"
# Faz G: yalnız olgusal başlık (yöntemin ne olduğu ve hata içerebileceği); yönlendirici talimat içermez
STRUCT_HEADER = ("Additional linguistic structure (automatically extracted from the {label} by NLP tools; "
                 "it may contain errors):")

# X01 teşhis koşulu (Faz D): yapılandırılmış düşünce zinciri. Amaç doğruluğu artırmak değil, modelin
# hangi adımda (öz çıkarımı / seçenek eşleme / karar) hataya düştüğünü görmek.
COT_INSTRUCTION = (
    "Reason step by step and write your reasoning in exactly these three sections:\n"
    "1. Core message: In one or two sentences, state the underlying message or lesson of the {label}, "
    "abstracting away from its surface details.\n"
    "2. Option analysis: For each option, in one or two sentences, say whether it matches the core message "
    "and why. Distinguish a shared underlying structure or lesson from merely shared surface features "
    "(topic, setting, characters, wording).\n"
    "3. Decision: State which option fits best and why it beats the closest alternative.\n"
    "Then end your response with the final answer on its own line, in exactly this format:\n"
    "Answer: <letter>")


def answer_instruction(letters: str) -> str:
    opts = ", ".join(letters[:-1]) + f" or {letters[-1]}"
    return ("Respond with only the letter of the correct option (" + opts + "), in exactly this format:\n"
            "Answer: <letter>")


def _annotation_section(dataset: str, target: str, q_block: str, choice_blocks: list) -> str:
    label = TASKS[dataset]["text_label"].lower()
    letters = letters_for(dataset)
    parts = []
    if target in ("question_only", "question_and_choices"):
        where = label if target == "question_only" else f"{label} and the options"
        parts.append(ANNOTATION_HEADER.format(where=where))
        parts.append(f"[{TASKS[dataset]['text_label']}]")
        parts.append(q_block or NO_ANNOTATION)
    else:
        parts.append(ANNOTATION_HEADER.format(where="options"))
    if target in ("choices_only", "question_and_choices"):
        for L, b in zip(letters, choice_blocks):
            parts.append(f"[Option {L}]")
            parts.append(b or NO_ANNOTATION)
    return "\n".join(parts)


def build_prompt(dataset: str, question: str, choices: list, condition: str = "B00",
                 target: str = "question_only", q_block: str = "", choice_blocks: list = None,
                 extra_note: str = "", extra_section: str = "") -> str:
    """
    condition: 'B00' (baseline) | 'C01' (instruction-only) | 'NLP' (rehber + annotation)
               | 'NLP_NG' (annotation, rehber cümle yok) | 'COT' (X01 teşhis: yapılandırılmış düşünce zinciri)
    q_block / choice_blocks: yöntemin annotation_block çıktıları (yalnızca NLP koşulunda kullanılır).
    extra_note: yönteme özgü açıklama (ör. D12 'örtüşme ≠ anlam'); boşsa prompt değişmez.
    extra_section: 'SECTION' koşulunda seçeneklerden sonra, cevap formatından önce eklenen hazır bölüm (CDPE).
    """
    t = TASKS[dataset]
    letters = letters_for(dataset)
    assert len(choices) == len(letters), f"{dataset}: {len(letters)} seçenek beklenir, gelen {len(choices)}"
    assert target in TARGETS, target
    opts = t["sep"].join(f"{L}) {c}" for L, c in zip(letters, choices))
    sections = [
        t["title"],
        t["intro"],
        f'{t["text_label"]}:\n"""\n{question}\n"""',
        f'{t["question"]}\n\n{opts}',
    ]
    if condition in ("C01", "NLP"):
        sections.append(GUIDANCE)
    if condition in ("NLP", "NLP_NG"):
        sections.append(_annotation_section(dataset, target, q_block, choice_blocks or [""] * len(letters)))
        if extra_note:
            sections.append(extra_note)
        sections.append(ANNOTATION_NOTE)
    if condition == "SECTION" and extra_section:
        sections.append(extra_section)
    if condition == "STRUCT" and q_block:
        sections.append(STRUCT_HEADER.format(label=t["text_label"].lower()) + "\n" + q_block)
    if condition == "COT":
        sections.append(COT_INSTRUCTION.format(label=t["text_label"].lower()))
    else:
        sections.append(answer_instruction(letters))
    return "\n\n".join(sections) + "\n"


def prompt_hash(text: str) -> str:
    return sha256(TEMPLATE_VERSION, text)
