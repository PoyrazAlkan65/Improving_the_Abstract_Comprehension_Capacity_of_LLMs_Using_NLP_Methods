"""Tez metninin GİRİŞ, KAYNAK BİLDİRİŞLERİ, MATERYAL VE YÖNTEM bölümleri, Özet/Abstract, simgeler, ekler ve kaynakça.

tez_docx.py tarafından çağrılır. Sayılar depo raporlarından alınmıştır (docs/reports/, Data_export/).
Kaynakların çekirdeği makale projesinin kaynaklar.yaml dosyasıdır (41 kaynak); EK_KAYNAKLAR elle eklenmiştir.
"""
import copy
import os

from docx.oxml.ns import qn
from docx.shared import Cm, Pt

M = "\u2212"

# ---------------------------------------------------------------- kaynaklar
# kaynaklar.yaml'da yalnız ilk üç yazar tutulur. Yazar sayısı tam üç (ya da daha az) olanlar:
TAM_YAZAR = {"johnson2021", "pennington2014", "sutskever2014", "bahdanau2015", "ichien2024", "levesque2012",
             "malkov2020", "reimers2019", "carbonell1998", "collobert2008", "lakoff1980", "shutova2010",
             "mcnemar1947", "efron1979"}

EK_KAYNAKLAR = {
    "sourati2024": dict(tur="makale", yazarlar=[("Zhivar", "Sourati"), ("Filip", "Ilievski"), ("Pia", "Sommerauer"), ("Yifan", "Jiang")],
                        eser="ARN: Analogical reasoning on narratives", dergi="Transactions of the Association for Computational Linguistics",
                        cilt=12, yil=2024, sayfa="1063-1086", tam=True),
    "ye2024": dict(tur="makale", yazarlar=[("Xiao", "Ye"), ("Andrew", "Wang"), ("Jacob", "Choi")],
                   eser="AnaloBench: Benchmarking the identification of abstract and long-context analogies",
                   dergi="Proceedings of EMNLP 2024", yil=2024, sayfa="13060-13082", tam=False),
    "marcuzzo2025": dict(tur="makale", yazarlar=[("Matteo", "Marcuzzo"), ("Alessandro", "Zangari"), ("Andrea", "Albarelli"),
                                                 ("Jose", "Camacho-Collados"), ("Mohammad Taher", "Pilehvar")],
                         eser="MORABLES: A benchmark for assessing abstract moral reasoning in LLMs with fables",
                         dergi="Proceedings of EMNLP 2025", yil=2025, sayfa="27727-27751", tam=True),
    "gentner1983": dict(tur="makale", yazarlar=[("Dedre", "Gentner")], eser="Structure-mapping: A theoretical framework for analogy",
                        dergi="Cognitive Science", cilt=7, sayi=2, yil=1983, sayfa="155-170", tam=True),
    "miller1995": dict(tur="makale", yazarlar=[("George A.", "Miller")], eser="WordNet: A lexical database for English",
                       dergi="Communications of the ACM", cilt=38, sayi=11, yil=1995, sayfa="39-41", tam=True),
    "lesk1986": dict(tur="makale", yazarlar=[("Michael", "Lesk")],
                     eser="Automatic sense disambiguation using machine readable dictionaries: How to tell a pine cone from an ice cream cone",
                     dergi="Proceedings of the 5th Annual International Conference on Systems Documentation (SIGDOC '86)",
                     yil=1986, sayfa="24-26", tam=True),
    "gildea2002": dict(tur="makale", yazarlar=[("Daniel", "Gildea"), ("Daniel", "Jurafsky")], eser="Automatic labeling of semantic roles",
                       dergi="Computational Linguistics", cilt=28, sayi=3, yil=2002, sayfa="245-288", tam=True),
    "prasad2008": dict(tur="makale", yazarlar=[("Rashmi", "Prasad"), ("Nikhil", "Dinesh"), ("Alan", "Lee"), ("Eleni", "Miltsakaki"),
                                               ("Livio", "Robaldo"), ("Aravind", "Joshi"), ("Bonnie", "Webber")],
                       eser="The Penn Discourse TreeBank 2.0", dergi="Proceedings of LREC 2008", yil=2008, sayfa="2961-2968", tam=True),
    "honnibal2020": dict(tur="internet", yazarlar=[("Matthew", "Honnibal"), ("Ines", "Montani"), ("Sofie", "Van Landeghem"), ("Adriane", "Boyd")],
                         eser="spaCy: Industrial-strength natural language processing in Python", site="Zenodo", yil=2020,
                         url="https://doi.org/10.5281/zenodo.1212303", tam=True),
    "bird2009": dict(tur="kitap", yazarlar=[("Steven", "Bird"), ("Ewan", "Klein"), ("Edward", "Loper")],
                     eser="Natural Language Processing with Python", yer="Sebastopol", yayinevi="O'Reilly Media", yil=2009, tam=True),
    "vaswani2017": dict(tur="makale", yazarlar=[("Ashish", "Vaswani"), ("Noam", "Shazeer"), ("Niki", "Parmar")],
                        eser="Attention is all you need", dergi="Advances in Neural Information Processing Systems", cilt=30,
                        yil=2017, sayfa="5998-6008", tam=False),
    "sclar2024": dict(tur="makale", yazarlar=[("Melanie", "Sclar"), ("Yejin", "Choi"), ("Yulia", "Tsvetkov"), ("Alane", "Suhr")],
                      eser="Quantifying language models' sensitivity to spurious features in prompt design or: How I learned to start worrying about prompt formatting",
                      dergi="International Conference on Learning Representations", yil=2024, tam=True),
    "holm1979": dict(tur="makale", yazarlar=[("Sture", "Holm")], eser="A simple sequentially rejective multiple test procedure",
                     dergi="Scandinavian Journal of Statistics", cilt=6, sayi=2, yil=1979, sayfa="65-70", tam=True),
    "fleiss1971": dict(tur="makale", yazarlar=[("Joseph L.", "Fleiss")], eser="Measuring nominal scale agreement among many raters",
                       dergi="Psychological Bulletin", cilt=76, sayi=5, yil=1971, sayfa="378-382", tam=True),
    "nosek2018": dict(tur="makale", yazarlar=[("Brian A.", "Nosek"), ("Charles R.", "Ebersole"), ("Alexander C.", "DeHaven"), ("David T.", "Mellor")],
                      eser="The preregistration revolution", dergi="Proceedings of the National Academy of Sciences", cilt=115, sayi=11,
                      yil=2018, sayfa="2600-2606", tam=True),
    "ioannidis2005": dict(tur="makale", yazarlar=[("John P. A.", "Ioannidis")], eser="Why most published research findings are false",
                          dergi="PLoS Medicine", cilt=2, sayi=8, yil=2005, sayfa="e124", tam=True),
    "button2013": dict(tur="makale", yazarlar=[("Katherine S.", "Button"), ("John P. A.", "Ioannidis"), ("Claire", "Mokrysz")],
                       eser="Power failure: Why small sample size undermines the reliability of neuroscience",
                       dergi="Nature Reviews Neuroscience", cilt=14, sayi=5, yil=2013, sayfa="365-376", tam=False),
    "barnett2005": dict(tur="makale", yazarlar=[("Adrian G.", "Barnett"), ("Jolieke C.", "van der Pols"), ("Annette J.", "Dobson")],
                        eser="Regression to the mean: What it is and how to deal with it", dergi="International Journal of Epidemiology",
                        cilt=34, sayi=1, yil=2005, sayfa="215-220", tam=True),
}

YAML = os.environ.get("TEZ_KAYNAK_YAML", "G:/Drive'ım/makale-BuyukDilModelleri/kaynaklar.yaml")


def load_refs():
    import yaml
    refs = {}
    with open(YAML, encoding="utf-8") as f:
        for k, v in yaml.safe_load(f).items():
            v = dict(v)
            v["yazarlar"] = [(a["ad"], a["soyad"]) for a in v["yazarlar"]]
            v["tam"] = k in TAM_YAZAR
            refs[k] = v
    refs.update(EK_KAYNAKLAR)
    return refs


REFS = load_refs()

# ---------------------------------------------------------------- doğrulanmış künyeler (2026-12-22)
# Her kaynak yayıncı/ACL Anthology/NeurIPS/JMLR/PMLR/AAAI/OpenReview/arXiv API/Crossref kayıtlarıyla
# karşılaştırıldı; ayrıntı: docs/tez/03_KAYNAKCA_DOGRULAMA.md. Yazarlar tam listedir; 20'den çok yazarlı
# eserlerde APA 7 gereği ilk 19 yazar, "..." ve son yazar yazılır (son_yazar alanı).
EMNLP19 = ("Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th "
           "International Joint Conference on Natural Language Processing (EMNLP-IJCNLP)")
NAACL19 = ("Proceedings of the 2019 Conference of the North American Chapter of the Association for Computational "
           "Linguistics: Human Language Technologies, Volume 1 (Long and Short Papers)")


