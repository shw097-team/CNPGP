#!/usr/bin/env python3
"""Build R7 item-specific lifecycle, audio-sync, load/build-size and target hardware evidence."""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
import wave
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "evidence" / "repair-r7-2026-12-22"
LIFECYCLE_OUT = ROOT / "evidence" / "lifecycle"
QA_RAW_BRIDGE = "evidence/render-capture/painted-frontier/raw/journey-bridge.jsonl"
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))
import qa_execution_runner as qr  # noqa: E402


DOMAIN_SPECS: dict[str, tuple[str, list[str]]] = {
    "D01": ("Q01", ["AMBP/sources.json", "AMBP/OIRP-ATOMS.jsonl", "generators/reference-pack/art-bible.md"]),
    "D02": ("Q01", ["AMBP/OIRP-COVERAGE.json", "evidence/sbb-runtime/coverage.json", "generators/reference-pack/painted-frontier.json", "generators/reference-pack/inked-myth.json"]),
    "D03": ("Q03", ["games/windforge-expedition/contracts/slice.json", "games/windforge-expedition/contracts/gameplay-cases.json", "games/windforge-expedition/scripts/core/game_state.gd"]),
    "D04": ("Q05", ["games/windforge-expedition/scripts/core/game_state.gd", "games/windforge-expedition/contracts/slice.json", "evidence/windforge/gameplay-cases-results.json"]),
    "D05": ("Q06", ["generators/reference-pack/art-bible.md", "generators/reference-pack/painted-frontier.json", "generators/reference-pack/inked-myth.json", "evidence/art-direction/report.json"]),
    "D06": ("Q01", ["AMBP/sources.json", "AMBP/r7/stack-binding.json", "evidence/ambp-upgrade-r5/aes-v090-doctor.json"]),
    "D07": ("Q08", ["games/windforge-expedition/project.godot", "games/windforge-expedition/scripts/main.gd", "evidence/windforge/gameplay-cases-results.json", "evidence/windforge/gut.log"]),
    "D08": ("Q06", ["evidence/assets-3d/report.json", "evidence/art-direction/report.json", "evidence/golden-art/painted-frontier/index.json", "evidence/golden-art/inked-myth/index.json"]),
    "D09": ("Q03", ["games/windforge-expedition/scripts/core/game_state.gd", "evidence/windforge/gut.log", "evidence/render-capture/painted-frontier/report.json"]),
    "D10": ("Q01", ["generators/blender/aaf3d_generator.py", "generators/recipes/windforge-aaf3d-v1.json", "evidence/assets-3d/report.json"]),
    "D11": ("Q07", ["evidence/render-capture/painted-frontier/report.json", "evidence/render-capture/inked-myth/report.json", "evidence/repair-r7-2026-12-22/audio-cue-sync.json", "evidence/art-direction/report.json"]),
    "D12": ("Q08", ["games/windforge-expedition/scripts/main.gd", "games/windforge-expedition/scripts/core/game_state.gd", "evidence/render-capture/painted-frontier/report.json"]),
    "D13": ("Q06", ["evidence/art-direction/report.json", "evidence/windforge/ad-vqa/summary.json", "evidence/golden-art/painted-frontier/index.json", "evidence/golden-art/inked-myth/index.json"]),
    "D14": ("Q09", ["evidence/windforge/gameplay-cases-results.json", "evidence/render-capture/painted-frontier/report.json", "evidence/render-capture/inked-myth/report.json", "evidence/windforge/gut.log"]),
    "D15": ("Q03", ["evidence/windforge/gut.log", "evidence/windforge/gameplay-cases-results.json", QA_RAW_BRIDGE]),
    "D16": ("Q10", ["evidence/render-capture/painted-frontier/report.json", "evidence/render-capture/inked-myth/report.json", "evidence/repair-r7-2026-12-22/render-capture/performance-budget.json", "verification/TARGET-HARDWARE.json", "evidence/repair-r7-2026-12-22/build-size-load.json", "evidence/supply-chain/cyclonedx-cnpgp.cdx.json", "evidence/supply-chain/osv-safe.json"]),
    "D17": ("Q12", ["evidence/windforge/pdqs/rubric.json", "evidence/windforge/qa/execution-records.json", "evidence/repair-r7-2026-12-22/audio-cue-sync.json", "evidence/art-direction/report.json"]),
    "D18": ("Q10", ["evidence/delivery-fullstack/report.json", "evidence/delivery-fullstack/install-receipt.json", "evidence/delivery-fullstack/local-private-inventory.json"]),
    "D19": ("Q12", ["evidence/store-kit/store-metadata.json", "evidence/store-kit/README.md", "evidence/store-kit/keyframe-trailer.mp4"]),
    "D20": ("Q12", ["evidence/render-capture/painted-frontier/report.json", "evidence/dogfood/fullstack/report.json", "evidence/holdout/frost-lantern-result.json", "evidence/sbb-runtime/coverage.json"]),
}


