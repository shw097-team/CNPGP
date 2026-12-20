from __future__ import annotations

import pytest

from cnpgp.canon import CnpgpError
from cnpgp.evolution import admit_candidate, create_candidate, evaluate_holdout


def _holdout_payload(candidate_digest: str, oracle_digest: str, *, candidate_prior=1.0, primary_after=1.0, leaked=False):
    return {
        "candidate_bundle_digest": candidate_digest,
        "oracle_digest": oracle_digest,
        "holdout_refs": ["evidence/holdout/local-holdout-fixture.json"],
        "baseline": {
            "heldout_primary_rate": 0.5,
            "prior_game_regression_free_rate": 1.0,
            "critical_defect_free_rate": 1.0,
        },
        "candidate": {
            "heldout_primary_rate": primary_after,
            "prior_game_regression_free_rate": candidate_prior,
            "critical_defect_free_rate": 1.0,
        },
        "primary_metric": "heldout_primary_rate",
        "primary_margin": 0.2,
        "hard_metrics": ["prior_game_regression_free_rate", "critical_defect_free_rate", "heldout_primary_rate"],
        "leaked": leaked,
    }


def test_holdout_accepts_primary_improvement_without_hard_regression():
    res = evaluate_holdout(_holdout_payload("a" * 64, "b" * 64))
    assert res["ok"] is True
    assert res["decision"] == "PROMOTE_ALLOWED"
    assert res["primary_delta"] == 0.5
    assert res["regressions"] == []


def test_holdout_rejects_primary_improvement_that_breaks_old_game():
    res = evaluate_holdout(_holdout_payload("a" * 64, "b" * 64, candidate_prior=0.9))
    assert res["ok"] is False
    assert res["decision"] == "REJECT"
    assert res["reason"] == "HOLDOUT_REGRESSION"
    assert "prior_game_regression_free_rate" in res["regressions"]


def test_holdout_rejects_no_meaningful_primary_gain_and_leakage():
    weak = evaluate_holdout(_holdout_payload("a" * 64, "b" * 64, primary_after=0.6))
    assert weak["decision"] == "REJECT"
    assert weak["reason"] == "HOLDOUT_PRIMARY_NOT_IMPROVED"
    leak = evaluate_holdout(_holdout_payload("a" * 64, "b" * 64, leaked=True))
    assert leak["decision"] == "REJECT"
    assert leak["reason"] == "HOLDOUT_CONTAMINATED"


def test_global_admission_requires_bound_passing_holdout_evaluation(evolution_setup):
    s = evolution_setup
    root = s["root"]
    candidate = create_candidate(
        {
            "parent_digest": s["old_bundle"],
            "producer_ref": "engine-maker",
            "patch_ref": "changes/fix.patch",
            "changed_paths": ["src/cnpgp/fix.py"],
            "new_bundle_digest": s["new_bundle"],
            "change_authority": "owner-scope-approver/global-change",
            "oracle_digest": s["oracle"],
            "old_fail_ref": "cases/old-fail.log",
            "new_pass_ref": "cases/new-pass.log",
            "regression_refs": ["cases/reg-good.log"],
            "compatibility_refs": ["cases/compat.log"],
            "holdout_refs": ["evidence/holdout/local-holdout-fixture.json"],
            "required_test_ids": ["OLD-FAIL", "NEW-PASS", "REG-GOOD", "COMPAT"],
            "rollback_ref": "changes/rollback.txt",
        },
        root,
    )
    candidate_path = root / "candidates" / f"{candidate['candidate_digest']}.json"
    tests = [{"id": tid, "status": "PASS", "raw_ref": f"cases/{tid}.raw"} for tid in candidate["required_test_ids"]]
    base = {
        "candidate_path": str(candidate_path),
        "checkpoint_path": str(s["checkpoint_path"]),
        "testset": tests,
        "oracle_digest": s["oracle"],
        "verifier_ref": "independent-verifier/lane-global",
        "signer_ref": "owner-scope-approver",
        "mode": "GLOBAL",
        "allowed_goals": [s["goal_key"]],
        "allowed_paths": ["src/cnpgp", "games"],
        "allowed_capabilities": ["resume.validate"],
        "expires_at": "2099-01-01T00:00:00Z",
        "now": "2026-12-21T00:00:00Z",
        "rollback_verified": True,
        "holdout_refs": ["evidence/holdout/local-holdout-fixture.json"],
        "reasons": ["global promotion requires happy holdout"],
    }
    with pytest.raises(CnpgpError) as exc:
        admit_candidate(base, root)
    assert exc.value.code == "GLOBAL_HOLDOUT_EVALUATION_REQUIRED"

    good = evaluate_holdout(_holdout_payload(s["new_bundle"], s["oracle"]))
    admitted = admit_candidate({**base, "holdout_evaluation": good}, root)
    assert admitted["mode"] == "GLOBAL"
    assert admitted["decision"] == "APPROVE"

    bad = evaluate_holdout(_holdout_payload(s["new_bundle"], s["oracle"], candidate_prior=0.8))
    with pytest.raises(CnpgpError) as exc:
        admit_candidate({**base, "holdout_evaluation": bad}, root)
    assert exc.value.code == "GLOBAL_HOLDOUT_REGRESSION"

    wrong = evaluate_holdout(_holdout_payload("f" * 64, s["oracle"]))
    with pytest.raises(CnpgpError) as exc:
        admit_candidate({**base, "holdout_evaluation": wrong}, root)
    assert exc.value.code == "HOLDOUT_CANDIDATE_MISMATCH"
