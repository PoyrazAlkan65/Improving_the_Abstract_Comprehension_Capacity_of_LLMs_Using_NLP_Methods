"""Rule-based connective lookup and prompt enrichment (English).
Custom relation labels, inspired by PDTB; not a trained discourse parser.
No dependencies or API calls. Candidate relations are not resolved from context.

Kaynak: kullanıcının eklediği connective_analyzer.py (2026-12-07, ANALYZER 1.0.0). Sözlük tabloları
(RELATIONS, SOURCE_GROUPS, SYNTAX, ALIASES, HIGH_AMBIGUITY) ve analyze_connective / compare_connectives /
enrich_prompt mantığı DEĞİŞTİRİLMEDİ. 1.1.0'daki teknik düzeltmeler yalnızca metin tarayıcısındadır
(docs/CDPE.md §Modül denetimi):

  F1  Kelime sınırı: tire de sınır sayılır ("so-called", "to-do" içindeki so/to bağlaç değildir).
  F2  Eşli (parçalı) bağlaçlar taranır: both…and, either…or, neither…nor, not only…but (also),
      whether…or, the more/less…the more/less. 1.0.0'da "not only … but also" içindeki "but" karşıtlık
      sanılıyor, "neither … nor" hiç bulunmuyordu. Eşin içindeki tekil bağlaç (and/or/but) tüketilir.
  F3  Bağlaç dışı kullanım süzgeci (FILTER_VERSION): yalnız yüzey kuralları (noktalama, konum, sabit
      ifadeler); POS/bağımlılık çözümlemesi KULLANILMAZ. Her dışlanan aday kural kimliğiyle kaydedilir
      (scan(text) → excluded). Kurallar adayın İLİŞKİ listesini daraltmaz; yalnız açıkça bağlaç olmayan
      kullanımı çıkarır. Çok anlamlı bağlaçların bütün aday ilişkileri korunur.
  F4  compare_relation_sets: iki anlatının aday ilişki kümeleri için Jaccard; iki küme de boşsa skor
      üretilmez (status='not_measurable'), 1 kabul edilmez.
"""
import re
import json
from dataclasses import dataclass

ANALYZER_VERSION = "1.1.0"
FILTER_VERSION = "1.0.0"

@dataclass(frozen=True)
class Relation:
    family: str
    tr: str
    interpretation: str
    pattern: str
    markers: str
    contrasts: tuple = ()

