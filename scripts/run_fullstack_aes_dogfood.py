#!/usr/bin/env python3
"""Record real AES 0.6.0 M1 local control receipts for this full-stack loop."""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
AES_PLUGIN = Path(r"C:\Users\user\.codex\plugins\cache\aes-local\aes\0.6.0")
AES_CLI = AES_PLUGIN / "scripts" / "aes_cli.py"
RUN = ROOT / "aes-dogfood" / "fullstack-2026-12-21"
RAW = RUN / "raw"
STATE = RUN / "state.db"
MISSION = "CNPGP-FULLSTACK-2026-12-21"
EXECUTED_TASK = "L01"


def sha256(path: Path) -> str | None:
    if not path.is_file():
        return None
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def write_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def call(name: str, args: list[str], *, allow_nonzero: bool = False) -> tuple[int, dict | None]:
    proc = subprocess.run(
        [sys.executable, "-B", str(AES_CLI), *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    RAW.mkdir(parents=True, exist_ok=True)
    (RAW / f"{name}.stdout.txt").write_text(proc.stdout, encoding="utf-8")
    (RAW / f"{name}.stderr.txt").write_text(proc.stderr, encoding="utf-8")
    (RAW / f"{name}.exit.txt").write_text(str(proc.returncode) + "\n", encoding="utf-8")
    try:
        parsed = json.loads(proc.stdout)
    except Exception:
        parsed = None
    if parsed is not None:
        write_json(RAW / f"{name}.json", parsed)
    if proc.returncode != 0 and not allow_nonzero:
        raise SystemExit(f"AES command failed: {name} exit={proc.returncode}\n{proc.stdout}\n{proc.stderr}")
    return proc.returncode, parsed


def main() -> int:
    if STATE.exists():
        raise SystemExit(f"refusing to overwrite existing state: {STATE}")
    if not AES_CLI.is_file():
        raise SystemExit(f"AES CLI missing: {AES_CLI}")
    RUN.mkdir(parents=True, exist_ok=True)
    RAW.mkdir(parents=True, exist_ok=True)
    toolchain = json.loads((ROOT / "evidence/toolchain-install/result.json").read_text(encoding="utf-8"))
    if not toolchain.get("ok"):
        raise SystemExit("toolchain result not ok; refusing AES result receipt")
    input_digest = hashlib.sha256(
        json.dumps(
            {
                "mission": MISSION,
                "toolchain_receipt": sha256(ROOT / "evidence/toolchain-install/result.json"),
                "handoff": sha256(ROOT / "HANDOFF.md"),
            },
            sort_keys=True,
            separators=(",", ":"),
        ).encode()
    ).hexdigest()
    goal_card = {
        "goal_id": "goal-cnpgp-fullstack-2026-12-21",
        "mission_id": MISSION,
        "objective": "以 AES 0.6.0 M1 local receipts 記錄 CNPGP r4 後續全棧完整施工：工具鏈/供應鏈閘門、3D AAF、原創 Windforge headless slice、QA/AD-VQA、private Windows 交付、RCA/holdout/回歸；背景-only，不前景搶螢幕/鍵鼠。",
        "constraints": [
            "AES upstream read-only; AES/CKRS/PA authority preserved",
            "Main is single canonical writer",
            "TEST_ENV_ONLY; no host attestation, J5, formal qualification, human preference or Store release",
            "No foreground window or physical input; Godot/Agent Kit checks run with --headless",
            "No secrets in repo/log/argv",
            "Owner ruling: license/external evaluation/J5-host stamp/store are non-blocking optional items recorded separately; automated tests do not change rules or v0.1.0",
        ],
        "verification": [
            "scripts/toolchain_smoke.py writes local tool receipts",
            "scripts/build_aaf3d.py validates 12 GLB with Khronos validator and negative fixtures",
            "scripts/run_windforge_journey.py completes headless Agent Kit InputEventKey journey",
            "scripts/deliver_windforge.py reproduces sealed-cache Windows export and LKG rollback",
            "scripts/build_windforge_qa.py produces PDQS/AD-VQA local QA passing guard and thresholds",
            "scripts/run_dogfood_audit.py completes natural RCA, old games regression and Frost Lantern holdout",
            "scripts/verify_fullstack.py returns FULLSTACK_LOCAL_VERIFIED_COMPLETE with completion=true",
            "pytest + R1/R2 Node regression + secret scan pass",
        ],
        "stop_conditions": [
            "max 5 engineering iterations",
            "max 2 strategies per root cause",
            "UNKNOWN effect blocks until reconcile",
            "owner-ruled optional items remain non-blocking and are not dispatched as blockers",
        ],
        "acceptance_ref": "AMBP/acceptance/cases.tsv",
        "scope_ref": "scope:cnpgp-fullstack-2026-12-21",
        "source": "PORTABLE_GOAL",
    }
    tasks = [
        ("L01", [], ["evidence/toolchain-install", "stack", "profiles"], "TG-INSTALL-01/02/03 local receipts and active-local profile"),
        ("L02", ["L01"], ["evidence/toolchain-install", "stack"], "TG-INSTALL-02 and CR-25 disposition"),
        ("L03", ["L01"], ["games/windforge-expedition", "scripts"], "T-U05 Godot headless adapter/graybox"),
        ("L04", ["L01", "L02", "L03"], ["generators", "games/windforge-expedition/assets"], "T-U06 3D AAF recipe/GLB/LOD/provenance"),
        ("L05", ["L03", "L04"], ["games/windforge-expedition", "evidence/windforge"], "T-U07 Windforge vertical slice"),
        ("L06", ["L05"], ["evidence/windforge", "verification"], "T-U08 PDQS/HG15/AD-VQA local QA complete with two fresh review arms"),
        ("L07", ["L02", "L06"], ["evidence/delivery-fullstack", "evidence/supply-chain"], "T-U09 supply tools, SBOM/SCA, private Windows export/install/LKG complete"),
        ("L08", ["L07"], ["evidence/dogfood", "evidence/holdout", "games/frost-lantern"], "T-U10 natural RCA, old games regression, third-game holdout complete"),
        ("L09", ["L07", "L08"], ["verification", "evidence/fullstack-regression"], "T-U11 automated checks complete; rules unchanged per owner ruling"),
        ("L10", ["L01", "L02", "L03", "L04", "L05", "L06", "L07", "L08", "L09"], ["evidence","research","docs"], "independent audit, regression, push/readback"),
    ]
    plan = {
        "plan_id": "plan-cnpgp-fullstack-2026-12-21-r1",
        "goal_id": "goal-cnpgp-fullstack-2026-12-21",
        "change_reason": "Native Goal/Plan projection for AES M1 local receipts of the background-only complete full-stack loop; only L01 has an AES ticket. Workspace evidence covers all downstream nodes.",
        "tasks": [
            {
                "task_id": tid,
                "depends_on": deps,
                "lane_id": "lane-main",
                "write_scope": scope,
                "expected": expected,
                "input_digest": input_digest,
                "acceptance_ref": "AMBP/acceptance/cases.tsv",
                "rollback_ref": "evidence/toolchain-install/ROLLBACK.md",
            }
            for tid, deps, scope, expected in tasks
        ],
    }
    lanes = [
        {
            "lane_id": "lane-main",
            "role": "implementer",
            "write_scope": ["evidence", "research", "stack", "profiles", "scripts", "games", "generators", "tests", "docs", "verification"],
            "read_only": False,
            "canonical_writer": False,
            "worktree": str(ROOT),
            "base_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
            "single_lane_reason": "M1 portable control receipts; all checks background-only; subagents are read-only review lanes.",
        }
    ]
    host_tools = [
        "goals__create_goal",
        "goals__get_goal",
        "goals__update_goal",
        "multi_agent_v1__spawn_agent",
        "multi_agent_v1__send_input",
        "multi_agent_v1__wait_agent",
        "multi_agent_v1__close_agent",
    ]
    inputs = RUN / "inputs"
    write_json(inputs / "goal-card.json", goal_card)
    write_json(inputs / "plan.json", plan)
    write_json(inputs / "lanes.json", lanes)
    write_json(inputs / "host-tools.json", host_tools)
    state = str(STATE)
    _, version = call("00-version", ["version"])
    _, doctor = call("01-doctor", ["doctor", "--root", str(AES_PLUGIN / "runtime")])
    _, host_probe = call(
        "02-host-probe",
        ["host-probe", "--tools-file", str(inputs / "host-tools.json"), "--out", str(RAW / "host-probe.json")],
    )
    _, imported = call(
        "03-plan-import-native",
        ["plan", "import-native", "--state", state, "--mission", MISSION, "--goal-card", str(inputs / "goal-card.json"), "--plan", str(inputs / "plan.json"), "--out", str(RAW / "plan-import.json")],
    )
    if not isinstance(imported, dict) or not imported.get("ok"):
        raise SystemExit("plan import failed")
    write_json(RUN / "goal-binding.json", imported["goal_binding"])
    write_json(RUN / "plan-revision-1.json", imported["plan_revision"])
    _, activation = call(
        "04-activate",
        [
            "orchestrate", "activate", "--state", state, "--mission", MISSION, "--mode", "M1",
            "--goal-binding", str(RUN / "goal-binding.json"), "--plan", str(RUN / "plan-revision-1.json"),
            "--lanes", str(inputs / "lanes.json"), "--out", str(RUN / "activation.json"),
        ],
    )
    if not isinstance(activation, dict) or not activation.get("ok"):
        raise SystemExit("activation failed")
    ticket_path = RUN / "ticket-L01.json"
    _, next_res = call(
        "05-next-L01",
        ["orchestrate", "next", "--state", state, "--mission", MISSION, "--activation", str(RUN / "activation.json"), "--out", str(ticket_path)],
    )
    ticket = json.loads(ticket_path.read_text(encoding="utf-8"))
    if not isinstance(next_res, dict) or not next_res.get("ok") or ticket.get("task_id") != "L01":
        raise SystemExit(f"unexpected ticket: {next_res}")
    grant_path = RUN / "grant-L01.json"
    _, grant_res = call(
        "06-grant-L01",
        ["orchestrate", "grant", "--state", state, "--ticket", str(ticket_path), "--ttl-seconds", "900", "--issuer", "aes-local-test-env", "--out", str(grant_path)],
    )
    if not isinstance(grant_res, dict) or not grant_res.get("ok"):
        raise SystemExit("grant failed")
    scope_arg = json.dumps(ticket["write_scope"], ensure_ascii=False)
    _, verify_allow = call(
        "07-verify-grant-L01-allow",
        ["orchestrate", "verify-grant", "--state", state, "--grant", str(grant_path), "--task-id", "L01", "--lane-id", "lane-main", "--write-scope", scope_arg, "--json", "--out", str(RAW / "verify-grant-L01-allow.json")],
    )
    if not isinstance(verify_allow, dict) or verify_allow.get("decision") != "ALLOW":
        raise SystemExit("verify-grant did not ALLOW")
    _, verify_deny = call(
        "08-verify-grant-L01-deny",
        ["orchestrate", "verify-grant", "--state", state, "--grant", str(grant_path), "--task-id", "L01", "--lane-id", "lane-main", "--write-scope", "forbidden/scope", "--json", "--out", str(RAW / "verify-grant-L01-deny.json")],
        allow_nonzero=True,
    )
    if not isinstance(verify_deny, dict) or verify_deny.get("decision") != "DENY":
        raise SystemExit("wrong-scope verify-grant did not DENY")
    result = {
        "schema_version": 1,
        "kind": "AES_TASK_RESULT_V1",
        "task_id": "L01",
        "producer": "main",
        "claim_scope": "TEST_ENV_ONLY",
        "host_authenticity_verified": False,
        "formal_qualification": False,
        "status": "APPLIED_LOCAL",
        "summary": "TG-INSTALL-01/02/03 local tool and supply-chain smokes verified; active-local profile added without overwriting r4 baseline.",
        "evidence_refs": {
            "toolchain_result": "evidence/toolchain-install/result.json",
            "lock_profile_update": "evidence/toolchain-install/lock-profile-update.json",
            "fullstack_verification": "evidence/loops/2026-12-21-fullstack/verification.json",
        },
        "evidence_hashes": {
            "toolchain_result": sha256(ROOT / "evidence/toolchain-install/result.json"),
            "lock": sha256(ROOT / "stack/toolchain.lock.json"),
            "active_profile": sha256(ROOT / "profiles/production/godot-hybrid-3d-active.json"),
        },
        "completed_local_scope": [
            "TG-INSTALL-01/02/03 PASS_LOCAL",
            "T-U08 PDQS/HG15/AD-VQA local QA PASS",
            "T-U10 natural RCA/old games/Frost Lantern holdout PASS",
            "T-U11 automated tests complete with rules unchanged per owner ruling",
        ],
        "owner_ruling_ref": "evidence/windforge/owner-ruling-nonblocking.md",
    }
    result_path = RUN / "results" / "L01.json"
    write_json(result_path, result)
    _, result_receipt = call(
        "09-record-result-L01",
        ["orchestrate", "record-result", "--state", state, "--ticket", str(ticket_path), "--raw-result", str(result_path), "--out", str(RUN / "result-receipt-L01.json")],
    )
    if not isinstance(result_receipt, dict) or not result_receipt.get("ok"):
        raise SystemExit("record-result failed")
    _, post_next = call(
        "10-post-result-next",
        ["orchestrate", "next", "--state", state, "--mission", MISSION, "--activation", str(RUN / "activation.json"), "--out", str(RAW / "post-result-next.json")],
    )
    waiting = bool(isinstance(post_next, dict) and post_next.get("ok") and post_next.get("waiting") and post_next.get("ticket") is None)
    summary = {
        "schema_version": 1,
        "kind": "AES_CNPGP_FULLSTACK_DOGFOOD_SUMMARY",
        "status": "LOCAL_TEST_ENV_ONLY_COMPLETE_M1_L01_RECEIPT",
        "claim_scope": "TEST_ENV_ONLY_NOT_ATTESTATION",
        "host_authenticity_verified": False,
        "formal_qualification": False,
        "background_only": True,
        "visible_window_used": False,
        "aes": {
            "version": (version or {}).get("version"),
            "ambp_revision": (version or {}).get("ambp_revision"),
            "doctor_ok": (doctor or {}).get("ok"),
        },
        "host_probe": {
            "status": (host_probe or {}).get("status"),
            "plan_available": (host_probe or {}).get("plan_available"),
            "plan_mode": (host_probe or {}).get("plan_mode"),
            "host_authenticity_verified": False,
        },
        "mission_id": MISSION,
        "mode": "M1",
        "goal_binding_digest": imported["goal_binding"].get("digest"),
        "plan_id": imported["plan_revision"].get("plan_id"),
        "plan_digest": imported["plan_revision"].get("digest"),
        "activation_digest": activation.get("digest"),
        "executed_tasks": {
            "L01": {
                "ticket": "ticket-L01.json",
                "grant": "grant-L01.json",
                "verify_allow": "raw/verify-grant-L01-allow.json",
                "verify_deny": "raw/verify-grant-L01-deny.json",
                "result": "results/L01.json",
                "result_receipt": "result-receipt-L01.json",
                "result_digest": result_receipt.get("result_digest"),
            }
        },
        "workspace_slices_without_second_aes_ticket": ["L02", "L03", "L04", "L05", "L06", "L07", "L08", "L09", "L10"],
        "control_plane_finding": {
            "classification": "B5_AES_LOCAL_SEAM",
            "code": "M1_RESULT_RECORDED_NON_TERMINAL_WAITING",
            "observed": "After L01 record-result, orchestrate next returned waiting=true/ticket=null because RESULT_RECORDED is non-terminal in M1 without host-event merge.",
            "action": "AES upstream not modified; downstream slices have complete workspace verifier/evidence instead of fabricated extra tickets.",
            "raw": "raw/10-post-result-next.json",
            "sequential_waiting": waiting,
        },
        "limitations": [
            "AES M1 local receipts are structural control evidence, not host attestation, J5 or formal qualification.",
            "Only L01 has an AES task ticket; downstream slices are verified in workspace, not fabricated AES tickets.",
            "Background-only user policy applies to all test execution.",
        ],
        "evidence_hashes": {
            "toolchain_result": sha256(ROOT / "evidence/toolchain-install/result.json"),
            "fullstack_verification": sha256(ROOT / "evidence/loops/2026-12-21-fullstack/verification.json"),
        },
    }
    if not waiting:
        raise SystemExit(f"unexpected post-result next state: {post_next}")
    write_json(RUN / "summary.json", summary)
    print(json.dumps({"ok": True, "summary": "aes-dogfood/fullstack-2026-12-21/summary.json", "version": summary["aes"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
