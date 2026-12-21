"""Product and core identity helpers."""

from __future__ import annotations

import subprocess
from pathlib import Path
from typing import Any

from . import RELEASE_STATUS, STATUS, __version__
from .canon import CnpgpError, sha256_file


def package_root() -> Path:
    return Path(__file__).resolve().parent


def core_manifest() -> dict[str, Any]:
    root = package_root()
    files = []
    for path in sorted(root.glob("*.py")):
        if path.name == "__init__.py":
            # Version participates through version field; avoid self-referential digest churn.
            continue
        files.append(
            {
                "path": path.name,
                "bytes": path.stat().st_size,
                "sha256": sha256_file(path),
            }
        )
    # Include version + sorted file hashes in one digest.
    import hashlib

    h = hashlib.sha256()
    h.update(f"cnpgp-core:{__version__}\n".encode())
    for row in files:
        h.update(f"{row['path']}\0{row['sha256']}\0{row['bytes']}\n".encode())
    return {
        "schema_version": 1,
        "kind": "CNPGP_CORE_MANIFEST",
        "name": "cnpgp",
        "version": __version__,
        "status": STATUS,
        "release_status": RELEASE_STATUS,
        "evidence_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
        "formal_qualification": False,
        "host_authenticity_verified": False,
        "game_specific_rules": False,
        "files": files,
        "core_digest": h.hexdigest(),
    }


def git_identity(repo: str | Path) -> dict[str, Any]:
    cwd = str(Path(repo).resolve())

    def run(*args: str) -> str:
        p = subprocess.run(
            ["git", "-C", cwd, *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=15,
        )
        if p.returncode != 0:
            raise CnpgpError("GIT_IDENTITY_FAILED", p.stderr.strip() or "git failed")
        return p.stdout.strip()

    try:
        head = run("rev-parse", "HEAD")
        tree = run("rev-parse", "HEAD^{tree}")
        porcelain = run("status", "--porcelain")
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise CnpgpError("GIT_UNAVAILABLE", str(exc)) from exc
    return {
        "head": head,
        "tree": tree,
        "dirty": bool(porcelain),
        "status_lines": porcelain.splitlines() if porcelain else [],
    }

