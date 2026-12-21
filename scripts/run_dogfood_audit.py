#!/usr/bin/env python3
"""Run old-game regression, natural-defect reproduction and third-game holdout."""

from __future__ import annotations

import json
import os
import shutil
import socket
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
GODOT = ROOT / ".toolchain/installed/cn-tl-godot-editor/4.8-stable/Godot_v4.8-stable_win64_console.exe"
AGENT_KIT = ROOT / ".toolchain/installed/cn-tl-godot-agent-kit/0.2.0/godot-agent-kit-41b73921cdfc70e1667dd025034dddb722346a00"
OUT = ROOT / "evidence/dogfood/fullstack"
RAW = OUT / "raw"


def write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def bridge(port: int, req: dict[str, Any], timeout: float = 15.0) -> dict[str, Any]:
    deadline = time.time() + 12
    last: Exception | None = None
    while time.time() < deadline:
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=1.0) as sock:
                sock.settimeout(timeout)
                sock.sendall((json.dumps(req, separators=(",", ":")) + "\n").encode("utf-8"))
                data = b""
                while not data.endswith(b"\n"):
                    chunk = sock.recv(65536)
                    if not chunk:
                        break
                    data += chunk
                return json.loads(data.decode("utf-8"))
        except Exception as exc:  # noqa: BLE001
            last = exc
            time.sleep(0.2)
    raise RuntimeError(f"bridge failed: {last}")