# A and B are propositions, not sentiment scores. Patterns are illustrative.
RELATIONS = {
    'contrast': Relation('Comparison', 'Karşıtlık', 'Compare A and B along a shared dimension; identify a difference, not necessarily negation.', 'A differs from B', 'however|whereas|while|on the other hand|in contrast|unlike|contrary to|in contrast to|opposite to|but|yet|still|on the contrary', ('similarity',)),
    'concession': Relation('Comparison', 'Beklentiye aykırılık', 'One proposition holds despite an expectation raised by the other; both may be true.', 'A holds despite B', 'although|though|even though|much as|despite|in spite of|notwithstanding|for all|in the face of|nonetheless|nevertheless|even so|however|but|yet|still', ('cause',)),
    'similarity': Relation('Comparison', 'Benzerlik', 'Look for a shared attribute, relation or pattern between A and B; do not assume identity.', 'A resembles B in some respect', 'just as|in the same way|similarly|likewise|as', ('contrast',)),
    'cause': Relation('Contingency', 'Sebep', 'Identify which proposition supplies a reason or explanation for the other.', 'reason explains outcome', 'because|as|since|for|inasmuch as|now that|seeing that|given that|due to|owing to|thanks to|on account of|because of|in view of|as a result of|as a consequence of', ('concession',)),
    'result': Relation('Contingency', 'Sonuç', 'Identify the outcome presented as following from a reason or event.', 'cause leads to outcome', 'consequently|for this reason|thereby|therefore|accordingly|hence|thus|as a result|as a consequence|so'),
    'condition': Relation('Contingency', 'Koşul', 'Identify the stated condition and its dependent outcome; do not infer the converse.', 'if A, then B', 'if|as long as|on condition|on condition that|provided|provided that|providing|providing that|only if|even if|in case', ('negative_condition',)),
    'negative_condition': Relation('Contingency', 'Olumsuz koşul', 'Identify the negative or exceptional condition and its dependent outcome.', 'if not A, then B (typical unless reading)', 'unless|without|but for|otherwise|or else|or', ('condition',)),
    'concessive_condition': Relation('Comparison / Contingency', 'Ödünlemeli koşul', 'The outcome is asserted to hold even under a hypothetical condition.', 'even if A, B', 'even if|no matter|regardless of|irrespective of'),
    'purpose': Relation('Contingency', 'Amaç', 'Identify the action and its intended goal; intention does not establish success.', 'action intended to achieve goal', 'so that|in order that|for the purpose that|to|in order to|so as to|attempt to|effort to|struggle to|for', ('preventive_purpose',)),
    'preventive_purpose': Relation('Contingency', 'Önleyici amaç', 'Identify an undesired possibility and an action intended to prevent it.', 'action intended to avoid outcome', 'lest|for fear that|in case', ('purpose',)),
    'addition': Relation('Expansion', 'Ekleme', 'Combine related information without assuming a causal or contrastive link.', 'A and B', 'besides|in addition|moreover|additionally|furthermore|apart from|together with|alongside|coupled with|in addition to|as well as|both ... and|not only ... but also|and'),
    'alternative': Relation('Expansion', 'Alternatif', 'Identify alternatives; exclusivity depends on context.', 'A or B', 'or|either ... or|whether ... or'),
    'negative_parallel': Relation('Expansion', 'Olumsuz paralellik', 'Both listed alternatives are negated in the usual reading.', 'not A and not B', 'neither ... nor'),
    'substitution': Relation('Expansion', 'Yerine koyma', 'Identify the rejected or replaced option and the selected option.', 'B instead of A', 'instead|instead of|rather|rather than|on the contrary'),
    'exception': Relation('Expansion', 'İstisna', 'Identify an item excluded from the scope of a statement.', 'A except B', 'apart from|besides|but|without'),
    'temporal_before': Relation('Temporal', 'Öncelik', 'Identify the event that precedes the event introduced by before.', 'main event before marked event (typical reading)', 'before', ('temporal_after',)),
    'temporal_after': Relation('Temporal', 'Sonralık', 'Identify the event that follows the event introduced by after or once.', 'main event after marked event (typical reading)', 'after|once|as soon as|the moment|the second|the instant', ('temporal_before',)),
    'temporal_boundary': Relation('Temporal', 'Zaman sınırı', 'Identify the endpoint or reference time of an event or state.', 'event bounded by reference time', 'until|by the time'),
    'temporal_overlap': Relation('Temporal', 'Eşzamanlılık', 'Identify events overlapping in time.', 'A overlaps B', 'while|as|when|just as'),
    'temporal_start': Relation('Temporal', 'Zaman başlangıcı', 'Identify the starting reference time.', 'interval begins at reference time', 'since', ('temporal_boundary',)),
    'appearance': Relation('Comparison (custom)', 'Görünüş / varsayımsal benzerlik', 'Distinguish apparent resemblance from facts; the comparison need not be real.', 'A appears as if B', 'as if|as though'),
    'scope': Relation('Expansion (custom)', 'Kapsam', 'Restrict the claim to a stated domain, knowledge or perspective.', 'claim limited to domain', 'as far as'),
    'correlation': Relation('Comparison (custom)', 'Birlikte değişim', 'Identify how two degrees change together; do not assume causation.', 'change in A corresponds to change in B', 'the more ... the more'),
}

