from __future__ import annotations

import importlib.util
import json
import shutil
import uuid
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("verify_fullstack_test_target", REPO_ROOT / "scripts" / "verify_fullstack.py")
verifier = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(verifier)


def clone_minimal_repo() -> Path:
    target = REPO_ROOT / ".tmp" / f"fs-{uuid.uuid4().hex[:10]}" / "repo"
    target.mkdir(parents=True, exist_ok=False)
    dirs = [
        "evidence/loops/2026-12-21-fullstack",
        "evidence/toolchain-install",
        "evidence/assets-3d",
        "evidence/windforge",
        "evidence/delivery-fullstack",
        "evidence/supply-chain",
        "evidence/dogfood",
        "evidence/holdout",
        "evidence/fullstack-regression",
        "verification/holdout",
        "games/windforge-expedition",
        "generators/recipes",
        "profiles",
        "stack",
        "contracts/domain",
        "src/cnpgp",
    ]
    for rel in dirs:
        shutil.copytree(
            REPO_ROOT / rel,
            target / rel,
            ignore=shutil.ignore_patterns(".godot", "__pycache__", "*.pyc"),
        )
    (target / "scripts").mkdir(parents=True, exist_ok=True)
    shutil.copy2(REPO_ROOT / "scripts/toolchain_smoke.py", target / "scripts/toolchain_smoke.py")
    return target


def cleanup(root: Path) -> None:
    shutil.rmtree(root.parent, ignore_errors=True)


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def dump(path: Path, obj) -> None:
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def test_repository_fullstack_verification_passes():
    result = verifier.validate(REPO_ROOT, require_local_artifacts=True)
    assert result["ok"] is True, result["errors"]
    assert result["status"] == "FULLSTACK_LOCAL_VERIFIED_COMPLETE"
    assert result["completion"] is True
    assert result["pending_or_hold_nodes"] == []
    assert result["background_only"] is True
    assert result["visible_window_used"] is False
    assert result["physical_input_used"] is False


def test_clone_without_local_artifacts_fails_when_artifacts_required():
    root = clone_minimal_repo()
    try:
        result = verifier.validate(root, require_local_artifacts=True)
        assert result["ok"] is False
        assert any("local artifact directory missing" in e for e in result["errors"])
        # Same clone is valid structurally when artifact storage is explicitly omitted.
        result_no_artifacts = verifier.validate(root, require_local_artifacts=False)
        assert result_no_artifacts["ok"] is True, result_no_artifacts["errors"]
    finally:
        cleanup(root)


def test_toolchain_failed_gate_formal_overclaim_missing_hash_or_raw_log_is_rejected():
    root = clone_minimal_repo()
    try:
        path = root / "evidence/toolchain-install/result.json"
        obj = load(path)
        obj["gates"]["TG-INSTALL-01"]["status"] = "FAIL_CLOSED"
        obj["formal_qualification"] = True
        obj["download_hashes"].pop("godot-win64.zip")
        dump(path, obj)
        raw = root / "evidence/toolchain-install/raw/godot-version/stdout.txt"
        raw.unlink()
        result = verifier.validate(root, require_local_artifacts=False)
        assert result["ok"] is False
        assert any("TG-INSTALL-01" in e for e in result["errors"])
        assert any("overclaims formal" in e for e in result["errors"])
        assert any("pinned download hash mismatch" in e for e in result["errors"])
        assert any("missing raw stdout" in e for e in result["errors"])
    finally:
        cleanup(root)


def test_profile_lock_digest_and_asset_raw_validator_tamper_is_rejected():
    root = clone_minimal_repo()
    try:
        profile = root / "profiles/production/godot-hybrid-3d-active.json"
        obj = load(profile)
        obj["lock_digest"] = "1" * 64
        dump(profile, obj)
        report_path = root / "evidence/assets-3d/raw/validator/windforge_scout.lod0.glb.json"
        v = load(report_path)
        v["issues"]["numErrors"] = 2
        dump(report_path, v)
        result = verifier.validate(root, require_local_artifacts=False)
        assert result["ok"] is False
        assert any("lock_digest does not match" in e for e in result["errors"])
        assert any("validator report invalid" in e for e in result["errors"])
    finally:
        cleanup(root)


