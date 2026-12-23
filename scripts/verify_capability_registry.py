#!/usr/bin/env python3
"""Fail-closed structural verifier for the CNPGP game-production capability registry.

Checks the 23 GPCR capability IDs from the external-tools integration discussion,
Reuse/Adapt/Build/Defer dispositions, provider traceability, and computes the
10 RFCC acceptance gates honestly (gaps are reported, never silently upgraded).
TEST_ENV_ONLY_LOCAL_STRUCTURAL; not formal qualification.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CAPABILITY_IDS = [
    "design.compile", "game.scaffold", "geometry.generate", "character.generate",
    "material.generate", "texture.generate", "world.generate", "terrain.generate",
    "animation.rig", "animation.generate", "vfx.generate", "audio.generate",
    "physics.simulate", "navigation.solve", "gameplay.implement", "ui.generate",
    "asset.optimize", "asset.inspect", "game.playtest", "game.profile",
    "game.validate", "game.package", "provider.qualify",
]
DISPOSITIONS = {"REUSE", "ADAPT", "BUILD_DELTA", "DEFER", "NA"}
GATES = [
    "capability_coverage", "reuse_assessment", "build_justification",
    "provider_traceability", "duplicate_tool_identity", "license_coverage",
    "provider_qualification", "invocation_evidence", "integration_regression",
    "unresolved_critical_gap",
]


def _load(path: Path, errors: list[str], label: str):
    if not path.is_file():
        errors.append(f"missing {label}")
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        errors.append(f"invalid JSON {label}: {exc}")
        return None


def validate(root: str | Path = ROOT) -> dict:
    root = Path(root)
    errors: list[str] = []
    warnings: list[str] = []
    reg = _load(root / "stack/capability-registry.json", errors, "capability-registry.json")
    preg = _load(root / "stack/provider-registry.json", errors, "provider-registry.json")
    lock = _load(root / "stack/toolchain.lock.json", errors, "toolchain.lock.json")
    xwalk = _load(root / "stack/provider-identity-crosswalk.json", errors, "provider-identity-crosswalk.json")
    if not all(isinstance(x, dict) for x in (reg, preg, lock, xwalk)):
        return {"ok": False, "errors": errors, "status": "FAIL_CLOSED"}

    caps = reg.get("capabilities") if isinstance(reg.get("capabilities"), list) else []
    ids = [c.get("capability_id") for c in caps if isinstance(c, dict)]
    if ids != CAPABILITY_IDS:
        errors.append("capability ids are not the exact 23 GPCR ids in order")
    if len(ids) != len(set(ids)):
        errors.append("duplicate capability ids")
    if reg.get("formal_qualification") is not False:
        errors.append("formal_qualification must be false")

    registry_ids = {p.get("provider_id") for p in preg.get("providers", []) if isinstance(p, dict)}
    lock_by_id = {p.get("id"): p for p in lock.get("providers", []) if isinstance(p, dict)}
    reg_to_lock: dict[str, str] = {}
    for m in xwalk.get("mappings", []):
        if isinstance(m, dict) and m.get("registry_provider_id"):
            reg_to_lock[m["registry_provider_id"]] = m.get("lock_provider_id")
    for pid in xwalk.get("exact_id_matches", []):
        reg_to_lock[pid] = pid

    referenced_providers: set[str] = set()
    for cap in caps:
        if not isinstance(cap, dict):
            errors.append("capability entry is not object")
            continue
        cid = cap.get("capability_id")
        disp = cap.get("disposition")
        scope = cap.get("scope_class")
        if disp not in DISPOSITIONS:
            errors.append(f"invalid disposition {cid}:{disp}")
        if scope not in ("CURRENT_LOCAL_SCOPE", "DEFERRED_FUTURE_SCOPE"):
            errors.append(f"invalid scope_class {cid}:{scope}")
        if not isinstance(cap.get("rationale"), str) or len(cap["rationale"].strip()) < 12:
            errors.append(f"rationale missing/short {cid}")
        if scope == "CURRENT_LOCAL_SCOPE" and disp in ("DEFER", "NA"):
            errors.append(f"current-scope capability cannot be deferred/NA {cid}")
        if scope == "DEFERRED_FUTURE_SCOPE" and disp != "DEFER":
            errors.append(f"deferred-scope capability should use DEFER {cid}")
        if disp in ("REUSE", "ADAPT", "BUILD_DELTA"):
            provs = cap.get("provider_refs") if isinstance(cap.get("provider_refs"), list) else []
            refs = cap.get("evidence_refs") if isinstance(cap.get("evidence_refs"), list) else []
            if not provs:
                errors.append(f"missing provider_refs {cid}")
            for p in provs:
                if p not in registry_ids:
                    errors.append(f"provider ref not in provider-registry {cid}:{p}")
                referenced_providers.add(p)
            if not refs:
                errors.append(f"missing evidence_refs {cid}")
            for ref in refs:
                if "\\" in str(ref) or ".." in str(ref).split("/") or not (root / str(ref)).is_file():
                    errors.append(f"evidence ref missing {cid}:{ref}")
            if disp == "BUILD_DELTA":
                bj = cap.get("build_justification")
                if not isinstance(bj, str) or len(bj.strip()) < 12:
                    errors.append(f"BUILD_DELTA needs build_justification {cid}")
        elif disp == "DEFER":
            rc = cap.get("reactivation_condition")
            if not isinstance(rc, str) or len(rc.strip()) < 12:
                errors.append(f"DEFER needs reactivation_condition {cid}")

    # ---- RFCC gates (honest computation; gaps are reported) -------------
    dup_names: dict[str, int] = {}
    for p in preg.get("providers", []):
        if not isinstance(p, dict):
            continue
        key = re.sub(r"[^a-z0-9]+", "-", str(p.get("display_name", p.get("provider_id", ""))).lower()).strip("-")
        if key:
            dup_names[key] = dup_names.get(key, 0) + 1
    duplicate_count = sum(v - 1 for v in dup_names.values() if v > 1)

    license_known = 0
    missing_license = []
    for pid in sorted(referenced_providers):
        lock_id = reg_to_lock.get(pid, pid)
        lp = lock_by_id.get(lock_id) or lock_by_id.get(pid)
        if isinstance(lp, dict) and isinstance(lp.get("license"), str) and lp["license"].strip():
            license_known += 1
        else:
            missing_license.append(pid)
    license_pct = round(100.0 * license_known / len(referenced_providers), 2) if referenced_providers else 0.0

    qualified_bogus = 0
    for p in preg.get("providers", []):
        if isinstance(p, dict) and p.get("qualification_status") == "QUALIFIED" and not p.get("digest"):
            qualified_bogus += 1

    crosswalk_errors = []
    for m in xwalk.get("mappings", []):
        if not isinstance(m, dict):
            continue
        if m.get("lock_provider_id") not in lock_by_id:
            crosswalk_errors.append(f"crosswalk lock id missing: {m.get('lock_provider_id')}")
        if m.get("registry_provider_id") not in registry_ids:
            crosswalk_errors.append(f"crosswalk registry id missing: {m.get('registry_provider_id')}")

    current = [c for c in caps if isinstance(c, dict) and c.get("scope_class") == "CURRENT_LOCAL_SCOPE"]
    current_resolved = [c for c in current if c.get("disposition") in ("REUSE", "ADAPT", "BUILD_DELTA")]
    critical_gaps = [c.get("capability_id") for c in current if c not in current_resolved]
    deferred = [c.get("capability_id") for c in caps if isinstance(c, dict) and c.get("disposition") == "DEFER"]

    gates = {
        "capability_coverage": len(caps) == 23 and all(c.get("disposition") for c in caps if isinstance(c, dict)),
        "reuse_assessment": all(isinstance(c.get("disposition"), str) and isinstance(c.get("rationale"), str) for c in caps if isinstance(c, dict)),
        "build_justification": all(
            c.get("disposition") != "BUILD_DELTA" or len(str(c.get("build_justification") or "").strip()) >= 12
            for c in caps if isinstance(c, dict)
        ),
        "provider_traceability": not errors or all(
            "provider ref not in provider-registry" not in e and "evidence ref missing" not in e for e in errors
        ),
        "duplicate_tool_identity": duplicate_count == 0,
        "license_coverage": license_pct == 100.0,
        "provider_qualification": qualified_bogus == 0,
        "invocation_evidence": all(
            (c.get("disposition") not in ("REUSE", "ADAPT", "BUILD_DELTA"))
            or all((root / str(r)).is_file() for r in (c.get("evidence_refs") or []))
            for c in caps if isinstance(c, dict)
        ),
        "integration_regression": (root / "scripts/verify_full_landing.py").is_file()
        and (root / "tests/test_capability_registry.py").is_file(),
        "unresolved_critical_gap": len(critical_gaps) == 0,
    }
    if crosswalk_errors:
        warnings.extend(crosswalk_errors)
    gate_pass = sum(1 for v in gates.values() if v)
    return {
        "schema_version": 1,
        "kind": "CNPGP_CAPABILITY_REGISTRY_VERIFICATION",
        "revision": reg.get("revision"),
        "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
        "formal_qualification": False,
        "host_authenticity_verified": False,
        "ok": not errors,
        "status": "CAPABILITY_REGISTRY_STRUCTURAL_OK" if not errors else "FAIL_CLOSED",
        "rfcc_gates": gates,
        "rfcc_gate_pass_count": gate_pass,
        "rfcc_gates_total": len(GATES),
        "rfcc_gates_status": "PASS" if gate_pass == len(GATES) else "PARTIAL_GAPS_RECORDED",
        "gaps_recorded": {
            "duplicate_tool_identity_count": duplicate_count,
            "license_coverage_percent": license_pct,
            "license_missing_providers": missing_license,
            "deferred_nonblocking_capabilities": deferred,
            "crosswalk_warnings": crosswalk_errors,
        },
        "referenced_providers": sorted(referenced_providers),
        "errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", default=str(ROOT))
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    result = validate(args.root)
    text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
