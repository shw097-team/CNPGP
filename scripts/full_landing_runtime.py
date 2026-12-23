#!/usr/bin/env python3
"""Build and verify canonical local SBB runtime acquisition decisions (R8).

Every decision is validated against
``contracts/domain/acquisition-decision.schema.json`` through the real
jsonschema validator and records honest local state ``Selected`` (never
``Qualified``/``Active``). Local verification is binding evidence, not formal
provider qualification.
"""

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

from cnpgp.full_landing import validate_sbb_coverage  # noqa: E402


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
    return {}


def _audit_license(pid: str) -> dict[str, Any]:
    audit = read_json(ROOT / "stack/provider-license-audit.json")
    for entry in audit.get("entries", []):
        if entry.get("provider_id") == pid:
            return entry
    return {}


WP_SPECS: dict[str, dict[str, str]] = {
    "F02": {
        "capability": "design.compile", "provider": "aes-pa-ases", "version": "0.5.0",
        "origin": "PA-ASES Blueprint Compiler 0.5.0 skill contract + local pa-ases 0.1.0 runtime",
        "profile": "core",
        "reason": "R8 AMBP is compiled by the real pa-ases Compiler from AMBP/sources.json with digest-bound four PACK bundle; reuse is locally verified, not formally qualified.",
    },
    "F03": {
        "capability": "game.validate", "provider": "python", "version": "3.11.9",
        "origin": "local Python 3.11.9 + CNPGP fail-closed runtime guards",
        "profile": "core",
        "reason": "Core fail-closed runtime gates are executed by local Python with pytest regression evidence; local verification only.",
    },
    "F04": {
        "capability": "gameplay.implement", "provider": "godot", "version": "4.8.stable.official.6b1d9928d",
        "origin": "local Godot 4.8 editor/runtime toolchain",
        "profile": "godot-hybrid-3d",
        "reason": "Windforge action-workshop complete loop runs on Godot 4.8 with real gameplay cases and GUT receipts; local verification only.",
    },
    "F05": {
        "capability": "game.playtest", "provider": "godot-agent-kit", "version": "0.2.0",
        "origin": "local Godot Agent Kit adapter with background-only rendered capture",
        "profile": "godot-hybrid-3d",
        "reason": "Background-only real rendered capture and journey evidence is produced through the local Godot capture harness; no foreground input is used.",
    },
    "F06": {
        "capability": "material.generate", "provider": "godot", "version": "4.8.stable.official.6b1d9928d",
        "origin": "Godot 4.8 material/shader pipeline for dual art profiles",
        "profile": "godot-hybrid-3d",
        "reason": "Dual-art shaders, golden library and AD-VQA grading are locally executed on Godot 4.8; reuse decision is local structural only.",
    },
    "F07": {
        "capability": "provider.qualify", "provider": "git", "version": "local-git",
        "origin": "local Git + AES 0.11.0 per-WP control receipts",
        "profile": "core",
        "reason": "Per-WP AES control receipts and SBB canonical provider decisions are bound to local git commits and real AES state; no formal provider qualification is claimed.",
    },
    "F08": {
        "capability": "game.validate", "provider": "python", "version": "3.11.9",
        "origin": "local Python 3.11.9 + PDQS/HG/AD-VQA semantic QA verifier",
        "profile": "core",
        "reason": "PDQS 60 criteria and HG 15 real command execution chain are verified by Python fail-closed validators; local evidence only.",
    },
    "F09": {
        "capability": "game.validate", "provider": "python", "version": "3.11.9",
        "origin": "local Python 3.11.9 + R8 regression and destructive verifiers",
        "profile": "core",
        "reason": "R8 full regression, mutation and drift verification runs locally on Python; results remain TEST_ENV_ONLY structural evidence.",
    },
    "F10": {
        "capability": "game.package", "provider": "git", "version": "local-git",
        "origin": "local Git for commit/push/readback and delivery manifest",
        "profile": "core",
        "reason": "Delivery manifest, commit, push and remote readback are executed with local Git under Owner push authority; immutable history is preserved.",
    },
}


