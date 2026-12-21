from __future__ import annotations

import importlib.util
import json
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "ambp_r5_guard_test_target", REPO_ROOT / "scripts" / "ambp_r5_guard.py"
)
guard = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(guard)


def _write(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False), encoding="utf-8")


def _valid_qa_fixture(tmp_path: Path):
    domain = {
        "criteria": [
            {"case_id": f"Q{d:02d}.{i}", "execution_status": "PASS"}
            for d in range(1, 13)
            for i in range(1, 6)
        ]
    }
    _write(tmp_path / "domain.json", domain)
    criteria = []
    for d in range(1, 13):
        for i in range(1, 6):
            cid = f"Q{d:02d}.{i}"
            if d == 11:
                criteria.append(
                    {
                        "id": cid,
                        "verdict": "N/A",
                        "preregistered_na": True,
                        "na_reason": "Owner scope excludes store",
                        "na_authority_ref": "authority.md",
                        "evidence_path": "domain.json",
                    }
                )
            else:
                criteria.append(
                    {"id": cid, "verdict": "PASS", "evidence_path": "domain.json"}
                )
    (tmp_path / "authority.md").write_text("owner ruling", encoding="utf-8")
    receipt = {
        "criteria": criteria,
        "hard_gates": [{"id": f"HG{i:02d}", "verdict": "PASS"} for i in range(1, 16)],
    }
    prereg = {
        "hard_gates": [
            {"gate_id": f"HG{i:02d}", "execution_status": "PASS"} for i in range(1, 16)
        ]
    }
    return receipt, prereg


def test_current_truth_and_registry_guards_pass_on_r5():
    assert guard.validate_current_truth(REPO_ROOT)["ok"] is True
    assert guard.current_repo_qa_is_hold(REPO_ROOT)["ok"] is True
    assert guard.current_rca_audit(REPO_ROOT)["ok"] is True
    assert guard.tool_coverage_errors(REPO_ROOT)["ok"] is True
    assert guard.stack_binding_errors(REPO_ROOT) == []
    assert guard.unattended_policy_errors(
        json.loads((REPO_ROOT / "AMBP/r5/unattended-policy.json").read_text(encoding="utf-8"))
    ) == []
    assert guard.governance_budget_errors(
        json.loads((REPO_ROOT / "AMBP/r5/governance-budget.json").read_text(encoding="utf-8"))
    ) == []


def test_qa_fixture_semantic_guard_positive_and_negative(tmp_path):
    receipt, prereg = _valid_qa_fixture(tmp_path)
    rpath = tmp_path / "receipt.json"
    ppath = tmp_path / "prereg.json"
    _write(rpath, receipt)
    _write(ppath, prereg)
    assert guard.validate_qa_fixture_consistency(rpath, ppath, tmp_path) == []

    domain = json.loads((tmp_path / "domain.json").read_text(encoding="utf-8"))
    domain["criteria"][0]["execution_status"] = "NOT_RUN"
    _write(tmp_path / "domain.json", domain)
    errors = guard.validate_qa_fixture_consistency(rpath, ppath, tmp_path)
    assert any(e.startswith("PDQS_EXECUTION_NOT_PASS:") for e in errors)


def test_rca_classification_changed_paths_and_natural_provenance(tmp_path):
    assert guard.rca_classification_errors(
        classification="B0_GAME_LOCAL_REPAIR",
        changed_paths=["games/windforge-expedition/scripts/main.gd"],
        natural_first_observation="UNVERIFIED",
    ) == []
    errors = guard.rca_classification_errors(
        classification="B3_SHARED_ENGINE_REPAIR",
        changed_paths=["games/windforge-expedition/scripts/main.gd"],
        natural_first_observation="UNVERIFIED",
    )
    assert "RCA_ENGINE_EVOLUTION_REQUIRES_SHARED_PATH" in errors
    (tmp_path / "raw.jsonl").write_text("{}\n", encoding="utf-8")
    control = {
        "candidate_ref": "c", "admission_ref": "a",
        "activation_ref": "act", "resume_ref": "r",
    }
    assert guard.rca_classification_errors(
        classification="B3_SHARED_ENGINE_REPAIR",
        changed_paths=["src/cnpgp/evolution.py"],
        natural_first_observation="CONFIRMED",
        natural_raw_ref="raw.jsonl",
        control=control,
        root=tmp_path,
    ) == []
    assert "RCA_NATURAL_RAW_MISSING" in guard.rca_classification_errors(
        classification="B2_SHARED_ADAPTER_REPAIR",
        changed_paths=["src/cnpgp/adapters/godot.py"],
        natural_first_observation="CONFIRMED",
        control=control,
    )


def test_per_wp_control_scope_expiry_replay_positive_and_negative():
    good = {
        "mission_id": "m", "task_id": "T1", "ticket_task_id": "T1",
        "ticket_lane_id": "L1", "lane_id": "L1", "grant_task_id": "T1",
        "grant_lane_id": "L1", "ticket_id": "tk", "grant_id": "gr",
        "grant_state": "ACTIVE", "verify_grant_result": "ALLOW", "mode": "M2",
        "allowed_write_scope": ["src/cnpgp"],
        "requested_write_scope": ["src/cnpgp/adapter.py"],
        "expires_at": 2000, "replay": False,
    }
    assert guard.per_wp_control_errors(good, now=1000) == []
    for patch, code in (
        ({"requested_write_scope": ["games/windforge-expedition/main.gd"]}, "PER_WP_SCOPE_OUTSIDE_GRANT"),
        ({"expires_at": 999}, "PER_WP_GRANT_EXPIRED"),
        ({"replay": True}, "PER_WP_TICKET_REPLAYED"),
        ({"verify_grant_result": "DENY"}, "PER_WP_GRANT_NOT_ALLOWED"),
        ({"grant_task_id": "T2"}, "PER_WP_TASK_MISMATCH"),
    ):
        bad = dict(good)
        bad.update(patch)
        assert any(e.startswith(code) for e in guard.per_wp_control_errors(bad, now=1000))


