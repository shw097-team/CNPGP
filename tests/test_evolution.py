from __future__ import annotations

import json
from pathlib import Path

import pytest

from cnpgp.canon import CnpgpError
from cnpgp.evolution import (
    PROTECTED_PREFIXES,
    SimulatedCrash,
    activate_candidate,
    admit_candidate,
    create_candidate,
    evaluate_rca,
    load_journal,
    load_pointer,
    reconcile_switch,
    resume_from_checkpoint,
    rollback_switch,
    verify_admission,
)


def rca_payload(*, control_pass=False, passes=(True, False, False)):
    return {
        "failure_ref": "cases/old-fail.log",
        "control": {"raw_ref": "cases/control.log", "result_pass": control_pass},
        "hypotheses": [
            {"id": f"H{i+1}", "intervention": f"change one variable {i+1}", "raw_ref": f"cases/h{i+1}.log", "result_pass": p}
            for i, p in enumerate(passes)
        ],
        "constraints": ["one variable at a time", "same oracle and pinned input"],
    }


def test_rca_requires_reproduction_and_exclusive_causal_result():
    with pytest.raises(CnpgpError) as exc:
        evaluate_rca(rca_payload(control_pass=True))
    assert exc.value.code == "RCA_NOT_REPRODUCED"
    unverified = evaluate_rca(rca_payload(passes=(True, True, False)))
    assert unverified["causal_status"] == "UNVERIFIED"
    assert unverified["root_cause"] is None
    assert unverified["patch_authorized"] is False
    single = evaluate_rca(rca_payload(passes=(True,)))
    assert single["causal_status"] == "UNVERIFIED"  # alternatives not excluded
    confirmed = evaluate_rca(rca_payload(passes=(True, False, False)))
    assert confirmed["causal_status"] == "CONFIRMED"
    assert confirmed["root_cause"] == "H1"
    assert confirmed["patch_authorized"] is True


def base_candidate_payload(evolution_setup, **overrides):
    payload = {
        "parent_digest": evolution_setup["old_bundle"],
        "producer_ref": "engine-maker",
        "patch_ref": "changes/fix.patch",
        "changed_paths": ["src/cnpgp/fix.py"],
        "new_bundle_digest": evolution_setup["new_bundle"],
        "change_authority": "owner-scope-approver/change-001",
        "oracle_digest": evolution_setup["oracle"],
        "old_fail_ref": "cases/old-fail.log",
        "new_pass_ref": "cases/new-pass.log",
        "regression_refs": ["cases/reg-good.log"],
        "compatibility_refs": ["cases/compat.log"],
        "holdout_refs": [],
        "required_test_ids": ["OLD-FAIL", "NEW-PASS", "REG-GOOD", "COMPAT"],
        "rollback_ref": "changes/rollback.txt",
    }
    payload.update(overrides)
    return payload


@pytest.mark.parametrize(
    "path",
    [
        "verification/holdout/scenario.json",
        "verification/oracles/oracle.py",
        "verification/required-checks.json",
        ".github/workflows/verify.yml",
        "profiles/gates/spec.json",
    ],
)
def test_candidate_cannot_mutate_oracle_holdout_or_gate(evolution_setup, path):
    with pytest.raises(CnpgpError) as exc:
        create_candidate(
            base_candidate_payload(evolution_setup, changed_paths=[path]),
            evolution_setup["root"],
        )
    assert exc.value.code == "PROTECTED_PATH_MUTATION"