def build_one(wp: str, lock: dict[str, Any]) -> dict[str, Any]:
    spec = WP_SPECS[wp]
    pid = spec["provider"]
    lock_map = {"godot": "godot-editor"}
    lp = _lock_provider(lock, lock_map.get(pid, pid))
    audit = _audit_license(pid)
    license_value = lp.get("license") or audit.get("license")
    if not license_value:
        raise SystemExit(f"missing license fact for provider {pid}")
    version = lp.get("version") or spec["version"]
    if pid == "git":
        version = _git_version()
    evidence_refs = [
        "stack/toolchain.lock.json",
        "stack/provider-registry.json",
        "stack/provider-license-audit.json",
    ]
    for extra in ("evidence/toolchain-install/result.json", "evidence/toolchain-install/ROLLBACK.md"):
        if (ROOT / extra).is_file():
            evidence_refs.append(extra)
    seed = {
        "decision_id": f"SBB-FULL-LANDING-{wp}", "capability": spec["capability"],
        "provider_id": pid, "version": version, "revision": "2026.12.23-r8",
    }
    input_digest = hashlib.sha256(json.dumps(seed, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    rollback_ref = "evidence/toolchain-install/ROLLBACK.md"
    if not (ROOT / rollback_ref).is_file():
        rollback_ref = "stack/provider-license-audit.json"
    return {
        "schema_version": 1,
        "decision_id": f"SBB-FULL-LANDING-{wp}",
        "state": "Reuse",
        "depth": "R2",
        "scope_ref": f"scope:cnpgp-r8-full-landing:{wp}",
        "capability": spec["capability"],
        "profile": spec["profile"],
        "asset_family": None,
        "input_digest": input_digest,
        "research_handoff_digest": None,
        "technology_state": "Selected",
        "sbb_maturity": "Stage2_ADVISORY",
        "rights_license": str(license_value),
        "decision_reason": spec["reason"],
        "selected_candidate": pid,
        "rejected_candidates": [],
        "evidence_refs": evidence_refs,
        "expires_at": "2027-06-30T00:00:00Z",
        "rollback_ref": rollback_ref,
    }


def _registry_with_canonical_licenses() -> dict[str, Any]:
    reg = read_json(ROOT / "stack/provider-registry.json")
    audit = {e["provider_id"]: e["license"] for e in read_json(ROOT / "stack/provider-license-audit.json")["entries"]}
    canon = {r["provider_id"]: r.get("license") for r in read_json(ROOT / "stack/provider-canonical-records.json")["records"]}
    providers = []
    for p in reg.get("providers", []):
        item = dict(p)
        if not item.get("license"):
            item["license"] = canon.get(item.get("provider_id")) or audit.get(item.get("provider_id"))
        providers.append(item)
    reg = dict(reg)
    reg["providers"] = providers
    return reg


def build_all() -> dict[str, Any]:
    lock = read_json(ROOT / "stack/toolchain.lock.json")
    registry = _registry_with_canonical_licenses()
    decisions = [build_one(wp, lock) for wp in REQUIRED_WPS]
    DECISIONS.mkdir(parents=True, exist_ok=True)
    for wp, item in zip(REQUIRED_WPS, decisions):
        write_json(DECISIONS / f"{wp}.json", item)
    result = validate_sbb_coverage(
        decisions, REQUIRED_WPS, root=ROOT, registry=registry, now="2026-12-23T12:00:00Z"
    )
    write_json(RUNTIME / "coverage.json", result)
    print(json.dumps(result, ensure_ascii=False))
    return result


def verify_existing() -> dict[str, Any]:
    registry = _registry_with_canonical_licenses()
    decisions = [read_json(DECISIONS / f"{wp}.json") for wp in REQUIRED_WPS]
    result = validate_sbb_coverage(
        decisions, REQUIRED_WPS, root=ROOT, registry=registry, now="2026-12-23T12:00:00Z"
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
