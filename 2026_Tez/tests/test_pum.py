"""PUM 01 testleri: Excel okuma/CR kaçışı, JSONL parçalama, manifest hash, insan kararlarının korunması, örtüşme,
D27 (anlam/rol/kip/önem, sızıntı, determinizm, B00 fallback), D22 regresyon ve Data_export üzerinde sayı/bağlantı
denetimleri. API ve DB kullanılmaz. Data_export bulunamazsa veri testleri atlanır."""
import inspect
import json
import os

import pytest

from lab.nlp import registry
from lab.prompts import build_prompt
from lab.pum import blind as B
from lab.pum import d22_audit as A
from lab.pum import writers as W
from lab.pum import xlsx_io

HERE = os.path.dirname(__file__)
DATA = os.path.normpath(os.path.join(HERE, "..", "..", "Data_export"))
HAVE_DATA = os.path.exists(os.path.join(DATA, "05_lab_results.xlsx"))
NO_SAL = {"salience_filter": False}


# ── Excel okuma ──────────────────────────────────────────────────────────────
def test_merge_continuations():
    h = ["id", "payload", "payload__devam1", "payload__devam2", "x"]
    r = xlsx_io.merge_continuations(h, [1, "ab", "cd", None, 5])
    assert r == {"id": 1, "payload": "abcd", "x": 5}


def test_export_cr_escape_roundtrip(tmp_path):
    pytest.importorskip("openpyxl")
    from openpyxl import Workbook
    from lab import export_xlsx as E
    txt = "line one\r\nline two\r\n\r\nend"
    wb = Workbook()
    E.write_sheet(wb.active, ["question_id", "input"], [(1, txt)])
    wb.save(tmp_path / "03_lab_questions.xlsx")
    # manifest yoksa (7a0e5c3 gibi) belirteç ham kalır; manifest varsa geri çevrilir
    assert xlsx_io.read_table(str(tmp_path), "lab_questions")[0]["input"] == txt.replace("\r", E.CR_ESCAPE)
    (tmp_path / "export_manifest.json").write_text(json.dumps({"cr_escape": E.CR_ESCAPE}), encoding="utf-8")
    assert xlsx_io.read_table(str(tmp_path), "lab_questions")[0]["input"] == txt


def test_plain_openpyxl_loses_cr(tmp_path):
    """Belgelenen hata: kaçışsız yazımda XML satır sonu normalizasyonu CR'yi siler."""
    pytest.importorskip("openpyxl")
    from openpyxl import Workbook, load_workbook
    wb = Workbook()
    wb.active.append(["a\r\nb"])
    wb.save(tmp_path / "t.xlsx")
    assert load_workbook(tmp_path / "t.xlsx", read_only=True).active["A1"].value == "a\nb"


# ── yazıcılar ────────────────────────────────────────────────────────────────
def test_jsonl_parts_roundtrip_no_record_split(tmp_path):
    recs = [{"id": f"r{i:03d}", "text": "ş" * (i * 37), "n": i} for i in range(60)]
    parts = W.write_jsonl_parts(str(tmp_path), "x", recs, "id", part_bytes=4000)
    assert len(parts) > 1
    assert sum(p["rows"] for p in parts) == 60
    assert parts[0]["first_id"] == "r000" and parts[-1]["last_id"] == "r059"
    back = W.read_jsonl_parts(str(tmp_path), "x")
    assert back == recs
    for p in parts:                                   # her satır tek başına geçerli JSON (kayıt kesilmedi)
        with open(tmp_path / p["file"], encoding="utf-8") as f:
            for line in f:
                json.loads(line)


def test_manifest_hash_excludes_itself(tmp_path):
    (tmp_path / "a.json").write_text("{}", encoding="utf-8")
    (tmp_path / "manifest.json").write_text("{}", encoding="utf-8")
    h = W.file_hashes(str(tmp_path))
    assert "a.json" in h and "manifest.json" not in h
    assert h["a.json"]["sha256"] == W.sha256_file(str(tmp_path / "a.json"))


def test_human_decisions_preserved(tmp_path):
    from lab.pum.cli import merge_human
    p = str(tmp_path / "h" / "rel.csv")
    rows, info = merge_human(p, ["G3-1-R00", "G3-1-R01"])
    assert info == {"rows": 2, "filled": 0, "orphans": []}
    data = W.read_csv(p)
    data[0]["human_semantic"] = "doğru"
    data[0]["human_reviewer"] = "PA"
    W.write_csv(p, list(data[0].keys()), data)
    rows, info = merge_human(p, ["G3-1-R01", "G3-2-R00"])       # R00 artık üretilmiyor → korunur (orphan)
    back = {r["relation_id"]: r for r in W.read_csv(p)}
    assert back["G3-1-R00"]["human_semantic"] == "doğru" and back["G3-1-R00"]["human_reviewer"] == "PA"
    assert "G3-2-R00" in back and info["orphans"] == ["G3-1-R00"] and info["filled"] == 1


