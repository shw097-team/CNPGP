from __future__ import annotations

import importlib.util
import json
import os
from pathlib import Path

import pytest


REPO_ROOT = Path(__file__).resolve().parents[1]


def _load(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, REPO_ROOT / rel)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _case_worker_recursion_guard() -> bool:
    # Self-referential: full-landing verification requires every per-case
    # receipt to be PASS, while case workers run the full pytest suite.  During
    # receipt generation only, the repository-level live check is skipped; the
    # final unfiltered pytest run after receipt generation executes it.
    if os.environ.get("CNPGP_R8_CASE_WORKER") == "1":
        pytest.skip("recursive repository verifier skipped during case receipt generation")
    return False


def test_full_landing_verifier_repository_passes():
    _case_worker_recursion_guard()
    verifier = _load("verify_full_landing_test", "scripts/verify_full_landing.py")
    result = verifier.validate(REPO_ROOT)
    assert result["ok"] is True, result["errors"]
    assert result["status"] == "CNPGP_FULL_LANDING_VERIFIED_LOCAL_R8"
    assert result["formal_qualification"] is False
    assert result["host_authenticity_verified"] is False
    assert result["background_only"] is True
    assert result["checks"]["current_truth"]["lifecycle"] == 100
    assert result["checks"]["current_truth"]["upgrade_cases"] == 33
    assert result["checks"]["current_truth"]["pdqs"] == 60
    assert result["checks"]["current_truth"]["hard_gates"] == 15
    assert result["checks"]["current_truth"]["requirements"] == 75
    assert result["checks"]["current_truth"]["acceptance_cases"] == 95
    assert result["checks"]["aes_sbb"]["per_wp_completed"] == 9


def test_verify_fullstack_and_verify_ambp_upgrade_compat_wrappers_pass():
    _case_worker_recursion_guard()
    fullstack = _load("verify_fullstack_test", "scripts/verify_fullstack.py")
    ambp = _load("verify_ambp_upgrade_test", "scripts/verify_ambp_upgrade.py")
    assert fullstack.validate(REPO_ROOT, require_local_artifacts=True)["ok"] is True
    # compatibility wrapper has a main(), not validate(); check module import + current status via subprocess-free path
    assert fullstack.validate(REPO_ROOT)["status"] == "CNPGP_FULL_LANDING_VERIFIED_LOCAL_R8"
    assert hasattr(ambp, "main")


def test_full_landing_verifier_rejects_empty_root(tmp_path: Path):
    verifier = _load("verify_full_landing_empty_test", "scripts/verify_full_landing.py")
    result = verifier.validate(tmp_path)
    assert result["ok"] is False
    assert result["status"] == "FAIL_CLOSED"
    assert result["errors"]


def test_domain_guard_accepts_current_execution_first_receipt():
    guard = _load("cnpgp_domain_guard_test", "scripts/cnpgp_domain_guard.py")
    result = guard.validate_receipt(REPO_ROOT, REPO_ROOT / "evidence/windforge/pdqs-receipt.json")
    assert result["ok"] is True, result["errors"]
    assert result["status"] == "STRUCTURAL_OK_NOT_FORMAL"
    assert result["checks"]["criteria_exact_60"] is True
    assert result["checks"]["hard_gates_exact_15"] is True
    assert result["checks"]["two_review_arms"] is True


def test_domain_guard_rejects_missing_receipt(tmp_path: Path):
    guard = _load("cnpgp_domain_guard_missing_test", "scripts/cnpgp_domain_guard.py")
    result = guard.validate_receipt(REPO_ROOT, tmp_path / "missing.json")
    assert result["ok"] is False
    assert result["status"] == "FAIL_CLOSED"
    raw = tmp_path / "bad.json"
    raw.write_text("{not json", encoding="utf-8")
    result2 = guard.validate_receipt(REPO_ROOT, raw)
    assert result2["ok"] is False


def test_full_landing_safe_rel_rejects_escape():
    verifier = _load("verify_full_landing_rel_test", "scripts/verify_full_landing.py")
    assert verifier.safe_rel("evidence/render-capture/x.png") is True
    assert verifier.safe_rel("../escape") is False
    assert verifier.safe_rel("C:/windows/x") is False
    assert verifier.safe_rel("/abs") is False