# Source notes describe exam heuristics; these are NOT grammatical requirements.
SOURCE_GROUPS = {
 'A-B comparison': 'whereas|while|on the other hand|in contrast|unlike|contrary to|in contrast to|opposite to|rather than|instead of|just as|in the same way|similarly|likewise',
 'Main-clause modal heuristic': 'if|as long as|on condition|provided|providing|only if|even if|in case|unless|without|but for',
 'Subordinate-clause modal heuristic': 'or|or else|otherwise|lest|for fear that|so that|in order that|for the purpose that',
 'V1 group': 'to|in order to|so as to|attempt to|effort to|struggle to',
 'Individual patterns': 'on the contrary|instead|rather|as far as|as if|as though|no matter|by the time',
 'AD': 'in case|as if|as though',
 'Zitlik 1': 'however|nonetheless|nevertheless|even so|yet|still|but',
 'Zitlik 2': 'even if|even though|although|though|much as',
 'DIN FIRI': 'despite|in spite of|notwithstanding|for all|in the face of|regardless of|irrespective of',
 'Parallel': 'both ... and|either ... or|neither ... nor|not only ... but also',
 'Non-parallel (source label)': 'whether ... or|the more ... the more',
 'BASFING': 'because|as|since|for|inasmuch as|now that|seeing that|given that',
 'DOTOBIAA': 'due to|owing to|thanks to|on account of|because of|in view of|as a result of|as a consequence of',
 'Result': 'consequently|for this reason|thereby|therefore|accordingly|hence|thus|as a result of|so',
 'Time': 'before|after|the moment|until|as soon as|the second|once|the instant',
 'BIMAF': 'besides|in addition|moreover|additionally|furthermore',
 'BATACIA': 'besides|apart from|together with|alongside|coupled with|in addition to|as well as',
}
SYNTAX = {
 'noun_phrase_or_gerund': 'unlike|contrary to|in contrast to|opposite to|instead of|despite|in spite of|notwithstanding|for all|in the face of|regardless of|irrespective of|due to|owing to|thanks to|on account of|because of|in view of|as a result of|as a consequence of|apart from|together with|alongside|coupled with|in addition to|without|but for|as well as|besides',
 'finite_clause_typical': 'whereas|while|if|even if|unless|as long as|on condition that|provided that|providing that|provided|providing|in case|lest|for fear that|so that|in order that|for the purpose that|although|though|even though|much as|because|since|as|for|inasmuch as|now that|seeing that|given that|before|after|until|once|as soon as|the moment|the second|the instant|by the time|as if|as though',
 'base_verb_typical': 'to|in order to|so as to|attempt to|effort to|struggle to',
 'discourse_adverbial': 'however|nonetheless|nevertheless|even so|still|otherwise|consequently|for this reason|thereby|therefore|accordingly|hence|thus|as a result|as a consequence|similarly|likewise|in the same way|on the other hand|in contrast|on the contrary|instead|rather|besides|in addition|moreover|additionally|furthermore',
 'paired_construction': 'both ... and|either ... or|neither ... nor|not only ... but also|whether ... or|the more ... the more',
 'wh_expression': 'no matter',
}
ALIASES = {'in as much as': 'inasmuch as', 'in contrast with': 'in contrast to', 'on condition that': 'on condition that'}
INDEX = {}
for label, spec in RELATIONS.items():
    for marker in spec.markers.split('|'):
        INDEX.setdefault(marker, []).append(label)
for marker, canonical in ALIASES.items():
    INDEX[marker] = INDEX[canonical]
# These surface forms also commonly have non-discourse uses.
HIGH_AMBIGUITY = set('as|to|for|since|while|still|yet|so|once|before|after|or|but|just as|no matter|the second|the moment|the instant|without|alongside|besides|provided|providing|instead|rather|only if|as long as|when|as far as|until'.split('|'))

def normalize(value):
    value = re.sub(r'\s+', ' ', value.lower().strip())
    value = re.sub(r'\s*(?:…|\.{2,})\s*', ' ... ', value)
    return value.strip(' ,;:!?').strip()

def analyze_connective(connective: str) -> dict:
    """Return possible meanings, not a context-disambiguated prediction."""
    key = normalize(connective)
    key = ALIASES.get(key, key)
    if key not in INDEX:
        return {'connective': key, 'status': 'unknown', 'relations': [], 'requires_context': True}
    labels = INDEX[key]
    candidates = []
    for label in labels:
        spec = RELATIONS[label]
        candidates.append({
            'relation': label, 'family': spec.family, 'meaning_tr': spec.tr,
            'interpretation': spec.interpretation, 'logical_hint': spec.pattern,
            'similar_function_connectives': [m for m in spec.markers.split('|') if m != key],
            'opposed_function_relations': list(spec.contrasts),
            'opposed_function_connectives': sorted({m for r in spec.contrasts for m in RELATIONS[r].markers.split('|') if m != key}),
        })
    return {'connective': key, 'status': 'candidate_lookup',
            'relations': candidates, 'requires_context': True,
            'ambiguous': len(labels) > 1 or key in HIGH_AMBIGUITY,
            'syntax_hints': [s for s, markers in SYNTAX.items() if key in markers.split('|')],
            'source_groups': [s for s, markers in SOURCE_GROUPS.items() if key in markers.split('|')],
            'limitations': 'Similar functions are not interchangeable synonyms; opposed functions are not lexical antonyms. Context determines actual sense, scope and argument order.'}

