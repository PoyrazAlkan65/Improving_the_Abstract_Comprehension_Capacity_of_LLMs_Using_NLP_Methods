# Experiment Lab imajı (sunucuda ~/tez_deploy/lab.Dockerfile olarak kullanılır).
# Mevcut tez_deploy-app imajına (python 3.11 + spaCy en_core_web_sm + gensim) NLTK/WordNet, pytest, openpyxl ekler.
FROM tez_deploy-app
RUN pip install --no-cache-dir nltk==3.9.2 pytest==8.4.2 openpyxl==3.1.5 \
 && python -m nltk.downloader -d /usr/local/share/nltk_data wordnet omw-1.4 stopwords
ENV NLTK_DATA=/usr/local/share/nltk_data
