// Genel Bakış'taki proje tanıtımı: statik metin, benchmark bağlantıları ve lisanslar.
// Bağlantılar 2026-12-03'te tek tek açılıp doğrulandı (başlık, yazar, yayın yeri, lisans).
// Sayısal sonuçlar burada YAZILMAZ; lib/compare.js overview() ile DB'den canlı gelir.

const PROJECT = {
  titleTr: 'Büyük Dil Modellerinin Soyut Anlatı Anlama Yeteneğinin Doğal Dil İşleme Yöntemleri ile İyileştirilmesi',
  titleEn: "Improving Large Language Models' Abstract Narrative Understanding through Advanced NLP Techniques",
  kind: 'Yüksek lisans tezi · 2026',
};

const BENCHMARKS = [
  {
    key: 'bigbench_abstract_narrative',
    name: 'BIG-bench Abstract Narrative Understanding',
    task: 'Hikâye → onu en iyi anlatan atasözü',
    used: '4_distractors (5 seçenek), 100 soru',
    license: 'Apache 2.0',
    note: 'Veri ePiC kaynaklı',
    links: [
      { label: 'GitHub (google/BIG-bench)', url: 'https://github.com/google/BIG-bench/tree/main/bigbench/benchmark_tasks/abstract_narrative_understanding' },
    ],
  },
  {
    key: 'arn',
    name: 'ARN — Analogical Reasoning on Narratives',
    task: 'Sorgu hikâyesi → 2 adaydan analog olanı',
    used: '100 soru; yakın/uzak benzetme × çeldirici benzerliği (yüksek/düşük)',
    license: 'CC BY 4.0',
    links: [
      { label: 'Sourati et al., TACL 12 (2024)', url: 'https://aclanthology.org/2024.tacl-1.59/' },
      { label: 'Zenodo', url: 'https://zenodo.org/records/11044026' },
    ],
  },
  {
    key: 'morables',
    name: 'MORABLES',
    task: 'Fabl → 5 seçenekten doğru ders',
    used: 'MCQA (karıştırılmış), 100 soru; çeldirici türleri etiketli',
    license: 'CC BY-NC 4.0',
    links: [
      { label: 'Marcuzzo et al., EMNLP 2025', url: 'https://aclanthology.org/2025.emnlp-main.1411/' },
      { label: 'Hugging Face', url: 'https://huggingface.co/datasets/cardiffnlp/Morables' },
    ],
  },
  {
    key: 'analobench',
    name: 'AnaloBench',
    task: 'Sorgu hikâyesi → 4 adaydan analog olanı',
    used: 'T1 Subset S10 (~10 cümle), 100 soru',
    license: 'Apache 2.0 (veri)',
    links: [
      { label: 'Ye et al., EMNLP 2024', url: 'https://aclanthology.org/2024.emnlp-main.725/' },
      { label: 'Hugging Face', url: 'https://huggingface.co/datasets/jhu-clsp/AnaloBench' },
      { label: 'GitHub', url: 'https://github.com/JHU-CLSP/AnaloBench' },
    ],
  },
];

const PLANNED = [
  'D05–D08 ablation (Sentence-BERT, dependency parsing)',
  'BIG-bench 10 ve 100 seçenekli bölümler',
  'AnaloBench S1 / S30 ve T2 (retrieval + LLM reranking, MAP / Recall@K)',
  'MORABLES adversarial bölümleri',
  'ARN ↔ BIG-bench (ePiC) örtüşme kontrolü',
  'İstatistiksel anlamlılık testleri (McNemar, bootstrap güven aralığı)',
  'Token / maliyet ölçümü',
];

module.exports = { PROJECT, BENCHMARKS, PLANNED };
