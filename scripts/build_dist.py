#!/usr/bin/env python3
"""Build installable CNPGP candidate artifacts: wheel, plugin zip, full source zip."""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
sys.path.insert(0, str(SRC))

from cnpgp.canon import object_digest, safe_relpath, sha256_file  # noqa: E402
from cnpgp.identity import core_manifest  # noqa: E402

VERSION = "0.2.1"
RELEASE_STATUS = "MAIN_PRIMARY_RELEASED_V0_2_1"
EVIDENCE_SCOPE = "TEST_ENV_ONLY_LOCAL_STRUCTURAL"
DIST = ROOT / "dist"
PLUGIN_DIST = ROOT / "plugin-dist" / "cnpgp"
IGNORE = shutil.ignore_patterns("__pycache__", "*.pyc", ".pytest_cache", ".tmp")
PLUGIN_DIRS = [
    "skills",
    "contracts",
    "profiles",
    "stack",
    "generators",
    "src",
    "games",
    "AMBP",
    "docs",
]
PLUGIN_FILES = [
    "plugin.json",
    ".codex-plugin/plugin.json",
    "README.md",
    "LICENSE-PENDING.md",
    "requirements.txt",
    "scripts/cnpgp_cli.py",
    "scripts/browser-e2e.mjs",
]


def ensure_inside(path: Path, base: Path) -> None:
    rp = path.resolve()
    rb = base.resolve()
    if rp != rb and not rp.is_relative_to(rb):
        raise RuntimeError(f"refusing path outside {rb}: {rp}")


