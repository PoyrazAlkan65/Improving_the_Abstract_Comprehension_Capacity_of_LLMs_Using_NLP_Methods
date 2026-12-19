"""
Faz G3 sorularını lab_questions tablosuna yükler (yalnız INSERT; 005 migration gerekli).
    python -m lab.g3_load            # g3_selected.json → lab_questions (holdout 'G3')
Zaten yüklenmişse hiçbir şey yazmaz. questions / model_responses tablolarına dokunmaz.
"""
import hashlib
import json
import os

from .store import PgStore

SRC = os.path.join(os.path.dirname(__file__), "..", "g3_selected.json")


def main():
    raw = open(SRC, "rb").read()
    d = json.loads(raw)
    st = PgStore()
    have = st.lab_questions(d["holdout"])
    if have:
        print(f"{d['holdout']}: {len(have)} soru zaten yüklü — değişiklik yok.")
        return
    sel = {"script": "2026_Tez/select_g3.py", "seed": d["seed"], "per_dataset": d["per_dataset"], "audit": d["audit"],
           "file_sha256": hashlib.sha256(raw).hexdigest()}
    st.add_lab_questions(d["holdout"], d["questions"], "2026_Tez/g3_selected.json", sel)
    print(f"{d['holdout']}: {len(d['questions'])} soru eklendi (sha256 {sel['file_sha256'][:16]}).")


if __name__ == "__main__":
    main()
