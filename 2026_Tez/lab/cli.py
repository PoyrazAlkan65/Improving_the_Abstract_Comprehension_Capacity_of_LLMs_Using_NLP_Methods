"""
Experiment Lab CLI.

  python -m lab.cli methods                                  # yöntem listesi
  python -m lab.cli validate [--method D08 ...] [--target question_only] [--limit N]
  python -m lab.cli prices [--refresh]                       # gateway fiyat anlık görüntüsü
  python -m lab.cli sample --phase 1                         # örneklem manifesti (değiştirilemez)
  python -m lab.cli plan --phase 1 [--models ...] [--methods ...]   # dry-run: çağrı/token/maliyet tahmini
  python -m lab.cli run --experiment-id ID --confirm-paid    # GERÇEK API çağrısı (onay bayrağı zorunlu)
  python -m lab.cli resume --experiment-id ID --confirm-paid
  python -m lab.cli report --phase 1 | --experiment-id ID
  python -m lab.cli approve --phase 2 --methods D08 D09 D06 --by <ad>
  python -m lab.cli export --format xlsx [--out file.xlsx]

Varsayılan davranış dry-run'dır; ücretli çağrı yalnızca `run/resume --confirm-paid` ile yapılır.
"""
import argparse
import json
import os
import sys


def _store():
    from .store import PgStore
    return PgStore()


def _write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"→ {path}")


REPORT_DIR = os.getenv("LAB_REPORT_DIR") or os.path.join(os.path.dirname(__file__), "..", "..", "docs", "reports")


def cmd_methods(a):
    from .nlp import registry
    for m in registry.describe():
        print(f"{m['method_id']:<7} v{m['version']}  {'[kontrol] ' if m['is_control'] else ''}{m['name']}")
        print(f"        {m['description']}")


def cmd_validate(a):
    from .nlp import registry
    from .validate import run_validation, samples_markdown, to_markdown
    st = _store()
    st.register_methods(registry.describe())
    methods = [registry.get(m).method_id for m in a.method] if a.method else None
    rep = run_validation(st, methods=methods, target=a.target, limit=a.limit)
    st.save_report("phase0_validation", rep, phase="0")
    suffix = "" if a.target == "question_only" else f"_{a.target}"
    _write(os.path.join(REPORT_DIR, f"phase0_validation{suffix}.md"), to_markdown(rep))
    _write(os.path.join(REPORT_DIR, f"phase0_samples{suffix}.md"), samples_markdown(rep))


def main(argv=None):
    ap = argparse.ArgumentParser(prog="lab.cli")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("methods")
    v = sub.add_parser("validate")
    v.add_argument("--method", nargs="+")
    v.add_argument("--target", default="question_only",
                   choices=["question_only", "choices_only", "question_and_choices"])
    v.add_argument("--limit", type=int, help="benchmark başına ilk N soru")

    from . import experiment_cli
    experiment_cli.add_commands(sub)

    a = ap.parse_args(argv)
    handlers = {"methods": cmd_methods, "validate": cmd_validate, **experiment_cli.HANDLERS}
    return handlers[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
