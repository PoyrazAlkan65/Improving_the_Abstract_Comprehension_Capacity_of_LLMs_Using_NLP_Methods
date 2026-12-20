"""PUM — Data_export üzerinden çevrimdışı, izlenebilir analiz paketi (canlı DB ve API kullanmaz).

Modüller:
  xlsx_io   : Data_export Excel dökümünü salt-okunur okur, '__devamN' bölünmüş hücreleri birleştirir
  d22_audit : PG3 D22 kayıt eşleştirmesi, ilişki envanteri, kör denetim, örtüşme kontrolü
  gainloss  : 456 çiftin kazanım/kayıp analizi, G3 analizinin yeniden üretimi, duyarlılık
  d27       : D22–D27 önizleme ve ablation (yeni model çağrısı yok)
  writers   : JSONL parçalama, manifest, SHA-256
  cli       : python -m lab.pum.cli run --input ../Data_export --out ../Data_export/pum
"""
SCHEMA_VERSION = "pum-1.0.0"