def test_sbb_provider_anti_downgrade_positive_and_negative():
    good = {
        "decision_id": "D1", "work_package_id": "WP1",
        "requirement_refs": ["CNPGP-R37"], "decision": "Reuse",
        "research_depth": "R0", "candidates": [{"id": "p"}],
        "selected": {
            "id": "p", "version": "1.2.3",
            "digest": "a" * 64, "schema_digest": "b" * 64,
        },
        "rights": {"license": "Apache-2.0"}, "provider_state": "Qualified",
    }
    assert guard.sbb_decision_errors(good) == []
    for patch, code in (
        ({"provider_state": "Selected"}, "SBB_SELECTED_PROVIDER_NOT_QUALIFIED"),
        ({"selected": {**good["selected"], "version": "latest"}}, "SBB_PROVIDER_VERSION_UNRESOLVED"),
        ({"selected": {**good["selected"], "digest": "0" * 64}}, "SBB_PROVIDER_ZERO_OR_INVALID_DIGEST"),
        ({"selected": {**good["selected"], "schema_digest": "contracts/domain"}}, "SBB_PROVIDER_SCHEMA_DIGEST_INVALID"),
        ({"rights": {"license": "UNKNOWN"}}, "SBB_PROVIDER_RIGHTS_UNKNOWN"),
    ):
        bad = dict(good)
        bad.update(patch)
        assert code in guard.sbb_decision_errors(bad)


def test_render_capture_and_dual_art_guards(tmp_path: Path):
    for name in ("frame1.png", "audio.wav", "timing.json", "window-audit.json"):
        (tmp_path / name).write_text("x", encoding="utf-8")
    good = {
        "subject_digest": "a" * 64, "background_only": True,
        "foreground_window_used": False, "physical_input_used": False,
        "renderer": "godot_offscreen_gpu", "draw_calls": 12,
        "frame_refs": ["frame1.png"], "audio_ref": "audio.wav",
        "frame_time_ref": "timing.json", "process_audit_ref": "window-audit.json",
        "claim_ceiling": "TEST_ENV_ONLY_RENDER_CAPTURE",
    }
    assert guard.render_capture_errors(good, root=tmp_path) == []
    for patch, code in (
        ({"foreground_window_used": True}, "RENDER_FOREGROUND_WINDOW_USED"),
        ({"physical_input_used": True}, "RENDER_PHYSICAL_INPUT_USED"),
        ({"draw_calls": 0}, "RENDER_DRAW_CALLS_NOT_POSITIVE"),
        ({"renderer": "blender_cycles"}, "RENDER_RENDERER_NOT_REAL_GAMEPLAY"),
        ({"offline_preview_only": True}, "RENDER_OFFLINE_PREVIEW_NOT_RUNTIME"),
    ):
        bad = dict(good)
        bad.update(patch)
        assert code in guard.render_capture_errors(bad)

    art = {
        "profiles": {
            name: {
                "golden_refs": ["goldens"], "anti_reference_refs": ["anti"],
                "layer_receipts": {
                    f"L{i}": {"frame_refs": ["frame1.png"], "reviewer_ref": "reviewer.json"}
                    for i in range(7)
                },
            }
            for name in ("Painted Frontier", "Inked Myth")
        }
    }
    assert guard.dual_art_errors(art) == []
    del art["profiles"]["Inked Myth"]["layer_receipts"]["L6"]
    assert any(e.startswith("ART_LAYER_EXACT_SET_INVALID") for e in guard.dual_art_errors(art))


def test_unattended_and_governance_negative_policies():
    policy = json.loads((REPO_ROOT / "AMBP/r5/unattended-policy.json").read_text(encoding="utf-8"))
    assert guard.unattended_policy_errors(policy) == []
    for key, value, expected in (
        ("auto_publish", True, "UNATTENDED_POLICY_INVALID:auto_publish"),
        ("new_scheduler", True, "UNATTENDED_POLICY_INVALID:new_scheduler"),
        ("max_delivery_rounds", 99, "UNATTENDED_LIMIT_INVALID:max_delivery_rounds"),
        ("no_progress_detector", False, "UNATTENDED_POLICY_INVALID:no_progress_detector"),
    ):
        bad = dict(policy)
        bad[key] = value
        assert expected in guard.unattended_policy_errors(bad)
    gov = json.loads((REPO_ROOT / "AMBP/r5/governance-budget.json").read_text(encoding="utf-8"))
    assert guard.governance_budget_errors(gov) == []
    for key in ("new_scheduler", "second_task_store", "formal_qualification_claimed"):
        bad = dict(gov)
        bad[key] = True
        assert f"GOVERNANCE_BUDGET_INVALID:{key}" in guard.governance_budget_errors(bad)