def test_admission_rejects_self_verification_oracle_drift_and_inexact_set(evolution_setup):
    root = evolution_setup["root"]
    ck = evolution_setup["checkpoint_path"]
    cp = evolution_setup["candidate_path"]
    candidate = evolution_setup["candidate"]
    tests = [{"id": i, "status": "PASS", "raw_ref": f"cases/{i}.raw"} for i in candidate["required_test_ids"]]
    base = {
        "candidate_path": str(cp),
        "checkpoint_path": str(ck),
        "testset": tests,
        "oracle_digest": evolution_setup["oracle"],
        "verifier_ref": "independent-verifier/lane-1",
        "signer_ref": "owner-scope-approver",
        "mode": "MISSION_LOCAL",
        "allowed_goals": [evolution_setup["goal_key"]],
        "allowed_paths": ["games/spectrum-harbor"],
        "allowed_capabilities": ["assets.build"],
        "expires_at": "2099-01-01T00:00:00Z",
        "now": "2026-12-21T00:00:00Z",
        "rollback_verified": True,
        "holdout_refs": [],
        "reasons": ["negative test"],
    }
    self_verify = dict(base, verifier_ref="engine-maker")
    with pytest.raises(CnpgpError) as exc:
        admit_candidate(self_verify, root)
    assert exc.value.code == "INDEPENDENT_VERIFIER_REQUIRED"
    drift = dict(base, oracle_digest="d" * 64)
    with pytest.raises(CnpgpError) as exc:
        admit_candidate(drift, root)
    assert exc.value.code == "ORACLE_MISMATCH"
    missing = dict(base, testset=tests[:-1])
    with pytest.raises(CnpgpError) as exc:
        admit_candidate(missing, root)
    assert exc.value.code == "ADMISSION_TESTSET_NOT_EXACT"
    skipped = [dict(t) for t in tests]
    skipped[0]["status"] = "SKIP"
    with pytest.raises(CnpgpError) as exc:
        admit_candidate(dict(base, testset=skipped), root)
    assert exc.value.code == "ADMISSION_TEST_NOT_PASS"
    global_no_holdout = dict(base, mode="GLOBAL")
    with pytest.raises(CnpgpError) as exc:
        admit_candidate(global_no_holdout, root)
    assert exc.value.code == "GLOBAL_HOLDOUT_REQUIRED"


def test_admission_scope_expiry_and_stale_checks(evolution_setup):
    a = evolution_setup["admission_path"]
    c = evolution_setup["candidate"]
    common = dict(
        goal_key=evolution_setup["goal_key"],
        path="games/spectrum-harbor/index.html",
        capability="game.playtest",
        candidate_digest=c["candidate_digest"],
        oracle_digest=evolution_setup["oracle"],
    )
    ok = verify_admission(a, **common, now="2026-12-21T01:00:00Z")
    assert ok["decision"] == "ALLOW"
    with pytest.raises(CnpgpError) as exc:
        verify_admission(a, **common, now="2099-01-02T00:00:00Z")
    assert exc.value.code == "ADMISSION_EXPIRED"
    with pytest.raises(CnpgpError) as exc:
        verify_admission(a, **dict(common, path="src/aes/core.py"), now="2026-12-21T01:00:00Z")
    assert exc.value.code == "ADMISSION_PATH_OUT_OF_SCOPE"
    with pytest.raises(CnpgpError) as exc:
        verify_admission(a, **dict(common, capability="engine.core.patch"), now="2026-12-21T01:00:00Z")
    assert exc.value.code == "ADMISSION_CAPABILITY_OUT_OF_SCOPE"
    with pytest.raises(CnpgpError) as exc:
        verify_admission(a, **dict(common, candidate_digest="f" * 64), now="2026-12-21T01:00:00Z")
    assert exc.value.code == "ADMISSION_STALE_CANDIDATE"


def test_activate_applies_whole_bundle_and_preserves_pointer_cas(evolution_setup):
    s = evolution_setup
    result = activate_candidate(
        s["root"],
        admission_path=s["admission_path"],
        checkpoint_path=s["checkpoint_path"],
        new_bundle_digest=s["new_bundle"],
        canary_result="pass",
    )
    assert result["status"] == "APPLIED"
    assert load_pointer(s["root"])["current"] == s["new_bundle"]
    assert result["activation"]["pointer_writes"] == 1
    journal = load_journal(s["root"])
    assert journal["state"] == "APPLIED"
    with pytest.raises(CnpgpError) as exc:
        activate_candidate(
            s["root"],
            admission_path=s["admission_path"],
            checkpoint_path=s["checkpoint_path"],
            new_bundle_digest=s["new_bundle"],
        )
    assert exc.value.code in ("BUNDLE_ALREADY_ACTIVE", "ADMISSION_ALREADY_APPLIED")


def test_crash_after_prepared_reconciles_not_applied_and_allows_one_retry(evolution_setup):
    s = evolution_setup
    with pytest.raises(SimulatedCrash) as exc:
        activate_candidate(
            s["root"],
            admission_path=s["admission_path"],
            checkpoint_path=s["checkpoint_path"],
            new_bundle_digest=s["new_bundle"],
            crash_at="after_prepared",
        )
    assert exc.value.boundary == "after_prepared"
    assert load_pointer(s["root"])["current"] == s["old_bundle"]
    rec = reconcile_switch(s["root"])
    assert rec["outcome"] == "NOT_APPLIED"
    assert rec["retryAllowed"] is True
    applied = activate_candidate(
        s["root"],
        admission_path=s["admission_path"],
        checkpoint_path=s["checkpoint_path"],
        new_bundle_digest=s["new_bundle"],
    )
    assert applied["status"] == "APPLIED"
    assert load_journal(s["root"])["attempts"] == 2


