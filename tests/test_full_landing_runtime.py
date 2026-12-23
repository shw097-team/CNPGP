from __future__ import annotations

import hashlib
import json
from pathlib import Path

from cnpgp.full_landing import (
    CRITERIA_IDS,
    DOMAINS,
    HARD_GATE_IDS,
    classify_rca,
    sha256_file,
    unattended_step,
    validate_acquisition_decision,
    validate_per_wp_grant,
    validate_qa_semantic_chain,
    validate_sbb_coverage,
)


def _write(path: Path, text: str = "evidence\n") -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path.as_posix()


def _decision(tmp: Path) -> dict:
    for name in ("rights.md", "smoke.json", "rollback.md", "qualification.json"):
        _write(tmp / "refs" / name, json.dumps({"ok": True}) + "\n")
    return {
        "decision_id": "sbb-test-001",
        "work_package_id": "F04",
        "requirement_refs": ["CNPGP-R45"],
        "decision": "Reuse",
        "research_depth": "R2",
        "candidates": ["godot-editor"],
        "selected": {
            "provider_id": "godot-editor",
            "version": "4.8.stable.official.6b1d9928d",
            "digest": "1" * 64,
            "schema_digest": "2" * 64,
            "origin": "https://github.com/godotengine/godot-builds/releases/download/4.8-stable",
            "license": "MIT",
            "rights_ref": "refs/rights.md",
            "smoke_receipt_ref": "refs/smoke.json",
            "rollback_ref": "refs/rollback.md",
            "qualification_level": "LOCAL_TOOL_SMOKE_VERIFIED_NOT_FORMAL",
            "qualification_evidence_ref": "refs/qualification.json",
            "formal_qualified": False,
        },
        "rights": {"license": "MIT", "reviewed": True, "conflicts": []},
        "provider_state": "Qualified",
        "created_at": "2026-12-21T00:00:00Z",
        "expires_at": "2099-01-01T00:00:00Z",
        "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
        "formal_qualification_claimed": False,
    }


def _grant(now: float = 1000.0) -> dict:
    return {
        "mission_id": "mission-1",
        "task_id": "F04",
        "lane_id": "lane-main-F04",
        "ticket_id": "tkt-1",
        "grant_id": "grant-1",
        "lease_id": "lease-1",
        "ticket_task_id": "F04",
        "ticket_lane_id": "lane-main-F04",
        "grant_task_id": "F04",
        "grant_lane_id": "lane-main-F04",
        "role": "implementer",
        "mode": "M1",
        "grant_state": "ACTIVE",
        "ticket_state": "GRANTED",
        "lease_state": "ACTIVE",
        "verify_grant_result": "ALLOW",
        "allowed_write_scope": ["games/windforge-expedition"],
        "requested_write_scope": ["games/windforge-expedition/scripts/main.gd"],
        "expires_at": now + 1000,
        "replay": False,
    }


def _policy() -> dict:
    return {
        "single_owner": True,
        "single_canonical_writer": True,
        "canonical_writer": "main",
        "new_scheduler": False,
        "no_progress_detector": True,
        "unknown_effect_policy": "RECONCILE_BEFORE_RETRY",
        "auto_publish": False,
        "max_strategies_per_root": 2,
        "max_delivery_rounds": 3,
        "max_engineering_iterations": 5,
        "max_active_children": 3,
        "owner_decision_request": "AMBP/r5/owner-decision-request.json",
    }


def test_sbb_valid_reuse_and_coverage_pass(tmp_path: Path):
    d = _decision(tmp_path)
    assert validate_acquisition_decision(d, root=tmp_path, now="2026-12-21T12:00:00Z") == []
    reg = {"providers": [{"provider_id": "godot-editor"}]}
    result = validate_sbb_coverage([d], ["F04"], root=tmp_path, registry=reg, now="2026-12-21T12:00:00Z")
    assert result["ok"] is True
    assert result["errors"] == []
    assert result["checked_work_packages"] == 1


