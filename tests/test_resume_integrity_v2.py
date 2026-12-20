from __future__ import annotations

import json

import pytest

from cnpgp.canon import CnpgpError, canonical_bytes, object_digest, sha256_bytes
from cnpgp.evolution import activate_candidate, resume_from_checkpoint


def _activate(s):
    result = activate_candidate(
        s["root"],
        admission_path=s["admission_path"],
        checkpoint_path=s["checkpoint_path"],
        new_bundle_digest=s["new_bundle"],
        canary_result="pass",
    )
    assert result["status"] == "APPLIED"


def _resume(s, **overrides):
    args = {
        "checkpoint_path": s["checkpoint_path"],
        "fresh_grant_ref": "grant-v2-fresh",
        "session_id": "fresh-session-v2",
        "engine_schema_version": "CNPGP-SCHEMA-v1",
        "canary_result": "pass",
        "rounds_used": 0,
        "strategies_used": {"sig-root": 1},
    }
    args.update(overrides)
    return resume_from_checkpoint(s["root"], **args)


def test_resume_rejects_rehashed_checkpoint_with_reused_id(evolution_setup):
    """A self-consistent but edited checkpoint cannot retain the journal's ID."""
    s = evolution_setup
    _activate(s)
    forged = json.loads(s["checkpoint_path"].read_text(encoding="utf-8"))
    forged["game"]["save_state"]["score"] = 9999
    forged["game"]["save_digest"] = sha256_bytes(canonical_bytes(forged["game"]["save_state"]))
    forged["checkpoint_digest"] = object_digest(forged, exclude=("checkpoint_digest",))
    forged_path = s["root"] / "forged-checkpoint.json"
    forged_path.write_text(json.dumps(forged, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    with pytest.raises(CnpgpError) as exc:
        _resume(s, checkpoint_path=forged_path)
    assert exc.value.code in ("CHECKPOINT_ID_MISMATCH", "RESUME_CHECKPOINT_MISMATCH")


def test_resume_rejects_negative_strategy_counter(evolution_setup):
    s = evolution_setup
    _activate(s)
    with pytest.raises(CnpgpError) as exc:
        _resume(s, strategies_used={"sig-root": 1, "new-strategy": -1})
    assert exc.value.code == "COUNTERS_INVALID"


def test_resume_id_cannot_escape_resume_directory(evolution_setup):
    s = evolution_setup
    _activate(s)
    escaped = s["root"].parent / "escaped-receipt.json"
    escaped.unlink(missing_ok=True)
    with pytest.raises(CnpgpError) as exc:
        _resume(s, resume_id="../../escaped-receipt")
    assert exc.value.code == "RESUME_ID_INVALID"
    assert not escaped.exists()
