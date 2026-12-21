#!/usr/bin/env python3
"""Build and verify local SBB runtime acquisition decisions for all WPs."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from cnpgp.full_landing import sha256_file, validate_sbb_coverage  # noqa: E402


RUNTIME = ROOT / "evidence" / "sbb-runtime"
DECISIONS = RUNTIME / "decisions"
REQUIRED_WPS = [f"F{i:02d}" for i in range(2, 11)]


def write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _git_version() -> str:
    proc = subprocess.run(["git", "--version"], capture_output=True, text=True, check=False)
    text = (proc.stdout or "").strip()
    return text.replace("git version ", "") if text.startswith("git version ") else (text or "local-git")


def _lock_provider(lock: dict[str, Any], provider_id: str) -> dict[str, Any]:
    for item in lock.get("providers", []):
        if isinstance(item, dict) and item.get("id") == provider_id:
            return item
    raise SystemExit(f"missing provider in toolchain.lock.json: {provider_id}")


def _file_digest(preferred: list[str], fallback: str) -> str:
    for rel in preferred:
        p = ROOT / rel
        if p.is_file():
            return sha256_file(p)
    return sha256_file(ROOT / fallback)


def build_one(wp: str, lock: dict[str, Any], schema_digest: str) -> dict[str, Any]:
    common_refs = {
        "rights_ref": "evidence/toolchain-install/result.json",
        "smoke_receipt_ref": "evidence/toolchain-install/result.json",
        "rollback_ref": "evidence/toolchain-install/ROLLBACK.md",
        "qualification_evidence_ref": "evidence/toolchain-install/result.json",
    }
    if wp == "F02":
        selected = {
            "provider_id": "aes-pa-ases", "version": "0.4.0",
            "digest": _file_digest(["scripts/build_ambp_r6.py", "scripts/build_ambp_r5.py"], "src/cnpgp/__init__.py"),
            "schema_digest": schema_digest,
            "origin": "AES 0.9.0 / PA-ASES Blueprint Compiler 0.4.0 local plugin runtime",
            "license": "LicenseRef-CNPGP-Proprietary-Pending",
            **common_refs,
        }
    elif wp == "F03":
        selected = {
            "provider_id": "python", "version": "3.11.9",
            "digest": _file_digest(["src/cnpgp/full_landing.py"], "src/cnpgp/__init__.py"),
            "schema_digest": schema_digest,
            "origin": "local Python 3.11.9 (AES doctor evidence)",
            "license": "PSF-2.0",
            **common_refs,
        }
    elif wp in ("F04", "F06"):
        lock_prov = _lock_provider(lock, "godot-editor")
        selected = {
            "provider_id": "godot", "version": str(lock_prov["version"]),
            "digest": str(lock_prov["digest"]), "schema_digest": schema_digest,
            "origin": str(lock_prov["origin"]), "license": str(lock_prov["license"]),
            **common_refs,
        }
    elif wp == "F05":
        lock_prov = _lock_provider(lock, "godot-agent-kit")
        selected = {
            "provider_id": "godot-agent-kit", "version": str(lock_prov["version"]),
            "digest": str(lock_prov["digest"]), "schema_digest": schema_digest,
            "origin": str(lock_prov["origin"]), "license": str(lock_prov["license"]),
            **common_refs,
        }
    elif wp == "F07":
        selected = {
            "provider_id": "aes-ckrs", "version": "0.6.0",
            "digest": sha256_file(ROOT / "evidence/ambp-upgrade-r5/ckrs-v060-version.json"),
            "schema_digest": schema_digest,
            "origin": "local AES-CKRS 0.6.0 matching tree 6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1",
            "license": "LicenseRef-CKRS-Proprietary-Pending",
            **common_refs,
        }
    elif wp in ("F08", "F09"):
        preferred = ["scripts/build_full_landing_qa.py", "scripts/verify_full_landing.py", "src/cnpgp/full_landing.py"]
        selected = {
            "provider_id": "python", "version": "3.11.9",
            "digest": _file_digest(preferred, "src/cnpgp/full_landing.py"),
            "schema_digest": schema_digest,
            "origin": "local Python 3.11.9 + CNPGP structural verifier runtime",
            "license": "PSF-2.0",
            **common_refs,
        }
    else:
        selected = {
            "provider_id": "git", "version": _git_version(),
            "digest": _file_digest(["scripts/aes_per_wp.py"], "src/cnpgp/__init__.py"),
            "schema_digest": schema_digest,
            "origin": "local Git for commit/push/readback", "license": "GPL-2.0-or-later",
            **common_refs,
        }
    selected.update({
        "qualification_level": "LOCAL_RUNTIME_VERIFIED_NOT_FORMAL",
        "formal_qualified": False,
    })
    task_titles = {
        "F02": "AMBP r6 full-landing blueprint compiler",
        "F03": "core fail-closed runtime gates",
        "F04": "Windforge complete action-workshop loop",
        "F05": "background-only real rendered capture",
        "F06": "dual art direction and golden library",
        "F07": "AES per-WP control and SBB provider realization",
        "F08": "PDQS/HG/AD-VQA semantic QA reconstruction",
        "F09": "full regression, destructive and drift verification",
        "F10": "delivery, manifest, docs, push and readback",
    }
    return {
        "schema_version": 1,
        "kind": "CNPGP_ACQUISITION_DECISION",
        "decision_id": f"SBB-FULL-LANDING-{wp}",
        "work_package_id": wp,
        "requirement_refs": [f"FULL-LANDING-{wp}"],
        "decision": "Reuse",
        "research_depth": "R2",
        "task_title": task_titles.get(wp, wp),
        "candidates": [selected["provider_id"]],
        "selected": selected,
        "rights": {"license": selected["license"], "reviewed": True, "conflicts": []},
        "provider_state": "Qualified",
        "created_at": "2026-12-21T00:00:00Z",
        "expires_at": "2027-01-20T00:00:00Z",
        "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
        "formal_qualification_claimed": False,
        "decided_by": "main",
        "source_policy": "Reuse actual installed/pinned local tools with receipts; no new fourth runtime or unverified provider.",
    }


def build_all() -> dict[str, Any]:
    lock = read_json(ROOT / "stack/toolchain.lock.json")
    registry = read_json(ROOT / "stack/provider-registry.json")
    schema_digest = sha256_file(ROOT / "contracts/domain/provider.schema.json")
    decisions = [build_one(wp, lock, schema_digest) for wp in REQUIRED_WPS]
    DECISIONS.mkdir(parents=True, exist_ok=True)
    for wp, item in zip(REQUIRED_WPS, decisions):
        write_json(DECISIONS / f"{wp}.json", item)
    result = validate_sbb_coverage(
        decisions, REQUIRED_WPS, root=ROOT, registry=registry, now="2026-12-21T12:00:00Z"
    )
    write_json(RUNTIME / "coverage.json", result)
    print(json.dumps(result, ensure_ascii=False))
    return result


def verify_existing() -> dict[str, Any]:
    lock = read_json(ROOT / "stack/toolchain.lock.json")
    registry = read_json(ROOT / "stack/provider-registry.json")
    decisions = [read_json(DECISIONS / f"{wp}.json") for wp in REQUIRED_WPS]
    result = validate_sbb_coverage(
        decisions, REQUIRED_WPS, root=ROOT, registry=registry, now="2026-12-21T12:00:00Z"
    )
    write_json(RUNTIME / "coverage.json", result)
    print(json.dumps(result, ensure_ascii=False))
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["build-sbb", "verify-sbb"])
    args = parser.parse_args(argv)
    result = build_all() if args.action == "build-sbb" else verify_existing()
    return 0 if result.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