def _au(s):
    return [(a.split(", ", 1)[1], a.split(", ", 1)[0]) for a in s.split("; ")]


DOGRULANMIS = {
    "akhtar2026": dict(tur="makale", yazarlar=_au(
        "Akhtar, M.; Reuel, A.; Soni, P.; Ahuja, S.; Ammanamanchi, P. S.; Rawal, R.; Zouhar, V.; Yadav, S.; Whitehouse, C.; "
        "Ki, D.; Mickel, J.; Choshen, L.; Šuppa, M.; Batzner, J.; Chim, J.; Sania, J.; Long, Y.; Rahmani, H. A.; Knight, C."),
        son_yazar=("I.", "Solaiman"), dergi="Proceedings of the 43rd International Conference on Machine Learning (ICML 2026), PMLR",
        cilt=306, sayfa="1602-1629", url="https://proceedings.mlr.press/v306/akhtar26a.html"),
    "bahdanau2015": dict(dergi="3rd International Conference on Learning Representations (ICLR 2015)",
                         url="https://arxiv.org/abs/1409.0473"),
    "barnett2005": dict(doi="10.1093/ije/dyh299"),
    "bender2021": dict(yazarlar=_au("Bender, E. M.; Gebru, T.; McMillan-Major, A.; Shmitchell, S."),
                       dergi="Proceedings of the 2021 ACM Conference on Fairness, Accountability, and Transparency (FAccT '21)",
                       doi="10.1145/3442188.3445922"),
    "bengio2003": dict(yazarlar=_au("Bengio, Y.; Ducharme, R.; Vincent, P.; Jauvin, C."),
                       url="https://jmlr.org/papers/v3/bengio03a.html"),
    "bird2009": dict(eser="Natural Language Processing with Python: Analyzing Text with the Natural Language Toolkit"),
    "bommasani2021": dict(yazarlar=_au(
        "Bommasani, R.; Hudson, D. A.; Adeli, E.; Altman, R.; Arora, S.; von Arx, S.; Bernstein, M. S.; Bohg, J.; Bosselut, A.; "
        "Brunskill, E.; Brynjolfsson, E.; Buch, S.; Card, D.; Castellon, R.; Chatterji, N.; Chen, A.; Creel, K.; Davis, J. Q.; Demszky, D."),
        son_yazar=("P.", "Liang")),
    "brown2020": dict(yazarlar=_au(
        "Brown, T. B.; Mann, B.; Ryder, N.; Subbiah, M.; Kaplan, J.; Dhariwal, P.; Neelakantan, A.; Shyam, P.; Sastry, G.; "
        "Askell, A.; Agarwal, S.; Herbert-Voss, A.; Krueger, G.; Henighan, T.; Child, R.; Ramesh, A.; Ziegler, D. M.; Wu, J.; Winter, C."),
        son_yazar=("D.", "Amodei"), eser="Language Models are Few-Shot Learners",
        url="https://proceedings.neurips.cc/paper/2020/hash/1457c0d6bfcb4967418bfb8ac142f64a-Abstract.html"),
    "button2013": dict(yazarlar=_au("Button, K. S.; Ioannidis, J. P. A.; Mokrysz, C.; Nosek, B. A.; Flint, J.; Robinson, E. S. J.; Munafò, M. R."),
                       doi="10.1038/nrn3475"),
    "carbonell1998": dict(dergi="Proceedings of the 21st Annual International ACM SIGIR Conference on Research and Development in "
                                "Information Retrieval (SIGIR '98)", doi="10.1145/290941.291025"),
    "collobert2008": dict(dergi="Proceedings of the 25th International Conference on Machine Learning (ICML '08)",
                          doi="10.1145/1390156.1390177"),
    "devlin2019": dict(yazarlar=_au("Devlin, J.; Chang, M.-W.; Lee, K.; Toutanova, K."), dergi=NAACL19, doi="10.18653/v1/N19-1423"),
    "efron1979": dict(doi="10.1214/aos/1176344552"),
    "fleiss1971": dict(doi="10.1037/h0031619"),
    "gentner1983": dict(doi="10.1207/s15516709cog0702_3"),
    "gildea2002": dict(eser="Automatic Labeling of Semantic Roles", doi="10.1162/089120102760275983"),
    "hoffmann2022": dict(yazarlar=_au(
        "Hoffmann, J.; Borgeaud, S.; Mensch, A.; Buchatskaya, E.; Cai, T.; Rutherford, E.; de Las Casas, D.; Hendricks, L. A.; "
        "Welbl, J.; Clark, A.; Hennigan, T.; Noland, E.; Millican, K.; van den Driessche, G.; Damoc, B.; Guy, A.; Osindero, S.; "
        "Simonyan, K.; Elsen, E."), son_yazar=("L.", "Sifre")),
    "holm1979": dict(eser="A Simple Sequentially Rejective Multiple Test Procedure", url="https://www.jstor.org/stable/4615733"),
    "honnibal2020": dict(eser="spaCy: Industrial-strength Natural Language Processing in Python"),
    "ichien2024": dict(doi="10.1080/10926488.2024.2380348"),
    "ioannidis2005": dict(eser="Why Most Published Research Findings Are False", doi="10.1371/journal.pmed.0020124"),
    "johnson2021": dict(doi="10.1109/TBDATA.2019.2921572"),
    "kaplan2020": dict(yazarlar=_au("Kaplan, J.; McCandlish, S.; Henighan, T.; Brown, T. B.; Chess, B.; Child, R.; Gray, S.; "
                                    "Radford, A.; Wu, J.; Amodei, D.")),
    "kojima2022": dict(yazarlar=_au("Kojima, T.; Gu, S. S.; Reid, M.; Matsuo, Y.; Iwasawa, Y."), eser="Large Language Models are Zero-Shot Reasoners",
                       url="https://proceedings.neurips.cc/paper/2022/hash/8bb0d291acd4acf06ef112099c16f326-Abstract-Conference.html"),
    "lesk1986": dict(doi="10.1145/318723.318728"),
    "levesque2012": dict(yazarlar=_au("Levesque, H. J.; Davis, E.; Morgenstern, L."),
                         dergi="Principles of Knowledge Representation and Reasoning: Proceedings of the Thirteenth International "
                               "Conference (KR 2012)", url="https://www.aaai.org/ocs/index.php/KR/KR12/paper/view/4492"),
    "liuy2019": dict(yazarlar=_au("Liu, Y.; Ott, M.; Goyal, N.; Du, J.; Joshi, M.; Chen, D.; Levy, O.; Lewis, M.; Zettlemoyer, L.; Stoyanov, V.")),
    "malkov2020": dict(doi="10.1109/TPAMI.2018.2889473"),
    "manning2014": dict(yazarlar=_au("Manning, C. D.; Surdeanu, M.; Bauer, J.; Finkel, J.; Bethard, S.; McClosky, D."),
                        dergi="Proceedings of 52nd Annual Meeting of the Association for Computational Linguistics: System Demonstrations",
                        doi="10.3115/v1/P14-5010"),
    "marcuzzo2025": dict(eser="Morables: A Benchmark for Assessing Abstract Moral Reasoning in LLMs with Fables",
                         dergi="Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing",
                         doi="10.18653/v1/2025.emnlp-main.1411"),
    "mcnemar1947": dict(eser="Note on the Sampling Error of the Difference Between Correlated Proportions or Percentages",
                        doi="10.1007/BF02295996"),
    "mikolov2013": dict(yazarlar=_au("Mikolov, T.; Chen, K.; Corrado, G.; Dean, J.")),
    "miller1995": dict(doi="10.1145/219717.219748"),
    "mostafazadeh2016": dict(yazarlar=_au("Mostafazadeh, N.; Chambers, N.; He, X.; Parikh, D.; Batra, D.; Vanderwende, L.; Kohli, P.; Allen, J."),
                             dergi="Proceedings of the 2016 Conference of the North American Chapter of the Association for "
                                   "Computational Linguistics: Human Language Technologies", doi="10.18653/v1/N16-1098"),
    "nosek2018": dict(doi="10.1073/pnas.1708274114"),
    "pennington2014": dict(dergi="Proceedings of the 2014 Conference on Empirical Methods in Natural Language Processing (EMNLP)",
                           doi="10.3115/v1/D14-1162"),
    "prasad2008": dict(dergi="Proceedings of the Sixth International Conference on Language Resources and Evaluation (LREC'08)",
                       url="https://aclanthology.org/L08-1093/"),
    "raffel2020": dict(yazarlar=_au("Raffel, C.; Shazeer, N.; Roberts, A.; Lee, K.; Narang, S.; Matena, M.; Zhou, Y.; Li, W.; Liu, P. J."),
                       url="https://jmlr.org/papers/v21/20-074.html"),
    "reimers2019": dict(eser="Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks", dergi=EMNLP19,
                        doi="10.18653/v1/D19-1410"),
    "sap2019": dict(yazarlar=_au("Sap, M.; Rashkin, H.; Chen, D.; Le Bras, R.; Choi, Y."),
                    eser="Social IQa: Commonsense Reasoning about Social Interactions", dergi=EMNLP19, doi="10.18653/v1/D19-1454"),
    "sclar2024": dict(eser="Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design or: How I learned to "
                           "start worrying about prompt formatting",
                      dergi="The Twelfth International Conference on Learning Representations (ICLR 2024)",
                      url="https://openreview.net/forum?id=RIu5lyNXjT"),
    "shutova2010": dict(dergi="Proceedings of the 48th Annual Meeting of the Association for Computational Linguistics",
                        url="https://aclanthology.org/P10-1071/"),
    "sourati2024": dict(eser="ARN: Analogical Reasoning on Narratives", doi="10.1162/tacl_a_00688"),
    "srivastava2023": dict(yazarlar=_au(
        "Srivastava, A.; Rastogi, A.; Rao, A.; Shoeb, A. A. M.; Abid, A.; Fisch, A.; Brown, A. R.; Santoro, A.; Gupta, A.; "
        "Garriga-Alonso, A.; Kluska, A.; Lewkowycz, A.; Agarwal, A.; Power, A.; Ray, A.; Warstadt, A.; Kocurek, A. W.; Safaya, A.; Tazarv, A."),
        son_yazar=("Z.", "Wu"),
        eser="Beyond the Imitation Game: Quantifying and extrapolating the capabilities of language models"),
    "sutskever2014": dict(url="https://proceedings.neurips.cc/paper_files/paper/2014/hash/5a18e133cbf9f257297f410bb7eca942-Abstract.html"),
    "suzgun2023": dict(yazarlar=_au("Suzgun, M.; Scales, N.; Schärli, N.; Gehrmann, S.; Tay, Y.; Chung, H. W.; Chowdhery, A.; "
                                    "Le, Q.; Chi, E.; Zhou, D.; Wei, J."),
                       dergi="Findings of the Association for Computational Linguistics: ACL 2023",
                       doi="10.18653/v1/2023.findings-acl.824"),
    "talmor2019": dict(yazarlar=_au("Talmor, A.; Herzig, J.; Lourie, N.; Berant, J."), dergi=NAACL19, doi="10.18653/v1/N19-1421"),
    "toutanova2003": dict(yazarlar=_au("Toutanova, K.; Klein, D.; Manning, C. D.; Singer, Y."),
                          dergi="Proceedings of the 2003 Human Language Technology Conference of the North American Chapter of "
                                "the Association for Computational Linguistics", url="https://aclanthology.org/N03-1033/"),
    "vaswani2017": dict(yazarlar=_au("Vaswani, A.; Shazeer, N.; Parmar, N.; Uszkoreit, J.; Jones, L.; Gomez, A. N.; Kaiser, Ł.; Polosukhin, I."),
                        eser="Attention is All you Need",
                        url="https://proceedings.neurips.cc/paper_files/paper/2017/hash/3f5ee243547dee91fbd053c1c4a845aa-Abstract.html"),
    "wang2023": dict(yazarlar=_au("Wang, X.; Wei, J.; Schuurmans, D.; Le, Q. V.; Chi, E. H.; Narang, S.; Chowdhery, A.; Zhou, D."),
                     dergi="The Eleventh International Conference on Learning Representations (ICLR 2023)",
                     url="https://openreview.net/forum?id=1PL1NIMMrw"),
    "wei2022a": dict(tur="makale", yazarlar=_au(
        "Wei, J.; Tay, Y.; Bommasani, R.; Raffel, C.; Zoph, B.; Borgeaud, S.; Yogatama, D.; Bosma, M.; Zhou, D.; Metzler, D.; "
        "Chi, E. H.; Hashimoto, T.; Vinyals, O.; Liang, P.; Dean, J.; Fedus, W."),
        dergi="Transactions on Machine Learning Research", url="https://openreview.net/forum?id=yzkSU5zdwD"),
    "wei2022b": dict(yazarlar=_au("Wei, J.; Wang, X.; Schuurmans, D.; Bosma, M.; Ichter, B.; Xia, F.; Chi, E.; Le, Q. V.; Zhou, D."),
                     doi="10.52202/068431-1800"),
    "yao2023": dict(yazarlar=_au("Yao, S.; Zhao, J.; Yu, D.; Du, N.; Shafran, I.; Narasimhan, K.; Cao, Y."),
                    dergi="The Eleventh International Conference on Learning Representations (ICLR 2023)",
                    url="https://openreview.net/forum?id=WE_vluYUL-X"),
    "ye2024": dict(yazarlar=_au("Ye, X.; Wang, A.; Choi, J.; Lu, Y.; Sharma, S.; Shen, L.; Tiyyala, V. M.; Andrews, N.; Khashabi, D."),
                   eser="AnaloBench: Benchmarking the Identification of Abstract and Long-context Analogies",
                   dergi="Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing",
                   doi="10.18653/v1/2024.emnlp-main.725"),
    "zellers2019": dict(yazarlar=_au("Zellers, R.; Holtzman, A.; Bisk, Y.; Farhadi, A.; Choi, Y."),
                        dergi="Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics",
                        doi="10.18653/v1/P19-1472"),
    "zhou2025": dict(tur="makale", yil=2026, yazarlar=_au(
        "Zhou, H.; Huang, H.; Zhao, Z.; Han, L.; Wang, H.; Chen, K.; Yang, M.; Bao, W.; Dong, J.; Xu, B.; Zhu, C.; Cao, H.; Zhao, T.")),
    "zhu2023": dict(yazarlar=_au("Zhu, L.; Zhao, R.; Gui, L.; He, Y."),
                    eser="Are NLP Models Good at Tracing Thoughts: An Overview of Narrative Understanding",
                    dergi="Findings of the Association for Computational Linguistics: EMNLP 2023",
                    doi="10.18653/v1/2023.findings-emnlp.677"),
}
DOGRULANMIS["zhou2025"].update(dergi="Proceedings of the AAAI Conference on Artificial Intelligence", cilt=40, sayi=41,
                               sayfa="35085-35093", doi="10.1609/aaai.v40i41.40814")
