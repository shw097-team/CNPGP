from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest

from cnpgp.canon import CnpgpError
from cnpgp.checkpoint import restore_checkpoint, seal_checkpoint, verify_checkpoint
from cnpgp.triage import failure_signature, record_blocker, triage_route

from conftest import make_checkpoint_state


def blocker(label: str = "first label"):
    return {
        "game_goal_ref": "goal-cnpgp-001",
        "game_goal_key": "a" * 64,
        "task_ref": "T03",
        "plan_revision": 3,
        "game_sha": "1" * 40,
        "game_tree": "2" * 40,
        "cnpgp_bundle_digest": "3" * 64,
        "oracle_id": "R1-G02",
        "subsystem": " assets.build ",
        "invariant": "same seed = same output",
        "failure_class": "wrong_digest",
        "minimized_input_digest": "4" * 64,
        "expected": "digest abc",
        "actual": "digest def",
        "repro_ref": "cases/repro.json",
        "evidence_refs": ["cases/raw.log"],
        "classification": "B2",
        "label": label,
    }


def test_signature_ignores_label_and_goal_and_uses_normalized_fields():
    a = failure_signature(" R1-G02 ", "Assets.Build", "same  SEED=same output", "4" * 64, "Wrong_Digest")
    first = blocker("name one")
    second = blocker("name two")
    first["failure_signature"] = a
    second["failure_signature"] = a
    assert a == failure_signature("r1-g02", "assets.build", "same seed=same output", "4" * 64, "wrong_digest")


def test_blocker_record_dedups_under_new_label_but_rejects_unknown_fields(tmp_path: Path):
    first = record_blocker(blocker("name one"), tmp_path)
    assert first["duplicate"] is False
    second = record_blocker(blocker("totally new name"), tmp_path)
    assert second["duplicate"] is True
    assert second["blocker_id"] == first["blocker_id"]
    bad = blocker("x")
    bad["selfApproved"] = True
    with pytest.raises(CnpgpError) as exc:
        record_blocker(bad, tmp_path)
    assert exc.value.code == "UNKNOWN_FIELD"


def test_b0_cannot_trigger_engine_even_with_confirmed_cause_and_auth():
    r = triage_route("B0", causal_status="CONFIRMED", authorized=True, has_evidence=True)
    assert r["engineEvolutionCandidateAllowed"] is False
    assert "NOT_ENGINE_CLASS" in r["reasons"]


def test_b2_requires_causal_confirmation_and_authorization():
    r = triage_route("B2", causal_status="UNVERIFIED", authorized=True, has_evidence=True)
    assert r["engineEvolutionCandidateAllowed"] is False
    assert "CAUSAL_STATUS_NOT_CONFIRMED" in r["reasons"]
    r2 = triage_route("B2", causal_status="CONFIRMED", authorized=False, has_evidence=True)
    assert r2["engineEvolutionCandidateAllowed"] is False
    r3 = triage_route("B2", causal_status="CONFIRMED", authorized=True, has_evidence=True)
    assert r3["engineEvolutionCandidateAllowed"] is True


def test_checkpoint_roundtrip_tamper_and_unknown_block(tmp_path: Path):
    state = make_checkpoint_state()
    sealed = seal_checkpoint(state, tmp_path)
    path = tmp_path / "checkpoints" / sealed["checkpoint_id"] / "checkpoint.json"
    verified = verify_checkpoint(path, require_resumable=True)
    assert verified["game"]["save_digest"] == sealed["game"]["save_digest"]
    restored = restore_checkpoint(path, save_destination=tmp_path / "restored-save.json")
    assert restored["game_save_state"] == state["game"]["save_state"]
    assert restored["goal_key"] == state["goal_key"]

    tampered = copy.deepcopy(sealed)
    tampered["game"]["save_state"]["score"] = 999999
    with pytest.raises(CnpgpError) as exc:
        verify_checkpoint(tampered)
    assert exc.value.code == "CHECKPOINT_TAMPER"

    unknown = make_checkpoint_state(unknown_count=2)
    sealed_unknown = seal_checkpoint(unknown, tmp_path)
    p2 = tmp_path / "checkpoints" / sealed_unknown["checkpoint_id"] / "checkpoint.json"
    with pytest.raises(CnpgpError) as exc:
        verify_checkpoint(p2, require_resumable=True)
    assert exc.value.code == "UNKNOWN_EFFECTS_BLOCK_RESUME"


def test_checkpoint_caps_enforced(tmp_path: Path):
    state = make_checkpoint_state(rounds_used=4)
    with pytest.raises(CnpgpError) as exc:
        seal_checkpoint(state, tmp_path)
    assert exc.value.code == "CHECKPOINT_ROUNDS_INVALID"
    state = make_checkpoint_state(strategies_used={"root": 3})
    with pytest.raises(CnpgpError) as exc:
        seal_checkpoint(state, tmp_path)
    assert exc.value.code == "CHECKPOINT_STRATEGY_CAP_EXCEEDED"

