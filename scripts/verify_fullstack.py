#!/usr/bin/env python3
"""Fail-closed verifier for the 2026-12-21 CNPGP full-stack loop evidence.

Checks cross-file bindings, raw log presence/exit semantics, validator reports,
manifest/GLB hashes, Windforge bridge logs/save/receipt consistency, delivery
artifact hashes (when local ignored artifacts are required), install rollback,
local inventory and plan statuses. It never claims formal qualification.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
FULLSTACK_STATUS = "FULLSTACK_LOCAL_SLICE_VERIFIED_WITH_HOLD"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def tree_digest(root: Path, directory: Path, pattern: str) -> str:
    rows = []
    for path in sorted(directory.rglob(pattern)):
        if path.is_file():
            rows.append([path.relative_to(directory).as_posix(), sha256(path)])
    return hashlib.sha256(json.dumps(rows, separators=(",", ":")).encode()).hexdigest()


def is_sha(value: Any) -> bool:
    return isinstance(value, str) and len(value) == 64 and all(c in "0123456789abcdef" for c in value) and value != "0" * 64


def load(root: Path, rel: str, errors: list[str]) -> Any:
    path = root / rel
    if not path.is_file():
        errors.append(f"missing {rel}")
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        errors.append(f"invalid JSON {rel}: {exc}")
        return None


def verify_log_refs(obj: Any, root: Path, errors: list[str], label: str) -> None:
    """Every saved log object must have existing stdout/stderr and sound exit flags."""
    if isinstance(obj, dict):
        if {"exit", "stdout", "stderr"} <= set(obj):
            for key in ("stdout", "stderr"):
                ref = obj.get(key)
                if not isinstance(ref, str) or not (root / ref).is_file():
                    errors.append(f"{label}: missing raw {key} file {ref}")
            exit_code = obj.get("exit")
            if not isinstance(exit_code, int) or isinstance(exit_code, bool):
                errors.append(f"{label}: non-integer exit")
            else:
                if isinstance(obj.get("ok"), bool) and obj["ok"] != (exit_code == 0):
                    errors.append(f"{label}: ok flag disagrees with exit {exit_code}")
                if isinstance(obj.get("rejected_nonzero"), bool) and obj["rejected_nonzero"] != (exit_code != 0):
                    errors.append(f"{label}: rejected_nonzero disagrees with exit {exit_code}")
                if isinstance(obj.get("rejected"), bool) and obj["rejected"] != (exit_code != 0):
                    errors.append(f"{label}: rejected disagrees with exit {exit_code}")
        for key, value in obj.items():
            verify_log_refs(value, root, errors, f"{label}.{key}")
    elif isinstance(obj, list):
        for idx, value in enumerate(obj):
            verify_log_refs(value, root, errors, f"{label}[{idx}]")


def check_plan(root: Path, errors: list[str]) -> list[str]:
    plan = load(root, "evidence/loops/2026-12-21-fullstack/plan.json", errors)
    if not isinstance(plan, dict):
        return []
    nodes = plan.get("nodes")
    if not isinstance(nodes, list) or not nodes:
        errors.append("plan: missing nodes")
        return []
    ids = [n.get("id") for n in nodes if isinstance(n, dict)]
    if len(ids) != len(set(ids)) or "L00" not in ids or "L10" not in ids:
        errors.append("plan: duplicate or missing node ids")
    deps: dict[str, list[str]] = {}
    holds: list[str] = []
    for node in nodes:
        if not isinstance(node, dict) or not isinstance(node.get("id"), str):
            errors.append("plan: invalid node")
            continue
        nid = node["id"]
        deps[nid] = node.get("depends_on") or []
        status = node.get("status")
        if not isinstance(status, str) or not status.strip():
            errors.append(f"plan: node {nid} missing status")
            continue
        if any(tok in status for tok in ("HOLD", "PARTIAL", "PENDING")):
            holds.append(nid)
    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(node: str) -> None:
        if node in visiting:
            errors.append(f"plan: cycle at {node}")
            return
        if node in visited:
            return
        visiting.add(node)
        for dep in deps.get(node, []):
            if dep not in deps:
                errors.append(f"plan: unknown dependency {dep} for {node}")
            else:
                visit(dep)
        visiting.remove(node)
        visited.add(node)

    for node in deps:
        visit(node)
    return sorted(holds)


def check_toolchain(root: Path, errors: list[str]) -> None:
    result = load(root, "evidence/toolchain-install/result.json", errors)
    lock = load(root, "stack/toolchain.lock.json", errors)
    profile = load(root, "profiles/production/godot-hybrid-3d-active.json", errors)
    update = load(root, "evidence/toolchain-install/lock-profile-update.json", errors)
    if not all(isinstance(x, dict) for x in [result, lock, profile, update]):
        return
    if result.get("ok") is not True or result.get("status") != "TOOLCHAIN_LOCAL_SMOKE_VERIFIED_TEST_ENV_ONLY":
        errors.append("toolchain: result not locally verified")
    if result.get("formal_qualification") is not False or result.get("host_authenticity_verified") is not False:
        errors.append("toolchain: overclaims formal/host status")
    gates = result.get("gates") or {}
    expected_gates = {
        "TG-INSTALL-01": "PASS_LOCAL_TOOL_SMOKE",
        "TG-INSTALL-02": "PASS_LOCAL_TOOL_SMOKE_WITH_CR25_OFF",
        "TG-INSTALL-03": "BLOCKED_SHARED_AVAILABILITY",
    }
    for gate, expected in expected_gates.items():
        if (gates.get(gate) or {}).get("status") != expected:
            errors.append(f"toolchain: {gate} status is not {expected}")
    expected_hashes = {
        "godot-win64.zip": "a7e86c1dcbf8a1846f5f26c3d35a2bdd222459b5fc74c52f13f4422941e38001",
        "godot-templates.tpz": "b8469c093e25fab3b78c8e3e12474cd962550116ba363eac7bb83adc9c730c78",
        "blender-win64.zip": "7545c1e6e505297e8ba63d2cd6939daeba6c90c91946a8f6b7ef741e334b8005",
        "godot-agent-kit-0.2.0.zip": "4f812d0f39d374ad61c838ca13af90b4aa0b613ecaa576d2e43c0536b16c6b1c",
        "godogen-pinned.zip": "42d824344d61e773b44c03f7f5166ad84dc111b89cfc57eb96bf805828967165",
    }
    download_hashes = result.get("download_hashes") or {}
    for key, expected in expected_hashes.items():
        if download_hashes.get(key) != expected:
            errors.append(f"toolchain: pinned download hash mismatch {key}")
    for key in ("gut-v9.6.1.zip", "gltf-validator-2.0.0-dev.3.10.tgz",
                "pillow-13.0.0-cp311-cp311-win_amd64.whl",
                "trimesh-5.2.5-py3-none-any.whl",
                "numpy-2.4.6-cp311-cp311-win_amd64.whl"):
        if not is_sha(download_hashes.get(key)):
            errors.append(f"toolchain: missing/nonzero download hash {key}")
    refs = result.get("reference_hashes") or {}
    if refs.get("src/cnpgp") != tree_digest(root, root / "src/cnpgp", "*.py"):
        errors.append("toolchain: src/cnpgp reference hash mismatch")
    if refs.get("contracts/domain") != tree_digest(root, root / "contracts/domain", "*.json"):
        errors.append("toolchain: contracts/domain reference hash mismatch")
    if refs.get("scripts/toolchain_smoke.py") != sha256(root / "scripts/toolchain_smoke.py"):
        errors.append("toolchain: smoke script hash mismatch")
    verify_log_refs(result, root, errors, "toolchain")
    tools = result.get("tools") or {}
    mandatory = [
        "CN-TL-GODOT-EDITOR", "CN-TL-GODOT-EXPORT-TEMPLATES", "CN-TL-BLENDER",
        "CN-TL-GLTF-VALIDATOR", "CN-TL-GUT", "CN-TL-GODOT-AGENT-KIT", "CN-TL-FFMPEG",
    ]
    for tool_id in mandatory + ["CN-TL-PILLOW", "CN-TL-TRIMESH", "CN-TL-GODOGEN"]:
        if not str((tools.get(tool_id) or {}).get("status", "")).startswith("VERIFIED"):
            errors.append(f"toolchain: {tool_id} missing local verification")
    if (tools.get("CN-TL-GODOGEN-ASSETS") or {}).get("status") != "DO_NOT_INSTALL_GATED_OFF":
        errors.append("toolchain: CR-25 godogen_assets must be explicitly gated off")
    if (tools.get("CN-TL-GODOT-AGENT-KIT") or {}).get("negative", {}).get("loopback_only") is not True:
        errors.append("toolchain: Agent Kit loopback-only proof missing")
    supply_logs = (gates.get("TG-INSTALL-03") or {}).get("raw_where_logs") or {}
    if len(supply_logs) < 5:
        errors.append("toolchain: TG-INSTALL-03 raw availability logs missing")
    for tool_id, command_logs in supply_logs.items():
        if not isinstance(command_logs, dict) or not command_logs:
            errors.append(f"toolchain: empty supply raw logs {tool_id}")
    if lock.get("formalAdmission") is not False or lock.get("status") != "LOCAL_TESTED_CANDIDATE":
        errors.append("toolchain lock: formalAdmission/status invalid")
    providers = {p.get("id"): p for p in lock.get("providers", []) if isinstance(p, dict)}
    result_sha = sha256(root / "evidence/toolchain-install/result.json")
    schema_sha = sha256(root / "contracts/domain/provider.schema.json")
    rollback_ref = "evidence/toolchain-install/ROLLBACK.md"
    if not (root / rollback_ref).is_file():
        errors.append("toolchain lock: rollback doc missing")
    mapping = [
        ("CN-TL-GODOT-EDITOR", "godot-editor", "binary_sha256"),
        ("CN-TL-GODOT-EXPORT-TEMPLATES", "godot-export-templates", "digest"),
        ("CN-TL-BLENDER", "blender", "binary_sha256"),
        ("CN-TL-GLTF-VALIDATOR", "gltf-validator", "tree_sha256"),
        ("CN-TL-GUT", "gut", "tree_sha256"),
        ("CN-TL-GODOT-AGENT-KIT", "godot-agent-kit", "tree_sha256"),
        ("CN-TL-FFMPEG", "ffmpeg", "binary_sha256"),
        ("CN-TL-PILLOW", "pillow", "tree_sha256"),
        ("CN-TL-TRIMESH", "trimesh", "tree_sha256"),
        ("CN-TL-GODOGEN", "godogen-skills", "tree_sha256"),
    ]
    for tool_id, pid, digest_key in mapping:
        provider = providers.get(pid)
        tool = tools.get(tool_id) or {}
        if not provider:
            errors.append(f"toolchain lock: missing provider {pid}")
            continue
        expected_digest = tool.get(digest_key)
        if provider.get("digest") != expected_digest or not is_sha(provider.get("digest")):
            errors.append(f"toolchain lock: {pid} digest does not match tool receipt")
        if provider.get("schemaDigest") != schema_sha:
            errors.append(f"toolchain lock: {pid} schemaDigest mismatch")
        if provider.get("smokeReceiptRef") != "evidence/toolchain-install/result.json" or provider.get("smokeReceiptDigest") != result_sha:
            errors.append(f"toolchain lock: {pid} smoke receipt binding mismatch")
        if provider.get("rollbackRef") != rollback_ref or provider.get("formalQualified") is not False:
            errors.append(f"toolchain lock: {pid} rollback/formal flag invalid")
    lock_sha = sha256(root / "stack/toolchain.lock.json")
    if profile.get("lock_digest") != lock_sha:
        errors.append("profile: lock_digest does not match actual lock file")
    if profile.get("qualification_receipt") != "evidence/toolchain-install/result.json":
        errors.append("profile: qualification receipt path invalid")
    if profile.get("state") != "LOCAL_TOOL_SMOKE_VERIFIED_NOT_FORMAL" or profile.get("install_gate_status") != "PASS_LOCAL_TOOL_SMOKE":
        errors.append("profile: active tool profile state invalid")
    if profile.get("publicRelease") is not False or profile.get("isAesActiveProfile") is not False or (profile.get("release") or {}).get("allow_publication") is not False:
        errors.append("profile: overclaims public/AES active status")
    if update.get("lock_sha256") != lock_sha:
        errors.append("toolchain update receipt: lock digest mismatch")
    if update.get("active_profile_sha256") != sha256(root / "profiles/production/godot-hybrid-3d-active.json"):
        errors.append("toolchain update receipt: active profile digest mismatch")
    if update.get("r4_base_profile_sha256") != sha256(root / "profiles/production/godot-hybrid-3d.json"):
        errors.append("toolchain update receipt: r4 base profile digest mismatch")
    if len(profile.get("install_receipts") or []) < 7:
        errors.append("profile: missing install receipts")


def check_assets(root: Path, errors: list[str]) -> None:
    report = load(root, "evidence/assets-3d/report.json", errors)
    manifest_rel = "games/windforge-expedition/assets/models/manifest.json"
    manifest = load(root, manifest_rel, errors)
    if not isinstance(report, dict) or not isinstance(manifest, dict):
        return
    manifest_path = root / manifest_rel
    if report.get("ok") is not True or report.get("status") != "AAF3D_LOCAL_VERIFIED_FROZEN_HASH_TEST_ENV_ONLY":
        errors.append("assets: report not verified")
    if report.get("formal_qualification") is not False or report.get("host_authenticity_verified") is not False:
        errors.append("assets: overclaims formal/host status")
    if report.get("build_reproducibility_policy") != "FROZEN_OUTPUT_HASH_ONLY":
        errors.append("assets: missing frozen hash policy")
    if report.get("manifest") != manifest_rel or report.get("manifest_sha256") != sha256(manifest_path):
        errors.append("assets: report manifest binding mismatch")
    files = manifest.get("files") or []
    if report.get("rows") != files:
        errors.append("assets: report rows differ from manifest rows")
    if len(files) != 12:
        errors.append("assets manifest: expected 12 GLB LOD files")
    expected_manifest_digest = hashlib.sha256(
        json.dumps(files, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    if manifest.get("manifest_digest") != expected_manifest_digest:
        errors.append("assets manifest: manifest_digest mismatch")
    canonical_count = sum(1 for row in files if row.get("deterministic_rebuild") is True)
    raw_count = sum(1 for row in files if row.get("raw_rebuild_byte_identical") is True)
    if report.get("canonical_rebuild_match_count") != canonical_count:
        errors.append("assets: canonical_rebuild_match_count mismatch")
    if report.get("all_deterministic_rebuild") != (canonical_count == len(files)):
        errors.append("assets: all_deterministic_rebuild mismatch")
    if report.get("all_raw_rebuild_byte_identical") != (raw_count == len(files)):
        errors.append("assets: all_raw_rebuild_byte_identical mismatch")
    by_key = {}
    for row in files:
        key = (row.get("asset_id"), row.get("lod"))
        by_key[key] = row
        path = manifest_path.parent / str(row.get("file"))
        if not path.is_file() or sha256(path) != row.get("sha256") or path.stat().st_size != row.get("bytes"):
            errors.append(f"assets manifest: file hash/size mismatch {row.get('file')}")
        report_path = root / str(row.get("validator_report", ""))
        if not report_path.is_file():
            errors.append(f"assets manifest: missing validator report {row.get('file')}")
        else:
            v = json.loads(report_path.read_text(encoding="utf-8"))
            if v.get("ok") is not True or (v.get("issues") or {}).get("numErrors") != 0 or v.get("inputBytes") != row.get("bytes"):
                errors.append(f"assets manifest: validator report invalid {row.get('file')}")
    for asset_id in {k[0] for k in by_key if k[0]}:
        l0, l1 = by_key.get((asset_id, 0)), by_key.get((asset_id, 1))
        if not l0 or not l1 or not int(l1.get("triangles", 0)) < int(l0.get("triangles", 0)):
            errors.append(f"assets manifest: LOD decrease invalid {asset_id}")
    for neg in report.get("validator_negative") or []:
        if neg.get("rejected") is not True or neg.get("exit") == 0:
            errors.append(f"assets: malformed GLB not rejected {neg.get('file')}")
        rp = root / str(neg.get("report", ""))
        raw_neg = root / "evidence/assets-3d/raw/negative" / str(neg.get("file", ""))
        if not rp.is_file() or not raw_neg.is_file():
            errors.append(f"assets: negative report/GLB missing {neg.get('file')}")
        else:
            v = json.loads(rp.read_text(encoding="utf-8"))
            if v.get("ok") is not False and int((v.get("issues") or {}).get("numErrors", 0)) <= 0:
                errors.append(f"assets: malformed report not rejected {neg.get('file')}")
    contact = root / str(report.get("contact_sheet", ""))
    if not contact.is_file() or sha256(contact) != report.get("contact_sheet_sha256") or report.get("pillow_malformed_rejected") is not True:
        errors.append("assets: contact sheet or Pillow negative proof missing")


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows


def check_windforge(root: Path, errors: list[str]) -> None:
    report = load(root, "evidence/windforge/report.json", errors)
    receipt = load(root, "evidence/windforge/journey-receipt.json", errors)
    save = load(root, "evidence/windforge/save-stage2.json", errors)
    if not all(isinstance(x, dict) for x in [report, receipt, save]):
        return
    if report.get("ok") is not True or report.get("status") != "WINDFORGE_HEADLESS_ENGINE_INPUT_JOURNEY_VERIFIED_TEST_ENV_ONLY":
        errors.append("windforge: journey not verified")
    if report.get("visible_window_used") is not False or report.get("physical_input_used") is not False or report.get("headless") is not True:
        errors.append("windforge: background-only policy not recorded")
    if report.get("formal_qualification") is not False or report.get("host_authenticity_verified") is not False:
        errors.append("windforge: overclaims formal/host status")
    final = (report.get("journey") or {}).get("final_state") or {}
    expected_pairs = [
        ("phase", 5, "END"),
        ("stage", 2, 2),
        ("kills", 5, 5),
        ("journey_complete", True, True),
        ("boss_defeated", True, True),
    ]
    for key, expected, receipt_expected in expected_pairs:
        if final.get(key) != expected:
            errors.append(f"windforge: final_state.{key} invalid")
        if receipt.get(key) != receipt_expected:
            errors.append(f"windforge: receipt.{key} invalid")
    if final.get("upgrades") != receipt.get("upgrades") or len(receipt.get("upgrades") or []) != 3:
        errors.append("windforge: upgrades mismatch")
    if len(receipt.get("journey_events") or []) < 10 or "journey_end" not in (receipt.get("journey_events") or []):
        errors.append("windforge: receipt events incomplete")
    if save.get("schema_version") != 1 or save.get("stage") != 2 or len(save.get("upgrades") or []) != 2 or save.get("boss_spawned") is not True:
        errors.append("windforge: save-stage2.json invalid")
    save_load = report.get("save_load") or {}
    if save_load.get("f9_restore_ok") is not True or save_load.get("corrupt_save_rejected") is not True:
        errors.append("windforge: save/load or corrupt-save check failed")
    if (report.get("death_retry") or {}).get("ok") is not True:
        errors.append("windforge: death/retry check failed")
    shot = report.get("headless_screenshot_negative") or {}
    if shot.get("ok") is not False or "headless" not in str(shot.get("error", "")).lower():
        errors.append("windforge: headless screenshot did not fail closed")
    raws = report.get("raw") or {}
    for key in ("journey_bridge_log", "load_bridge_log", "corrupt_bridge_log", "death_retry_bridge_log"):
        rel = raws.get(key)
        if not isinstance(rel, str) or not (root / rel).is_file():
            errors.append(f"windforge: missing raw bridge log {key}")
    if not errors:
        def keys_in(rel: str) -> set[str]:
            keys: set[str] = set()
            for row in read_jsonl(root / rel):
                req = row.get("request") or {}
                if req.get("cmd") == "game.input":
                    for event in (req.get("args") or {}).get("events") or []:
                        if "key" in event:
                            keys.add(str(event["key"]))
            return keys
        if not {"ENTER", "SPACE", "1"} <= keys_in(raws["journey_bridge_log"]):
            errors.append("windforge: journey bridge log missing real input keys")
        if "F9" not in keys_in(raws["load_bridge_log"]) or "F9" not in keys_in(raws["corrupt_bridge_log"]):
            errors.append("windforge: save/load bridge logs missing F9")
        if "R" not in keys_in(raws["death_retry_bridge_log"]):
            errors.append("windforge: death/retry bridge log missing R")


def check_delivery(root: Path, errors: list[str], require_local_artifacts: bool) -> None:
    report = load(root, "evidence/delivery-fullstack/report.json", errors)
    install = load(root, "evidence/delivery-fullstack/install-receipt.json", errors)
    inventory = load(root, "evidence/delivery-fullstack/local-private-inventory.json", errors)
    if not all(isinstance(x, dict) for x in [report, install, inventory]):
        return
    if report.get("ok") is not True or report.get("status") != "PRIVATE_WINDOWS_DELIVERY_VERIFIED_TEST_ENV_ONLY":
        errors.append("delivery: report not verified")
    if report.get("formal_provenance") is not False or report.get("store_release_authorized") is not False or report.get("visible_window_used") is not False:
        errors.append("delivery: overclaims or foreground use recorded")
    builds = report.get("builds") or {}
    lkg = builds.get("lkg") or {}
    cand = builds.get("candidate") or {}
    repro = builds.get("candidate_repro") or {}
    if not all(isinstance(x, dict) and x.get("files") for x in [lkg, cand, repro]):
        errors.append("delivery: lkg/candidate/candidate_repro builds missing")
        return
    reprod = report.get("reproducibility") or {}
    if not reprod.get("exe_byte_identical") or not reprod.get("pck_byte_identical") or not reprod.get("full_build_files_identical"):
        errors.append("delivery: reproducible export not proven")
    if cand.get("files") != repro.get("files"):
        errors.append("delivery: candidate and candidate_repro hashes differ")
    if not is_sha(reprod.get("sealed_import_cache_digest")):
        errors.append("delivery: sealed import cache digest missing")
    lkg_files = lkg.get("files") or {}
    cand_files = cand.get("files") or {}

    def fh(files: dict[str, Any], name: str) -> Any:
        return (files.get(name) or {}).get("sha256")

    if fh(lkg_files, "WindforgeExpedition.pck") == fh(cand_files, "WindforgeExpedition.pck"):
        errors.append("delivery: LKG and candidate PCK must be distinct versions")
    if install.get("ok") is not True or install.get("status") != "PRIVATE_INSTALL_AND_LKG_ROLLBACK_VERIFIED_TEST_ENV_ONLY":
        errors.append("delivery: private install/LKG receipt invalid")
    if install.get("candidate_pck_sha256") != fh(cand_files, "WindforgeExpedition.pck"):
        errors.append("delivery: install candidate PCK hash mismatch")
    if install.get("candidate_exe_sha256") != fh(cand_files, "WindforgeExpedition.exe"):
        errors.append("delivery: install candidate EXE hash mismatch")
    if install.get("lkg_pck_sha256") != fh(lkg_files, "WindforgeExpedition.pck") or install.get("rollback_pck_sha256") != fh(lkg_files, "WindforgeExpedition.pck"):
        errors.append("delivery: install LKG/rollback PCK hash mismatch")
    if install.get("rollback_exe_sha256") != fh(lkg_files, "WindforgeExpedition.exe"):
        errors.append("delivery: rollback EXE hash mismatch")
    if install.get("distinct_version_rollback") is not True or install.get("installed_versions") != {
        "lkg": "lkg-baseline", "candidate": "candidate-r1", "rollback_lkg": "lkg-baseline"
    }:
        errors.append("delivery: distinct-version rollback metadata invalid")
    if install.get("launch_exit_codes") != {"lkg": 0, "candidate": 0, "rollback_lkg": 0}:
        errors.append("delivery: install launch exit codes invalid")
    for key, expected_version in [("lkg", "lkg-baseline"), ("candidate", "candidate-r1"), ("rollback_lkg", "lkg-baseline")]:
        ref = (install.get("launch_stdout_refs") or {}).get(key)
        path = root / str(ref)
        if not path.is_file() or f"version={expected_version}" not in path.read_text(encoding="utf-8", errors="replace"):
            errors.append(f"delivery: install launch stdout missing {key} version evidence")
    launch = report.get("exported_headless_launch") or {}
    launch_raw = root / str(launch.get("raw_stdout", ""))
    if launch.get("exit") != 0 or launch.get("stdout_contains_ready") is not True or not launch_raw.is_file():
        errors.append("delivery: exported headless launch evidence invalid")
    elif "WINDFORGE_READY" not in launch_raw.read_text(encoding="utf-8", errors="replace"):
        errors.append("delivery: exported headless launch stdout lacks ready marker")
    if inventory.get("formal_sbom") is not False or inventory.get("claim_scope") != "LOCAL_PRIVATE_INVENTORY_NOT_FORMAL_SBOM_NOT_ATTESTATION":
        errors.append("delivery: local inventory overclaims formal SBOM")
    if report.get("tg_install_03_status") != "BLOCKED_SHARED_AVAILABILITY":
        errors.append("delivery: TG-INSTALL-03 blocked status not preserved")
    project_files = inventory.get("project_files") or []
    actual_files = []
    project_root = root / "games/windforge-expedition"
    if not project_root.is_dir():
        errors.append("delivery: project directory missing for inventory check")
    else:
        for path in sorted(project_root.rglob("*")):
            rel_parts = path.relative_to(project_root).parts
            if path.is_file() and ".godot" not in rel_parts and ".tmp" not in rel_parts:
                actual_files.append({"path": path.relative_to(root).as_posix(), "bytes": path.stat().st_size, "sha256": sha256(path)})
        if project_files != actual_files:
            errors.append("delivery: local inventory does not match actual project files")
        expected_tree = hashlib.sha256(json.dumps(actual_files, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
        if inventory.get("project_tree_digest") != expected_tree:
            errors.append("delivery: local inventory tree digest mismatch")
    if require_local_artifacts:
        for name in ("lkg", "candidate", "candidate_repro"):
            row = builds.get(name) or {}
            listed = row.get("files") or {}
            base = root / str(row.get("dir", ""))
            if not base.is_dir():
                errors.append(f"delivery: local artifact directory missing {name}")
                continue
            actual = {p.name: {"bytes": p.stat().st_size, "sha256": sha256(p)} for p in sorted(base.iterdir()) if p.is_file()}
            if actual != listed:
                errors.append(f"delivery: local artifact hashes differ from report {name}")


def validate(root: str | Path = ROOT, *, require_local_artifacts: bool = True) -> dict[str, Any]:
    base = Path(root).resolve()
    errors: list[str] = []
    holds = check_plan(base, errors)
    check_toolchain(base, errors)
    check_assets(base, errors)
    check_windforge(base, errors)
    check_delivery(base, errors, require_local_artifacts)
    return {
        "schema_version": 1,
        "kind": "CNPGP_FULLSTACK_VERIFICATION",
        "status": FULLSTACK_STATUS if not errors else "FAIL_CLOSED",
        "ok": not errors,
        "completion": False,
        "completion_reason": "Explicit holds remain (PDQS/HG/AD-VQA, supply gate, natural/holdout, protected CI); this verifier proves local slices only.",
        "pending_or_hold_nodes": holds,
        "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
        "formal_qualification": False,
        "host_authenticity_verified": False,
        "background_only": True,
        "visible_window_used": False,
        "physical_input_used": False,
        "local_artifacts_required": require_local_artifacts,
        "errors": errors,
        "checks": {
            "plan_status_and_dag": True,
            "toolchain_raw_and_lock_bindings": True,
            "assets_validator_and_manifest_bindings": True,
            "windforge_bridge_logs_and_receipts": True,
            "delivery_artifacts_install_and_inventory": True,
        },
        "limitations": [
            "Local engineering evidence only; not host attestation, PA-ASES J5, formal qualification, human review or Store release.",
            "PDQS/HG/AD-VQA independent visual review remains HOLD under background-only policy and missing independent reviewer.",
            "TG-INSTALL-03 shared supply-chain CLI availability is BLOCKED; local inventory is not a formal SBOM/provenance attestation.",
            "Natural game incident, unseen-game holdout and protected CI remain HOLD/NOT_OBSERVED.",
            "LKG rollback was tested with distinct build versions lkg-baseline and candidate-r1; Godot clean empty-cache PCK remains non-reproducible outside sealed import cache.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=str(ROOT))
    parser.add_argument("--out")
    parser.add_argument("--allow-missing-local-artifacts", action="store_true")
    args = parser.parse_args()
    result = validate(args.root, require_local_artifacts=not args.allow_missing_local_artifacts)
    text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
