#!/usr/bin/env python3
"""Private candidate install / verify / LKG rollback with explicit tree digests."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from cnpgp.canon import safe_relpath, sha256_file  # noqa: E402


def utcnow() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def ensure_private(path: Path) -> Path:
    resolved = path.resolve()
    allowed = (ROOT / ".tmp").resolve()
    if not resolved.is_relative_to(allowed):
        raise RuntimeError(f"private install target must stay under {allowed}")
    return resolved


def tree_digest(root: Path) -> tuple[str, list[dict]]:
    entries = []
    for p in sorted(root.rglob("*")):
        if not p.is_file() or p.name == "install-receipt.json":
            continue
        rel = p.relative_to(root).as_posix()
        entries.append({"path": safe_relpath(rel), "bytes": p.stat().st_size, "sha256": sha256_file(p)})
    h = hashlib.sha256()
    for e in entries:
        h.update(f"{e['path']}\0{e['sha256']}\0{e['bytes']}\n".encode())
    return h.hexdigest(), entries


def install(src: Path, dest: Path) -> dict:
    dest = ensure_private(dest)
    src = src.resolve()
    if not src.is_dir():
        raise RuntimeError("source plugin dir missing")
    dest.parent.mkdir(parents=True, exist_ok=True)
    staging = dest.parent / f".install-{uuid.uuid4().hex[:8]}"
    shutil.copytree(src, staging)
    receipt = {
        "schema_version": 1,
        "kind": "CNPGP_INSTALL_RECEIPT",
        "version": json.loads((staging / "plugin.json").read_text(encoding="utf-8"))["version"],
        "status": "LOCAL_PRIVATE_CANDIDATE",
        "installed_at": utcnow(),
        "source_digest": tree_digest(staging)[0],
    }
    digest, entries = tree_digest(staging)
    receipt["tree_digest"] = digest
    receipt["file_count"] = len(entries)
    (staging / "install-receipt.json").write_text(
        json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    lkg = dest.with_name(dest.name + ".lkg")
    if lkg.exists():
        shutil.rmtree(lkg)
    if dest.exists():
        os.replace(dest, lkg)
    os.replace(staging, dest)
    receipt["lkg_created"] = lkg.exists()
    receipt["destination"] = str(dest.relative_to(ROOT)).replace("\\", "/")
    return receipt


def verify(dest: Path) -> dict:
    dest = ensure_private(dest)
    rp = dest / "install-receipt.json"
    if not rp.is_file():
        raise RuntimeError("install-receipt.json missing")
    receipt = json.loads(rp.read_text(encoding="utf-8"))
    digest, entries = tree_digest(dest)
    if digest != receipt["tree_digest"] or len(entries) != receipt["file_count"]:
        raise RuntimeError("installed tree digest mismatch")
    return {
        "ok": True,
        "kind": "CNPGP_INSTALL_VERIFY",
        "version": receipt["version"],
        "tree_digest": digest,
        "file_count": len(entries),
        "readback_ok": True,
    }


def rollback(dest: Path) -> dict:
    dest = ensure_private(dest)
    lkg = dest.with_name(dest.name + ".lkg")
    if not lkg.is_dir():
        raise RuntimeError("no LKG backup available")
    failed = dest.with_name(dest.name + ".failed")
    if failed.exists():
        shutil.rmtree(failed)
    if dest.exists():
        os.replace(dest, failed)
    os.replace(lkg, dest)
    verify_res = verify(dest)
    failed_digest = None
    if failed.exists():
        rp = failed / "install-receipt.json"
        if rp.is_file():
            failed_digest = json.loads(rp.read_text(encoding="utf-8")).get("tree_digest")
    return {
        "ok": True,
        "kind": "CNPGP_ROLLBACK_RECEIPT",
        "state": "RESTORED",
        "restored_tree_digest": verify_res["tree_digest"],
        "failed_tree_digest": failed_digest,
        "lkg_consumed": True,
        "at": utcnow(),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="action", required=True)
    pi = sub.add_parser("install")
    pi.add_argument("--src", required=True)
    pi.add_argument("--dest", required=True)
    pv = sub.add_parser("verify")
    pv.add_argument("--dest", required=True)
    pr = sub.add_parser("rollback")
    pr.add_argument("--dest", required=True)
    args = parser.parse_args()
    if args.action == "install":
        out = install(Path(args.src), Path(args.dest))
    elif args.action == "verify":
        out = verify(Path(args.dest))
    else:
        out = rollback(Path(args.dest))
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
