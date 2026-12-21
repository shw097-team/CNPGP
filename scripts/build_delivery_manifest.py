#!/usr/bin/env python3
"""Build the current release delivery manifest for non-ignored repository files."""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKIP_PARTS = {
    ".git",
    ".godot",
    ".pytest_cache",
    ".tmp",
    ".toolchain",
    ".venv",
    "__pycache__",
    "build",
    "chrome-profile",
    "node_modules",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def build_manifest(root: Path, out: Path, created_at: str | None = None) -> dict:
    root = root.resolve()
    out = out.resolve()
    files = []
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.resolve() == out:
            continue
        rel_path = path.relative_to(root)
        if any(part in SKIP_PARTS or part.endswith(".egg-info") for part in rel_path.parts):
            continue
        if path.name.endswith((".pyc", ".pyo")):
            continue
        files.append(
            {
                "path": rel_path.as_posix(),
                "bytes": path.stat().st_size,
                "sha256": sha256_file(path),
            }
        )
    manifest = {
        "schema_version": 1,
        "kind": "CNPGP_EVIDENCE_MANIFEST",
        "created_at": created_at
        or datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
        "files": files,
    }
    canonical = json.dumps(
        manifest, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    manifest["manifest_digest"] = hashlib.sha256(canonical).hexdigest()
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=str(ROOT))
    parser.add_argument("--out", default=None)
    parser.add_argument("--created-at", default=None)
    args = parser.parse_args()
    root = Path(args.root).resolve()
    out = Path(args.out).resolve() if args.out else root / "DELIVERY-MANIFEST.json"
    manifest = build_manifest(root, out, created_at=args.created_at)
    out.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(
        json.dumps(
            {
                "ok": True,
                "out": str(out),
                "file_count": len(manifest["files"]),
                "manifest_digest": manifest["manifest_digest"],
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
