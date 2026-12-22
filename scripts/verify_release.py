#!/usr/bin/env python3
"""Fail-closed local structural verification for the current CNPGP release."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import tomllib
import zipfile
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from cnpgp import RELEASE_STATUS, STATUS, __version__  # noqa: E402
from cnpgp.canon import object_digest  # noqa: E402


EXPECTED_VERSION = "0.2.1"
EXPECTED_RELEASE_STATUS = "MAIN_PRIMARY_RELEASED_V0_2_1"
EXPECTED_STATUS = "MAIN_PRIMARY_RELEASED_V0_2_1_TEST_ENV_ONLY"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def source_tree_digest(root: Path) -> str:
    """Digest src/cnpgp/*.py using the declared cnpgp-local-engine basis."""
    rows = []
    for path in sorted((root / "src" / "cnpgp").glob("*.py")):
        rows.append(
            {
                "path": path.name,
                "bytes": path.stat().st_size,
                "sha256": sha256_file(path),
            }
        )
    rows.sort(key=lambda item: item["path"])
    payload = json.dumps(
        rows, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def read_json(path: Path, errors: list[str]) -> Any:
    if not path.is_file():
        errors.append(f"missing {path}")
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"invalid JSON {path}: {exc}")
        return None


def verify_zip_boundary(zip_path: Path, errors: list[str], *, kind: str) -> list[str]:
    if not zip_path.is_file():
        errors.append(f"missing artifact {zip_path}")
        return []
    try:
        with zipfile.ZipFile(zip_path) as zf:
            names = zf.namelist()
    except zipfile.BadZipFile as exc:
        errors.append(f"invalid zip {zip_path}: {exc}")
        return []
    forbidden = (".git/", ".toolchain/", ".tmp/", ".godot/", "__pycache__/", ".pytest_cache/")
    for name in names:
        parts = Path(name).parts
        if any(part in {".git", ".toolchain", ".tmp", ".godot", "__pycache__", ".pytest_cache"} for part in parts):
            errors.append(f"{kind}: forbidden path in zip {name}")
            break
    return names


def validate(root: Path, version: str) -> dict[str, Any]:
    errors: list[str] = []
    root = root.resolve()
    if __version__ != version:
        errors.append(f"src version {__version__} != {version}")
    if RELEASE_STATUS != EXPECTED_RELEASE_STATUS:
        errors.append(f"release status {RELEASE_STATUS} != {EXPECTED_RELEASE_STATUS}")
    if STATUS != EXPECTED_STATUS:
        errors.append(f"status {STATUS} != {EXPECTED_STATUS}")

    pyproject = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))
    if pyproject.get("project", {}).get("version") != version:
        errors.append("pyproject version mismatch")
    for rel in ("plugin.json", ".codex-plugin/plugin.json"):
        obj = read_json(root / rel, errors)
        if isinstance(obj, dict) and obj.get("version") != version:
            errors.append(f"{rel} version mismatch")

    dist = root / "dist"
    artifacts_json = read_json(dist / "ARTIFACTS.json", errors)
    if isinstance(artifacts_json, dict):
        if artifacts_json.get("version") != version:
            errors.append("dist/ARTIFACTS.json version mismatch")
        if artifacts_json.get("release_status") != EXPECTED_RELEASE_STATUS:
            errors.append("dist/ARTIFACTS.json release status mismatch")
        listed = artifacts_json.get("artifacts") or []
        expected_names = {
            f"dist/wheel/cnpgp-{version}-py3-none-any.whl",
            f"dist/cnpgp-{version}-plugin.zip",
            f"dist/cnpgp-{version}-full.zip",
        }
        if {item.get("path") for item in listed if isinstance(item, dict)} != expected_names:
            errors.append("dist/ARTIFACTS.json artifact set mismatch")
        checksum_lines = (dist / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines()
        checksums = {}
        for line in checksum_lines:
            if "  " in line:
                digest, rel = line.split("  ", 1)
                checksums[rel] = digest
        for item in listed:
            if not isinstance(item, dict):
                continue
            rel = item.get("path")
            path = root / str(rel)
            if not path.is_file():
                errors.append(f"missing artifact {rel}")
                continue
            if path.stat().st_size != item.get("bytes"):
                errors.append(f"artifact bytes mismatch {rel}")
            if sha256_file(path) != item.get("sha256"):
                errors.append(f"artifact sha256 mismatch {rel}")
            if checksums.get(rel) != item.get("sha256"):
                errors.append(f"SHA256SUMS mismatch {rel}")
    plugin_zip = dist / f"cnpgp-{version}-plugin.zip"
    full_zip = dist / f"cnpgp-{version}-full.zip"
    plugin_names = verify_zip_boundary(plugin_zip, errors, kind="plugin zip")
    full_names = verify_zip_boundary(full_zip, errors, kind="full zip")
    if plugin_names and not all(name.startswith("cnpgp/") for name in plugin_names):
        errors.append("plugin zip root must be cnpgp/")
    if full_names:
        required = {
            f"cnpgp-{version}/README.md",
            f"cnpgp-{version}/AGENTS.md",
            f"cnpgp-{version}/RELEASE-v{version}.md",
            f"cnpgp-{version}/src/cnpgp/__init__.py",
            f"cnpgp-{version}/skills/cnpgp/SKILL.md",
            f"cnpgp-{version}/games/windforge-expedition/project.godot",
        }
        missing = sorted(required - set(full_names))
        if missing:
            errors.append(f"full zip missing required entries: {missing[:3]}")

    plugin_manifest = read_json(root / "plugin-dist" / "cnpgp" / "PLUGIN-MANIFEST.json", errors)
    plugin_root = root / "plugin-dist" / "cnpgp"
    if isinstance(plugin_manifest, dict) and plugin_root.is_dir():
        if plugin_manifest.get("version") != version:
            errors.append("plugin tree manifest version mismatch")
        if plugin_manifest.get("tree_digest") != object_digest(plugin_manifest, exclude=("tree_digest",)):
            errors.append("plugin tree digest self-check failed")
        actual = []
        for path in sorted(plugin_root.rglob("*")):
            if path.is_file() and path.name != "PLUGIN-MANIFEST.json":
                rel = path.relative_to(plugin_root).as_posix()
                actual.append({"path": rel, "bytes": path.stat().st_size, "sha256": sha256_file(path)})
        if plugin_manifest.get("files") != actual:
            errors.append("plugin tree manifest file list mismatch")

    for rel in ("README.md", "AGENTS.md", f"RELEASE-v{version}.md"):
        path = root / rel
        if not path.is_file():
            errors.append(f"missing {rel}")
            continue
        text = path.read_text(encoding="utf-8")
        for token in (f"v{version}", f"MAIN_PRIMARY_RELEASED_V{version.replace('.', '_')}"):
            if token not in text:
                errors.append(f"{rel} missing token {token}")

    binding_error_start = len(errors)
    lock_path = root / "stack" / "toolchain.lock.json"
    active_profile_path = root / "profiles" / "production" / "godot-hybrid-3d-active.json"
    lock_update_path = root / "evidence" / "toolchain-install" / "lock-profile-update.json"
    lock = read_json(lock_path, errors)
    active_profile = read_json(active_profile_path, errors)
    lock_update = read_json(lock_update_path, errors)
    expected_engine_digest = source_tree_digest(root)
    lock_sha = sha256_file(lock_path) if lock_path.is_file() else None
    profile_sha = sha256_file(active_profile_path) if active_profile_path.is_file() else None
    if isinstance(lock, dict):
        engine = next(
            (
                provider
                for provider in lock.get("providers", [])
                if isinstance(provider, dict) and provider.get("id") == "cnpgp-local-engine"
            ),
            None,
        )
        if not isinstance(engine, dict):
            errors.append("toolchain.lock missing cnpgp-local-engine")
        else:
            if engine.get("version") != version:
                errors.append("cnpgp-local-engine version mismatch")
            if engine.get("digest") != expected_engine_digest:
                errors.append("cnpgp-local-engine digest does not match source tree basis")
    if isinstance(active_profile, dict) and lock_sha is not None:
        if active_profile.get("lock_digest") != lock_sha:
            errors.append("active profile lock_digest does not match toolchain.lock")
    if isinstance(lock_update, dict):
        if lock_sha is not None and lock_update.get("lock_sha256") != lock_sha:
            errors.append("lock-profile-update lock_sha256 does not match toolchain.lock")
        if profile_sha is not None and lock_update.get("active_profile_sha256") != profile_sha:
            errors.append("lock-profile-update active_profile_sha256 mismatch")
        rebind = lock_update.get("version_rebind")
        if not isinstance(rebind, dict):
            errors.append("lock-profile-update missing version_rebind")
        else:
            if rebind.get("to_version") != version:
                errors.append("version_rebind to_version mismatch")
            if rebind.get("current_src_tree_digest") != expected_engine_digest:
                errors.append("version_rebind current_src_tree_digest mismatch")
    toolchain_bindings_ok = len(errors) == binding_error_start

    manifest_error_start = len(errors)
    manifest_path = root / "DELIVERY-MANIFEST.json"
    if manifest_path.is_file():
        manifest = read_json(manifest_path, errors)
        if isinstance(manifest, dict):
            body = {k: v for k, v in manifest.items() if k != "manifest_digest"}
            canonical = json.dumps(body, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
            if manifest.get("manifest_digest") != hashlib.sha256(canonical).hexdigest():
                errors.append("DELIVERY-MANIFEST self digest mismatch")
            for entry in manifest.get("files") or []:
                rel = entry.get("path") if isinstance(entry, dict) else None
                if not isinstance(rel, str):
                    errors.append("DELIVERY-MANIFEST invalid entry")
                    continue
                if any(part in {".git", ".toolchain", ".tmp", ".godot", "__pycache__"} for part in Path(rel).parts):
                    errors.append(f"DELIVERY-MANIFEST contains ignored path {rel}")
                path = root / rel
                if not path.is_file():
                    errors.append(f"DELIVERY-MANIFEST missing file {rel}")
                    continue
                if path.stat().st_size != entry.get("bytes") or sha256_file(path) != entry.get("sha256"):
                    errors.append(f"DELIVERY-MANIFEST hash mismatch {rel}")
    else:
        errors.append("missing DELIVERY-MANIFEST.json")
    delivery_manifest_ok = len(errors) == manifest_error_start

    return {
        "schema_version": 1,
        "kind": "CNPGP_RELEASE_VERIFICATION",
        "status": "RELEASE_VERIFIED_LOCAL_STRUCTURAL" if not errors else "FAIL_CLOSED",
        "ok": not errors,
        "version": version,
        "release_status": EXPECTED_RELEASE_STATUS,
        "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
        "formal_qualification": False,
        "host_authenticity_verified": False,
        "checks": {
            "version_and_status": True,
            "artifacts_and_checksums": True,
            "plugin_tree_manifest": True,
            "zip_hygiene": True,
            "release_docs": True,
            "toolchain_bindings": toolchain_bindings_ok,
            "delivery_manifest": delivery_manifest_ok,
        },
        "errors": errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=str(ROOT))
    parser.add_argument("--version", default=EXPECTED_VERSION)
    parser.add_argument("--out")
    args = parser.parse_args()
    result = validate(Path(args.root), args.version)
    text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8", newline="\n")
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
