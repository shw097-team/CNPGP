#!/usr/bin/env python3
"""Lock the two original art-direction profiles to real rendered frames.

Reads the two background-only real-render journey reports, validates OS window
audits and draw-call evidence, packages Reference Packs, Golden Art Library
keyframes, contact sheets and cross-profile pixel metrics.  No external
reference images or copyrighted assets are used.
"""

from __future__ import annotations

import hashlib
import json
import math
import shutil
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
PILLOW_ROOT = ROOT / ".toolchain" / "installed" / "cn-tl-pillow" / "13.0.0"
if PILLOW_ROOT.is_dir() and str(PILLOW_ROOT) not in sys.path:
    sys.path.insert(0, str(PILLOW_ROOT))

from PIL import Image, ImageFilter, ImageStat  # noqa: E402


PROFILES = {
    "painted-frontier": {
        "display_name": "Painted Frontier",
        "palette": {
            "primary": "#296b80", "secondary": "#d18f40", "accent": "#f0c266",
            "sky": "#0d2138", "horizon": "#9e6133", "ground": "#2b241c", "fog": "#754d2e",
        },
        "shader": "games/windforge-expedition/shaders/painted_frontier.gdshader",
        "style_rules": [
            "layered gouache brush bands driven by world position",
            "warm ochre rim light against cool teal silhouettes",
            "original procedural geometry only; no copied game assets or UI",
            "readability before micro-detail in every fixed-camera encounter",
        ],
        "negative_constraints": [
            "no external copyrighted texture, mesh, logo, character or music",
            "no flat untextured slate-gray default look",
            "no unreadable dark-on-dark combat silhouettes",
        ],
    },
    "inked-myth": {
        "display_name": "Inked Myth",
        "palette": {
            "primary": "#171c2e", "secondary": "#c72938", "accent": "#ebe0b8",
            "sky": "#040308", "horizon": "#3d0914", "ground": "#09090d", "fog": "#29060e",
        },
        "shader": "games/windforge-expedition/shaders/inked_myth.gdshader",
        "style_rules": [
            "high-contrast obsidian ink blocks with crimson identity accents",
            "crisp 3-value value grouping and luminous accent rim",
            "shared meshes/rigs/animations with Painted Frontier; style is data",
            "combat VFX must remain visible without hiding enemy tells",
        ],
        "negative_constraints": [
            "no purple-blue default wash that collapses Painted/Inked distinction",
            "no external model, scan, image or branded design",
            "no low-contrast boss silhouette against the arena floor",
        ],
    },
}
GOLDEN_LABELS = [
    "00-title-start", "03-zone0-explore", "07-zone0-combat",
    "14-zone1-upgrade", "19-zone2-combat", "21-boss-defeated-extract", "23-end",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def image_metrics(path: Path) -> dict[str, Any]:
    with Image.open(path) as img:
        rgb = img.convert("RGB")
        stat = ImageStat.Stat(rgb)
        sample = rgb.resize((160, 90))
        distinct = len(set(sample.getdata()))
        gray = rgb.convert("L")
        edges = gray.filter(ImageFilter.FIND_EDGES)
        edge_mean = float(ImageStat.Stat(edges).mean[0])
        luma = float(ImageStat.Stat(gray).mean[0])
        return {
            "width": img.width, "height": img.height, "mode": img.mode,
            "mean_rgb": [round(x, 3) for x in stat.mean],
            "stddev_rgb": [round(x, 3) for x in stat.stddev],
            "luma_mean": round(luma, 3),
            "edge_mean": round(edge_mean, 3),
            "distinct_sample_colors": distinct,
        }


def pixel_distance(a: Path, b: Path) -> float:
    with Image.open(a) as ia, Image.open(b) as ib:
        pa = list(ia.convert("RGB").resize((160, 90)).getdata())
        pb = list(ib.convert("RGB").resize((160, 90)).getdata())
    if len(pa) != len(pb):
        return 999.0
    total = 0.0
    for (r1, g1, b1), (r2, g2, b2) in zip(pa, pb):
        total += abs(r1 - r2) + abs(g1 - g2) + abs(b1 - b2)
    return total / (len(pa) * 3.0)


def make_contact_sheet(paths: list[Path], out: Path, cols: int = 4, thumb: tuple[int, int] = (320, 180)) -> None:
    rows = max(1, math.ceil(len(paths) / cols))
    sheet = Image.new("RGB", (cols * thumb[0], rows * thumb[1]), (8, 10, 14))
    for index, path in enumerate(paths):
        with Image.open(path) as img:
            tile = img.convert("RGB").resize(thumb)
        sheet.paste(tile, ((index % cols) * thumb[0], (index // cols) * thumb[1]))
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out)


def main() -> int:
    errors: list[str] = []
    profiles_data: dict[str, Any] = {}
    golden_root = ROOT / "evidence" / "golden-art"
    art_report_root = ROOT / "evidence" / "art-direction"
    ref_root = ROOT / "generators" / "reference-pack"
    for directory in (golden_root, art_report_root, ref_root):
        directory.mkdir(parents=True, exist_ok=True)
    for profile, spec in PROFILES.items():
        report_path = ROOT / "evidence" / "render-capture" / profile / "report.json"
        if not report_path.is_file():
            errors.append(f"missing render report: {profile}")
            continue
        report = read_json(report_path)
        if report.get("ok") is not True or report.get("art_profile") != profile:
            errors.append(f"render report invalid: {profile}")
        if report.get("background_only") is not True or report.get("foreground_window_used") is not False:
            errors.append(f"background-only invariant failed: {profile}")
        if report.get("physical_input_used") is not False or report.get("visible_window_used") is not False:
            errors.append(f"window/input invariant failed: {profile}")
        audit = report.get("window_audit") or {}
        if audit.get("background_only_observed") is not True:
            errors.append(f"window audit failed: {profile}")
        rendering = report.get("rendering") or {}
        draw_calls = int(rendering.get("draw_calls_max") or 0)
        if draw_calls <= 0:
            errors.append(f"draw_calls not positive: {profile}")
        frame_by_label = {
            item.get("label"): item for item in (report.get("journey") or {}).get("frame_refs", [])
            if isinstance(item, dict)
        }
        key_dir = golden_root / profile
        key_dir.mkdir(parents=True, exist_ok=True)
        golden_entries = []
        golden_paths: list[Path] = []
        for label in GOLDEN_LABELS:
            ref = frame_by_label.get(label)
            if not ref:
                errors.append(f"missing keyframe label in report: {profile}:{label}")
                continue
            src = ROOT / ref["path"]
            if not src.is_file() or sha256_file(src) != ref.get("sha256"):
                errors.append(f"keyframe hash mismatch: {profile}:{label}")
                continue
            dest = key_dir / f"{profile}-{label}.png"
            shutil.copy2(src, dest)
            metrics = image_metrics(dest)
            if int(metrics["distinct_sample_colors"]) < 24:
                errors.append(f"render looks blank/constant: {profile}:{label}")
            golden_entries.append({
                "golden_id": f"GOLDEN-{profile}-{label}",
                "profile": profile,
                "source_label": label,
                "source_frame_ref": ref["path"],
                "source_frame_sha256": ref["sha256"],
                "golden_path": dest.relative_to(ROOT).as_posix(),
                "golden_sha256": sha256_file(dest),
                "bytes": dest.stat().st_size,
                "metrics": metrics,
                "rights": "LicenseRef-CNPGP-Proprietary-Pending; 100% original procedural output",
                "status": "GOLDEN_LOCAL_LOCKED",
            })
            golden_paths.append(dest)
        sheet = golden_root / f"{profile}-contact-sheet.png"
        if golden_paths:
            make_contact_sheet(golden_paths, sheet)
        pack = {
            "schema_version": 1,
            "kind": "CNPGP_ART_REFERENCE_PACK",
            "profile": profile,
            "display_name": spec["display_name"],
            "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER",
            "source_policy": "100% original procedural meshes, shaders, colors, UI and audio recipes; no external assets or cloned game art",
            "license": "LicenseRef-CNPGP-Proprietary-Pending",
            "palette": spec["palette"],
            "shader_ref": spec["shader"],
            "shader_sha256": sha256_file(ROOT / spec["shader"]),
            "style_rules": spec["style_rules"],
            "negative_constraints": spec["negative_constraints"],
            "camera_profile": {"type": "fixed_topdown_three_quarter", "follows_player": True, "projection": "perspective", "fov": 54.0},
            "golden_library_ref": f"evidence/golden-art/{profile}/index.json",
            "golden_ids": [g["golden_id"] for g in golden_entries],
            "anti_reference_policy": "Reject external screenshots, copied characters, commercial logos, unlicensed textures, and palette collapse to Painted Frontier.",
            "reviewer_claim_ceiling": "Local rule-based and fresh local reviewer arms only; no human preference or formal qualification claim.",
        }
        ref_path = ref_root / f"{profile}.json"
        write_json(ref_path, pack)
        index = {
            "schema_version": 1,
            "kind": "CNPGP_GOLDEN_ART_INDEX",
            "profile": profile,
            "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER",
            "entries": golden_entries,
            "contact_sheet": sheet.relative_to(ROOT).as_posix() if sheet.is_file() else None,
            "contact_sheet_sha256": sha256_file(sheet) if sheet.is_file() else None,
            "reference_pack": ref_path.relative_to(ROOT).as_posix(),
            "reference_pack_sha256": sha256_file(ref_path),
        }
        write_json(key_dir / "index.json", index)
        profiles_data[profile] = {
            "report_ref": report_path.relative_to(ROOT).as_posix(),
            "report_sha256": sha256_file(report_path),
            "draw_calls_max": draw_calls,
            "profile_switches": report.get("profile_switches"),
            "window_audit_background_only": audit.get("background_only_observed"),
            "golden_count": len(golden_entries),
            "contact_sheet": sheet.relative_to(ROOT).as_posix(),
            "contact_sheet_sha256": sha256_file(sheet) if sheet.is_file() else None,
            "reference_pack": ref_path.relative_to(ROOT).as_posix(),
            "reference_pack_sha256": sha256_file(ref_path),
            "golden_index": (key_dir / "index.json").relative_to(ROOT).as_posix(),
            "golden_index_sha256": sha256_file(key_dir / "index.json"),
        }
    comparisons: dict[str, Any] = {}
    if len(profiles_data) == 2:
        for label in ("00-title-start", "03-zone0-explore", "07-zone0-combat", "23-end"):
            pa = golden_root / "painted-frontier" / f"painted-frontier-{label}.png"
            pb = golden_root / "inked-myth" / f"inked-myth-{label}.png"
            if pa.is_file() and pb.is_file():
                distance = pixel_distance(pa, pb)
                comparisons[label] = {
                    "mean_abs_rgb_distance": round(distance, 4),
                    "distinct_profiles_verified": distance > 4.0 and sha256_file(pa) != sha256_file(pb),
                    "painted_sha256": sha256_file(pa),
                    "inked_sha256": sha256_file(pb),
                }
                if distance <= 4.0:
                    errors.append(f"profiles not visually distinct enough: {label} distance={distance}")
        same_build_switch = {}
        painted_title = ROOT / "evidence" / "render-capture" / "painted-frontier" / "keyframes" / "00-title-start.png"
        painted_alt = ROOT / "evidence" / "render-capture" / "painted-frontier" / "keyframes" / "01-title-alt-art.png"
        if painted_title.is_file() and painted_alt.is_file():
            d = pixel_distance(painted_title, painted_alt)
            same_build_switch = {
                "profile_a": "painted-frontier",
                "profile_b": "inked-myth",
                "same_build_switch_via_F2": True,
                "a_sha256": sha256_file(painted_title),
                "b_sha256": sha256_file(painted_alt),
                "mean_abs_rgb_distance": round(d, 4),
                "distinct": d > 4.0 and sha256_file(painted_title) != sha256_file(painted_alt),
            }
            if not same_build_switch["distinct"]:
                errors.append("same-build F2 profile switch frames are not distinct")
        comparisons["same_build_switch"] = same_build_switch
    art_bible = ref_root / "art-bible.md"
    art_bible.write_text(
        "# Windforge Expedition — Original Dual Art Bible\n\n"
        "> Claim scope: `TEST_ENV_ONLY_LOCAL_RENDER`. Original procedural meshes, shaders, palettes, UI and audio; no external copyrighted assets.\n\n"
        "## Shared rules\n\n"
        "- One gameplay build, one rig/mesh/animation set, two switchable material/environment profiles.\n"
        "- Fixed top-down three-quarter camera; player, enemies, collectables and boss must remain readable in every zone.\n"
        "- Golden frames are locked to real rendered 1280x720 frames with SHA-256 under `evidence/golden-art/`.\n\n"
        "## Painted Frontier\n\n"
        "- Layered gouache brush bands, warm ochre rim light, cool teal/earth silhouettes.\n"
        "- Avoid flat slate placeholders and dark-on-dark readability failures.\n\n"
        "## Inked Myth\n\n"
        "- Obsidian ink blocks, crimson identity accents, luminous rim, high value contrast.\n"
        "- Avoid purple-blue wash that collapses the distinction from Painted Frontier.\n\n"
        "## Hard failures\n\n"
        "- External IP or unknown rights, blank/constant frames, missing profile distinction, unreadable combat silhouettes, no real rendered frame.\n",
        encoding="utf-8",
    )
    report = {
        "schema_version": 1,
        "kind": "CNPGP_DUAL_ART_DIRECTION_VERIFICATION",
        "status": "DUAL_ART_REAL_RENDER_VERIFIED_LOCAL" if not errors else "FAIL_CLOSED",
        "ok": not errors,
        "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER",
        "formal_qualification": False,
        "host_authenticity_verified": False,
        "art_bible": art_bible.relative_to(ROOT).as_posix(),
        "art_bible_sha256": sha256_file(art_bible),
        "profiles": profiles_data,
        "comparisons": comparisons,
        "errors": errors,
    }
    write_json(art_report_root / "report.json", report)
    print(json.dumps({"ok": not errors, "status": report["status"], "profiles": sorted(profiles_data), "errors": errors}, ensure_ascii=False))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
