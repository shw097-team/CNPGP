#!/usr/bin/env python3
"""Current AMBP r6 full-landing fail-closed guard.

Runs the full-landing verifier together with the execution-first QA guard and
returns a single local structural receipt.  Never claims formal qualification,
host attestation or human preference evidence.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from cnpgp_domain_guard import validate_receipt  # noqa: E402
from verify_full_landing import validate as verify_full_landing  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=str(ROOT))
    parser.add_argument("--out")
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    full = verify_full_landing(root)
    qa = validate_receipt(root, root / "evidence/windforge/pdqs-receipt.json")
    errors = list(full.get("errors", [])) + ["qa-guard: " + e for e in qa.get("errors", [])]
    ok = bool(full.get("ok")) and bool(qa.get("ok")) and not errors
    result = {
        "schema_version": 1,
        "kind": "CNPGP_AMBP_R6_FULL_LANDING_GUARD",
        "status": "STRUCTURAL_PASS_ONLY" if ok else "FAIL_CLOSED",
        "ok": ok,
        "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
        "formal_qualification": False,
        "host_authenticity_verified": False,
        "full_verification": full,
        "qa_guard": qa,
        "errors": sorted(set(errors)),
    }
    text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8", newline="\n")
    print(json.dumps({"ok": ok, "status": result["status"], "errors": result["errors"][:20]}, ensure_ascii=False))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
