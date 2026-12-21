#!/usr/bin/env python3
"""Compatibility entry for full-landing verification (successor of old fullstack)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

from verify_full_landing import validate as _validate  # noqa: E402


def validate(root: str | Path = ROOT, *, require_local_artifacts: bool = True) -> dict[str, Any]:
    return _validate(root, require_local_artifacts=require_local_artifacts)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=str(ROOT))
    parser.add_argument("--out")
    parser.add_argument("--allow-missing-local-artifacts", action="store_true")
    args = parser.parse_args(argv)
    result = validate(args.root, require_local_artifacts=not args.allow_missing_local_artifacts)
    text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8", newline="\n")
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
