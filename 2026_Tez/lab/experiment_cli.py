"""Deney komutları: prices, sample, plan, run, resume, status, report, approve, export."""
import json
import os

from . import config as C


def _store():
    from .store import PgStore
    return PgStore()


def _report_dir():
    from .cli import REPORT_DIR
    return REPORT_DIR


def _write(name, text):
    from .cli import _write as w
    w(os.path.join(_report_dir(), name), text)


def _money(x):
    return f"${x:.4f}"


def cmd_prices(a):
    from .pricing import check_models, fetch_catalog
    cfg = C.load()
    st = _store()
    wanted = cfg["pilot_models"] + cfg["alternative_models"] + cfg["strong_models"]
    if a.refresh:
        cat = fetch_catalog(cfg["gateway_base_url"])
        roles = {**{m: "strong" for m in cfg["strong_models"]}, **{m: "alternative" for m in cfg["alternative_models"]},
                 **{m: "pilot" for m in cfg["pilot_models"]}}
        entries = [{**e, "role": roles.get(e["model_id"])} for e in cat if e["model_id"] in wanted]
        missing = [m for m in wanted if m not in {e["model_id"] for e in cat}]
        entries += [{"model_id": m, "role": roles.get(m), "available": False} for m in missing]
        st.save_prices(entries)
        chk = check_models(cat, cfg["pilot_models"], cfg["alternative_models"])
        print("Pilot modeller:", "OK" if chk["ok"] else chk)
    for m, p in sorted(st.latest_prices().items()):
        if m in wanted:
            print(f"{m:<42} in ${p['input_per_m']}/1M  out ${p['output_per_m']}/1M  ({p['fetched_at'][:19]})")


def cmd_sample(a):
    from .sampling import create_manifest, summarize
    st = _store()
    res = create_manifest(st, a.phase, a.seed)
    print(f"Manifest {res['manifest_id']} ({'yeni' if res['created'] else 'mevcut'}):")
    print(json.dumps(summarize(res["items"]), ensure_ascii=False, indent=1))
    if res.get("fallbacks"):
        print("Fallback:", json.dumps(res["fallbacks"], ensure_ascii=False))


def plan_markdown(p: dict) -> str:
    e = p["estimate_to_run"]
    L = [f"# Faz {p['phase']} dry-run planı — {p['experiment_id']}", "",
         f"- Manifest: `{p['manifest_id']}` (seed {p['seed']})",
         f"- Modeller: {', '.join(p['models'])}",
         f"- Koşullar: {', '.join(p['conditions'])}  ·  hedef: `{p['target']}`  ·  şablon {p['template_version']}",
         f"- Planlanan istek: **{p['planned_requests']}**  ·  yeniden kullanılan: {p['reused_results']}  ·  "
         f"çalışacak: **{p['to_run']}**",
         f"- Tahmini token: input {e['input_tokens']:,} · output {e['output_tokens']:,} (reasoning dahil varsayım)",
         f"- Tahmini maliyet: **{_money(e['cost_usd'])}**  ·  bütçe {_money(p['budget']['budget_usd'])} "
         f"({'UYGUN' if p['budget']['within_budget'] else 'AŞIM — çalıştırılmaz'})",
         f"- Şimdiye kadar harcanan (lab toplam): {_money(p['budget']['spent_total_usd'])} / "
         f"{_money(p['budget']['development_total_max_usd'])}", "",
         "| Model | Çağrı | Input token | Output token | Ücretsiz | Fiyat in/out ($/1M) | Maliyet |",
         "|---|---|---|---|---|---|---|"]
    for m, v in e["per_model"].items():
        L.append(f"| {m} | {v['calls']} | {v['input_tokens']:,} | {v['output_tokens']:,} | {'evet' if v['free'] else 'hayır'} | "
                 f"{v['price']['input_per_m']}/{v['price']['output_per_m']} | {_money(v['cost_usd'])} |")
    L += ["", "## Örneklem", "", "| Benchmark | n | Strata |", "|---|---|---|"]
    for ds, s in p["sample"].items():
        L.append(f"| {ds} | {s['n']} | {', '.join(f'{k}={v}' for k, v in sorted(s['strata'].items()))} |")
    if p.get("fallbacks"):
        L += ["", "Fallback: " + json.dumps(p["fallbacks"], ensure_ascii=False)]
    L += ["", "Bu bir dry-run'dır; API çağrısı yapılmadı. Çalıştırmak için (kullanıcı onayıyla):", "",
          f"```\npython -m lab.cli run --experiment-id {p['experiment_id']} --confirm-paid\n```", ""]
    return "\n".join(L)


def cmd_plan(a):
    from .pipeline import plan
    cfg = C.load()
    st = _store()
    p = plan(st, cfg, a.phase, models=a.models, methods=a.methods, target=a.target, seed=a.seed,
             include_control=not a.no_control, repeat_id=a.repeat_id, note=a.note,
             budget_usd=a.budget)
    md = plan_markdown(p)
    print(md)
    _write(f"phase{a.phase}_dry_run.md", md)


def _provider(a, cfg):
    from .provider import GatewayProvider, LocalProvider
    if a.local:
        return LocalProvider(a.local_url or cfg["local_base_url"])
    return GatewayProvider(timeout=cfg["runtime"]["timeout_s"])


