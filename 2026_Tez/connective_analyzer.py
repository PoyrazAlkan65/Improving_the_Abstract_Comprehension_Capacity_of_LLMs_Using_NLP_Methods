"""Rule-based connective lookup (English) — komut satırı girişi.

Asıl modül: lab/nlp/connective_analyzer.py (kullanıcının connective_analyzer.py dosyası, 1.1.0 teknik
düzeltmeleriyle; ayrıntı: docs/CDPE.md). Bu dosya yalnız eski kullanım biçimini korur:

  python connective_analyzer.py although
  python connective_analyzer.py "Although he lost, he kept working." --text [--all]
  python connective_analyzer.py although --compare despite
"""
from lab.nlp.connective_analyzer import *  # noqa: F401,F403
from lab.nlp.connective_analyzer import main

if __name__ == "__main__":
    main()