def test_asset_manifest_hash_and_digest_tamper_is_rejected():
    root = clone_minimal_repo()
    try:
        path = root / "games/windforge-expedition/assets/models/manifest.json"
        obj = load(path)
        obj["files"][0]["sha256"] = "2" * 64
        dump(path, obj)
        report_path = root / "evidence/assets-3d/report.json"
        r = load(report_path)
        r["rows"][0]["sha256"] = "2" * 64
        dump(report_path, r)
        result = verifier.validate(root, require_local_artifacts=False)
        assert result["ok"] is False
        assert any("manifest_digest mismatch" in e for e in result["errors"])
        assert any("file hash/size mismatch" in e for e in result["errors"])
    finally:
        cleanup(root)


def test_windforge_receipt_save_and_bridge_log_tamper_is_rejected():
    root = clone_minimal_repo()
    try:
        report_path = root / "evidence/windforge/report.json"
        report = load(report_path)
        report["visible_window_used"] = True
        report["journey"]["final_state"]["journey_complete"] = False
        dump(report_path, report)
        receipt_path = root / "evidence/windforge/journey-receipt.json"
        receipt = load(receipt_path)
        receipt["kills"] = 0
        receipt["stage"] = 99
        dump(receipt_path, receipt)
        save_path = root / "evidence/windforge/save-stage2.json"
        dump(save_path, {})
        (root / "evidence/windforge/raw/load-bridge.jsonl").unlink()
        result = verifier.validate(root, require_local_artifacts=False)
        assert result["ok"] is False
        assert any("background-only policy" in e for e in result["errors"])
        assert any("final_state.journey_complete" in e for e in result["errors"])
        assert any("receipt.kills" in e for e in result["errors"])
        assert any("save-stage2.json invalid" in e for e in result["errors"])
        assert any("missing raw bridge log" in e for e in result["errors"])
    finally:
        cleanup(root)


def test_delivery_rollback_inventory_and_reproducibility_tamper_is_rejected():
    root = clone_minimal_repo()
    try:
        report_path = root / "evidence/delivery-fullstack/report.json"
        obj = load(report_path)
        obj["reproducibility"]["pck_byte_identical"] = False
        obj["store_release_authorized"] = True
        dump(report_path, obj)
        install_path = root / "evidence/delivery-fullstack/install-receipt.json"
        install = load(install_path)
        install["candidate_pck_sha256"] = "0" * 64
        install["launch_exit_codes"]["candidate"] = 99
        dump(install_path, install)
        inv_path = root / "evidence/delivery-fullstack/local-private-inventory.json"
        inv = load(inv_path)
        inv["project_files"] = []
        dump(inv_path, inv)
        result = verifier.validate(root, require_local_artifacts=False)
        assert result["ok"] is False
        assert any("reproducible export" in e for e in result["errors"])
        assert any("overclaims" in e for e in result["errors"])
        assert any("candidate PCK hash mismatch" in e for e in result["errors"])
        assert any("launch exit codes invalid" in e for e in result["errors"])
        assert any("local inventory does not match" in e for e in result["errors"])
    finally:
        cleanup(root)


def test_plan_cycle_and_missing_status_is_rejected():
    root = clone_minimal_repo()
    try:
        path = root / "evidence/loops/2026-12-21-fullstack/plan.json"
        obj = load(path)
        obj["nodes"][0]["depends_on"] = ["L10"]
        obj["nodes"][1].pop("status", None)
        dump(path, obj)
        result = verifier.validate(root, require_local_artifacts=False)
        assert result["ok"] is False
        assert any("cycle" in e for e in result["errors"])
        assert any("missing status" in e for e in result["errors"])
    finally:
        cleanup(root)
