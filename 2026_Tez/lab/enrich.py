"""
Zenginleştirme servisi: soru metni/seçenekler için yöntem çıktısını (önbellekli) üretir
ve V2 prompt'unu kurar.

SIZINTI KORUMASI: NLP yöntemine yalnızca ilgili METİN verilir. correct_letter, meta
(ör. MORABLES choice_classes, ARN analogy_level) veya model sonuçları hiçbir zaman
enrich()'e geçmez. tests/test_leakage.py bunu doğrular.
"""
from .common import sha256
from .nlp import registry
from .prompts import TEMPLATE_VERSION, build_prompt, prompt_hash

FIELDS = ("choice_a", "choice_b", "choice_c", "choice_d", "choice_e")


class Enricher:
    def __init__(self, store=None, config_overrides: dict = None):
        self.store = store
        self.overrides = config_overrides or {}
        self._mem = {}

    def enrich_text(self, method_id: str, text: str, question_id: int = None, field: str = "question") -> dict:
        m = registry.get(method_id)
        m = getattr(m, "base", m)          # -ng varyantı: temel yöntemin çıktısı/önbelleği
        cfg = m.config(self.overrides.get(m.method_id))
        if m.is_control:
            return m.enrich(text, cfg)
        key = m.cache_key(text, cfg)
        if key in self._mem:
            return self._mem[key]
        out = self.store.get_enrichment(key) if self.store is not None else None
        if out is None:
            out = m.enrich(text, cfg)
            failed = any(w.startswith("nlp_error") for w in out.get("warnings", []))
            if self.store is not None and not failed:      # hata çıktısı önbelleğe yazılmaz
                self.store.put_enrichment(key, m.method_id, m.version, sha256(cfg), m.nlp_id(),
                                          sha256(text), question_id, field, out)
        self._mem[key] = out
        return out

    def enrich_pair(self, method_id: str, text: str, choices: list, question_id: int = None) -> dict:
        """Hikâye × seçenek yöntemleri (ör. D12). Yalnızca metinler verilir; altın/meta verilmez."""
        m = registry.get(method_id)
        m = getattr(m, "base", m)
        cfg = m.config(self.overrides.get(m.method_id))
        key = m.cache_key(text, cfg, choices)
        if key in self._mem:
            return self._mem[key]
        out = self.store.get_enrichment(key) if self.store is not None else None
        if out is None:
            out = m.enrich_pair(text, list(choices), cfg)
            if self.store is not None:
                self.store.put_enrichment(key, m.method_id, m.version, sha256(cfg), m.nlp_id(),
                                          sha256(text, list(choices)), question_id, "pair", out)
        self._mem[key] = out
        return out

    def build(self, q: dict, method_id: str, target: str = "question_only") -> dict:
        """q: store.questions() kaydı. Dönüş: prompt metni, hash, kullanılan yöntem çıktıları."""
        m = registry.get(method_id)
        ds, text, choices = q["dataset"], q["input"], q["choices"]
        base = getattr(m, "base", m)
        mode = getattr(base, "prompt_mode", None)
        if mode in ("struct", "replace", "route"):      # Faz G (D17–D26): STRUCT / REPLACE, boşsa B00 ile aynı
            if getattr(base, "pairwise", False):
                out = self.enrich_pair(m.method_id, text, choices, q["question_id"])
            else:
                out = self.enrich_text(m.method_id, text, q["question_id"], "question")
            rep = out.get("replacement_text")
            if rep:
                prompt = build_prompt(ds, rep, choices, "B00")
            else:
                prompt = build_prompt(ds, text, choices, "STRUCT", q_block=out.get("annotation_block", ""))
            return {"prompt": prompt, "prompt_hash": prompt_hash(prompt), "template_version": TEMPLATE_VERSION,
                    "method_id": m.method_id, "method_version": m.version, "outputs": {"question": out},
                    "target": "question_only", "fallback": bool(out.get("fallback"))}
        if getattr(base, "custom_section", False):     # CDPE: B00 + yöntemin kendi bölümü (boşsa B00 ile aynı)
            out = self.enrich_pair(m.method_id, text, choices, q["question_id"])
            section = base.section(ds, out, base.config(self.overrides.get(base.method_id)))
            prompt = build_prompt(ds, text, choices, "SECTION", extra_section=section)
            return {"prompt": prompt, "prompt_hash": prompt_hash(prompt), "template_version": TEMPLATE_VERSION,
                    "method_id": m.method_id, "method_version": m.version, "outputs": {"pair": out},
                    "target": base.fixed_target, "section": section}
        if getattr(base, "pairwise", False):
            target = base.fixed_target
            out = self.enrich_pair(m.method_id, text, choices, q["question_id"])
            cond = "NLP" if getattr(m, "guidance", True) else "NLP_NG"
            note = base.note_text(ds) if out.get("note") else ""
            prompt = build_prompt(ds, text, choices, cond, target, out.get("question_block", ""), out["choice_blocks"],
                                  extra_note=note)        # D16: hikâye bloğu da var; D12: yok
            return {"prompt": prompt, "prompt_hash": prompt_hash(prompt), "template_version": TEMPLATE_VERSION,
                    "method_id": m.method_id, "method_version": m.version, "outputs": {"pair": out},
                    "target": target}
        if m.method_id == "B00":
            prompt = build_prompt(ds, text, choices, "B00", target)
            outs = {}
        elif m.method_id == "C01":
            prompt = build_prompt(ds, text, choices, "C01", target)
            outs = {}
        elif m.method_id == "X01":
            prompt = build_prompt(ds, text, choices, "COT", target)
            outs = {}
        else:
            outs = {}
            q_block, c_blocks = "", None
            if target in ("question_only", "question_and_choices"):
                outs["question"] = self.enrich_text(m.method_id, text, q["question_id"], "question")
                q_block = outs["question"]["annotation_block"]
            if target in ("choices_only", "question_and_choices"):
                c_blocks = []
                for f, c in zip(FIELDS, choices):
                    outs[f] = self.enrich_text(m.method_id, c, q["question_id"], f)
                    c_blocks.append(outs[f]["annotation_block"])
            cond = "NLP" if getattr(m, "guidance", True) else "NLP_NG"
            prompt = build_prompt(ds, text, choices, cond, target, q_block, c_blocks)
        return {"prompt": prompt, "prompt_hash": prompt_hash(prompt), "template_version": TEMPLATE_VERSION,
                "method_id": m.method_id, "method_version": m.version, "outputs": outs, "target": target}
