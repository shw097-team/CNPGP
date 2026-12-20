from __future__ import annotations

import pytest

from cnpgp.canon import CnpgpError
from cnpgp.checkpoint import seal_checkpoint
from cnpgp.evolution import activate_candidate, resume_from_checkpoint

from conftest import make_checkpoint_state


def _activate_clean_switch(s):
    result = activate_candidate(
        s["root"],
        admission_path=s["admission_path"],
        checkpoint_path=s["checkpoint_path"],
        new_bundle_digest=s["new_bundle"],
        canary_result="pass",
    )
    assert result["status"] == "APPLIED"


def test_resume_rejects_checkpoint_from_another_switch(evolution_setup):
    """A checkpoint from a different old bundle must never resume this switch."""
    s = evolution_setup
    _activate_clean_switch(s)
    other_state = make_checkpoint_state(
        goal_key=s["goal_key"],
        old_bundle="d" * 64,
        oracle_digest=s["oracle"],
    )
    other_state["plan_revision"] = 4
    other = seal_checkpoint(other_state, s["root"])
    other_path = s["root"] / "checkpoints" / other["checkpoint_id"] / "checkpoint.json"

    with pytest.raises(CnpgpError) as exc:
        resume_from_checkpoint(
            s["root"],
            checkpoint_path=other_path,
            fresh_grant_ref="grant-fresh-stale",
            session_id="fresh-session-stale",
            engine_schema_version="CNPGP-SCHEMA-v1",
            canary_result="pass",
            rounds_used=0,
            strategies_used={"sig-root": 1},
        )
    assert exc.value.code == "RESUME_CHECKPOINT_MISMATCH"


def test_resume_rejects_other_checkpoint_id_even_with_same_old_bundle(evolution_setup):
    """Journal checkpoint_ref is part of the resume binding, not just goal/counters."""
    s = evolution_setup
    _activate_clean_switch(s)
    same_old_state = make_checkpoint_state(
        goal_key=s["goal_key"],
        old_bundle=s["old_bundle"],
        oracle_digest=s["oracle"],
    )
    same_old_state["plan_revision"] = 4
    same_old_state["game"]["save_state"]["score"] = 999
    other = seal_checkpoint(same_old_state, s["root"])
    other_path = s["root"] / "checkpoints" / other["checkpoint_id"] / "checkpoint.json"

    with pytest.raises(CnpgpError) as exc:
        resume_from_checkpoint(
            s["root"],
            checkpoint_path=other_path,
            fresh_grant_ref="grant-fresh-stale-2",
            session_id="fresh-session-stale-2",
            engine_schema_version="CNPGP-SCHEMA-v1",
            canary_result="pass",
            rounds_used=0,
            strategies_used={"sig-root": 1},
        )
    assert exc.value.code == "RESUME_CHECKPOINT_MISMATCH"