EXCLUDED_ZIP_PARTS = {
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


def make_zip(zip_path: Path, root: Path, arc_prefix: str, exclude: set[str] | None = None) -> None:
    exclude = exclude or set()
    files: list[Path] = []
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(root).as_posix()
        parts = p.relative_to(root).parts
        if any(rel == ex or rel.startswith(ex.rstrip("/") + "/") for ex in exclude):
            continue
        if any(part in EXCLUDED_ZIP_PARTS or part.endswith(".egg-info") for part in parts):
            continue
        if rel.endswith((".pyc", ".pyo")):
            continue
        files.append(p)
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for p in files:
            rel = p.relative_to(root).as_posix()
            arc = f"{arc_prefix}/{rel}"
            info = zipfile.ZipInfo(arc, date_time=(2026, 12, 21, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (0o644 << 16)
            zf.writestr(info, p.read_bytes())


def main() -> int:
    plugin_dist_root = ROOT / "plugin-dist"
    if plugin_dist_root.exists():
        ensure_inside(plugin_dist_root, ROOT)
        shutil.rmtree(plugin_dist_root)
    DIST.mkdir(parents=True, exist_ok=True)
    (DIST / "wheel").mkdir(parents=True, exist_ok=True)
    # Preserve historical dist artifacts (v0.1.0/v0.2.0); only replace the
    # current version's rebuild outputs.
    for rel in (
        f"wheel/cnpgp-{VERSION}-py3-none-any.whl",
        f"cnpgp-{VERSION}-plugin.zip",
        f"cnpgp-{VERSION}-full.zip",
    ):
        target = DIST / rel
        if target.exists():
            ensure_inside(target, ROOT)
            target.unlink()

    # Build the canonical plugin-dist tree first.
    PLUGIN_DIST.mkdir(parents=True, exist_ok=True)
    for rel_dir in PLUGIN_DIRS:
        src_dir = ROOT / rel_dir
        if src_dir.is_dir():
            shutil.copytree(src_dir, PLUGIN_DIST / rel_dir, ignore=IGNORE)
    for rel_file in PLUGIN_FILES:
        src = ROOT / rel_file
        if src.is_file():
            dst = PLUGIN_DIST / rel_file
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)

    # Ensure the plugin has all eight CNPGP skills.
    skills = sorted((PLUGIN_DIST / "skills").glob("*/SKILL.md"))
    if len(skills) != 8:
        raise RuntimeError(f"expected 8 skills, found {len(skills)}")

    # Plugin tree digest and manifest (exclude mutable manifest itself).
    entries = []
    for p in sorted(PLUGIN_DIST.rglob("*")):
        if not p.is_file() or p.name == "PLUGIN-MANIFEST.json":
            continue
        rel = p.relative_to(PLUGIN_DIST).as_posix()
        entries.append({"path": safe_relpath(rel), "bytes": p.stat().st_size, "sha256": sha256_file(p)})
    pm = {
        "schema_version": 1,
        "kind": "CNPGP_PLUGIN_TREE_MANIFEST",
        "version": VERSION,
        "status": RELEASE_STATUS,
        "evidence_scope": EVIDENCE_SCOPE,
        "formal_qualification": False,
        "host_authenticity_verified": False,
        "skills": [s.parent.name for s in skills],
        "files": entries,
    }
    pm["tree_digest"] = object_digest(pm, exclude=("tree_digest",))
    (PLUGIN_DIST / "PLUGIN-MANIFEST.json").write_text(
        json.dumps(pm, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    # Wheel build (no network, no deps).
    env = os.environ.copy()
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    wheel_dir = DIST / "wheel"
    proc = subprocess.run(
        [sys.executable, "-B", "-m", "pip", "wheel", str(ROOT), "--no-deps", "--no-build-isolation", "-w", str(wheel_dir)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
        timeout=180,
    )
    (DIST / "wheel-build.log").write_text(proc.stdout + "\n" + proc.stderr, encoding="utf-8")
    if proc.returncode != 0:
        raise RuntimeError(f"wheel build failed: {proc.stderr}")
    wheel = wheel_dir / f"cnpgp-{VERSION}-py3-none-any.whl"
    if not wheel.is_file():
        raise RuntimeError("wheel not found")

    plugin_zip = DIST / f"cnpgp-{VERSION}-plugin.zip"
    full_zip = DIST / f"cnpgp-{VERSION}-full.zip"
    make_zip(plugin_zip, PLUGIN_DIST, "cnpgp")
    make_zip(
        full_zip,
        ROOT,
        f"cnpgp-{VERSION}",
        exclude={
            ".git",
            ".tmp",
            ".venv",
            "dist",
            "plugin-dist",
            "build",
            "chrome-profile",
            "node_modules",
            "DELIVERY-MANIFEST.json",
            "evidence/release-v0.2.0",
            "evidence/release-v0.2.1",
            "src/cnpgp.egg-info",
        },
    )

    # Cleanup wheel build intermediates.
    for transient in (ROOT / "build", ROOT / "src" / "cnpgp.egg-info"):
        if transient.exists():
            ensure_inside(transient, ROOT)
            shutil.rmtree(transient, ignore_errors=True)

    artifacts = []
    for p in [wheel, plugin_zip, full_zip]:
        artifacts.append(
            {
                "path": p.relative_to(ROOT).as_posix(),
                "bytes": p.stat().st_size,
                "sha256": sha256_file(p),
            }
        )
    (DIST / "SHA256SUMS.txt").write_text(
        "".join(f"{a['sha256']}  {a['path']}\n" for a in artifacts), encoding="utf-8"
    )
    try:
        commit = subprocess.run(
            ["git", "-C", str(ROOT), "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=20,
        ).stdout.strip()
    except OSError:
        commit = None
    manifest = {
        "schema_version": 1,
        "kind": "CNPGP_RELEASE_ARTIFACTS",
        "version": VERSION,
        "status": RELEASE_STATUS,
        "release_status": RELEASE_STATUS,
        "evidence_scope": EVIDENCE_SCOPE,
        "public_release_authorized": True,
        "formal_qualification": False,
        "host_authenticity_verified": False,
        "built_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
        "source_commit": commit,
        "core": core_manifest(),
        "plugin_tree_digest": pm["tree_digest"],
        "skills": [s.parent.name for s in skills],
        "artifacts": artifacts,
    }
    (DIST / "ARTIFACTS.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(
        json.dumps(
            {
                "ok": True,
                "version": VERSION,
                "skills": len(skills),
                "plugin_tree_digest": pm["tree_digest"],
                "artifacts": artifacts,
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
