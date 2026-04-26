#!/bin/bash
# Ubuntu kurulum scripti
set -e

echo "=== Python ortamı kuruluyor ==="
python3 -m venv venv
source venv/bin/activate

pip install --upgrade pip -q
pip install -r requirements.txt -q

echo "=== spaCy modeli indiriliyor ==="
python -m spacy download en_core_web_sm

echo "=== GloVe modeli önbelleğe alınıyor ==="
python -c "import gensim.downloader as api; api.load('glove-wiki-gigaword-100'); print('GloVe hazır.')"

echo "=== Kurulum tamamlandı ==="
echo "Çalıştırmak için: source venv/bin/activate && python evaluate.py"
