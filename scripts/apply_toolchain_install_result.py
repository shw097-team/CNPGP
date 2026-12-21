#!/usr/bin/env python3
"""Apply local tool smoke receipts to the active provider lock/profile.

Keeps the r4 historical profile/adjudication untouched; adds an explicit
local-smoke-verified profile and updates the existing r4-compatible lock.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    result_path = ROOT / "evidence" / "toolchain-install" / "result.json"
    result = json.loads(result_path.read_text(encoding="utf-8"))
    if not result.get("ok"):
        raise SystemExit("toolchain smoke result is not ok; refusing to update lock/profile")
    lock_path = ROOT / "stack" / "toolchain.lock.json"
    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    schema_path = ROOT / "contracts" / "domain" / "provider.schema.json"
    schema_digest = sha256(schema_path)
    receipt_sha = sha256(result_path)
    rollback_ref = "evidence/toolchain-install/ROLLBACK.md"
    rollback_sha = sha256(ROOT / rollback_ref)
    mapping = [
        ("CN-TL-GODOT-EDITOR", "godot-editor", "runtime", ["runtime.godot", "game.build"], "binary_sha256"),
        ("CN-TL-GODOT-EXPORT-TEMPLATES", "godot-export-templates", "build_adapter", ["game.export.windows"], "digest"),
        ("CN-TL-BLENDER", "blender", "asset_generator", ["assets.geometry", "assets.glb", "assets.rig"], "binary_sha256"),
        ("CN-TL-GLTF-VALIDATOR", "gltf-validator", "verifier", ["assets.gltf.validate"], "tree_sha256"),
        ("CN-TL-GUT", "gut", "test_runner", ["game.test.gut"], "tree_sha256"),
        ("CN-TL-GODOT-AGENT-KIT", "godot-agent-kit", "runtime_adapter", ["game.input.localhost", "game.observe"], "tree_sha256"),
        ("CN-TL-FFMPEG", "ffmpeg", "evidence_transcoder", ["evidence.media"], "binary_sha256"),
        ("CN-TL-PILLOW", "pillow", "asset_inspector", ["assets.image.inspect"], "tree_sha256"),
        ("CN-TL-TRIMESH", "trimesh", "asset_inspector", ["assets.mesh.inspect"], "tree_sha256"),
        ("CN-TL-GODOGEN", "godogen-skills", "skill_pack", ["skills.engine_guide", "skills.asset_gen"], "tree_sha256"),
        ("CN-TL-OSV-SCANNER", "osv-scanner", "supply_verifier", ["supply.vulnerability.scan"], "binary_sha256"),
        ("CN-TL-REUSE-TOOL", "reuse-tool", "supply_verifier", ["supply.license.lint"], "tree_sha256"),
        ("CN-TL-SPDX", "spdx-tools", "supply_verifier", ["supply.spdx.validate"], "tree_sha256"),
        ("CN-TL-CYCLONEDX", "cyclonedx-bom", "supply_sbom", ["supply.cyclonedx.sbom"], "tree_sha256"),
        ("CN-TL-SLSA", "slsa-verifier", "supply_verifier", ["supply.slsa.verify"], "binary_sha256"),
    ]
    tools = result.get("tools") or {}
    existing = {p.get("id"): p for p in lock.get("providers", [])}
    for tool_id, provider_id, provider_type, capabilities, digest_key in mapping:
        tool = tools.get(tool_id) or {}
        digest = tool.get("digest") or tool.get(digest_key)
        if not isinstance(digest, str) or len(digest) != 64:
            raise SystemExit(f"missing digest for {tool_id}: {digest}")
        entry = {
            "id": provider_id,
            "providerType": provider_type,
            "priority": "P1",
            "qualificationState": "LOCAL_TOOL_SMOKE_VERIFIED_NOT_FORMAL",
            "capabilities": capabilities,
            "version": str(tool.get("version") or tool.get("commit") or "pinned"),
            "commit": tool.get("commit") or ("pinned-archive" if not str(tool.get("origin", "")).startswith("existing") else "local-existing"),
            "digest": digest,
            "digestBasis": tool.get("digest_basis") or "receipt-bound tool digest",
            "origin": str(tool.get("origin") or "local pinned source"),
            "license": str(tool.get("license") or "see receipt"),
            "rightsRef": "evidence/toolchain-install/result.json",
            "schemaDigest": schema_digest,
            "smokeReceiptRef": "evidence/toolchain-install/result.json",
            "smokeReceiptDigest": receipt_sha,
            "negativeSmokeRef": "evidence/toolchain-install/result.json",
            "rollbackRef": rollback_ref,
            "rollbackDigest": rollback_sha,
            "expiresAt": "2027-01-20T00:00:00Z",
            "qualifiedReceiptRef": "evidence/toolchain-install/result.json",
            "activationReceiptRef": None,
            "localTested": True,
            "formalQualified": False,
            "limitations": "Local tool smoke only; not PA-ASES J5, host attestation, formal provider qualification or publication authority.",
        }
        existing[provider_id] = entry
    lock["providers"] = list(existing.values())
    lock["limitations"] = [
        "Godot/Blender/GUT/FFmpeg/glTF/Agent Kit/Pillow/Trimesh/Godogen have LOCAL_TOOL_SMOKE_VERIFIED receipts only; formalAdmission=false and host_authenticity_verified=false remain mandatory.",
        "TG-INSTALL-03 supply tools OSV-Scanner 2.8.0, REUSE 6.3.0, spdx-tools 0.8.5, cyclonedx-bom 9.0.2 and SLSA verifier 2.7.1 are locally smoke-verified; protected attestation for CNPGP is not self-signed and is optional per owner ruling.",
        "Godogen assets service remains DO_NOT_INSTALL_GATED_OFF (CR-25); no GPU/data/license consent was asserted.",
    ]
    write_json(lock_path, lock)
    lock_sha = sha256(lock_path)

    old_profile_path = ROOT / "profiles" / "production" / "godot-hybrid-3d.json"
    old_profile = json.loads(old_profile_path.read_text(encoding="utf-8"))
    active = dict(old_profile)
    active.update(
        {
            "profile_id": "godot-hybrid-3d-active-local-smoke",
            "successor_of": "profiles/production/godot-hybrid-3d.json",
            "state": "LOCAL_TOOL_SMOKE_VERIFIED_NOT_FORMAL",
            "taxonomy_state": "Selected_Installed_LocalSmokeVerified_NotFormalQualified",
            "install_gate_status": "PASS_LOCAL_TOOL_SMOKE",
            "install_receipts": [
                {
                    "tool_id": tool_id,
                    "receipt_ref": "evidence/toolchain-install/result.json",
                    "status": (tools.get(tool_id) or {}).get("status"),
                }
                for tool_id, *_ in mapping
            ],
            "install_state": "INSTALLED_IN_IGNORED_TOOLCHAIN_ROOT_SMOKE_VERIFIED",
            "lock_digest": lock_sha,
            "qualification_receipt": "evidence/toolchain-install/result.json",
            "quality_claim": "NOT_RUN_PDQS_HG_HUMAN_REVIEW",
            "limitations": [
                "Local tool smoke and local render evidence only; visual/screenshot capture stops under background-only user policy.",
                "Not host attestation, PA-ASES J5, formal provider qualification, human review or publication authorization.",
                "TG-INSTALL-03 supply tools are locally smoke-verified; CNPGP CycloneDX SBOM is generated and SLSA verifier negative test rejects non-matching provenance; no self-signature.",
                "Godogen is selected skills only; godogen_assets is DO_NOT_INSTALL_GATED_OFF (CR-25).",
            ],
        }
    )
    active_path = ROOT / "profiles" / "production" / "godot-hybrid-3d-active.json"
    write_json(active_path, active)
    update = {
        "schema_version": 1,
        "kind": "CNPGP_TOOLCHAIN_LOCK_PROFILE_UPDATE",
        "status": "LOCAL_TOOL_SMOKE_VERIFIED_NOT_FORMAL",
        "lock_sha256": lock_sha,
        "active_profile": "profiles/production/godot-hybrid-3d-active.json",
        "active_profile_sha256": sha256(active_path),
        "r4_base_profile_preserved": "profiles/production/godot-hybrid-3d.json",
        "r4_base_profile_sha256": sha256(old_profile_path),
        "adjudication_sha256": sha256(ROOT / "AMBP" / "upgrade" / "toolchain-installation-adjudication.json"),
        "receipt_sha256": receipt_sha,
        "formalAdmission": False,
        "host_authenticity_verified": False,
        "providers_added": [m[1] for m in mapping],
    }
    write_json(ROOT / "evidence" / "toolchain-install" / "lock-profile-update.json", update)
    print(json.dumps({"ok": True, "lock_sha256": lock_sha, **update}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