for _k, _v in DOGRULANMIS.items():
    REFS[_k].update(_v)
    if _v.get("tur") == "makale":
        REFS[_k].pop("url", None) if "url" not in _v else None
        REFS[_k].pop("erisim", None)
for _k in REFS:
    REFS[_k]["tam"] = True  # bütün yazar listeleri doğrulandı
CITED = set()


def c(*keys, pre=""):
    """Metin içi atıf: (Soyad, yıl), (A ve B, yıl), (A vd., yıl)."""
    parts = []
    for k in keys:
        r = REFS[k]
        CITED.add(k)
        a = r["yazarlar"]
        if len(a) == 1:
            n = a[0][1]
        elif len(a) == 2 and r["tam"]:
            n = f"{a[0][1]} ve {a[1][1]}"
        else:
            n = f"{a[0][1]} vd."
        parts.append(f"{n}, {r['yil']}")
    return "(" + pre + "; ".join(parts) + ")"


def cn(k):
    """Anlatı içi atıf: Soyad vd. (yıl)."""
    s = c(k)[1:-1]
    n, y = s.rsplit(", ", 1)
    return f"{n} ({y})"


def _initials(ad):
    if all(len(t) <= 2 and t.endswith(".") for t in ad.replace("-", " ").split()):
        return ad  # doğrulanmış listede baş harfler hazır verilmiştir (ör. "M.-W.")
    return " ".join(p[0] + "." for p in ad.replace("-", " ").split())


def ref_text(k):
    r = REFS[k]
    names = [f"{s}, {_initials(a)}" for a, s in r["yazarlar"]]
    au = ", ".join(names) + ("" if r["tam"] else " vd.")
    if r.get("son_yazar"):
        a, s = r["son_yazar"]
        au += f", ... {s}, {_initials(a)}"
    eser = r["eser"]
    t = f"{au} ({r['yil']}). {eser}" + ("" if eser[-1] in "?!." else ".")
    tur = r["tur"]
    pg = str(r.get("sayfa") or "").replace("-", "–")
    if tur == "kitap":
        t += f" {r.get('yayinevi', '')}, {r.get('yer', '')}."
    elif tur == "internet":
        t += f" {r.get('site', '')}."
        if r.get("erisim"):
            t += f" Erişim tarihi: {r['erisim']},"
        t += f" {r['url']}"
    else:
        src = r.get("dergi") or ""
        if r.get("cilt") and str(r["cilt"]) != str(r["yil"]):
            src += f", {r['cilt']}"
            if r.get("sayi"):
                src += f"({r['sayi']})"
        if pg:
            src += f", {pg}" if src else f"s. {pg}"
        if src:
            t += f" {src}."
        if r.get("doi"):
            t += f" https://doi.org/{r['doi']}"
        elif r.get("url"):
            t += f" {r['url']}"
    return t


