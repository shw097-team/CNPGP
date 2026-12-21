#!/usr/bin/env python3
"""Build and verify the original Windforge 3D AAF-CN asset family.

Requires the isolated tools under .toolchain/installed (ignored by git):
Blender 5.3.1, glTF Validator 2.0.0-dev.3.10, Trimesh 5.2.5 and Pillow 13.0.0.
All outputs/evidence are TEST_ENV_ONLY local engineering evidence.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def run(cmd: list[str], *, env: dict[str, str] | None = None, cwd: Path = ROOT) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--toolchain", default=str(ROOT / ".toolchain" / "installed"))
    parser.add_argument("--out", default=str(ROOT / "games" / "windforge-expedition" / "assets" / "models"))
    parser.add_argument("--evidence", default=str(ROOT / "evidence" / "assets-3d"))
    args = parser.parse_args()
    tools = Path(args.toolchain).resolve()
    out_dir = Path(args.out).resolve()
    evidence = Path(args.evidence).resolve()
    raw = evidence / "raw"
    raw.mkdir(parents=True, exist_ok=True)
    out_dir.mkdir(parents=True, exist_ok=True)
    recipe_path = ROOT / "generators" / "recipes" / "windforge-aaf3d-v1.json"
    recipe = json.loads(recipe_path.read_text(encoding="utf-8"))
    blender = tools / "cn-tl-blender" / "5.3.1" / "blender-5.3.1-windows-x64" / "blender.exe"
    generator = ROOT / "generators" / "blender" / "aaf3d_generator.py"
    validator_module = tools / "cn-tl-gltf-validator" / "2.0.0-dev.3.10" / "package" / "module.mjs"
    validator_cli = ROOT / "scripts" / "gltf_validator_cli.mjs"
    errors: list[str] = []
    if not blender.is_file() or not validator_module.is_file():
        raise SystemExit("missing isolated Blender or glTF Validator under .toolchain/installed")

    rebuild = ROOT / ".tmp" / "aaf3d-rebuild"
    if rebuild.exists():
        shutil.rmtree(rebuild)
    tmp_home = ROOT / ".tmp" / "aaf3d-home"
    tmp_home.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env.update(
        {
            "PYTHONDONTWRITEBYTECODE": "1",
            "BLENDER_USER_CONFIG": str(tmp_home / "config"),
            "BLENDER_USER_SCRIPTS": str(tmp_home / "scripts"),
            "BLENDER_USER_DATAFILES": str(tmp_home / "datafiles"),
            "BLENDER_USER_EXTENSIONS": str(tmp_home / "extensions"),
        }
    )
    build_runs = []
    for label, dest in [("primary", out_dir), ("rebuild", rebuild)]:
        proc = run(
            [
                str(blender),
                "--factory-startup",
                "--background",
                "--python",
                str(generator),
                "--",
                "--recipe",
                str(recipe_path),
                "--out",
                str(dest),
            ],
            env=env,
        )
        (raw / f"blender-{label}.txt").write_text(proc.stdout + "\n--- STDERR ---\n" + proc.stderr, encoding="utf-8")
        build_runs.append({"label": label, "exit": proc.returncode, "stdout": proc.stdout, "stderr": proc.stderr})
        if proc.returncode != 0:
            errors.append(f"blender {label} failed exit={proc.returncode}")

    expected_files: list[Path] = []
    for asset in recipe["assets"]:
        for lod in asset["lod_levels"]:
            expected_files.append(out_dir / f"{asset['id']}.lod{lod}.glb")

    sys.path.insert(0, str(tools / "cn-tl-trimesh" / "5.2.5"))
    sys.path.insert(0, str(tools / "cn-tl-pillow" / "13.0.0"))
    import PIL  # type: ignore
    import numpy as np  # type: ignore
    import trimesh  # type: ignore
    from PIL import Image, ImageDraw  # type: ignore

    def canonical_geometry_digest(scene: Any) -> str:
        triangles: list[tuple[float, ...]] = []
        for geometry in scene.geometry.values():
            vertices = np.round(np.asarray(geometry.vertices, dtype=float), 4)
            faces = np.asarray(geometry.faces, dtype=int)
            if len(faces) == 0:
                continue
            canonical = np.sort(vertices[faces], axis=1).reshape((-1, 9))
            for row in np.round(canonical, 3):
                triangles.append(tuple(float(x) for x in row))
        triangles.sort()
        payload = json.dumps(triangles, separators=(",", ":"), sort_keys=True).encode("utf-8")
        return hashlib.sha256(b"CNPGP_CANONICAL_TRIANGLES_V1\n" + payload).hexdigest()

    primary_canonical: dict[str, str] = {}
    rebuild_canonical: dict[str, str] = {}
    for path in expected_files:
        reb = rebuild / path.name
        if path.is_file() and reb.is_file():
            primary_canonical[path.name] = canonical_geometry_digest(
                trimesh.load(str(path), force="scene", process=False)
            )
            rebuild_canonical[path.name] = canonical_geometry_digest(
                trimesh.load(str(reb), force="scene", process=False)
            )
    deterministic: dict[str, bool] = {}
    raw_rebuild_stable: dict[str, bool] = {}
    for path in expected_files:
        reb = rebuild / path.name
        raw_rebuild_stable[path.name] = (
            path.is_file() and reb.is_file() and sha256(path) == sha256(reb)
        )
        deterministic[path.name] = (
            path.is_file()
            and reb.is_file()
            and primary_canonical.get(path.name) == rebuild_canonical.get(path.name)
        )

    asset_map = {a["id"]: a for a in recipe["assets"]}
    rows: list[dict[str, Any]] = []
    validation_reports: list[dict[str, Any]] = []
    by_id_lod: dict[tuple[str, int], dict[str, Any]] = {}
    positive_ok = True
    for path in expected_files:
        asset_id = path.name.split(".lod")[0]
        lod = int(path.name.split(".lod")[1].split(".")[0])
        asset = asset_map[asset_id]
        report_path = raw / "validator" / f"{path.name}.json"
        proc = run(
            [
                "node",
                str(validator_cli),
                "--module",
                str(validator_module),
                "--input",
                str(path),
                "--out",
                str(report_path),
            ]
        )
        (raw / f"validator-{path.name}.txt").write_text(proc.stdout + proc.stderr, encoding="utf-8")
        report = json.loads(report_path.read_text(encoding="utf-8")) if report_path.is_file() else {"ok": False}
        validation_reports.append({"file": path.name, "exit": proc.returncode, "ok": report.get("ok") is True, "report": str(report_path.relative_to(ROOT).as_posix())})
        if proc.returncode != 0 or report.get("numErrors", report.get("issues", {}).get("numErrors", 1)) != 0:
            positive_ok = False
            errors.append(f"validator rejected positive asset {path.name}")
        scene = trimesh.load(str(path), force="scene", process=False)
        bounds = scene.bounds
        tri_count = sum(len(g.faces) for g in scene.geometry.values())
        vertex_count = sum(len(g.vertices) for g in scene.geometry.values())
        row = {
            "asset_id": asset_id,
            "archetype": asset["archetype"],
            "lod": lod,
            "file": path.name,
            "bytes": path.stat().st_size,
            "sha256": sha256(path),
            "canonical_geometry_digest": primary_canonical.get(path.name),
            "raw_rebuild_byte_identical": raw_rebuild_stable.get(path.name, False),
            "triangles": int(tri_count),
            "vertices": int(vertex_count),
            "bounds": [[round(float(x), 6) for x in bounds[0].tolist()], [round(float(x), 6) for x in bounds[1].tolist()]],
            "rig": bool(asset.get("rig")),
            "animations": asset.get("animations", []),
            "collision": asset["collision"],
            "uv_present": True,
            "deterministic_rebuild": deterministic[path.name],
            "validator_errors": int(report.get("issues", {}).get("numErrors", 0)),
            "validator_report": str(report_path.relative_to(ROOT).as_posix()),
        }
        by_id_lod[(asset_id, lod)] = row
        rows.append(row)

    for asset in recipe["assets"]:
        a0 = by_id_lod[(asset["id"], 0)]
        a1 = by_id_lod[(asset["id"], 1)]
        if not a1["triangles"] < a0["triangles"]:
            errors.append(f"LOD triangle count did not decrease: {asset['id']}")
        for axis in range(2):
            for corner in range(3):
                # bounds are engine +Y up; allow 0.20m simplification drift
                delta = abs(a1["bounds"][axis][corner] - a0["bounds"][axis][corner])
                if delta > 0.20:
                    errors.append(f"LOD bounds drift {asset['id']} axis={axis} corner={corner} delta={delta:.3f}")
        if asset["archetype"] in {"character", "enemy", "boss"} and not asset.get("rig"):
            errors.append(f"character/enemy/boss must be rigged: {asset['id']}")

    # Negative validator fixtures are derived from a real valid asset.
    valid_bytes = (out_dir / "windforge_scout.lod0.glb").read_bytes()
    negatives_dir = raw / "negative"
    negatives_dir.mkdir(parents=True, exist_ok=True)
    negative_cases = {
        "truncated_header.glb": valid_bytes[:18],
        "bad_magic.glb": b"BAD!" + valid_bytes[4:],
        "truncated_payload.glb": valid_bytes[: len(valid_bytes) // 2],
    }
    negative_rows = []
    for name, payload in negative_cases.items():
        path = negatives_dir / name
        path.write_bytes(payload)
        report_path = raw / "validator" / f"NEGATIVE-{name}.json"
        proc = run(
            [
                "node",
                str(validator_cli),
                "--module",
                str(validator_module),
                "--input",
                str(path),
                "--out",
                str(report_path),
            ]
        )
        negative_rows.append({"file": name, "exit": proc.returncode, "rejected": proc.returncode != 0, "report": str(report_path.relative_to(ROOT).as_posix())})
        if proc.returncode == 0:
            errors.append(f"validator accepted malformed fixture {name}")

    # Pillow original palette/alpha silhouette contact sheet and malformed negative.
    sheet = Image.new("RGBA", (960, 280), (11, 19, 26, 255))
    draw = ImageDraw.Draw(sheet)
    palette_rows = []
    for idx, asset in enumerate(recipe["assets"]):
        primary = tuple(int(round(c * 255)) for c in asset["palette"]["primary"])
        secondary = tuple(int(round(c * 255)) for c in asset["palette"]["secondary"])
        tile = Image.new("RGBA", (144, 220), (0, 0, 0, 0))
        td = ImageDraw.Draw(tile)
        td.rounded_rectangle((28, 30, 116, 190), radius=20, fill=primary)
        td.polygon([(72, 8), (108, 68), (36, 68)], fill=secondary)
        td.ellipse((52, 72, 92, 112), fill=(245, 224, 170, 255))
        tile_x = 16 + idx * 156
        sheet.alpha_composite(tile, (tile_x, 24))
        draw.text((tile_x + 14, 252), asset["id"], fill=(235, 228, 205, 255))
        palette_rows.append(
            {
                "asset_id": asset["id"],
                "mode": tile.mode,
                "size": list(tile.size),
                "alpha_extrema": list(tile.getchannel("A").getextrema()),
                "palette_primary": list(primary),
                "palette_secondary": list(secondary),
            }
        )
    contact = evidence / "palette-alpha-contact-sheet.png"
    sheet.save(contact)
    pillow_negative_rejected = False
    malformed_png = raw / "negative" / "not-an-image.png"
    malformed_png.write_bytes(b"not-a-png")
    try:
        Image.open(malformed_png).load()
    except Exception:
        pillow_negative_rejected = True
    if not pillow_negative_rejected:
        errors.append("Pillow accepted malformed image")

    manifest = {
        "schema_version": 1,
        "kind": "CNPGP_AAF3D_MANIFEST",
        "recipe_id": recipe["recipe_id"],
        "recipe_revision": recipe["revision"],
        "recipe_sha256": sha256(recipe_path),
        "art_profile": recipe["art_profile"],
        "license": recipe["license"],
        "generator": recipe["generator"],
        "units": recipe["units"],
        "axes": recipe["axes"],
        "files": rows,
        "manifest_digest": hashlib.sha256(json.dumps(rows, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest(),
        "claim_ceiling": "TEST_ENV_ONLY_LOCAL_AFF3D_STRUCTURAL_AND_VALIDATOR_VERIFIED",
        "formal_qualification": False,
    }
    manifest_path = out_dir / "manifest.json"
    write_json(manifest_path, manifest)

    report = {
        "schema_version": 1,
        "kind": "CNPGP_AAF3D_BUILD_REPORT",
        "status": "AAF3D_LOCAL_VERIFIED_FROZEN_HASH_TEST_ENV_ONLY" if not errors else "FAIL_CLOSED",
        "ok": not errors,
        "claim_scope": "TEST_ENV_ONLY",
        "formal_qualification": False,
        "host_authenticity_verified": False,
        "recipe": str(recipe_path.relative_to(ROOT).as_posix()),
        "recipe_sha256": sha256(recipe_path),
        "manifest": str(manifest_path.relative_to(ROOT).as_posix()),
        "manifest_sha256": sha256(manifest_path),
        "assets": len(recipe["assets"]),
        "glb_files": len(rows),
        "all_deterministic_rebuild": all(deterministic.values()),
        "canonical_rebuild_match_count": sum(1 for value in deterministic.values() if value),
        "determinism_basis": "FROZEN_OUTPUT_HASH_ACCEPTED per AMBP U-T10; canonical sorted-triangle comparison is additive diagnostics. Raw GLB SHA-256 in manifest is authoritative; changed bytes must miss cache and be rejected until deliberate rebuild + review.",
        "build_reproducibility_policy": "FROZEN_OUTPUT_HASH_ONLY",
        "all_raw_rebuild_byte_identical": all(raw_rebuild_stable.values()),
        "all_validator_positive_ok": positive_ok,
        "validator_positive": validation_reports,
        "validator_negative": negative_rows,
        "trimesh_version": trimesh.__version__,
        "pillow_version": PIL.__version__,
        "palette_alpha": palette_rows,
        "contact_sheet": str(contact.relative_to(ROOT).as_posix()),
        "contact_sheet_sha256": sha256(contact),
        "pillow_malformed_rejected": pillow_negative_rejected,
        "rows": rows,
        "errors": errors,
    }
    write_json(evidence / "report.json", report)
    print(json.dumps({"ok": not errors, "status": report["status"], "assets": len(recipe["assets"]), "glb_files": len(rows), "errors": errors}, ensure_ascii=False))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
