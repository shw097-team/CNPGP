#!/usr/bin/env python3
"""Real per-Work-Package AES 0.11.0 control receipts (R8).

Each work package is a single-task M1 mission in one shared AES SQLite state.
The script uses the actual installed AES CLI, never edits the AES DB directly,
and records ticket, grant, verify-grant ALLOW, wrong-scope DENY, and result.

Claim ceiling: TEST_ENV_ONLY_LOCAL_CONTROL_RECEIPTS; not host attestation,
J5, or formal qualification.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
AES_CLI = Path(r"C:\Users\user\.codex\plugins\cache\aes-local\aes\0.11.0\scripts\aes_cli.py")
RUN = ROOT / "evidence" / "r8" / "aes"
STATE = RUN / "state.db"
WPS = RUN / "wps"
RAW = RUN / "raw"

WP_SPECS: dict[str, dict[str, Any]] = {
    "F02": {
        "title": "AMBP r6 full landing architecture, sources, OIRP, bundle and current truth",
        "scope": [
            "AMBP/sources.json", "AMBP/OIRP-ATOMS.jsonl", "AMBP/OIRP-COVERAGE.json",
            "AMBP/OIRP-CR-OPEN.md", "AMBP/bundle", "AMBP/current", "AMBP/r6",
            "AMBP/README.md", "AMBP/MASTER-BLUEPRINT.md", "AMBP/HANDOFF-AMBP-R6.md",
            "AMBP/OWNER-AUTHORIZATION-2026-12-21-AMBP-R6.md",
            "AMBP/archive/bundle-2026.12.21-r5", "AMBP/archive/r5-metadata-2026.12.21",
            "AMBP/archive/sources-2026.12.21-r5.json", "AMBP/machine",
            "scripts/build_ambp_r6.py", "scripts/verify_ambp_upgrade.py",
            "tests/test_ambp_r6.py",
        ],
        "expected": "True Compiler 0.4.0 r6 bundle with full-landing requirements/cases/DAG/OIRP and current status; historical r4/r5 immutable",
    },
    "F03": {
        "title": "Core runtime: SBB gate, per-WP control, unattended loop, QA semantics and RCA routing",
        "scope": [
            "src/cnpgp", "contracts/domain", "scripts/full_landing_runtime.py",
            "scripts/ambp_full_landing_guard.py", "scripts/aes_per_wp.py",
            "tests/test_full_landing_runtime.py", "tests/test_ambp_full_landing_guard.py",
        ],
        "expected": "Executable fail-closed runtime guards with positive/negative tests and real CLI receipts",
    },
    "F04": {
        "title": "Windforge complete action-workshop core loop and 30+ prereg cases",
        "scope": [
            "games/windforge-expedition", "generators/blender/aaf3d_generator.py",
            "generators/recipes/windforge-aaf3d-v1.json", "scripts/build_aaf3d.py",
            "scripts/run_windforge_journey.py", "scripts/deliver_windforge.py",
            "evidence/windforge", "evidence/assets-3d", "evidence/delivery-fullstack",
        ],
        "expected": "Playable workshop-explore-gather-repair-combat-boss-extract loop, save/load, death/retry and 30+ exact prereg cases",
    },
    "F05": {
        "title": "Background-only real rendered capture harness",
        "scope": [
            "scripts/render_capture.py", "scripts/run_rendered_journey.py",
            "scripts/capture_window_audit.py", "evidence/render-capture",
            "evidence/full-landing-2026-12-21/render-capture",
        ],
        "expected": "Hidden offscreen GPU frame capture with no foreground window/physical input, draw_calls>0, audio/timing/process audit",
    },
    "F06": {
        "title": "Dual art profile pipeline, Reference Pack, Golden Art Library and per-layer AD-VQA",
        "scope": [
            "games/windforge-expedition/scripts/art_direction.gd", "games/windforge-expedition/shaders",
            "games/windforge-expedition/scripts/main.gd", "generators/reference-pack",
            "evidence/art-direction", "evidence/golden-art", "evidence/windforge/renders",
            "scripts/build_art_direction.py", "scripts/verify_dual_art.py",
            "verification/ART-DIRECTION.md",
        ],
        "expected": "Painted Frontier and Inked Myth profiles switchable in one build with Golden Art Library, original references and real rendered frame AD-VQA",
    },
    "F07": {
        "title": "Toolchain/SBB runtime and AES 0.9 per-WP E2E",
        "scope": [
            "stack", "profiles", "contracts/cac", "scripts/aes_per_wp.py",
            "scripts/build_toolchain_adjudication.py", "scripts/verify_toolchain_install_adjudication.py",
            "evidence/sbb-runtime", "evidence/aes-per-wp", "evidence/full-landing-2026-12-21/aes",
            "evidence/toolchain-install",
        ],
        "expected": "Provider/SBB decisions enforced before effects; every work package has real AES ticket, grant, verify-grant ALLOW/DENY and result",
    },
    "F08": {
        "title": "Full QA evidence reconstruction: PDQS 60, HG15, AD-VQA and independent local review",
        "scope": [
            "scripts/build_windforge_qa.py", "scripts/build_full_landing_qa.py",
            "scripts/cnpgp_domain_guard.py", "scripts/verify_fullstack.py",
            "scripts/build_windforge_qa.py", "evidence/windforge/qa", "evidence/windforge/pdqs",
            "evidence/windforge/ad-vqa", "evidence/full-landing-2026-12-21/qa",
            "tests/test_qa_semantics.py",
        ],
        "expected": "Semantically coherent 60 criteria / 15 gates / AD-VQA receipts tied to real execution raw and fresh local review",
    },
    "F09": {
        "title": "Destructive gap tests, regression, coverage, drift and governance verification",
        "scope": [
            "tests", "verification", "evidence/full-landing-2026-12-21", "research/full-landing-2026-12-21-r1",
            "scripts/verify_full_landing.py", "scripts/secret_scan.py",
        ],
        "expected": "All positive/negative/property/GUT/Node/verifier gates pass; current truth has no unfinished target gap",
    },
    "F10": {
        "title": "Delivery build, manifest, release verifier, docs, handoff and remote readback",
        "scope": [
            "dist", "plugin-dist", "DELIVERY-MANIFEST.json", "README.md", "AGENTS.md",
            "HANDOFF.md", "GOAL.md", "PLAN.md", "TASKS.md", "docs", "verification",
            "scripts/build_dist.py", "scripts/build_delivery_manifest.py", "scripts/verify_release.py",
            "evidence/full-landing-2026-12-21/delivery", "evidence/full-landing-2026-12-21/remote-readback.json",
        ],
        "expected": "Rebuilt dist/plugin-dist/manifest, docs/handoff synchronized, secret scan 0, commit/push/remote readback",
    },
}


for _spec in WP_SPECS.values():
    for _extra in ("AMBP/r8", "evidence/r8", "scripts/run_r8_cases.py",
                   "AMBP/OWNER-AUTHORIZATION-2026-12-23-AMBP-R8.md"):
        if _extra not in _spec["scope"]:
            _spec["scope"].append(_extra)


def write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def call(name: str, args: list[str], *, allow_nonzero: bool = False) -> tuple[int, Any]:
    RAW.mkdir(parents=True, exist_ok=True)
    proc = subprocess.run(
        [sys.executable, "-B", str(AES_CLI), *args],
        cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace", check=False,
    )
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


def mission_id(wp: str) -> str:
    return f"CNPGP-R8-FULLSTACK-2026-12-23-{wp}"


def start_one(wp: str) -> dict[str, Any]:
    spec = WP_SPECS[wp]
    if not AES_CLI.is_file():
        raise SystemExit(f"missing AES CLI: {AES_CLI}")
    wdir = WPS / wp
    wdir.mkdir(parents=True, exist_ok=True)
    mission = mission_id(wp)
    mid = mission.lower()
    goal_card = {
        "goal_id": f"goal-{mid}",
        "mission_id": mission,
        "objective": f"{spec['title']} — {spec['expected']}",
        "constraints": [
            "Main is single canonical writer; subagents read-only review only",
            "no fourth plugin, second scheduler, task store or writable Goal/Plan",
            "TEST_ENV_ONLY_LOCAL_CONTROL_RECEIPTS; no host attestation/J5/formal qualification",
            "background-only; no foreground window and no physical keyboard/mouse capture",
            "preserve v0.1.0/v0.2.0 tags, Release assets and AMBP archive bytes",
        ],
        "verification": [
            "real AES plan/activation/ticket/grant/verify-grant ALLOW and wrong-scope DENY",
            "actual runtime/tests/evidence under declared write scope",
            "fresh verifier and repo evidence manifest after completion",
        ],
        "stop_conditions": [
            "wrong scope, expired or replay grant -> DENY zero mutation",
            "same root cause max 2 strategies; engineering iterations max 5",
            "UNKNOWN effect reconciles before any retry",
        ],
        "acceptance_ref": "verification/AMBP-R8-ACCEPTANCE.md",
        "scope_ref": f"scope:cnpgp-r8-fullstack-2026-12-23:{wp}",
        "source": "PORTABLE_GOAL",
    }
    input_digest = hashlib.sha256(json.dumps({
        "mission": mission, "scope": spec["scope"], "expected": spec["expected"],
        "aes": "0.11.0/r12",
    }, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    plan = {
        "plan_id": f"plan-{mid}",
        "goal_id": goal_card["goal_id"],
        "mission_id": mission,
        "change_reason": "Per-work-package single-task M1 mission; downstream WP are separate missions rather than fake umbrella tickets.",
        "tasks": [{
            "task_id": wp,
            "depends_on": [],
            "lane_id": f"lane-main-{wp}",
            "write_scope": spec["scope"],
            "expected": spec["expected"],
            "input_digest": input_digest,
            "acceptance_ref": "verification/AMBP-R8-ACCEPTANCE.md",
            "rollback_ref": "AMBP/HANDOFF-AMBP-R6.md",
        }],
    }
    lanes = [{
        "lane_id": f"lane-main-{wp}",
        "role": "implementer",
        "write_scope": spec["scope"],
        "read_only": False,
        "canonical_writer": False,
        "worktree": str(ROOT),
        "base_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "single_lane_reason": "Single Main writer for this work package; all child lanes are read-only research/review.",
    }]
    write_json(wdir / "goal-card.json", goal_card)
    write_json(wdir / "plan.json", plan)
    write_json(wdir / "lanes.json", lanes)
    _, imported = call(f"{wp}-import", [
        "plan", "import-native", "--state", str(STATE), "--mission", mission,
        "--goal-card", str(wdir / "goal-card.json"), "--plan", str(wdir / "plan.json"),
        "--goal-key", hashlib.sha256(mid.encode()).hexdigest(),
        "--out", str(wdir / "plan-import.json"),
    ])
    if not isinstance(imported, dict) or imported.get("ok") is not True:
        raise SystemExit(f"plan import failed for {wp}: {imported}")
    write_json(wdir / "goal-binding.json", imported["goal_binding"])
    write_json(wdir / "plan-revision-1.json", imported["plan_revision"])
    _, activation = call(f"{wp}-activate", [
        "orchestrate", "activate", "--state", str(STATE), "--mission", mission, "--mode", "M1",
        "--goal-binding", str(wdir / "goal-binding.json"), "--plan", str(wdir / "plan-revision-1.json"),
        "--lanes", str(wdir / "lanes.json"), "--out", str(wdir / "activation.json"),
    ])
    if not isinstance(activation, dict) or activation.get("ok") is not True:
        raise SystemExit(f"activation failed for {wp}: {activation}")
    ticket_path = wdir / "ticket.json"
    _, nxt = call(f"{wp}-next", [
        "orchestrate", "next", "--state", str(STATE), "--mission", mission,
        "--activation", str(wdir / "activation.json"), "--out", str(ticket_path),
    ])
    ticket = read_json(ticket_path)
    if not isinstance(nxt, dict) or not nxt.get("ok") or ticket.get("task_id") != wp:
        raise SystemExit(f"unexpected next ticket for {wp}: {nxt}")
    grant_path = wdir / "grant.json"
    _, grant = call(f"{wp}-grant", [
        "orchestrate", "grant", "--state", str(STATE), "--ticket", str(ticket_path),
        "--ttl-seconds", "86400", "--issuer", "aes-local-full-landing", "--out", str(grant_path),
    ])
    if not isinstance(grant, dict) or grant.get("ok") is not True:
        raise SystemExit(f"grant failed for {wp}: {grant}")
    scope_arg = json.dumps(ticket["write_scope"], ensure_ascii=False)
    _, allow = call(f"{wp}-verify-allow", [
        "orchestrate", "verify-grant", "--state", str(STATE), "--grant", str(grant_path),
        "--task-id", wp, "--lane-id", f"lane-main-{wp}", "--write-scope", scope_arg, "--json",
        "--out", str(wdir / "verify-grant-allow.json"),
    ])
    if not isinstance(allow, dict) or allow.get("decision") != "ALLOW":
        raise SystemExit(f"verify-grant did not ALLOW for {wp}: {allow}")
    _, deny = call(f"{wp}-verify-deny", [
        "orchestrate", "verify-grant", "--state", str(STATE), "--grant", str(grant_path),
        "--task-id", wp, "--lane-id", f"lane-main-{wp}", "--write-scope",
        json.dumps(["forbidden/outside-wp-scope"]), "--json",
        "--out", str(wdir / "verify-grant-deny.json"),
    ], allow_nonzero=True)
    if not isinstance(deny, dict) or deny.get("decision") != "DENY":
        raise SystemExit(f"wrong-scope verify-grant did not DENY for {wp}: {deny}")
    summary = {
        "wp": wp, "mission_id": mission, "task_id": wp, "mode": "M1",
        "ticket_id": ticket["ticket_id"], "grant_id": grant["grant"]["grant_id"],
        "lease_id": grant["lease"]["lease_id"],
        "ticket": str(ticket_path.relative_to(ROOT).as_posix()),
        "grant": str(grant_path.relative_to(ROOT).as_posix()),
        "allow": str((wdir / "verify-grant-allow.json").relative_to(ROOT).as_posix()),
        "deny": str((wdir / "verify-grant-deny.json").relative_to(ROOT).as_posix()),
        "allow_digest": allow["digest"], "deny_digest": deny["digest"],
        "base_commit": lanes[0]["base_commit"],
        "claim_scope": "TEST_ENV_ONLY_LOCAL_CONTROL_RECEIPTS",
    }
    write_json(wdir / "started.json", summary)
    return summary


def finish_one(wp: str, result_path: Path) -> dict[str, Any]:
    wdir = WPS / wp
    started = read_json(wdir / "started.json")
    result = read_json(result_path)
    if result.get("task_id") != wp:
        raise SystemExit(f"result task_id mismatch for {wp}")
    _, receipt = call(f"{wp}-record-result", [
        "orchestrate", "record-result", "--state", str(STATE),
        "--ticket", str(wdir / "ticket.json"), "--raw-result", str(result_path),
        "--out", str(wdir / "result-receipt.json"),
    ])
    if not isinstance(receipt, dict) or receipt.get("ok") is not True:
        raise SystemExit(f"record-result failed for {wp}: {receipt}")
    finished = {
        "schema_version": 1, "kind": "CNPGP_PER_WP_AES_E2E_COMPLETE",
        "wp": wp, "mission_id": started["mission_id"], "aes": "0.11.0/r12",
        "ticket_id": started["ticket_id"], "grant_id": started["grant_id"],
        "verify_allow": True, "verify_deny_wrong_scope": True,
        "result_ref": str(result_path.relative_to(ROOT).as_posix()),
        "result_digest": receipt["result_digest"],
        "receipt_ref": str((wdir / "result-receipt.json").relative_to(ROOT).as_posix()),
        "claim_scope": "TEST_ENV_ONLY_LOCAL_CONTROL_RECEIPTS",
        "host_authenticity_verified": False, "formal_qualification": False,
    }
    write_json(wdir / "finished.json", finished)
    return finished


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    st = sub.add_parser("start")
    st.add_argument("--wp", choices=sorted(WP_SPECS), required=True)
    sa = sub.add_parser("start-all")
    sa.add_argument("--include", default="F02,F03,F04,F05,F06,F07,F08,F09,F10")
    fi = sub.add_parser("finish")
    fi.add_argument("--wp", choices=sorted(WP_SPECS), required=True)
    fi.add_argument("--result", required=True)
    args = parser.parse_args(argv)
    if args.action == "start":
        print(json.dumps(start_one(args.wp), ensure_ascii=False))
    elif args.action == "start-all":
        out = []
        for wp in [x.strip() for x in args.include.split(",") if x.strip()]:
            out.append(start_one(wp))
        print(json.dumps({"ok": True, "started": out}, ensure_ascii=False))
    else:
        print(json.dumps(finish_one(args.wp, Path(args.result).resolve()), ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