# ---------------------------------------------------------------- yardımcılar
def fill_table(tbl_el, rows):
    """Şablondaki iki sütunlu simge/kısaltma çizelgesini doldurur: başlık satırı korunur, ikinci satır biçim örneği olur."""
    trs = tbl_el.findall(qn("w:tr"))
    proto = trs[1]
    for tr in trs[1:]:
        tbl_el.remove(tr)
    for a, b in rows:
        tr = copy.deepcopy(proto)
        for tc, val in zip(tr.findall(qn("w:tc")), (a, b)):
            ps = tc.findall(qn("w:p"))
            for p in ps[1:]:
                tc.remove(p)
            ts = list(ps[0].iter(qn("w:t")))
            for t in ts:
                t.text = ""
            if ts:
                ts[0].text = val
            else:
                r = ps[0].makeelement(qn("w:r"), {})
                t = r.makeelement(qn("w:t"), {})
                t.text = val
                r.append(t)
                ps[0].append(r)
        tbl_el.append(tr)


SIMGELER = [("Δ", "Eşleştirilmiş doğruluk farkı (yöntem − B00), yüzde puanı"),
            ("κ", "Fleiss kappa uyuşma katsayısı"),
            ("n", "Gözlem (soru × model çifti) sayısı"),
            ("p", "Anlamlılık testi olasılık değeri")]

KISALTMALAR = [("ANB", "AnaloBench veri seti"), ("ARN", "Analogical Reasoning on Narratives veri seti"),
               ("B00", "Temel istem (ek bilgi içermeyen)"), ("BB", "BIG-bench abstract_narrative_understanding görevi"),
               ("BDM", "Büyük dil modeli"), ("C01", "Yalnız rehber cümle içeren kontrol istemi"),
               ("CDPE", "Bağlaç tabanlı söylem istemi zenginleştirme (Connective Discourse Prompt Enrichment)"),
               ("CoT", "Düşünce zinciri (Chain of Thought)"), ("DDİ", "Doğal dil işleme"),
               ("Dxx", "DDİ zenginleştirme yöntemi kimliği (D04–D27)"), ("GA", "Güven aralığı"),
               ("LLM", "Büyük dil modeli (Large Language Model)"), ("MDE", "Saptanabilir en küçük etki (Minimum Detectable Effect)"),
               ("MOR", "MORABLES veri seti"), ("NER", "Adlandırılmış varlık tanıma (Named Entity Recognition)"),
               ("-ng", "Rehber cümlesiz yöntem varyantı (no guidance)"), ("PDTB", "Penn Discourse TreeBank"),
               ("POS", "Sözcük türü (Part of Speech)"), ("PUM", "Mekanizma analizi çalışma paketi"),
               ("SRL", "Anlamsal rol etiketleme (Semantic Role Labeling)"), ("W2V", "Sözcük vektörü komşuları (GloVe ile)"),
               ("WSD", "Sözcük anlam belirginleştirme (Word Sense Disambiguation)")]

OZET = ("Bu çalışmada, büyük dil modellerinin (BDM) soyut anlatı anlama başarısının, kural tabanlı doğal dil işleme (DDİ) "
        "yöntemleriyle isteme eklenen dilbilimsel ve anlatısal yapı bilgisiyle artırılıp artırılamayacağı incelenmiştir. "
        "Hikâyeye uyan atasözünü, fablın dersini ve analojik eşi bulmayı gerektiren dört veri setinden (BIG-bench, ARN, MORABLES, "
        "AnaloBench) seçilen sorular, altı güncel BDM'ye sorulmuştur. İlk aşamada 400 soruda 12600 cevap toplanmış; adlandırılmış "
        "varlık ve sözcük vektörü eklemenin doğruluğu artırmadığı görülmüştür. Ardından genel amaçlı (WordNet, bağımlılık, anlamsal "
        "rol, söylem), bağlaç tabanlı ve hedefli anlatı yöntemlerinden (amaç–sonuç, kırılma noktası, durum geçişi, ilişkisel "
        "soyutlama, uyarlanabilir yönlendirme) oluşan 25'ten fazla yöntem geliştirilmiştir. Yöntemler 4828 çağrılık deneylerde, aynı "
        "soru ve model çiftlerinde temel istemle eşleştirilerek karşılaştırılmıştır. Değerlendirmede aynı istemin tekrarındaki cevap "
        "değişimi (gürültü tabanı) ayrıca ölçülmüş, son aşamadaki hipotezler önceden kayıt altına alınmış ve en umut verici yöntem "
        "daha önce kullanılmamış 152 soruda bağımsız olarak sınanmıştır. 32 değerlendirmenin hiçbirinde temel istem, Holm "
        "düzeltmesinden sonra anlamlı biçimde geçilememiştir. İlişkisel soyutlama yöntemi bağımsız testte +0.4 puan "
        "[%95 GA " + M + "1.5, 2.4] fark vermiştir. Zor sorularda ve küçük alt gruplarda gözlenen kazanımların seçim etkisi, "
        "ortalamaya dönüş ve çoklu karşılaştırmayla açıklanabildiği gösterilmiştir. Model hatalarının sistematik olduğu, aynı yanlış "
        "seçenekte birleştiği ve yüzeysel sözcük benzerliğiyle açıklanamadığı bulunmuştur. Sonuçlar, güçlü BDM'lerde kural tabanlı "
        "yapı bilgisinin isteme eklenmesinin soyut anlatı anlama doğruluğunu ölçülebilir biçimde değiştirmediğini göstermektedir.")
OZET_KW = "Anahtar kelimeler: Büyük dil modelleri, Doğal dil işleme, İstem zenginleştirme, Ön kayıt, Soyut anlatı anlama"

ABSTRACT = ("This study investigates whether the abstract narrative understanding of large language models (LLMs) can be "
            "improved by adding linguistic and narrative structure, extracted with rule-based natural language processing (NLP) "
            "methods, to the prompt. Questions from four datasets that require identifying the proverb that fits a story, the "
            "moral of a fable, or an analogous story (BIG-bench, ARN, MORABLES, AnaloBench) were posed to six current LLMs. In the "
            "first stage, 12,600 answers were collected on 400 questions, and adding named-entity and word-vector information did "
            "not increase accuracy. More than 25 methods were then developed, covering general-purpose enrichment (WordNet, "
            "dependency, semantic roles, discourse), connective-based enrichment and targeted narrative methods (goal–outcome, "
            "turning point, state change, relational abstraction, adaptive routing). In experiments with 4,828 calls, each method "
            "was compared with the base prompt on the same question–model pairs. The answer change between repeated identical "
            "prompts (noise floor) was measured separately, the hypotheses of the final stage were preregistered, and the most "
            "promising method was tested on 152 previously unused questions. In none of the 32 evaluations did a method "
            "significantly outperform the base prompt after Holm correction. The relational abstraction method yielded +0.4 points "
            "[95% CI " + M + "1.5, 2.4] in the independent test. Gains observed on hard questions and in small subgroups were shown "
            "to be explainable by selection effects, regression to the mean and multiple comparisons. Model errors were found to be "
            "systematic, to converge on the same wrong option and not to be explained by surface lexical similarity. The results "
            "indicate that adding rule-based structural information to the prompt does not measurably change the abstract narrative "
            "understanding accuracy of strong LLMs.")
ABSTRACT_KW = ("Keywords: Abstract narrative understanding, Large language models, Natural language processing, "
               "Preregistration, Prompt enrichment")