# Longest contiguous markers first; no substring matches within words.
# F1: tire de kelime sınırıdır ("so-called" içinde "so" aranmaz).
_B, _E = r'(?<![\w-])', r'(?![\w-])'
PATTERN = re.compile(_B + r'(?:' + '|'.join(re.escape(m).replace(r'\ ', r'\s+') for m in sorted(INDEX, key=lambda m: (-len(m), m)) if ' ... ' not in m) + r')' + _E, re.I)

# ── F2: eşli (parçalı) bağlaçlar ────────────────────────────────────────────
# Aynı cümle içinde (araya . ! ? ; girmeden) ilk parçadan sonra gelen ikinci parça aranır.
_GAP = r'[^.!?;]{1,120}?'
PAIRED = [
    ('not only ... but also', re.compile(_B + r'(not\s+only)' + _E + _GAP + _B + r'(but(?:\s+also)?)' + _E, re.I)),
    ('neither ... nor', re.compile(_B + r'(neither)' + _E + _GAP + _B + r'(nor)' + _E, re.I)),
    ('either ... or', re.compile(_B + r'(either)' + _E + _GAP + _B + r'(or)' + _E, re.I)),
    ('whether ... or', re.compile(_B + r'(whether)' + _E + _GAP + _B + r'(or)' + _E, re.I)),
    ('both ... and', re.compile(_B + r'(both)' + _E + r'[^.!?;]{1,80}?' + _B + r'(and)' + _E, re.I)),
    ('the more ... the more', re.compile(_B + r'(the\s+(?:more|less))' + _E + _GAP + _B + r'(the\s+(?:more|less))' + _E, re.I)),
]

# ── F3: bağlaç dışı kullanım süzgeci (yalnız yüzey kuralları) ────────────────
# Sabit ifadeler: aday bu ifadenin içindeyse dışlanır (X-IDIOM).
IDIOMS = re.compile(_B + r'(?:' + '|'.join([
    r'once\s+upon\s+a\s+time', r'all\s+at\s+once', r'at\s+once', r'once\s+again', r'once\s+more', r'for\s+once',
    r'not\s+yet', r'as\s+yet', r'yet\s+again', r'yet\s+another',
    r'as\s+well(?!\s+as' + _E + r')', r'such\s+as', r'the\s+same\s+as', r'known\s+as', r'as\s+for', r'as\s+to',
    r'as\s+of', r'as\s+usual', r'as\s+ever', r'as\s+always', r'as\s+a\s+matter\s+of\s+fact', r'as\s+soon\s+as\s+possible',
    r'so\s+far', r'so\s+much', r'so\s+many', r'and\s+so\s+on', r'and\s+so\s+forth', r'or\s+so', r'so\s+long(?!\s+as' + _E + r')',
    r'for\s+example', r'for\s+instance', r'a\s+while',
    r'nothing\s+but', r'all\s+but', r'anything\s+but', r'none\s+but', r'cannot\s+help\s+but', r"can't\s+help\s+but",
]) + r')' + _E, re.I)
# Eşitlik karşılaştırması "as ADJ as", "as many people as": iki "as" de bağlaç değildir (X-AS-COMPARATIVE).
AS_COMPARATIVE = re.compile(_B + r'as\s+(?:[\w\'’]+\s+){0,2}?[\w\'’]+\s+as' + _E, re.I)
# Yan cümle özne başlangıcı (once / the moment / provided için): bu sözcüklerden biri gelirse yan cümle sayılır.
SUBJECT_START = set('i you he she it we they the his her their my our its this that these those everyone everybody '
                    'someone somebody nobody no one'.split())
