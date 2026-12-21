#!/usr/bin/env python3
"""Run the local-limited AES 0.6.0 M1 control receipts for AMBP r4.

This script exercises the real AES CLI (plan import, activation, dispatch
ticket, grant, fresh verify-grant, record-result) for the five slices actually
implemented in this work package (T-U00..T-U04).  It never fabricates a
protected host attestation or claims M2/M3.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
AES_PLUGIN = Path(
    r"C:\Users\user\.codex\plugins\cache\aes-local\aes\0.6.0"
)
AES_CLI = AES_PLUGIN / "scripts" / "aes_cli.py"
RUN = ROOT / "aes-dogfood" / "ambp-r4"
RAW = RUN / "raw"
RESULTS = RUN / "results"
STATE = RUN / "state.db"
MISSION = "CNPGP-AMBP-R4-UPGRADE"
EXECUTED_TASKS = ["T-U00"]


def sha(path: Path) -> str | None:
    if not path.is_file():
        return None
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def write_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def parse_stdout(stdout: str):
    try:
        return json.loads(stdout)
    except json.JSONDecodeError:
        return None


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
    (RAW / f"{name}.stdout.txt").write_text(proc.stdout, encoding="utf-8", newline="\n")
    (RAW / f"{name}.stderr.txt").write_text(proc.stderr, encoding="utf-8", newline="\n")
    (RAW / f"{name}.exit.txt").write_text(str(proc.returncode) + "\n", encoding="utf-8", newline="\n")
    parsed = parse_stdout(proc.stdout)
    if parsed is not None:
        write_json(RAW / f"{name}.json", parsed)
    if proc.returncode != 0 and not allow_nonzero:
        raise SystemExit(
            f"AES command failed: {name} exit={proc.returncode}\n{proc.stdout}\n{proc.stderr}"
        )
    return proc.returncode, parsed


def task_result(task_id: str) -> dict:
    common = {
        "schema_version": 1,
        "kind": "AES_TASK_RESULT_V1",
        "task_id": task_id,
        "producer": "main",
        "claim_scope": "TEST_ENV_ONLY",
        "host_authenticity_verified": False,
        "formal_qualification": False,
    }
    if task_id == "T-U00":
        common.update(
            {
                "status": "APPLIED_LOCAL",
                "summary": "r3 archive validated; baseline source/tests/Node/Edge captured.",
                "evidence_refs": {
                    "archive_bundle": "AMBP/archive/bundle-2026.12.21-r3/bundle.json",
                    "baseline_summary": "evidence/ambp-upgrade-r4/baseline-summary.json",
                    "browser": "evidence/browser-r4/browser-report.json",
                    "verifier": "evidence/ambp-upgrade-r4/verification.json",
                },
                "evidence_hashes": {
                    "browser_report": sha(ROOT / "evidence/browser-r4/browser-report.json"),
                    "verifier": sha(ROOT / "evidence/ambp-upgrade-r4/verification.json"),
                },
            }
        )
    elif task_id == "T-U01":
        common.update(
            {
                "status": "APPLIED_LOCAL",
                "summary": "CAC r4 compatibility, toolchain lock hardened, provider registry projection added.",
                "evidence_hashes": {
                    "collaboration": sha(ROOT / "contracts/cac/collaboration.json"),
                    "toolchain_lock": sha(ROOT / "stack/toolchain.lock.json"),
                    "provider_registry": sha(ROOT / "stack/provider-registry.json"),
                },
            }
        )
    elif task_id == "T-U02":
        bundle = json.loads((ROOT / "AMBP/bundle/bundle.json").read_text(encoding="utf-8"))
        common.update(
            {
                "status": "APPLIED_LOCAL",
                "summary": "R22-R32/OIRP merged; true PA Bundle Compiler 0.3.5 bundle generated and CKRS audit passed.",
                "bundle_revision": bundle["revision"],
                "bundle_digest": bundle["bundle_digest"],
                "bundle_scope_state": bundle["scope_state"],
                "evidence_hashes": {
                    "verifier": sha(ROOT / "evidence/ambp-upgrade-r4/verification.json"),
                    "ckrs_report_audit": sha(ROOT / "research/ambp-upgrade-r4/report-audit.json"),
                },
            }
        )
    elif task_id == "T-U03":
        common.update(
            {
                "status": "APPLIED_LOCAL",
                "summary": "Acquisition/work-package/provider/PDQS/AD-VQA schemas and deny-unqualified tests added.",
                "evidence_hashes": {
                    "acquisition_schema": sha(ROOT / "contracts/domain/acquisition-decision.schema.json"),
                    "provider_schema": sha(ROOT / "contracts/domain/provider.schema.json"),
                    "pdqs_schema": sha(ROOT / "contracts/domain/pdqs-receipt.schema.json"),
                    "verifier": sha(ROOT / "evidence/ambp-upgrade-r4/verification.json"),
                },
            }
        )
    elif task_id == "T-U04":
        common.update(
            {
                "status": "APPLIED_LOCAL",
                "summary": "Godot Hybrid profile remains SELECTED_NOT_QUALIFIED; null lock/receipt; domain guard structure tested.",
                "evidence_hashes": {
                    "godot_profile": sha(ROOT / "profiles/production/godot-hybrid-3d.json"),
                    "toolchain_profiles": sha(ROOT / "profiles/toolchain-profiles.json"),
                    "domain_guard_pytest": sha(ROOT / "evidence/ambp-upgrade-r4/pytest-domain-guard.txt"),
                },
                "not_run": [
                    "T-U05 Godot adapter/graybox",
                    "T-U06 3D AAF assets",
                    "T-U07 Windforge",
                    "T-U08 PDQS native/GPU/audio",
                    "T-U09 delivery/store",
                    "T-U10 natural game/holdout",
                    "T-U11 protected CI",
                ],
            }
        )
    return common


def main() -> int:
    if not AES_CLI.is_file():
        raise SystemExit(f"AES CLI missing: {AES_CLI}")
    if STATE.exists():
        raise SystemExit(f"refusing to overwrite existing AES state: {STATE}")
    RUN.mkdir(parents=True, exist_ok=True)
    RAW.mkdir(parents=True, exist_ok=True)
    RESULTS.mkdir(parents=True, exist_ok=True)
    state = str(STATE)

    _, version = call("00-version", ["version"])
    _, doctor = call(
        "01-doctor",
        ["doctor", "--root", str(AES_PLUGIN / "runtime")],
    )
    # The current host tool surface has goal/subagent tools but no native Plan
    # tool. This negative probe is preserved to justify honest M1 activation.
    _, host_probe = call(
        "02-host-probe",
        [
            "host-probe",
            "--tools-file",
            str(RUN / "inputs" / "host-tools.json"),
            "--out",
            str(RAW / "host-probe.json"),
        ],
    )
    _, imported = call(
        "03-plan-import-native",
        [
            "plan",
            "import-native",
            "--state",
            state,
            "--mission",
            MISSION,
            "--goal-card",
            str(RUN / "inputs" / "goal-card.json"),
            "--plan",
            str(RUN / "inputs" / "plan.json"),
            "--out",
            str(RAW / "plan-import.json"),
        ],
    )
    if not isinstance(imported, dict) or not imported.get("ok"):
        raise SystemExit("plan import-native did not return ok")
    write_json(RUN / "goal-binding.json", imported["goal_binding"])
    write_json(RUN / "plan-revision-1.json", imported["plan_revision"])
    _, activation = call(
        "04-activate",
        [
            "orchestrate",
            "activate",
            "--state",
            state,
            "--mission",
            MISSION,
            "--mode",
            "M1",
            "--goal-binding",
            str(RUN / "goal-binding.json"),
            "--plan",
            str(RUN / "plan-revision-1.json"),
            "--lanes",
            str(RUN / "inputs" / "lanes.json"),
            "--out",
            str(RUN / "activation.json"),
        ],
    )
    if not isinstance(activation, dict) or not activation.get("ok"):
        raise SystemExit("activation did not return ok")
    activation_receipt = json.loads((RUN / "activation.json").read_text(encoding="utf-8"))

    tasks_summary = {}
    for index, task_id in enumerate(EXECUTED_TASKS, start=1):
        prefix = f"{index + 4:02d}-{task_id}"
        ticket_path = RUN / f"ticket-{task_id}.json"
        grant_path = RUN / f"grant-{task_id}.json"
        _, next_res = call(
            f"{prefix}-next",
            [
                "orchestrate",
                "next",
                "--state",
                state,
                "--mission",
                MISSION,
                "--activation",
                str(RUN / "activation.json"),
                "--out",
                str(ticket_path),
            ],
        )
        if not isinstance(next_res, dict) or not next_res.get("ok"):
            raise SystemExit(f"next ticket failed for {task_id}: {next_res}")
        ticket = json.loads(ticket_path.read_text(encoding="utf-8"))
        if ticket.get("task_id") != task_id:
            raise SystemExit(
                f"expected ticket for {task_id}, got {ticket.get('task_id')}"
            )
        _, grant_res = call(
            f"{prefix}-grant",
            [
                "orchestrate",
                "grant",
                "--state",
                state,
                "--ticket",
                str(ticket_path),
                "--ttl-seconds",
                "900",
                "--issuer",
                "aes-local-test-env",
                "--out",
                str(grant_path),
            ],
        )
        if not isinstance(grant_res, dict) or not grant_res.get("ok"):
            raise SystemExit(f"grant failed for {task_id}: {grant_res}")
        scope_arg = json.dumps(ticket["write_scope"], ensure_ascii=False)
        _, verify = call(
            f"{prefix}-verify-grant-allow",
            [
                "orchestrate",
                "verify-grant",
                "--state",
                state,
                "--grant",
                str(grant_path),
                "--task-id",
                task_id,
                "--lane-id",
                "lane-main",
                "--write-scope",
                scope_arg,
                "--json",
                "--out",
                str(RAW / f"verify-grant-{task_id}-allow.json"),
            ],
        )
        if not isinstance(verify, dict) or verify.get("decision") != "ALLOW":
            raise SystemExit(f"verify-grant not ALLOW for {task_id}: {verify}")

        # A deliberate wrong-scope negative verification after ALLOW; this must
        # return DENY/exit 2 and never mutate state.
        _, verify_deny = call(
            f"{prefix}-verify-grant-deny",
            [
                "orchestrate",
                "verify-grant",
                "--state",
                state,
                "--grant",
                str(grant_path),
                "--task-id",
                task_id,
                "--lane-id",
                "lane-main",
                "--write-scope",
                "forbidden/scope",
                "--json",
                "--out",
                str(RAW / f"verify-grant-{task_id}-deny.json"),
            ],
            allow_nonzero=True,
        )
        if not isinstance(verify_deny, dict) or verify_deny.get("decision") != "DENY":
            raise SystemExit(f"wrong-scope verify-grant did not DENY for {task_id}: {verify_deny}")

        result_path = RESULTS / f"{task_id}.json"
        write_json(result_path, task_result(task_id))
        receipt_path = RUN / f"result-receipt-{task_id}.json"
        _, result_receipt = call(
            f"{prefix}-record-result",
            [
                "orchestrate",
                "record-result",
                "--state",
                state,
                "--ticket",
                str(ticket_path),
                "--raw-result",
                str(result_path),
                "--out",
                str(receipt_path),
            ],
        )
        if not isinstance(result_receipt, dict) or not result_receipt.get("ok"):
            raise SystemExit(f"record-result failed for {task_id}: {result_receipt}")
        tasks_summary[task_id] = {
            "ticket": f"ticket-{task_id}.json",
            "grant": f"grant-{task_id}.json",
            "verify_allow": f"raw/verify-grant-{task_id}-allow.json",
            "verify_deny": f"raw/verify-grant-{task_id}-deny.json",
            "result": f"results/{task_id}.json",
            "result_receipt": f"result-receipt-{task_id}.json",
            "result_digest": result_receipt.get("result_digest"),
        }

    # Probe the next dependency edge after RESULT_RECORDED. AES 0.6 treats
    # RESULT_RECORDED as non-terminal and offers no host-event/delegation merge
    # path in M1 without native host events, so the observed WAITING is kept as
    # a control-plane seam finding rather than bypassed or hidden.
    _, post_result_next = call(
        "06-post-result-next",
        [
            "orchestrate",
            "next",
            "--state",
            state,
            "--mission",
            MISSION,
            "--activation",
            str(RUN / "activation.json"),
            "--out",
            str(RAW / "post-result-next.json"),
        ],
    )
    sequential_waiting = bool(
        isinstance(post_result_next, dict)
        and post_result_next.get("ok") is True
        and post_result_next.get("waiting") is True
        and post_result_next.get("ticket") is None
    )
    if not sequential_waiting:
        raise SystemExit(f"unexpected post-result next state: {post_result_next}")

    bundle = json.loads((ROOT / "AMBP/bundle/bundle.json").read_text(encoding="utf-8"))
    summary = {
        "schema_version": 1,
        "kind": "AES_CNPGP_AMBP_R4_DOGFOOD_SUMMARY",
        "status": "LOCAL_TEST_ENV_ONLY_COMPLETE_FOR_EXECUTED_SLICES",
        "claim_ceiling": "TEST_ENV_ONLY_NOT_ATTESTATION",
        "host_authenticity_verified": False,
        "formal_qualification": False,
        "aes": {
            "version": (version or {}).get("version"),
            "ambp_revision": (version or {}).get("ambp_revision"),
            "doctor_ok": (doctor or {}).get("ok"),
        },
        "host_probe": {
            "status": (host_probe or {}).get("status"),
            "missing": (host_probe or {}).get("missing"),
            "plan_available": (host_probe or {}).get("plan_available"),
            "plan_mode": (host_probe or {}).get("plan_mode"),
            "portable_plan_fallback": (host_probe or {}).get("portable_plan_fallback"),
            "why_m1": "Caller-supplied host tool surface exposes goal/subagent groups, but no native Plan tool (plan_available=false, portable fallback) and no protected host attestation; multi-lane worktree isolation was not used. Honest M1 single-lane local control receipts are recorded instead of an M2/M3 strict claim.",
        },
        "mission_id": MISSION,
        "mode": "M1",
        "goal_binding_digest": imported["goal_binding"].get("digest"),
        "goal_key": imported["goal_binding"].get("goal_key"),
        "plan_id": imported["plan_revision"].get("plan_id"),
        "plan_revision": imported["plan_revision"].get("revision"),
        "plan_digest": imported["plan_revision"].get("digest"),
        "activation_id": activation_receipt.get("activation_id"),
        "activation_digest": activation_receipt.get("digest"),
        "executed_tasks": tasks_summary,
        "workspace_slices_without_second_aes_ticket": ["T-U01", "T-U02", "T-U03", "T-U04"],
        "not_run_tasks": ["T-U05", "T-U06", "T-U07", "T-U08", "T-U09", "T-U10", "T-U11"],
        "control_plane_finding": {
            "classification": "B5_AES_LOCAL_SEAM",
            "code": "M1_RESULT_RECORDED_NON_TERMINAL_WAITING",
            "observed": "After T-U00 record-result, orchestrate next returned ok=true, waiting=true, ticket=null. task_results.status=RESULT_RECORDED is not in terminal {APPLIED,MERGED,ACCEPTED}; the M1 path has no host-event delegation/merge transition available.",
            "action": "AES upstream was not modified. T-U00 receipt is preserved; workspace slices T-U01..T-U04 are verified by local tests/verifier but are not claimed as AES task tickets. Handoff to AES authority for seam examination.",
            "raw": "raw/06-post-result-next.json",
        },
        "ambp": {
            "revision": bundle.get("revision"),
            "scope_state": bundle.get("scope_state"),
            "bundle_digest": bundle.get("bundle_digest"),
        },
        "limitations": [
            "AES CLI receipts are local structural control evidence, not independent host attestation, PA-ASES J5, or formal qualification.",
            "M1 single-lane was used because no native Plan tool/protected host attestation was available; three read-only native subagents are documented separately and are not claimed as AES-attested worktrees.",
            "Only T-U00 has an AES task receipt; T-U01..T-U04 are implemented and locally verified in the workspace but are not represented by separate AES tickets because of the observed M1 RESULT_RECORDED waiting seam; T-U05..T-U11 remain future NOT_RUN construction obligations.",
            "The wrong-scope DENY drill is a local negative verification, not an external incident.",
        ],
        "evidence_hashes": {
            "version": sha(RAW / "00-version.json"),
            "doctor": sha(RAW / "01-doctor.json"),
            "host_probe": sha(RAW / "host-probe.json"),
            "activation": sha(RUN / "activation.json"),
            "verifier": sha(ROOT / "evidence/ambp-upgrade-r4/verification.json"),
            "browser_report": sha(ROOT / "evidence/browser-r4/browser-report.json"),
        },
    }
    write_json(RUN / "summary.json", summary)
    print(json.dumps({"ok": True, "summary": str(RUN / "summary.json"), **summary["aes"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