def test_sbb_rejects_state_confusion_zero_hash_latest_and_unreviewed_rights(tmp_path: Path):
    d = _decision(tmp_path)
    d["provider_state"] = "Selected"
    d["selected"]["digest"] = "0" * 64
    d["selected"]["version"] = "latest"
    d["rights"]["reviewed"] = False
    errors = validate_acquisition_decision(d, root=tmp_path, now="2026-12-21T12:00:00Z")
    assert "SBB_SELECTED_PROVIDER_NOT_QUALIFIED" in errors
    assert "SBB_PROVIDER_DIGEST_INVALID" in errors
    assert "SBB_PROVIDER_VERSION_UNRESOLVED" in errors
    assert "SBB_RIGHTS_NOT_REVIEWED" in errors


def test_sbb_rejects_missing_ref_expired_duplicate_and_uncovered_wps(tmp_path: Path):
    d = _decision(tmp_path)
    d["expires_at"] = "2026-12-20T00:00:00Z"
    d["selected"]["smoke_receipt_ref"] = "refs/missing.json"
    errors = validate_acquisition_decision(d, root=tmp_path, now="2026-12-21T12:00:00Z")
    assert "SBB_DECISION_EXPIRED" in errors
    assert "SBB_REF_MISSING:smoke_receipt_ref" in errors
    d2 = _decision(tmp_path)
    d2["work_package_id"] = "F05"
    errors2 = validate_sbb_coverage([d2, d2], ["F04", "F06"], now="2026-12-21T12:00:00Z")
    assert errors2["ok"] is False
    assert "SBB_DUPLICATE_WORK_PACKAGE:F05" in errors2["errors"]
    assert "SBB_MISSING_WORK_PACKAGES:F04,F06" in errors2["errors"][-1] or any("F04" in e for e in errors2["errors"])


def test_sbb_defer_reject_cannot_select_and_formal_overclaim_fails(tmp_path: Path):
    d = _decision(tmp_path)
    d["decision"] = "Defer"
    errors = validate_acquisition_decision(d, root=tmp_path, now="2026-12-21T12:00:00Z")
    assert "SBB_DEFER_REJECT_MUST_NOT_SELECT" in errors
    d2 = _decision(tmp_path)
    d2["formal_qualification_claimed"] = True
    d2["selected"]["formal_qualified"] = True
    errors2 = validate_acquisition_decision(d2, root=tmp_path, now="2026-12-21T12:00:00Z")
    assert "SBB_FORMAL_OVERCLAIM" in errors2
    assert "SBB_PROVIDER_FORMAL_OVERCLAIM" in errors2


def test_per_wp_grant_valid_and_negative_variants():
    g = _grant()
    assert validate_per_wp_grant(g, now=1000.0) == []
    outside = _grant()
    outside["requested_write_scope"] = ["src/cnpgp/full_landing.py"]
    assert any("GRANT_SCOPE_OUTSIDE_GRANT" in e for e in validate_per_wp_grant(outside, now=1000.0))
    expired = _grant(now=500.0)
    assert "GRANT_EXPIRED" in validate_per_wp_grant(expired, now=2000.0)
    replay = _grant()
    replay["replay"] = True
    assert "GRANT_REPLAY_FORBIDDEN" in validate_per_wp_grant(replay, now=1000.0)
    wrong_lane = _grant()
    wrong_lane["grant_lane_id"] = "lane-other"
    assert "GRANT_SCOPE_IDENTITY_MISMATCH" in validate_per_wp_grant(wrong_lane, now=1000.0)
    denied = _grant()
    denied["verify_grant_result"] = "DENY"
    assert "VERIFY_GRANT_NOT_ALLOW" in validate_per_wp_grant(denied, now=1000.0)