CLAUSE_INITIAL_ONLY = {'so', 'yet', 'still', 'rather', 'for all'}     # X-POSITION
CLAUSE_START_SUBJECT = {'once', 'the moment', 'the second', 'the instant', 'provided', 'providing'}   # X-NO-CLAUSE
FILTER_RULES = {
    'X-PAIRED': 'eşli bağlacın parçası (ör. "not only … but also" içindeki "but"); eşli bağlaç olarak sayılır',
    'X-IDIOM': 'sabit ifade, bağlaç değil (once upon a time, not yet, such as, so far, for example, a while, nothing but …)',
    'X-AS-COMPARATIVE': 'eşitlik karşılaştırması "as … as"',
    'X-TO': 'yalın "to" (mastar/edat); amaç yalnız "in order to", "so as to" ile sayılır',
    'X-AND': 'yalın "and" yan cümle başında değil (virgül/noktalı virgül/cümle başı yok): öbek düzeyi bağlama sayılır',
    'X-FOR': 'yalın "for" virgül/noktalı virgülden sonra değil: edat sayılır',
    'X-POSITION': 'so/yet/still/rather/for all yan cümle başında değil (derece zarfı, "still" = hâlâ vb.)',
    'X-NO-CLAUSE': 'once/the moment/the second/the instant/provided ardından yan cümle öznesi gelmiyor',
}


def _clause_initial(text: str, start: int, comma_only: bool = False) -> bool:
    """Aday yan cümle başında mı: metin/cümle başı, , ; : — sonrası ya da and/but/or sonrası (yüzey kuralı)."""
    pre = text[:start].rstrip().rstrip('"“”\'‘’()[]').rstrip()
    if not pre:
        return not comma_only
    if pre[-1] in ',;:—–':
        return True
    if comma_only:
        return False
    if pre[-1] in '.!?':
        return True
    return bool(re.search(r'(?<![\w-])(?:and|but|or)$', pre, re.I))


def _next_word(text: str, end: int) -> str:
    m = re.match(r'\s+([A-Za-z]+(?:\s+one)?)', text[end:])
    return m.group(1).lower() if m else ''


def _filter_rule(text: str, key: str, start: int, end: int, idiom_spans, comparative_spans):
    """Bağlaç dışı kullanım kuralı kimliği ya da None (aday korunur)."""
    if any(s <= start and end <= e for s, e in idiom_spans):
        return 'X-IDIOM'
    if key == 'as' and any(s <= start and end <= e for s, e in comparative_spans):
        return 'X-AS-COMPARATIVE'
    if key == 'to':
        return 'X-TO'
    if key == 'and' and not _clause_initial(text, start):
        return 'X-AND'
    if key == 'for' and not _clause_initial(text, start, comma_only=True):
        return 'X-FOR'
    if key in CLAUSE_INITIAL_ONLY and not _clause_initial(text, start):
        return 'X-POSITION'
    if key in CLAUSE_START_SUBJECT:
        nxt = _next_word(text, end)
        if nxt not in SUBJECT_START and not (key == 'once' and _clause_initial(text, start)):
            return 'X-NO-CLAUSE'
    return None


def scan(text: str) -> list:
    """
    Bütün yüzey adayları (karakter ofsetli) + süzgeç kararı. Her öğe analyze_connective çıktısı ve:
      start, end, surface (metindeki biçim), parts (eşli bağlaçta parça ofsetleri), excluded (kural kimliği | None)
    Sıra: metindeki başlangıç konumu.
    """
    out = []
    consumed = []                                  # eşli bağlaçların parça aralıkları
    for canonical, rx in PAIRED:
        for m in rx.finditer(text):
            parts = [m.span(1), m.span(2)]
            if any(s < e2 and s2 < e for s, e in parts for s2, e2 in consumed):
                continue                           # aynı parça iki eşe ait olamaz (ilk tanım kazanır)
            consumed += parts
            out.append({'start': m.start(), 'end': m.end(), 'surface': f'{m.group(1)} ... {m.group(2)}',
                        'parts': parts, 'excluded': None, **analyze_connective(canonical)})
    idioms = [m.span() for m in IDIOMS.finditer(text)]
    comparatives = [m.span() for m in AS_COMPARATIVE.finditer(text)]
    for m in PATTERN.finditer(text):
        s, e = m.span()
        item = analyze_connective(m.group())
        if any(s < pe and ps < e for ps, pe in consumed):
            rule = 'X-PAIRED'
        else:
            rule = _filter_rule(text, item['connective'], s, e, idioms, comparatives)
        out.append({'start': s, 'end': e, 'surface': m.group(), 'parts': [(s, e)], 'excluded': rule, **item})
    out.sort(key=lambda x: (x['start'], x['end']))
    return out