def test_crash_after_pointer_reconciles_applied_without_duplicate_write_and_resumes_same_goal(evolution_setup):
    s = evolution_setup
    with pytest.raises(SimulatedCrash):
        activate_candidate(
            s["root"],
            admission_path=s["admission_path"],
            checkpoint_path=s["checkpoint_path"],
            new_bundle_digest=s["new_bundle"],
            crash_at="after_pointer",
        )
    before = load_pointer(s["root"])
    assert before["current"] == s["new_bundle"]
    rec = reconcile_switch(s["root"])
    assert rec["outcome"] == "APPLIED"
    assert rec["needsResumeCanary"] is True
    after = load_pointer(s["root"])
    assert after["generation"] == before["generation"]  # no duplicate pointer write
    assert after["updated_at"] == before["updated_at"]
    assert rec["duplicate_writes"] == 0

    resume = resume_from_checkpoint(
        s["root"],
        checkpoint_path=s["checkpoint_path"],
        fresh_grant_ref="grant-fresh-002",
        session_id="fresh-session-002",
        engine_schema_version="CNPGP-SCHEMA-v1",
        canary_result="pass",
        rounds_used=0,
        strategies_used={"sig-root": 1},
    )
    assert resume["result"] == "RESUMED"
    assert resume["goal_key"] == s["goal_key"]
    assert resume["old_bundle"] == s["old_bundle"]
    assert resume["new_bundle"] == s["new_bundle"]
    assert resume["fresh_grant_ref"] != resume["old_grant_ref"]


def test_resume_rejects_old_grant_goal_change_counter_reset_or_schema_mismatch(evolution_setup):
    s = evolution_setup
    activate_candidate(
        s["root"],
        admission_path=s["admission_path"],
        checkpoint_path=s["checkpoint_path"],
        new_bundle_digest=s["new_bundle"],
    )
    common = dict(
        checkpoint_path=s["checkpoint_path"],
        session_id="fresh-session-003",
        engine_schema_version="CNPGP-SCHEMA-v1",
        canary_result="pass",
        rounds_used=0,
        strategies_used={"sig-root": 1},
    )
    with pytest.raises(CnpgpError) as exc:
        resume_from_checkpoint(s["root"], fresh_grant_ref="grant-old-001", **common)
    assert exc.value.code == "FRESH_GRANT_REQUIRED"
    with pytest.raises(CnpgpError) as exc:
        resume_from_checkpoint(s["root"], fresh_grant_ref="grant-fresh", **dict(common, engine_schema_version="v2"))
    assert exc.value.code == "RESUME_SCHEMA_MISMATCH"
    with pytest.raises(CnpgpError) as exc:
        resume_from_checkpoint(s["root"], fresh_grant_ref="grant-fresh", **dict(common, strategies_used={"sig-root": 0}))
    assert exc.value.code == "COUNTERS_RESET_REJECTED"
    with pytest.raises(CnpgpError) as exc:
        resume_from_checkpoint(s["root"], fresh_grant_ref="grant-fresh", **dict(common, canary_result="fail"))
    assert exc.value.code == "RESUME_CANARY_FAILED"


def test_canary_fail_rolls_back_old_pointer_and_save_and_holds(evolution_setup):
    s = evolution_setup
    result = activate_candidate(
        s["root"],
        admission_path=s["admission_path"],
        checkpoint_path=s["checkpoint_path"],
        new_bundle_digest=s["new_bundle"],
        canary_result="fail",
    )
    assert result["status"] == "ROLLED_BACK_CANARY_FAILED"
    assert load_pointer(s["root"])["current"] == s["old_bundle"]
    rb = result["rollback"]
    assert rb["state"] == "HOLD"
    assert rb["current_pointer"] == s["old_bundle"]
    assert rb["restored_save_digest"] == s["checkpoint"]["game"]["save_digest"]
    assert load_journal(s["root"])["state"] == "ROLLED_BACK"
    assert rb["residual_effects"] == []


def test_manual_rollback_restores_old_bundle_after_activation(evolution_setup):
    s = evolution_setup
    activate_candidate(
        s["root"],
        admission_path=s["admission_path"],
        checkpoint_path=s["checkpoint_path"],
        new_bundle_digest=s["new_bundle"],
    )
    rb = rollback_switch(s["root"], reason="POST_ACCEPT_ROLLBACK_DRILL")
    assert rb["state"] == "HOLD"
    assert load_pointer(s["root"])["current"] == s["old_bundle"]
    assert rb["restored_checkpoint"] == s["checkpoint"]["checkpoint_id"]