def test_overlaps_detects_cross_benchmark():
    q400 = [{"question_id": 42, "dataset": "bigbench_abstract_narrative", "input": "A fox met a crow.",
             "choice_a": "p1", "choice_b": "p2", "correct_answer": "p1"},
            {"question_id": 300001, "dataset": "analobench", "input": "Story S.", "choice_a": "x",
             "choice_b": "y", "correct_answer": "x"}]
    lq = [{"question_id": 100838, "dataset": "arn", "input": "A fox  met a crow!", "choice_a": "n1",
           "choice_b": "n2", "correct_answer": "n1"},
          {"question_id": 300007, "dataset": "analobench", "input": "Other.", "choice_a": "Story S.",
           "choice_b": "y", "correct_answer": "Story S."}]
    ov = A.overlaps(q400, lq)
    kinds = {(o["main_question_id"], o["g3_question_id"], o["kind"]) for o in ov}
    assert (42, 100838, "same_story_different_task") in kinds
    assert (300001, 300007, "story_appears_as_choice") in kinds
    assert (300001, 300007, "shared_choice_text") in kinds
    assert any(o["g3_role_is_gold"] for o in ov if o["g3_question_id"] == 300007 and o["main_role"] == "input")
    assert not next(o for o in ov if o["g3_question_id"] == 100838)["exact_match"]


# ── D27 ──────────────────────────────────────────────────────────────────────
def _block(text, cfg=None, mid="D27"):
    return registry.get(mid).enrich(text, cfg)


@pytest.mark.parametrize("bad,good,pred", [
    ("The old dog was lying on the porch all day.", "The boy lied to his mother about the broken vase.", "DECEIVE"),
    ("The farmer managed the village funds for years.", "The farmer managed to escape the flood.", "SUCCEED"),
    ("The hunter found a lion in the forest.", "The young man acquired property in the city.", "GAIN"),
    ("The climber lost his footing on the ice.", "The merchant lost his money at sea.", "LOSE"),
])
def test_d27_sense_contrasts(bad, good, pred):
    # D22 her iki cümlede de aynı yüklemi yazar (anlam ayrımı yok)
    assert _block(bad, mid="D22")["annotation_block"].split("(")[0] == pred
    assert _block(good, mid="D22")["annotation_block"].split("(")[0] == pred
    b, g = _block(bad, NO_SAL), _block(good, NO_SAL)
    assert b["annotation_block"] == "" and b["fallback"]
    assert any("sense:" in r for t in b["trace"] for r in t["reasons"])
    assert g["annotation_block"].startswith(pred + "(")


def test_d27_sense_filter_ablation_restores_d22_line():
    o = _block("The old dog was lying on the porch all day.", dict(NO_SAL, sense_filter=False))
    assert o["annotation_block"].startswith("DECEIVE(")
    assert registry.get("D27-xsense").config()["sense_filter"] is False
    assert registry.get("D27-xrole").config()["role_check"] is False
    assert registry.get("D27-xsal").config()["salience_filter"] is False


def test_d27_passive_and_modality():
    neg = _block("The fox did not want to help the crow.", NO_SAL)
    assert neg["annotation_block"] == ""
    assert any("negated_intention" in r for t in neg["trace"] for r in t["reasons"])
    bel = _block("The crow thought that the fox wanted to help her.", NO_SAL)
    for t in bel["trace"]:                     # varsayım gerçekleşmiş olay gibi sunulmaz
        if t["decision"] != "reject":
            assert t["relation"]["modality"] != "real"
    quo = _block('"I will give you my cheese," said the crow to the fox.', NO_SAL)
    for t in quo["trace"]:
        if t["decision"] != "reject":
            assert t["relation"]["modality"] != "real"
    from lab.nlp import narrative_core as NC
    from lab.nlp.base import parse
    from lab.nlp.cara import role_check
    txt = "The boy was helped by the old man."
    A_ = NC.analyze(txt)
    if A_["relations"]:                        # spaCy küçük modeli edilgen yapıyı bulduysa yön düzeltilmeli
        r = A_["relations"][0]
        doc = parse(txt)
        c2, notes, _, _ = role_check(doc, doc[r["i"]], r, A_["persons"], {}, [])
        assert any(n.startswith("passive") for n in notes)
        assert c2["args"][0] == r["args"][1] and c2["args"][1] == r["args"][0]


def test_d27_salience_not_position_only():
    from lab.nlp import narrative_core as NC
    from lab.nlp.cara import salience
    a = NC.analyze("The wolf attacked the lamb. The sun was warm that day.")
    b = NC.analyze("The sun was warm that day. The wolf attacked the lamb.")
    ra, rb = a["relations"], b["relations"]
    assert ra and rb
    sa, sb = salience(a, ra, 0), salience(b, rb, 0)
    assert sa[2]["final_sentence_with_link"] == 0 and sb[2]["final_sentence_with_link"] == 0
    assert sa[1] == sb[1]                      # yalnız son cümleye taşımak puanı değiştirmez


