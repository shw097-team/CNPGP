#!/usr/bin/env python3
"""R8 stack remediation:

* capability taxonomy backing capability_ids
* canonical provider records conforming to provider.schema.json
* versioned provider-registry / toolchain-lock schema validation lineage
* license facts for the four referenced providers missing lock metadata
* capability registry: implement the three former DEFER capabilities as
  code-native BUILD_DELTA capabilities with real evidence refs.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
REV = "2026.12.23-r8"

GPCR_CAPABILITIES = [
    ("design.compile", "Compile AMBP blueprint sources into deterministic PACK bundles."),
    ("game.scaffold", "Scaffold playable Godot projects with declared control contracts."),
    ("geometry.generate", "Generate 3D geometry from deterministic recipes."),
    ("character.generate", "Generate rigged characters from recipes."),
    ("material.generate", "Author deterministic materials and shaders."),
    ("texture.generate", "Generate textures and palette-bound image assets."),
    ("world.generate", "Assemble playable world scenes from generated assets."),
    ("terrain.generate", "Generate deterministic heightmaps via code-native fractal value noise."),
    ("animation.rig", "Bind rigs and animation controllers."),
    ("animation.generate", "Generate keyframes and animation clips."),
    ("vfx.generate", "Generate visual effects and shader treatments."),
    ("audio.generate", "Generate and synchronize audio cues and music."),
    ("physics.simulate", "Simulate deterministic fixed-step physics trajectories."),
    ("navigation.solve", "Solve deterministic grid navigation paths with A*."),
    ("gameplay.implement", "Implement gameplay state machines and rules."),
    ("ui.generate", "Generate HUD, menus controls and settings surfaces."),
    ("asset.optimize", "Optimize and validate exported assets."),
    ("asset.inspect", "Inspect mesh/image/glTF assets structurally."),
    ("game.playtest", "Run automated gameplay playtests and journeys."),
    ("game.profile", "Profile runtime frame time, latency and budgets."),
    ("game.validate", "Validate gameplay/QA/oracle evidence with fail-closed gates."),
    ("game.package", "Package builds and delivery artifacts."),
    ("provider.qualify", "Audit provider state, license and evidence without overclaim."),
]

LICENSE_AUDIT = {
    "schema_version": 1,
    "kind": "CNPGP_PROVIDER_LICENSE_AUDIT",
    "revision": REV,
    "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
    "note": "License facts for registry-referenced providers that are not rows in stack/toolchain.lock.json. No formal qualification or redistribution permission is implied.",
    "entries": [
        {
            "provider_id": "aes-pa-ases",
            "license": "LicenseRef-PA-ASES-Private-Product-License-v1",
            "basis": "AES-PA-ASES/LICENSE: PA-ASES Private Product License (v1), private use only; no redistribution.",
            "source_locator": "C:/Projects/Agent_Workspace/AES_Workspace/AES-PA-ASES/LICENSE",
        },
        {
            "provider_id": "blender-python",
            "license": "GPL-3.0-or-later",
            "basis": "Blender bundled Python is distributed as part of Blender under GPL-3.0-or-later; crosswalk alias of lock provider blender.",
            "source_locator": "stack/provider-identity-crosswalk.json#mappings[blender].aliases",
        },
        {
            "provider_id": "git",
            "license": "GPL-2.0-only",
            "basis": "Git is distributed under GPL-2.0-only (upstream COPYING).",
            "source_locator": "local git --version; upstream Git COPYING",
        },
        {
            "provider_id": "python",
            "license": "PSF-2.0",
            "basis": "CPython 3.11.9 is distributed under the Python Software Foundation License Version 2.",
            "source_locator": "local Python 3.11.9 license metadata",
        },
    ],
}


def rjson(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def wjson(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main() -> int:
    reg = rjson(ROOT / "stack/provider-registry.json")
    lock = rjson(ROOT / "stack/toolchain.lock.json")
    xwalk = rjson(ROOT / "stack/provider-identity-crosswalk.json")
    capreg = rjson(ROOT / "stack/capability-registry.json")

    taxonomy_ids = [cid for cid, _ in GPCR_CAPABILITIES] + ["provider.catalog"]
    wjson(ROOT / "stack/capability-taxonomy.json", {
        "schema_version": 1,
        "kind": "CNPGP_CAPABILITY_TAXONOMY",
        "revision": REV,
        "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
        "capabilities": [{"capability_id": cid, "description": desc, "scope_class": "CURRENT_LOCAL_SCOPE"}
                         for cid, desc in GPCR_CAPABILITIES]
        + [{"capability_id": "provider.catalog", "description": "Support capability for cataloged providers not referenced by a GPCR capability.", "scope_class": "CURRENT_LOCAL_SCOPE"}],
    })
    wjson(ROOT / "stack/provider-license-audit.json", LICENSE_AUDIT)

    # Resolve registry provider -> lock provider via crosswalk mappings and aliases.
    reg_to_lock: dict[str, str] = {}
    for m in xwalk.get("mappings", []):
        rid = m.get("registry_provider_id")
        lid = m.get("lock_provider_id")
        if rid and lid:
            reg_to_lock[rid] = lid
        for alias in m.get("aliases", []) or []:
            reg_to_lock[alias] = lid
    for pid in xwalk.get("exact_id_matches", []):
        reg_to_lock[pid] = pid
    lock_by_id = {p["id"]: p for p in lock.get("providers", [])}
    audit_by_id = {e["provider_id"]: e for e in LICENSE_AUDIT["entries"]}
    cap_by_provider: dict[str, list[str]] = {}
    for cap in capreg["capabilities"]:
        for pid in cap.get("provider_refs", []) or []:
            cap_by_provider.setdefault(pid, []).append(cap["capability_id"])

    def digest_or_none(value: Any) -> Any:
        return value if isinstance(value, str) and len(value) == 64 and all(c in "0123456789abcdef" for c in value) else None

    records: list[dict[str, Any]] = []
    seen: set[str] = set()
    for p in reg["providers"]:
        pid = p["provider_id"]
        seen.add(pid)
        lp = lock_by_id.get(reg_to_lock.get(pid, pid))
        lic = p.get("license") or (lp or {}).get("license") or (audit_by_id.get(pid) or {}).get("license")
        state = "Selected" if p.get("minimum_state") in ("Selected", "Qualified", "Active") else "Named"
        records.append({
            "schema_version": 1,
            "provider_id": pid,
            "capability_ids": cap_by_provider.get(pid) or ["provider.catalog"],
            "profile": p.get("profile_hint") if p.get("profile_hint") in ("core", "godot-hybrid-3d", "web-code-native", "extended-on-demand") else "core",
            "state": state,
            "qualification_status": p.get("qualification_status") if p.get("qualification_status") in ("NOT_QUALIFIED", "PENDING", "QUALIFIED", "REVOKED", "EXPIRED") else "NOT_QUALIFIED",
            "version": p.get("version") or (lp or {}).get("version") or None,
            "digest": digest_or_none(p.get("digest") or (lp or {}).get("digest")),
            "origin": p.get("origin") or (lp or {}).get("origin") or None,
            "license": lic or None,
            "schema_digest": digest_or_none(p.get("schema_digest") or (lp or {}).get("schemaDigest")),
            "smoke_receipt_ref": p.get("smoke_receipt_ref") or (lp or {}).get("smokeReceiptRef") or None,
            "rollback_ref": p.get("rollback_ref") or (lp or {}).get("rollbackRef") or None,
            "expires_at": None,
            "active_allowed": False,
        })
    # Include lock-only providers (wrapped) as canonical records too.
    for p in lock["providers"]:
        pid = p["id"]
        if pid in seen:
            continue
        seen.add(pid)
        records.append({
            "schema_version": 1,
            "provider_id": pid,
            "capability_ids": [c for c in (p.get("capabilities") or []) if c in taxonomy_ids] or ["provider.catalog"],
            "profile": "extended-on-demand",
            "state": "Selected",
            "qualification_status": "NOT_QUALIFIED",
            "version": str(p.get("version") or "unknown"),
            "digest": digest_or_none(p.get("digest")),
            "origin": p.get("origin") or None,
            "license": p.get("license"),
            "schema_digest": digest_or_none(p.get("schemaDigest")),
            "smoke_receipt_ref": p.get("smokeReceiptRef") or None,
            "rollback_ref": p.get("rollbackRef") or None,
            "expires_at": None,
            "active_allowed": False,
        })
    wjson(ROOT / "stack/provider-canonical-records.json", {
        "schema_version": 1,
        "kind": "CNPGP_PROVIDER_CANONICAL_RECORDS",
        "taxonomy_ref": "stack/capability-taxonomy.json",
        "revision": REV,
        "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
        "generated_from": ["stack/provider-registry.json", "stack/toolchain.lock.json", "stack/provider-identity-crosswalk.json", "stack/provider-license-audit.json"],
        "records": records,
    })

    # Capability registry: close license coverage identifiers and implement DEFER capabilities.
    capreg["revision"] = REV
    capreg["scope_note"] = (
        "23 logical game-production capabilities (GPCR) resolved to REUSE/ADAPT/BUILD_DELTA local implementations; "
        "no capability is DEFER and no provider is promoted to formal Qualified/Active. "
        "R8 implements terrain.generate, physics.simulate and navigation.solve as deterministic code-native BUILD_DELTA capabilities."
    )
    implementations = {
        "terrain.generate": {
            "evidence_refs": ["src/cnpgp/procedural.py", "tests/test_procedural_capabilities.py", "evidence/r8/procedural/terrain.json"],
            "rationale": "R8 implements deterministic fractal value-noise heightmap generation in code with digest-bound receipt and tests; no external terrain tool is required.",
            "build_justification": "R8 code-native deterministic terrain generator closes the former DEFER gap; tests prove seed determinism, seed sensitivity and bounds.",
        },
        "physics.simulate": {
            "evidence_refs": ["src/cnpgp/procedural.py", "tests/test_procedural_capabilities.py", "evidence/r8/procedural/physics.json"],
            "rationale": "R8 implements deterministic fixed-step ballistic physics simulation in code with trace-level receipt and regression tests.",
            "build_justification": "R8 code-native deterministic physics simulator closes the former DEFER gap; tests prove repeatability, ground landing and trace consistency.",
        },
        "navigation.solve": {
            "evidence_refs": ["src/cnpgp/procedural.py", "tests/test_procedural_capabilities.py", "evidence/r8/procedural/navigation.json"],
            "rationale": "R8 implements deterministic 4-neighbour A* grid navigation with unreachable detection and path validation tests.",
            "build_justification": "R8 code-native deterministic A* solver closes the former DEFER gap; tests prove shortest-path cost, obstacle avoidance and unreachable reporting.",
        },
    }
    for cap in capreg["capabilities"]:
        cid = cap["capability_id"]
        if cid in implementations:
            spec = implementations[cid]
            cap["disposition"] = "BUILD_DELTA"
            cap["scope_class"] = "CURRENT_LOCAL_SCOPE"
            cap["provider_refs"] = ["python"]
            cap["evidence_refs"] = spec["evidence_refs"]
            cap["rationale"] = spec["rationale"]
            cap["build_justification"] = spec["build_justification"]
            cap["reactivation_condition"] = None
    # Point capability evidence to r8 current artifacts where applicable.
    for cap in capreg["capabilities"]:
        cap["evidence_refs"] = [
            "AMBP/r8/stack-binding.json" if ref == "AMBP/r7/stack-binding.json" else ref
            for ref in cap.get("evidence_refs", [])
        ]
    wjson(ROOT / "stack/capability-registry.json", capreg)
    print(json.dumps({"ok": True, "revision": REV, "canonical_records": len(records), "taxonomy": len(taxonomy_ids)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
