#!/usr/bin/env python3
"""Per-node single-task M1 AES missions for the v0.2.1 AES-fullstack audit loop.

Mirrors the established CNPGP pattern (one M1 single-task mission per work
package) because AES M1 `next` returns waiting after one recorded result.
Only wraps the real AES CLI; state is never edited directly.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
AES_CLI = Path(r"C:\Users\user\.codex\plugins\cache\created-by-me-remote\aes\0.10.0\scripts\aes_cli.py")
RUN = ROOT / "evidence" / "loops" / "2026-12-22-aes-fullstack-loop-v021"
WP_ROOT = RUN / "aes-wp"


def call(wdir: Path, raw: Path, name: str, args: list[str], *, allow_nonzero: bool = False):
    proc = subprocess.run(
        [sys.executable, "-B", str(AES_CLI), *args], cwd=ROOT, capture_output=True,
        text=True, encoding="utf-8", errors="replace", check=False,
    )
    raw.mkdir(parents=True, exist_ok=True)
    (raw / f"{name}.stdout.txt").write_text(proc.stdout, encoding="utf-8")
    (raw / f"{name}.stderr.txt").write_text(proc.stderr, encoding="utf-8")
    (raw / f"{name}.exit.txt").write_text(str(proc.returncode) + "\n", encoding="utf-8")
    try:
        parsed = json.loads(proc.stdout)
    except Exception:
        parsed = None
    if parsed is not None:
        (raw / f"{name}.json").write_text(json.dumps(parsed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if proc.returncode != 0 and not allow_nonzero:
        raise SystemExit(f"AES command failed: {name} exit={proc.returncode}\n{proc.stdout}\n{proc.stderr}")
    return parsed


def main() -> int:
    tid = sys.argv[1]
    if len(sys.argv) < 3:
        raise SystemExit("usage: aes_loop_wp.py <task_id> [--begin|--finish <raw-result.json>]")
    mode = sys.argv[2]
    wdir = WP_ROOT / tid
    raw = wdir / "raw"
    state = wdir / "state.db"
    mission = f"CNPGP-V021-AES-LOOP-{tid}-2026-12-22"
    ticket_path = wdir / "ticket.json"
    grant_path = wdir / "grant.json"
    if mode == "--begin":
        if state.exists():
            raise SystemExit(f"state exists: {state}")
        spec = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))
        wdir.mkdir(parents=True, exist_ok=True)
        raw.mkdir(parents=True, exist_ok=True)
        input_digest = hashlib.sha256(
            json.dumps({"mission": mission, "task": tid, "spec": spec}, sort_keys=True, separators=(",", ":")).encode()
        ).hexdigest()
        goal_card = {
            "goal_id": f"goal-cnpgp-v021-loop-{tid.lower()}-2026-12-22",
            "mission_id": mission,
            "objective": spec["objective"],
            "constraints": [
                "Main single canonical writer; read-only subagent audit lanes",
                "TEST_ENV_ONLY local control receipts; no host/J5/formal/human/Store claim",
                "No secrets in repo/log/argv; no history rewrite",
            ],
            "verification": spec.get("verification", ["evidence file hashes and verifier receipts"]),
            "stop_conditions": ["max 5 iterations", "max 2 strategies per root cause"],
            "acceptance_ref": "AMBP/acceptance/cases.tsv",
            "scope_ref": f"scope:cnpgp-v021-aes-loop:{tid}",
            "source": "PORTABLE_GOAL",
        }
        plan = {
            "plan_id": f"plan-cnpgp-v021-loop-{tid.lower()}-2026-12-22",
            "goal_id": goal_card["goal_id"],
            "change_reason": "Single-task M1 mission for this audit-loop node (AES M1 next is single-ticket).",
            "tasks": [{
                "task_id": tid,
                "depends_on": [],
                "lane_id": "lane-main",
                "write_scope": spec["scope"],
                "expected": spec["expected"],
                "input_digest": input_digest,
                "acceptance_ref": "AMBP/acceptance/cases.tsv",
                "rollback_ref": "evidence/toolchain-install/ROLLBACK.md",
            }],
        }
        lanes = [{
            "lane_id": "lane-main", "role": "implementer", "write_scope": spec["scope"],
            "read_only": False, "canonical_writer": False, "worktree": str(ROOT),
            "base_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
            "single_lane_reason": "M1 local control receipt for this audit node; subagents read-only.",
        }]
        (wdir / "goal-card.json").write_text(json.dumps(goal_card, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        (wdir / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        (wdir / "lanes.json").write_text(json.dumps(lanes, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        call(wdir, raw, "00-version", ["version"])
        imported = call(wdir, raw, "01-plan-import-native", [
            "plan", "import-native", "--state", str(state), "--mission", mission,
            "--goal-card", str(wdir / "goal-card.json"), "--plan", str(wdir / "plan.json"),
            "--out", str(raw / "plan-import.json"),
        ])
        if not isinstance(imported, dict) or not imported.get("ok"):
            raise SystemExit(f"plan import failed: {imported}")
        (wdir / "goal-binding.json").write_text(json.dumps(imported["goal_binding"], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        (wdir / "plan-revision-1.json").write_text(json.dumps(imported["plan_revision"], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        activation = call(wdir, raw, "02-activate", [
            "orchestrate", "activate", "--state", str(state), "--mission", mission, "--mode", "M1",
            "--goal-binding", str(wdir / "goal-binding.json"), "--plan", str(wdir / "plan-revision-1.json"),
            "--lanes", str(wdir / "lanes.json"), "--out", str(wdir / "activation.json"),
        ])
        if not isinstance(activation, dict) or not activation.get("ok"):
            raise SystemExit(f"activation failed: {activation}")
        nxt = call(wdir, raw, "03-next", [
            "orchestrate", "next", "--state", str(state), "--mission", mission,
            "--activation", str(wdir / "activation.json"), "--out", str(ticket_path),
        ])
        ticket = json.loads(ticket_path.read_text(encoding="utf-8"))
        if not isinstance(nxt, dict) or not nxt.get("ok") or ticket.get("task_id") != tid:
            raise SystemExit(f"unexpected ticket: {nxt}")
        grant = call(wdir, raw, "04-grant", [
            "orchestrate", "grant", "--state", str(state), "--ticket", str(ticket_path),
            "--ttl-seconds", "900", "--issuer", "aes-local-test-env", "--out", str(grant_path),
        ])
        if not isinstance(grant, dict) or not grant.get("ok"):
            raise SystemExit(f"grant failed: {grant}")
        allow = call(wdir, raw, "05-verify-allow", [
            "orchestrate", "verify-grant", "--state", str(state), "--grant", str(grant_path),
            "--task-id", tid, "--lane-id", "lane-main",
            "--write-scope", json.dumps(ticket["write_scope"], ensure_ascii=False), "--json",
            "--out", str(wdir / "verify-grant-allow.json"),
        ])
        deny = call(wdir, raw, "06-verify-deny", [
            "orchestrate", "verify-grant", "--state", str(state), "--grant", str(grant_path),
            "--task-id", tid, "--lane-id", "lane-main",
            "--write-scope", json.dumps(["forbidden/outside-scope"], ensure_ascii=False), "--json",
            "--out", str(wdir / "verify-grant-deny.json"),
        ], allow_nonzero=True)
        if allow.get("decision") != "ALLOW" or deny.get("decision") != "DENY":
            raise SystemExit("verify-grant allow/deny unexpected")
        print(json.dumps({"task": tid, "begun": True, "ticket_id": ticket["ticket_id"]}, ensure_ascii=False))
        return 0
    if mode == "--finish":
        result_path = Path(sys.argv[3]).resolve()
        receipt = call(wdir, raw, "07-record-result", [
            "orchestrate", "record-result", "--state", str(state), "--ticket", str(ticket_path),
            "--raw-result", str(result_path), "--out", str(wdir / "result-receipt.json"),
        ])
        if not isinstance(receipt, dict) or receipt.get("ok") is not True:
            raise SystemExit(f"record-result failed: {receipt}")
        ticket = json.loads(ticket_path.read_text(encoding="utf-8"))
        grant = json.loads(grant_path.read_text(encoding="utf-8"))
        allow = json.loads((wdir / "verify-grant-allow.json").read_text(encoding="utf-8"))
        deny = json.loads((wdir / "verify-grant-deny.json").read_text(encoding="utf-8"))
        finished = {
            "schema_version": 1, "kind": "CNPGP_AES_LOOP_WP_COMPLETE", "task_id": tid,
            "aes": "0.9.0/r10", "claim_scope": "TEST_ENV_ONLY_LOCAL_CONTROL_RECEIPTS",
            "formal_qualification": False, "host_authenticity_verified": False,
            "mission_id": mission, "ticket_id": ticket["ticket_id"],
            "grant_id": (grant.get("grant") or grant).get("grant_id") or grant.get("grant_id"),
            "verify_allow": allow.get("decision") == "ALLOW",
            "verify_deny_wrong_scope": deny.get("decision") == "DENY",
            "result_receipt_ref": f"evidence/loops/2026-12-22-aes-fullstack-loop-v021/aes-wp/{tid}/result-receipt.json",
        }
        (wdir / "finished.json").write_text(json.dumps(finished, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(finished, ensure_ascii=False))
        return 0
    raise SystemExit("unknown mode")


if __name__ == "__main__":
    raise SystemExit(main())