def test_d27_leakage_signature_and_determinism():
    m = registry.get("D27")
    assert list(inspect.signature(m.enrich).parameters) == ["text", "config"]
    assert list(inspect.signature(m._extract).parameters) == ["A", "cfg", "warnings"]
    t = "The fox flattered the crow. The crow trusted the fox and lost her cheese."
    o1, o2 = m.enrich(t), m.enrich(t)
    o1.pop("processing_time_ms"), o2.pop("processing_time_ms")
    assert o1 == o2
    src = inspect.getsource(__import__("lab.nlp.cara", fromlist=["x"]))
    for banned in ("correct_letter", "question_id", "choices", "is_correct", "predicted", "dataset"):
        assert banned not in src, banned


def test_d27_fallback_is_exact_b00():
    o = _block("The sky was blue.")
    assert o["annotation_block"] == "" and o["fallback"]
    ch = ["a", "b", "c", "d", "e"]
    assert build_prompt("morables", "The sky was blue.", ch, "STRUCT", q_block=o["annotation_block"]) == \
        build_prompt("morables", "The sky was blue.", ch, "B00")


def test_d22_regression_snapshot():
    t = ("Melissa and Joe work together in an office, and they recently got a new boss. The boss asked for their "
         "suggestions about what needed to change. Melissa eagerly shared her ideas, while Joe hesitated, wanting to "
         "wait to see if the boss's interest was a trap. Since Melissa was the only one to share ideas, the boss "
         "implemented several, and those changes were not what Joe would have suggested.")
    assert registry.get("D22").version == "1.0.0"
    assert _block(t, mid="D22")["annotation_block"] == "GIVE(PERSON_2, ENTITY_1)\nArguments: ENTITY_1 = idea; PERSON_2 = Melissa"


def test_blind_packet_has_no_labels():
    rels = [{"relation_id": "G3-1-R00", "question_id": 1, "dataset": "arn", "sentence_text": "s", "source_text": "x",
             "verb_text": "v", "line_text": "HELP(a, b)", "args": ["a"], "args_surface": ["a"], "send_status": "sent"}]
    pk = B.annotator_packet(rels, {1: {"input": "story", "correct_letter": "A", "choices": ["p", "q"]}})
    flat = json.dumps(pk)
    for k in ("correct", "choices", "predicted", "auto_flags", "transition"):
        assert k not in flat


# ── Data_export üzerinde (gerçek döküm) ──────────────────────────────────────
@pytest.fixture(scope="module")
def g3():
    if not HAVE_DATA:
        pytest.skip("Data_export yok")
    pytest.importorskip("openpyxl")
    cfg = registry.get("D22").config()
    data = A.load(DATA)
    links, integ = A.link_records(data, cfg)
    return cfg, data, links, integ


def test_data_integrity_all_ok(g3):
    _, _, _, integ = g3
    fails = [c for c in integ if c["status"] == "fail"]
    assert not fails, fails


def test_link_by_text_hash(g3):
    _, _, links, _ = g3
    assert sum(v["status"] != "missing" for v in links["enr"].values()) == 152
    assert links["enr"][100838]["status"] == "linked_by_text_hash_other_question_id"
    assert links["enr"][100838]["cache_question_id"] == [42]


def test_counts_and_foreign_keys(g3, tmp_path):
    from lab.pum import gainloss as G
    cfg, data, links, _ = g3
    qinv, rels = B.inventory(data, links, cfg)
    qb = {q["question_id"]: q for q in qinv}
    rb = {}
    for r in rels:
        rb.setdefault(r["question_id"], []).append(r)
    pairs = G.build_pairs(data, links, qb, rb)
    tr = G.transitions(pairs)
    assert len(pairs) == 456 and len(data["results"]) == 912
    assert (tr["correct_both"], tr["wrong_both_same"] + tr["wrong_both_changed"], tr["fixed"], tr["broken"]) == \
        (337, 101, 10, 8)
    app = [p for p in pairs if p["applied"]]
    assert len(app) == 246 and len({p["question_id"] for p in app}) == 82
    assert sum(p["transition"] == "fixed" for p in app) == 7 and sum(p["transition"] == "broken" for p in app) == 5
    ids = {r["id"] for r in data["results"]}
    assert all(p["b00_result_id"] in ids and p["d22_result_id"] in ids for p in pairs)
    hashes = {p["prompt_hash"] for p in data["prompts"]}
    assert all(p["b00_prompt_hash"] in hashes and p["d22_prompt_hash"] in hashes for p in pairs)
    # JSONL yeniden okuma + yabancı anahtar
    W.write_jsonl_parts(str(tmp_path), "pairs", pairs, "pair_id", part_bytes=50_000)
    back = W.read_jsonl_parts(str(tmp_path), "pairs")
    assert [p["pair_id"] for p in back] == [p["pair_id"] for p in pairs]
    h = G.confirmatory(pairs)
    assert h["H1"]["delta_pp"] == 0.4 and h["H1"]["ci95"] == [-1.5, 2.4]
    assert h["H2"]["delta_pp"] == 0.0 and h["H2"]["ci95"] == [-1.9, 2.2]


def test_d22_reproduces_all_cached_blocks(g3):
    cfg, data, links, _ = g3
    m = registry.get("D22")
    for qid, e in links["enr"].items():
        assert m.enrich(links["Q"][qid]["input"], cfg)["annotation_block"] == e["output"]["annotation_block"], qid