def analyze_text(text: str, include_excluded: bool = False) -> list:
    """Detect surface candidates with character offsets; not all hits are discourse uses.
    1.1.0: varsayılan olarak F3 süzgecinden geçen adaylar döner; include_excluded=True tümünü (excluded alanıyla) verir."""
    hits = scan(text)
    return hits if include_excluded else [h for h in hits if h['excluded'] is None]

def compare_connectives(first: str, second: str) -> dict:
    a = analyze_connective(first); b = analyze_connective(second)
    aa = {x['relation'] for x in a['relations']}; bb = {x['relation'] for x in b['relations']}
    if not aa or not bb:
        return {'first': first, 'second': second, 'status': 'unknown', 'shared_relations': [], 'opposed_relation_pairs': []}
    return {'first': first, 'second': second, 'status': 'candidate_comparison',
            'shared_relations': sorted(aa & bb),
            'opposed_relation_pairs': sorted((x, y) for x in aa for y in bb if y in RELATIONS[x].contrasts or x in RELATIONS[y].contrasts),
            'relation_jaccard': len(aa & bb) / len(aa | bb),
            'note': 'Jaccard compares candidate relation sets, not semantic sentence similarity or probability.'}


def compare_relation_sets(first, second) -> dict:
    """F4: iki anlatının aday ilişki kümeleri. Jaccard = |A∩B| / |A∪B|.
    İki küme de boşsa ölçüm yapılmaz (skor None, status='not_measurable'); 1 kabul edilmez.
    Tek taraf boşsa Jaccard 0 hesaplanır ama status='one_side_empty' ile işaretlenir.
    Bu skor anlatıların anlamsal benzerliği değildir: yalnız sözlükteki aday ilişkilerin örtüşmesidir."""
    a, b = set(first), set(second)
    if not a and not b:
        status, j = 'not_measurable', None
    else:
        status = 'measured' if a and b else 'one_side_empty'
        j = len(a & b) / len(a | b)
    return {'status': status, 'jaccard': j, 'shared': sorted(a & b), 'only_first': sorted(a - b),
            'only_second': sorted(b - a),
            'opposed_pairs': sorted((x, y) for x in a for y in b
                                    if y in RELATIONS[x].contrasts or x in RELATIONS[y].contrasts)}

def enrich_prompt(original_prompt: str, narrative: str) -> str:
    """Append compact, uncertainty-aware English hints derived from narrative only."""
    # Deduplicate marker types; preserve original prompt and options.
    unique = {x['connective']: x for x in analyze_text(narrative)}
    hints = []
    for marker, item in unique.items():
        senses = ' OR '.join(r['relation'] + ': ' + r['interpretation'] for r in item['relations'])
        hints.append(f'- {marker}: {senses}')
    if not hints:
        return original_prompt
    return (original_prompt + '\n\n[Discourse relation cues]\n' + '\n'.join(hints) +
            '\nThese are lexical candidates, not facts. Use only cues supported by context; ignore non-discourse uses. Identify the relevant arguments and their abstract relation without assuming sentiment, truth, or causation beyond the text.\n')

def main(argv=None):
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('value', nargs='?', default='although')
    parser.add_argument('--text', action='store_true')
    parser.add_argument('--all', action='store_true', help='--text ile: süzgeçte dışlanan adayları da göster')
    parser.add_argument('--compare')
    args = parser.parse_args(argv)
    result = compare_connectives(args.value, args.compare) if args.compare else \
        analyze_text(args.value, include_excluded=args.all) if args.text else analyze_connective(args.value)
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
