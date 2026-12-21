#!/usr/bin/env python3
"""Verify background-only real-frame capture, window audits and performance budget."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
OUT_DEFAULT = ROOT / "evidence" / "full-landing-2026-12-21" / "render-capture" / "performance-budget.json"


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=str(ROOT))
    parser.add_argument("--out", default=str(OUT_DEFAULT))
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    out = Path(args.out).resolve()
    errors: list[str] = []
    budget_path = root / "verification/PERFORMANCE-BUDGET.json"
    try:
        budget = read_json(budget_path)
    except Exception as exc:  # noqa: BLE001
        raise SystemExit(f"missing/invalid performance budget: {exc}")
    limits = budget.get("budgets") or {}
    profiles: dict[str, Any] = {}
    tree_digests: set[str] = set()
    for profile in ("painted-frontier", "inked-myth"):
        report_path = root / f"evidence/render-capture/{profile}/report.json"
        if not report_path.is_file():
            errors.append(f"missing report {profile}")
            continue
        report = read_json(report_path)
        rend = report.get("rendering") or {}
        audit = report.get("window_audit") or {}
        if report.get("ok") is not True or report.get("status") != "REAL_OFFSCREEN_RENDER_JOURNEY_VERIFIED_LOCAL":
            errors.append(f"{profile}: report not ok")
        if report.get("background_only") is not True or report.get("foreground_window_used") is not False:
            errors.append(f"{profile}: background/foreground invariant failed")
        if report.get("visible_window_used") is not False or report.get("physical_input_used") is not False:
            errors.append(f"{profile}: visible/physical input invariant failed")
        if audit.get("background_only_observed") is not True or audit.get("foreground_is_game_any") is not False:
            errors.append(f"{profile}: OS window audit failed")
        if int(report.get("journey", {}).get("frame_count") or 0) < int(limits.get("min_captured_frames", 20)):
            errors.append(f"{profile}: too few captures")
        if report.get("project_tree_digest"):
            tree_digests.add(str(report["project_tree_digest"]))
        else:
            errors.append(f"{profile}: project_tree_digest missing")
        draw = int(rend.get("draw_calls_max") or 0)
        prim = int(rend.get("primitives_max") or 0)
        mean_ms = float(rend.get("frame_time_ms_mean") or 0.0)
        p95_ms = float(rend.get("frame_time_ms_p95") or 0.0)
        fps = float(rend.get("fps_from_mean_delta") or 0.0)
        if draw <= 0 or draw > int(limits.get("max_draw_calls", 1000)):
            errors.append(f"{profile}: draw calls outside budget ({draw})")
        if prim > int(limits.get("max_primitives", 20000)):
            errors.append(f"{profile}: primitives outside budget ({prim})")
        if mean_ms <= 0 or mean_ms > float(limits.get("mean_frame_ms_max", 40.0)):
            errors.append(f"{profile}: mean frame time outside budget ({mean_ms})")
        if p95_ms <= 0 or p95_ms > float(limits.get("p95_frame_ms_max", 50.0)):
            errors.append(f"{profile}: p95 frame time outside budget ({p95_ms})")
        if fps < float(limits.get("min_measured_fps", 25.0)):
            errors.append(f"{profile}: measured fps below floor ({fps})")
        if int(rend.get("sfx_plays") or 0) < int(limits.get("min_sfx_plays", 1)):
            errors.append(f"{profile}: no sfx play requests")
        if int(rend.get("animation_plays") or 0) + int(rend.get("enemy_attack_animations") or 0) < int(limits.get("min_animation_plays", 1)):
            errors.append(f"{profile}: no animation plays")
        audio_driver = str(rend.get("audio_driver") or "")
        required_driver = str(limits.get("require_audio_driver") or "")
        if required_driver and audio_driver.upper() != required_driver.upper():
            errors.append(f"{profile}: audio driver {audio_driver!r} != {required_driver!r}")
        if int(rend.get("audio_cue_events") or 0) < int(limits.get("min_audio_cues", 1)):
            errors.append(f"{profile}: too few audio cue events")
        if int(rend.get("audio_sync_groups") or 0) < int(limits.get("min_audio_sync_groups", 1)):
            errors.append(f"{profile}: too few audio sync groups")
        if int(rend.get("audio_sync_resolved") or 0) != int(rend.get("audio_sync_groups") or -1):
            errors.append(f"{profile}: unresolved audio sync group")
        if int(rend.get("audio_sync_max_frame_skew") or 0) > int(limits.get("max_audio_sync_frame_skew", 1)):
            errors.append(f"{profile}: audio sync skew above budget")
        if int(rend.get("input_latency_samples") or 0) < int(limits.get("min_input_latency_samples", 1)):
            errors.append(f"{profile}: too few input latency samples")
        if float(rend.get("input_latency_ms_mean") or 999.0) > float(limits.get("max_input_latency_ms_mean", 20.0)):
            errors.append(f"{profile}: input latency mean above budget")
        if float(rend.get("input_latency_ms_p95") or 999.0) > float(limits.get("max_input_latency_ms_p95", 60.0)):
            errors.append(f"{profile}: input latency p95 above budget")
        profiles[profile] = {
            "report": report_path.relative_to(root).as_posix(),
            "draw_calls_max": draw, "primitives_max": prim,
            "frame_time_ms_mean": mean_ms, "frame_time_ms_p95": p95_ms,
            "fps_from_mean_delta": fps, "fps_monitor": rend.get("fps_monitor"),
            "sfx_plays": rend.get("sfx_plays"),
            "animation_plays": rend.get("animation_plays"),
            "enemy_attack_animations": rend.get("enemy_attack_animations"),
            "audio_driver": audio_driver,
            "audio_cue_events": rend.get("audio_cue_events"),
            "audio_sync_groups": rend.get("audio_sync_groups"),
            "audio_sync_resolved": rend.get("audio_sync_resolved"),
            "audio_sync_max_frame_skew": rend.get("audio_sync_max_frame_skew"),
            "input_latency_samples": rend.get("input_latency_samples"),
            "input_latency_ms_mean": rend.get("input_latency_ms_mean"),
            "input_latency_ms_p95": rend.get("input_latency_ms_p95"),
            "input_latency_ms_max": rend.get("input_latency_ms_max"),
            "captures": report.get("journey", {}).get("frame_count"),
            "background_only_observed": audit.get("background_only_observed"),
            "project_tree_digest": report.get("project_tree_digest"),
        }
    if len(tree_digests) != 1:
        errors.append("profile renders do not share one project tree digest")
    inventory = root / "evidence/delivery-fullstack/local-private-inventory.json"
    inventory_tree = None
    if inventory.is_file():
        inventory_tree = read_json(inventory).get("project_tree_digest")
        if tree_digests and inventory_tree not in tree_digests:
            errors.append("delivery build project tree digest differs from rendered journeys")
    else:
        errors.append("delivery local inventory missing")
    result = {
        "schema_version": 1, "kind": "CNPGP_RENDER_PERFORMANCE_WINDOW_AUDIT",
        "status": "RENDER_PERFORMANCE_BUDGET_PASS_LOCAL" if not errors else "FAIL_CLOSED",
        "ok": not errors,
        "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_PERFORMANCE_BUDGET",
        "budget_ref": budget_path.relative_to(root).as_posix(),
        "budget_profile": budget.get("profile_id"),
        "budget": limits,
        "budget_scope_note": budget.get("scope_note"),
        "profiles": profiles,
        "shared_project_tree_digest": next(iter(tree_digests)) if len(tree_digests) == 1 else None,
        "delivery_inventory_tree_digest": inventory_tree,
        "errors": errors,
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"ok": not errors, "status": result["status"], "errors": errors}, ensure_ascii=False))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