# ================================================================ 1. GİRİŞ
def giris(b):
    b.p("Büyük dil modelleri (BDM), soru yanıtlama, özetleme, çeviri ve metin üretimi gibi görevlerde yüksek başarım "
        "göstermektedir " + c("brown2020", "bommasani2021") + ". Bununla birlikte bir hikâyeden ders çıkarmak, anlatıya uyan "
        "atasözünü bulmak ya da iki anlatı arasındaki analojiyi görmek, yüzeysel sözcük eşleşmesinden farklı bir yetenek "
        "gerektirmektedir. Bu görevlerde doğru cevap anlatının açık sözcüklerinde değil, olaylar arasındaki ilişkiden çıkarılan "
        "genellenebilir iletide yer almaktadır. Bu çalışmada söz konusu yetenek \"soyut anlatı anlama\" olarak adlandırılmıştır. "
        "Tez başlığındaki \"soyut konuşma anlama\" ifadesi de bu anlamda, yazılı anlatı metinlerinin örtük iletisini kavrama "
        "olarak kullanılmıştır.")
    b.p("Geniş kapsamlı değerlendirmeler, BDM başarımının görev türüne ve istemin biçimine duyarlı olduğunu göstermektedir "
        + c("srivastava2023", "wei2022b", "sclar2024") + ". Anlatı anlama ve mecaz yorumlama çalışmalarında da modellerin olay "
        "örgüsünü ve örtük anlamı izlemede hata yaptığı bildirilmiştir " + c("zhu2023", "ichien2024") + ". Başarım istemin "
        "yapısına bağlıysa, model değiştirilmeden yalnız girdi düzenlenerek bir kazanım elde edilmesi beklenebilir. Bu beklentiden "
        "hareketle tezde, şeffaf ve ucuz kural tabanlı doğal dil işleme (DDİ) araçlarıyla anlatıdan çıkarılan yapının (varlıklar, "
        "anlam ilişkileri, bağımlılıklar, anlamsal roller, söylem ilişkileri, amaç–sonuç ve ilişki yapıları) isteme eklenmesinin "
        "soyut anlatı anlama doğruluğunu artırıp artırmadığı sınanmıştır.")
    b.p("Çalışmada şu araştırma soruları ele alınmıştır:")
    b.bullets([("AS1. ", "Genel amaçlı dilbilimsel zenginleştirme (varlık, WordNet, bağımlılık, rol, söylem) BDM'lerin soyut "
                         "anlatı anlama doğruluğunu artırır mı?"),
               ("AS2. ", "Anlatının belirli bir yapısını hedefleyen yöntemler (amaç–sonuç, kırılma noktası, durum geçişi, "
                         "ilişkisel soyutlama) doğruluğu artırır mı?"),
               ("AS3. ", "Modellerin hataları hangi düzeyde ortaya çıkmaktadır: dil yüzeyinde mi, yorumda mı, yoksa etiketin "
                         "kendisinde mi?"),
               ("AS4. ", "Gözlenen kazanımlar, aynı istemin tekrarındaki doğal cevap değişiminden (gürültü tabanı) ayırt "
                         "edilebilir mi?")])
    b.p("Tezin katkıları şunlardır: (i) dört veri setinde altı güncel BDM için 12600 cevaplık temel ölçüm; (ii) üretken model "
        "kullanmayan 25'ten fazla kural tabanlı zenginleştirme yöntemi ve bunların eşleştirilmiş karşılaştırması; (iii) gürültü "
        "tabanının ayrıca ölçüldüğü, hipotezlerin önceden kayıt altına alındığı ve en iyi adayın bağımsız soru kümesinde "
        "sınandığı bir değerlendirme protokolü; (iv) model hatalarının ve etiket belirsizliğinin çözümlenmesi; (v) bütün istem, "
        "cevap ve maliyet kayıtlarının açık veri olarak sunulması.")
    b.p("Çalışmanın kapsamı İngilizce, çoktan seçmeli soru biçimiyle sınırlıdır. Zenginleştirmede üretken dil modeli, bilgi "
        "getirme (RAG), ajan ve ince ayar kullanılmamış; her soru ve yöntem için hedef modele tek çağrı yapılmıştır. Doğru cevap "
        "bilgisi hiçbir aşamada DDİ yöntemlerine verilmemiştir.")
    b.p("Tezin ikinci bölümünde ilgili literatür, üçüncü bölümünde veri setleri, modeller, yöntemler ve deney tasarımı "
        "anlatılmıştır. Dördüncü bölümde bütün deneylerin bulguları verilmiş, beşinci bölümde bulgular değerlendirilip "
        "karşılaştırılmış ve sonuçlar özetlenmiştir.")