def run_reproducer(label: str, buggy: bool, port: int, tmp: Path) -> dict[str, Any]:
    project = tmp / f"project-{label}"
    shutil.copytree(
        ROOT / "games/windforge-expedition",
        project,
        ignore=shutil.ignore_patterns(".godot", "__pycache__"),
    )
    install = subprocess.run(
        ["node", str(AGENT_KIT / "mcp/server.mjs"), "install-bridge", str(project)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if buggy:
        main = project / "scripts/main.gd"
        text = main.read_text(encoding="utf-8")
        old = "if (state.phase == state.Phase.TUTORIAL or state.phase == state.Phase.PLAYING) and not _paused:"
        new = "if state.phase == state.Phase.PLAYING and not _paused:"
        if old not in text:
            raise RuntimeError("tutorial buggy-line anchor missing")
        main.write_text(text.replace(old, new), encoding="utf-8")
    appdata = tmp / f"appdata-{label}"
    appdata.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env["APPDATA"] = str(appdata)
    env["GODOT_AGENT_RUNTIME_PORT"] = str(port)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    imp = subprocess.run(
        [str(GODOT), "--headless", "--path", str(project), "--import", "--quit"],
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=120,
    )
    stdout_path = RAW / f"rca-{label}-godot.stdout.txt"
    stderr_path = RAW / f"rca-{label}-godot.stderr.txt"
    out = stdout_path.open("wb")
    err = stderr_path.open("wb")
    proc = subprocess.Popen(
        [str(GODOT), "--headless", "--path", str(project), "--agent-bridge"],
        env=env,
        stdout=out,
        stderr=err,
    )
    events = []

    def call(req: dict[str, Any]) -> dict[str, Any]:
        resp = bridge(port, req)
        events.append({"request": req, "response": resp})
        return resp

    try:
        call({"id": 1, "cmd": "ping", "args": {}})
        call({"id": 2, "cmd": "game.input", "args": {"events": [{"key": "ENTER", "pressed": True}, {"frames": 3}, {"key": "ENTER", "pressed": False}, {"frames": 3}]}})
        before = call({"id": 3, "cmd": "game.exec", "args": {"code": "return root.state.phase"}})
        call({"id": 4, "cmd": "game.input", "args": {"events": [{"key": "SPACE", "pressed": True}, {"wait": 0.8}, {"key": "SPACE", "pressed": False}, {"frames": 3}]}})
        after = call({"id": 5, "cmd": "game.exec", "args": {"code": "return root.state.phase"}})
        try:
            call({"id": 6, "cmd": "game.quit", "args": {}})
        except Exception:
            pass
    finally:
        try:
            proc.wait(timeout=6)
        except subprocess.TimeoutExpired:
            proc.terminate()
            try:
                proc.wait(timeout=3)
            except subprocess.TimeoutExpired:
                proc.kill()
        out.close()
        err.close()
    return {
        "label": label,
        "variant": "buggy_pre_fix" if buggy else "fixed_current",
        "install_exit": install.returncode,
        "import_exit": imp.returncode,
        "phase_after_enter": before.get("result"),
        "phase_after_space": after.get("result"),
        "events": events,
        "raw_stdout": stdout_path.relative_to(ROOT).as_posix(),
        "raw_stderr": stderr_path.relative_to(ROOT).as_posix(),
    }


def main() -> int:
    if RAW.exists():
        shutil.rmtree(RAW, ignore_errors=True)
    RAW.mkdir(parents=True, exist_ok=True)
    tmp = ROOT / ".tmp" / f"dogfood-{int(time.time())}"
    tmp.mkdir(parents=True, exist_ok=True)
    errors: list[str] = []
    # Old Web games regression via their existing Node tests.
    old_games = {}
    for name, folder in [("spectrum-harbor", "games/spectrum-harbor"), ("neon-tactics", "games/neon-tactics")]:
        proc = subprocess.run(
            ["node", "--test", "tests/*.test.mjs"],
            cwd=ROOT / folder,
            shell=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        (RAW / f"old-game-{name}.stdout.txt").write_text(proc.stdout, encoding="utf-8")
        (RAW / f"old-game-{name}.stderr.txt").write_text(proc.stderr, encoding="utf-8")
        old_games[name] = {"exit": proc.returncode, "ok": proc.returncode == 0, "stdout": f"evidence/dogfood/fullstack/raw/old-game-{name}.stdout.txt"}
        if proc.returncode != 0:
            errors.append(f"old game regression failed: {name}")

    # Natural development defect: tutorial phase did not call state.step.
    buggy = run_reproducer("tutorial-buggy", True, 6661, tmp)
    fixed = run_reproducer("tutorial-fixed", False, 6662, tmp)
    rca_confirmed = (
        buggy.get("phase_after_enter") == 1
        and buggy.get("phase_after_space") == 1
        and fixed.get("phase_after_enter") == 1
        and fixed.get("phase_after_space") == 2
    )
    if not rca_confirmed:
        errors.append("natural tutorial incident discrimination failed")
    rca_report = {
        "schema_version": 1,
        "kind": "CNPGP_NATURAL_DEFECT_RCA",
        "provenance": "Observed during development journey; locally reproduced by reverting the single condition and running the same Agent Kit input test",
        "failure_id": "CNPGP-NATURAL-2026-12-21-TUTORIAL-INPUT",
        "classification": "B3_ENGINE_RUNTIME_DEFECT_LOCAL",
        "observed": "Pressing SPACE in TUTORIAL left phase stuck at 1 (TUTORIAL) and never spawned Stage I.",
        "expected": "SPACE/action in TUTORIAL should call state.step and transition to PLAYING phase 2 with two enemies.",
        "discriminating_test": {
            "buggy_variant": buggy,
            "fixed_variant": fixed,
            "rca_confirmed": rca_confirmed,
        },
        "root_cause": "main.gd _process called state.step only in PLAYING; TUTORIAL phase could never consume action input.",
        "minimal_fix": "Include state.Phase.TUTORIAL in the _process state.step condition.",
        "affected_tests": ["GUT test_tutorial_to_stage0_spawns_two_archetypes_and_has_original_copy", "headless Agent Kit journey tutorial transition"],
        "rollback": "Revert the TUTORIAL condition in games/windforge-expedition/scripts/main.gd; retain failed raw.",
        "raw": {"buggy_events": "evidence/dogfood/fullstack/raw/rca-tutorial-buggy-godot.stdout.txt", "fixed_events": "evidence/dogfood/fullstack/raw/rca-tutorial-fixed-godot.stdout.txt"},
    }
    rca_path = OUT / "rca-tutorial-input.json"
    write_json(rca_path, rca_report)

    # Protected third-game holdout (Frost Lantern) run.
    holdout_proc = subprocess.run(
        [sys.executable, "-B", str(ROOT / "verification/holdout/frost-lantern/run_holdout.py")],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    (RAW / "frost-lantern-holdout.stdout.txt").write_text(holdout_proc.stdout, encoding="utf-8")
    (RAW / "frost-lantern-holdout.stderr.txt").write_text(holdout_proc.stderr, encoding="utf-8")
    holdout_result = json.loads((ROOT / "evidence/holdout/frost-lantern-result.json").read_text(encoding="utf-8"))
    if holdout_proc.returncode != 0 or not holdout_result.get("ok"):
        errors.append("Frost Lantern third-game holdout failed")
    report = {
        "schema_version": 1,
        "kind": "CNPGP_FULLSTACK_DOGFOOD_REPORT",
        "status": "DOGFOOD_LOCAL_COMPLETE" if not errors else "FAIL_CLOSED",
        "ok": not errors,
        "claim_scope": "TEST_ENV_ONLY_LOCAL",
        "natural_game_incident": {
            "status": "OBSERVED_REPRODUCED_LOCAL" if rca_confirmed else "UNVERIFIED",
            "rca_ref": "evidence/dogfood/fullstack/rca-tutorial-input.json",
            "classification": "natural_development_defect_not_fabricated_fixture",
        },
        "fixture_and_self_hardening": {
            "status": "SEPARATE_NOT_NATURAL_GAME_DOGFOOD",
            "refs": ["evidence/assets-3d/raw/negative/", "evidence/windforge/raw/corrupt-save-bridge.jsonl"],
        },
        "old_games_regression": old_games,
        "third_original_game_holdout": {
            "game_id": "frost-lantern",
            "status": holdout_result.get("status"),
            "cases_passed": holdout_result.get("cases_passed"),
            "cases_total": holdout_result.get("cases_total"),
            "result_ref": "evidence/holdout/frost-lantern-result.json",
            "manifest_digest": holdout_result.get("evidence_manifest_digest"),
        },
        "errors": errors,
    }
    write_json(OUT / "report.json", report)
    print(json.dumps({"ok": not errors, "status": report["status"], "rca_confirmed": rca_confirmed, "old_games": {k: v["ok"] for k, v in old_games.items()}, "holdout": holdout_result.get("status")}, ensure_ascii=False))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
