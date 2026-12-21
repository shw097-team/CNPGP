#!/usr/bin/env python3
"""Drive a complete Windforge journey through real rendered Godot frames.

Safety boundary:
  * Godot is launched with STARTUPINFO SW_HIDE, CREATE_NO_WINDOW and an
    off-screen window position (8000,4000);
  * no physical mouse/keyboard is used; keys come from Agent Kit loopback;
  * the OS window audit records that the game is not foreground and not
    visible on the virtual desktop;
  * frames are captured from the actual GPU viewport, verify draw_calls > 0.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import socket
import subprocess
import sys
import threading
import time
from pathlib import Path
from typing import Any

from render_capture import hidden_popen, hide_window, merge_audits, window_audit


ROOT = Path(__file__).resolve().parents[1]
PROFILE_IDS = ("painted-frontier", "inked-myth")
PHASE = {"TITLE": 0, "TUTORIAL": 1, "EXPLORE": 2, "COMBAT": 3, "UPGRADE": 4, "EXTRACT": 5, "DEAD": 6, "END": 7}
WORKSHOP = (0.0, 1.5)
GATE = (0.0, -4.5)
EXTRACT = (0.0, -3.0)


def write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def project_tree_digest(project_src: Path) -> str:
    files = []
    for path in sorted(project_src.rglob("*")):
        if path.is_file() and ".godot" not in path.parts:
            files.append({
                "path": path.relative_to(ROOT).as_posix(),
                "bytes": path.stat().st_size,
                "sha256": sha256_file(path),
            })
    return hashlib.sha256(
        json.dumps(files, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()


class Bridge:
    def __init__(self, port: int, log_path: Path) -> None:
        self.port = port
        self.log_path = log_path
        self.seq = 0
        log_path.parent.mkdir(parents=True, exist_ok=True)

    def _append(self, row: dict[str, Any]) -> None:
        with self.log_path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")

    def connect_wait(self, timeout: float = 25.0) -> None:
        deadline = time.time() + timeout
        last: Exception | None = None
        while time.time() < deadline:
            try:
                with socket.create_connection(("127.0.0.1", self.port), timeout=0.8):
                    return
            except Exception as exc:  # noqa: BLE001
                last = exc
                time.sleep(0.20)
        raise RuntimeError(f"Agent Kit bridge port {self.port} did not open: {last}")

    def call(self, cmd: str, args: dict[str, Any] | None = None, timeout: float = 30.0) -> dict[str, Any]:
        self.seq += 1
        req = {"id": self.seq, "cmd": cmd, "args": args or {}}
        deadline = time.time() + 15.0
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
                time.sleep(0.15)
        raise RuntimeError(f"bridge call {cmd} failed: {last}")

    def exec(self, code: str) -> Any:
        res = self.call("game.exec", {"code": code})
        if not res.get("ok"):
            raise RuntimeError(f"game.exec failed: {res}")
        return res.get("result")

    def input_events(self, events: list[dict[str, Any]], timeout: float = 30.0) -> dict[str, Any]:
        res = self.call("game.input", {"events": events}, timeout=timeout)
        if not res.get("ok"):
            raise RuntimeError(f"game.input failed: {res}")
        return res

    def key(self, key: str, frames: int = 4) -> None:
        self.input_events([
            {"key": key, "pressed": True}, {"frames": frames},
            {"key": key, "pressed": False}, {"frames": 2},
        ])

    def state(self) -> dict[str, Any]:
        return self.exec(
            "var s = root.state; "
            "var r = {'phase': s.phase, 'phase_name': s.phase_name(), 'stage': s.stage, "
            "'repair_level': s.repair_level, 'resources': s.resources, "
            "'player_pos': [s.player_pos.x, s.player_pos.y], 'hp': s.player_hp, "
            "'max_hp': s.player_max_hp, 'enemies': s.enemies.size(), "
            "'nodes': s.nodes.size(), 'pending_nodes': 0, 'upgrades': s.upgrades, "
            "'boss_spawned': s.boss_spawned, 'boss_defeated': s.boss_defeated, "
            "'journey_complete': s.journey_complete, 'art_profile': root.art_profile, "
            "'paused': root._paused, 'events': s.journey_events.size()}; "
            "for n in s.nodes:\n\tif not n['collected']:\n\t\tr['pending_nodes'] += 1\n"
            "return r"
        )

    def nodes(self) -> list[dict[str, Any]]:
        return self.exec(
            "var out = []\nfor n in root.state.nodes:\n\tout.append({'id': n['id'], 'kind': n['kind'], "
            "'pos': [n['pos'].x, n['pos'].y], 'collected': n['collected']})\nreturn out"
        )

    def rendering(self) -> dict[str, Any]:
        return self.exec("return root.rendering_snapshot()")

    def request_capture(self, label: str) -> None:
        res = self.exec(f"return root.request_capture({json.dumps(label)})")
        if res is not True:
            raise RuntimeError(f"capture request rejected: {label}: {res}")


def wait_phase(bridge: Bridge, wanted: set[int] | int, timeout: float = 15.0) -> dict[str, Any]:
    wanted_set = {wanted} if isinstance(wanted, int) else set(wanted)
    deadline = time.time() + timeout
    last = bridge.state()
    while time.time() < deadline:
        last = bridge.state()
        if last["phase"] in wanted_set:
            return last
        time.sleep(0.05)
    raise RuntimeError(f"phase wait timeout wanted={wanted_set} last={last}")


def move_to(bridge: Bridge, target: tuple[float, float], tolerance: float = 0.24, timeout: float = 12.0) -> None:
    deadline = time.time() + timeout
    while time.time() < deadline:
        st = bridge.state()
        x, y = float(st["player_pos"][0]), float(st["player_pos"][1])
        dx, dy = target[0] - x, target[1] - y
        if abs(dx) <= tolerance and abs(dy) <= tolerance:
            return
        keys: list[str] = []
        if dx > tolerance:
            keys.append("D")
        elif dx < -tolerance:
            keys.append("A")
        if dy > tolerance:
            keys.append("S")
        elif dy < -tolerance:
            keys.append("W")
        if not keys:
            return
        speed_per_frame = 4.6 / 60.0 / (1.4142 if len(keys) == 2 else 1.0)
        longest = max(abs(dx), abs(dy))
        frames = max(1, min(14, int(longest * 0.55 / speed_per_frame)))
        events: list[dict[str, Any]] = [{"key": k, "pressed": True} for k in keys]
        events.append({"frames": frames})
        events.extend({"key": k, "pressed": False} for k in keys)
        events.append({"frames": 1})
        bridge.input_events(events)
    raise RuntimeError(f"could not reach {target} from {bridge.state()['player_pos']}")


def hold_attack_until_upgrade(bridge: Bridge, captures: list[str], captures_dir: Path, timeout: float = 45.0) -> str:
    bridge.input_events([{"key": "SPACE", "pressed": True}], timeout=10)
    deadline = time.time() + timeout
    retries = 0
    try:
        while time.time() < deadline:
            st = bridge.state()
            if st["phase"] == PHASE["UPGRADE"]:
                bridge.input_events([{"key": "SPACE", "pressed": False}, {"frames": 2}])
                return "upgrade"
            if st["phase"] == PHASE["DEAD"]:
                bridge.input_events([{"key": "SPACE", "pressed": False}, {"frames": 2}])
                retries += 1
                if retries > 5:
                    raise RuntimeError("too many combat deaths in rendered journey")
                bridge.key("R")
                wait_phase(bridge, PHASE["COMBAT"], 8)
                maybe_capture(bridge, f"{len(captures):02d}-combat-retry", captures, captures_dir)
                bridge.input_events([{"key": "SPACE", "pressed": True}], timeout=10)
                continue
            time.sleep(0.08)
    finally:
        try:
            bridge.input_events([{"key": "SPACE", "pressed": False}, {"frames": 1}], timeout=5)
        except Exception:
            pass
    raise RuntimeError(f"combat did not finish within {timeout}s: {bridge.state()}")


def maybe_capture(bridge: Bridge, label: str, captures: list[str], captures_dir: Path, timeout: float = 8.0) -> Path:
    bridge.request_capture(label)
    path = captures_dir / f"{label}.png"
    deadline = time.time() + timeout
    while time.time() < deadline:
        if path.is_file() and path.stat().st_size > 1024:
            captures.append(label)
            return path
        time.sleep(0.05)
    raise RuntimeError(f"captured frame did not appear: {path}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", choices=PROFILE_IDS, default="painted-frontier")
    parser.add_argument("--out", default=None)
    parser.add_argument("--godot", default=str(ROOT / ".toolchain" / "installed" / "cn-tl-godot-editor" / "4.8-stable" / "Godot_v4.8-stable_win64_console.exe"))
    parser.add_argument("--agent-kit", default=str(ROOT / ".toolchain" / "installed" / "cn-tl-godot-agent-kit" / "0.2.0" / "godot-agent-kit-41b73921cdfc70e1667dd025034dddb722346a00"))
    parser.add_argument("--port", type=int, default=6750)
    args = parser.parse_args(argv)
    profile = args.profile
    out_dir = Path(args.out).resolve() if args.out else (ROOT / "evidence" / "render-capture" / profile)
    if not str(out_dir).lower().startswith(str((ROOT / "evidence" / "render-capture").resolve()).lower()):
        raise SystemExit("output must stay under evidence/render-capture")
    if out_dir.exists():
        shutil.rmtree(out_dir, ignore_errors=True)
    out_dir.mkdir(parents=True, exist_ok=True)
    raw = out_dir / "raw"
    raw.mkdir(parents=True, exist_ok=True)
    godot = Path(args.godot).resolve()
    agent_kit = Path(args.agent_kit).resolve()
    if not godot.is_file() or not agent_kit.is_dir():
        raise SystemExit("missing Godot or Agent Kit in isolated toolchain")
    tmp = ROOT / ".tmp" / f"render-journey-{profile}-{int(time.time())}"
    project = tmp / "project"
    source_project = ROOT / "games" / "windforge-expedition"
    source_tree_digest = project_tree_digest(source_project)
    shutil.copytree(source_project, project, ignore=shutil.ignore_patterns(".godot", "__pycache__"))
    install = subprocess.run(
        ["node", str(agent_kit / "mcp" / "server.mjs"), "install-bridge", str(project)],
        capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=40,
    )
    (raw / "install-bridge.stdout.txt").write_text(install.stdout, encoding="utf-8")
    (raw / "install-bridge.stderr.txt").write_text(install.stderr, encoding="utf-8")
    if install.returncode != 0:
        raise SystemExit("Agent Kit install-bridge failed")
    import_env = os.environ.copy()
    import_env["APPDATA"] = str(tmp / "import-appdata")
    import_env["PYTHONDONTWRITEBYTECODE"] = "1"
    imported = subprocess.run(
        [str(godot), "--headless", "--path", str(project), "--import", "--quit"],
        cwd=ROOT, env=import_env, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=180,
    )
    (raw / "import.stdout.txt").write_text(imported.stdout, encoding="utf-8")
    (raw / "import.stderr.txt").write_text(imported.stderr, encoding="utf-8")
    if imported.returncode != 0:
        raise SystemExit("headless project import failed")

    appdata = tmp / "journey-appdata"
    appdata.mkdir(parents=True, exist_ok=True)
    user_dir = appdata / "Godot" / "app_userdata" / "Windforge Expedition"
    captures_dir = user_dir / "captures"
    captures_dir.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env["APPDATA"] = str(appdata)
    env["WINDFORGE_ART_PROFILE"] = profile
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["GODOT_AGENT_RUNTIME_PORT"] = str(args.port)
    launch_args = [
        str(godot), "--path", str(project), "--display-driver", "windows",
        "--rendering-driver", "opengl3_angle", "--audio-driver", "WASAPI",
        "--resolution", "1280x720", "--position", "8000,4000", "--max-fps", "60",
        "--agent-bridge", "--", "--art-profile", profile,
    ]
    proc = hidden_popen(
        launch_args, cwd=ROOT, env=env,
        stdout_path=raw / "render.stdout.txt", stderr_path=raw / "render.stderr.txt",
    )
    hide_stop = threading.Event()
    hide_events: list[dict[str, Any]] = []

    def keep_window_hidden() -> None:
        while not hide_stop.is_set():
            try:
                audit = window_audit(proc.proc.pid)
                for window in audit.get("windows", []):
                    if window.get("is_visible") and window.get("hwnd"):
                        hide_window(int(window["hwnd"]))
                        hide_events.append({"hwnd": window["hwnd"], "ts": time.time()})
            except Exception:
                pass
            hide_stop.wait(0.10)

    hider_thread = threading.Thread(target=keep_window_hidden, name="godot-window-hider", daemon=True)
    hider_thread.start()
    bridge = Bridge(args.port, raw / "journey-bridge.jsonl")
    captures: list[str] = []
    audits: list[dict[str, Any]] = []
    errors: list[str] = []
    rendering_samples: list[dict[str, Any]] = []
    final_state: dict[str, Any] = {}
    profile_switches = 0
    try:
        bridge.connect_wait(25)
        ping = bridge.call("ping")
        if not ping.get("ok") or not ping.get("result", {}).get("pong"):
            raise RuntimeError(f"bad ping: {ping}")
        wait_phase(bridge, PHASE["TITLE"], 10)
        audits.append(window_audit(proc.proc.pid))
        maybe_capture(bridge, "00-title-start", captures, captures_dir)
        bridge.key("F2")
        profile_switches += 1
        maybe_capture(bridge, "01-title-alt-art", captures, captures_dir)
        bridge.key("F2")
        profile_switches += 1
        bridge.key("ENTER")
        wait_phase(bridge, PHASE["TUTORIAL"], 8)
        maybe_capture(bridge, "02-tutorial", captures, captures_dir)
        bridge.key("SPACE")
        wait_phase(bridge, PHASE["EXPLORE"], 8)
        for stage in range(3):
            st = wait_phase(bridge, PHASE["EXPLORE"], 8)
            if st["stage"] != stage:
                raise RuntimeError(f"expected stage {stage}, got {st['stage']}")
            maybe_capture(bridge, f"{3 + stage * 6:02d}-zone{stage}-explore", captures, captures_dir)
            nodes = bridge.nodes()
            for node in nodes:
                if node["collected"]:
                    continue
                move_to(bridge, (float(node["pos"][0]), float(node["pos"][1])))
                before = bridge.state()
                bridge.key("E")
                after = bridge.state()
                if after["pending_nodes"] != before["pending_nodes"] - 1:
                    raise RuntimeError(f"node not collected in rendered run: {node} before={before} after={after}")
            maybe_capture(bridge, f"{4 + stage * 6:02d}-zone{stage}-gathered", captures, captures_dir)
            move_to(bridge, WORKSHOP)
            before_repair = bridge.state()["repair_level"]
            bridge.key("E")
            after_repair = bridge.state()["repair_level"]
            if after_repair != before_repair + 1:
                raise RuntimeError(f"workshop repair failed zone{stage}: {before_repair}->{after_repair}")
            maybe_capture(bridge, f"{5 + stage * 6:02d}-zone{stage}-repaired", captures, captures_dir)
            move_to(bridge, GATE)
            maybe_capture(bridge, f"{6 + stage * 6:02d}-zone{stage}-gate", captures, captures_dir)
            bridge.key("E")
            wait_phase(bridge, PHASE["COMBAT"], 8)
            audits.append(window_audit(proc.proc.pid))
            rendering_samples.append(bridge.rendering())
            maybe_capture(bridge, f"{7 + stage * 6:02d}-zone{stage}-combat", captures, captures_dir)
            outcome = hold_attack_until_upgrade(bridge, captures, captures_dir)
            if outcome != "upgrade":
                raise RuntimeError(f"unexpected combat outcome: {outcome}")
            maybe_capture(bridge, f"{8 + stage * 6:02d}-zone{stage}-upgrade", captures, captures_dir)
            bridge.key("1")
            if stage < 2:
                wait_phase(bridge, PHASE["EXPLORE"], 8)
            else:
                wait_phase(bridge, PHASE["EXTRACT"], 8)
        maybe_capture(bridge, "21-boss-defeated-extract", captures, captures_dir)
        move_to(bridge, EXTRACT)
        maybe_capture(bridge, "22-extraction-lift", captures, captures_dir)
        bridge.key("E")
        final_state = wait_phase(bridge, PHASE["END"], 10)
        maybe_capture(bridge, "23-end", captures, captures_dir)
        rendering_samples.append(bridge.rendering())
        audits.append(window_audit(proc.proc.pid))
        if not final_state.get("journey_complete"):
            errors.append("journey_complete is not true at END")
        if final_state.get("art_profile") != profile:
            errors.append(f"art profile mismatch: {final_state.get('art_profile')} != {profile}")
        if profile_switches != 2:
            errors.append("F2 art-profile switch count invalid")
        try:
            bridge.call("game.quit", timeout=5)
        except Exception:
            pass
    except Exception as exc:  # noqa: BLE001
        errors.append(f"{type(exc).__name__}: {exc}")
    finally:
        hide_stop.set()
        hider_thread.join(timeout=2.0)
        try:
            proc.proc.wait(timeout=8)
        except subprocess.TimeoutExpired:
            proc.proc.terminate()
            try:
                proc.proc.wait(timeout=4)
            except subprocess.TimeoutExpired:
                proc.proc.kill()
        proc.close_handles()

    # Copy captured keyframes and receipts from isolated user dir.
    key_dir = out_dir / "keyframes"
    key_dir.mkdir(parents=True, exist_ok=True)
    frame_refs = []
    for label in captures:
        src = captures_dir / f"{label}.png"
        if not src.is_file():
            errors.append(f"missing captured frame {label}")
            continue
        dest = key_dir / src.name
        shutil.copy2(src, dest)
        frame_refs.append({
            "label": label,
            "path": dest.relative_to(ROOT).as_posix(),
            "bytes": dest.stat().st_size,
            "sha256": sha256_file(dest),
        })
    receipts = {}
    for name in ("journey_receipt.json", "windforge_save.json", "windforge_settings.json"):
        src = user_dir / name
        if src.is_file():
            dest = out_dir / name
            shutil.copy2(src, dest)
            receipts[name] = {"path": dest.relative_to(ROOT).as_posix(), "sha256": sha256_file(dest), "bytes": dest.stat().st_size}
    audit = merge_audits(audits)
    if audit.get("available") and not audit.get("background_only_observed"):
        errors.append(f"window audit observed foreground/on-screen game window: {audit}")
    rendered = rendering_samples[-1] if rendering_samples else {}
    max_draw = max([int(s.get("draw_calls_max", 0)) for s in rendering_samples if isinstance(s, dict)] or [0])
    max_prim = max([int(s.get("primitives_max", 0)) for s in rendering_samples if isinstance(s, dict)] or [0])
    if max_draw <= 0:
        errors.append(f"draw_calls not positive in rendered journey: {max_draw}")
    render_audio = str(rendered.get("audio_driver", "")) if isinstance(rendered, dict) else ""
    if render_audio.lower() == "dummy" or not render_audio:
        errors.append(f"real audio driver required, got {render_audio!r}")
    if int(rendered.get("audio_cue_events") or 0) < 20:
        errors.append(f"too few audio cue events: {rendered.get('audio_cue_events')}")
    if int(rendered.get("audio_sync_groups") or 0) < 2:
        errors.append(f"audio sync groups too few: {rendered.get('audio_sync_groups')}")
    if int(rendered.get("audio_sync_resolved") or 0) != int(rendered.get("audio_sync_groups") or -1):
        errors.append("unresolved audio-sync groups in rendered journey")
    if int(rendered.get("audio_sync_max_frame_skew") or 0) > 1:
        errors.append(f"audio cue/animation skew too high: {rendered.get('audio_sync_max_frame_skew')} frames")
    if int(rendered.get("input_latency_samples") or 0) < 20:
        errors.append(f"too few input latency samples: {rendered.get('input_latency_samples')}")
    if float(rendered.get("input_latency_ms_p95") or 999.0) > 80.0:
        errors.append(f"input latency p95 too high: {rendered.get('input_latency_ms_p95')}ms")
    if len(captures) < 12:
        errors.append(f"too few captured rendered frames: {len(captures)}")
    stdout_text = (raw / "render.stdout.txt").read_text(encoding="utf-8", errors="replace")
    if "Movie Maker" in stdout_text:
        errors.append("unexpected Movie Maker mode in viewport capture path")
    if "WINDFORGE_READY" not in stdout_text:
        errors.append("WINDFORGE_READY missing from render stdout")
    report = {
        "schema_version": 1,
        "kind": "CNPGP_RENDERED_JOURNEY_REPORT",
        "status": "REAL_OFFSCREEN_RENDER_JOURNEY_VERIFIED_LOCAL" if not errors else "FAIL_CLOSED",
        "ok": not errors,
        "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER",
        "formal_qualification": False,
        "host_authenticity_verified": False,
        "background_only": True,
        "foreground_window_used": bool(audit.get("foreground_is_game_any", True)),
        "physical_input_used": False,
        "visible_window_used": bool(audit.get("visible_on_screen_any", True)),
        "input_path": "AgentKit loopback TCP game.input -> Input.parse_input_event -> InputEventKey",
        "art_profile": profile,
        "profile_switches": profile_switches,
        "project_tree_digest": source_tree_digest,
        "resolution": [1280, 720],
        "rendering": {
            **rendered,
            "draw_calls_max": max_draw,
            "primitives_max": max_prim,
            "samples": len(rendering_samples),
        },
        "journey": {
            "final_state": final_state,
            "captures": captures,
            "frame_count": len(frame_refs),
            "frame_refs": frame_refs,
            "journey_receipt": receipts.get("journey_receipt.json"),
            "save": receipts.get("windforge_save.json"),
        },
        "window_audit": audit,
        "window_hidden_by_harness": bool(hide_events),
        "window_hide_events": len(hide_events),
        "raw": {
            "stdout": (raw / "render.stdout.txt").relative_to(ROOT).as_posix(),
            "stderr": (raw / "render.stderr.txt").relative_to(ROOT).as_posix(),
            "bridge": (raw / "journey-bridge.jsonl").relative_to(ROOT).as_posix(),
        },
        "errors": errors,
    }
    write_json(out_dir / "report.json", report)
    print(json.dumps({"ok": not errors, "status": report["status"], "profile": profile, "captures": len(frame_refs), "draw_calls_max": max_draw, "errors": errors}, ensure_ascii=False))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