# ================================================================ 2. KAYNAK BİLDİRİŞLERİ
def kaynak_bildirisleri(b):
    b.p("Bu bölümde literatür genelden özele doğru ele alınmıştır: önce dil modellerinin gelişimi ve istem tasarımı, ardından "
        "soyut anlatı anlama ve analoji, kullanılan veri setleri, DDİ çıktılarıyla girdi zenginleştirme ve son olarak BDM "
        "değerlendirmesinin güvenilirliği özetlenmiştir.")

    b.h("Dil Modellerinin Gelişimi", 2)
    b.p("Sinirsel dil modelleme çalışmaları, sözcükleri sürekli vektör uzaylarında temsil ederek alanın temelini oluşturmuştur "
        + c("bengio2003", "collobert2008") + ". Sözcük gömme yöntemleri anlamsal yakınlığı vektör uzayında temsil etmiş "
        + c("mikolov2013", "pennington2014") + "; diziden diziye öğrenme ve dikkat düzeneği bağlamın modellenmesini "
        "güçlendirmiştir " + c("sutskever2014", "bahdanau2015") + ". Dönüştürücü mimarisi dikkati merkezî bileşen hâline "
        "getirmiş " + c("vaswani2017") + ", çift yönlü ön eğitim ve metinden metne çerçeve dil anlama görevlerinde güçlü sonuçlar "
        "vermiştir " + c("devlin2019", "liuy2019", "raffel2020") + ".")
    b.p("Ölçeklenen üretici modeller az örnekli ve sıfır örnekli öğrenme davranışlarını görünür kılmış " + c("brown2020") +
        "; model büyüklüğü, veri ve hesaplama arasındaki ilişkiler ölçekleme yasalarıyla tanımlanmıştır "
        + c("kaplan2020", "hoffmann2022") + ". Temel model literatürü ise ölçek artışının güvenilirlik, açıklanabilirlik ve "
        "önyargı sorunlarını kendiliğinden çözmediğini vurgulamıştır " + c("bommasani2021", "bender2021") + ". Bu tezde "
        "kullanılan altı model de bu ölçeklenmiş üretici model ailesindendir.")

    b.h("Akıl Yürütme ve İstem Tasarımı", 2)
    b.p("BIG-bench, 200'den fazla görevle BDM yeteneklerinin görev türüne göre büyük farklılık gösterdiğini ortaya koymuştur "
        + c("srivastava2023") + ". Bu görevlerin zor alt kümesinde düşünce zinciriyle istem vermenin başarımı artırdığı "
        "gösterilmiştir " + c("suzgun2023") + ". Ara akıl yürütme adımlarının istemde örneklenmesi " + c("wei2022b") +
        ", örnek vermeden adım adım düşünmeye yönlendirme " + c("kojima2022") + ", birden çok akıl yürütme yolunun "
        "oylanması " + c("wang2023") + " ve akıl yürütmeyle eylemin birleştirilmesi " + c("yao2023") + " bu çizginin başlıca "
        "yöntemleridir. Bazı yeteneklerin yalnız belirli bir ölçeğin üzerinde ortaya çıktığı da tartışılmıştır " + c("wei2022a") + ".")
    b.p("Bu çalışmalar istemin model davranışında belirleyici olduğunu göstermektedir. Ancak istem duyarlılığı iki yönlüdür: "
        "anlamı değiştirmeyen biçim farklarının (ayırıcı, büyük–küçük harf, boşluk) bile doğrulukta büyük oynamalara yol "
        "açabildiği bildirilmiştir " + c("sclar2024") + ". Dolayısıyla bir istem değişikliğinin etkisi, biçim değişikliğinin "
        "kendi etkisinden ayrılmadan yorumlanamaz. Bu tezde rehber cümle kontrolü (C01) ve hedefsiz yapı kontrolü (D24) bu "
        "amaçla kullanılmıştır.")

    b.h("Soyut Anlatı Anlama ve Analoji", 2)
    b.p("Soyut anlatı anlama, akıl yürütme literatürünün özel bir alt alanıdır. Winograd şemaları " + c("levesque2012") +
        ", hikâye tamamlama " + c("mostafazadeh2016") + ", sağduyu soru yanıtlama " + c("talmor2019") + ", olay devamı "
        "tahmini " + c("zellers2019") + " ve sosyal çıkarım " + c("sap2019") + " veri setleri, modellerin yüzeysel örüntülerin "
        "ötesinde bağlamsal ilişki kurma kapasitesini ölçmek için geliştirilmiştir. Anlatı anlama üzerine yapılan bir "
        "derlemede, karakterlerin ve olay örgüsünün izlenmesinin DDİ modelleri için hâlâ açık bir sorun olduğu belirtilmiştir "
        + c("zhu2023") + ".")
    b.p("Mecaz ve atasözü yorumlama, soyut anlamanın kavramsal ve kültürel boyutunu öne çıkarır. Kavramsal mecaz kuramı, "
        "soyut kavramların somut deneyim alanları üzerinden anlaşıldığını ileri sürmüştür " + c("lakoff1980") + ". DDİ'de mecaz "
        "modelleri sistematik olarak derlenmiş " + c("shutova2010") + ", güncel bir çalışmada ise bir BDM'nin yeni mecazları "
        "yorumlamada insanlara yakın başarım gösterdiği bildirilmiştir " + c("ichien2024") + ".")
    b.p("Analojik akıl yürütmenin kuramsal temelini yapı eşleme kuramı oluşturur. Bu kurama göre iki durum arasındaki analoji, "
        "nesnelerin yüzeysel özelliklerinin değil, aralarındaki ilişkilerin eşlenmesiyle kurulur " + c("gentner1983") + ". "
        "Bir fablın dersi de büyük ölçüde ilişkiseldir: karakterlerin adları değil, aralarındaki güven, aldatma ya da zarar "
        "ilişkisi dersi belirler. Bu tezdeki ilişkisel soyutlama yöntemi (D22) bu kurama dayanılarak tasarlanmıştır.")

    b.h("Kullanılan Veri Setleri", 2)
    b.p("BIG-bench'in abstract_narrative_understanding görevi, kısa bir anlatıya en iyi uyan atasözünün beş seçenek arasından "
        "seçilmesini ister " + c("srivastava2023") + ". ARN (Analogical Reasoning on Narratives), bir sorgu anlatısının iki aday "
        "anlatıdan hangisiyle analojik olduğunun belirlenmesini isteyen ikili bir görevdir. Veri seti yaklaşık 1100 üçlüden "
        "oluşur ve yakın (aynı alan) ile uzak (farklı alan) analojileri ayırır. Yazarlar, modellerin yakın analojileri büyük "
        "ölçüde tanıdığını, ancak uzak analojilerde en büyük modellerin bile zorlandığını bildirmiştir " + c("sourati2024") + ".")
    b.p("AnaloBench, insanlar tarafından yazılmış 340 analojiden oluşan ve hikâye uzunluğu arttıkça analoji bulmanın nasıl "
        "değiştiğini ölçen bir veri setidir. Yazarlar, ölçek artışının kısa hikâyelerde yararlı olduğunu, uzun hikâyelerde ise "
        "insan ile en iyi model arasındaki farkın belirgin biçimde büyüdüğünü göstermiştir " + c("ye2024") + ". MORABLES, "
        "çoğunluğu Batı edebiyatından 709 fabl ve kısa hikâyeden oluşur; her hikâyenin doğru dersi, hikâyenin bir alt olayından "
        "çıkan ders ya da sıfatlara dayalı ders gibi denetimli çeldiricilerle birlikte verilir. Yazarlar, büyük modellerin "
        "başarılı olduğunu ancak gerçek ahlaki çıkarım yerine hikâye olaylarıyla tema eşleştirmesine dayanabildiğini ileri "
        "sürmüştür " + c("marcuzzo2025") + ".")

    b.h("DDİ Çıktılarıyla Girdi Zenginleştirme", 2)
    b.p("Klasik DDİ işlem hatları sözcükleme, sözcük türü etiketleme, adlandırılmış varlık tanıma ve bağımlılık çözümlemesini "
        "bir arada sunar " + c("toutanova2003", "manning2014") + ". Bu tezde aynı işlevler spaCy " + c("honnibal2020") + " ve "
        "NLTK " + c("bird2009") + " ile yerel olarak uygulanmıştır. Sözcüklerin üst kavramları ve anlam ilişkileri WordNet "
        "sözlüksel veritabanından " + c("miller1995") + ", bağlama uygun anlam ise sözlük tanımlarının örtüşmesine dayanan "
        "Lesk algoritmasıyla " + c("lesk1986") + " elde edilebilir.")
    b.p("Anlamsal rol etiketleme, bir yüklemin kim tarafından, kime, ne amaçla gerçekleştirildiğini belirler " + c("gildea2002") +
        ". Söylem düzeyinde ise Penn Discourse TreeBank, bağlaçlarla kurulan karşıtlık, neden ve zaman ilişkilerini iki argüman "
        "arasında tanımlar " + c("prasad2008") + ". Tezdeki rol (D07-rb) ve söylem (D08) yöntemleri bu çerçevelerden "
        "esinlenmiş, ancak öğrenilmiş modeller yerine kurallarla uygulanmıştır; bu nedenle gerçek bir SRL ya da PDTB "
        "ayrıştırıcısı olarak değerlendirilmemelidir.")
    b.p("Dış bilginin modele istem düzeyinde verilmesi, model ağırlıklarını değiştirmeden uygulanabildiği için çekici bir "
        "seçenektir. Anlamsal benzerliğe dayalı yaklaşımlar ise cümle gömmeleri " + c("reimers2019") + " ve yaklaşık en yakın komşu "
        "aramasıyla " + c("malkov2020", "johnson2021") + " ilgili bilgiyi seçer; seçilen bilginin hem ilgili hem çeşitli olması "
        "için ilgililik ile yenilik dengelenebilir " + c("carbonell1998") + ". Bu tezde vektör veritabanı ve bilgi getirme "
        "kapsam dışında tutulmuş, yalnız anlatının kendisinden kural tabanlı olarak çıkarılan yapı kullanılmıştır. Bu tercih, "
        "eklenen bilginin kaynağını denetlenebilir kılmakta ve doğru cevabın dışarıdan sızmasını engellemektedir.")

    b.h("BDM Değerlendirmesinin Güvenilirliği", 2)
    b.p("Bir istem müdahalesinin etkisi, ölçme aracının ayırt ediciliğine de bağlıdır. Yaygın veri setlerinin zamanla doygunluğa "
        "ulaştığı ve üst sıradaki modelleri ayıramaz hâle geldiği gösterilmiştir " + c("akhtar2026") + "; madde tepki kuramına "
        "dayalı çözümlemeler de veri setlerinin ölçme niteliğinde sorunlar bulunduğunu ortaya koymuştur " + c("zhou2025") + ".")
    b.p("Aynı soru ve model çiftlerinde iki koşulun karşılaştırılması eşleştirilmiş veri üretir. Eşleştirilmiş ikili sonuçlar "
        "için McNemar testi " + c("mcnemar1947") + ", dağılım varsayımı gerektirmeyen güven aralıkları için bootstrap "
        + c("efron1979") + ", çok sayıda karşılaştırmada birinci tür hatayı denetlemek için Holm düzeltmesi " + c("holm1979") +
        " kullanılmaktadır. Birden çok değerlendiricinin (bu çalışmada modellerin) uyuşması Fleiss kappa ile ölçülebilir "
        + c("fleiss1971") + ".")
    b.p("Küçük örneklemli ve çok sayıda karşılaştırma içeren çalışmalarda yayımlanan etkilerin abartılı çıkması beklenir: "
        "istatistiksel gücü düşük çalışmalarda anlamlı bulunan etkilerin önemli bir kısmı yanlış pozitif ya da şişirilmiş "
        "tahmindir " + c("ioannidis2005", "button2013") + ". Uç değerlere göre seçilen gruplarda ikinci ölçümün ortalamaya "
        "yaklaşması (ortalamaya dönüş) da bir müdahale etkisi gibi görünebilir " + c("barnett2005") + ". Hipotezlerin ve analiz "
        "planının veriden önce kayıt altına alınması (ön kayıt), keşifsel bulguların doğrulayıcı bulgulardan ayrılması için "
        "önerilmektedir " + c("nosek2018") + ".")

    b.h("Araştırma Boşluğu", 2)
    b.p("Literatür, istem yapısının BDM başarımını etkilediğini ve soyut anlatı anlamanın güçlü modeller için bile zor "
        "olduğunu göstermektedir. Buna karşılık, kural tabanlı DDİ çıktısının güçlü BDM'lerin soyut anlatı anlama başarımına "
        "etkisini; gürültü tabanını ayrıca ölçen, kontrol koşulları kullanan, hipotezleri önceden kaydeden ve en iyi adayı "
        "bağımsız soru kümesinde sınayan sistematik bir çalışmaya rastlanmamıştır. Bu tez söz konusu boşluğu doldurmayı "
        "amaçlamaktadır.")