def test_unattended_policy_caps_no_progress_unknown_and_publish_fail_closed():
    p = _policy()
    ok = unattended_step(p, {"strategies_by_signature": {}, "no_progress_ticks": 0},
                         signature="sig-1", new_digest=True)
    assert ok["ok"] is True and ok["decision"] == "CONTINUE"
    cap = unattended_step(p, {"strategies_by_signature": {"sig-1": 2}, "no_progress_ticks": 3},
                          signature="sig-1", new_digest=False)
    assert cap["ok"] is False and cap["decision"] == "HOLD"
    assert "NO_PROGRESS_STRATEGY_CAP" in cap["errors"]
    unknown = unattended_step(p, {"unknown_effects": ["effect-1"]}, signature="sig-2", new_digest=True)
    assert "UNKNOWN_EFFECT_RECONCILE_BEFORE_RETRY" in unknown["errors"]
    pub = unattended_step(p, {}, signature="sig-3", new_digest=True, attempted_publish=True)
    assert "AUTO_PUBLISH_FORBIDDEN" in pub["errors"]
    over = unattended_step(p, {"engineering_iterations": 5}, signature="sig-4", new_digest=True)
    assert "UNATTENDED_CAP_REACHED:engineering_iterations" in over["errors"]
    budget = unattended_step(p, {"remaining_budget": 0}, signature="sig-5", new_digest=True)
    assert "UNATTENDED_BUDGET_EXHAUSTED" in budget["errors"]
    assert budget["owner_decision_request"]["default_if_no_reply"] == "HOLD"


def test_rca_game_local_cannot_be_engine_evolution_and_shared_requires_control(tmp_path: Path):
    b0 = classify_rca(
        changed_paths=["games/windforge-expedition/scripts/main.gd"],
        requested_class="B0_GAME_LOCAL_REPAIR",
        natural_first_observation="UNVERIFIED",
    )
    assert b0["ok"] is True and b0["classification"] == "B0_GAME_LOCAL_REPAIR"
    wrong = classify_rca(
        changed_paths=["games/windforge-expedition/scripts/main.gd"],
        requested_class="B3_SHARED_ENGINE_REPAIR",
        natural_first_observation="UNVERIFIED",
    )
    assert wrong["ok"] is False and "RCA_GAME_LOCAL_MUST_B0" in wrong["errors"]
    for name in ("candidate.json", "admission.json", "activation.json", "resume.json"):
        _write(tmp_path / name, "{}\n")
    ctrl = {
        "candidate_ref": "candidate.json",
        "admission_ref": "admission.json",
        "activation_ref": "activation.json",
        "resume_ref": "resume.json",
    }
    b3 = classify_rca(
        changed_paths=["src/cnpgp/full_landing.py"],
        requested_class="B3_SHARED_ENGINE_REPAIR",
        natural_first_observation="CONFIRMED",
        natural_raw_ref="candidate.json",
        control=ctrl,
        root=tmp_path,
    )
    assert b3["ok"] is True and b3["engine_evolution_candidate_allowed"] is True
    no_raw = classify_rca(
        changed_paths=["src/cnpgp/full_landing.py"],
        requested_class="B3_SHARED_ENGINE_REPAIR",
        natural_first_observation="CONFIRMED",
        control=ctrl,
    )
    assert "RCA_NATURAL_RAW_MISSING" in no_raw["errors"]
    b3_wrong = classify_rca(
        changed_paths=["generators/blender/aaf3d_generator.py"],
        requested_class="B3_SHARED_ENGINE_REPAIR",
        control=ctrl,
    )
    assert "RCA_B3_REQUIRES_CORE_PATH" in b3_wrong["errors"]


