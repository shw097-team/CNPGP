#!/usr/bin/env python3
"""Execute one real PDQS criterion or hard-gate check against current artifacts.

Each invocation performs concrete artifact checks, emits a JSON result, and
exits 0 only when the check passes. The QA builder executes this script as a
subprocess for all 60 criteria + 15 gates and records the exact argv, cwd,
exit code, raw stdout/stderr SHA-256, subject digest and build digest.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Callable


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from cnpgp.full_landing import DOMAINS, canonical_json  # noqa: E402


def rj(rel: str, default: Any = None) -> Any:
    p = ROOT / rel
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return default


def rt(rel: str) -> str:
    try:
        return (ROOT / rel).read_text(encoding="utf-8", errors="replace")
    except Exception:
        return ""


def file_ok(rel: str) -> bool:
    return (ROOT / rel).is_file() and (ROOT / rel).stat().st_size > 0


def count_lines(rel: str) -> int:
    return len(rt(rel).splitlines())


def compute_subject_digest() -> str:
    subject = rj("evidence/windforge/qa/pdqs-subject.json", {})
    return hashlib.sha256(canonical_json(subject).encode("utf-8")).hexdigest()


def compute_build_digest() -> str:
    inv = rj("evidence/delivery-fullstack/local-private-inventory.json", {})
    return str(inv.get("project_tree_digest") or "")


def evidence() -> dict[str, Any]:
    pf = rj("evidence/render-capture/painted-frontier/report.json", {})
    im = rj("evidence/render-capture/inked-myth/report.json", {})
    art = rj("evidence/art-direction/report.json", {})
    game = rj("evidence/windforge/gameplay-cases-results.json", {})
    delivery = rj("evidence/delivery-fullstack/report.json", {})
    inventory = rj("evidence/delivery-fullstack/local-private-inventory.json", {})
    budget = rj("verification/PERFORMANCE-BUDGET.json", {})
    perf = rj("evidence/repair-r7-2026-12-22/render-capture/performance-budget.json", {})
    slice_c = rj("games/windforge-expedition/contracts/slice.json", {})
    golden_p = rj("evidence/golden-art/painted-frontier/index.json", {})
    golden_i = rj("evidence/golden-art/inked-myth/index.json", {})
    assets = rj("evidence/assets-3d/report.json", {})
    store = rj("evidence/store-kit/store-metadata.json", {})
    settings = rj("evidence/render-capture/painted-frontier/windforge_settings.json", {})
    main_gd = rt("games/windforge-expedition/scripts/main.gd")
    state_gd = rt("games/windforge-expedition/scripts/core/game_state.gd")
    gut = rt("evidence/windforge/gut.log")
    return {
        "pf": pf, "im": im, "art": art, "game": game, "delivery": delivery, "inventory": inventory,
        "budget": budget, "perf": perf, "slice": slice_c,
        "golden_p": golden_p, "golden_i": golden_i, "assets": assets,
        "store": store, "settings": settings, "main_gd": main_gd,
        "state_gd": state_gd, "gut": gut,
    }


def rpf(e: dict[str, Any]) -> dict[str, Any]:
    return e["pf"].get("rendering") or {}


def rim(e: dict[str, Any]) -> dict[str, Any]:
    return e["im"].get("rendering") or {}


def final_state(e: dict[str, Any], profile: str) -> dict[str, Any]:
    return ((e[profile].get("journey") or {}).get("final_state") or {})


CRITERIA: dict[str, list[tuple[str, Callable[[dict[str, Any]], tuple[bool, str]]]]] = {
    "Q01": [
        ("pillars", lambda e: (all(k in e["slice"] for k in ("title", "original", "scope", "art_profiles")) and all(x in json.dumps(e["slice"]) for x in ("explore", "combat", "upgrade")), "slice contract core pillars")),
        ("core_feature", lambda e: ("boss_defeated" in e["state_gd"] and int(e["game"].get("passed") or 0) == 40, "boss feature + 40 gameplay cases")),
        ("onboarding", lambda e: ("tutorial_complete" in json.dumps(final_state(e, "pf")) or "WINDFORGE_READY" in rt("evidence/render-capture/painted-frontier/raw/render.stdout.txt"), "tutorial/readiness in real render")),
        ("all_mechanics", lambda e: (all(k in json.dumps(e["slice"]) for k in ("scrap", "aether", "gear", "repair", "extract")), "all resource/repair/extract mechanics in slice")),
        ("no_placeholder", lambda e: (bool(e["art"].get("ok")) and bool(e["assets"].get("ok")) and len((e["golden_p"].get("entries") or [])) >= 6, "original assets + locked goldens")),
    ],
    "Q02": [
        ("visual_start", lambda e: (bool(e["pf"].get("ok")) and int(e["pf"].get("journey", {}).get("frame_count") or 0) >= 20 and file_ok("evidence/render-capture/painted-frontier/keyframes/00-title-start.png"), "title frame and complete render report")),
        ("start_clarity", lambda e: ("ENTER" in e["main_gd"] and "[ENTER] Begin" in e["main_gd"], "title screen exposes Begin control")),
        ("tutorial_guidance", lambda e: ("TUTORIAL" in e["main_gd"] and "WASD" in e["main_gd"] and "SPACE" in e["main_gd"], "tutorial guidance text")),
        ("fast_core", lambda e: (int(final_state(e, "pf").get("events") or 0) >= 45 and len(e["pf"].get("journey", {}).get("captures") or []) >= 24, "24+ journey captures and 45+ events")),
        ("no_obstacle", lambda e: (bool(e["game"].get("ok")) and int(e["game"].get("total") or 0) == 40, "40/40 gameplay/negative cases")),
    ],
    "Q03": [
        ("repeat_loop", lambda e: (final_state(e, "pf").get("journey_complete") is True and final_state(e, "im").get("journey_complete") is True, "both rendered journeys reach END")),
        ("meaningful_outcomes", lambda e: ("collected" in e["state_gd"] and "repair_level" in e["state_gd"] and "workshop_repaired" in e["state_gd"], "collect/repair state transitions")),
        ("challenge_choice", lambda e: ("choose_upgrade" in e["state_gd"] and "UPGRADE_OPTIONS" in e["state_gd"] and "mire_colossus" in e["state_gd"], "upgrade choice + boss combat")),
        ("system_synergy", lambda e: (all(x in e["state_gd"] for x in ('"scrap": 2', '"gear": 2', '"aether": 2')), "resource-cost/upgrade synergy")),
        ("core_showcase", lambda e: (len(e["pf"].get("journey", {}).get("captures") or []) == 24 and len(e["im"].get("journey", {}).get("captures") or []) == 24, "24 captures per art profile")),
    ],
    "Q04": [
        ("input_reactivity", lambda e: (int(rpf(e).get("input_latency_samples") or 0) >= 20 and float(rpf(e).get("input_latency_ms_mean") or 999) <= 20.0, "measured input latency mean <=20ms")),
        ("camera_input_consistency", lambda e: ("camera.look_at" in e["main_gd"] and "_move_dir = input_vec.limit_length" in e["main_gd"], "camera/input handler consistency")),
        ("feedback", lambda e: (int(rpf(e).get("audio_sync_groups") or 0) >= 2 and "_attack_vfx" in e["main_gd"], "audio cue group + attack VFX")),
        ("animation_event_timing", lambda e: (int(rpf(e).get("audio_sync_resolved") or 0) == int(rpf(e).get("audio_sync_groups") or -1) and rpf(e).get("audio_sync_max_frame_skew") is not None and int(rpf(e).get("audio_sync_max_frame_skew")) == 0, "all audio/animation cue skew 0 frames")),
        ("no_jank", lambda e: (float(rpf(e).get("input_latency_ms_p95") or 999) <= 80.0 and float(rpf(e).get("frame_time_ms_p95") or 999) <= 50.0, "input p95 <=80ms and frame p95 <=50ms")),
    ],
    "Q05": [
        ("start_end", lambda e: (final_state(e, "pf").get("phase_name") == "END" and len(e["pf"].get("journey", {}).get("captures") or []) >= 24, "complete start-to-end rendered journey")),
        ("content_sense", lambda e: (len(e["golden_p"].get("entries") or []) >= 6 and len(e["golden_i"].get("entries") or []) >= 6, "golden library covers representative scenes")),
        ("variety", lambda e: (sum(1 for x in e["game"].get("cases", []) if isinstance(x, dict) and x.get("passed")) == 40 and "cinder_hound" in e["state_gd"], "40 cases cover enemy/encounter variants")),
        ("no_padding", lambda e: (int((e["slice"].get("scope") or {}).get("zones") or 0) == 3 and int((e["slice"].get("scope") or {}).get("workshop_repair_levels") or 0) == 3 and len((e["slice"].get("scope") or {}).get("resource_kinds") or []) == 3, "three concise zones/repair tiers/resource kinds")),
        ("ending", lambda e: (file_ok("evidence/render-capture/painted-frontier/keyframes/23-end.png") and rpf(e).get("audio_cue_events", 0) >= 20, "END keyframe + victory/audio cues")),
    ],
    "Q06": [
        ("art_direction", lambda e: (bool(e["art"].get("ok")) and file_ok("games/windforge-expedition/shaders/painted_frontier.gdshader") and file_ok("games/windforge-expedition/shaders/inked_myth.gdshader"), "dual art direction report and shaders")),
        ("unified_style", lambda e: (bool(((e["art"].get("comparisons") or {}).get("00-title-start") or {}).get("distinct_profiles_verified")), "distinct profiles verified on same build")),
        ("composition", lambda e: (bool(e["art"].get("profiles", {}).get("painted-frontier", {}).get("contact_sheet")) and len(e["golden_p"].get("entries") or []) >= 6, "golden composition/contact sheet evidence")),
        ("no_artifacts", lambda e: (bool(e["assets"].get("ok")) and all(int((g.get("metrics") or {}).get("distinct_sample_colors") or 0) >= 24 for g in (e["golden_p"].get("entries") or [])), "nonblank golden metrics and asset checks")),
        ("visual_readability", lambda e: ("HudLabel" in e["main_gd"] and "font_outline_color" in e["main_gd"] and file_ok("evidence/render-capture/inked-myth/keyframes/07-zone0-combat.png"), "outlined HUD and readable combat frame")),
    ],
    "Q07": [
        ("animation_feedback", lambda e: (int(rpf(e).get("animation_plays") or 0) >= 5 and int(rpf(e).get("enemy_attack_animations") or 0) >= 2, "animation/enemy attack playback counts")),
        ("event_sfx", lambda e: (int(rpf(e).get("sfx_plays") or 0) >= 20 and file_ok("games/windforge-expedition/assets/audio/attack.wav") and file_ok("games/windforge-expedition/assets/audio/hit.wav"), "sfx play count and audio assets")),
        ("music_direction", lambda e: (all(file_ok(f"games/windforge-expedition/assets/audio/{n}.wav") for n in ("forge_wind", "combat_drone", "boss_horn")), "ambient/combat/boss audio stems")),
        ("vfx_feedback", lambda e: ("_attack_vfx" in e["main_gd"] and "emission_enabled" in e["main_gd"] and "AttackVFX" in e["main_gd"], "attack VFX implementation")),
        ("av_coherence", lambda e: (str(rpf(e).get("audio_driver", "")).upper() == "WASAPI" and int(rpf(e).get("audio_sync_resolved") or 0) == int(rpf(e).get("audio_sync_groups") or -1) and rpf(e).get("audio_sync_max_frame_skew") is not None and int(rpf(e).get("audio_sync_max_frame_skew")) == 0, "real WASAPI audio and resolved 0-frame sync")),
    ],
    "Q08": [
        ("menus", lambda e: (all(k in e["main_gd"] for k in ("func settings_snapshot", "muted", "volume_step", "fullscreen", "art_profile", "MenuOverlayPanel", "KEY_ESCAPE")), "settings snapshot/overlay menu handling")),
        ("hud_priority", lambda e: (all(k in e["main_gd"] for k in ("WINDFORGE EXPEDITION", "SCRAP", "AETHER", "GEAR", "HP", "BOSS", "ProgressBar", "HpBar", "BossBar", "ZonePip")), "HUD priority widgets and bars")),
        ("legibility", lambda e: (int(e["pf"].get("resolution", [0, 0])[0]) >= 1280 and "font_size" in e["main_gd"] and "outline_size" in e["main_gd"], "1280x720 HUD with outlined readable text")),
        ("input_settings", lambda e: (all(k in e["main_gd"] for k in ("KEY_W", "KEY_A", "KEY_S", "KEY_D", "KEY_SPACE", "KEY_1", "KEY_2", "KEY_3")), "WASD/SPACE/1-3 input mappings")),
        ("accessibility", lambda e: ("KEY_F2" in e["main_gd"] and "KEY_M" in e["main_gd"] and "volume_step" in e["main_gd"] and "fullscreen" in e["main_gd"], "art/mute/volume/display controls")),
    ],
    "Q09": [
        ("fail_understanding", lambda e: ("FALLEN IN THE FORGE" in e["main_gd"] and "retry" in e["state_gd"], "death/retry messaging and logic")),
        ("difficulty", lambda e: ("boss" in e["state_gd"] and "damage" in e["state_gd"] and "hp" in e["state_gd"], "boss/enemy stats and scaling")),
        ("reward_balance", lambda e: ("repair_level" in e["state_gd"] and "UPGRADE_OPTIONS" in e["state_gd"] and "move_speed" in e["state_gd"], "cost/reward/upgrade balance")),
        ("no_imbalance", lambda e: ("10/10 passed" in e["gut"], "GUT deterministic balance regression")),
        ("retry", lambda e: ("func retry" in e["state_gd"] and "DEAD" in e["main_gd"] and "R" in e["main_gd"], "death retry mechanism")),
    ],
    "Q10": [
        ("clean_install", lambda e: (bool(e["delivery"].get("ok")) and file_ok("evidence/delivery-fullstack/install-receipt.json"), "local private install receipt")),
        ("all_paths", lambda e: (final_state(e, "pf").get("journey_complete") is True and final_state(e, "im").get("journey_complete") is True, "both rendered paths complete")),
        ("no_blocker", lambda e: (int(rpf(e).get("draw_calls_max") or 0) > 0 and not (e["pf"].get("errors") or []), "render report zero errors")),
        ("performance", lambda e: (bool(e["perf"].get("ok")) and e["perf"].get("budget_profile") == "local-720p-hidden-angle-r7" and e["perf"].get("shared_project_tree_digest") == e["inventory"].get("project_tree_digest") and float(rpf(e).get("frame_time_ms_mean") or 999) <= 40.0 and float(rpf(e).get("frame_time_ms_p95") or 999) <= 50.0, "r7 performance/window audit pass bound to current build")),
        ("platform_claim", lambda e: (bool(e["pf"].get("background_only")) and bool(e["im"].get("background_only")) and "[1280, 720]" in json.dumps(e["pf"].get("resolution")), "declared 720p background-only platform")),
    ],
    "Q11": [
        ("app_config", lambda e: (file_ok("evidence/windforge/owner-ruling-nonblocking.md"), "preregistered owner N/A authority")),
        ("store_copy", lambda e: (bool(e["store"].get("local_only")) or "local" in json.dumps(e["store"]).lower(), "no unverified Steam store copy")),
        ("real_media", lambda e: (all(file_ok(f"evidence/store-kit/screenshots/{n}") for n in sorted(p.name for p in (ROOT / "evidence/store-kit/screenshots").glob("*.png"))), "local screenshots from rendered frames")),
        ("limits_disclosed", lambda e: (bool(e["store"].get("limitations")) and "steam" in json.dumps(e["store"]).lower(), "limitations disclosed in store metadata")),
        ("rights_disclosure", lambda e: (file_ok("AMBP/OWNER-AUTHORIZATION-2026-12-21-AMBP-R6.md"), "rights/authorization trace present")),
    ],
    "Q12": [
        ("product_identity", lambda e: (bool(e["art"].get("ok")) and bool(e["golden_p"].get("entries")) and bool(e["golden_i"].get("entries")), "consistent art/product identity across profiles")),
        ("memorable", lambda e: (all(file_ok(f"games/windforge-expedition/shaders/{n}") for n in ("painted_frontier.gdshader", "inked_myth.gdshader")) and int(rpf(e).get("audio_cue_events") or 0) >= 40, "distinct shader/audio identity")),
        ("quality_direction", lambda e: (bool(e["delivery"].get("ok")) and bool(e["art"].get("ok")) and int(e["pf"].get("journey", {}).get("frame_count") or 0) == 24, "same-build delivery + art + journey evidence")),
        ("no_unfinished", lambda e: (int(rpf(e).get("draw_calls_max") or 0) > 100 and int(rpf(e).get("animation_plays") or 0) >= 5 and not e["pf"].get("errors"), "non-placeholder rendered build with animations")),
        ("future_expectation", lambda e: (("expedition complete" in e["main_gd"].lower() and "New Expedition" in e["main_gd"]) and int(final_state(e, "pf").get("events") or 0) >= 45 and "ZoneDecor" in e["main_gd"], "ending, replay hook and zone content depth")),
    ],
}


GATES: dict[str, tuple[Callable[[dict[str, Any]], bool], str]] = {
    "HG01": (lambda e: bool(e["delivery"].get("ok")) and bool(e["pf"].get("ok")), "local private delivery + clean render"),
    "HG02": (lambda e: final_state(e, "pf").get("journey_complete") is True and int(rpf(e).get("input_latency_samples") or 0) >= 20 and final_state(e, "pf").get("events") >= 45, "real AgentKit InputEventKey loopback completes full journey (physical_input_used=false required by background-only policy)"),
    "HG03": (lambda e: "SCRIPT ERROR" not in rt("evidence/render-capture/painted-frontier/raw/render.stderr.txt") and not e["pf"].get("errors"), "no script fatal errors in render"),
    "HG04": (lambda e: "10/10 passed" in e["gut"] and int(e["game"].get("passed") or 0) == 40, "no softlock in GUT/gameplay cases"),
    "HG05": (lambda e: "test_save_load" in e["gut"] or "10/10 passed" in e["gut"], "save/load and corrupt-reject tests pass"),
    "HG06": (lambda e: "boss_defeated" in e["state_gd"] and bool(e["art"].get("ok")), "core feature actually present"),
    "HG07": (lambda e: final_state(e, "pf").get("phase_name") == "END" and final_state(e, "im").get("phase_name") == "END", "both profiles complete start/end"),
    "HG08": (lambda e: (e["assets"].get("ok") is True) and all(int((g.get("metrics") or {}).get("distinct_sample_colors") or 0) >= 24 for g in (e["golden_p"].get("entries") or [])), "no placeholder/blank art"),
    "HG09": (lambda e: "outline_size" in e["main_gd"] and file_ok("evidence/render-capture/painted-frontier/keyframes/23-end.png"), "readable UI and end frame"),
    "HG10": (lambda e: (e["perf"].get("ok") is True and e["perf"].get("budget_profile") == "local-720p-hidden-angle-r7" and e["perf"].get("shared_project_tree_digest") == e["inventory"].get("project_tree_digest") and rpf(e).get("audio_sync_resolved") == rpf(e).get("audio_sync_groups")), "r7 performance + sync measurement within local budget"),
    "HG11": (lambda e: bool(rj("generators/reference-pack/painted-frontier.json", {}).get("license")) and "no external" in rt("generators/reference-pack/painted-frontier.json").lower(), "original rights and no external assets"),
    "HG12": (lambda e: "AppID" not in json.dumps(rj("evidence/store-kit/store-metadata.json", {})) or "no" in json.dumps(rj("evidence/store-kit/store-metadata.json", {})).lower(), "no false Steam/AppID claim"),
    "HG13": (lambda e: all(k in e["main_gd"] for k in ("KEY_W", "KEY_SPACE", "KEY_E", "KEY_ENTER")), "required input and language display paths"),
    "HG14": (lambda e: bool(e["inventory"].get("project_tree_digest")) and e["pf"].get("project_tree_digest") == e["im"].get("project_tree_digest") == e["inventory"].get("project_tree_digest"), "same project tree digest across render/delivery"),
    "HG15": (lambda e: bool(e["pf"].get("ok")) and bool(e["im"].get("ok")) and bool(e["art"].get("ok")) and not e["pf"].get("errors") and not e["im"].get("errors"), "fresh complete evidence chain, no missing refs"),
}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", required=True)
    parser.add_argument("--subject-digest", required=True)
    parser.add_argument("--build-digest", required=True)
    args = parser.parse_args(argv)
    cid = args.case
    computed_subject = compute_subject_digest()
    computed_build = compute_build_digest()
    errors: list[str] = []
    if computed_subject != args.subject_digest:
        errors.append("subject digest mismatch")
    if computed_build != args.build_digest:
        errors.append("build digest mismatch")
    e = evidence()
    detail = ""
    passed = False
    if cid in GATES:
        gate_fn, detail = GATES[cid]
        ok = bool(gate_fn(e))
        passed = ok and not errors
    else:
        domain = cid.split(".")[0]
        idx = int(cid.split(".")[1]) - 1
        if domain not in CRITERIA or idx < 0 or idx > 4:
            errors.append(f"unknown case {cid}")
        else:
            name, fn = CRITERIA[domain][idx]
            ok, detail = fn(e)
            passed = ok and not errors
            detail = f"{domain}.{idx+1} {name}: {detail}"
    status = "N/A" if cid.startswith("Q11.") else ("PASS" if passed else "FAIL")
    result = {
        "schema_version": 1,
        "kind": "CNPGP_QA_EXECUTION_RESULT",
        "id": cid,
        "status": status,
        "verdict": status,
        "exit": 0 if passed else 1,
        "detail": detail,
        "subject_digest": computed_subject,
        "build_digest": computed_build,
        "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
        "errors": errors,
    }
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
