from __future__ import annotations

import shutil
import uuid
from pathlib import Path

import pytest

from cnpgp.canon import CnpgpError
from cnpgp.evolution import admit_candidate, stage_bundle, verify_bundle, verify_admission

from conftest import REPO_ROOT


@pytest.fixture
def short_bundle_root():
    root = REPO_ROOT / ".tmp" / f"neg-{uuid.uuid4().hex[:10]}"
    root.mkdir(parents=True, exist_ok=False)
    try:
        yield root
    finally:
        shutil.rmtree(root, ignore_errors=True)


def test_whole_bundle_tamper_is_rejected_before_activation(short_bundle_root):
    root = short_bundle_root
    manifest = stage_bundle(root, "candidate-a", {"core.py": "GOOD = True\n", "sub/part.txt": "ok\n"})
    digest = manifest["bundle_digest"]
    verify_bundle(root, digest)
    (root / "bundles" / digest / "core.py").write_text("GOOD = False\n", encoding="utf-8")
    with pytest.raises(CnpgpError) as exc:
        verify_bundle(root, digest)
    assert exc.value.code == "BUNDLE_TAMPER"


def test_unlisted_bundle_file_is_rejected(short_bundle_root):
    root = short_bundle_root
    manifest = stage_bundle(root, "candidate-a", {"core.py": "GOOD = True\n"})
    digest = manifest["bundle_digest"]
    (root / "bundles" / digest / "smuggled.py").write_text("EXTRA = 1\n", encoding="utf-8")
    with pytest.raises(CnpgpError) as exc:
        verify_bundle(root, digest)
    assert exc.value.code == "BUNDLE_UNLISTED_FILE"


def test_regression_failure_in_exact_set_blocks_admission(evolution_setup):
    s = evolution_setup
    candidate = s["candidate"]
    testset = [
        {"id": tid, "status": "FAIL" if tid == "REG-GOOD" else "PASS", "raw_ref": f"cases/{tid}.raw"}
        for tid in candidate["required_test_ids"]
    ]
    payload = {
        "candidate_path": str(s["candidate_path"]),
        "checkpoint_path": str(s["checkpoint_path"]),
        "testset": testset,
        "oracle_digest": s["oracle"],
        "verifier_ref": "independent-verifier/lane-1",
        "signer_ref": "owner-scope-approver",
        "mode": "MISSION_LOCAL",
        "allowed_goals": [s["goal_key"]],
        "allowed_paths": ["games/neon-tactics"],
        "allowed_capabilities": ["game.playtest"],
        "expires_at": "2099-01-01T00:00:00Z",
        "now": "2026-12-21T00:00:00Z",
        "rollback_verified": True,
        "holdout_refs": [],
        "reasons": ["regression failure must block admission"],
    }
    with pytest.raises(CnpgpError) as exc:
        admit_candidate(payload, s["root"])
    assert exc.value.code == "ADMISSION_TEST_NOT_PASS"


def test_admission_denies_foreign_goal_even_with_valid_admission(evolution_setup):
    s = evolution_setup
    with pytest.raises(CnpgpError) as exc:
        verify_admission(
            s["admission_path"],
            goal_key="f" * 64,
            path="games/neon-tactics/index.html",
            capability="game.playtest",
            candidate_digest=s["candidate"]["candidate_digest"],
            oracle_digest=s["oracle"],
            now="2026-12-21T01:00:00Z",
        )
    assert exc.value.code == "ADMISSION_GOAL_OUT_OF_SCOPE"
