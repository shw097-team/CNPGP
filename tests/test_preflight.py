from __future__ import annotations

import json
from pathlib import Path

import pytest

from cnpgp.canon import CnpgpError
from cnpgp.preflight import formal_preflight, local_candidate_preflight

from conftest import REPO_ROOT


def test_local_candidate_preflight_is_explicit_and_not_formal():
    res = local_candidate_preflight(
        REPO_ROOT,
        "profiles/games/spectrum-harbor.json",
        "stack/toolchain.lock.json",
    )
    assert res["ok"] is True
    assert res["status"] == "LOCAL_CANDIDATE_ONLY"
    assert res["scope"] == "TEST_ENV_ONLY"
    assert res["formalAdmission"] is False
    assert res["hostAuthenticityVerified"] is False
    assert "AES_HOST_ATTESTATION_NOT_PROVIDED" in res["blockersRemain"]


def test_formal_preflight_fails_closed_on_local_lock():
    with pytest.raises(CnpgpError) as exc:
        formal_preflight(
            REPO_ROOT,
            "profiles/games/spectrum-harbor.json",
            "stack/toolchain.lock.json",
        )
    assert exc.value.code == "FORMAL_LOCK_NOT_ADMITTED"


def test_formal_preflight_still_blocks_even_with_self_declared_admitted_lock(tmp_path: Path):
    lock = json.loads((REPO_ROOT / "stack/toolchain.lock.json").read_text(encoding="utf-8"))
    lock["status"] = "ADMITTED"
    lock["formalAdmission"] = True
    p = tmp_path / "lock.json"
    p.write_text(json.dumps(lock), encoding="utf-8")
    res = formal_preflight(REPO_ROOT, "profiles/games/spectrum-harbor.json", p)
    assert res["ok"] is False
    assert res["status"] == "BLOCKED_FORMAL_ADMISSION"
    assert "PA_ASES_J5_PENDING" in res["blockers"]


def test_profile_missing_limits_or_public_release_rejected(tmp_path: Path):
    profile = json.loads((REPO_ROOT / "profiles/games/spectrum-harbor.json").read_text(encoding="utf-8"))
    profile["limits"]["costBudget"] = None
    p = tmp_path / "profile.json"
    p.write_text(json.dumps(profile), encoding="utf-8")
    with pytest.raises(CnpgpError) as exc:
        local_candidate_preflight(REPO_ROOT, p, "stack/toolchain.lock.json")
    assert exc.value.code == "PROFILE_LIMIT_MISSING"
    profile["limits"]["costBudget"] = 1
    profile["publicRelease"] = True
    p.write_text(json.dumps(profile), encoding="utf-8")
    with pytest.raises(CnpgpError) as exc:
        local_candidate_preflight(REPO_ROOT, p, "stack/toolchain.lock.json")
    assert exc.value.code == "PROFILE_RELEASE_INVALID"


def test_preflight_rejects_zero_digest_and_directory_schema_digest(tmp_path: Path):
    lock = json.loads((REPO_ROOT / "stack/toolchain.lock.json").read_text(encoding="utf-8"))
    lock["providers"][0]["digest"] = "0" * 64
    p = tmp_path / "zero-lock.json"
    p.write_text(json.dumps(lock), encoding="utf-8")
    with pytest.raises(CnpgpError) as exc:
        local_candidate_preflight(
            REPO_ROOT,
            "profiles/games/spectrum-harbor.json",
            p,
        )
    assert exc.value.code == "LOCK_DIGEST_INVALID"

    lock2 = json.loads((REPO_ROOT / "stack/toolchain.lock.json").read_text(encoding="utf-8"))
    lock2["providers"][0]["schemaDigest"] = "contracts/domain"
    p2 = tmp_path / "dir-schema-lock.json"
    p2.write_text(json.dumps(lock2), encoding="utf-8")
    with pytest.raises(CnpgpError) as exc2:
        local_candidate_preflight(
            REPO_ROOT,
            "profiles/games/spectrum-harbor.json",
            p2,
        )
    assert exc2.value.code == "LOCK_SCHEMA_DIGEST_INVALID"


def test_preflight_rejects_missing_controller_ref(tmp_path: Path):
    profile = json.loads((REPO_ROOT / "profiles/games/spectrum-harbor.json").read_text(encoding="utf-8"))
    profile["controllerRef"] = "contracts/cac/not-there.json"
    p = tmp_path / "no-controller.json"
    p.write_text(json.dumps(profile), encoding="utf-8")
    with pytest.raises(CnpgpError) as exc:
        local_candidate_preflight(REPO_ROOT, p, "stack/toolchain.lock.json")
    assert exc.value.code == "PROFILE_CONTROLLER_MISSING"


def test_version_exposes_r5_ambp_status_without_changing_release_version():
    from cnpgp.cli import _parser, run

    args = _parser().parse_args(["version"])
    result = run(args)
    assert result["version"] == "0.2.0"
    assert result["releaseStatus"] == "MAIN_PRIMARY_RELEASED_V0_2_0"
    assert result["ambpRevision"] == "2026.12.22-r7"
    assert result["ambpStatus"] == "MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION"
    assert result["formalQualification"] is False

