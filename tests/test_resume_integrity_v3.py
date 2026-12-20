from __future__ import annotations

import json
import shutil

import pytest

from cnpgp.canon import CnpgpError, atomic_write_json, object_digest
from cnpgp.checkpoint import seal_checkpoint
from cnpgp.evolution import (
    activate_candidate,
    load_journal,
    load_pointer,
    resume_from_checkpoint,
    rollback_switch,
)

from conftest import make_checkpoint_state


def _activate(s):
    result = activate_candidate(
        s["root"],
        admission_path=s["admission_path"],
        checkpoint_path=s["checkpoint_path"],
        new_bundle_digest=s["new_bundle"],
        canary_result="pass",
    )
    assert result["status"] == "APPLIED"


def _strip_journal_checkpoint_digest(root):
    path = root / "journal.json"
    record = json.loads(path.read_text(encoding="utf-8"))
    record.pop("checkpoint_digest", None)
    record["journal_digest"] = object_digest(record, exclude=("journal_digest",))
    atomic_write_json(path, record)


def _resume(s):
    return resume_from_checkpoint(
        s["root"],
        checkpoint_path=s["checkpoint_path"],
        fresh_grant_ref="grant-v3-fresh",
        session_id="fresh-session-v3",
        engine_schema_version="CNPGP-SCHEMA-v1",
        canary_result="pass",
        rounds_used=0,
        strategies_used={"sig-root": 1},
    )


def test_rollback_wrong_checkpoint_is_rejected_before_pointer_mutation(evolution_setup):
    s = evolution_setup
    _activate(s)
    other_state = make_checkpoint_state(
        goal_key=s["goal_key"],
        old_bundle=s["old_bundle"],
        oracle_digest=s["oracle"],
    )
    other_state["plan_revision"] = 4
    other_state["game"]["save_state"]["score"] = 777
    other = seal_checkpoint(other_state, s["root"])
    other_path = s["root"] / "checkpoints" / other["checkpoint_id"] / "checkpoint.json"
    shutil.copy2(other_path, s["checkpoint_path"])

    with pytest.raises(CnpgpError) as exc:
        rollback_switch(s["root"], reason="WRONG_CHECKPOINT_TEST")
    assert exc.value.code == "ROLLBACK_CHECKPOINT_MISMATCH"
    assert load_pointer(s["root"])["current"] == s["new_bundle"]
    journal = load_journal(s["root"])
    assert journal["state"] == "APPLIED"
    rollback_receipt = s["root"] / "rollbacks" / f"{journal['effect_id']}.json"
    assert not rollback_receipt.exists()


def test_rollback_missing_checkpoint_fails_closed_before_pointer_mutation(evolution_setup):
    s = evolution_setup
    _activate(s)
    s["checkpoint_path"].unlink()
    with pytest.raises(CnpgpError) as exc:
        rollback_switch(s["root"], reason="MISSING_CHECKPOINT_TEST")
    assert exc.value.code == "ROLLBACK_CHECKPOINT_MISSING"
    assert load_pointer(s["root"])["current"] == s["new_bundle"]
    assert load_journal(s["root"])["state"] == "APPLIED"


def test_resume_rejects_journal_without_checkpoint_digest(evolution_setup):
    s = evolution_setup
    _activate(s)
    _strip_journal_checkpoint_digest(s["root"])
    with pytest.raises(CnpgpError) as exc:
        _resume(s)
    assert exc.value.code == "RESUME_CHECKPOINT_MISMATCH"
    assert not (s["root"] / "resumes").exists()


def test_rollback_rejects_journal_without_checkpoint_digest(evolution_setup):
    s = evolution_setup
    _activate(s)
    _strip_journal_checkpoint_digest(s["root"])
    with pytest.raises(CnpgpError) as exc:
        rollback_switch(s["root"], reason="LEGACY_JOURNAL_TEST")
    assert exc.value.code == "ROLLBACK_CHECKPOINT_BINDING_MISSING"
    assert load_pointer(s["root"])["current"] == s["new_bundle"]
    assert load_journal(s["root"])["state"] == "APPLIED"