def _qa_fixture(tmp: Path):
    ev_dir = tmp / "ev"
    ev_dir.mkdir(parents=True, exist_ok=True)
    domain_files = {}
    for dom in DOMAINS:
        p = ev_dir / f"{dom}.json"
        p.write_text(json.dumps({"domain": dom, "criteria": [f"{dom}.{i}" for i in range(1, 6)]}) + "\n", encoding="utf-8")
        domain_files[dom] = p
    raw_abs = _write(ev_dir / "raw.txt", "PASS\n")
    raw = raw_abs.removeprefix(tmp.as_posix() + "/")
    authority_abs = _write(tmp / "owner-ruling.md", "Owner local ruling\n")
    authority = authority_abs.removeprefix(tmp.as_posix() + "/")
    cmd_argv = ["python", "-B", "fixture_qa_check.py"]
    cmd_raw_abs = _write(tmp / "cmd_raw.json", json.dumps({
        "argv": cmd_argv, "cwd": ".", "exit": 0, "stdout": "{\"verdict\":\"PASS\"}\n", "stderr": "",
    }) + "\n")
    cmd_raw = cmd_raw_abs.removeprefix(tmp.as_posix() + "/")
    cmd_sha = sha256_file(cmd_raw_abs)
    cmd_common = {
        "command": "python -B fixture_qa_check.py", "argv": cmd_argv, "cwd": ".",
        "command_raw_ref": cmd_raw, "command_raw_sha256": cmd_sha,
    }
    subject_digest = "a" * 64
    build_digest = "b" * 64
    prereg_criteria = []
    exec_criteria = []
    receipt_criteria = []
    for cid in CRITERIA_IDS:
        dom = cid.split(".")[0]
        is_na = dom == "Q11"
        pre = {"id": cid, "domain": dom, "criterion": cid}
        if is_na:
            pre.update({"preregistered_na": True, "na_reason": "Owner scope", "na_authority_ref": authority})
        prereg_criteria.append(pre)
        status = "N/A" if is_na else "PASS"
        exec_criteria.append({
            "id": cid, "domain": dom, "execution_status": status,
            "exit": 0, "raw_ref": raw, "evidence_refs": [raw],
            "subject_digest": subject_digest, "build_digest": build_digest,
            **cmd_common,
        })
        ev = domain_files[dom]
        item = {
            "id": cid, "verdict": status, "subject_digest": subject_digest,
            "evidence_path": ev.relative_to(tmp).as_posix(),
            "evidence_sha256": sha256_file(ev),
        }
        if is_na:
            item.update({
                "preregistered_na": True,
                "na_reason": "Owner scope",
                "na_authority_ref": authority,
            })
        receipt_criteria.append(item)
    prereg = {
        "criteria": prereg_criteria,
        "hard_gates": [{"id": gid, "rule": gid} for gid in HARD_GATE_IDS],
    }
    execution = {
        "subject_digest": subject_digest,
        "build_digest": build_digest,
        "criteria": exec_criteria,
        "hard_gates": [
            {"id": gid, "execution_status": "PASS", "exit": 0, "raw_ref": raw,
             "evidence_refs": [raw], "subject_digest": subject_digest, **cmd_common}
            for gid in HARD_GATE_IDS
        ],
    }
    reviews = [
        {
            "reviewer_ref": f"reviewer-{idx}",
            "independent_from_maker": True,
            "fresh_context": True,
            "read_only": True,
            "subject_digest": subject_digest,
            "build_digest": build_digest,
            "scores": {dom: 90.0 for dom in DOMAINS},
            "hard_gates": {gid: "PASS" for gid in HARD_GATE_IDS},
        }
        for idx in ("A", "B")
    ]
    discrepancies = _write(tmp / "discrepancy.json", "{}\n")
    receipt_scores = {}
    for dom in DOMAINS:
        ev = domain_files[dom]
        receipt_scores[dom] = {
            "score": 90.0,
            "subject_digest": subject_digest,
            "evidence_path": ev.relative_to(tmp).as_posix(),
            "evidence_sha256": sha256_file(ev),
        }
    receipt = {
        "claim_scope": "TEST_ENV_ONLY",
        "formal_qualification": False,
        "host_authenticity_verified": False,
        "subject_digest": subject_digest,
        "build_digest": build_digest,
        "maker_ref": "main-maker",
        "criteria": receipt_criteria,
        "hard_gates": [
            {
                "id": gid, "verdict": "PASS", "subject_digest": subject_digest,
                "evidence_path": domain_files["Q01"].relative_to(tmp).as_posix(),
                "evidence_sha256": sha256_file(domain_files["Q01"]),
            }
            for gid in HARD_GATE_IDS
        ],
        "scores": receipt_scores,
        "discrepancy_review_ref": "discrepancy.json",
        "unresolved_major_gaps": [],
    }
    return prereg, execution, reviews, receipt


