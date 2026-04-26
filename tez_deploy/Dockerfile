FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# spaCy modelini indir
RUN python -m spacy download en_core_web_sm

# GloVe modelini önbelleğe al (~400MB, build sırasında indirilir)
RUN python -c "import gensim.downloader as api; api.load('glove-wiki-gigaword-100'); print('GloVe hazır.')"

COPY . .

RUN mkdir -p logs

CMD ["python", "evaluate.py"]
