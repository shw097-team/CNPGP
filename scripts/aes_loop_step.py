#!/usr/bin/env python3
"""Advance one CNPGP v0.2.1 AES-fullstack-loop M1 node using the real AES CLI.

Usage: python -B scripts/aes_loop_step.py <task_id> <raw-result.json> [--next]
The ticket must already exist at evidence/loops/2026-12-22-aes-fullstack-loop-v021/ticket-<id>.json
(or ticket.json for the current node).  This only wraps the real AES CLI.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
AES_CLI = Path(r"C:\Users\user\.codex\plugins\cache\created-by-me-remote\aes\0.10.0\scripts\aes_cli.py")
RUN = ROOT / "evidence" / "loops" / "2026-12-22-aes-fullstack-loop-v021"
RAW = RUN / "aes-raw"
STATE = RUN / "aes-state.db"
MISSION = "CNPGP-V021-AES-FULLSTACK-LOOP-2026-12-22"


def call(name: str, args: list[str], *, allow_nonzero: bool = False):
    proc = subprocess.run(
        [sys.executable, "-B", str(AES_CLI), *args], cwd=ROOT, capture_output=True,
        text=True, encoding="utf-8", errors="replace", check=False,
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
        (RAW / f"{name}.json").write_text(json.dumps(parsed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if proc.returncode != 0 and not allow_nonzero:
        raise SystemExit(f"AES command failed: {name} exit={proc.returncode}\n{proc.stdout}\n{proc.stderr}")
    return parsed


def main() -> int:
    tid = sys.argv[1]
    result_path = Path(sys.argv[2]).resolve()
    ticket_path = RUN / f"ticket-{tid}.json"
    if not ticket_path.is_file():
        raise SystemExit(f"missing ticket: {ticket_path}")
    ticket = json.loads(ticket_path.read_text(encoding="utf-8"))
    if ticket.get("task_id") != tid:
        raise SystemExit(f"ticket task mismatch: {ticket.get('task_id')} != {tid}")
    grant_path = RUN / f"grant-{tid}.json"
    grant = call(f"{tid}-grant", [
        "orchestrate", "grant", "--state", str(STATE), "--ticket", str(ticket_path),
        "--ttl-seconds", "900", "--issuer", "aes-local-test-env", "--out", str(grant_path),
    ])
    if not isinstance(grant, dict) or not grant.get("ok"):
        raise SystemExit(f"grant failed: {grant}")
    allow = call(f"{tid}-verify-allow", [
        "orchestrate", "verify-grant", "--state", str(STATE), "--grant", str(grant_path),
        "--task-id", tid, "--lane-id", "lane-main",
        "--write-scope", json.dumps(ticket["write_scope"], ensure_ascii=False), "--json",
        "--out", str(RAW / f"{tid}-verify-allow.out.json"),
    ])
    if not isinstance(allow, dict) or allow.get("decision") != "ALLOW":
        raise SystemExit(f"verify-grant did not ALLOW: {allow}")
    deny = call(f"{tid}-verify-deny", [
        "orchestrate", "verify-grant", "--state", str(STATE), "--grant", str(grant_path),
        "--task-id", tid, "--lane-id", "lane-main",
        "--write-scope", json.dumps(["forbidden/outside-scope"], ensure_ascii=False), "--json",
        "--out", str(RAW / f"{tid}-verify-deny.out.json"),
    ], allow_nonzero=True)
    if not isinstance(deny, dict) or deny.get("decision") != "DENY":
        raise SystemExit(f"wrong-scope verify did not DENY: {deny}")
    receipt = call(f"{tid}-record-result", [
        "orchestrate", "record-result", "--state", str(STATE), "--ticket", str(ticket_path),
        "--raw-result", str(result_path), "--out", str(RUN / f"result-{tid}.json"),
    ])
    if not isinstance(receipt, dict) or receipt.get("ok") is not True:
        raise SystemExit(f"record-result failed: {receipt}")
    print(json.dumps({
        "task_id": tid, "grant_id": grant.get("grant_id") or grant.get("grant", {}).get("grant_id"),
        "allow": allow.get("decision"), "deny": deny.get("decision"),
        "result_receipt": str((RUN / f"result-{tid}.json").relative_to(ROOT)),
    }, ensure_ascii=False))
    if "--next" in sys.argv:
        out = RUN / "ticket-next.json"
        nxt = call(f"{tid}-next", [
            "orchestrate", "next", "--state", str(STATE), "--mission", MISSION,
            "--activation", str(RUN / "activation.json"), "--out", str(out),
        ])
        ticket2 = json.loads(out.read_text(encoding="utf-8")) if out.is_file() else None
        print(json.dumps({"next_ok": isinstance(nxt, dict) and nxt.get("ok"), "next_ticket": ticket2}, ensure_ascii=False)[:600])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
