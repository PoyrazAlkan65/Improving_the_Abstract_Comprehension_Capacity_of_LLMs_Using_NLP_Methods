#!/bin/bash
# Ubuntu kurulum scripti
set -e

echo "=== Sistem paketleri güncelleniyor ==="
sudo apt-get update -q
sudo apt-get install -y python3 python3-pip python3-venv postgresql postgresql-contrib

echo "=== Python ortamı kuruluyor ==="
python3 -m venv venv
source venv/bin/activate

pip install --upgrade pip -q
pip install -r requirements.txt -q

echo "=== spaCy modeli indiriliyor ==="
python -m spacy download en_core_web_sm

echo "=== GloVe modeli önbelleğe alınıyor (ilk seferinde yavaş olabilir) ==="
python -c "import gensim.downloader as api; api.load('glove-wiki-gigaword-100'); print('GloVe hazır.')"

echo "=== PostgreSQL veritabanı kuruluyor ==="
sudo -u postgres psql -c "CREATE USER tez_user WITH PASSWORD 'tez_pass';" 2>/dev/null || true
sudo -u postgres psql -c "CREATE DATABASE tez_db OWNER tez_user;" 2>/dev/null || true
sudo -u postgres psql -d tez_db -c "
CREATE TABLE IF NOT EXISTS questions (
    question_id    INTEGER PRIMARY KEY,
    input          TEXT,
    input_ner      TEXT,
    input_nerw2v   TEXT,
    choice_a       TEXT,
    choice_b       TEXT,
    choice_c       TEXT,
    choice_d       TEXT,
    choice_e       TEXT,
    correct_letter CHAR(1),
    correct_answer TEXT
);

CREATE TABLE IF NOT EXISTS model_responses (
    id          SERIAL PRIMARY KEY,
    question_id INTEGER NOT NULL,
    model       TEXT NOT NULL,
    prompt_type TEXT NOT NULL,
    predicted   CHAR(1),
    is_correct  BOOLEAN,
    response    TEXT,
    error       TEXT DEFAULT '',
    created_at  TIMESTAMPTZ DEFAULT NOW(),
    UNIQUE (question_id, model, prompt_type)
);
" 2>/dev/null || true

echo ""
echo "=== Kurulum tamamlandı ==="
echo ""
echo "Başlamadan önce .env dosyası oluştur:"
echo "  cp .env.example .env   # ve API anahtarlarını doldur"
echo ""
echo "Çalıştırmak için:"
echo "  source venv/bin/activate && python evaluate.py"
echo ""
echo "Arka planda çalıştırmak için (log'u takip et):"
echo "  nohup python evaluate.py > evaluate.log 2>&1 &"
echo "  tail -f evaluate.log"
