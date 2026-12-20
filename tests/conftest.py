from __future__ import annotations

import json
import shutil
import uuid
from pathlib import Path
from typing import Any

import pytest

from cnpgp.canon import atomic_write_json, object_digest, sha256_file
from cnpgp.checkpoint import seal_checkpoint
from cnpgp.evolution import admit_candidate, create_candidate, initialize_pointer, stage_bundle

REPO_ROOT = Path(__file__).resolve().parents[1]


def make_checkpoint_state(
    *,
    goal_key: str = "a" * 64,
    old_bundle: str = "b" * 64,
    oracle_digest: str = "c" * 64,
    rounds_used: int = 0,
    strategies_used: dict[str, int] | None = None,
    unknown_count: int = 0,
) -> dict[str, Any]:
    return {
        "goal_key": goal_key,
        "game_goal_id": "spectrum-harbor/goal-001",
        "plan_ref": "plans/plan-001.json",
        "plan_revision": 3,
        "game": {
            "head": "1" * 40,
            "tree": "2" * 40,
            "save_state": {"schema": 1, "level": 3, "score": 240, "moves": 7},
            "dirty_manifest": [
                {"path": "src/game.js", "sha256": "3" * 64, "bytes": 123}
            ],
        },
        "old_bundle": old_bundle,
        "provider_lock_digest": "4" * 64,
        "generator": {"seeds": [101, 202], "cache_digest": "5" * 64},
        "oracle_digest": oracle_digest,
        "testset_digest": "6" * 64,
        "tasks": {"completed": ["T01", "T02"], "pending": ["T03", "T04"]},
        "aes_refs": {
            "goal_id": "goal-cnpgp-001",
            "plan_revision": 3,
            "grant_ref": "grant-old-001",
            "lease_ref": "lease-001",
            "effect_refs": ["effect-001"],
        },
        "rounds_used": rounds_used,
        "strategies_used": strategies_used or {"sig-root": 1},
        "budget": {"remaining_wall_seconds": 1800, "remaining_cost": 8},
        "unknown_count": unknown_count,
        "evidence_manifest_digest": "7" * 64,
        "migration_policy": "CNPGP-SCHEMA-v1",
    }


@pytest.fixture
def evolution_setup():
    # Keep the test root short on Windows; bundle directories use full 64-hex digests.
    root = REPO_ROOT / ".tmp" / f"evo-{uuid.uuid4().hex[:10]}"
    root.mkdir(parents=True, exist_ok=False)
    goal_key = "a" * 64
    oracle = "c" * 64
    old_bundle = stage_bundle(root, "engine-old", {"core.py": "VERSION = 'old'\n"})
    initialize_pointer(root, old_bundle["bundle_digest"], plan_revision=3)
    new_bundle = stage_bundle(root, "engine-new", {"core.py": "VERSION = 'new'\n"})
    checkpoint = seal_checkpoint(
        make_checkpoint_state(
            goal_key=goal_key,
            old_bundle=old_bundle["bundle_digest"],
            oracle_digest=oracle,
        ),
        root,
    )
    checkpoint_path = root / "checkpoints" / checkpoint["checkpoint_id"] / "checkpoint.json"
    for rel in (
        "changes/fix.patch",
        "changes/rollback.txt",
        "cases/old-fail.log",
        "cases/new-pass.log",
        "cases/reg-good.log",
        "cases/compat.log",
    ):
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"fixture {rel}\n", encoding="utf-8")
    candidate = create_candidate(
        {
            "parent_digest": old_bundle["bundle_digest"],
            "producer_ref": "engine-maker",
            "patch_ref": "changes/fix.patch",
            "changed_paths": ["src/cnpgp/fix.py"],
            "new_bundle_digest": new_bundle["bundle_digest"],
            "change_authority": "owner-scope-approver/change-001",
            "oracle_digest": oracle,
            "old_fail_ref": "cases/old-fail.log",
            "new_pass_ref": "cases/new-pass.log",
            "regression_refs": ["cases/reg-good.log"],
            "compatibility_refs": ["cases/compat.log"],
            "holdout_refs": [],
            "required_test_ids": ["OLD-FAIL", "NEW-PASS", "REG-GOOD", "COMPAT"],
            "rollback_ref": "changes/rollback.txt",
        },
        root,
    )
    candidate_path = root / "candidates" / f"{candidate['candidate_digest']}.json"
    testset = []
    for tid in candidate["required_test_ids"]:
        raw = root / "cases" / f"{tid}.raw"
        raw.write_text(f"{tid}: PASS\n", encoding="utf-8")
        testset.append({"id": tid, "status": "PASS", "raw_ref": f"cases/{tid}.raw"})
    admission = admit_candidate(
        {
            "candidate_path": str(candidate_path),
            "checkpoint_path": str(checkpoint_path),
            "testset": testset,
            "oracle_digest": oracle,
            "verifier_ref": "independent-verifier/lane-1",
            "signer_ref": "owner-scope-approver",
            "mode": "MISSION_LOCAL",
            "allowed_goals": [goal_key],
            "allowed_paths": ["games/spectrum-harbor", "src/games"],
            "allowed_capabilities": ["assets.build", "game.playtest"],
            "expires_at": "2099-01-01T00:00:00Z",
            "now": "2026-12-21T00:00:00Z",
            "rollback_verified": True,
            "holdout_refs": [],
            "reasons": ["fixture admission for local contract test"],
        },
        root,
    )
    admission_path = root / "admissions" / f"{admission['admission_id']}.json"
    try:
        yield {
            "root": root,
            "goal_key": goal_key,
            "oracle": oracle,
            "old_bundle": old_bundle["bundle_digest"],
            "new_bundle": new_bundle["bundle_digest"],
            "checkpoint": checkpoint,
            "checkpoint_path": checkpoint_path,
            "candidate": candidate,
            "candidate_path": candidate_path,
            "admission": admission,
            "admission_path": admission_path,
        }
    finally:
        shutil.rmtree(root, ignore_errors=True)