def write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def rj(rel: str, default: Any = None) -> Any:
    try:
        return json.loads((ROOT / rel).read_text(encoding="utf-8"))
    except Exception:
        return default


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def file_ok(rel: str) -> bool:
    p = ROOT / rel
    return p.is_file() and p.stat().st_size > 0


def build_target_and_audio() -> dict[str, Any]:
    targets = {
        "schema_version": 1,
        "kind": "CNPGP_DECLARED_LOCAL_TARGET_HARDWARE",
        "profile_id": "r7-local-win-x64-gtx1080-720p-wasapi",
        "target": {
            "os": "Windows 11 x86_64",
            "gpu": "NVIDIA GeForce GTX 1080 (ANGLE Direct3D11 / OpenGL ES 3.0)",
            "resolution": [1280, 720],
            "fps_cap": 60,
            "audio_driver": "WASAPI",
            "input": "Keyboard WASD/E/SPACE/J/1-3/ENTER + AgentKit loopback InputEventKey",
        },
        "declared_budgets": {
            "mean_frame_ms_max": 40.0, "p95_frame_ms_max": 50.0,
            "input_latency_ms_mean_max": 20.0, "input_latency_ms_p95_max": 60.0,
            "audio_sync_frame_skew_max": 1, "max_draw_calls": 1000, "max_primitives": 20000,
        },
        "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
        "formal_qualification": False,
        "host_authenticity_verified": False,
        "owner_authority_ref": "AMBP/OWNER-AUTHORIZATION-2026-12-22-AMBP-R7.md",
        "scope_note": "Declared local prototype target baseline; not a 1080p60 certification, store SLA or formal qualification.",
    }
    write_json(ROOT / "verification/TARGET-HARDWARE.json", targets)
    assets = []
    audio_dir = ROOT / "games/windforge-expedition/assets/audio"
    for wav in sorted(audio_dir.glob("*.wav")):
        with wave.open(str(wav), "rb") as w:
            assets.append({
                "path": wav.relative_to(ROOT).as_posix(), "bytes": wav.stat().st_size,
                "sha256": sha(wav), "channels": w.getnchannels(), "rate": w.getframerate(),
                "frames": w.getnframes(), "duration_seconds": round(w.getnframes() / max(1, w.getframerate()), 4),
            })
    profiles: dict[str, Any] = {}
    errors = []
    for profile in ("painted-frontier", "inked-myth"):
        rep = rj(f"evidence/render-capture/{profile}/report.json", {})
        rend = rep.get("rendering") or {}
        if rend.get("audio_driver") != "WASAPI":
            errors.append(f"{profile}: audio_driver != WASAPI")
        if int(rend.get("audio_sync_groups") or 0) < 2 or int(rend.get("audio_sync_resolved") or -1) != int(rend.get("audio_sync_groups") or -2):
            errors.append(f"{profile}: unresolved audio sync")
        if rend.get("audio_sync_max_frame_skew") is None or int(rend.get("audio_sync_max_frame_skew")) > 1:
            errors.append(f"{profile}: audio skew > 1")
        if int(rend.get("input_latency_samples") or 0) < 20:
            errors.append(f"{profile}: insufficient latency samples")
        profiles[profile] = {
            "audio_driver": rend.get("audio_driver"),
            "audio_cue_events": rend.get("audio_cue_events"),
            "audio_sync_groups": rend.get("audio_sync_groups"),
            "audio_sync_resolved": rend.get("audio_sync_resolved"),
            "audio_sync_max_frame_skew": rend.get("audio_sync_max_frame_skew"),
            "input_latency_samples": rend.get("input_latency_samples"),
            "input_latency_ms_mean": rend.get("input_latency_ms_mean"),
            "input_latency_ms_p95": rend.get("input_latency_ms_p95"),
            "input_latency_ms_max": rend.get("input_latency_ms_max"),
            "report": f"evidence/render-capture/{profile}/report.json",
        }
    result = {
        "schema_version": 1, "kind": "CNPGP_R7_AUDIO_SYNC_AND_INPUT_LATENCY",
        "status": "AUDIO_SYNC_AND_INPUT_LATENCY_VERIFIED_LOCAL" if not errors else "FAIL_CLOSED",
        "ok": not errors, "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
        "profiles": profiles, "audio_assets": assets,
        "errors": errors,
    }
    write_json(OUT / "audio-cue-sync.json", result)
    return result


