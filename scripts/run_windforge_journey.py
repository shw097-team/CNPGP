#!/usr/bin/env python3
"""Run the Windforge Expedition vertical slice through headless Godot + Agent Kit.

User instruction is respected: no foreground window, no physical mouse or
keyboard capture. Godot runs with --headless; Agent Kit's loopback runtime
bridge injects InputEventKey events and reads live state via its TCP protocol.
All claims remain TEST_ENV_ONLY_ENGINE_INPUT_HEADLESS.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import socket
import subprocess
import sys
import time
from pathlib import Path
from typing import Any, Callable


ROOT = Path(__file__).resolve().parents[1]


def write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


class Bridge:
    def __init__(self, port: int, log_path: Path) -> None:
        self.port = port
        self.log_path = log_path
        self.seq = 0
        self.log_path.parent.mkdir(parents=True, exist_ok=True)

    def _append(self, row: dict[str, Any]) -> None:
        with self.log_path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")

    def connect_wait(self, timeout: float = 15.0) -> None:
        deadline = time.time() + timeout
        last: Exception | None = None
        while time.time() < deadline:
            try:
                with socket.create_connection(("127.0.0.1", self.port), timeout=0.8):
                    return
            except Exception as exc:  # noqa: BLE001
                last = exc
                time.sleep(0.25)
        raise RuntimeError(f"headless agent bridge did not open port {self.port}: {last}")

    def call(self, cmd: str, args: dict[str, Any] | None = None, timeout: float = 35.0) -> dict[str, Any]:
        self.seq += 1
        self.log_path.parent.mkdir(parents=True, exist_ok=True)
        req = {"id": self.seq, "cmd": cmd, "args": args or {}}
        deadline = time.time() + 12.0
        last: Exception | None = None
        while time.time() < deadline:
            try:
                with socket.create_connection(("127.0.0.1", self.port), timeout=1.0) as sock:
                    sock.settimeout(timeout)
                    sock.sendall((json.dumps(req, separators=(",", ":")) + "\n").encode("utf-8"))
                    data = b""
                    while not data.endswith(b"\n"):
                        chunk = sock.recv(65536)
                        if not chunk:
                            break
                        data += chunk
                    response = json.loads(data.decode("utf-8"))
                    self._append({"request": req, "response": response})
                    return response
            except Exception as exc:  # noqa: BLE001
                last = exc
                time.sleep(0.2)
        raise RuntimeError(f"bridge call {cmd} failed: {last}")

    def key(self, key: str, frames: int = 3) -> None:
        res = self.call(
            "game.input",
            {"events": [{"key": key, "pressed": True}, {"frames": frames}, {"key": key, "pressed": False}, {"frames": frames}]},
        )
        if not res.get("ok"):
            raise RuntimeError(f"key press failed: {res}")

    def key_down(self, key: str) -> None:
        res = self.call("game.input", {"events": [{"key": key, "pressed": True}, {"frames": 3}]})
        if not res.get("ok"):
            raise RuntimeError(f"key down failed: {res}")

    def key_up(self, key: str) -> None:
        res = self.call("game.input", {"events": [{"key": key, "pressed": False}, {"frames": 3}]})
        if not res.get("ok"):
            raise RuntimeError(f"key up failed: {res}")

    def wait_until(self, expression: str, timeout: float = 25.0) -> bool:
        res = self.call("game.input", {"events": [{"until": expression, "timeout": timeout}]}, timeout=timeout + 10)
        if not res.get("ok"):
            return False
        return "stopped" not in res.get("result", {})

    def state(self) -> dict[str, Any]:
        code = (
            "return {'phase': root.state.phase, 'phase_name': root.state.phase_name(), "
            "'stage': root.state.stage, 'hp': root.state.player_hp, 'kills': root.state.kills, "
            "'upgrades': root.state.upgrades, 'enemies': root.state.enemies.size(), "
            "'boss_spawned': root.state.boss_spawned, 'boss_defeated': root.state.boss_defeated, "
            "'journey_complete': root.state.journey_complete, 'events': root.state.journey_events}"
        )
        res = self.call("game.exec", {"code": code})
        if not res.get("ok"):
            raise RuntimeError(f"state query failed: {res}")
        return res["result"]


def launch_headless(
    godot: Path,
    project: Path,
    appdata: Path,
    port: int,
    raw: Path,
    label: str,
) -> tuple[subprocess.Popen[bytes], Any, Any]:
    env = os.environ.copy()
    env["APPDATA"] = str(appdata)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["GODOT_AGENT_RUNTIME_PORT"] = str(port)
    stdout_path = raw / f"{label}-stdout.txt"
    stderr_path = raw / f"{label}-stderr.txt"
    out = stdout_path.open("wb")
    err = stderr_path.open("wb")
    proc = subprocess.Popen(
        [str(godot), "--headless", "--path", str(project), "--agent-bridge"],
        cwd=ROOT,
        env=env,
        stdout=out,
        stderr=err,
    )
    return proc, out, err


def stop_process(proc: subprocess.Popen[bytes], out: Any, err: Any, bridge: Bridge | None = None) -> None:
    if bridge is not None:
        try:
            bridge.call("game.quit", timeout=3)
        except Exception:
            pass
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


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--godot", default=str(ROOT / ".toolchain" / "installed" / "cn-tl-godot-editor" / "4.8-stable" / "Godot_v4.8-stable_win64_console.exe"))
    parser.add_argument("--agent-kit", default=str(ROOT / ".toolchain" / "installed" / "cn-tl-godot-agent-kit" / "0.2.0" / "godot-agent-kit-41b73921cdfc70e1667dd025034dddb722346a00"))
    parser.add_argument("--out", default=str(ROOT / "evidence" / "windforge"))
    args = parser.parse_args()
    godot = Path(args.godot).resolve()
    agent_kit = Path(args.agent_kit).resolve()
    out_dir = Path(args.out).resolve()
    raw = out_dir / "raw"
    if raw.exists():
        shutil.rmtree(raw, ignore_errors=True)
    raw.mkdir(parents=True, exist_ok=True)
    tmp = ROOT / ".tmp" / f"windforge-journey-{int(time.time())}"
    project = tmp / "project"
    shutil.copytree(ROOT / "games" / "windforge-expedition", project)
    install = subprocess.run(
        ["node", str(agent_kit / "mcp" / "server.mjs"), "install-bridge", str(project)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=30,
    )
    (raw / "install-bridge-stdout.txt").write_text(install.stdout, encoding="utf-8")
    (raw / "install-bridge-stderr.txt").write_text(install.stderr, encoding="utf-8")
    if install.returncode != 0:
        raise SystemExit("install-bridge failed")
    env_import = os.environ.copy()
    env_import["APPDATA"] = str(tmp / "import-appdata")
    env_import["PYTHONDONTWRITEBYTECODE"] = "1"
    imp = subprocess.run(
        [str(godot), "--headless", "--path", str(project), "--import", "--quit"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env_import,
        timeout=180,
    )
    (raw / "import-stdout.txt").write_text(imp.stdout, encoding="utf-8")
    (raw / "import-stderr.txt").write_text(imp.stderr, encoding="utf-8")
    if imp.returncode != 0:
        raise SystemExit("headless project import failed")

    errors: list[str] = []
    port = 6653
    appdata = tmp / "journey-appdata"
    appdata.mkdir(parents=True, exist_ok=True)
    log_path = raw / "journey-bridge.jsonl"
    if log_path.exists():
        log_path.unlink()
    proc, out, err = launch_headless(godot, project, appdata, port, raw, "journey")
    bridge = Bridge(port, log_path)
    try:
        bridge.connect_wait(20)
        ping = bridge.call("ping")
        if not ping.get("ok") or not ping.get("result", {}).get("pong"):
            raise RuntimeError(f"bad ping: {ping}")
        bridge.key("ENTER")
        if not bridge.wait_until("root.state.phase == 1", 8):
            raise RuntimeError("ENTER did not enter tutorial")
        bridge.key("SPACE")
        if not bridge.wait_until("root.state.phase == 2", 8):
            raise RuntimeError("SPACE did not complete tutorial")
        bridge.key("P")
        paused_check = bridge.call(
            "game.exec",
            {"code": "return {'paused': root._paused, 'settings': root.settings_snapshot()}"},
        )
        bridge.key("M")
        bridge.key("F11")
        settings_check = bridge.call("game.exec", {"code": "return root.settings_snapshot()"})
        bridge.key("P")
        resume_check = bridge.call("game.exec", {"code": "return {'paused': root._paused}"})
        settings_smoke_ok = (
            paused_check.get("ok") is True
            and paused_check.get("result", {}).get("paused") is True
            and settings_check.get("ok") is True
            and settings_check.get("result", {}).get("muted") is True
            and settings_check.get("result", {}).get("fullscreen") is True
            and resume_check.get("ok") is True
            and resume_check.get("result", {}).get("paused") is False
        )
        if not settings_smoke_ok:
            errors.append(f"pause/settings input smoke failed: {paused_check} {settings_check} {resume_check}")
        attempts = 0
        upgrade_count = 0
        death_retries = 0
        while attempts < 8 and upgrade_count < 3:
            attempts += 1
            bridge.key_down("SPACE")
            reached = bridge.wait_until("root.state.phase == 3 or root.state.phase == 4 or root.state.phase == 5", 25)
            bridge.key_up("SPACE")
            if not reached:
                st = bridge.state()
                errors.append(f"timeout waiting combat at attempt {attempts}: {st}")
                break
            st = bridge.state()
            if st["phase"] == 4:
                death_retries += 1
                bridge.key("R")
                if not bridge.wait_until("root.state.phase == 2", 8):
                    errors.append("retry did not restore PLAYING")
                    break
                continue
            if st["phase"] == 3:
                bridge.key("1")
                upgrade_count += 1
                expected = "root.state.phase == 5" if upgrade_count == 3 else "root.state.phase == 2"
                if not bridge.wait_until(expected, 8):
                    errors.append(f"upgrade {upgrade_count} did not advance: {bridge.state()}")
                    break
                if upgrade_count == 1:
                    shutil.copy2(appdata / "Godot" / "app_userdata" / "Windforge Expedition" / "windforge_save.json", out_dir / "save-after-upgrade1.json")
                continue
            if st["phase"] == 5:
                break
        final_state = bridge.state()
        if final_state["phase"] != 5 or not final_state["journey_complete"]:
            errors.append(f"journey did not finish: {final_state}")
        stats = bridge.call("game.stats")
        # Headless screenshot is expected to fail closed; no window is opened.
        screenshot_negative = bridge.call("game.screenshot", {"max_width": 320})
    finally:
        stop_process(proc, out, err, bridge)

    user_dir = appdata / "Godot" / "app_userdata" / "Windforge Expedition"
    journey_receipt_src = user_dir / "journey_receipt.json"
    save_src = user_dir / "windforge_save.json"
    journey_receipt = None
    if journey_receipt_src.is_file():
        shutil.copy2(journey_receipt_src, out_dir / "journey-receipt.json")
        journey_receipt = json.loads(journey_receipt_src.read_text(encoding="utf-8"))
    if save_src.is_file():
        shutil.copy2(save_src, out_dir / "save-stage2.json")
    settings_src = user_dir / "windforge_settings.json"
    settings_persisted = False
    if settings_src.is_file():
        shutil.copy2(settings_src, out_dir / "settings-persistence.json")
        persisted = json.loads(settings_src.read_text(encoding="utf-8"))
        settings_persisted = persisted.get("muted") is True and persisted.get("fullscreen") is True
    if not settings_persisted:
        errors.append("settings persistence file missing or unexpected")

    # Session 2: restore the stage-2 autosave through F9 at TITLE.
    save_load_ok = False
    corrupt_save_rejected = False
    restore_settings_ok = False
    stage2_save = out_dir / "save-stage2.json"
    if stage2_save.is_file():
        appdata2 = tmp / "load-appdata"
        target_dir = appdata2 / "Godot" / "app_userdata" / "Windforge Expedition"
        target_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(stage2_save, target_dir / "windforge_save.json")
        settings_src_for_load = out_dir / "settings-persistence.json"
        if settings_src_for_load.is_file():
            shutil.copy2(settings_src_for_load, target_dir / "windforge_settings.json")
        port2 = port + 1
        proc2, out2, err2 = launch_headless(godot, project, appdata2, port2, raw, "load-session")
        bridge2 = Bridge(port2, raw / "load-bridge.jsonl")
        try:
            bridge2.connect_wait(20)
            restored_settings = bridge2.call("game.exec", {"code": "return root.settings_snapshot()"})
            restore_settings_ok = (
                restored_settings.get("ok") is True
                and restored_settings.get("result", {}).get("muted") is True
                and restored_settings.get("result", {}).get("fullscreen") is True
            )
            bridge2.key("F9")
            st2 = bridge2.state()
            save_load_ok = st2["phase"] == 2 and st2["stage"] == 2 and st2["boss_spawned"] and len(st2["upgrades"]) == 2
            if not save_load_ok:
                errors.append(f"F9 load check failed: {st2}")
            if not restore_settings_ok:
                errors.append(f"settings restore check failed: {restored_settings}")
        finally:
            stop_process(proc2, out2, err2, bridge2)

        # Session 3: malformed JSON save must be rejected without crash.
        appdata3 = tmp / "corrupt-appdata"
        bad_dir = appdata3 / "Godot" / "app_userdata" / "Windforge Expedition"
        bad_dir.mkdir(parents=True, exist_ok=True)
        (bad_dir / "windforge_save.json").write_text("{ definitely-not-json", encoding="utf-8")
        port3 = port + 2
        proc3, out3, err3 = launch_headless(godot, project, appdata3, port3, raw, "corrupt-save-session")
        bridge3 = Bridge(port3, raw / "corrupt-save-bridge.jsonl")
        try:
            bridge3.connect_wait(20)
            bridge3.key("F9")
            st3 = bridge3.state()
            corrupt_save_rejected = st3["phase"] == 0 and st3["phase_name"] == "TITLE"
            if not corrupt_save_rejected:
                errors.append(f"corrupt save rejection failed: {st3}")
        finally:
            stop_process(proc3, out3, err3, bridge3)

    # Session 4: dedicated death/retry path without requiring accidental death
    # in the winning journey.
    death_retry_ok = False
    appdata4 = tmp / "death-appdata"
    port4 = port + 3
    proc4, out4, err4 = launch_headless(godot, project, appdata4, port4, raw, "death-retry-session")
    bridge4 = Bridge(port4, raw / "death-retry-bridge.jsonl")
    try:
        bridge4.connect_wait(20)
        bridge4.key("ENTER")
        bridge4.wait_until("root.state.phase == 1", 8)
        bridge4.key("SPACE")
        bridge4.wait_until("root.state.phase == 2", 8)
        died = bridge4.wait_until("root.state.phase == 4", 35)
        pre_retry = bridge4.state()
        bridge4.key("F5")
        dead_save_path = appdata4 / "Godot" / "app_userdata" / "Windforge Expedition" / "windforge_save.json"
        dead_save_blocked = not dead_save_path.exists()
        bridge4.key("R")
        retry_ready = bridge4.wait_until("root.state.phase == 2", 8)
        post_retry = bridge4.state()
        death_retry_ok = died and retry_ready and dead_save_blocked and pre_retry["phase"] == 4 and post_retry["phase"] == 2 and post_retry["hp"] == 100.0 and post_retry["enemies"] == 2
        if not death_retry_ok:
            errors.append(f"death/retry check failed: pre={pre_retry} post={post_retry}")
    finally:
        stop_process(proc4, out4, err4, bridge4)

    report = {
        "schema_version": 1,
        "kind": "CNPGP_WINDFORGE_JOURNEY_REPORT",
        "status": "WINDFORGE_HEADLESS_ENGINE_INPUT_JOURNEY_VERIFIED_TEST_ENV_ONLY" if not errors else "FAIL_CLOSED",
        "ok": not errors,
        "claim_scope": "TEST_ENV_ONLY_ENGINE_INPUT_HEADLESS",
        "formal_qualification": False,
        "host_authenticity_verified": False,
        "visual_native_evidence": "NOT_RUN_BACKGROUND_ONLY_POLICY",
        "physical_input_used": False,
        "visible_window_used": False,
        "input_path": "AgentRuntime TCP 127.0.0.1 game.input -> Input.parse_input_event -> Godot InputEventKey",
        "headless": True,
        "journey": {
            "final_state": final_state,
            "upgrade_choices": upgrade_count,
            "death_retries_in_winning_run": death_retries,
            "journey_receipt": "evidence/windforge/journey-receipt.json",
            "journey_receipt_present": journey_receipt is not None,
            "events": (journey_receipt or {}).get("journey_events"),
            "stats": stats,
        },
        "save_load": {
            "save_ref": "evidence/windforge/save-stage2.json",
            "f9_restore_ok": save_load_ok,
            "corrupt_save_rejected": corrupt_save_rejected,
        },
        "death_retry": {"ok": death_retry_ok, "dead_f5_save_blocked": dead_save_blocked},
        "pause_settings": {
            "ok": settings_smoke_ok and settings_persisted and restore_settings_ok,
            "paused_check": paused_check,
            "settings_check": settings_check,
            "resume_check": resume_check,
            "persisted_ref": "evidence/windforge/settings-persistence.json",
            "persisted": settings_persisted,
            "restored_on_new_session": restore_settings_ok,
        },
        "headless_screenshot_negative": screenshot_negative,
        "raw": {
            "journey_bridge_log": "evidence/windforge/raw/journey-bridge.jsonl",
            "load_bridge_log": "evidence/windforge/raw/load-bridge.jsonl",
            "corrupt_bridge_log": "evidence/windforge/raw/corrupt-save-bridge.jsonl",
            "death_retry_bridge_log": "evidence/windforge/raw/death-retry-bridge.jsonl",
        },
        "errors": errors,
    }
    write_json(out_dir / "report.json", report)
    print(json.dumps({"ok": not errors, "status": report["status"], "errors": errors, "final": final_state}, ensure_ascii=False))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