# ================================================================ 3. MATERYAL VE YÖNTEM
def yontem(b):
    b.p("Bu bölümde veri setleri, modeller, deney altyapısı, istem şablonu, DDİ yöntemleri, deney tasarımı ve istatistiksel "
        "çözümleme anlatılmıştır. Bir gözlemin (soru × model × koşul) işlem akışı Şekil 3.1'de verilmiştir.")
    b.fig("sekil_3_01_deney_akisi.png", "Bir gözlemin işlem akışı. Doğru cevap yalnız 5. adımda, ayrıştırılan cevapla "
          "karşılaştırmak için kullanılır", 14)

    b.h("Veri Setleri", 2)
    b.p("Çalışmada dört veri seti kullanılmıştır (Çizelge 3.1). Her veri setinden 100 soru, 42 tohum değeriyle seçilmiş ve ana "
        "soru havuzu 400 soru olarak sabitlenmiştir. Bütün görevler çoktan seçmelidir ve modelden yalnız seçenek harfi istenir.")
    b.table("Kullanılan veri setleri",
            ["Veri seti", "Görev", "Seçenek", "Soru (ana / G3)", "Kaynak"],
            [["BIG-bench (BB)", "Anlatıya uyan atasözünü seçme", "5", "100 / —", "Srivastava vd. (2023)"],
             ["ARN", "Analojik anlatıyı seçme", "2", "100 / 50", "Sourati vd. (2024)"],
             ["MORABLES (MOR)", "Fablın dersini seçme", "5", "100 / 90", "Marcuzzo vd. (2025)"],
             ["AnaloBench (ANB)", "Uzun hikâyede analojik eşi seçme", "4", "100 / 12", "Ye vd. (2024)"]],
            widths=[3.0, 5.0, 1.6, 2.6, 3.6], font=9.5)
    for k in ("srivastava2023", "sourati2024", "marcuzzo2025", "ye2024"):
        CITED.add(k)
    b.p("MORABLES seçenekleri denetimli çeldirici sınıfları içerir: hikâyenin bir alt olayından çıkan ders (partial_story), "
        "hikâyedeki sıfatlara dayanan ders (based_on_adjectives), ilgisiz sıfatlar eklenmiş ders (injected_adjectives) ve benzer "
        "karakterli başka bir fablın dersi (similar_characters). Bu sınıflar, hata çözümlemesinde modelin hangi tür çeldiriciye "
        "yöneldiğini belirlemek için kullanılmıştır.")
    b.p("Bağımsız doğrulama (Faz G3) için ana havuzda yer almayan 152 soru, aynı kaynak dosyalardan ve aynı dönüştürmeyle "
        "seçilmiştir. Aynı kaynak kimliğine sahip, sorgu anlatısı ya da doğru seçeneği ana sorularda geçen ve aynı gizli dersi "
        "taşıyan sorular dışlanmıştır. Seçim, 2026 tohum değeriyle, yöntem çıktısına, zorluğa ve model cevabına bakılmadan "
        "yapılmıştır. BIG-bench görev dosyası depoda bulunmadığından G3'e dahil edilmemiş; AnaloBench'te dışlama kurallarından "
        "sonra yalnız 12 uygun soru kalmıştır.")

    b.h("Modeller ve Erişim", 2)
    b.p("Ana veride altı güncel BDM kullanılmıştır: Claude Opus 4.5, Gemini 2.5 Pro, GPT-5.2, Grok-4.7 (BIG-bench'in ilk "
        "koşusunda Grok-3), DeepSeek-R1 ve Llama-4-Scout. Deney aşamasında maliyet nedeniyle model sayısı azaltılmıştır: Faz D'de "
        "altı modelin tamamı, bağlaç deneylerinde beş model, sonraki aşamalarda GPT-5.2, Llama-4-Scout ve DeepSeek-R1 "
        "kullanılmıştır. Yöntemlerin ilk elemesi (Faz 1) iki düşük maliyetli pilot modelle yapılmıştır.")
    b.p("Modellere tek bir ağ geçidi (Vercel AI Gateway) üzerinden, sistem istemi olmadan tek bir kullanıcı mesajıyla erişilmiştir. "
        "Deney yapılandırmasında sıcaklık 0 ve model bazında 2048–8192 çıktı belirteci sınırı istenmiştir. Buna rağmen aynı "
        "istemin tekrarında cevapların değişebildiği görülmüş ve bu değişim gürültü tabanı olarak ayrıca ölçülmüştür (Bölüm 4.3).")

    b.h("Deney Altyapısı", 2)
    b.p("Bütün sorular, istemler, cevaplar, belirteç kullanımları ve maliyetler bir PostgreSQL veritabanında saklanmıştır. Ana "
        "veri (questions ve model_responses tabloları) salt okunur tutulmuş, deneyler yalnız lab_* tablolarına yazılmıştır. "
        "Örneklem manifestleri veritabanı tetikleyicileriyle değiştirilemez kılınmıştır. Her istek; istem özeti, üretim ayarları, "
        "yöntem sürümü ve tekrar numarasından türetilen bir anahtarla kaydedilmiş, böylece önbellek ile gerçek tekrarlar "
        "birbirinden ayrılmıştır. Ücretli çağrılar yalnız açık onayla başlatılmış ve her deney için bütçe sınırı uygulanmıştır. "
        "Sonuçlar salt okunur bir panelde izlenmiştir.")

    b.h("İstem Şablonu", 2)
    b.p("Deney aşamasındaki bütün koşullar aynı şablondan (v2.0) üretilmiştir. Temel istem B00; veri setinin görev talimatını, anlatıyı, seçenekleri "
        "ve \"Answer: <harf>\" biçimindeki cevap talimatını içerir. C01, B00'a yalnız bir rehber cümle ekler ve DDİ çıktısı "
        "içermez; istem değişikliğinin etkisini DDİ bilgisinin etkisinden ayırmak için kullanılmıştır. Dxx yöntemleri, seçeneklerden "
        "sonra \"otomatik olarak çıkarılmıştır, hata içerebilir\" uyarısıyla başlayan ayrı bir bilgi bloğu ekler. Faz 1'de bloğa "
        "rehber cümle de eşlik etmiş, -ng varyantlarında rehber cümle çıkarılmıştır. Faz G'de istemde yönlendirici ifadeler "
        "(örneğin \"adım adım düşün\") kullanılması testle engellenmiştir. Anlatının kendisi hiçbir yöntemde değiştirilmemiştir. "
        "Bir B00 ve D22 istem örneği EK 1'de verilmiştir.")
    b.p("Bir yöntem anlatıda işleyeceği yapıyı bulamazsa blok boş kalır ve istem B00 ile birebir aynı olur (fallback). Bu "
        "çiftler, aynı istemin eşzamanlı tekrarı olarak gürültü tabanının ölçülmesinde de kullanılmıştır.")

    b.h("DDİ Zenginleştirme Yöntemleri", 2)
    b.p("Bütün yöntemler deterministik ve yereldir: spaCy en_core_web_sm modeli, NLTK WordNet, GloVe vektörleri ve elle "
        "yazılmış sözlükler kullanılmıştır. Üretken dil modeli, bilgi getirme ve ince ayar kullanılmamıştır. Yöntemler, "
        "hedefledikleri bilgiye göre dört ailede toplanmıştır (Çizelge 3.2).")
    b.table("Zenginleştirme yöntemleri",
            ["Aile", "Kimlik", "Eklenen bilgi"],
            [["Temel ölçüm", "D02, D03", "spaCy varlık ve sözcük türü etiketleri (NER); NER'e ek olarak GloVe komşu sözcükleri (NER+W2V)"],
             ["Genel amaçlı (Faz 1)", "D04", "WordNet üst kavramı (en sık anlam)"],
             ["", "D05", "Lesk anlam belirginleştirme + WordNet; belirsiz durumda çekimser"],
             ["", "D06", "Bağımlılık ilişkileri (yüklem, özne, nesne, olumsuzluk)"],
             ["", "D07-rb", "Kural tabanlı anlamsal rol (eden, etkilenen, amaç, zaman, yer)"],
             ["", "D08", "Açık bağlaçla kurulan söylem ilişkisi ve argümanları"],
             ["", "D09, D10", "Rol ve söylem çerçevelerinin seçici (en çok 8) ve filtresiz (yoğun kontrol) birleşimi"],
             ["Teşhis sonrası", "X01, D11", "Yapılandırılmış düşünce zinciri (teşhis); anlatı dönüm noktası"],
             ["Bağlaç", "D13–D16", "Bağlaç yan cümleleri, eş anlamlı bağlaçlar, bağlaç sınıfına göre seçenek önceliği"],
             ["", "CDPE", "Hikâye ve seçeneklerde söylem ilişkisi analizi (MINIMAL, SEMANTIC, EXTENDED)"],
             ["Hedefli anlatı (Faz G)", "D18", "Amaç–sonuç (ulaşıldı / ulaşılamadı / belirsiz)"],
             ["", "D19, D21", "Tek kırılma noktası; durum geçişi"],
             ["", "D22", "İlişkisel soyutlama: TRUST, HARM, DECEIVE gibi ilişkiler, tür kimliğine indirgenmiş argümanlar, kiplik"],
             ["", "D24", "Numaralı özne–yüklem–nesne olay listesi (hedefsiz yapı kontrolü)"],
             ["", "D25", "Uyarlanabilir yönlendirme: kurala göre soru başına tek yöntem, yoksa B00"],
             ["Mekanizma (PUM)", "D27", "D22 ilişkilerinin anlam, rol/kip ve önem süzgeçleriyle elenmesi"]],
            widths=[3.4, 2.0, 10.4], font=9, left_cols=(0, 2))
    b.p("Hedefli anlatı yöntemleri, ön analizlerde gözlenen hata türlerine göre tasarlanmıştır. Örneğin D18, hikâyenin bir alt "
        "olayından ders çıkarma (partial_story) hatasını; D19, son kıvrımın atlanmasını; D22 ise sözcük yerine ilişki düzeyinde "
        "eşlemeyi hedeflemiştir " + c("gentner1983") + ". D24, belirli bir hatayı hedeflemeyen yapı bilgisinin etkisini ölçmek "
        "için kontrol olarak tasarlanmıştır.")

    b.h("Sızıntı Önleme ve Kalite Denetimi", 2)
    b.p("Yöntemlere yalnız metin verilmiş; doğru cevap, soru kimliği ve meta veri hiçbir yönteme aktarılmamıştır. Bu kural, "
        "yöntem arayüzü (enrich(metin, ayar)) ve kaynak kodu üzerinde çalışan otomatik testlerle denetlenmiştir. Deneylerden "
        "önce Faz 1 yöntemleri (D04–D10) 400 sorunun tamamında çalıştırılmış (Faz 0); işleme hatası görülmemiş ve anlatı metni "
        "bütün istemlerde değişmeden korunmuştur. D22'nin bağımsız testte modele gönderdiği ilişkiler ayrıca kör bir LLM denetimiyle "
        "doğru, yanlış ve belirsiz olarak etiketlenmiştir (PUM 01). Bu etiketler insan denetimiyle doğrulanmamıştır.")

    b.h("Deney Tasarımı", 2)
    b.p("Deneyler aşamalı olarak yürütülmüş ve her aşamanın raporu onaylanmadan bir sonraki aşamaya geçilmemiştir. Bütün "
        "koşullar aynı (soru, model) çiftlerinde temel istemle eşleştirilmiştir. Aşamalar şunlardır:")
    b.bullets([("Temel ölçüm: ", "400 soru × 6 model × 3 istem türü (özgün, NER, NER+W2V); 7 koşuda 12600 cevap."),
               ("Faz 1 (eleme): ", "Zorluğa göre katmanlı 40 soru (her veri setinden 2 kolay, 4 orta, 4 zor) × 2 pilot model. "
                                   "Zorluk, sorunun özgün istemdeki altı model ortalaması doğruluğundan hesaplanmıştır."),
               ("Faz D (teşhis): ", "Altı modelin özgün istemde doğruluğu %20 ve altında olan 35 soru (zor 35) × 6 model; "
                                    "yapılandırılmış düşünce zinciri ve hata kodlaması."),
               ("Faz E/F ve CDPE: ", "Zor 35 üzerinde bağlaç yöntemleri."),
               ("Faz G0: ", "Ana verideki cevaplar üzerinde ücretsiz tarihsel analizler (uyuşma, yanlış birleşmesi, literalizm, "
                            "anlatı öznitelikleri, güç)."),
               ("Faz G1–G2: ", "Önceden kayıtlı hipotezlerle hedefli yöntemler; G1 zor 35, G2 daha önce kullanılmamış ve "
                               "zorluğa göre dengelenmiş 43 soru. B00 her koşuda yöntemlerle eşzamanlı yeniden çekilmiştir."),
               ("Faz G3: ", "En umut verici aday D22'nin, önceden kayıtlı iki hipotezle 152 bağımsız soruda doğrulanması."),
               ("PUM 01–02: ", "Yeni model çağrısı yapılmadan, mevcut kayıtlar üzerinde mekanizma analizleri.")])
    b.p("Faz G'de hipotezler, analiz planı ve karar kuralları koşudan önce sürüm denetimine işlenerek kayıt altına alınmıştır "
        + c("nosek2018") + ". Önceden kayıtlı olmayan bütün alt grup sonuçları keşifsel olarak raporlanmıştır.")

    b.h("İstatistiksel Çözümleme", 2)
    b.p("Bir yöntemin etkisi, n eşleştirilmiş gözlem üzerinden doğruluk farkı olarak hesaplanmıştır:")
    b.p("Δ = 100 × (1/n) Σ (yᵢᴰ − yᵢᴮ)", align=1)
    b.p("Burada yᵢᴰ ve yᵢᴮ, i. (soru, model) çiftinde sırasıyla yöntemin ve B00'ın doğru (1) ya da yanlış (0) olmasını gösterir. "
        "%95 güven aralıkları, aynı soruya ait model cevaplarının bağımlılığını korumak için soru düzeyinde yeniden örnekleme "
        "yapan bootstrap ile 10000 tekrarla hesaplanmıştır " + c("efron1979") + ". Anlamlılık, uyumsuz çiftlere (düzelen ve "
        "bozulan) dayanan kesin McNemar testiyle sınanmıştır " + c("mcnemar1947") + ". Aynı aşamadaki çoklu karşılaştırmalarda "
        "Holm düzeltmesi uygulanmıştır " + c("holm1979") + ".")
    b.p("Gürültü tabanı, aynı istemin aynı modele iki kez sorulduğu çiftlerde cevabın değişme oranı olarak ölçülmüştür. Modeller "
        "arası uyuşma Fleiss kappa ile " + c("fleiss1971") + ", %80 güçle saptanabilecek en küçük etki (MDE80) eşleştirilmiş "
        "tasarım için hesaplanmıştır. Bütün analizler betiklerle yapılmış ve sonuçlar rapor dosyalarına yazılmıştır.")