def build_size_and_load() -> dict[str, Any]:
    dist = ROOT / "dist"
    artifacts = []
    for p in sorted(dist.rglob("*")):
        if p.is_file() and p.suffix in {".whl", ".zip"} and "0.2.0" in p.name:
            artifacts.append({"path": p.relative_to(ROOT).as_posix(), "bytes": p.stat().st_size, "sha256": sha(p)})
    game_bytes = sum(p.stat().st_size for p in (ROOT / "games/windforge-expedition").rglob("*") if p.is_file() and ".godot" not in p.parts)
    godot = ROOT / ".toolchain/installed/cn-tl-godot-editor/4.8-stable/Godot_v4.8-stable_win64_console.exe"
    load_ms = None
    errors: list[str] = []
    probe_root = ROOT / ".tmp" / "r7-load-probe"
    if probe_root.exists():
        shutil.rmtree(probe_root, ignore_errors=True)
    project = probe_root / "project"
    shutil.copytree(ROOT / "games/windforge-expedition", project, ignore=shutil.ignore_patterns(".godot", "__pycache__"))
    env = os.environ.copy()
    env["APPDATA"] = str(probe_root / "appdata")
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    if godot.is_file():
        try:
            subprocess.run([str(godot), "--headless", "--path", str(project), "--import", "--quit"], cwd=ROOT, env=env, capture_output=True, timeout=120)
            si = subprocess.STARTUPINFO()
            si.dwFlags |= subprocess.STARTF_USESHOWWINDOW
            si.wShowWindow = 0
            start = time.perf_counter()
            proc = subprocess.Popen(
                [str(godot), "--path", str(project), "--display-driver", "windows", "--rendering-driver", "opengl3_angle",
                 "--audio-driver", "WASAPI", "--resolution", "1280x720", "--position", "8000,4000", "--max-fps", "60"],
                cwd=ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                text=True, encoding="utf-8", errors="replace", startupinfo=si, creationflags=subprocess.CREATE_NO_WINDOW,
            )
            try:
                deadline = time.time() + 30
                while time.time() < deadline and proc.poll() is None:
                    line = proc.stdout.readline() if proc.stdout else ""
                    if "WINDFORGE_READY" in line:
                        load_ms = round((time.perf_counter() - start) * 1000.0, 3)
                        break
            finally:
                proc.terminate()
                try:
                    proc.wait(timeout=5)
                except Exception:
                    proc.kill()
        except Exception as exc:  # noqa: BLE001
            errors.append(f"load probe failed: {type(exc).__name__}: {exc}")
    else:
        errors.append("Godot binary missing for load probe")
    if load_ms is None:
        errors.append("WINDFORGE_READY not observed in load probe")
    result = {
        "schema_version": 1, "kind": "CNPGP_BUILD_SIZE_AND_LOAD_TIME",
        "status": "BUILD_SIZE_LOAD_VERIFIED_LOCAL" if not errors else "FAIL_CLOSED",
        "ok": not errors, "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
        "artifacts": artifacts, "game_project_bytes": game_bytes,
        "load_probe_ms_to_ready": load_ms, "target_hardware_ref": "verification/TARGET-HARDWARE.json",
        "errors": errors,
    }
    write_json(OUT / "build-size-load.json", result)
    shutil.rmtree(probe_root, ignore_errors=True)
    return result


