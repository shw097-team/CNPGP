"""Evidence exact-set checks and tamper-evident relative manifests."""

from __future__ import annotations

import fnmatch
from pathlib import Path
from typing import Any

from .canon import (
    CnpgpError,
    atomic_write_json,
    load_json,
    now_utc,
    object_digest,
    resolve_within,
    safe_relpath,
    sha256_file,
)


def _walk_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(root.rglob("*")):
        if path.is_dir():
            continue
        # Any symlink/reparse anywhere is fail-closed for evidence packaging.
        if path.is_symlink():
            raise CnpgpError("SYMLINK_REJECTED", str(path.relative_to(root).as_posix()))
        files.append(path)
    return files


def build_manifest(
    root: str | Path,
    out_path: str | Path,
    *,
    exclude: list[str] | None = None,
) -> dict[str, Any]:
    root_path = Path(root).resolve()
    out = Path(out_path).resolve()
    exclusions = list(exclude or [])
    entries = []
    manifest_self_rel: str | None = None
    if out.is_relative_to(root_path):
        manifest_self_rel = out.relative_to(root_path).as_posix()
    for path in _walk_files(root_path):
        rel = path.relative_to(root_path).as_posix()
        if rel == manifest_self_rel:
            continue
        if any(fnmatch.fnmatch(rel, pat) or rel == pat or rel.startswith(str(pat).rstrip("/") + "/") for pat in exclusions):
            continue
        entries.append({"path": safe_relpath(rel), "bytes": path.stat().st_size, "sha256": sha256_file(path)})
    entries.sort(key=lambda r: r["path"])
    manifest: dict[str, Any] = {
        "schema_version": 1,
        "kind": "CNPGP_EVIDENCE_MANIFEST",
        "created_at": now_utc(),
        "files": entries,
    }
    manifest["manifest_digest"] = object_digest(manifest, exclude=("manifest_digest",))
    atomic_write_json(out, manifest)
    return manifest


def verify_manifest(manifest_path: str | Path, root: str | Path) -> dict[str, Any]:
    root_path = Path(root).resolve()
    mpath = Path(manifest_path).resolve()
    manifest = load_json(mpath)
    if not isinstance(manifest, dict) or manifest.get("kind") != "CNPGP_EVIDENCE_MANIFEST":
        raise CnpgpError("MANIFEST_INVALID", "wrong manifest kind")
    if manifest.get("manifest_digest") != object_digest(manifest, exclude=("manifest_digest",)):
        raise CnpgpError("MANIFEST_TAMPER", "manifest_digest mismatch")
    files = manifest.get("files")
    if not isinstance(files, list):
        raise CnpgpError("MANIFEST_INVALID", "files must be list")
    listed: set[str] = set()
    for row in files:
        if not isinstance(row, dict):
            raise CnpgpError("MANIFEST_INVALID", "file row not object")
        rel = safe_relpath(row.get("path", ""))
        if rel in listed:
            raise CnpgpError("MANIFEST_DUPLICATE", rel)
        listed.add(rel)
        try:
            path = resolve_within(root_path, rel, must_exist=True)
        except CnpgpError as exc:
            if exc.code == "PATH_MISSING":
                raise CnpgpError("MANIFEST_MISSING", rel) from exc
            raise
        if sha256_file(path) != row.get("sha256"):
            raise CnpgpError("MANIFEST_HASH_MISMATCH", rel)
        if path.stat().st_size != row.get("bytes"):
            raise CnpgpError("MANIFEST_BYTES_MISMATCH", rel)
    actual: set[str] = set()
    for path in _walk_files(root_path):
        rel = path.relative_to(root_path).as_posix()
        if path.resolve() == mpath:
            continue
        actual.add(rel)
    missing = sorted(listed - actual)
    unlisted = sorted(actual - listed)
    if missing:
        raise CnpgpError("MANIFEST_MISSING", missing[0])
    if unlisted:
        raise CnpgpError("MANIFEST_UNLISTED", unlisted[0])
    return {
        "ok": True,
        "status": "MANIFEST_VERIFIED_STRUCTURAL",
        "file_count": len(listed),
        "manifest_digest": manifest["manifest_digest"],
    }


def validate_exact_set(payload: dict[str, Any], *, root: str | Path | None = None) -> dict[str, Any]:
    if not isinstance(payload, dict):
        raise CnpgpError("EXACT_SET_INVALID", "payload must be object")
    if payload.get("requireFormal") is True:
        raise CnpgpError(
            "FORMAL_ATTESTATION_REQUIRED",
            "local structural parser cannot sign formal PASS; protected producer is required",
        )
    required = payload.get("required")
    results = payload.get("results")
    expected_identity = payload.get("expected_identity")
    if not isinstance(required, list) or not required or any(not isinstance(x, str) or not x for x in required):
        raise CnpgpError("EXACT_SET_REQUIRED_INVALID", "required must be non-empty strings")
    if len(set(required)) != len(required):
        raise CnpgpError("EXACT_SET_REQUIRED_DUPLICATE", "required has duplicate ids")
    if not isinstance(results, list):
        raise CnpgpError("EXACT_SET_RESULTS_INVALID", "results must be list")
    if not isinstance(expected_identity, dict) or not expected_identity:
        raise CnpgpError("EXACT_SET_IDENTITY_MISSING", "expected_identity required")

    seen: set[str] = set()
    for row in results:
        if not isinstance(row, dict):
            raise CnpgpError("EXACT_SET_ROW_INVALID", "result row must be object")
        tid = row.get("id")
        if not isinstance(tid, str) or not tid:
            raise CnpgpError("EXACT_SET_ROW_INVALID", "result id missing")
        if tid in seen:
            raise CnpgpError("EXACT_SET_DUPLICATE_RESULT", tid)
        seen.add(tid)
        if row.get("status") != "PASS":
            raise CnpgpError("EXACT_SET_NOT_PASS", f"{tid}: {row.get('status')}")
        if row.get("skipped", 0) != 0:
            raise CnpgpError("EXACT_SET_SKIP_REJECTED", tid)
        raw_ref = safe_relpath(row.get("raw_ref", ""))
        ident = row.get("identity")
        if not isinstance(ident, dict):
            raise CnpgpError("EXACT_SET_IDENTITY_MISSING", tid)
        for key, expected in expected_identity.items():
            if ident.get(key) != expected:
                raise CnpgpError("EXACT_SET_STALE_OR_FOREIGN", f"{tid}:{key}")
        if root is not None:
            raw_path = resolve_within(root, raw_ref, must_exist=True)
            supplied_hash = row.get("raw_sha256")
            if not isinstance(supplied_hash, str) or len(supplied_hash) != 64:
                raise CnpgpError("EXACT_SET_RAW_HASH_MISSING", tid)
            if sha256_file(raw_path) != supplied_hash:
                raise CnpgpError("RAW_HASH_MISMATCH", tid)
    missing = sorted(set(required) - seen)
    extra = sorted(seen - set(required))
    if missing:
        raise CnpgpError("EXACT_SET_MISSING_CASE", missing[0])
    if extra:
        raise CnpgpError("EXACT_SET_EXTRA_CASE", extra[0])
    return {
        "ok": True,
        "status": "STRUCTURAL_OK_NOT_FORMAL",
        "count": len(required),
        "required": sorted(required),
        "identity": expected_identity,
        "limitations": [
            "Hashes and exact-set checks prove bytes and completeness, not producer trust or semantic truth.",
            "Formal PASS requires an independent protected verifier outside candidate control.",
        ],
    }

