#!/usr/bin/env python3
"""High-confidence secret scanner for repository text files."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

PATTERNS = {
    "github_classic_pat": re.compile(r"\bghp_[A-Za-z0-9]{30,}\b"),
    "github_fine_grained_pat": re.compile(r"\bgithub_pat_[A-Za-z0-9_]{30,}\b"),
    "aws_access_key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "private_key_block": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
}
SKIP_DIRS = {".git", ".toolchain", ".tmp", "__pycache__", ".pytest_cache", "chrome-profile", "build", "plugin-dist", "dist"}
TEXT_SUFFIX = {".md", ".txt", ".json", ".py", ".js", ".mjs", ".css", ".html", ".tsv", ".yml", ".yaml", ".toml", ".ps1", ".sh", ""}


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--root", default=".")
    p.add_argument("--out")
    args = p.parse_args()
    root = Path(args.root).resolve()
    findings = []
    scanned = 0
    skipped = 0
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root).as_posix()
        if any(part in SKIP_DIRS for part in Path(rel).parts):
            skipped += 1
            continue
        if path.suffix.lower() not in TEXT_SUFFIX:
            skipped += 1
            continue
        try:
            raw = path.read_bytes()
            if len(raw) > 2_000_000:
                skipped += 1
                continue
            text = raw.decode("utf-8")
        except (UnicodeDecodeError, OSError):
            skipped += 1
            continue
        scanned += 1
        for name, pattern in PATTERNS.items():
            for match in pattern.finditer(text):
                findings.append({"path": rel, "pattern": name, "line": text.count("\n", 0, match.start()) + 1})
        if "GITHUB-REPO_SHW097" in rel or rel.lower().startswith("api key"):
            findings.append({"path": rel, "pattern": "credential_filename", "line": 0})
    result = {
        "schema_version": 1,
        "kind": "CNPGP_SECRET_SCAN",
        "ok": not findings,
        "scanned_files": scanned,
        "skipped_files": skipped,
        "findings": findings,
        "limitations": ["High-confidence patterns only; not a substitute for protected secret scanning."],
    }
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if not findings else 1


if __name__ == "__main__":
    raise SystemExit(main())