def test_qa_semantic_chain_valid_fixture_passes(tmp_path: Path):
    prereg, execution, reviews, receipt = _qa_fixture(tmp_path)
    errors = validate_qa_semantic_chain(
        prereg=prereg, execution=execution, reviews=reviews, receipt=receipt, root=tmp_path
    )
    assert errors == []


def test_qa_semantic_chain_rejects_pass_vs_not_run_stale_tamper_and_self_review(tmp_path: Path):
    prereg, execution, reviews, receipt = _qa_fixture(tmp_path)
    execution["criteria"][0]["execution_status"] = "NOT_RUN"
    errors = validate_qa_semantic_chain(
        prereg=prereg, execution=execution, reviews=reviews, receipt=receipt, root=tmp_path
    )
    assert "QA_EXECUTION_NOT_PASS:Q01.1:NOT_RUN" in errors
    prereg, execution, reviews, receipt = _qa_fixture(tmp_path / "b")
    receipt["scores"]["Q01"]["score"] = 99.0
    errors2 = validate_qa_semantic_chain(
        prereg=prereg, execution=execution, reviews=reviews, receipt=receipt, root=tmp_path / "b"
    )
    assert "QA_RECEIPT_SCORE_NOT_CONSERVATIVE_MIN:Q01" in errors2
    prereg, execution, reviews, receipt = _qa_fixture(tmp_path / "c")
    reviews[1]["independent_from_maker"] = False
    reviews[1]["reviewer_ref"] = reviews[0]["reviewer_ref"]
    errors3 = validate_qa_semantic_chain(
        prereg=prereg, execution=execution, reviews=reviews, receipt=receipt, root=tmp_path / "c"
    )
    assert any("QA_REVIEWERS_NOT_DISTINCT" in e for e in errors3)
    assert any("QA_REVIEW_INVARIANT" in e for e in errors3)


def test_qa_semantic_chain_rejects_threshold_downgrade_command_missing_and_unbound_review(tmp_path: Path):
    prereg, execution, reviews, receipt = _qa_fixture(tmp_path / "threshold")
    errors = validate_qa_semantic_chain(
        prereg=prereg, execution=execution, reviews=reviews, receipt=receipt,
        root=tmp_path / "threshold",
        thresholds={"overall_min": 75.0, "domain_min": 65.0, "critical_min": 70.0},
    )
    assert any("QA_THRESHOLD_DOWNGRADE_FORBIDDEN" in e for e in errors)
    prereg, execution, reviews, receipt = _qa_fixture(tmp_path / "command")
    execution["criteria"][0].pop("command", None)
    errors2 = validate_qa_semantic_chain(
        prereg=prereg, execution=execution, reviews=reviews, receipt=receipt, root=tmp_path / "command"
    )
    assert "QA_EXECUTION_COMMAND_MISSING:Q01.1" in errors2
    prereg, execution, reviews, receipt = _qa_fixture(tmp_path / "review")
    reviews[0]["subject_digest"] = None
    errors3 = validate_qa_semantic_chain(
        prereg=prereg, execution=execution, reviews=reviews, receipt=receipt, root=tmp_path / "review"
    )
    assert any("QA_REVIEW_SUBJECT_MISSING_OR_STALE" in e for e in errors3)