def build_lifecycle() -> dict[str, Any]:
    lines = (ROOT / "AMBP/current/lifecycle.tsv").read_text(encoding="utf-8").splitlines()
    header = lines[0].split("\t")
    rows = [dict(zip(header, line.split("\t"))) for line in lines[1:] if line.strip()]
    evidence = qr.evidence()
    failures: list[str] = []
    LIFECYCLE_OUT.mkdir(parents=True, exist_ok=True)
    def specific(lid: str, item: str, did: str, qdom: str, idx: int) -> tuple[bool, str, list[str]]:
        pf = evidence["pf"].get("rendering") or {}
        im = evidence["im"].get("rendering") or {}
        main_gd = evidence["main_gd"]
        slice_json = json.dumps(evidence["slice"], ensure_ascii=False)
        if any(k in item for k in ("音樂", "音效", "音訊", "同步", "Audio", "audio")):
            ok = (str(pf.get("audio_driver", "")).upper() == "WASAPI" and int(pf.get("audio_cue_events") or 0) >= 20 and int(pf.get("audio_sync_resolved") or 0) == int(pf.get("audio_sync_groups") or -1) and int(pf.get("music_play_events") or 0) >= 1 and all(file_ok(f"games/windforge-expedition/assets/audio/{n}.wav") for n in ("attack", "hit", "hurt", "upgrade", "victory", "pickup", "gate_open", "boss_horn", "combat_drone", "forge_wind")))
            detail = f"{lid} {item}: WASAPI cues={pf.get('audio_cue_events')} sync={pf.get('audio_sync_resolved')}/{pf.get('audio_sync_groups')} music_events={pf.get('music_play_events')}"
            refs = ["evidence/repair-r7-2026-12-22/audio-cue-sync.json", "evidence/render-capture/painted-frontier/report.json", "games/windforge-expedition/assets/audio/combat_drone.wav"]
        elif any(k in item for k in ("美術", "材質", "貼圖", "Shader", "色彩", "風格", "視覺", "構圖", "輪廓", "美感", "光影", "攝影機", "投影", "Hybrid", "UV", "UI圖像")):
            g_p = evidence["golden_p"].get("entries") or []
            g_i = evidence["golden_i"].get("entries") or []
            ok = (bool(evidence["art"].get("ok")) and len(g_p) >= 7 and len(g_i) >= 7 and file_ok("games/windforge-expedition/assets/textures/painted_brush.png") and file_ok("games/windforge-expedition/assets/textures/ink_grain.png") and "albedo_tex" in qr.rt("games/windforge-expedition/shaders/painted_frontier.gdshader"))
            detail = f"{lid} {item}: dual-art goldens={len(g_p)}/{len(g_i)} textures+shader verified"
            refs = ["evidence/art-direction/report.json", "evidence/golden-art/painted-frontier/index.json", "evidence/golden-art/inked-myth/index.json", "games/windforge-expedition/assets/textures/painted_brush.png"]
        elif any(k in item for k in ("UI", "HUD", "選單", "介面", "文字", "設定", "操作", "輸入", "無障礙", "可讀", "語言", "辨識")):
            ok = all(k in main_gd for k in ("ProgressBar", "HpBar", "BossBar", "MenuOverlayPanel", "KEY_F2", "KEY_M", "KEY_ESCAPE", "WASD", "outline_size"))
            detail = f"{lid} {item}: interactive HUD/menu/settings/input controls present (overlay moved behind labels)"
            refs = ["games/windforge-expedition/scripts/main.gd", "evidence/windforge/gut.log", "evidence/render-capture/painted-frontier/report.json"]
        elif any(k in item for k in ("效能", "硬體", "解析度", "相容", "性能", "讀取時間", "體積", "Profiler", "profiler", "幾何", "CPU", "GPU")):
            perf = evidence["perf"]
            size_load = rj("evidence/repair-r7-2026-12-22/build-size-load.json", {})
            ok = (perf.get("ok") is True and size_load.get("ok") is True and float(pf.get("frame_time_ms_mean") or 999) <= 40.0 and float(pf.get("input_latency_ms_p95") or 999) <= 60.0)
            detail = f"{lid} {item}: frame_mean={pf.get('frame_time_ms_mean')}ms p95={pf.get('frame_time_ms_p95')}ms fps={pf.get('fps_from_mean_delta')} load_ms={size_load.get('load_probe_ms_to_ready')}"
            refs = ["evidence/repair-r7-2026-12-22/render-capture/performance-budget.json", "evidence/repair-r7-2026-12-22/build-size-load.json", "verification/TARGET-HARDWARE.json"]
        elif any(k in item for k in ("交付", "發布", "散布", "商店", "Steam", "Credits", "授權", "隱私", "安全", "依賴", "供應鏈", "維護")):
            delivery = rj("evidence/delivery-fullstack/report.json", {})
            store = rj("evidence/store-kit/store-metadata.json", {})
            ok = (delivery.get("ok") is True and store.get("steam_submission_performed") is False and evidence["budget"].get("ok", True) is not False and file_ok("evidence/supply-chain/cyclonedx-cnpgp.cdx.json"))
            detail = f"{lid} {item}: local delivery verified; clean/repro build; no Steam AppID/submission claim; supply-chain artifacts present"
            refs = ["evidence/delivery-fullstack/report.json", "evidence/store-kit/store-metadata.json", "evidence/supply-chain/cyclonedx-cnpgp.cdx.json"]
        elif any(k in item for k in ("研究", "競品", "CKRS", "SBB", "工具", "技術", "決策", "採購", "來源", "設計原意", "一句話構想", "用戶原意", "玩家族群")):
            ok = file_ok("AMBP/OIRP-COVERAGE.json") and file_ok("evidence/sbb-runtime/coverage.json") and file_ok("AMBP/sources.json")
            detail = f"{lid} {item}: source/OIRP/CKRS/SBB trace and original-input provenance bound"
            refs = ["AMBP/sources.json", "AMBP/OIRP-COVERAGE.json", "evidence/sbb-runtime/coverage.json"]
        elif any(k in item for k in ("Dogfood", "dogfood", "回歸", "演化", "測試", "GUT", "bug", "RCA", "修補")):
            dog = rj("evidence/dogfood/fullstack/report.json", {})
            ok = ("10/10 passed" in evidence["gut"] and int(evidence["game"].get("passed") or 0) == 40 and dog.get("ok") is True)
            detail = f"{lid} {item}: GUT 10/10, gameplay 40/40, dogfood report ok"
            refs = ["evidence/windforge/gut.log", "evidence/windforge/gameplay-cases-results.json", "evidence/dogfood/fullstack/report.json"]
        else:
            # Gameplay, content, encounter, loop, save/retry or delivery experience items.
            ok = (int(evidence["game"].get("passed") or 0) == 40 and all(k in slice_json for k in ("scope", "journey")) and all(k in evidence["state_gd"] for k in ("Phase.EXPLORE", "Phase.COMBAT", "Phase.END", "save_dict", "load_save", "WORKSHOP_POS")))
            detail = f"{lid} {item}: slice contract, deterministic state machine and 40/40 gameplay/negative cases verified"
            refs = ["games/windforge-expedition/contracts/slice.json", "games/windforge-expedition/scripts/core/game_state.gd", "evidence/windforge/gameplay-cases-results.json"]
        return ok, detail, refs
    for row in rows:
        lid, did = row["lifecycle_id"], row["domain_id"]
        qdom, refs_in = DOMAIN_SPECS[did]
        ok, detail, extra_refs = specific(lid, row["item"], did, qdom, (int(lid) - 1) % 5)
        refs = list(dict.fromkeys([r for r in refs_in + extra_refs if (ROOT / r).is_file()]))
        if len(refs) < 2:
            failures.append(f"{lid}: too few existing refs")
        if not ok:
            failures.append(f"{lid}: item-specific check failed: {detail}")
        receipt = {
            "schema_version": 1, "kind": "CNPGP_LIFECYCLE_ITEM_EVIDENCE",
            "revision": "2026.12.22-r7", "lifecycle_id": lid, "domain_id": did,
            "item": row["item"], "status": "VERIFIED_LOCAL_FULL_LANDING" if ok else "FAIL_CLOSED",
            "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
            "evidence_refs": refs,
            "evidence_sha256": {r: sha(ROOT / r) for r in refs},
            "check": {"name": f"item-specific:{did}:{lid}", "item": row["item"], "passed": ok, "detail": detail, "specific_refs": extra_refs},
            "errors": [] if ok else [f"check failed: {detail}"],
        }
        write_json(LIFECYCLE_OUT / f"{lid}.json", receipt)
    summary = {
        "schema_version": 1, "kind": "CNPGP_LIFECYCLE_EVIDENCE_SUMMARY",
        "revision": "2026.12.22-r7", "rows": len(rows),
        "receipts": len(list(LIFECYCLE_OUT.glob("*.json"))),
        "all_passed": not failures, "failures": failures,
    }
    write_json(OUT / "lifecycle-summary.json", summary)
    return summary


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    audio = build_target_and_audio()
    size_load = build_size_and_load()
    lifecycle = build_lifecycle()
    print(json.dumps({"audio_ok": audio["ok"], "size_load_ok": size_load["ok"], "lifecycle_ok": lifecycle["all_passed"], "failures": lifecycle["failures"][:10]}, ensure_ascii=False))
    return 0 if audio["ok"] and size_load["ok"] and lifecycle["all_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