# ================================================================ EKLER
B00_ORNEK = '''Abstract Narrative Understanding Test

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

Respond with only the letter of the correct option (A, B, C, D or E), in exactly this format:
Answer: <letter>'''

D22_BLOK = '''Additional linguistic structure (automatically extracted from the narrative by NLP tools; it may contain errors):
GAIN(they, ENTITY_1)
Arguments: ENTITY_1 = next'''


def _txt(el):
    return "".join(x.text or "" for x in el.iter(qn("w:t"))).strip()


def ekler_simgeler(b):
    body = b.body()
    # --- simgeler ve kısaltmalar
    start = next(e for e in body if _txt(e) == "SİMGELER VE KISALTMALAR")
    el, tbls = start.getnext(), []
    while el is not None and _txt(el) != "EKLER DİZİNİ":
        if el.tag == qn("w:tbl"):
            tbls.append(el)
        elif _txt(el).startswith("Bu çalışmada kullanılmış"):
            b._set(el, "Bu çalışmada kullanılmış simgeler ve kısaltmalar, açıklamalarıyla aşağıda alfabetik sırayla sunulmuştur.")
        el = el.getnext()
    fill_table(tbls[0], SIMGELER)
    fill_table(tbls[1], sorted(KISALTMALAR, key=lambda x: x[0].lstrip("-").casefold()))

    # --- ekler
    ek1 = next(e for e in body.iter(qn("w:p")) if _txt(e) == "Ek 1. Ek Adı")
    ek2 = next(e for e in body.iter(qn("w:p")) if _txt(e) == "Ek 2. Ek Adı")
    b._set(ek1, "Ek 1. Temel istem (B00) ve ilişkisel soyutlama (D22) örneği")
    b._set(ek2, "Ek 2. Veri, kod ve yeniden üretim")
    # Ek 1 ile Ek 2 arasındaki boş paragrafları temizle
    el = ek1.getnext()
    while el is not None and el is not ek2:
        nxt = el.getnext()
        if el.tag == qn("w:p") and not _txt(el) and el.find(".//" + qn("w:sectPr")) is None and el.find(".//" + qn("w:br")) is None:
            body.remove(el)
        el = nxt

    def para(text, after, mono=False, size=10, italic=False):
        par = b.doc.add_paragraph(style=b.st["TezMetin15"])
        par.paragraph_format.first_line_indent = Cm(0)
        if mono:
            par.paragraph_format.line_spacing = 1.0
            par.paragraph_format.space_after = Pt(0)
        r = par.add_run(text)
        r.italic = italic
        if mono:
            r.font.name = "Courier New"
            r.font.size = Pt(size)
        after.addnext(par._p)
        return par._p

    cur = para("Aşağıdaki istem, BIG-bench görevinden bir soru için B00'ın tam metnidir. D22 isteminde aynı metne, seçeneklerden "
               "sonra ve cevap talimatından önce ilişki bloğu eklenir. Bu örnekte çıkarılan ilişkinin anlatıyı doğru yansıtmadığı "
               "görülmektedir; yöntemlerin hata içerebildiği istemde de belirtilmiştir.", ek1)
    for line in B00_ORNEK.split("\n"):
        cur = para(line, cur, mono=True)
    cur = para("D22 bloğu (yalnız D22 isteminde, cevap talimatından önce):", cur)
    for line in D22_BLOK.split("\n"):
        cur = para(line, cur, mono=True)

    cur = ek2
    for t in ("Çalışmanın bütün kodu, istemleri, model cevapları ve raporları açık bir depoda tutulmaktadır: "
              "github.com/PoyrazAlkan65/Improving_the_Abstract_Comprehension_Capacity_of_LLMs_Using_NLP_Methods.",
              "Data_export klasöründe veritabanının bütün tabloları Excel biçiminde ve bir veri sözlüğüyle "
              "(README_VERI_SOZLUGU.md) birlikte yer almaktadır: sorular (400 ana, 152 bağımsız), ana veri cevapları (12600), "
              "deney sonuçları (4828 çağrı; istem özeti, cevap, belirteç ve maliyet), istem metinleri, zenginleştirme çıktıları, "
              "örneklem manifestleri, yöntem ve model kayıtları.",
              "Deney raporları ve ön kayıt belgeleri docs/reports klasöründe, bu tezdeki şekilleri ve Word belgesini üreten "
              "betikler docs/tez/scripts klasöründedir. Bütün testler API çağrısı yapmadan çalışır."):
        cur = para(t, cur)
