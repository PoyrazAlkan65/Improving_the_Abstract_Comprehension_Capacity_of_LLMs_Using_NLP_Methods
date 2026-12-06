# Faz E bağlaç lab'ı — önizleme (API çağrısı yok)

- Soru: 35 (Faz D zor kümesi) · bağlaç içeren: **31** · içermeyen: 4
- Veri seti (bağlaçlı/bağlaçsız): BB 3/0, ARN 5/0, MOR 9/3, ANB 14/1
- Bağlaç sıklığı: but 22, after 9, if 6, then 6, before 6, since 5, so 4, however 3, until 3, because 2, due to 2, afterwards 2, once 2, thus 2, despite 2, even though 1, on the other hand 1, later 1, while 1, though 1
- İlişki türleri (D08, yalnız kayıt — D13/D14 prompt'unda yazılmaz): TEMPORAL 32, CONTRAST 26, CAUSE 7, CONDITION 6, RESULT 6, CONCESSION 4

Bağlaçsız sorularda D13/D14 prompt'u '(no annotations found)' içerir.

## 64 (BB) — 1 bağlaç

**D08**

```
- CAUSE ("Since"): Arg1: "the boss implemented several, and those changes were not what Joe would have suggested" | Arg2: "Melissa was the only one to share ideas"
- NEGATION: "not" → were
```

**D13**

```
- "Since": Arg1: the[DET] boss[NOUN] implemented[VERB] several[ADJ] , and[CCONJ] those[DET] changes[NOUN] were[AUX] not[PART] what[PRON] Joe[PERSON] would[AUX] have[AUX] suggested[VERB] | Arg2: Melissa[PERSON] was[AUX] the[DET] only[ADJ] one[NUM] to[PART] share[VERB] ideas[NOUN]
```

**D14**

```
- "Since": Arg1: the[DET] boss[NOUN~bosses,manager,coach] implemented[VERB~implementing,implemented,implementation] several[ADJ] , and[CCONJ] those[DET] changes[NOUN~changes,changing,this] were[AUX] not[PART] what[PRON] Joe[PERSON] would[AUX] have[AUX] suggested[VERB~indicate,suggesting,suggests] | Arg2: Melissa[PERSON] was[AUX] the[DET] only[ADJ] one[NUM] to[PART] share[VERB~shares,stock,percent] ideas[NOUN~notion,thinking,thought]
```

## 85 (BB) — 3 bağlaç

**D08**

```
- CONTRAST ("but"): Arg1: "The student wanted to ask for an extension to his term paper" | Arg2: "was afraid to make the request"
- CAUSE ("because"): Arg1: "The student needed the extension" | Arg2: "he had been procrastinating"
- TEMPORAL ("After"): Arg1: "the teacher thought the student made up reasons for needing an extension at the last minute" | Arg2: "taking too long to ask for an extension"
- NEGATION: "not" → get
- NEGATION: "not" → finish
```

**D13**

```
- "but": Arg1: The[DET] student[NOUN] wanted[VERB] to[PART] ask[VERB] for[ADP] an[DET] extension[NOUN] to[ADP] his[PRON] term[NOUN] paper[NOUN] | Arg2: was[AUX] afraid[ADJ] to[PART] make[VERB] the[DET] request[NOUN]
- "because": Arg1: The[DET] student[NOUN] needed[VERB] the[DET] extension[NOUN] | Arg2: he[PRON] had[AUX] been[AUX] procrastinating[VERB]
- "After": Arg1: the[DET] teacher[NOUN] thought[VERB] the[DET] student[NOUN] made[VERB] up[ADP] reasons[NOUN] for[ADP] needing[VERB] an[DET] extension[NOUN] at[ADP] the[TIME] last[TIME] minute[TIME] | Arg2: taking[VERB] too[ADV] long[ADV] to[PART] ask[VERB] for[ADP] an[DET] extension[NOUN]
```

**D14**

```
- "but": Arg1: The[DET] student[NOUN~students,teacher,school] wanted[VERB~do,n't,know] to[PART] ask[VERB~asking,tell,asked] for[ADP] an[DET] extension[NOUN~extend,extended,extensions] to[ADP] his[PRON] term[NOUN~terms,current,means] paper[NOUN~papers,newspaper,printed] | Arg2: was[AUX] afraid[ADJ~scared,worried,feel] to[PART] make[VERB] the[DET] request[NOUN~requested,requests,refused]
- "because": Arg1: The[DET] student[NOUN~students,teacher,school] needed[VERB~should,want,we] the[DET] extension[NOUN~extend,extended,extensions] | Arg2: he[PRON] had[AUX] been[AUX] procrastinating[VERB~dawdle,equivocate,flinch]
- "After": Arg1: the[DET] teacher[NOUN~student,school,teaching] thought[VERB~know,really,why] the[DET] student[NOUN~students,teacher,school] made[VERB] up[ADP] reasons[NOUN~fact,why,reasons] for[ADP] needing[VERB~should,want,we] an[DET] extension[NOUN~extend,extended,extensions] at[ADP] the[TIME] last[TIME] minute[TIME~minutes,goal,equalizer] | Arg2: taking[VERB~make,give,to] too[ADV] long[ADV] to[PART] ask[VERB~asking,tell,asked] for[ADP] an[DET] extension[NOUN~extend,extended,extensions]
```

## 87 (BB) — 1 bağlaç

**D08**

```
- CONTRAST ("but"): Arg1: "His room looked a lot cleaner now" | Arg2: "the next time he opened the closet things came falling out all over the floor"
```

**D13**

```
- "but": Arg1: His[PRON] room[NOUN] looked[VERB] a[DET] lot[NOUN] cleaner[ADJ] now[ADV] | Arg2: the[DET] next[ADJ] time[NOUN] he[PRON] opened[VERB] the[DET] closet[NOUN] things[NOUN] came[AUX] falling[VERB] out[ADP] all[ADV] over[ADP] the[DET] floor[NOUN]
```

**D14**

```
- "but": Arg1: His[PRON] room[NOUN~rooms,floor,bedroom] looked[VERB~looking,see,looks] a[DET] lot[NOUN~maybe,things,really] cleaner[ADJ~water,enough,ensure] now[ADV] | Arg2: the[DET] next[ADJ] time[NOUN~when,this,before] he[PRON] opened[VERB~round,opening,set] the[DET] closet[NOUN~closets,cupboard,bathroom] things[NOUN~really,think,maybe] came[AUX] falling[VERB~rise,drop,coming] out[ADP] all[ADV] over[ADP] the[DET] floor[NOUN~floors,room,basement]
```

## 100089 (ARN) — 2 bağlaç

**D08**

```
- NEGATION: "not" → environment
- CONTRAST ("but"): Arg1: "They were telling him about all the bad thing about the company and the not so condusive environment they were working in" | Arg2: "he wasn't believing them since he thought they are only trying to take over his job"
- NEGATION: "n't" → believing
- CAUSE ("since"): Arg1: "he wasn't believing them" | Arg2: "he thought they are only trying to take over his job"
```

**D13**

```
- "but": Arg1: They[PRON] were[AUX] telling[VERB] him[PRON] about[ADP] all[DET] the[DET] bad[ADJ] thing[NOUN] about[ADP] the[DET] company[NOUN] and[CCONJ] the[DET] not[PART] so[ADV] condusive[ADJ] environment[NOUN] they[PRON] were[AUX] working[VERB] in[ADP] | Arg2: he[PRON] was[AUX] n't[PART] believing[VERB] them[PRON] since[SCONJ] he[PRON] thought[VERB] they[PRON] are[AUX] only[ADV] trying[VERB] to[PART] take[VERB] over[ADP] his[PRON] job[NOUN]
- "since": Arg1: he[PRON] was[AUX] n't[PART] believing[VERB] them[PRON] | Arg2: he[PRON] thought[VERB] they[PRON] are[AUX] only[ADV] trying[VERB] to[PART] take[VERB] over[ADP] his[PRON] job[NOUN]
```

**D14**

```
- "but": Arg1: They[PRON] were[AUX] telling[VERB~know,why,ask] him[PRON] about[ADP] all[DET] the[DET] bad[ADJ~worse,good,things] thing[NOUN~really,think,maybe] about[ADP] the[DET] company[NOUN~companies,firm,subsidiary] and[CCONJ] the[DET] not[PART] so[ADV] condusive[ADJ] environment[NOUN~climate,development,environmental] they[PRON] were[AUX] working[VERB~working,works,well] in[ADP] | Arg2: he[PRON] was[AUX] n't[PART] believing[VERB~say,why,think] them[PRON] since[SCONJ] he[PRON] thought[VERB~know,really,why] they[PRON] are[AUX] only[ADV] trying[VERB~trying,take,to] to[PART] take[VERB] over[ADP] his[PRON] job[NOUN~jobs,better,doing]
- "since": Arg1: he[PRON] was[AUX] n't[PART] believing[VERB~say,why,think] them[PRON] | Arg2: he[PRON] thought[VERB~know,really,why] they[PRON] are[AUX] only[ADV] trying[VERB~trying,take,to] to[PART] take[VERB] over[ADP] his[PRON] job[NOUN~jobs,better,doing]
```

## 100319 (ARN) — 3 bağlaç

**D08**

```
- NEGATION: "n't" → want
- CONTRAST ("But"): Arg1: "They didn't want to dampen their industrial output by reducing greenhouse gas emissions" | Arg2: "the sea levels kept rising year after year due to melting polar ice caps"
- TEMPORAL ("after"): Arg1: "the sea levels kept rising year due to melting polar ice caps" | Arg2: "year"
- CAUSE ("due to"): Arg1: "the sea levels kept rising year after year" | Arg2: "melting polar ice caps"
```

**D13**

```
- "But": Arg1: They[PRON] did[AUX] n't[PART] want[VERB] to[PART] dampen[VERB] their[PRON] industrial[ADJ] output[NOUN] by[ADP] reducing[VERB] greenhouse[NOUN] gas[NOUN] emissions[NOUN] | Arg2: the[DET] sea[NOUN] levels[NOUN] kept[VERB] rising[VERB] year[DATE] after[ADP] year[DATE] due[ADP] to[ADP] melting[VERB] polar[ADJ] ice[NOUN] caps[NOUN]
- "after": Arg1: the[DET] sea[NOUN] levels[NOUN] kept[VERB] rising[VERB] year[DATE] after[ADP] year[DATE] due[ADP] to[ADP] melting[VERB] polar[ADJ] ice[NOUN] caps[NOUN] | Arg2: year[DATE]
- "due to": Arg1: the[DET] sea[NOUN] levels[NOUN] kept[VERB] rising[VERB] year[DATE] after[ADP] year[DATE] | Arg2: melting[VERB] polar[ADJ] ice[NOUN] caps[NOUN]
```

**D14**

```
- "But": Arg1: They[PRON] did[AUX] n't[PART] want[VERB~do,n't,know] to[PART] dampen[VERB~dampened,dampening,depress] their[PRON] industrial[ADJ~manufacturing,industries,sector] output[NOUN~production,exports,gdp] by[ADP] reducing[VERB~reducing,increase,reduced] greenhouse[NOUN~emissions,gases,carbon] gas[NOUN~oil,fuel,electricity] emissions[NOUN~emissions,carbon,greenhouse] | Arg2: the[DET] sea[NOUN~ocean,waters,seas] levels[NOUN~levels,higher,high] kept[VERB~keeping,putting,put] rising[VERB~decline,rising,drop] year[DATE~last,month,years] after[ADP] year[DATE~last,month,years] due[ADP] to[ADP] melting[VERB~melted,melts,melting] polar[ADJ~arctic,antarctic,planet] ice[NOUN~melting,snow,cream] caps[NOUN~caps,blue,salary]
- "after": Arg1: the[DET] sea[NOUN~ocean,waters,seas] levels[NOUN~levels,higher,high] kept[VERB~keeping,putting,put] rising[VERB~decline,rising,drop] year[DATE~last,month,years] after[ADP] year[DATE~last,month,years] due[ADP] to[ADP] melting[VERB~melted,melts,melting] polar[ADJ~arctic,antarctic,planet] ice[NOUN~melting,snow,cream] caps[NOUN~caps,blue,salary] | Arg2: year[DATE~last,month,years]
- "due to": Arg1: the[DET] sea[NOUN~ocean,waters,seas] levels[NOUN~levels,higher,high] kept[VERB~keeping,putting,put] rising[VERB~decline,rising,drop] year[DATE~last,month,years] after[ADP] year[DATE~last,month,years] | Arg2: melting[VERB~melted,melts,melting] polar[ADJ~arctic,antarctic,planet] ice[NOUN~melting,snow,cream] caps[NOUN~caps,blue,salary]
```

## 100351 (ARN) — 1 bağlaç

**D08**

```
- CONDITION ("if"): Arg1: "asking the other one" | Arg2: "he wants to change his mind"
```

**D13**

```
- "if": Arg1: asking[VERB] the[DET] other[ADJ] one[NOUN] | Arg2: he[PRON] wants[VERB] to[PART] change[VERB] his[PRON] mind[NOUN]
```

**D14**

```
- "if": Arg1: asking[VERB~asking,tell,asked] the[DET] other[ADJ] one[NOUN] | Arg2: he[PRON] wants[VERB~do,n't,know] to[PART] change[VERB~changes,changing,this] his[PRON] mind[NOUN~thinking,things,really]
```

## 100690 (ARN) — 3 bağlaç

**D08**

```
- NEGATION: "n't" → want
- CONTRAST ("But"): Arg1: "They didn't want to dampen their industrial output by reducing greenhouse gas emissions" | Arg2: "the sea levels kept rising year after year due to melting polar ice caps"
- TEMPORAL ("after"): Arg1: "the sea levels kept rising year due to melting polar ice caps" | Arg2: "year"
- CAUSE ("due to"): Arg1: "the sea levels kept rising year after year" | Arg2: "melting polar ice caps"
```

**D13**

```
- "But": Arg1: They[PRON] did[AUX] n't[PART] want[VERB] to[PART] dampen[VERB] their[PRON] industrial[ADJ] output[NOUN] by[ADP] reducing[VERB] greenhouse[NOUN] gas[NOUN] emissions[NOUN] | Arg2: the[DET] sea[NOUN] levels[NOUN] kept[VERB] rising[VERB] year[DATE] after[ADP] year[DATE] due[ADP] to[ADP] melting[VERB] polar[ADJ] ice[NOUN] caps[NOUN]
- "after": Arg1: the[DET] sea[NOUN] levels[NOUN] kept[VERB] rising[VERB] year[DATE] after[ADP] year[DATE] due[ADP] to[ADP] melting[VERB] polar[ADJ] ice[NOUN] caps[NOUN] | Arg2: year[DATE]
- "due to": Arg1: the[DET] sea[NOUN] levels[NOUN] kept[VERB] rising[VERB] year[DATE] after[ADP] year[DATE] | Arg2: melting[VERB] polar[ADJ] ice[NOUN] caps[NOUN]
```

**D14**

```
- "But": Arg1: They[PRON] did[AUX] n't[PART] want[VERB~do,n't,know] to[PART] dampen[VERB~dampened,dampening,depress] their[PRON] industrial[ADJ~manufacturing,industries,sector] output[NOUN~production,exports,gdp] by[ADP] reducing[VERB~reducing,increase,reduced] greenhouse[NOUN~emissions,gases,carbon] gas[NOUN~oil,fuel,electricity] emissions[NOUN~emissions,carbon,greenhouse] | Arg2: the[DET] sea[NOUN~ocean,waters,seas] levels[NOUN~levels,higher,high] kept[VERB~keeping,putting,put] rising[VERB~decline,rising,drop] year[DATE~last,month,years] after[ADP] year[DATE~last,month,years] due[ADP] to[ADP] melting[VERB~melted,melts,melting] polar[ADJ~arctic,antarctic,planet] ice[NOUN~melting,snow,cream] caps[NOUN~caps,blue,salary]
- "after": Arg1: the[DET] sea[NOUN~ocean,waters,seas] levels[NOUN~levels,higher,high] kept[VERB~keeping,putting,put] rising[VERB~decline,rising,drop] year[DATE~last,month,years] after[ADP] year[DATE~last,month,years] due[ADP] to[ADP] melting[VERB~melted,melts,melting] polar[ADJ~arctic,antarctic,planet] ice[NOUN~melting,snow,cream] caps[NOUN~caps,blue,salary] | Arg2: year[DATE~last,month,years]
- "due to": Arg1: the[DET] sea[NOUN~ocean,waters,seas] levels[NOUN~levels,higher,high] kept[VERB~keeping,putting,put] rising[VERB~decline,rising,drop] year[DATE~last,month,years] after[ADP] year[DATE~last,month,years] | Arg2: melting[VERB~melted,melts,melting] polar[ADJ~arctic,antarctic,planet] ice[NOUN~melting,snow,cream] caps[NOUN~caps,blue,salary]
```

## 101095 (ARN) — 1 bağlaç

**D08**

```
- CONCESSION ("even though"): Arg1: "When the new vegetation came in to the centre, he just had to have it" | Arg2: "it cost more than he could afford"
- NEGATION: "not" → pay
```

**D13**

```
- "even though": Arg1: When[SCONJ] the[DET] new[ADJ] vegetation[NOUN] came[VERB] in[ADP] to[ADP] the[DET] centre[NOUN] , he[PRON] just[ADV] had[VERB] to[PART] have[VERB] it[PRON] | Arg2: it[PRON] cost[VERB] more[ADJ] than[SCONJ] he[PRON] could[AUX] afford[VERB]
```

**D14**

```
- "even though": Arg1: When[SCONJ] the[DET] new[ADJ~york,the,as] vegetation[NOUN~forests,habitat,habitats] came[VERB~go,going,coming] in[ADP] to[ADP] the[DET] centre[NOUN~center,centres,centers] , he[PRON] just[ADV] had[VERB] to[PART] have[VERB] it[PRON] | Arg2: it[PRON] cost[VERB~costs,pay,increase] more[ADJ] than[SCONJ] he[PRON] could[AUX] afford[VERB~ca,pay,wo]
```

## 200057 (MOR) — 3 bağlaç

**D08**

```
- TEMPORAL ("afterwards"): Arg1: "A Heifer saw an Ox hard at work harnessed to a plow, and tormented him with reflections on his unhappy fate in being compelled to labor" | Arg2: "Shortly , at the harvest festival, the owner released the Ox from his yoke, but bound the Heifer with cords and led him away to the altar to…"
- CONTRAST ("but"): Arg1: "Shortly afterwards, at the harvest festival, the owner released the Ox from his yoke" | Arg2: "bound the Heifer with cords and led him away to the altar to be slain in honor of the occasion"
- CAUSE ("because"): Arg1: "For this you were allowed to live in idleness" | Arg2: "you were presently to be sacrificed"
```

**D13**

```
- "afterwards": Arg1: A[DET] Heifer[PROPN] saw[VERB] an[DET] Ox[PROPN] hard[ADV] at[ADP] work[NOUN] harnessed[VERB] to[ADP] a[DET] plow[NOUN] , and[CCONJ] tormented[VERB] him[PRON] with[ADP] reflections[NOUN] on[ADP] his[PRON] unhappy[ADJ] fate[NOUN] in[ADP] being[AUX] compelled[VERB] to[ADP] labor[NOUN] | Arg2: Shortly[ADV] afterwards[ADV] , at[ADP] the[DET] harvest[NOUN] festival[NOUN] , the[DET] owner[NOUN] released[VERB] the[DET] Ox[PROPN] from[ADP] his[PRON] yoke[NOUN] , but[CCONJ] bound[VERB] the[DET] Heifer[PERSON] with[ADP] cords[NOUN] and[CCONJ] led[VERB] him[PRON] away[ADV] to[ADP] the[DET] altar[NOUN] to[PART]…
- "but": Arg1: Shortly[ADV] afterwards[ADV] , at[ADP] the[DET] harvest[NOUN] festival[NOUN] , the[DET] owner[NOUN] released[VERB] the[DET] Ox[PROPN] from[ADP] his[PRON] yoke[NOUN] | Arg2: bound[VERB] the[DET] Heifer[PERSON] with[ADP] cords[NOUN] and[CCONJ] led[VERB] him[PRON] away[ADV] to[ADP] the[DET] altar[NOUN] to[PART] be[AUX] slain[VERB] in[ADP] honor[NOUN] of[ADP] the[DET] occasion[NOUN]
- "because": Arg1: For[ADP] this[PRON] you[PRON] were[AUX] allowed[VERB] to[PART] live[VERB] in[ADP] idleness[ADJ] | Arg2: you[PRON] were[AUX] presently[ADV] to[PART] be[AUX] sacrificed[VERB]
```

**D14**

```
- "afterwards": Arg1: A[DET] Heifer[PROPN] saw[VERB~look,you,come] an[DET] Ox[PROPN] hard[ADV] at[ADP] work[NOUN~working,works,well] harnessed[VERB~harnesses,bike,bicycle] to[ADP] a[DET] plow[NOUN~shovel,plows,plowing] , and[CCONJ] tormented[VERB~torments,anguish,loneliness] him[PRON] with[ADP] reflections[NOUN~reflected,reflections,sense] on[ADP] his[PRON] unhappy[ADJ~frustrated,disappointed,dissatisfied] fate[NOUN~unclear,uncertain,future] in[ADP] being[AUX] compelled[VERB~coerce,persuade,authorize] to[ADP] labor[NOUN~labour,unions,employment] | Arg2: Shortly[ADV] afterwards[ADV] , at[ADP] the[DET] harvest[NOUN~harvests,crop,crops] festival[NOUN~festivals,fest,concert] , the[DET] owner[NOUN~owners,manager,owned] released[VERB~released,releasing,releases] the[DET] Ox[PROPN] from[ADP] his[PRON] yoke[NOUN~despotism,tyranny,colonialism] , but[CCONJ] bound[VERB~binds,proteins,molecules] the[DET] Heifer[PERSON] with[ADP] cords[NOUN~spinal,cords,umbilical] and[CCONJ] led[VERB~second,leads,third] him[PRON] away[ADV] to[ADP] the[DET] altar[NOUN~chapel,pulpit,reredos] to[PART]…
- "but": Arg1: Shortly[ADV] afterwards[ADV] , at[ADP] the[DET] harvest[NOUN~harvests,crop,crops] festival[NOUN~festivals,fest,concert] , the[DET] owner[NOUN~owners,manager,owned] released[VERB~released,releasing,releases] the[DET] Ox[PROPN] from[ADP] his[PRON] yoke[NOUN~despotism,tyranny,colonialism] | Arg2: bound[VERB~binds,proteins,molecules] the[DET] Heifer[PERSON] with[ADP] cords[NOUN~spinal,cords,umbilical] and[CCONJ] led[VERB~second,leads,third] him[PRON] away[ADV] to[ADP] the[DET] altar[NOUN~chapel,pulpit,reredos] to[PART] be[AUX] slain[VERB~outrun,apprehend,slays] in[ADP] honor[NOUN~honour,honored,honoring] of[ADP] the[DET] occasion[NOUN~celebrate,celebration,birthday]
- "because": Arg1: For[ADP] this[PRON] you[PRON] were[AUX] allowed[VERB~allowing,allows,allowed] to[PART] live[VERB~living,show,watch] in[ADP] idleness[ADJ~laziness,tedium,conviviality] | Arg2: you[PRON] were[AUX] presently[ADV] to[PART] be[AUX] sacrificed[VERB~sacrificed,sacrifices,god]
```

## 200159 (MOR) — 0 bağlaç

**D08**

```
(no annotations found)
```

**D13**

```
(no annotations found)
```

**D14**

```
(no annotations found)
```

## 200166 (MOR) — 3 bağlaç

**D08**

```
- CONTRAST ("however"): Arg1: "Scorning his fellows, he joined the company of the ravens, having decided to spend his life as a member of their flock" | Arg2: "The ravens, , did not recognize the voice of this bird or his appearance, so they attacked him and drove him away"
- NEGATION: "not" → recognize
- RESULT ("so"): Arg1: "The ravens however did not recognize the voice of this bird his appearance" | Arg2: "they attacked him and drove him away"
- CONTRAST ("But"): Arg1: "Rejected by the ravens, he went back again to the jackdaws" | Arg2: "the jackdaws were angry about his presumptuous behaviour and refused to accept him"
```

**D13**

```
- "however": Arg1: Scorning[VERB] his[PRON] fellows[NOUN] , he[PRON] joined[VERB] the[DET] company[NOUN] of[ADP] the[DET] ravens[NOUN] , having[AUX] decided[VERB] to[PART] spend[VERB] his[PRON] life[NOUN] as[ADP] a[DET] member[NOUN] of[ADP] their[PRON] flock[NOUN] | Arg2: The[DET] ravens[NOUN] , however[ADV] , did[AUX] not[PART] recognize[VERB] the[DET] voice[NOUN] of[ADP] this[DET] bird[NOUN] or[CCONJ] his[PRON] appearance[NOUN] , so[ADV] they[PRON] attacked[VERB] him[PRON] and[CCONJ] drove[VERB] him[PRON] away[ADV]
- "so": Arg1: The[DET] ravens[NOUN] , however[ADV] , did[AUX] not[PART] recognize[VERB] the[DET] voice[NOUN] of[ADP] this[DET] bird[NOUN] or[CCONJ] his[PRON] appearance[NOUN] | Arg2: they[PRON] attacked[VERB] him[PRON] and[CCONJ] drove[VERB] him[PRON] away[ADV]
- "But": Arg1: Rejected[VERB] by[ADP] the[DET] ravens[NOUN] , he[PRON] went[VERB] back[ADV] again[ADV] to[ADP] the[DET] jackdaws[NOUN] | Arg2: the[DET] jackdaws[NOUN] were[AUX] angry[ADJ] about[ADP] his[PRON] presumptuous[ADJ] behaviour[NOUN] and[CCONJ] refused[VERB] to[PART] accept[VERB] him[PRON]
```

**D14**

```
- "however": Arg1: Scorning[VERB~ridicule,derision,heaped] his[PRON] fellows[NOUN~young,former,veteran] , he[PRON] joined[VERB~joining,joined,participate] the[DET] company[NOUN~companies,firm,subsidiary] of[ADP] the[DET] ravens[NOUN~dragon,zebra,symone] , having[AUX] decided[VERB~deciding,decided,agree] to[PART] spend[VERB~spent,spends,paying] his[PRON] life[NOUN~lives,man,well] as[ADP] a[DET] member[NOUN~members,representative,senior] of[ADP] their[PRON] flock[NOUN~flocking,flocked,flocks] | Arg2: The[DET] ravens[NOUN~dragon,zebra,symone] , however[ADV] , did[AUX] not[PART] recognize[VERB~recognise,acknowledge,accept] the[DET] voice[NOUN~voices,sound,tone] of[ADP] this[DET] bird[NOUN~flu,birds,avian] or[CCONJ] his[PRON] appearance[NOUN~appearances,debut,show] , so[ADV] they[PRON] attacked[VERB~attacks,suicide,bombing] him[PRON] and[CCONJ] drove[VERB~drives,push,turn] him[PRON] away[ADV]
- "so": Arg1: The[DET] ravens[NOUN~dragon,zebra,symone] , however[ADV] , did[AUX] not[PART] recognize[VERB~recognise,acknowledge,accept] the[DET] voice[NOUN~voices,sound,tone] of[ADP] this[DET] bird[NOUN~flu,birds,avian] or[CCONJ] his[PRON] appearance[NOUN~appearances,debut,show] | Arg2: they[PRON] attacked[VERB~attacks,suicide,bombing] him[PRON] and[CCONJ] drove[VERB~drives,push,turn] him[PRON] away[ADV]
- "But": Arg1: Rejected[VERB~rejecting,oppose,accept] by[ADP] the[DET] ravens[NOUN~dragon,zebra,symone] , he[PRON] went[VERB~going,come,get] back[ADV] again[ADV] to[ADP] the[DET] jackdaws[NOUN~stegodon,avahi,hellbender] | Arg2: the[DET] jackdaws[NOUN~stegodon,avahi,hellbender] were[AUX] angry[ADJ~furious,outraged,enraged] about[ADP] his[PRON] presumptuous[ADJ~disingenuous,foolhardy,hypocritical] behaviour[NOUN~behavior,behaviors,behaviours] and[CCONJ] refused[VERB~refusing,accept,refused] to[PART] accept[VERB~agree,accepted,reject] him[PRON]
```

## 200224 (MOR) — 3 bağlaç

**D08**

```
- TEMPORAL ("then"): Arg1: "A bull was struggling to squeeze his horns through a narrow entryway, scarcely able to get inside his stable" | Arg2: "A young calf took it upon himself to tell the bull which way he should turn his head"
- TEMPORAL ("since"): Arg1: "I've known how to do this" | Arg2: "before you were born"
- TEMPORAL ("before"): Arg1: "I've known how to do this" | Arg2: "since you were born"
```

**D13**

```
- "then": Arg1: A[DET] bull[NOUN] was[AUX] struggling[VERB] to[PART] squeeze[VERB] his[PRON] horns[NOUN] through[ADP] a[DET] narrow[ADJ] entryway[NOUN] , scarcely[ADV] able[ADJ] to[PART] get[VERB] inside[ADP] his[PRON] stable[ADJ] | Arg2: A[DET] young[ADJ] calf[NOUN] then[ADV] took[VERB] it[PRON] upon[SCONJ] himself[PRON] to[PART] tell[VERB] the[DET] bull[NOUN] which[DET] way[NOUN] he[PRON] should[AUX] turn[VERB] his[PRON] head[NOUN]
- "since": Arg1: I[PRON] 've[AUX] known[VERB] how[SCONJ] to[PART] do[VERB] this[PRON] | Arg2: before[SCONJ] you[PRON] were[AUX] born[VERB]
- "before": Arg1: I[PRON] 've[AUX] known[VERB] how[SCONJ] to[PART] do[VERB] this[PRON] | Arg2: since[SCONJ] before[SCONJ] you[PRON] were[AUX] born[VERB]
```

**D14**

```
- "then": Arg1: A[DET] bull[NOUN~horse,barako,lion] was[AUX] struggling[VERB~struggles,fight,fighting] to[PART] squeeze[VERB~squeezed,crunch,squeezing] his[PRON] horns[NOUN~bass,gyula,horns] through[ADP] a[DET] narrow[ADJ~stretch,flat,broad] entryway[NOUN~entranceway,doorway,vestibule] , scarcely[ADV] able[ADJ~could,make,take] to[PART] get[VERB] inside[ADP] his[PRON] stable[ADJ~stability,healthy,relatively] | Arg2: A[DET] young[ADJ~younger,fellow,man] calf[NOUN~thigh,groin,hamstring] then[ADV] took[VERB~make,give,to] it[PRON] upon[SCONJ] himself[PRON] to[PART] tell[VERB~know,why,ask] the[DET] bull[NOUN~horse,barako,lion] which[DET] way[NOUN~so,we,going] he[PRON] should[AUX] turn[VERB~take,come,could] his[PRON] head[NOUN~heads,headed,chief]
- "since": Arg1: I[PRON] 've[AUX] known[VERB~why,think,n't] how[SCONJ] to[PART] do[VERB] this[PRON] | Arg2: before[SCONJ] you[PRON] were[AUX] born[VERB~bears,wolf,lion]
- "before": Arg1: I[PRON] 've[AUX] known[VERB~why,think,n't] how[SCONJ] to[PART] do[VERB] this[PRON] | Arg2: since[SCONJ] before[SCONJ] you[PRON] were[AUX] born[VERB~bears,wolf,lion]
```

## 200459 (MOR) — 3 bağlaç

**D08**

```
- TEMPORAL ("after"): Arg1: "A wolf followed along without doing them any harm" | Arg2: "a flock of sheep"
- NEGATION: "without" → doing
- NEGATION: "never" → let
- CONTRAST ("But"): Arg1: "At first the shepherd kept his eye on the wolf as a potential enemy to the flock and never let him out of his sight" | Arg2: "as the wolf continued to accompany the shepherd and did not make any kind of attempt to raid the flock, the shepherd eventually began to regard the wolf more…"
- NEGATION: "not" → make
- TEMPORAL ("Then"): Arg1: "as the wolf continued to accompany the shepherd and did not make any kind of attempt to raid the flock, the shepherd eventually began to regard the wolf more…" | Arg2: "when the shepherd happened to have to go to town, he commended the sheep to the wolf in his absence"
```

**D13**

```
- "after": Arg1: A[DET] wolf[PERSON] followed[VERB] along[ADV] after[ADP] a[DET] flock[NOUN] of[ADP] sheep[NOUN] without[ADP] doing[VERB] them[PRON] any[DET] harm[NOUN] | Arg2: a[DET] flock[NOUN] of[ADP] sheep[NOUN]
- "But": Arg1: At[ADP] first[ORDINAL] the[DET] shepherd[NOUN] kept[VERB] his[PRON] eye[NOUN] on[ADP] the[DET] wolf[NOUN] as[ADP] a[DET] potential[ADJ] enemy[NOUN] to[ADP] the[DET] flock[NOUN] and[CCONJ] never[ADV] let[VERB] him[PRON] out[ADP] of[ADP] his[PRON] sight[NOUN] | Arg2: as[SCONJ] the[DET] wolf[NOUN] continued[VERB] to[PART] accompany[VERB] the[DET] shepherd[NOUN] and[CCONJ] did[AUX] not[PART] make[VERB] any[DET] kind[NOUN] of[ADP] attempt[NOUN] to[PART] raid[VERB] the[DET] flock[NOUN] , the[DET] shepherd[NOUN] eventually[ADV] began[VERB] to[PART] regard[VERB] the[DET] wolf[NOUN] more[ADJ]…
- "Then": Arg1: as[SCONJ] the[DET] wolf[NOUN] continued[VERB] to[PART] accompany[VERB] the[DET] shepherd[NOUN] and[CCONJ] did[AUX] not[PART] make[VERB] any[DET] kind[NOUN] of[ADP] attempt[NOUN] to[PART] raid[VERB] the[DET] flock[NOUN] , the[DET] shepherd[NOUN] eventually[ADV] began[VERB] to[PART] regard[VERB] the[DET] wolf[NOUN] more[ADJ]… | Arg2: when[SCONJ] the[DET] shepherd[NOUN] happened[VERB] to[PART] have[VERB] to[PART] go[VERB] to[ADP] town[NOUN] , he[PRON] commended[VERB] the[DET] sheep[NOUN] to[ADP] the[DET] wolf[NOUN] in[ADP] his[PRON] absence[NOUN]
```

**D14**

```
- "after": Arg1: A[DET] wolf[PERSON~bear,hunter,coyote] followed[VERB~take,come,continue] along[ADV] after[ADP] a[DET] flock[NOUN~flocking,flocked,flocks] of[ADP] sheep[NOUN~goats,cattle,cows] without[ADP] doing[VERB] them[PRON] any[DET] harm[NOUN~harming,endanger,harmed] | Arg2: a[DET] flock[NOUN~flocking,flocked,flocks] of[ADP] sheep[NOUN~goats,cattle,cows]
- "But": Arg1: At[ADP] first[ORDINAL] the[DET] shepherd[NOUN~hunter,jarvis,shepherds] kept[VERB~keeping,putting,put] his[PRON] eye[NOUN~eyes,ear,skin] on[ADP] the[DET] wolf[NOUN~bear,hunter,coyote] as[ADP] a[DET] potential[ADJ~possible,possibility,future] enemy[NOUN~enemies,forces,allied] to[ADP] the[DET] flock[NOUN~flocking,flocked,flocks] and[CCONJ] never[ADV] let[VERB~want,you,go] him[PRON] out[ADP] of[ADP] his[PRON] sight[NOUN~moment,moments,seeing] | Arg2: as[SCONJ] the[DET] wolf[NOUN~bear,hunter,coyote] continued[VERB~should,begin,continuing] to[PART] accompany[VERB~accompanying,accompanied,accompanies] the[DET] shepherd[NOUN~hunter,jarvis,shepherds] and[CCONJ] did[AUX] not[PART] make[VERB] any[DET] kind[NOUN~sort,something,really] of[ADP] attempt[NOUN~attempts,failed,attempted] to[PART] raid[VERB~raids,attack,bombing] the[DET] flock[NOUN~flocking,flocked,flocks] , the[DET] shepherd[NOUN~hunter,jarvis,shepherds] eventually[ADV] began[VERB~begun,start,beginning] to[PART] regard[VERB~particular,respect,importance] the[DET] wolf[NOUN~bear,hunter,coyote] more[ADJ]…
- "Then": Arg1: as[SCONJ] the[DET] wolf[NOUN~bear,hunter,coyote] continued[VERB~should,begin,continuing] to[PART] accompany[VERB~accompanying,accompanied,accompanies] the[DET] shepherd[NOUN~hunter,jarvis,shepherds] and[CCONJ] did[AUX] not[PART] make[VERB] any[DET] kind[NOUN~sort,something,really] of[ADP] attempt[NOUN~attempts,failed,attempted] to[PART] raid[VERB~raids,attack,bombing] the[DET] flock[NOUN~flocking,flocked,flocks] , the[DET] shepherd[NOUN~hunter,jarvis,shepherds] eventually[ADV] began[VERB~begun,start,beginning] to[PART] regard[VERB~particular,respect,importance] the[DET] wolf[NOUN~bear,hunter,coyote] more[ADJ]… | Arg2: when[SCONJ] the[DET] shepherd[NOUN~hunter,jarvis,shepherds] happened[VERB~happens,happening,happened] to[PART] have[VERB] to[PART] go[VERB] to[ADP] town[NOUN~village,city,near] , he[PRON] commended[VERB~applaud,congratulate,implore] the[DET] sheep[NOUN~goats,cattle,cows] to[ADP] the[DET] wolf[NOUN~bear,hunter,coyote] in[ADP] his[PRON] absence[NOUN~despite,due,lack]
```

## 200464 (MOR) — 1 bağlaç

**D08**

```
- NEGATION: "not" → hold
- CONTRAST ("on the other hand"): Arg1: "The raven said to the swallow, 'Your beauty is seen only in the springtime, and when winter comes it cannot hold out against the cold" | Arg2: "My physique, , holds up admirably both during the cold of winter and the summer heat"
```

**D13**

```
- "on the other hand": Arg1: The[DET] raven[NOUN] said[VERB] to[ADP] the[DET] swallow[NOUN] , ' Your[PRON] beauty[NOUN] is[AUX] seen[VERB] only[ADV] in[ADP] the[DET] springtime[NOUN] , and[CCONJ] when[SCONJ] winter[DATE] comes[VERB] it[PRON] can[AUX] not[PART] hold[VERB] out[ADP] against[ADP] the[DET] cold[NOUN] | Arg2: My[PRON] physique[NOUN] , on[ADP] the[DET] other[ADJ] hand[NOUN] , holds[VERB] up[ADP] admirably[ADV] both[PRON] during[ADP] the[DET] cold[NOUN] of[ADP] winter[DATE] and[CCONJ] the[DET] summer[DATE] heat[NOUN]
```

**D14**

```
- "on the other hand": Arg1: The[DET] raven[NOUN~dragon,zebra,symone] said[VERB~believe,why,n't] to[ADP] the[DET] swallow[NOUN~pill,swallowed,bite] , ' Your[PRON] beauty[NOUN~beautiful,fashion,glamour] is[AUX] seen[VERB~look,you,come] only[ADV] in[ADP] the[DET] springtime[NOUN~summertime,wintertime,autumnal] , and[CCONJ] when[SCONJ] winter[DATE~summer,spring,autumn] comes[VERB~go,going,coming] it[PRON] can[AUX] not[PART] hold[VERB~take,will,held] out[ADP] against[ADP] the[DET] cold[NOUN~warm,dry,hot] | Arg2: My[PRON] physique[NOUN~physiques,muscular,chimie] , on[ADP] the[DET] other[ADJ] hand[NOUN~hands,put,instead] , holds[VERB~take,will,held] up[ADP] admirably[ADV] both[PRON] during[ADP] the[DET] cold[NOUN~warm,dry,hot] of[ADP] winter[DATE~summer,spring,autumn] and[CCONJ] the[DET] summer[DATE~winter,spring,autumn] heat[NOUN~temperature,hot,water]
```

## 200470 (MOR) — 2 bağlaç

**D08**

```
- CONDITION ("if"): Arg1: "Hey you, , I will pelt you with stones" | Arg2: "you don't make this ship go any faster"
- NEGATION: "n't" → make
- TEMPORAL ("then"): Arg1: "As the sailors were rowing less strenuously on account of the weather, the man said to them, 'Hey you, if you don't make this ship…" | Arg2: "One of the sailors said to the man, 'I just wish we were somewhere where you could find stones to throw"
```

**D13**

```
- "if": Arg1: Hey[INTJ] you[PRON] , if[SCONJ] you[PRON] do[AUX] n't[PART] make[VERB] this[DET] ship[NOUN] go[VERB] any[ADV] faster[ADV] , I[PRON] will[AUX] pelt[VERB] you[PRON] with[ADP] stones[NOUN] | Arg2: you[PRON] do[AUX] n't[PART] make[VERB] this[DET] ship[NOUN] go[VERB] any[ADV] faster[ADV]
- "then": Arg1: As[SCONJ] the[DET] sailors[NOUN] were[AUX] rowing[VERB] less[ADV] strenuously[ADV] on[ADP] account[NOUN] of[ADP] the[DET] weather[NOUN] , the[DET] man[NOUN] said[VERB] to[ADP] them[PRON] , ' Hey[INTJ] you[PRON] , if[SCONJ] you[PRON] do[AUX] n't[PART] make[VERB] this[DET] ship[NOUN]… | Arg2: One[CARDINAL] of[ADP] the[DET] sailors[NOUN] then[ADV] said[VERB] to[ADP] the[DET] man[NOUN] , ' I[PRON] just[ADV] wish[VERB] we[PRON] were[AUX] somewhere[ADV] where[SCONJ] you[PRON] could[AUX] find[VERB] stones[NOUN] to[PART] throw[VERB]
```

**D14**

```
- "if": Arg1: Hey[INTJ] you[PRON] , if[SCONJ] you[PRON] do[AUX] n't[PART] make[VERB] this[DET] ship[NOUN~vessel,ships,boat] go[VERB] any[ADV] faster[ADV] , I[PRON] will[AUX] pelt[VERB~mortensen,fick,huard] you[PRON] with[ADP] stones[NOUN~brick,wood,stones] | Arg2: you[PRON] do[AUX] n't[PART] make[VERB] this[DET] ship[NOUN~vessel,ships,boat] go[VERB] any[ADV] faster[ADV]
- "then": Arg1: As[SCONJ] the[DET] sailors[NOUN~sailors,senshi,diver] were[AUX] rowing[VERB~fifth,fourth,third] less[ADV] strenuously[ADV] on[ADP] account[NOUN~accounts,according,personal] of[ADP] the[DET] weather[NOUN~conditions,rain,temperatures] , the[DET] man[NOUN~woman,boy,one] said[VERB~believe,why,n't] to[ADP] them[PRON] , ' Hey[INTJ] you[PRON] , if[SCONJ] you[PRON] do[AUX] n't[PART] make[VERB] this[DET] ship[NOUN~vessel,ships,boat]… | Arg2: One[CARDINAL] of[ADP] the[DET] sailors[NOUN~sailors,senshi,diver] then[ADV] said[VERB~believe,why,n't] to[ADP] the[DET] man[NOUN~woman,boy,one] , ' I[PRON] just[ADV] wish[VERB~wishes,want,wished] we[PRON] were[AUX] somewhere[ADV] where[SCONJ] you[PRON] could[AUX] find[VERB~get,able,come] stones[NOUN~brick,wood,stones] to[PART] throw[VERB~throws,throwing,threw]
```

## 200473 (MOR) — 2 bağlaç

**D08**

```
- TEMPORAL ("Then"): Arg1: "A shepherd found a little wolf cub and raised it" | Arg2: "when the cub was bigger he taught it to steal from his neighbours' flocks"
- TEMPORAL ("Once"): Arg1: "the wolf said to the shepherd, 'Now that you have shown me how to steal, take care that many of your own sheep don't go missing" | Arg2: "he had learned how to do this"
- NEGATION: "n't" → go
```

**D13**

```
- "Then": Arg1: A[DET] shepherd[NOUN] found[VERB] a[DET] little[ADJ] wolf[PERSON] cub[NOUN] and[CCONJ] raised[VERB] it[PRON] | Arg2: when[SCONJ] the[DET] cub[NOUN] was[AUX] bigger[ADJ] he[PRON] taught[VERB] it[PRON] to[PART] steal[VERB] from[ADP] his[PRON] neighbours[NOUN] ' flocks[NOUN]
- "Once": Arg1: the[DET] wolf[PERSON] said[VERB] to[ADP] the[DET] shepherd[NOUN] , ' Now[ADV] that[SCONJ] you[PRON] have[AUX] shown[VERB] me[PRON] how[SCONJ] to[PART] steal[VERB] , take[VERB] care[NOUN] that[SCONJ] many[ADJ] of[ADP] your[PRON] own[ADJ] sheep[NOUN] do[AUX] n't[PART] go[VERB] missing[VERB] | Arg2: he[PRON] had[AUX] learned[VERB] how[SCONJ] to[PART] do[VERB] this[PRON]
```

**D14**

```
- "Then": Arg1: A[DET] shepherd[NOUN~hunter,jarvis,shepherds] found[VERB~get,able,come] a[DET] little[ADJ~much,bit,too] wolf[PERSON~bear,hunter,coyote] cub[NOUN~panda,lioness,orca] and[CCONJ] raised[VERB~raised,raising,reduce] it[PRON] | Arg2: when[SCONJ] the[DET] cub[NOUN~panda,lioness,orca] was[AUX] bigger[ADJ~huge,like,bigger] he[PRON] taught[VERB~learn,taught,teaching] it[PRON] to[PART] steal[VERB~stole,grab,stealing] from[ADP] his[PRON] neighbours[NOUN~neighbor,neighbours,neighbors] ' flocks[NOUN~flocking,flocked,flocks]
- "Once": Arg1: the[DET] wolf[PERSON~bear,hunter,coyote] said[VERB~believe,why,n't] to[ADP] the[DET] shepherd[NOUN~hunter,jarvis,shepherds] , ' Now[ADV] that[SCONJ] you[PRON] have[AUX] shown[VERB~shows,television,shown] me[PRON] how[SCONJ] to[PART] steal[VERB~stole,grab,stealing] , take[VERB] care[NOUN~health,healthcare,medical] that[SCONJ] many[ADJ] of[ADP] your[PRON] own[ADJ] sheep[NOUN~goats,cattle,cows] do[AUX] n't[PART] go[VERB] missing[VERB~play,missed,she] | Arg2: he[PRON] had[AUX] learned[VERB~understand,learned,teach] how[SCONJ] to[PART] do[VERB] this[PRON]
```

## 200558 (MOR) — 0 bağlaç

**D08**

```
- NEGATION: "without" → me
```

**D13**

```
(no annotations found)
```

**D14**

```
(no annotations found)
```

## 200580 (MOR) — 5 bağlaç

**D08**

```
- NEGATION: "not" → in
- NEGATION: "nor" → said
- CONDITION ("if"): Arg1: "let us fight and see who will conquer" | Arg2: "you doubt it"
- TEMPORAL ("until"): Arg1: "While trying to crush him, the Lion tore himself with his claws" | Arg2: "he punished himself severely"
- RESULT ("thus"): Arg1: "While trying to crush him, the Lion tore himself with his claws, until he punished himself severely" | Arg2: "The Gnat prevailed over the Lion, and, buzzing about in a song of triumph, flew away"
- CONTRAST ("But"): Arg1: "The Gnat thus prevailed over the Lion, and, buzzing about in a song of triumph, flew away" | Arg2: "shortly afterwards he became entangled in the meshes of a cobweb and was eaten by a spider"
- TEMPORAL ("afterwards"): Arg1: "The Gnat thus prevailed over the Lion, and, buzzing about in a song of triumph, flew away" | Arg2: "shortly he became entangled in the meshes of a cobweb and was eaten by a spider"
```

**D13**

```
- "if": Arg1: let[VERB] us[PRON] fight[VERB] and[CCONJ] see[VERB] who[PRON] will[AUX] conquer[VERB] | Arg2: you[PRON] doubt[VERB] it[PRON]
- "until": Arg1: While[SCONJ] trying[VERB] to[PART] crush[VERB] him[PRON] , the[DET] Lion[ORG] tore[VERB] himself[PRON] with[ADP] his[PRON] claws[NOUN] | Arg2: he[PRON] punished[VERB] himself[PRON] severely[ADV]
- "thus": Arg1: While[SCONJ] trying[VERB] to[PART] crush[VERB] him[PRON] , the[DET] Lion[ORG] tore[VERB] himself[PRON] with[ADP] his[PRON] claws[NOUN] , until[SCONJ] he[PRON] punished[VERB] himself[PRON] severely[ADV] | Arg2: The[DET] Gnat[PROPN] thus[ADV] prevailed[VERB] over[ADP] the[DET] Lion[ORG] , and[CCONJ] , buzzing[VERB] about[ADP] in[ADP] a[DET] song[NOUN] of[ADP] triumph[NOUN] , flew[VERB] away[ADV]
- "But": Arg1: The[DET] Gnat[PROPN] thus[ADV] prevailed[VERB] over[ADP] the[DET] Lion[ORG] , and[CCONJ] , buzzing[VERB] about[ADP] in[ADP] a[DET] song[NOUN] of[ADP] triumph[NOUN] , flew[VERB] away[ADV] | Arg2: shortly[ADV] afterwards[ADV] he[PRON] became[VERB] entangled[VERB] in[ADP] the[DET] meshes[NOUN] of[ADP] a[DET] cobweb[NOUN] and[CCONJ] was[AUX] eaten[VERB] by[ADP] a[DET] spider[NOUN]
- "afterwards": Arg1: The[DET] Gnat[PROPN] thus[ADV] prevailed[VERB] over[ADP] the[DET] Lion[ORG] , and[CCONJ] , buzzing[VERB] about[ADP] in[ADP] a[DET] song[NOUN] of[ADP] triumph[NOUN] , flew[VERB] away[ADV] | Arg2: shortly[ADV] afterwards[ADV] he[PRON] became[VERB] entangled[VERB] in[ADP] the[DET] meshes[NOUN] of[ADP] a[DET] cobweb[NOUN] and[CCONJ] was[AUX] eaten[VERB] by[ADP] a[DET] spider[NOUN]
```

**D14**

```
- "if": Arg1: let[VERB~want,you,go] us[PRON] fight[VERB~fights,fighting,struggle] and[CCONJ] see[VERB] who[PRON] will[AUX] conquer[VERB~conquered,conquering,liberate] | Arg2: you[PRON] doubt[VERB~doubts,believe,certainly] it[PRON]
- "until": Arg1: While[SCONJ] trying[VERB~trying,take,to] to[PART] crush[VERB~quell,bloody,crackdown] him[PRON] , the[DET] Lion[ORG] tore[VERB~bullets,teargas,disperse] himself[PRON] with[ADP] his[PRON] claws[NOUN~claws,tooth,bite] | Arg2: he[PRON] punished[VERB~prosecute,penalize,deter] himself[PRON] severely[ADV]
- "thus": Arg1: While[SCONJ] trying[VERB~trying,take,to] to[PART] crush[VERB~quell,bloody,crackdown] him[PRON] , the[DET] Lion[ORG] tore[VERB~bullets,teargas,disperse] himself[PRON] with[ADP] his[PRON] claws[NOUN~claws,tooth,bite] , until[SCONJ] he[PRON] punished[VERB~prosecute,penalize,deter] himself[PRON] severely[ADV] | Arg2: The[DET] Gnat[PROPN] thus[ADV] prevailed[VERB~prevails,prevailed,persist] over[ADP] the[DET] Lion[ORG] , and[CCONJ] , buzzing[VERB~hype,excitement,splash] about[ADP] in[ADP] a[DET] song[NOUN~album,songs,soundtrack] of[ADP] triumph[NOUN~victory,win,glory] , flew[VERB~flying,flies,flew] away[ADV]
- "But": Arg1: The[DET] Gnat[PROPN] thus[ADV] prevailed[VERB~prevails,prevailed,persist] over[ADP] the[DET] Lion[ORG] , and[CCONJ] , buzzing[VERB~hype,excitement,splash] about[ADP] in[ADP] a[DET] song[NOUN~album,songs,soundtrack] of[ADP] triumph[NOUN~victory,win,glory] , flew[VERB~flying,flies,flew] away[ADV] | Arg2: shortly[ADV] afterwards[ADV] he[PRON] became[VERB] entangled[VERB~ensnare,overtax,harrass] in[ADP] the[DET] meshes[NOUN~fabric,wire,sieve] of[ADP] a[DET] cobweb[NOUN~gnarly,spidery,tangle] and[CCONJ] was[AUX] eaten[VERB~eating,eaten,ate] by[ADP] a[DET] spider[NOUN~spiders,snake,cat]
- "afterwards": Arg1: The[DET] Gnat[PROPN] thus[ADV] prevailed[VERB~prevails,prevailed,persist] over[ADP] the[DET] Lion[ORG] , and[CCONJ] , buzzing[VERB~hype,excitement,splash] about[ADP] in[ADP] a[DET] song[NOUN~album,songs,soundtrack] of[ADP] triumph[NOUN~victory,win,glory] , flew[VERB~flying,flies,flew] away[ADV] | Arg2: shortly[ADV] afterwards[ADV] he[PRON] became[VERB] entangled[VERB~ensnare,overtax,harrass] in[ADP] the[DET] meshes[NOUN~fabric,wire,sieve] of[ADP] a[DET] cobweb[NOUN~gnarly,spidery,tangle] and[CCONJ] was[AUX] eaten[VERB~eating,eaten,ate] by[ADP] a[DET] spider[NOUN~spiders,snake,cat]
```

## 200623 (MOR) — 0 bağlaç

**D08**

```
(no annotations found)
```

**D13**

```
(no annotations found)
```

**D14**

```
(no annotations found)
```

## 200695 (MOR) — 6 bağlaç

**D08**

```
- NEGATION: "never" → tasted
- CONTRAST ("But"): Arg1: "You've never tasted such a treat in your life" | Arg2: "I'm all spoiled and rotten, and a bite of my flesh would poison you"
- TEMPORAL ("after"): Arg1: "chased" | Arg2: "the Hare"
- CONTRAST ("but"): Arg1: "The Dog immediately left the Fox and chased after the Hare" | Arg2: "she was too quick for him"
- NEGATION: "n't" → catch
- TEMPORAL ("later"): Arg1: "The Hare had overheard what happened" | Arg2: "when she met the Fox a few days"
- CONDITION ("if"): Arg1: "what would you have done if I had spoken badly" | Arg2: "you are upset that I spoke well of you"
- CONDITION ("if"): Arg1: "if you are upset that I spoke well of you, what would you have done" | Arg2: "I had spoken badly"
```

**D13**

```
- "But": Arg1: You[PRON] 've[AUX] never[ADV] tasted[VERB] such[DET] a[DET] treat[NOUN] in[ADP] your[PRON] life[NOUN] | Arg2: I[PRON] 'm[AUX] all[PRON] spoiled[ADJ] and[CCONJ] rotten[ADJ] , and[CCONJ] a[DET] bite[NOUN] of[ADP] my[PRON] flesh[NOUN] would[AUX] poison[VERB] you[PRON]
- "after": Arg1: chased[VERB] | Arg2: the[DET] Hare[ORG]
- "but": Arg1: The[DET] Dog[PROPN] immediately[ADV] left[VERB] the[DET] Fox[ORG] and[CCONJ] chased[VERB] after[ADP] the[DET] Hare[ORG] | Arg2: she[PRON] was[AUX] too[ADV] quick[ADJ] for[ADP] him[PRON]
- "later": Arg1: The[DET] Hare[ORG] had[AUX] overheard[VERB] what[PRON] happened[VERB] | Arg2: when[SCONJ] she[PRON] met[VERB] the[DET] Fox[ORG] a[DATE] few[DATE] days[DATE]
- "if": Arg1: what[PRON] would[AUX] you[PRON] have[AUX] done[VERB] if[SCONJ] I[PRON] had[AUX] spoken[VERB] badly[ADV] | Arg2: you[PRON] are[AUX] upset[ADJ] that[SCONJ] I[PRON] spoke[VERB] well[ADV] of[ADP] you[PRON]
- "if": Arg1: if[SCONJ] you[PRON] are[AUX] upset[ADJ] that[SCONJ] I[PRON] spoke[VERB] well[ADV] of[ADP] you[PRON] , what[PRON] would[AUX] you[PRON] have[AUX] done[VERB] | Arg2: I[PRON] had[AUX] spoken[VERB] badly[ADV]
```

**D14**

```
- "But": Arg1: You[PRON] 've[AUX] never[ADV] tasted[VERB~flavor,tastes,mix] such[DET] a[DET] treat[NOUN~treating,patients,treated] in[ADP] your[PRON] life[NOUN~lives,man,well] | Arg2: I[PRON] 'm[AUX] all[PRON] spoiled[ADJ~spoilt,spoiling,pampered] and[CCONJ] rotten[ADJ~aggregator,tomatoes,metacritic] , and[CCONJ] a[DET] bite[NOUN~bites,tick,biting] of[ADP] my[PRON] flesh[NOUN~skin,rotting,bones] would[AUX] poison[VERB~poisonous,cyanide,poisoned] you[PRON]
- "after": Arg1: chased[VERB~morgan,stanley,lynch] | Arg2: the[DET] Hare[ORG]
- "but": Arg1: The[DET] Dog[PROPN] immediately[ADV] left[VERB~stay,return,take] the[DET] Fox[ORG] and[CCONJ] chased[VERB~morgan,stanley,lynch] after[ADP] the[DET] Hare[ORG] | Arg2: she[PRON] was[AUX] too[ADV] quick[ADJ~easy,swift,fast] for[ADP] him[PRON]
- "later": Arg1: The[DET] Hare[ORG] had[AUX] overheard[VERB~overhearing,overheard,overhears] what[PRON] happened[VERB~happens,happening,happened] | Arg2: when[SCONJ] she[PRON] met[VERB~met,meeting,next] the[DET] Fox[ORG] a[DATE] few[DATE] days[DATE~days,week,next]
- "if": Arg1: what[PRON] would[AUX] you[PRON] have[AUX] done[VERB] if[SCONJ] I[PRON] had[AUX] spoken[VERB~spoke,speaking,spoken] badly[ADV] | Arg2: you[PRON] are[AUX] upset[ADJ~stunned,beat,losing] that[SCONJ] I[PRON] spoke[VERB~spoke,speaking,spoken] well[ADV] of[ADP] you[PRON]
- "if": Arg1: if[SCONJ] you[PRON] are[AUX] upset[ADJ~stunned,beat,losing] that[SCONJ] I[PRON] spoke[VERB~spoke,speaking,spoken] well[ADV] of[ADP] you[PRON] , what[PRON] would[AUX] you[PRON] have[AUX] done[VERB] | Arg2: I[PRON] had[AUX] spoken[VERB~spoke,speaking,spoken] badly[ADV]
```

## 300035 (ANB) — 3 bağlaç

**D08**

```
- RESULT ("so"): Arg1: "Lately, there's been a new utensil in the market that's been getting quite a buzz; it's sleek, multifunctional, and apparently worth the hefty…" | Arg2: "Even , I'm not tempted"
- NEGATION: "not" → tempted
- NEGATION: "nothing" → replace
- CONTRAST ("but"): Arg1: "The new utensil may have the latest features" | Arg2: "it does not have the countless memories attached to it"
- NEGATION: "not" → have
- NEGATION: "not" → be
- CONTRAST ("but"): Arg1: "Yes, my pan may be old, it may not be the shiniest, or have the latest features" | Arg2: "it's dependable"
```

**D13**

```
- "so": Arg1: Lately[ADV] , there[PRON] 's[VERB] been[AUX] a[DET] new[ADJ] utensil[NOUN] in[ADP] the[DET] market[NOUN] that[PRON] 's[AUX] been[AUX] getting[VERB] quite[DET] a[DET] buzz[NOUN] ; it[PRON] 's[AUX] sleek[ADJ] , multifunctional[ADJ] , and[CCONJ] apparently[ADV] worth[ADJ] the[DET] hefty[ADJ]… | Arg2: Even[ADV] so[ADV] , I[PRON] 'm[AUX] not[PART] tempted[VERB]
- "but": Arg1: The[DET] new[ADJ] utensil[PROPN] may[AUX] have[VERB] the[DET] latest[ADJ] features[NOUN] | Arg2: it[PRON] does[AUX] not[PART] have[VERB] the[DET] countless[ADJ] memories[NOUN] attached[VERB] to[ADP] it[PRON]
- "but": Arg1: Yes[INTJ] , my[PRON] pan[NOUN] may[AUX] be[AUX] old[ADJ] , it[PRON] may[AUX] not[PART] be[AUX] the[DET] shiniest[ADJ] , or[CCONJ] have[VERB] the[DET] latest[ADJ] features[NOUN] | Arg2: it[PRON] 's[AUX] dependable[ADJ]
```

**D14**

```
- "so": Arg1: Lately[ADV] , there[PRON] 's[VERB] been[AUX] a[DET] new[ADJ~york,the,as] utensil[NOUN~utensils,countertop,thickener] in[ADP] the[DET] market[NOUN~markets,stock,prices] that[PRON] 's[AUX] been[AUX] getting[VERB~getting,n't,you] quite[DET] a[DET] buzz[NOUN~hype,excitement,splash] ; it[PRON] 's[AUX] sleek[ADJ~stylish,boxy,elegant] , multifunctional[ADJ~multi-functional,multipurpose,multi-purpose] , and[CCONJ] apparently[ADV] worth[ADJ~$,dollars,million] the[DET] hefty[ADJ~pay,bonuses,fines]… | Arg2: Even[ADV] so[ADV] , I[PRON] 'm[AUX] not[PART] tempted[VERB~entice,frighten,unnerve]
- "but": Arg1: The[DET] new[ADJ~york,the,as] utensil[PROPN] may[AUX] have[VERB] the[DET] latest[ADJ~early,earlier,after] features[NOUN~features,featured,featuring] | Arg2: it[PRON] does[AUX] not[PART] have[VERB] the[DET] countless[ADJ~innumerable,numerous,dozens] memories[NOUN~memories,disk,computer] attached[VERB~attaching,attached,activate] to[ADP] it[PRON]
- "but": Arg1: Yes[INTJ] , my[PRON] pan[NOUN~frying,roasting,pour] may[AUX] be[AUX] old[ADJ~man,22-year,19-year] , it[PRON] may[AUX] not[PART] be[AUX] the[DET] shiniest[ADJ~sleek,metallic,pink] , or[CCONJ] have[VERB] the[DET] latest[ADJ~early,earlier,after] features[NOUN~features,featured,featuring] | Arg2: it[PRON] 's[AUX] dependable[ADJ~reliable,trustworthy,unreliable]
```

## 300047 (ANB) — 2 bağlaç

**D08**

```
- TEMPORAL ("After"): Arg1: "this was the one he'd been waiting for - a straight flush in spades" | Arg2: "hours of mediocre hands"
- NEGATION: "without" → hesitation
- NEGATION: "never" → wavering
- TEMPORAL ("after"): Arg1: "Round , he kept calling, his pile of chips dwindling steadily" | Arg2: "round"
```

**D13**

```
- "After": Arg1: this[PRON] was[AUX] the[DET] one[NOUN] he[PRON] 'd[AUX] been[AUX] waiting[VERB] for[ADP] - a[DET] straight[ADJ] flush[NOUN] in[ADP] spades[NOUN] | Arg2: hours[TIME] of[ADP] mediocre[ADJ] hands[NOUN]
- "after": Arg1: Round[ADV] after[ADP] round[ADV] , he[PRON] kept[VERB] calling[VERB] , his[PRON] pile[NOUN] of[ADP] chips[NOUN] dwindling[VERB] steadily[ADV] | Arg2: round[ADV]
```

**D14**

```
- "After": Arg1: this[PRON] was[AUX] the[DET] one[NOUN] he[PRON] 'd[AUX] been[AUX] waiting[VERB~waiting,'ll,go] for[ADP] - a[DET] straight[ADJ~consecutive,fourth,seventh] flush[NOUN~pockets,flushed,wipe] in[ADP] spades[NOUN~mulligan,moloney,hoes] | Arg2: hours[TIME~hours,minutes,day] of[ADP] mediocre[ADJ~respectable,lousy,subpar] hands[NOUN~hands,put,instead]
- "after": Arg1: Round[ADV] after[ADP] round[ADV] , he[PRON] kept[VERB~keeping,putting,put] calling[VERB~calls,calling,ask] , his[PRON] pile[NOUN~piles,piled,heap] of[ADP] chips[NOUN~chips,semiconductor,intel] dwindling[VERB~skyrocket,dwindled,plummet] steadily[ADV] | Arg2: round[ADV]
```

## 300063 (ANB) — 3 bağlaç

**D08**

```
- NEGATION: "n't" → afford
- TEMPORAL ("while"): Arg1: "One day, , she disappeared into her house and came back out holding a vintage burgundy gown that she had worn in the 80s" | Arg2: "I was complaining about my predicament to my neighbor"
- NEGATION: "n't" → was
- CONTRAST ("But"): Arg1: "Moreover, the color was a shade or two darker than I normally preferred" | Arg2: "hey, it was free, and I'm broke right now, a consequence of losing my job due to company downsizing"
- NEGATION: "n't" → help
- CONTRAST ("but"): Arg1: "As I danced the night away, I couldn't help" | Arg2: "smile"
- NEGATION: "not" → is
```

**D13**

```
- "while": Arg1: One[DATE] day[DATE] , while[SCONJ] I[PRON] was[AUX] complaining[VERB] about[ADP] my[PRON] predicament[NOUN] to[ADP] my[PRON] neighbor[NOUN] , she[PRON] disappeared[VERB] into[ADP] her[PRON] house[NOUN] and[CCONJ] came[VERB] back[ADV] out[ADP] holding[VERB] a[DET] vintage[ADJ] burgundy[ADJ] gown[NOUN] that[PRON] she[PRON] had[AUX] worn[VERB] in[ADP] the[DET] 80s[DATE] | Arg2: I[PRON] was[AUX] complaining[VERB] about[ADP] my[PRON] predicament[NOUN] to[ADP] my[PRON] neighbor[NOUN]
- "But": Arg1: Moreover[ADV] , the[DET] color[NOUN] was[AUX] a[DET] shade[NOUN] or[CCONJ] two[CARDINAL] darker[ADJ] than[SCONJ] I[PRON] normally[ADV] preferred[VERB] | Arg2: hey[INTJ] , it[PRON] was[AUX] free[ADJ] , and[CCONJ] I[PRON] 'm[AUX] broke[VERB] right[ADV] now[ADV] , a[DET] consequence[NOUN] of[ADP] losing[VERB] my[PRON] job[NOUN] due[ADP] to[ADP] company[NOUN] downsizing[VERB]
- "but": Arg1: As[SCONJ] I[PRON] danced[VERB] the[DET] night[NOUN] away[ADV] , I[PRON] could[AUX] n't[PART] help[VERB] | Arg2: smile[VERB]
```

**D14**

```
- "while": Arg1: One[DATE] day[DATE~days,week,next] , while[SCONJ] I[PRON] was[AUX] complaining[VERB~complained,complaining,worry] about[ADP] my[PRON] predicament[NOUN~dilemma,quandary,conundrum] to[ADP] my[PRON] neighbor[NOUN~neighbour,neighbors,neighbours] , she[PRON] disappeared[VERB~vanish,fade,disappearing] into[ADP] her[PRON] house[NOUN~office,senate,room] and[CCONJ] came[VERB~go,going,coming] back[ADV] out[ADP] holding[VERB~take,will,held] a[DET] vintage[ADJ~antique,collection,handmade] burgundy[ADJ~alsace,provence,aquitaine] gown[NOUN~gowns,dresses,dress] that[PRON] she[PRON] had[AUX] worn[VERB~wearing,wore,dress] in[ADP] the[DET] 80s[DATE~60,70,75] | Arg2: I[PRON] was[AUX] complaining[VERB~complained,complaining,worry] about[ADP] my[PRON] predicament[NOUN~dilemma,quandary,conundrum] to[ADP] my[PRON] neighbor[NOUN~neighbour,neighbors,neighbours]
- "But": Arg1: Moreover[ADV] , the[DET] color[NOUN~colour,colors,colored] was[AUX] a[DET] shade[NOUN~shades,foliage,bright] or[CCONJ] two[CARDINAL] darker[ADJ~bright,gray,black] than[SCONJ] I[PRON] normally[ADV] preferred[VERB~tend,preferring,want] | Arg2: hey[INTJ] , it[PRON] was[AUX] free[ADJ~through,without,allowed] , and[CCONJ] I[PRON] 'm[AUX] broke[VERB~breaking,set,broke] right[ADV] now[ADV] , a[DET] consequence[NOUN~consequences,result,inevitable] of[ADP] losing[VERB~losing,lost,chance] my[PRON] job[NOUN~jobs,better,doing] due[ADP] to[ADP] company[NOUN~companies,firm,subsidiary] downsizing[VERB~reorganize,reconfigure,outsource]
- "but": Arg1: As[SCONJ] I[PRON] danced[VERB~dancing,music,dances] the[DET] night[NOUN~evening,morning,day] away[ADV] , I[PRON] could[AUX] n't[PART] help[VERB~helping,to,bring] | Arg2: smile[VERB~grin,smiles,eyes]
```

## 300080 (ANB) — 5 bağlaç

**D08**

```
- CAUSE ("since"): Arg1: "James had been smoking for the last fifteen years" | Arg2: "ever he was a young, rebellious teenager"
- CONTRAST ("but"): Arg1: "He tried numerous times to quit smoking" | Arg2: "each attempt ended with him lighting another cigarette"
- CONTRAST ("But"): Arg1: "He tried numerous times to quit smoking, but each attempt ended with him lighting another cigarette" | Arg2: "this time was different; James was determined"
- TEMPORAL ("then"): Arg1: "It was" | Arg2: "he knew he had to make a change"
- NEGATION: "n't" → want
- CONTRAST ("but"): Arg1: "It was the first day of a tough journey, filled with withdrawal symptoms and endless cravings" | Arg2: "James was ready"
```

**D13**

```
- "since": Arg1: James[PERSON] had[AUX] been[AUX] smoking[VERB] for[ADP] the[DATE] last[DATE] fifteen[DATE] years[DATE] | Arg2: ever[ADV] since[SCONJ] he[PRON] was[AUX] a[DET] young[ADJ] , rebellious[ADJ] teenager[NOUN]
- "but": Arg1: He[PRON] tried[VERB] numerous[ADJ] times[NOUN] to[PART] quit[VERB] smoking[NOUN] | Arg2: each[DET] attempt[NOUN] ended[VERB] with[ADP] him[PRON] lighting[VERB] another[DET] cigarette[NOUN]
- "But": Arg1: He[PRON] tried[VERB] numerous[ADJ] times[NOUN] to[PART] quit[VERB] smoking[NOUN] , but[CCONJ] each[DET] attempt[NOUN] ended[VERB] with[ADP] him[PRON] lighting[VERB] another[DET] cigarette[NOUN] | Arg2: this[DET] time[NOUN] was[AUX] different[ADJ] ; James[PERSON] was[AUX] determined[VERB]
- "then": Arg1: It[PRON] was[AUX] | Arg2: he[PRON] knew[VERB] he[PRON] had[VERB] to[PART] make[VERB] a[DET] change[NOUN]
- "but": Arg1: It[PRON] was[AUX] the[DATE] first[DATE] day[DATE] of[ADP] a[DET] tough[ADJ] journey[NOUN] , filled[VERB] with[ADP] withdrawal[NOUN] symptoms[NOUN] and[CCONJ] endless[ADJ] cravings[NOUN] | Arg2: James[PERSON] was[AUX] ready[ADJ]
```

**D14**

```
- "since": Arg1: James[PERSON] had[AUX] been[AUX] smoking[VERB~burning,fumes,dust] for[ADP] the[DATE] last[DATE] fifteen[DATE] years[DATE~last,month,years] | Arg2: ever[ADV] since[SCONJ] he[PRON] was[AUX] a[DET] young[ADJ~younger,fellow,man] , rebellious[ADJ~headstrong,vengeful,disaffected] teenager[NOUN~ager,youngster,teenage]
- "but": Arg1: He[PRON] tried[VERB~trying,take,to] numerous[ADJ~several,various,many] times[NOUN~when,this,before] to[PART] quit[VERB~quitting,resign,resigned] smoking[NOUN~smokers,cigarette,alcohol] | Arg2: each[DET] attempt[NOUN~attempts,failed,attempted] ended[VERB~start,beginning,ending] with[ADP] him[PRON] lighting[VERB~dark,bright,lights] another[DET] cigarette[NOUN~cigarettes,tobacco,smoking]
- "But": Arg1: He[PRON] tried[VERB~trying,take,to] numerous[ADJ~several,various,many] times[NOUN~when,this,before] to[PART] quit[VERB~quitting,resign,resigned] smoking[NOUN~smokers,cigarette,alcohol] , but[CCONJ] each[DET] attempt[NOUN~attempts,failed,attempted] ended[VERB~start,beginning,ending] with[ADP] him[PRON] lighting[VERB~dark,bright,lights] another[DET] cigarette[NOUN~cigarettes,tobacco,smoking] | Arg2: this[DET] time[NOUN~when,this,before] was[AUX] different[ADJ~these,various,similar] ; James[PERSON] was[AUX] determined[VERB~determined,whether,determining]
- "then": Arg1: It[PRON] was[AUX] | Arg2: he[PRON] knew[VERB~why,think,n't] he[PRON] had[VERB] to[PART] make[VERB] a[DET] change[NOUN~changes,changing,this]
- "but": Arg1: It[PRON] was[AUX] the[DATE] first[DATE] day[DATE~days,week,next] of[ADP] a[DET] tough[ADJ~tougher,hard,difficult] journey[NOUN~journeys,voyage,trip] , filled[VERB~filling,filled,empty] with[ADP] withdrawal[NOUN~pullout,withdraw,withdrawing] symptoms[NOUN~symptoms,symptomatic,diagnosis] and[CCONJ] endless[ADJ~unending,interminable,seemingly] cravings[NOUN~cravings,thirst,crave] | Arg2: James[PERSON] was[AUX] ready[ADJ~prepared,'ll,want]
```

## 300107 (ANB) — 0 bağlaç

**D08**

```
- NEGATION: "no" → had
- NEGATION: "nothing" → having
- NEGATION: "never" → missing
```

**D13**

```
(no annotations found)
```

**D14**

```
(no annotations found)
```

## 300111 (ANB) — 2 bağlaç

**D08**

```
- CONTRAST ("but"): Arg1: "The bell rang for the next class" | Arg2: "there was no teacher in sight"
- NEGATION: "no" → was
- TEMPORAL ("until"): Arg1: "the door flung open" | Arg2: "suddenly"
```

**D13**

```
- "but": Arg1: The[DET] bell[NOUN] rang[VERB] for[ADP] the[DET] next[ADJ] class[NOUN] | Arg2: there[PRON] was[VERB] no[DET] teacher[NOUN] in[ADP] sight[NOUN]
- "until": Arg1: the[DET] door[NOUN] flung[VERB] open[ADJ] | Arg2: suddenly[ADV]
```

**D14**

```
- "but": Arg1: The[DET] bell[NOUN~bells,rogers,smith] rang[VERB~rings,belt,diamond] for[ADP] the[DET] next[ADJ] class[NOUN~classes,grade,type] | Arg2: there[PRON] was[VERB] no[DET] teacher[NOUN~student,school,teaching] in[ADP] sight[NOUN~moment,moments,seeing]
- "until": Arg1: the[DET] door[NOUN~doors,window,room] flung[VERB~tryst,dalliance,flings] open[ADJ~round,opening,set] | Arg2: suddenly[ADV]
```

## 300114 (ANB) — 1 bağlaç

**D08**

```
- NEGATION: "not" → putting
- TEMPORAL ("before"): Arg1: "resolve these small issues" | Arg2: "they grow into bigger problems"
```

**D13**

```
- "before": Arg1: resolve[VERB] these[DET] small[ADJ] issues[NOUN] | Arg2: they[PRON] grow[VERB] into[ADP] bigger[ADJ] problems[NOUN]
```

**D14**

```
- "before": Arg1: resolve[VERB~resolving,solve,resolved] these[DET] small[ADJ~large,larger,smaller] issues[NOUN~issues,question,debate] | Arg2: they[PRON] grow[VERB~grown,grows,growing] into[ADP] bigger[ADJ~huge,like,bigger] problems[NOUN~problems,situation,because]
```

## 300186 (ANB) — 1 bağlaç

**D08**

```
- TEMPORAL ("before"): Arg1: "submitted the report" | Arg2: "two minutes the deadline"
```

**D13**

```
- "before": Arg1: submitted[VERB] the[DET] report[NOUN] | Arg2: two[TIME] minutes[TIME] before[ADP] the[DET] deadline[NOUN]
```

**D14**

```
- "before": Arg1: submitted[VERB~submitted,submitting,publish] the[DET] report[NOUN~reports,reported,cited] | Arg2: two[TIME] minutes[TIME~minutes,goal,equalizer] before[ADP] the[DET] deadline[NOUN~deadlines,timetable,ultimatum]
```

## 300205 (ANB) — 3 bağlaç

**D08**

```
- TEMPORAL ("before"): Arg1: "Every day for weeks, she would wake up and go to sleep way past midnight" | Arg2: "sunrise"
- TEMPORAL ("once"): Arg1: "dark circles took permanent residency under her eyes" | Arg2: "her jovem spirit started to feel weary"
- NEGATION: "never" → made
- RESULT ("Thus"): Arg1: "Something had to change" | Arg2: "she decided to take a break and prioritize her health"
```

**D13**

```
- "before": Arg1: Every[DATE] day[DATE] for[ADP] weeks[DATE] , she[PRON] would[AUX] wake[VERB] up[ADP] before[ADP] sunrise[NOUN] and[CCONJ] go[VERB] to[ADP] sleep[NOUN] way[NOUN] past[TIME] midnight[TIME] | Arg2: sunrise[NOUN]
- "once": Arg1: dark[ADJ] circles[NOUN] took[VERB] permanent[ADJ] residency[NOUN] under[ADP] her[PRON] eyes[NOUN] | Arg2: her[PRON] once[ADV] jovem[PROPN] spirit[PROPN] started[VERB] to[PART] feel[VERB] weary[ADJ]
- "Thus": Arg1: Something[PRON] had[VERB] to[PART] change[VERB] | Arg2: she[PRON] decided[VERB] to[PART] take[VERB] a[DET] break[NOUN] and[CCONJ] prioritize[VERB] her[PRON] health[NOUN]
```

**D14**

```
- "before": Arg1: Every[DATE] day[DATE~days,week,next] for[ADP] weeks[DATE~month,last,tuesday] , she[PRON] would[AUX] wake[VERB~aftermath,prompted,amid] up[ADP] before[ADP] sunrise[NOUN~sunset,daylight,midnight] and[CCONJ] go[VERB] to[ADP] sleep[NOUN~sleeping,breathing,asleep] way[NOUN~so,we,going] past[TIME] midnight[TIME~noon,a.m.,p.m.] | Arg2: sunrise[NOUN~sunset,daylight,midnight]
- "once": Arg1: dark[ADJ~bright,gray,black] circles[NOUN~circles,square,gate] took[VERB~make,give,to] permanent[ADJ~temporary,full,extension] residency[NOUN~visas,citizenship,visa] under[ADP] her[PRON] eyes[NOUN~eyes,ear,skin] | Arg2: her[PRON] once[ADV] jovem[PROPN] spirit[PROPN] started[VERB~starting,coming,next] to[PART] feel[VERB~feeling,felt,really] weary[ADJ~tired,anxious,frustrated]
- "Thus": Arg1: Something[PRON] had[VERB] to[PART] change[VERB~changes,changing,this] | Arg2: she[PRON] decided[VERB~deciding,decided,agree] to[PART] take[VERB] a[DET] break[NOUN~breaking,set,broke] and[CCONJ] prioritize[VERB~prioritise,strive,striving] her[PRON] health[NOUN~care,medical,healthcare]
```

## 300258 (ANB) — 1 bağlaç

**D08**

```
- CONCESSION ("Despite"): Arg1: "there was an inexplicable connection that drew her towards him" | Arg2: "these reasons"
- NEGATION: "n't" → was
- NEGATION: "n't" → was
- NEGATION: "nor" → was
```

**D13**

```
- "Despite": Arg1: there[PRON] was[VERB] an[DET] inexplicable[ADJ] connection[NOUN] that[PRON] drew[VERB] her[PRON] towards[ADP] him[PRON] | Arg2: these[DET] reasons[NOUN]
```

**D14**

```
- "Despite": Arg1: there[PRON] was[VERB] an[DET] inexplicable[ADJ~unexplainable,unfathomable,mystifying] connection[NOUN~link,connections,involvement] that[PRON] drew[VERB~match,draws,win] her[PRON] towards[ADP] him[PRON] | Arg2: these[DET] reasons[NOUN~fact,why,reasons]
```

## 300274 (ANB) — 2 bağlaç

**D08**

```
- CONCESSION ("though"): Arg1: "Every step we took it felt as" | Arg2: "we were walking over a bed of stiff needles"
- CONTRAST ("but"): Arg1: "We had always marvelled at their vibrancy from afar" | Arg2: "had never approached them before"
- NEGATION: "never" → approached
- NEGATION: "not" → all
- NEGATION: "without" → pain
```

**D13**

```
- "though": Arg1: Every[DET] step[NOUN] we[PRON] took[VERB] , it[PRON] felt[VERB] as[SCONJ] | Arg2: we[PRON] were[AUX] walking[VERB] over[ADP] a[DET] bed[NOUN] of[ADP] stiff[ADJ] needles[NOUN]
- "but": Arg1: We[PRON] had[AUX] always[ADV] marvelled[VERB] at[ADP] their[PRON] vibrancy[NOUN] from[ADP] afar[ADV] | Arg2: had[AUX] never[ADV] approached[VERB] them[PRON] before[ADV]
```

**D14**

```
- "though": Arg1: Every[DET] step[NOUN~steps,move,way] we[PRON] took[VERB~make,give,to] , it[PRON] felt[VERB~feeling,felt,really] as[SCONJ] | Arg2: we[PRON] were[AUX] walking[VERB~walking,walks,walked] over[ADP] a[DET] bed[NOUN~beds,sleeping,room] of[ADP] stiff[ADJ~tough,stiffer,face] needles[NOUN~needles,hypodermic,syringe]
- "but": Arg1: We[PRON] had[AUX] always[ADV] marvelled[VERB~comics,superhero,superheroes] at[ADP] their[PRON] vibrancy[NOUN~vitality,dynamism,liveliness] from[ADP] afar[ADV] | Arg2: had[AUX] never[ADV] approached[VERB~approaches,way,strategy] them[PRON] before[ADV]
```

## 300279 (ANB) — 4 bağlaç

**D08**

```
- CONTRAST ("However"): Arg1: "Everything had been planned meticulously, from the intricate set designs to the finely tailored costumes" | Arg2: "a string of unfortunate events had plagued the production of the play, threatening its ultimate success"
- NEGATION: "without" → it
- NEGATION: "no" → searched
- CONDITION ("if"): Arg1: "a fire broke out in the costume room, causing damage to several important pieces" | Arg2: "As matters couldn't get worse"
- NEGATION: "n't" → get
- TEMPORAL ("Then"): Arg1: "As if matters couldn't get worse, a fire broke out in the costume room, causing damage to several important pieces" | Arg2: "the heavy, antique chandelier, a vital part of the set, crashed onto the stage during a rehearsal, narrowly missing the stand-ins"
- CONCESSION ("Despite"): Arg1: "the determined cast and crew soldiered on, refusing to let their hard work go to waste" | Arg2: "these setbacks"
```

**D13**

```
- "However": Arg1: Everything[PRON] had[AUX] been[AUX] planned[VERB] meticulously[ADV] , from[ADP] the[DET] intricate[ADJ] set[VERB] designs[NOUN] to[ADP] the[DET] finely[ADV] tailored[VERB] costumes[NOUN] | Arg2: a[DET] string[NOUN] of[ADP] unfortunate[ADJ] events[NOUN] had[AUX] plagued[VERB] the[DET] production[NOUN] of[ADP] the[DET] play[NOUN] , threatening[VERB] its[PRON] ultimate[ADJ] success[NOUN]
- "if": Arg1: a[DET] fire[NOUN] broke[VERB] out[ADP] in[ADP] the[DET] costume[NOUN] room[NOUN] , causing[VERB] damage[NOUN] to[ADP] several[ADJ] important[ADJ] pieces[NOUN] | Arg2: As[SCONJ] if[SCONJ] matters[NOUN] could[AUX] n't[PART] get[VERB] worse[ADJ]
- "Then": Arg1: As[SCONJ] if[SCONJ] matters[NOUN] could[AUX] n't[PART] get[VERB] worse[ADJ] , a[DET] fire[NOUN] broke[VERB] out[ADP] in[ADP] the[DET] costume[NOUN] room[NOUN] , causing[VERB] damage[NOUN] to[ADP] several[ADJ] important[ADJ] pieces[NOUN] | Arg2: the[DET] heavy[ADJ] , antique[ADJ] chandelier[NOUN] , a[DET] vital[ADJ] part[NOUN] of[ADP] the[DET] set[NOUN] , crashed[VERB] onto[ADP] the[DET] stage[NOUN] during[ADP] a[DET] rehearsal[NOUN] , narrowly[ADV] missing[VERB] the[DET] stand[NOUN] - ins[NOUN]
- "Despite": Arg1: the[DET] determined[VERB] cast[NOUN] and[CCONJ] crew[NOUN] soldiered[VERB] on[ADP] , refusing[VERB] to[PART] let[VERB] their[PRON] hard[ADJ] work[NOUN] go[VERB] to[ADP] waste[NOUN] | Arg2: these[DET] setbacks[NOUN]
```

**D14**

```
- "However": Arg1: Everything[PRON] had[AUX] been[AUX] planned[VERB~plans,proposal,proposed] meticulously[ADV] , from[ADP] the[DET] intricate[ADJ~intricately,elaborate,layered] set[VERB~sets,setting,put] designs[NOUN~designs,designed,architecture] to[ADP] the[DET] finely[ADV] tailored[VERB~tailoring,tailored,dressmaker] costumes[NOUN~costumes,dress,wardrobe] | Arg2: a[DET] string[NOUN~strings,trio,four] of[ADP] unfortunate[ADJ~regrettable,tragic,distressing] events[NOUN~events,world,tournament] had[AUX] plagued[VERB~bubonic,epidemics,epidemic] the[DET] production[NOUN~producing,output,produced] of[ADP] the[DET] play[NOUN~playing,played,game] , threatening[VERB~threatens,undermine,endanger] its[PRON] ultimate[ADJ~true,greatest,challenge] success[NOUN~achieved,successful,successes]
- "if": Arg1: a[DET] fire[NOUN~fires,fired,firing] broke[VERB~breaking,set,broke] out[ADP] in[ADP] the[DET] costume[NOUN~costumes,dress,wardrobe] room[NOUN~rooms,floor,bedroom] , causing[VERB~causes,caused,causing] damage[NOUN~damaged,caused,causing] to[ADP] several[ADJ] important[ADJ~significant,particular,essential] pieces[NOUN~pieces,whole,original] | Arg2: As[SCONJ] if[SCONJ] matters[NOUN~question,matters,nothing] could[AUX] n't[PART] get[VERB] worse[ADJ~worse,good,things]
- "Then": Arg1: As[SCONJ] if[SCONJ] matters[NOUN~question,matters,nothing] could[AUX] n't[PART] get[VERB] worse[ADJ~worse,good,things] , a[DET] fire[NOUN~fires,fired,firing] broke[VERB~breaking,set,broke] out[ADP] in[ADP] the[DET] costume[NOUN~costumes,dress,wardrobe] room[NOUN~rooms,floor,bedroom] , causing[VERB~causes,caused,causing] damage[NOUN~damaged,caused,causing] to[ADP] several[ADJ] important[ADJ~significant,particular,essential] pieces[NOUN~pieces,whole,original] | Arg2: the[DET] heavy[ADJ~rain,heavier,heaviest] , antique[ADJ~antiques,furniture,jewelry] chandelier[NOUN~chandeliers,ceiling,gilded] , a[DET] vital[ADJ~crucial,essential,important] part[NOUN] of[ADP] the[DET] set[NOUN~sets,setting,put] , crashed[VERB~accident,crashes,crashed] onto[ADP] the[DET] stage[NOUN~stages,opening,final] during[ADP] a[DET] rehearsal[NOUN~rehearsals,backstage,audition] , narrowly[ADV] missing[VERB~play,missed,she] the[DET] stand[NOUN~stands,sit,standing] - ins[NOUN~since,this,.]
- "Despite": Arg1: the[DET] determined[VERB~determined,whether,determining] cast[NOUN~casting,casts,actors] and[CCONJ] crew[NOUN~crews,pilot,aboard] soldiered[VERB~soldiers,wounded,policeman] on[ADP] , refusing[VERB~refusing,accept,refused] to[PART] let[VERB~want,you,go] their[PRON] hard[ADJ~harder,too,enough] work[NOUN~working,works,well] go[VERB] to[ADP] waste[NOUN~wastes,disposal,garbage] | Arg2: these[DET] setbacks[NOUN~setbacks,disappointment,defeat]
```

## 300282 (ANB) — 2 bağlaç

**D08**

```
- RESULT ("So"): Arg1: "It was a fascinating piece of art, adding a warm charm to the simple ambiance of his living room" | Arg2: "he decided it was time to showcase it on the main wall"
- TEMPORAL ("until"): Arg1: "He knocked the nail into the wall with a hammer , ready to hold the weight of the antique frame" | Arg2: "it was perfectly placed"
```

**D13**

```
- "So": Arg1: It[PRON] was[AUX] a[DET] fascinating[ADJ] piece[NOUN] of[ADP] art[NOUN] , adding[VERB] a[DET] warm[ADJ] charm[NOUN] to[ADP] the[DET] simple[ADJ] ambiance[NOUN] of[ADP] his[PRON] living[NOUN] room[NOUN] | Arg2: he[PRON] decided[VERB] it[PRON] was[AUX] time[NOUN] to[PART] showcase[VERB] it[PRON] on[ADP] the[DET] main[ADJ] wall[NOUN]
- "until": Arg1: He[PRON] knocked[VERB] the[DET] nail[NOUN] into[ADP] the[DET] wall[NOUN] with[ADP] a[DET] hammer[NOUN] until[SCONJ] it[PRON] was[AUX] perfectly[ADV] placed[VERB] , ready[ADJ] to[PART] hold[VERB] the[DET] weight[NOUN] of[ADP] the[DET] antique[ADJ] frame[NOUN] | Arg2: it[PRON] was[AUX] perfectly[ADV] placed[VERB]
```

**D14**

```
- "So": Arg1: It[PRON] was[AUX] a[DET] fascinating[ADJ~interesting,intriguing,amusing] piece[NOUN~pieces,whole,original] of[ADP] art[NOUN~arts,museum,sculpture] , adding[VERB~combine,stir,extra] a[DET] warm[ADJ~cool,chilly,cold] charm[NOUN~charisma,wit,elegance] to[ADP] the[DET] simple[ADJ~easy,example,rather] ambiance[NOUN~ambience,homey,decor] of[ADP] his[PRON] living[NOUN~lived,lives,children] room[NOUN~rooms,floor,bedroom] | Arg2: he[PRON] decided[VERB~deciding,decided,agree] it[PRON] was[AUX] time[NOUN~when,this,before] to[PART] showcase[VERB~showcasing,showcased,showcases] it[PRON] on[ADP] the[DET] main[ADJ~key,major,part] wall[NOUN~street,walls,slide]
- "until": Arg1: He[PRON] knocked[VERB~throw,bounce,ball] the[DET] nail[NOUN~nails,scissors,glue] into[ADP] the[DET] wall[NOUN~street,walls,slide] with[ADP] a[DET] hammer[NOUN~stick,bolt,nail] until[SCONJ] it[PRON] was[AUX] perfectly[ADV] placed[VERB~time,only,one] , ready[ADJ~prepared,'ll,want] to[PART] hold[VERB~take,will,held] the[DET] weight[NOUN~weights,height,size] of[ADP] the[DET] antique[ADJ~antiques,furniture,jewelry] frame[NOUN~frames,rectangular,structure] | Arg2: it[PRON] was[AUX] perfectly[ADV] placed[VERB~time,only,one]
```

## 300318 (ANB) — 3 bağlaç

**D08**

```
- TEMPORAL ("After"): Arg1: "countless rallies, speeches, and debates, a sense of relief enveloped the politician" | Arg2: "months of grueling hard work"
- CONTRAST ("But"): Arg1: "They underestimated his power, seeing him as little more than a nuisance" | Arg2: "his constant perseverance and the distinct integrity he possessed caught the public's attention"
- TEMPORAL ("after"): Arg1: "His popularity soared" | Arg2: "a powerful speech about the importance of honesty and transparency in politics"
- NEGATION: "without" → agenda
- NEGATION: "not" → been
```

**D13**

```
- "After": Arg1: countless[ADJ] rallies[NOUN] , speeches[NOUN] , and[CCONJ] debates[NOUN] , a[DET] sense[NOUN] of[ADP] relief[NOUN] enveloped[VERB] the[DET] politician[NOUN] | Arg2: months[DATE] of[ADP] grueling[VERB] hard[ADJ] work[NOUN]
- "But": Arg1: They[PRON] underestimated[VERB] his[PRON] power[NOUN] , seeing[VERB] him[PRON] as[CARDINAL] little[CARDINAL] more[CARDINAL] than[ADP] a[DET] nuisance[NOUN] | Arg2: his[PRON] constant[ADJ] perseverance[NOUN] and[CCONJ] the[DET] distinct[ADJ] integrity[NOUN] he[PRON] possessed[VERB] caught[VERB] the[DET] public[NOUN] 's[PART] attention[NOUN]
- "after": Arg1: His[PRON] popularity[NOUN] soared[VERB] | Arg2: a[DET] powerful[ADJ] speech[NOUN] about[ADP] the[DET] importance[NOUN] of[ADP] honesty[NOUN] and[CCONJ] transparency[NOUN] in[ADP] politics[NOUN]
```

**D14**

```
- "After": Arg1: countless[ADJ~innumerable,numerous,dozens] rallies[NOUN~rallies,rallying,demonstration] , speeches[NOUN~speeches,remarks,address] , and[CCONJ] debates[NOUN~debates,discussion,issue] , a[DET] sense[NOUN~sort,kind,mind] of[ADP] relief[NOUN~assistance,aid,humanitarian] enveloped[VERB~envelops,encircle,preoccupy] the[DET] politician[NOUN~businessman,lawmaker,jurist] | Arg2: months[DATE~week,last,months] of[ADP] grueling[VERB] hard[ADJ~harder,too,enough] work[NOUN~working,works,well]
- "But": Arg1: They[PRON] underestimated[VERB~overestimate,underestimated,underestimating] his[PRON] power[NOUN~control,electricity,powers] , seeing[VERB~look,you,come] him[PRON] as[CARDINAL] little[CARDINAL~much,bit,too] more[CARDINAL] than[ADP] a[DET] nuisance[NOUN~nuisances,frivolous,trespass] | Arg2: his[PRON] constant[ADJ~continuous,intense,continual] perseverance[NOUN~tenacity,resourcefulness,courage] and[CCONJ] the[DET] distinct[ADJ~different,distinctive,unique] integrity[NOUN~dignity,honesty,credibility] he[PRON] possessed[VERB~possessed,possesses,possessing] caught[VERB~caught,catching,catches] the[DET] public[NOUN~private,local,office] 's[PART] attention[NOUN~focus,criticism,much]
- "after": Arg1: His[PRON] popularity[NOUN~success,prominence,popular] soared[VERB~plummet,skyrocket,soars] | Arg2: a[DET] powerful[ADJ~strong,potent,influential] speech[NOUN~speeches,remarks,address] about[ADP] the[DET] importance[NOUN~significance,important,regard] of[ADP] honesty[NOUN~candor,humility,professionalism] and[CCONJ] transparency[NOUN~accountability,openness,governance] in[ADP] politics[NOUN~psyche,decisionmaking,machismo]
```

## 300335 (ANB) — 6 bağlaç

**D08**

```
- TEMPORAL ("since"): Arg1: "Jacob had dreamed of owning a big house and a stylish car" | Arg2: "Ever he was a child"
- CONTRAST ("However"): Arg1: "He talked enthusiastically about buying a big house and a sophisticated car, his eyes shining with desire and excitement" | Arg2: "his father, a man of modest means and practical wisdom, gave him a serious look"
- CONTRAST ("But"): Arg1: "It's even better to have the ambition to achieve them" | Arg2: "before you start thinking about buying a house or a car, you need to have a stable income"
- TEMPORAL ("before"): Arg1: "you need to have a stable income" | Arg2: "you start thinking about buying a house or a car"
- TEMPORAL ("before"): Arg1: "that , he would first need to build a solid foundation" | Arg2: "he could begin building his dream life"
- RESULT ("So"): Arg1: "He realized that before he could begin building his dream life, he would first need to build a solid foundation" | Arg2: "he set his immediate sights on finding a good job, with the dreams of a big house and a car kept safely in his heart for the future"
```

**D13**

```
- "since": Arg1: Jacob[PERSON] had[AUX] dreamed[VERB] of[ADP] owning[VERB] a[DET] big[ADJ] house[NOUN] and[CCONJ] a[DET] stylish[ADJ] car[NOUN] | Arg2: Ever[ADV] since[SCONJ] he[PRON] was[AUX] a[DET] child[NOUN]
- "However": Arg1: He[PRON] talked[VERB] enthusiastically[ADV] about[ADP] buying[VERB] a[DET] big[ADJ] house[NOUN] and[CCONJ] a[DET] sophisticated[ADJ] car[NOUN] , his[PRON] eyes[NOUN] shining[VERB] with[ADP] desire[NOUN] and[CCONJ] excitement[NOUN] | Arg2: his[PRON] father[NOUN] , a[DET] man[NOUN] of[ADP] modest[ADJ] means[NOUN] and[CCONJ] practical[ADJ] wisdom[NOUN] , gave[VERB] him[PRON] a[DET] serious[ADJ] look[NOUN]
- "But": Arg1: It[PRON] 's[AUX] even[ADV] better[ADJ] to[PART] have[VERB] the[DET] ambition[NOUN] to[PART] achieve[VERB] them[PRON] | Arg2: before[SCONJ] you[PRON] start[VERB] thinking[VERB] about[ADP] buying[VERB] a[DET] house[NOUN] or[CCONJ] a[DET] car[NOUN] , you[PRON] need[VERB] to[PART] have[VERB] a[DET] stable[ADJ] income[NOUN]
- "before": Arg1: you[PRON] need[VERB] to[PART] have[VERB] a[DET] stable[ADJ] income[NOUN] | Arg2: you[PRON] start[VERB] thinking[VERB] about[ADP] buying[VERB] a[DET] house[NOUN] or[CCONJ] a[DET] car[NOUN]
- "before": Arg1: that[SCONJ] before[SCONJ] he[PRON] could[AUX] begin[VERB] building[VERB] his[PRON] dream[NOUN] life[NOUN] , he[PRON] would[AUX] first[ORDINAL] need[VERB] to[PART] build[VERB] a[DET] solid[ADJ] foundation[NOUN] | Arg2: he[PRON] could[AUX] begin[VERB] building[VERB] his[PRON] dream[NOUN] life[NOUN]
- "So": Arg1: He[PRON] realized[VERB] that[SCONJ] before[SCONJ] he[PRON] could[AUX] begin[VERB] building[VERB] his[PRON] dream[NOUN] life[NOUN] , he[PRON] would[AUX] first[ORDINAL] need[VERB] to[PART] build[VERB] a[DET] solid[ADJ] foundation[NOUN] | Arg2: he[PRON] set[VERB] his[PRON] immediate[ADJ] sights[NOUN] on[ADP] finding[VERB] a[DET] good[ADJ] job[NOUN] , with[ADP] the[DET] dreams[NOUN] of[ADP] a[DET] big[ADJ] house[NOUN] and[CCONJ] a[DET] car[NOUN] kept[VERB] safely[ADV] in[ADP] his[PRON] heart[NOUN] for[ADP] the[DET] future[NOUN]
```

**D14**

```
- "since": Arg1: Jacob[PERSON] had[AUX] dreamed[VERB~dreams,love,mind] of[ADP] owning[VERB~their,our,his] a[DET] big[ADJ~huge,like,bigger] house[NOUN~office,senate,room] and[CCONJ] a[DET] stylish[ADJ~sleek,elegant,classy] car[NOUN~vehicle,truck,cars] | Arg2: Ever[ADV] since[SCONJ] he[PRON] was[AUX] a[DET] child[NOUN~children,mother,parents]
- "However": Arg1: He[PRON] talked[VERB~talking,tell,why] enthusiastically[ADV] about[ADP] buying[VERB~sell,purchase,bought] a[DET] big[ADJ~huge,like,bigger] house[NOUN~office,senate,room] and[CCONJ] a[DET] sophisticated[ADJ~smart,innovative,intelligent] car[NOUN~vehicle,truck,cars] , his[PRON] eyes[NOUN~eyes,ear,skin] shining[VERB~jiyai,yong,choi] with[ADP] desire[NOUN~willingness,determination,wish] and[CCONJ] excitement[NOUN~enthusiasm,euphoria,palpable] | Arg2: his[PRON] father[NOUN~son,brother,grandfather] , a[DET] man[NOUN~woman,boy,one] of[ADP] modest[ADJ~robust,impressive,relatively] means[NOUN~means,if,nothing] and[CCONJ] practical[ADJ~useful,theoretical,objective] wisdom[NOUN~belief,faith,humility] , gave[VERB~take,make,giving] him[PRON] a[DET] serious[ADJ] look[NOUN~looking,see,looks]
- "But": Arg1: It[PRON] 's[AUX] even[ADV] better[ADJ~as,so,and] to[PART] have[VERB] the[DET] ambition[NOUN~ambitions,desire,obsession] to[PART] achieve[VERB~achieving,achieved,attain] them[PRON] | Arg2: before[SCONJ] you[PRON] start[VERB~starting,coming,next] thinking[VERB~know,really,why] about[ADP] buying[VERB~sell,purchase,bought] a[DET] house[NOUN~office,senate,room] or[CCONJ] a[DET] car[NOUN~vehicle,truck,cars] , you[PRON] need[VERB~should,want,we] to[PART] have[VERB] a[DET] stable[ADJ~stability,healthy,relatively] income[NOUN~taxes,tax,revenue]
- "before": Arg1: you[PRON] need[VERB~should,want,we] to[PART] have[VERB] a[DET] stable[ADJ~stability,healthy,relatively] income[NOUN~taxes,tax,revenue] | Arg2: you[PRON] start[VERB~starting,coming,next] thinking[VERB~know,really,why] about[ADP] buying[VERB~sell,purchase,bought] a[DET] house[NOUN~office,senate,room] or[CCONJ] a[DET] car[NOUN~vehicle,truck,cars]
- "before": Arg1: that[SCONJ] before[SCONJ] he[PRON] could[AUX] begin[VERB~begun,start,beginning] building[VERB~develop,construct,expand] his[PRON] dream[NOUN~dreams,love,mind] life[NOUN~lives,man,well] , he[PRON] would[AUX] first[ORDINAL] need[VERB~should,want,we] to[PART] build[VERB~develop,construct,expand] a[DET] solid[ADJ~strong,good,consistent] foundation[NOUN~nonprofit,institute,foundations] | Arg2: he[PRON] could[AUX] begin[VERB~begun,start,beginning] building[VERB~develop,construct,expand] his[PRON] dream[NOUN~dreams,love,mind] life[NOUN~lives,man,well]
- "So": Arg1: He[PRON] realized[VERB~understand,realized,realizing] that[SCONJ] before[SCONJ] he[PRON] could[AUX] begin[VERB~begun,start,beginning] building[VERB~develop,construct,expand] his[PRON] dream[NOUN~dreams,love,mind] life[NOUN~lives,man,well] , he[PRON] would[AUX] first[ORDINAL] need[VERB~should,want,we] to[PART] build[VERB~develop,construct,expand] a[DET] solid[ADJ~strong,good,consistent] foundation[NOUN~nonprofit,institute,foundations] | Arg2: he[PRON] set[VERB~sets,setting,put] his[PRON] immediate[ADJ~possible,seek,response] sights[NOUN~moment,moments,seeing] on[ADP] finding[VERB~get,able,come] a[DET] good[ADJ~better,sure,really] job[NOUN~jobs,better,doing] , with[ADP] the[DET] dreams[NOUN~dreams,love,mind] of[ADP] a[DET] big[ADJ~huge,like,bigger] house[NOUN~office,senate,room] and[CCONJ] a[DET] car[NOUN~vehicle,truck,cars] kept[VERB~keeping,putting,put] safely[ADV] in[ADP] his[PRON] heart[NOUN~cancer,blood,brain] for[ADP] the[DET] future[NOUN~possible,potential,current]
```
