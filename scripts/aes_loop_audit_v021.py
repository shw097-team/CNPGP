#!/usr/bin/env python3
"""Record real AES 0.9.0/r10 M1 local receipts for the v0.2.1 AES-fullstack audit loop.

Main is the only canonical writer.  Every AES command is executed through the
real plugin CLI; the SQLite state is never edited directly.  Outputs stay
TEST_ENV_ONLY local control receipts (no host attestation / J5 / formal claim).
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
AES_PLUGIN = Path(r"C:\Users\user\.codex\plugins\cache\created-by-me-remote\aes\0.10.0")
AES_CLI = AES_PLUGIN / "scripts" / "aes_cli.py"
CKRS_CLI = Path(r"C:\Users\user\.codex\plugins\cache\created-by-me-remote\ckrs\0.7.0\scripts\ckrs.py")
RUN = ROOT / "evidence" / "loops" / "2026-12-22-aes-fullstack-loop-v021"
RAW = RUN / "aes-raw"
STATE = RUN / "aes-state.db"
MISSION = "CNPGP-V021-AES-FULLSTACK-LOOP-2026-12-22"
EXECUTED_TASK = "A02"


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
        raise SystemExit(
            f"AES command failed: {name} exit={proc.returncode}\n{proc.stdout}\n{proc.stderr}"
        )
    return proc.returncode, parsed


def main() -> int:
    if STATE.exists():
        raise SystemExit(f"refusing to overwrite existing state: {STATE}")
    if not AES_CLI.is_file():
        raise SystemExit(f"AES CLI missing: {AES_CLI}")
    RUN.mkdir(parents=True, exist_ok=True)
    RAW.mkdir(parents=True, exist_ok=True)

    input_digest = hashlib.sha256(
        json.dumps(
            {
                "mission": MISSION,
                "handoff_sha256": sha256(ROOT / "HANDOFF.md"),
                "sources_sha256": sha256(ROOT / "AMBP/sources.json"),
                "bundle_sha256": sha256(ROOT / "AMBP/bundle/bundle.json"),
            },
            sort_keys=True,
            separators=(",", ":"),
        ).encode()
    ).hexdigest()

    goal_card = {
        "goal_id": "goal-cnpgp-v021-aes-fullstack-audit-2026-12-22",
        "mission_id": MISSION,
        "objective": (
            "以 AES 0.9.0/r10 M1 local receipts 記錄 CNPGP v0.2.1 的 AES 全棧 LOOP："
            "跨 session 讀取 v0.2.1 HANDOFF，以《CNPGP x AES_全域升級藍圖》為主角度，"
            "整合 v0.2.0 鑑定報告全部缺口與《CNPGP 藍圖外部工具整合_討論》，"
            "對 v0.2.1 進行需求覆蓋、工具選型防降級、破壞性負向測試、漂移與不可變稽核，"
            "對缺口做最小修補、回歸與驗收並上推證據。"
        ),
        "constraints": [
            "AES/CKRS/PA upstream read-only; no second scheduler, task store or fourth plugin",
            "Main is the single canonical writer; subagents are read-only audit/review lanes",
            "TEST_ENV_ONLY; no host attestation, J5, formal qualification, human preference or Store claim",
            "No foreground window or physical input; background/headless only",
            "No secrets in repo/log/argv; gated credentials read outside repo only",
            "v0.1.0/v0.2.0 tags/releases/assets and AMBP r4/r5/r6 archives immutable",
            "Owner ruling: license/external evaluation/J5-host stamp/store remain non-blocking optional",
        ],
        "verification": [
            "aes version/doctor and ckrs version/plugins receipts recorded",
            "four read-only audit lanes (requirements, tool coverage, destructive/negative, drift/immutability)",
            "independent verifiers and tests re-run after repair",
            "secret scan 0 findings and manifest rebuild",
            "remote readback of pushed main commit",
        ],
        "stop_conditions": [
            "max 5 engineering iterations",
            "max 2 strategies per root cause",
            "UNKNOWN effect blocks until reconcile",
            "owner-ruled optional items remain non-blocking and are not dispatched as blockers",
        ],
        "acceptance_ref": "AMBP/acceptance/cases.tsv",
        "scope_ref": "scope:cnpgp-v021-aes-fullstack-audit-2026-12-22",
        "source": "PORTABLE_GOAL",
    }

    tasks = [
        ("A00", [], ["evidence/loops/2026-12-22-aes-fullstack-loop-v021"], "Mount AES fullstack toolchain; version/doctor receipts"),
        ("A01", ["A00"], ["evidence/loops/2026-12-22-aes-fullstack-loop-v021"], "Cross-session read v0.2.1 HANDOFF and current truth snapshot"),
        ("A02", ["A01"], ["evidence/loops/2026-12-22-aes-fullstack-loop-v021"], "Parallel read-only audit lanes A-D: coverage, tool anti-downgrade, destructive/negative, drift/immutability"),
        ("A03", ["A02"], ["research/audit-v021-2026-12-22"], "RCA and gap classification"),
        ("A04", ["A03"], ["AMBP", "stack", "contracts", "scripts", "tests", "evidence/loops/2026-12-22-aes-fullstack-loop-v021"], "Repair confirmed gaps (docs drift, AMBP domain terms + real recompile, capability registry, pending EXE evidence)"),
        ("A05", ["A04"], ["evidence/loops/2026-12-22-aes-fullstack-loop-v021"], "Regression: pytest, Node, verifiers, secret scan, manifest"),
        ("A06", ["A05"], ["evidence/loops/2026-12-22-aes-fullstack-loop-v021"], "Independent review + acceptance"),
        ("A07", ["A06"], ["HANDOFF.md", "TASKS.md", "GOAL.md", "PLAN.md", "evidence/loops/2026-12-22-aes-fullstack-loop-v021"], "Commit, push, remote readback, handoff update"),
    ]
    plan = {
        "plan_id": "plan-cnpgp-v021-aes-fullstack-audit-2026-12-22-r1",
        "goal_id": "goal-cnpgp-v021-aes-fullstack-audit-2026-12-22",
        "change_reason": (
            "Native Goal/Plan projection for AES M1 local receipts of the v0.2.1 "
            "AES-fullstack audit/repair loop; only A02 is granted through the AES CLI, "
            "remaining nodes are workspace-orchestrated evidence slices."
        ),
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
            "write_scope": [
                "evidence", "research", "AMBP", "stack", "contracts", "scripts",
                "tests", "docs", "verification", "HANDOFF.md", "TASKS.md",
                "GOAL.md", "PLAN.md", "DELIVERY-MANIFEST.json",
            ],
            "read_only": False,
            "canonical_writer": False,
            "worktree": str(ROOT),
            "base_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
            "single_lane_reason": "M1 portable control receipts; subagents remain read-only audit/review lanes.",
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
    call("00-version", ["version"])
    call("01-doctor", ["doctor", "--root", str(AES_PLUGIN / "runtime")])
    call(
        "02-host-probe",
        ["host-probe", "--tools-file", str(inputs / "host-tools.json"), "--out", str(RAW / "host-probe.json")],
    )
    _, imported = call(
        "03-plan-import-native",
        [
            "plan", "import-native", "--state", state, "--mission", MISSION,
            "--goal-card", str(inputs / "goal-card.json"), "--plan", str(inputs / "plan.json"),
            "--out", str(RAW / "plan-import.json"),
        ],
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
    ticket_path = RUN / "ticket-A02.json"
    _, next_res = call(
        "05-next-A02",
        [
            "orchestrate", "next", "--state", state, "--mission", MISSION,
            "--activation", str(RUN / "activation.json"), "--out", str(ticket_path),
        ],
    )
    ticket = json.loads(ticket_path.read_text(encoding="utf-8"))
    if not isinstance(next_res, dict) or not next_res.get("ok") or ticket.get("task_id") != EXECUTED_TASK:
        raise SystemExit(f"unexpected ticket: {next_res}")
    grant_path = RUN / "grant-A02.json"
    _, grant_res = call(
        "06-grant-A02",
        [
            "orchestrate", "grant", "--state", state, "--ticket", str(ticket_path),
            "--ttl-seconds", "900", "--issuer", "aes-local-test-env", "--out", str(grant_path),
        ],
    )
    if not isinstance(grant_res, dict) or not grant_res.get("ok"):
        raise SystemExit("grant failed")
    scope_arg = json.dumps(ticket["write_scope"], ensure_ascii=False)
    _, verify_allow = call(
        "07-verify-grant-A02-allow",
        [
            "orchestrate", "verify-grant", "--state", state, "--grant", str(grant_path),
            "--task-id", EXECUTED_TASK, "--lane-id", "lane-main", "--write-scope", scope_arg,
            "--json", "--out", str(RAW / "verify-grant-A02-allow.json"),
        ],
    )
    if not isinstance(verify_allow, dict) or verify_allow.get("decision") != "ALLOW":
        raise SystemExit("verify-grant did not ALLOW")
    _, verify_deny = call(
        "08-verify-grant-A02-deny",
        [
            "orchestrate", "verify-grant", "--state", state, "--grant", str(grant_path),
            "--task-id", EXECUTED_TASK, "--lane-id", "lane-main",
            "--write-scope", '["AMBP/sources.json"]', "--json",
            "--out", str(RAW / "verify-grant-A02-deny.json"),
        ],
        allow_nonzero=True,
    )
    if not isinstance(verify_deny, dict) or verify_deny.get("decision") != "DENY":
        raise SystemExit(f"wrong-scope verify did not DENY: {verify_deny}")
    call(
        "09-record-result",
        [
            "orchestrate", "record-result", "--state", state, "--mission", MISSION,
            "--ticket", str(ticket_path), "--grant", str(grant_path),
            "--result", "A02 read-only audit lanes completed; see evidence/loops/2026-12-22-aes-fullstack-loop-v021/audit-lanes.json",
            "--out", str(RUN / "result-A02.json"),
        ],
    )
    summary = {
        "schema_version": 1,
        "kind": "CNPGP_AES_FULLSTACK_LOOP_M1_RECEIPTS",
        "mission_id": MISSION,
        "aes_version": "0.9.0",
        "aes_ambp_revision": "2026.12.21-r10",
        "claim_scope": "TEST_ENV_ONLY_LOCAL_CONTROL_RECEIPTS",
        "formal_qualification": False,
        "host_authenticity_verified": False,
        "executed_task": EXECUTED_TASK,
        "verify_allow": True,
        "verify_deny_wrong_scope": True,
        "receipts": {
            "goal_binding": "evidence/loops/2026-12-22-aes-fullstack-loop-v021/goal-binding.json",
            "plan_revision": "evidence/loops/2026-12-22-aes-fullstack-loop-v021/plan-revision-1.json",
            "activation": "evidence/loops/2026-12-22-aes-fullstack-loop-v021/activation.json",
            "ticket": "evidence/loops/2026-12-22-aes-fullstack-loop-v021/ticket-A02.json",
            "grant": "evidence/loops/2026-12-22-aes-fullstack-loop-v021/grant-A02.json",
            "result": "evidence/loops/2026-12-22-aes-fullstack-loop-v021/result-A02.json",
        },
        "state_db": "evidence/loops/2026-12-22-aes-fullstack-loop-v021/aes-state.db",
    }
    write_json(RUN / "summary.json", summary)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