def cmd_run(a):
    from .pipeline import run
    cfg = C.load()
    st = _store()
    run(st, cfg, a.experiment_id, _provider(a, cfg), confirm_paid=a.confirm_paid, workers=a.workers, rate=a.rate)


def cmd_status(a):
    st = _store()
    for e in st.experiments(a.phase):
        spent = st.spent_usd([e["experiment_id"]])
        est = (e.get("estimate") or {}).get("estimate_to_run", {}).get("cost_usd")
        print(f"{e['experiment_id']:<22} faz {e['phase']:<3} {e['status']:<15} manifest={e['manifest_id']} "
              f"harcanan={_money(spent)} tahmin={_money(est or 0)} bütçe={_money(e['budget_usd'] or 0)}")


def cmd_report(a):
    from .report import phase_report, to_markdown
    cfg = C.load()
    st = _store()
    eid = a.experiment_id
    if not eid:
        exps = [e for e in st.experiments(a.phase) if e["status"] != "planned"] or st.experiments(a.phase)
        if not exps:
            raise SystemExit(f"Faz {a.phase} için deney yok.")
        eid = exps[-1]["experiment_id"]
    rep = phase_report(st, cfg, eid)
    md = to_markdown(rep)
    print(md)
    _write(f"phase{rep['phase']}_report_{eid}.md", md)


def cmd_approve(a):
    from .nlp import registry
    st = _store()
    prev = {"C3": "C1", "3B": "3"}.get(a.phase) or str(int(a.phase) - 1)
    methods = [registry.get(m).method_id for m in a.methods]
    st.save_decision({"from_phase": prev, "to_phase": a.phase, "methods": methods, "models": a.models,
                      "rules": {"source": "user_approval"}, "approved_by": a.by, "note": a.note})
    print(f"Faz {a.phase} onaylandı: {methods} (onaylayan: {a.by})")


def cmd_export(a):
    from openpyxl import Workbook
    st = _store()
    rows = st.results()
    wb = Workbook()
    ws = wb.active
    ws.title = "lab_results"
    cols = list(rows[0].keys()) if rows else ["request_key"]
    ws.append(cols)
    for r in rows:
        ws.append([r.get(c) for c in cols])
    ws2 = wb.create_sheet("experiments")
    ws2.append(["experiment_id", "phase", "status", "manifest_id", "budget_usd", "models", "conditions"])
    for e in st.experiments():
        ws2.append([e["experiment_id"], e["phase"], e["status"], e["manifest_id"], e["budget_usd"],
                    ", ".join(e["config"]["models"]), ", ".join(e["config"]["conditions"])])
    out = a.out or os.path.join(_report_dir(), "lab_export.xlsx")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    wb.save(out)
    print(f"→ {out} ({len(rows)} sonuç)")


def add_commands(sub):
    p = sub.add_parser("prices")
    p.add_argument("--refresh", action="store_true", help="gateway kataloğundan yeni snapshot al")
    p = sub.add_parser("sample")
    p.add_argument("--phase", required=True, choices=["1", "2", "3", "D", "E", "C1", "C3", "G1", "G2", "G3"])
    p.add_argument("--seed", type=int, default=42)
    p = sub.add_parser("plan")
    p.add_argument("--phase", required=True, choices=["1", "2", "3", "D", "E", "C1", "C3", "G1", "G2", "G3"])
    p.add_argument("--models", nargs="+")
    p.add_argument("--methods", nargs="*", help="boş bırakılırsa (yalnız --methods) yöntem eklenmez: B00 [+ C01]")
    p.add_argument("--target", default="question_only", choices=["question_only", "choices_only", "question_and_choices"])
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--repeat-id", type=int, default=0)
    p.add_argument("--no-control", action="store_true", help="C01 instruction-only kontrolünü ekleme")
    p.add_argument("--budget", type=float, help="bu deney için üst sınır (USD; faz limitini aşamaz)")
    p.add_argument("--dry-run", action="store_true", help="(varsayılan zaten dry-run; uyumluluk için)")
    p.add_argument("--note")
    for name in ("run", "resume"):
        p = sub.add_parser(name)
        p.add_argument("--experiment-id", required=True)
        p.add_argument("--confirm-paid", action="store_true", help="ücretli API çağrılarını açıkça onayla")
        p.add_argument("--workers", type=int)
        p.add_argument("--rate", type=float)
        p.add_argument("--local", action="store_true", help="yerel OpenAI uyumlu uç nokta (Ollama)")
        p.add_argument("--local-url")
    p = sub.add_parser("status")
    p.add_argument("--phase")
    p = sub.add_parser("report")
    p.add_argument("--phase", default="1")
    p.add_argument("--experiment-id")
    p = sub.add_parser("approve")
    p.add_argument("--phase", required=True, choices=["2", "3", "3B", "4", "C3"])
    p.add_argument("--methods", nargs="+", required=True)
    p.add_argument("--models", nargs="+")
    p.add_argument("--by", required=True)
    p.add_argument("--note")
    p = sub.add_parser("export")
    p.add_argument("--format", default="xlsx", choices=["xlsx"])
    p.add_argument("--out")


HANDLERS = {"prices": cmd_prices, "sample": cmd_sample, "plan": cmd_plan, "run": cmd_run, "resume": cmd_run,
            "status": cmd_status, "report": cmd_report, "approve": cmd_approve, "export": cmd_export}
