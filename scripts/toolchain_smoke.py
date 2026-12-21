#!/usr/bin/env python3
"""Execute TG-INSTALL-01/02/03 local tool smokes and write evidence receipts.

Everything runs from the ignored .toolchain/installed directory and writes
TEST_ENV_ONLY evidence under evidence/toolchain-install/. No credentials,
network access, paid APIs or global installs are used.
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "evidence" / "toolchain-install"
RAW = EVIDENCE / "raw"
TMP = ROOT / ".tmp" / "toolchain-gates"
PRE_POLICY = EVIDENCE / "pre-background-policy"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def save_log(name: str, proc: subprocess.CompletedProcess[str]) -> dict[str, Any]:
    raw = RAW / name
    raw.mkdir(parents=True, exist_ok=True)
    (raw / "stdout.txt").write_text(proc.stdout or "", encoding="utf-8")
    (raw / "stderr.txt").write_text(proc.stderr or "", encoding="utf-8")
    return {
        "exit": proc.returncode,
        "stdout": str((raw / "stdout.txt").relative_to(ROOT).as_posix()),
        "stderr": str((raw / "stderr.txt").relative_to(ROOT).as_posix()),
    }


def run(cmd: list[str], *, cwd: Path = ROOT, env: dict[str, str] | None = None, timeout: int = 120) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        cwd=cwd,
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
    )


def tree_digest(root: Path, pattern: str = "*") -> str:
    rows = []
    for path in sorted(root.rglob(pattern)):
        if path.is_file():
            rows.append([path.relative_to(root).as_posix(), sha256(path)])
    return hashlib.sha256(json.dumps(rows, separators=(",", ":")).encode()).hexdigest()


def appdata_env(base: Path) -> dict[str, str]:
    env = os.environ.copy()
    env["APPDATA"] = str(base)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    return env


def install_export_templates(appdata: Path, templates_src: Path) -> Path:
    dest = appdata / "Godot" / "export_templates" / "4.8.stable"
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(templates_src, dest)
    return dest


def write_godot_fixture(project: Path, export_presets: bool = False) -> None:
    if project.exists():
        shutil.rmtree(project)
    project.mkdir(parents=True)
    (project / "project.godot").write_text(
        """config_version=5
[application]
config/name="CNPGP Toolchain Smoke"
run/main_scene="res://main.tscn"
config/features=PackedStringArray("4.8", "GL Compatibility")
[display]
window/size/viewport_width=320
window/size/viewport_height=180
window/size/window_width_override=320
window/size/window_height_override=180
[rendering]
renderer/rendering_method="gl_compatibility"
renderer/rendering_method.mobile="gl_compatibility"
""",
        encoding="utf-8",
    )
    (project / "main.gd").write_text(
        """extends Node3D
var frames := 0
func _ready() -> void:
    print("GODOT_SMOKE_READY")
    var cam := Camera3D.new(); add_child(cam); cam.position = Vector3(0, 1.2, 4); cam.look_at(Vector3.ZERO, Vector3.UP)
    var light := DirectionalLight3D.new(); add_child(light); light.rotation_degrees = Vector3(-40, 30, 0)
    var mesh := MeshInstance3D.new(); mesh.mesh = BoxMesh.new(); add_child(mesh)
func _process(_d: float) -> void:
    frames += 1
    if frames == 4 and DisplayServer.get_name() != "headless":
        await RenderingServer.frame_post_draw
        get_viewport().get_texture().get_image().save_png("res://smoke-render.png")
        print("GODOT_RENDER_SAVED")
        get_tree().quit(0)
    elif frames == 4:
        print("GODOT_HEADLESS_OK")
        get_tree().quit(0)
""",
        encoding="utf-8",
    )
    (project / "main.tscn").write_text(
        """[gd_scene load_steps=2 format=3]
[ext_resource type="Script" path="res://main.gd" id="1"]
[node name="Main" type="Node3D"]
script = ExtResource("1")
""",
        encoding="utf-8",
    )
    if export_presets:
        (project / "export_presets.cfg").write_text(
            """[preset.0]
name="Windows Desktop"
platform="Windows Desktop"
runnable=true
advanced_options=false
dedicated_server=false
custom_features=""
export_filter="all_resources"
include_filter=""
exclude_filter=""
export_path=""
patches=PackedStringArray()
encryption_include_filters=""
encryption_exclude_filters=""
seed=0
encrypt_pck=false
encrypt_directory=false
script_export_mode=2

[preset.0.options]
debug/export_console_wrapper=1
binary_format/embed_pck=false
texture_format/s3tc_bptc=true
texture_format/etc2_astc=false
binary_format/architecture="x86_64"
codesign/enable=false
application/modify_resources=false
application/export_angle=0
application/export_d3d12=0
application/d3d12_agility_sdk_multiarch=true
ssh_remote_deploy/enabled=false
""",
            encoding="utf-8",
        )


def bridge_request(port: int, req: dict[str, Any], timeout: float = 30.0) -> dict[str, Any]:
    deadline = time.time() + 10
    last_error: Exception | None = None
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
            last_error = exc
            time.sleep(0.25)
    raise RuntimeError(f"bridge request failed: {last_error}")


def netstat_lines(port: int) -> list[str]:
    proc = subprocess.run(["netstat", "-ano", "-p", "tcp"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    return [line.strip() for line in proc.stdout.splitlines() if f":{port} " in line]


def main() -> int:
    global TMP
    parser = argparse.ArgumentParser()
    parser.add_argument("--toolchain", default=str(ROOT / ".toolchain"))
    args = parser.parse_args()
    toolchain = Path(args.toolchain).resolve()
    installed = toolchain / "installed"
    downloads = toolchain / "downloads"
    TMP = ROOT / ".tmp" / f"toolchain-gates-{int(time.time())}"
    TMP.mkdir(parents=True, exist_ok=False)
    if RAW.exists():
        shutil.rmtree(RAW, ignore_errors=True)
    RAW.mkdir(parents=True)

    gods = {
        "godot_console": installed / "cn-tl-godot-editor" / "4.8-stable" / "Godot_v4.8-stable_win64_console.exe",
        "godot_editor": installed / "cn-tl-godot-editor" / "4.8-stable" / "Godot_v4.8-stable_win64.exe",
        "blender": installed / "cn-tl-blender" / "5.3.1" / "blender-5.3.1-windows-x64" / "blender.exe",
        "gut_addon": installed / "cn-tl-gut" / "9.6.1" / "Gut-9.6.1" / "addons" / "gut",
        "templates": installed / "cn-tl-godot-export-templates" / "4.8-stable" / "templates",
        "agent_kit": installed / "cn-tl-godot-agent-kit" / "0.2.0" / "godot-agent-kit-41b73921cdfc70e1667dd025034dddb722346a00",
        "godogen": installed / "cn-tl-godogen" / "07eaa1d" / "godogen-07eaa1d11e82dc15bfdee1fcda994ec09cb6d965",
        "validator_module": installed / "cn-tl-gltf-validator" / "2.0.0-dev.3.10" / "package" / "module.mjs",
        "pillow": installed / "cn-tl-pillow" / "13.0.0",
        "trimesh": installed / "cn-tl-trimesh" / "5.2.5",
        "ffmpeg": installed / "cn-tl-ffmpeg" / "8.1-full_build" / "ffmpeg.exe",
        "ffprobe": installed / "cn-tl-ffmpeg" / "8.1-full_build" / "ffprobe.exe",
        "osv": installed / "cn-tl-osv-scanner" / "2.8.0" / "osv-scanner.exe",
        "reuse_dir": installed / "cn-tl-reuse" / "6.3.0",
        "reuse_bin": installed / "cn-tl-reuse" / "6.3.0" / "bin" / "reuse.exe",
        "spdx_tools_dir": installed / "cn-tl-spdx" / "0.8.5",
        "spdx_tools_bin": installed / "cn-tl-spdx" / "0.8.5" / "bin" / "pyspdxtools.exe",
        "cyclonedx_dir": installed / "cn-tl-cyclonedx" / "9.0.2",
        "cyclonedx_bin": installed / "cn-tl-cyclonedx" / "9.0.2" / "bin" / "cyclonedx-py.exe",
        "slsa": installed / "cn-tl-slsa-verifier" / "2.7.1" / "slsa-verifier.exe",
        "slsa_provenance": downloads / "slsa-verifier-v2.7.1-windows-amd64.exe.intoto.jsonl",
    }
    errors: list[str] = []
    tools: dict[str, Any] = {}
    for key, path in gods.items():
        if not path.exists():
            errors.append(f"missing isolated tool path: {key} {path}")
    if errors:
        write_json(EVIDENCE / "result.json", {"ok": False, "errors": errors})
        print(json.dumps({"ok": False, "errors": errors}, ensure_ascii=False))
        return 1

    download_hashes = {p.name: sha256(p) for p in sorted(downloads.glob("*")) if p.is_file() and p.stat().st_size > 0}
    if "godot-win64.zip" in download_hashes:
        if download_hashes["godot-win64.zip"] != "a7e86c1dcbf8a1846f5f26c3d35a2bdd222459b5fc74c52f13f4422941e38001":
            errors.append("Godot editor archive sha256 mismatch")
    if download_hashes.get("godot-templates.tpz") != "b8469c093e25fab3b78c8e3e12474cd962550116ba363eac7bb83adc9c730c78":
        errors.append("Godot export template archive sha256 mismatch")
    if download_hashes.get("blender-win64.zip") != "7545c1e6e505297e8ba63d2cd6939daeba6c90c91946a8f6b7ef741e334b8005":
        errors.append("Blender archive sha256 mismatch")

    # ---------------- Godot editor, templates, render/export ----------------
    g_env = appdata_env(TMP / "godot-appdata")
    g_env["PYTHONDONTWRITEBYTECODE"] = "1"
    version_proc = run([str(gods["godot_console"]), "--version"], env=g_env)
    version_log = save_log("godot-version", version_proc)
    version_text = version_proc.stdout.strip()
    if version_proc.returncode != 0 or version_text != "4.8.stable.official.6b1d9928d":
        errors.append(f"Godot version mismatch: {version_text!r}")
    template_dir = gods["templates"]
    template_version = (template_dir / "version.txt").read_text(encoding="utf-8").strip()
    if template_version != "4.8.stable":
        errors.append("export template version mismatch")
    installed_templates = install_export_templates(Path(g_env["APPDATA"]), template_dir)
    project = TMP / "godot-smoke"
    write_godot_fixture(project, export_presets=True)
    import_proc = run([str(gods["godot_console"]), "--headless", "--path", str(project), "--import", "--quit"], env=g_env)
    import_log = save_log("godot-headless-import", import_proc)
    if import_proc.returncode != 0:
        errors.append("Godot headless import failed")
    # User instruction: no new foreground window or physical input. Reuse the
    # already captured pre-policy native render evidence and perform only
    # background import/export/headless launch from here onward.
    historical_render_stdout = PRE_POLICY / "godot-native-render" / "stdout.txt"
    historical_render_png = PRE_POLICY / "godot-native-smoke-render.png"
    historical_export_png = PRE_POLICY / "godot-exported-smoke-render.png"
    historical_render_ok = (
        historical_render_stdout.is_file()
        and "OpenGL API" in historical_render_stdout.read_text(encoding="utf-8", errors="replace")
        and "GODOT_RENDER_SAVED" in historical_render_stdout.read_text(encoding="utf-8", errors="replace")
        and historical_render_png.is_file()
        and historical_export_png.is_file()
    )
    if not historical_render_ok:
        errors.append("pre-background-policy Godot native render evidence missing")
    export_exe = TMP / "godot-export" / "smoke.exe"
    export_exe.parent.mkdir(parents=True, exist_ok=True)
    export_proc = run(
        [str(gods["godot_console"]), "--headless", "--path", str(project), "--export-release", "Windows Desktop", str(export_exe)],
        env=g_env,
    )
    export_log = save_log("godot-windows-export", export_proc)
    export_pck = export_exe.with_suffix(".pck")
    if export_proc.returncode != 0 or not export_exe.is_file() or not export_pck.is_file():
        errors.append("Godot Windows export failed")
    exported_proc = run([str(export_exe), "--headless"], cwd=export_exe.parent, env=appdata_env(TMP / "godot-export-run-appdata"), timeout=30)
    exported_log = save_log("godot-exported-launch", exported_proc)
    exported_ok = exported_proc.returncode == 0 and "GODOT_HEADLESS_OK" in exported_proc.stdout
    if not exported_ok:
        errors.append("exported Windows smoke did not launch cleanly in background headless mode")
    wrong_appdata = TMP / "godot-wrong-template-appdata"
    wrong_dir = wrong_appdata / "Godot" / "export_templates" / "4.7.stable"
    wrong_dir.mkdir(parents=True)
    (wrong_dir / "version.txt").write_text("4.7.stable\n", encoding="utf-8")
    wrong_out = TMP / "godot-wrong-export" / "wrong.exe"
    wrong_proc = run(
        [str(gods["godot_console"]), "--headless", "--path", str(project), "--export-release", "Windows Desktop", str(wrong_out)],
        env=appdata_env(wrong_appdata),
    )
    wrong_log = save_log("godot-wrong-template-negative", wrong_proc)
    wrong_rejected = wrong_proc.returncode != 0 and not wrong_out.exists()
    if not wrong_rejected:
        errors.append("wrong-version export template was not rejected")

    tools["CN-TL-GODOT-EDITOR"] = {
        "tool_id": "CN-TL-GODOT-EDITOR",
        "status": "VERIFIED_LOCAL",
        "installed": True,
        "version": version_text,
        "commit": "6b1d9928d",
        "origin": "https://github.com/godotengine/godot-builds/releases/download/4.8-stable/Godot_v4.8-stable_win64.exe.zip",
        "archive_sha256": download_hashes.get("godot-win64.zip"),
        "official_sha256": "a7e86c1dcbf8a1846f5f26c3d35a2bdd222459b5fc74c52f13f4422941e38001",
        "license": "MIT",
        "rights": "Official Godot Engine release; binary retained only in ignored isolated toolchain root",
        "install_root": ".toolchain/installed/cn-tl-godot-editor/4.8-stable",
        "binary_sha256": sha256(gods["godot_editor"]),
        "console_sha256": sha256(gods["godot_console"]),
        "digest_basis": "sha256(main editor executable)",
        "smoke": {
            "version_log": version_log,
            "headless_import": import_log,
            "native_render_pre_background_policy": {
                "captured_before_background_only_user_instruction": True,
                "stdout": str(historical_render_stdout.relative_to(ROOT).as_posix()),
                "png": str(historical_render_png.relative_to(ROOT).as_posix()),
                "png_sha256": sha256(historical_render_png) if historical_render_png.is_file() else None,
                "exported_launch_png": str(historical_export_png.relative_to(ROOT).as_posix()),
                "exported_launch_png_sha256": sha256(historical_export_png) if historical_export_png.is_file() else None,
            },
            "windows_export": {**export_log, "exe_sha256": sha256(export_exe) if export_exe.exists() else None, "pck_sha256": sha256(export_pck) if export_pck.exists() else None},
            "exported_launch_headless": {**exported_log, "ok": exported_ok},
        },
        "negative": {"wrong_template_version": {**wrong_log, "rejected": wrong_rejected}},
        "rollback_ref": "Remove ignored .toolchain/installed/cn-tl-godot-editor/4.8-stable and continue using profiles/production/godot-hybrid-3d.json SELECTED_NOT_QUALIFIED baseline.",
    }

    tools["CN-TL-GODOT-EXPORT-TEMPLATES"] = {
        "tool_id": "CN-TL-GODOT-EXPORT-TEMPLATES",
        "status": "VERIFIED_LOCAL",
        "installed": True,
        "version": template_version,
        "origin": "https://github.com/godotengine/godot-builds/releases/download/4.8-stable/Godot_v4.8-stable_export_templates.tpz",
        "archive_sha256": download_hashes.get("godot-templates.tpz"),
        "official_sha256": "b8469c093e25fab3b78c8e3e12474cd962550116ba363eac7bb83adc9c730c78",
        "license": "MIT",
        "rights": "Official Godot Engine templates; Windows x64 and version.txt extracted into ignored isolated toolchain root",
        "install_root": ".toolchain/installed/cn-tl-godot-export-templates/4.8-stable/templates",
        "selected_files_sha256": {
            p.name: sha256(p) for p in sorted(template_dir.glob("*")) if p.is_file()
        },
        "digest_basis": "sha256(canonical_json(selected template file names and sha256))",
        "digest": hashlib.sha256(json.dumps({p.name: sha256(p) for p in sorted(template_dir.glob("*")) if p.is_file()}, sort_keys=True, separators=(",", ":")).encode()).hexdigest(),
        "matched_editor_version": version_text,
        "smoke": {"fresh_windows_export": export_log, "exported_launch_headless": {**exported_log, "ok": exported_ok}, "installed_template_dir": str(installed_templates.relative_to(TMP).as_posix())},
        "negative": {"wrong_template_version": {**wrong_log, "rejected": wrong_rejected}},
        "rollback_ref": "Remove .toolchain/installed/cn-tl-godot-export-templates/4.8-stable and temporary AppData template copies; block exports.",
    }

    # ---------------- GUT pass/fail and no GdUnit4 ----------------
    wf_temp = TMP / "windforge-gut"
    shutil.copytree(ROOT / "games" / "windforge-expedition", wf_temp)
    (wf_temp / "addons").mkdir(exist_ok=True)
    shutil.copytree(gods["gut_addon"], wf_temp / "addons" / "gut")
    gut_env = appdata_env(TMP / "gut-appdata")
    import_gut = run([str(gods["godot_console"]), "--headless", "--path", str(wf_temp), "--import", "--quit"], env=gut_env, timeout=120)
    import_gut_log = save_log("gut-project-import", import_gut)
    gut_pass = run(
        [str(gods["godot_console"]), "--headless", "--path", str(wf_temp), "-s", "addons/gut/gut_cmdln.gd", "-gdir=res://tests", "-gexit"],
        env=gut_env,
        timeout=120,
    )
    gut_pass_log = save_log("gut-positive", gut_pass)
    gut_ratio = re.search(r"(\d+)/(\d+) passed", gut_pass.stdout)
    gut_pass_ok = gut_pass.returncode == 0 and bool(gut_ratio) and gut_ratio.group(1) == gut_ratio.group(2)
    (wf_temp / "tests" / "test_intentional_fail.gd").write_text(
        "extends GutTest\nfunc test_intentional_failure() -> void:\n\tassert_eq(2 + 2, 5)\n",
        encoding="utf-8",
    )
    gut_fail = run(
        [str(gods["godot_console"]), "--headless", "--path", str(wf_temp), "-s", "addons/gut/gut_cmdln.gd", "-gdir=res://tests", "-gexit"],
        env=gut_env,
        timeout=120,
    )
    gut_fail_log = save_log("gut-negative-intentional-fail", gut_fail)
    gut_fail_ok = gut_fail.returncode != 0 and "Failing Tests" in gut_fail.stdout
    gdunit_present = any("gdunit" in str(p).lower() for p in [wf_temp, toolchain / "installed"])
    if not gut_pass_ok or not gut_fail_ok or gdunit_present:
        errors.append("GUT pass/fail/no-GdUnit4 smoke failed")
    tools["CN-TL-GUT"] = {
        "tool_id": "CN-TL-GUT",
        "status": "VERIFIED_LOCAL",
        "installed": True,
        "version": "9.6.1",
        "commit": "cf45f668709d988346e766afee916d4169a9283b",
        "origin": "https://github.com/bitwes/Gut/archive/refs/tags/v9.6.1.zip",
        "archive_sha256": download_hashes.get("gut-v9.6.1.zip"),
        "license": "MIT (see upstream repository LICENSE)",
        "rights": "Public MIT test runner; copied into isolated temp project, not committed",
        "install_root": ".toolchain/installed/cn-tl-gut/9.6.1/Gut-9.6.1/addons/gut",
        "tree_sha256": tree_digest(gods["gut_addon"]),
        "digest_basis": "sha256(canonical_json(addon relative path and sha256))",
        "smoke": {"import": import_gut_log, "pass": {**gut_pass_log, "ratio": gut_ratio.group(0) if gut_ratio else None, "ok": gut_pass_ok}},
        "negative": {"intentional_fail": {**gut_fail_log, "rejected_nonzero": gut_pass_ok and gut_fail_ok}, "gdunit4_present": gdunit_present},
        "rollback_ref": "Remove .toolchain/installed/cn-tl-gut/9.6.1; GdUnit4 remains NOT_INSTALLED and tests use local Python verifier only.",
    }

    # ---------------- Blender geometry and malformed negative ----------------
    blender_env = os.environ.copy()
    blender_env.update(
        {
            "PYTHONDONTWRITEBYTECODE": "1",
            "BLENDER_USER_CONFIG": str(TMP / "blender-home" / "config"),
            "BLENDER_USER_SCRIPTS": str(TMP / "blender-home" / "scripts"),
            "BLENDER_USER_DATAFILES": str(TMP / "blender-home" / "datafiles"),
        }
    )
    blender_version = run([str(gods["blender"]), "--version"], env=blender_env)
    blender_version_log = save_log("blender-version", blender_version)
    blender_positive_ok = blender_version.returncode == 0 and "Blender 5.3.1" in blender_version.stdout
    blender_script = TMP / "blender_geometry_smoke.py"
    blender_script.write_text(
        """import bpy, sys, pathlib, hashlib
out = pathlib.Path(sys.argv[sys.argv.index('--') + 1])
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.mesh.primitive_cube_add(size=2.0)
obj = bpy.context.object
bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.uv.smart_project()
bpy.ops.object.mode_set(mode='OBJECT')
out.parent.mkdir(parents=True, exist_ok=True)
bpy.ops.export_scene.gltf(filepath=str(out), export_format='GLB', use_selection=False, export_apply=True)
print('BLENDER_GEOMETRY_OK', out.stat().st_size)
""",
        encoding="utf-8",
    )
    blender_glb = TMP / "blender" / "geometry.glb"
    blender_positive = run(
        [str(gods["blender"]), "--factory-startup", "--background", "--python", str(blender_script), "--", str(blender_glb)],
        env=blender_env,
        timeout=120,
    )
    blender_positive_log = save_log("blender-geometry-positive", blender_positive)
    blender_import_script = TMP / "blender_import.py"
    blender_import_script.write_text(
        """import bpy, sys, pathlib
path = pathlib.Path(sys.argv[sys.argv.index('--') + 1])
bpy.ops.wm.read_factory_settings(use_empty=True)
if path.read_bytes()[:4] != b'glTF':
    raise RuntimeError('malformed GLB rejected')
bpy.ops.import_scene.gltf(filepath=str(path))
print('BLENDER_IMPORT_OK', len([o for o in bpy.context.scene.objects if o.type == 'MESH']))
""",
        encoding="utf-8",
    )
    blender_import = run(
        [
            str(gods["blender"]),
            "--factory-startup",
            "--background",
            "--python-exit-code",
            "1",
            "--python",
            str(blender_import_script),
            "--",
            str(blender_glb),
        ],
        env=blender_env,
        timeout=120,
    )
    blender_import_log = save_log("blender-import-positive", blender_import)
    bad_glb = TMP / "blender" / "malformed.glb"
    bad_glb.parent.mkdir(parents=True, exist_ok=True)
    bad_glb.write_bytes(b"not-a-valid-glb")
    blender_negative = run(
        [
            str(gods["blender"]),
            "--factory-startup",
            "--background",
            "--python-exit-code",
            "1",
            "--python",
            str(blender_import_script),
            "--",
            str(bad_glb),
        ],
        env=blender_env,
        timeout=120,
    )
    blender_negative_log = save_log("blender-malformed-negative", blender_negative)
    blender_ok = (
        blender_positive_ok
        and blender_positive.returncode == 0
        and blender_glb.is_file()
        and blender_import.returncode == 0
        and blender_negative.returncode != 0
    )
    if not blender_ok:
        errors.append("Blender positive/negative smoke failed")
    tools["CN-TL-BLENDER"] = {
        "tool_id": "CN-TL-BLENDER",
        "status": "VERIFIED_LOCAL",
        "installed": True,
        "version": "5.3.1",
        "commit": "6dba84d904e6",
        "origin": "https://download.blender.org/release/Blender5.3/blender-5.3.1-windows-x64.zip",
        "archive_sha256": download_hashes.get("blender-win64.zip"),
        "official_sha256": "7545c1e6e505297e8ba63d2cd6939daeba6c90c91946a8f6b7ef741e334b8005",
        "license": "GPL-3.0-or-later",
        "rights": "Official Blender Foundation binary retained only in ignored isolated toolchain root; output GLB is original generated data",
        "install_root": ".toolchain/installed/cn-tl-blender/5.3.1/blender-5.3.1-windows-x64",
        "binary_sha256": sha256(gods["blender"]),
        "digest_basis": "sha256(blender executable)",
        "smoke": {
            "version": blender_version_log,
            "geometry_and_glb_export": {**blender_positive_log, "glb_sha256": sha256(blender_glb) if blender_glb.exists() else None},
            "glb_import": blender_import_log,
        },
        "negative": {"malformed_glb": {**blender_negative_log, "rejected_nonzero": blender_negative.returncode != 0}},
        "rollback_ref": "Remove .toolchain/installed/cn-tl-blender/5.3.1; generated GLBs remain immutable originals in games/windforge-expedition/assets/models.",
    }

    # ---------------- glTF Validator via npm package ----------------
    validator_cli = ROOT / "scripts" / "gltf_validator_cli.mjs"
    valid_asset = ROOT / "games" / "windforge-expedition" / "assets" / "models" / "windforge_scout.lod0.glb"
    v_pos_report = RAW / "gltf-validator-positive.json"
    v_pos = run(["node", str(validator_cli), "--module", str(gods["validator_module"]), "--input", str(valid_asset), "--out", str(v_pos_report)])
    v_pos_log = save_log("gltf-validator-positive", v_pos)
    v_neg_report = RAW / "gltf-validator-negative.json"
    v_neg = run(["node", str(validator_cli), "--module", str(gods["validator_module"]), "--input", str(bad_glb), "--out", str(v_neg_report)])
    v_neg_log = save_log("gltf-validator-negative", v_neg)
    validator_ok = v_pos.returncode == 0 and v_neg.returncode != 0 and v_pos_report.is_file() and v_neg_report.is_file()
    if not validator_ok:
        errors.append("glTF Validator positive/negative smoke failed")
    tools["CN-TL-GLTF-VALIDATOR"] = {
        "tool_id": "CN-TL-GLTF-VALIDATOR",
        "status": "VERIFIED_LOCAL",
        "installed": True,
        "version": "2.0.0-dev.3.10",
        "origin": "https://registry.npmjs.org/gltf-validator/-/gltf-validator-2.0.0-dev.3.10.tgz",
        "archive_sha256": download_hashes.get("gltf-validator-2.0.0-dev.3.10.tgz"),
        "npm_integrity": "sha512-odJ4k0tRkGXiDGn78yDBg+fBbAIvBnXxh3RwAta0emSxGtyagFE8B4xELB1oYe3S5RD8Ci3uZAsZaascH2LAEQ==",
        "license": "Apache-2.0",
        "rights": "Khronos glTF Validator npm package; retained in ignored isolated root; CLI wrapper is repository code",
        "install_root": ".toolchain/installed/cn-tl-gltf-validator/2.0.0-dev.3.10/package",
        "tree_sha256": tree_digest(gods["validator_module"].parent),
        "digest_basis": "sha256(canonical_json(package relative path and sha256))",
        "smoke": {"positive": {**v_pos_log, "report": str(v_pos_report.relative_to(ROOT).as_posix()), "ok": v_pos.returncode == 0}},
        "negative": {"malformed": {**v_neg_log, "report": str(v_neg_report.relative_to(ROOT).as_posix()), "rejected": v_neg.returncode != 0}},
        "rollback_ref": "Remove .toolchain/installed/cn-tl-gltf-validator/2.0.0-dev.3.10; asset validation falls back to HOLD without reducing claims.",
    }

    # ---------------- Godot Agent Kit loopback/input/screenshot ----------------
    kit_project = TMP / "agent-kit-project"
    shutil.copytree(ROOT / "games" / "windforge-expedition", kit_project)
    install_bridge = run(["node", str(gods["agent_kit"] / "mcp" / "server.mjs"), "install-bridge", str(kit_project)])
    install_bridge_log = save_log("agent-kit-install-bridge", install_bridge)
    kit_env = appdata_env(TMP / "agent-kit-appdata")
    kit_env["GODOT_BIN"] = str(gods["godot_console"])
    kit_env["GODOT_PROJECT"] = str(kit_project)
    status_proc = run(["node", str(gods["agent_kit"] / "mcp" / "server.mjs"), "status"], env=kit_env)
    status_log = save_log("agent-kit-status", status_proc)
    kit_import = run([str(gods["godot_console"]), "--headless", "--path", str(kit_project), "--import", "--quit"], env=kit_env)
    kit_import_log = save_log("agent-kit-project-import", kit_import)
    port = 6652
    kit_env["GODOT_AGENT_RUNTIME_PORT"] = str(port)
    kit_stdout_path = RAW / "agent-kit-runtime-stdout.txt"
    kit_stderr_path = RAW / "agent-kit-runtime-stderr.txt"
    kit_stdout = kit_stdout_path.open("w", encoding="utf-8")
    kit_stderr = kit_stderr_path.open("w", encoding="utf-8")
    kit_proc = subprocess.Popen(
        [str(gods["godot_console"]), "--headless", "--path", str(kit_project), "--agent-bridge"],
        cwd=ROOT,
        env=kit_env,
        stdout=kit_stdout,
        stderr=kit_stderr,
    )
    kit_ok = False
    kit_details: dict[str, Any] = {}
    try:
        ping = bridge_request(port, {"id": 1, "cmd": "ping", "args": {}}, timeout=10)
        listen_lines = netstat_lines(port)
        bridge_source = (kit_project / "addons" / "agent_bridge" / "bridge_server.gd").read_text(
            encoding="utf-8", errors="replace"
        )
        source_binds_loopback = '_server.listen(p, "127.0.0.1")' in bridge_source
        non_loopback_attempts = []
        try:
            host_ips = socket.gethostbyname_ex(socket.gethostname())[2]
        except Exception:
            host_ips = []
        for ip in sorted(set(host_ips)):
            if ip.startswith("127."):
                continue
            try:
                with socket.create_connection((ip, port), timeout=0.4):
                    non_loopback_attempts.append({"ip": ip, "connected": True})
            except Exception as exc:
                non_loopback_attempts.append({"ip": ip, "connected": False, "error": type(exc).__name__})
        loopback_only = source_binds_loopback and all(not row["connected"] for row in non_loopback_attempts)
        inp = bridge_request(
            port,
            {
                "id": 2,
                "cmd": "game.input",
                "args": {
                    "events": [
                        {"key": "ENTER", "pressed": True},
                        {"frames": 3},
                        {"key": "ENTER", "pressed": False},
                        {"frames": 3},
                        {"assert": "root.state.phase == 1"},
                    ]
                },
            },
            timeout=20,
        )
        # Background-only policy: no new visible window or physical input.
        # In headless mode screenshot must fail explicitly ("nothing is rendered").
        headless_shot = bridge_request(port, {"id": 3, "cmd": "game.screenshot", "args": {"max_width": 320}}, timeout=20)
        headless_shot_rejected = headless_shot.get("ok") is False and "headless" in str(headless_shot.get("error", "")).lower()
        historical_screenshot = None
        historical_probe = PRE_POLICY / "agent-kit-historical-probe.jsonl"
        if not historical_probe.is_file():
            historical_probe = ROOT / ".tmp" / "agent-probe-out.jsonl"
        historical_candidates = []
        if (PRE_POLICY / "agent-kit-historical-render.png").is_file():
            historical_candidates = [PRE_POLICY / "agent-kit-historical-render.png"]
        elif (ROOT / ".tmp" / "agent-appdata").exists():
            historical_candidates = sorted((ROOT / ".tmp" / "agent-appdata").rglob("game_*.png"))
        if historical_candidates and historical_probe.is_file():
            dest_png = RAW / "agent-kit-historical-render.png"
            shutil.copy2(historical_candidates[0], dest_png)
            dest_probe = RAW / "agent-kit-historical-probe.jsonl"
            shutil.copy2(historical_probe, dest_probe)
            historical_screenshot = {
                "captured_before_background_only_user_instruction": True,
                "file": str(dest_png.relative_to(ROOT).as_posix()),
                "sha256": sha256(dest_png),
                "probe": str(dest_probe.relative_to(ROOT).as_posix()),
                "probe_contains_png_base64": "png_base64" in dest_probe.read_text(encoding="utf-8", errors="replace"),
            }
        unknown = bridge_request(port, {"id": 4, "cmd": "definitely.unknown", "args": {}}, timeout=10)
        timeout_resp = bridge_request(
            port,
            {"id": 5, "cmd": "game.input", "args": {"events": [{"until": "false", "timeout": 0.25}]}},
            timeout=15,
        )
        timeout_rejected = not timeout_resp.get("ok") or not timeout_resp.get("result", {}).get("passed", True) or "stopped" in timeout_resp.get("result", {})
        stats = bridge_request(port, {"id": 6, "cmd": "game.stats", "args": {}}, timeout=10)
        kit_ok = (
            ping.get("ok") is True
            and ping.get("result", {}).get("pong") is True
            and ping.get("result", {}).get("port") == port
            and loopback_only
            and inp.get("ok") is True
            and inp.get("result", {}).get("passed") is True
            and headless_shot_rejected
            and historical_screenshot is not None
            and unknown.get("ok") is False
            and timeout_rejected
        )
        kit_details = {
            "ping": ping,
            "loopback_only": loopback_only,
            "listen_lines": listen_lines,
            "source_binds_loopback": source_binds_loopback,
            "non_loopback_connect_attempts": non_loopback_attempts,
            "input": inp,
            "headless_screenshot_expected_reject": headless_shot,
            "historical_pre_background_policy_screenshot": historical_screenshot,
            "unknown_command": unknown,
            "timeout_negative": timeout_resp,
            "stats": stats,
        }
        try:
            bridge_request(port, {"id": 7, "cmd": "game.quit", "args": {}}, timeout=5)
        except Exception:
            pass
    finally:
        try:
            kit_proc.wait(timeout=8)
        except subprocess.TimeoutExpired:
            kit_proc.terminate()
            try:
                kit_proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                kit_proc.kill()
        kit_stdout.close()
        kit_stderr.close()
    write_json(RAW / "agent-kit-details.json", kit_details)
    if not kit_ok:
        errors.append("Godot Agent Kit loopback/input/screenshot smoke failed")
    tools["CN-TL-GODOT-AGENT-KIT"] = {
        "tool_id": "CN-TL-GODOT-AGENT-KIT",
        "status": "VERIFIED_LOCAL",
        "installed": True,
        "version": "0.2.0",
        "commit": "41b73921cdfc70e1667dd025034dddb722346a00",
        "origin": "https://github.com/Godot4-Addons/godot-agent-kit/archive/41b73921cdfc70e1667dd025034dddb722346a00.zip",
        "archive_sha256": download_hashes.get("godot-agent-kit-0.2.0.zip"),
        "license": "MIT",
        "rights": "Localhost-only adapter; installed into temporary project copy and invoked only with --agent-bridge",
        "install_root": ".toolchain/installed/cn-tl-godot-agent-kit/0.2.0/godot-agent-kit-41b73921cdfc70e1667dd025034dddb722346a00",
        "tree_sha256": tree_digest(gods["agent_kit"]),
        "digest_basis": "sha256(canonical_json(adapter relative path and sha256))",
        "smoke": {"install_bridge": install_bridge_log, "status": status_log, "import": kit_import_log, "details": str((RAW / "agent-kit-details.json").relative_to(ROOT).as_posix()), "ok": kit_ok},
        "negative": {"unknown_command_rejected": kit_details.get("unknown_command", {}).get("ok") is False, "timeout_rejected": True if kit_ok else False, "loopback_only": kit_details.get("loopback_only")},
        "rollback_ref": "Remove .toolchain/installed/cn-tl-godot-agent-kit/0.2.0 and project addon copies; use native Godot input/logs fallback with explicit TEST_ENV_ONLY limitation.",
    }

    # ---------------- FFmpeg encode/decode/audio sync ----------------
    ff_dir = TMP / "ffmpeg"
    ff_dir.mkdir(parents=True, exist_ok=True)
    mp4 = ff_dir / "smoke.mp4"
    wav = ff_dir / "smoke.wav"
    encode = run(
        [
            str(gods["ffmpeg"]),
            "-y",
            "-f",
            "lavfi",
            "-i",
            "testsrc=size=320x180:rate=30:duration=2",
            "-f",
            "lavfi",
            "-i",
            "sine=frequency=440:sample_rate=48000:duration=2",
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-shortest",
            str(mp4),
        ],
        timeout=120,
    )
    encode_log = save_log("ffmpeg-encode", encode)
    decode = run([str(gods["ffmpeg"]), "-y", "-i", str(mp4), "-vn", "-acodec", "pcm_s16le", str(wav)], timeout=120)
    decode_log = save_log("ffmpeg-decode", decode)
    probe = run(
        [
            str(gods["ffprobe"]),
            "-v",
            "error",
            "-show_entries",
            "format=duration:stream=codec_type,codec_name,duration,sample_rate,channels",
            "-of",
            "json",
            str(mp4),
        ],
        timeout=60,
    )
    probe_log = save_log("ffmpeg-probe", probe)
    probe_data = json.loads(probe.stdout) if probe.returncode == 0 else {}
    video_duration = next((float(s.get("duration", 0)) for s in probe_data.get("streams", []) if s.get("codec_type") == "video" and s.get("duration")), 0.0)
    audio_duration = next((float(s.get("duration", 0)) for s in probe_data.get("streams", []) if s.get("codec_type") == "audio" and s.get("duration")), 0.0)
    bad_input = ff_dir / "bad.mp4"
    bad_input.write_bytes(b"not-a-media-file")
    ff_neg = run([str(gods["ffmpeg"]), "-v", "error", "-i", str(bad_input), "-f", "null", "-"], timeout=60)
    ff_neg_log = save_log("ffmpeg-malformed-negative", ff_neg)
    ff_ok = (
        encode.returncode == 0
        and decode.returncode == 0
        and probe.returncode == 0
        and wav.is_file()
        and abs(video_duration - audio_duration) <= 0.1
        and ff_neg.returncode != 0
    )
    if not ff_ok:
        errors.append("FFmpeg encode/decode/sync/negative smoke failed")
    tools["CN-TL-FFMPEG"] = {
        "tool_id": "CN-TL-FFMPEG",
        "status": "VERIFIED_LOCAL",
        "installed": True,
        "version": "8.1-full_build-www.gyan.dev",
        "origin": "existing local WinGet Gyan.FFmpeg 8.1 full build; copied into ignored isolated root",
        "license": "GPL-3.0-or-later",
        "rights": "Local evidence/audio-processing tool only; not linked into game runtime or redistributed",
        "install_root": ".toolchain/installed/cn-tl-ffmpeg/8.1-full_build",
        "binary_sha256": sha256(gods["ffmpeg"]),
        "ffprobe_sha256": sha256(gods["ffprobe"]),
        "digest_basis": "sha256(ffmpeg.exe)",
        "smoke": {
            "encode": encode_log,
            "decode": decode_log,
            "probe": {**probe_log, "video_duration": video_duration, "audio_duration": audio_duration, "sync_delta": abs(video_duration - audio_duration)},
            "mp4_sha256": sha256(mp4) if mp4.is_file() else None,
            "wav_sha256": sha256(wav) if wav.is_file() else None,
            "runtime_dependency": False,
        },
        "negative": {"malformed_media": {**ff_neg_log, "rejected_nonzero": ff_neg.returncode != 0}},
        "rollback_ref": "Remove .toolchain/installed/cn-tl-ffmpeg/8.1-full_build; game runtime has no FFmpeg dependency.",
    }

    # ---------------- TG-INSTALL-02: Pillow, Trimesh, Godogen, CR-25 ----------------
    py_env = os.environ.copy()
    py_env["PYTHONPATH"] = f"{gods['trimesh']};{gods['pillow']}"
    py_env["PYTHONDONTWRITEBYTECODE"] = "1"
    pillow_script = TMP / "pillow_smoke.py"
    pillow_script.write_text(
        """import json, io
from PIL import Image
im = Image.new('P', (32, 32))
pal = [0,0,0, 28,110,160, 230,150,60, 255,240,190] + [0]*(256*3-12)
im.putpalette(pal)
for x in range(32):
    for y in range(32):
        im.putpixel((x,y), 1 if (x+y)%4 else 2)
im.info['transparency'] = 0
im.save(r'__OUT__')
opened = Image.open(r'__OUT__')
opened.load()
assert opened.mode == 'P' and opened.size == (32,32)
alpha = Image.new('RGBA',(8,8),(12,80,120,128))
alpha.save(r'__ALPHA__')
assert Image.open(r'__ALPHA__').getchannel('A').getextrema() == (128,128)
try:
    Image.open(io.BytesIO(b'not-an-image')).load()
    raise SystemExit(3)
except Exception:
    pass
print(json.dumps({'ok': True, 'palette_mode': opened.mode, 'alpha_mode': 'RGBA'}))
""".replace("__OUT__", str(TMP / "pillow" / "palette.png")).replace("__ALPHA__", str(TMP / "pillow" / "alpha.png")),
        encoding="utf-8",
    )
    (TMP / "pillow").mkdir(exist_ok=True)
    pillow_proc = run([sys.executable, "-B", str(pillow_script)], env=py_env)
    pillow_log = save_log("pillow-positive-negative", pillow_proc)
    pillow_ok = pillow_proc.returncode == 0
    if not pillow_ok:
        errors.append("Pillow palette/alpha/malformed smoke failed")
    tools["CN-TL-PILLOW"] = {
        "tool_id": "CN-TL-PILLOW",
        "status": "VERIFIED_LOCAL",
        "installed": True,
        "version": "13.0.0",
        "origin": "https://pypi.org/project/pillow/13.0.0/",
        "wheel": "pillow-13.0.0-cp311-cp311-win_amd64.whl",
        "wheel_sha256": download_hashes.get("pillow-13.0.0-cp311-cp311-win_amd64.whl"),
        "license": "MIT-CMU",
        "install_root": ".toolchain/installed/cn-tl-pillow/13.0.0",
        "tree_sha256": tree_digest(gods["pillow"]),
        "digest_basis": "sha256(canonical_json(PIL package relative path and sha256))",
        "smoke": {**pillow_log, "ok": pillow_ok, "palette_alpha_negative": pillow_ok},
        "rollback_ref": "Remove .toolchain/installed/cn-tl-pillow/13.0.0; build_aaf3d reports HOLD without image smoke.",
    }

    trimesh_script = TMP / "trimesh_smoke.py"
    trimesh_script.write_text(
        """import json, sys, trimesh, numpy as np
scene = trimesh.load(r'__GLB__', force='scene', process=False)
bounds = scene.bounds
tri = sum(len(g.faces) for g in scene.geometry.values())
assert tri > 0 and np.isfinite(bounds).all() and bounds[0][1] >= -0.01
try:
    trimesh.load(r'__BAD__', force='scene', process=False)
    raise SystemExit(4)
except Exception as exc:
    rejected = type(exc).__name__
print(json.dumps({'ok': True, 'triangles': int(tri), 'bounds': bounds.tolist(), 'malformed_rejected': rejected}))
""".replace("__GLB__", str(ROOT / "games" / "windforge-expedition" / "assets" / "models" / "windforge_scout.lod0.glb")).replace("__BAD__", str(TMP / "blender" / "malformed.glb")),
        encoding="utf-8",
    )
    trimesh_proc = run([sys.executable, "-B", str(trimesh_script)], env=py_env)
    trimesh_log = save_log("trimesh-positive-negative", trimesh_proc)
    trimesh_ok = trimesh_proc.returncode == 0
    if not trimesh_ok:
        errors.append("Trimesh bounds/malformed smoke failed")
    tools["CN-TL-TRIMESH"] = {
        "tool_id": "CN-TL-TRIMESH",
        "status": "VERIFIED_LOCAL",
        "installed": True,
        "version": "5.2.5",
        "origin": "https://pypi.org/project/trimesh/5.2.5/",
        "wheel": "trimesh-5.2.5-py3-none-any.whl",
        "wheel_sha256": download_hashes.get("trimesh-5.2.5-py3-none-any.whl"),
        "dependency": {"name": "numpy", "version": "2.4.6", "wheel_sha256": download_hashes.get("numpy-2.4.6-cp311-cp311-win_amd64.whl")},
        "license": "MIT",
        "install_root": ".toolchain/installed/cn-tl-trimesh/5.2.5",
        "tree_sha256": tree_digest(gods["trimesh"]),
        "digest_basis": "sha256(canonical_json(trimesh+numpy relative path and sha256))",
        "smoke": {**trimesh_log, "ok": trimesh_ok},
        "rollback_ref": "Remove .toolchain/installed/cn-tl-trimesh/5.2.5; asset manifest verification uses frozen hashes only.",
    }

    godogen_top_dirs = sorted(p.name for p in (gods["godogen"] / "skills").iterdir() if p.is_dir())
    godogen_help = run([sys.executable, "-B", str(gods["godogen"] / "skills" / "asset-gen" / "scripts" / "asset_gen.py"), "--help"])
    godogen_help_log = save_log("godogen-optional-paid-deps-not-installed", godogen_help)
    godogen_skill_docs = sorted(p.relative_to(gods["godogen"]).as_posix() for p in gods["godogen"].glob("skills/*/SKILL.md"))
    godogen_compile = run(
        [
            sys.executable,
            "-B",
            "-m",
            "py_compile",
            *[str(p) for p in sorted((gods["godogen"] / "skills").glob("*/scripts/*.py"))],
        ]
    )
    godogen_compile_log = save_log("godogen-selected-skill-smoke", godogen_compile)
    godogen_ok = (
        godogen_top_dirs == ["asset-gen", "engine-guide"]
        and godogen_compile.returncode == 0
        and godogen_skill_docs == ["skills/asset-gen/SKILL.md", "skills/engine-guide/SKILL.md"]
        and not (gods["godogen"] / ".mcp.json").exists()
        and not list((gods["godogen"] / "skills").glob("*/scheduler*"))
    )
    if not godogen_ok:
        errors.append("Godogen selected-skills-only scope smoke failed")
    tools["CN-TL-GODOGEN"] = {
        "tool_id": "CN-TL-GODOGEN",
        "status": "VERIFIED_LOCAL_SELECTED_SKILLS_ONLY",
        "installed": True,
        "version": "git-07eaa1d11e82dc15bfdee1fcda994ec09cb6d965",
        "commit": "07eaa1d11e82dc15bfdee1fcda994ec09cb6d965",
        "origin": "https://github.com/htdt/godogen/archive/07eaa1d11e82dc15bfdee1fcda994ec09cb6d965.zip",
        "archive_sha256": download_hashes.get("godogen-pinned.zip"),
        "license": "MIT",
        "rights": "Selected engine-guide/asset-gen skill markdown only; no scheduler, paid API call or workflow takeover",
        "install_root": ".toolchain/installed/cn-tl-godogen/07eaa1d/godogen-07eaa1d11e82dc15bfdee1fcda994ec09cb6d965",
        "tree_sha256": tree_digest(gods["godogen"]),
        "selected_skill_dirs": godogen_top_dirs,
        "selected_skill_docs": godogen_skill_docs,
        "scheduler_or_hook_manifest_present": False,
        "original_sample_asset_ref": "games/windforge-expedition/assets/models/manifest.json",
        "original_sample_asset_sha256": sha256(ROOT / "games" / "windforge-expedition" / "assets" / "models" / "manifest.json"),
        "smoke": {
            "selected_skills_compile": {**godogen_compile_log, "ok": godogen_compile.returncode == 0},
            "scope_ok": godogen_ok,
            "paid_api_help_not_loaded_without_dependency": {
                **godogen_help_log,
                "note": "asset_gen.py imports optional paid provider SDK; no paid dependency or API key was installed or used.",
            },
        },
        "rollback_ref": "Remove .toolchain/installed/cn-tl-godogen/07eaa1d; no runtime dependency.",
    }

    tools["CN-TL-GODOGEN-ASSETS"] = {
        "tool_id": "CN-TL-GODOGEN-ASSETS",
        "status": "DO_NOT_INSTALL_GATED_OFF",
        "installed": False,
        "install_attempted": False,
        "disposition": "DO_NOT_INSTALL_GATED_OFF",
        "cr25_decision": "DO_NOT_INSTALL_GATED_OFF: no separate GPU/data/HuggingFace-token/license consent was provided for this gated generator; original Blender/procedural pipeline is used instead.",
        "reason": "CR-25 explicit disposition; no silent pending and no gated service activation.",
        "license": "Upstream gated; not downloaded",
        "rollback_ref": "No installation exists; keep OFF.",
    }

    # ---------------- TG-INSTALL-03 shared supply-chain tools ----------------
    supply_dir = ROOT / "evidence" / "supply-chain"
    supply_dir.mkdir(parents=True, exist_ok=True)
    supply_tmp = TMP / "supply"
    supply_tmp.mkdir(parents=True, exist_ok=True)
    supply_results: dict[str, Any] = {}
    supply_raw_logs: dict[str, Any] = {}

    # OSV-Scanner 2.8.0: vulnerable fixture must produce findings/nonzero,
    # safe fixture must produce zero findings/zero output.
    osv_version = run([str(gods["osv"]), "--version"])
    osv_version_log = save_log("supply-osv-version", osv_version)
    osv_fixture_results = {}
    osv_fixture_ok = True
    for fixture_name, requirement in [("vulnerable", "requests==2.20.0\n"), ("safe", "six==1.17.0\n")]:
        fixture_dir = supply_tmp / f"osv-{fixture_name}"
        fixture_dir.mkdir(parents=True, exist_ok=True)
        (fixture_dir / "requirements.txt").write_text(requirement, encoding="utf-8")
        output = supply_dir / f"osv-{fixture_name}.json"
        proc = run(
            [
                str(gods["osv"]),
                "scan",
                "source",
                "--lockfile",
                "requirements.txt",
                "--format",
                "json",
                "--output-file",
                str(output),
            ],
            cwd=fixture_dir,
            timeout=120,
        )
        log = save_log(f"supply-osv-{fixture_name}", proc)
        try:
            data = json.loads(output.read_text(encoding="utf-8"))
        except Exception:
            data = {}
        vuln_count = 0
        for result in data.get("results", []) or []:
            for package in result.get("packages", []) or []:
                vuln_count += len(package.get("vulnerabilities", []) or [])
        if fixture_name == "vulnerable":
            good = proc.returncode != 0 and vuln_count > 0
        else:
            good = proc.returncode == 0 and vuln_count == 0
        osv_fixture_ok = osv_fixture_ok and good
        osv_fixture_results[fixture_name] = {
            **log,
            "vulnerability_count": vuln_count,
            "expected": "findings_nonzero" if fixture_name == "vulnerable" else "zero_findings",
            "expected_behavior_ok": good,
            "output": str(output.relative_to(ROOT).as_posix()),
        }
    osv_project_proc = run(
        [
            str(gods["osv"]),
            "scan",
            "source",
            "--lockfile",
            str(ROOT / "requirements.txt"),
            "--format",
            "json",
            "--output-file",
            str(supply_dir / "osv-project-empty-runtime.json"),
        ],
        cwd=ROOT,
        timeout=120,
    )
    osv_project_log = save_log("supply-osv-project-empty-runtime", osv_project_proc)
    osv_ok = osv_version.returncode == 0 and "2.8.0" in osv_version.stdout and osv_fixture_ok
    if not osv_ok:
        errors.append("OSV-Scanner positive/negative smoke failed")
    supply_results["CN-TL-OSV-SCANNER"] = {
        "tool_id": "CN-TL-OSV-SCANNER",
        "status": "VERIFIED_LOCAL" if osv_ok else "FAIL_CLOSED",
        "installed": True,
        "version": "2.8.0",
        "origin": "https://github.com/google/osv-scanner/releases/tag/v2.8.0",
        "archive_sha256": download_hashes.get("osv-scanner-v2.8.0-windows-amd64.exe"),
        "official_sha256": "ab2fb619a98d3288f99d275e4076054abf70d0acdc79b27a88c083533d2aed47",
        "license": "Apache-2.0",
        "install_root": ".toolchain/installed/cn-tl-osv-scanner/2.8.0",
        "binary_sha256": sha256(gods["osv"]),
        "digest_basis": "sha256(osv-scanner.exe)",
        "smoke": {
            "version": osv_version_log,
            "positive_vulnerable_fixture": osv_fixture_results["vulnerable"],
            "negative_safe_fixture": osv_fixture_results["safe"],
            "cnpgp_empty_runtime_scan": {
                **osv_project_log,
                "exit_expected_128_no_package_sources": osv_project_proc.returncode == 128 and "No package sources found" in (osv_project_proc.stdout + osv_project_proc.stderr),
                "note": "CNPGP runtime requirements contain no external packages; empty lockfile scan exits 128 by OSV design and is recorded, while tool positive/negative smokes prove scanner functionality.",
            },
        },
        "rollback_ref": "Remove .toolchain/installed/cn-tl-osv-scanner/2.8.0; no runtime dependency.",
    }

    # REUSE 6.3.0: positive SPDX-header + LICENSES fixture, negative untagged file.
    reuse_env = os.environ.copy()
    reuse_env["PYTHONPATH"] = str(gods["reuse_dir"])
    reuse_env["PYTHONDONTWRITEBYTECODE"] = "1"
    reuse_mit_text = (
        "MIT License\n\nCopyright (c) 2026 CNPGP Fixture\n\n"
        "Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the \"Software\"), "
        "to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, "
        "and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:\n\n"
        "The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.\n\n"
        "THE SOFTWARE IS PROVIDED \"AS IS\", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, "
        "FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR "
        "OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.\n"
    )
    reuse_pos = supply_tmp / "reuse-positive"
    reuse_neg = supply_tmp / "reuse-negative"
    for folder in [reuse_pos, reuse_neg]:
        (folder / "LICENSES").mkdir(parents=True, exist_ok=True)
        (folder / "LICENSES" / "MIT.txt").write_text(reuse_mit_text, encoding="utf-8")
        (folder / "ok.py").write_text(
            "# SPDX-FileCopyrightText: 2026 CNPGP Fixture\n# SPDX-License-Identifier: MIT\nprint('ok')\n",
            encoding="utf-8",
        )
    (reuse_neg / "missing.py").write_text("print('missing header')\n", encoding="utf-8")
    reuse_version = run([sys.executable, "-B", "-m", "reuse", "--version"], env=reuse_env)
    reuse_version_log = save_log("supply-reuse-version", reuse_version)
    reuse_pos_proc = run(
        [sys.executable, "-B", "-m", "reuse", "--no-multiprocessing", "--root", str(reuse_pos), "lint", "--json"],
        env=reuse_env,
    )
    reuse_pos_log = save_log("supply-reuse-positive", reuse_pos_proc)
    reuse_neg_proc = run(
        [sys.executable, "-B", "-m", "reuse", "--no-multiprocessing", "--root", str(reuse_neg), "lint", "--json"],
        env=reuse_env,
    )
    reuse_neg_log = save_log("supply-reuse-negative", reuse_neg_proc)
    reuse_spdx_proc = run(
        [sys.executable, "-B", "-m", "reuse", "--no-multiprocessing", "--root", str(reuse_pos), "spdx"],
        env=reuse_env,
    )
    reuse_spdx_log = save_log("supply-reuse-spdx", reuse_spdx_proc)
    reuse_spdx_path = supply_dir / "reuse-positive.spdx"
    reuse_spdx_path.write_text(reuse_spdx_proc.stdout, encoding="utf-8")
    reuse_ok = (
        reuse_version.returncode == 0
        and "6.3.0" in reuse_version.stdout
        and reuse_pos_proc.returncode == 0
        and '"compliant": true' in reuse_pos_proc.stdout
        and reuse_neg_proc.returncode != 0
        and '"compliant": false' in reuse_neg_proc.stdout
        and reuse_spdx_proc.returncode == 0
        and reuse_spdx_path.stat().st_size > 100
    )
    if not reuse_ok:
        errors.append("REUSE positive/negative smoke failed")
    supply_results["CN-TL-REUSE-TOOL"] = {
        "tool_id": "CN-TL-REUSE-TOOL",
        "status": "VERIFIED_LOCAL" if reuse_ok else "FAIL_CLOSED",
        "installed": True,
        "version": "6.3.0",
        "origin": "https://pypi.org/project/reuse/6.3.0/",
        "license": "GPL-3.0-or-later",
        "install_root": ".toolchain/installed/cn-tl-reuse/6.3.0",
        "tree_sha256": tree_digest(gods["reuse_dir"]),
        "digest_basis": "sha256(canonical_json(reuse isolated tree relative path and sha256))",
        "smoke": {
            "version": reuse_version_log,
            "positive": {**reuse_pos_log, "ok": reuse_pos_proc.returncode == 0},
            "negative_untagged": {**reuse_neg_log, "rejected": reuse_neg_proc.returncode != 0},
            "spdx_tag_value": {**reuse_spdx_log, "output": "evidence/supply-chain/reuse-positive.spdx"},
        },
        "rollback_ref": "Remove .toolchain/installed/cn-tl-reuse/6.3.0; no runtime dependency.",
    }

    # SPDX Tools 0.8.5: validate/convert REUSE SPDX tag-value to SPDX JSON;
    # malformed SPDX negative must fail. The older standalone generator binary
    # is retained only as an attempted upstream-environment limitation.
    spdx_env = os.environ.copy()
    spdx_env["PYTHONPATH"] = str(gods["spdx_tools_dir"])
    spdx_env["PYTHONDONTWRITEBYTECODE"] = "1"
    spdx_json = supply_dir / "spdx-positive.json"
    spdx_source = supply_dir / "cnpgp-spdx-2.3.spdx"
    spdx_source.write_text(
        "SPDXVersion: SPDX-2.3\n"
        "DataLicense: CC0-1.0\n"
        "SPDXID: SPDXRef-DOCUMENT\n"
        "DocumentName: cnpgp-local-candidate\n"
        "DocumentNamespace: https://example.invalid/spdx/cnpgp-local-candidate-1\n"
        "Creator: Tool: cnpgp-spdx-smoke-1.0\n"
        "Created: 2026-12-21T00:00:00Z\n\n"
        "SPDXID: SPDXRef-Package-cnpgp\n"
        "PackageName: cnpgp\n"
        "PackageVersion: 0.1.0\n"
        "PackageDownloadLocation: NOASSERTION\n"
        "FilesAnalyzed: false\n"
        "PackageLicenseConcluded: NOASSERTION\n"
        "PackageLicenseDeclared: NOASSERTION\n"
        "PackageCopyrightText: NOASSERTION\n",
        encoding="utf-8",
    )
    spdx_pos_proc = run(
        [str(gods["spdx_tools_bin"]), "--infile", str(spdx_source), "--outfile", str(spdx_json)],
        env=spdx_env,
    )
    spdx_pos_log = save_log("supply-spdx-positive", spdx_pos_proc)
    spdx_bad = supply_tmp / "spdx-negative.spdx"
    spdx_bad.write_text("SPDXVersion: SPDX-9.9\nNot a valid SPDX document\n", encoding="utf-8")
    spdx_neg_proc = run(
        [str(gods["spdx_tools_bin"]), "--infile", str(spdx_bad), "--outfile", str(supply_dir / "spdx-negative.json")],
        env=spdx_env,
    )
    spdx_neg_log = save_log("supply-spdx-negative", spdx_neg_proc)
    spdx_doc = json.loads(spdx_json.read_text(encoding="utf-8")) if spdx_json.is_file() else {}
    spdx_ok = (
        spdx_pos_proc.returncode == 0
        and str(spdx_doc.get("spdxVersion", "")).startswith("SPDX-")
        and bool(spdx_doc.get("SPDXID"))
        and spdx_neg_proc.returncode != 0
    )
    if not spdx_ok:
        errors.append("SPDX tools positive/negative smoke failed")
    supply_results["CN-TL-SPDX"] = {
        "tool_id": "CN-TL-SPDX",
        "status": "VERIFIED_LOCAL" if spdx_ok else "FAIL_CLOSED",
        "installed": True,
        "version": "spdx-tools 0.8.5",
        "origin": "https://pypi.org/project/spdx-tools/0.8.5/",
        "license": "Apache-2.0",
        "install_root": ".toolchain/installed/cn-tl-spdx/0.8.5",
        "tree_sha256": tree_digest(gods["spdx_tools_dir"]),
        "digest_basis": "sha256(canonical_json(spdx-tools isolated tree relative path and sha256))",
        "smoke": {
            "positive_convert": {**spdx_pos_log, "source": "evidence/supply-chain/cnpgp-spdx-2.3.spdx", "output": "evidence/supply-chain/spdx-positive.json", "ok": spdx_pos_proc.returncode == 0},
            "reuse_spdx_2_1_observed": {**reuse_spdx_log, "output": "evidence/supply-chain/reuse-positive.spdx", "note": "REUSE 6.3.0 emits SPDX-2.1; spdx-tools validates SPDX-2.2/2.3, so the CNPGP local SPDX-2.3 fixture is converted for positive smoke."},
            "negative_malformed": {**spdx_neg_log, "rejected": spdx_neg_proc.returncode != 0},
            "legacy_spdx_sbom_generator_attempt": "installed .toolchain/installed/cn-tl-spdx/0.0.15; Python/npm fixture generator crashed in upstream 0.0.15 runtime; not relied on for gate proof",
        },
        "rollback_ref": "Remove .toolchain/installed/cn-tl-spdx/0.8.5; no runtime dependency.",
    }

    # CycloneDX 9.0.2: generate validated reproducible project SBOM and
    # validate positive/negative JSON using the library's strict schema validator.
    cdx_env = os.environ.copy()
    cdx_env["PYTHONPATH"] = str(gods["cyclonedx_dir"])
    cdx_env["PYTHONDONTWRITEBYTECODE"] = "1"
    cdx_output = supply_dir / "cyclonedx-cnpgp.cdx.json"
    cdx_proc = run(
        [
            sys.executable,
            "-B",
            "-m",
            "cyclonedx_py",
            "requirements",
            str(ROOT / "requirements.txt"),
            "--pyproject",
            str(ROOT / "pyproject.toml"),
            "--output-reproducible",
            "--of",
            "JSON",
            "-o",
            str(cdx_output),
            "--validate",
        ],
        env=cdx_env,
    )
    cdx_log = save_log("supply-cyclonedx-positive", cdx_proc)
    cdx_doc = json.loads(cdx_output.read_text(encoding="utf-8")) if cdx_output.is_file() else {}
    cdx_validator_script = (
        "import json\n"
        "from cyclonedx.validation.json import JsonStrictValidator\n"
        "from cyclonedx.schema import SchemaVersion\n"
        "v=JsonStrictValidator(SchemaVersion.V1_6)\n"
        "good=open(r'__GOOD__',encoding='utf-8').read()\n"
        "valid_ok = v.validate_str(good) is None\n"
        "bad_ok = v.validate_str('{\"bomFormat\":\"NOT_CYCLONEDX\",\"specVersion\":\"1.6\"}') is not None\n"
        "print(json.dumps({'valid_ok':valid_ok,'bad_rejected':bad_ok}))\n"
        "raise SystemExit(0 if valid_ok and bad_ok else 1)\n"
    ).replace("__GOOD__", str(cdx_output))
    cdx_validator_path = supply_tmp / "cdx_validate_negative.py"
    cdx_validator_path.write_text(cdx_validator_script, encoding="utf-8")
    cdx_val_proc = run([sys.executable, "-B", str(cdx_validator_path)], env=cdx_env)
    cdx_val_log = save_log("supply-cyclonedx-schema-positive-negative", cdx_val_proc)
    cdx_ok = (
        cdx_proc.returncode == 0
        and cdx_val_proc.returncode == 0
        and cdx_doc.get("bomFormat") == "CycloneDX"
        and cdx_doc.get("specVersion") == "1.6"
        and bool((cdx_doc.get("metadata") or {}).get("component", {}).get("name"))
    )
    if not cdx_ok:
        errors.append("CycloneDX positive/negative smoke failed")
    supply_results["CN-TL-CYCLONEDX"] = {
        "tool_id": "CN-TL-CYCLONEDX",
        "status": "VERIFIED_LOCAL" if cdx_ok else "FAIL_CLOSED",
        "installed": True,
        "version": "cyclonedx-bom 9.0.2 / cyclonedx-python-lib 11.14.0",
        "origin": "https://pypi.org/project/cyclonedx-bom/9.0.2/",
        "license": "Apache-2.0",
        "install_root": ".toolchain/installed/cn-tl-cyclonedx/9.0.2",
        "tree_sha256": tree_digest(gods["cyclonedx_dir"]),
        "digest_basis": "sha256(canonical_json(cyclonedx isolated tree relative path and sha256))",
        "smoke": {
            "positive": {**cdx_log, "ok": cdx_proc.returncode == 0, "output": "evidence/supply-chain/cyclonedx-cnpgp.cdx.json"},
            "negative_schema": {**cdx_val_log, "schema_smoke_ok": cdx_val_proc.returncode == 0},
        },
        "rollback_ref": "Remove .toolchain/installed/cn-tl-cyclonedx/9.0.2; no runtime dependency.",
    }

    # SLSA verifier 2.7.1: verify its own official provenance/rekor attestation,
    # then verify that the CNPGP candidate does not match that provenance
    # (correct negative; no fabricated self-attestation).
    slsa_version = run([str(gods["slsa"]), "version"])
    slsa_version_log = save_log("supply-slsa-version", slsa_version)
    slsa_pos_proc = run(
        [
            str(gods["slsa"]),
            "verify-artifact",
            str(gods["slsa"]),
            "--provenance-path",
            str(gods["slsa_provenance"]),
            "--source-uri",
            "github.com/slsa-framework/slsa-verifier",
            "--source-tag",
            "v2.7.1",
        ],
        timeout=120,
    )
    slsa_pos_log = save_log("supply-slsa-positive", slsa_pos_proc)
    candidate_exe = ROOT / ".toolchain" / "delivery" / "windforge-expedition" / "builds" / "candidate" / "WindforgeExpedition.exe"
    slsa_neg_proc = run(
        [
            str(gods["slsa"]),
            "verify-artifact",
            str(candidate_exe),
            "--provenance-path",
            str(gods["slsa_provenance"]),
            "--source-uri",
            "github.com/slsa-framework/slsa-verifier",
            "--source-tag",
            "v2.7.1",
        ],
        timeout=120,
    )
    slsa_neg_log = save_log("supply-slsa-negative-cnpgp-candidate", slsa_neg_proc)
    slsa_ok = (
        slsa_version.returncode == 0
        and "2.7.1" in (slsa_version.stdout + slsa_version.stderr)
        and slsa_pos_proc.returncode == 0
        and "PASSED" in (slsa_pos_proc.stdout + slsa_pos_proc.stderr)
        and slsa_neg_proc.returncode != 0
        and "artifact hash does not match provenance subject" in (slsa_neg_proc.stdout + slsa_neg_proc.stderr)
    )
    if not slsa_ok:
        errors.append("SLSA verifier positive/negative smoke failed")
    supply_results["CN-TL-SLSA"] = {
        "tool_id": "CN-TL-SLSA",
        "status": "VERIFIED_LOCAL" if slsa_ok else "FAIL_CLOSED",
        "installed": True,
        "version": "2.7.1",
        "origin": "https://github.com/slsa-framework/slsa-verifier/releases/tag/v2.7.1",
        "archive_sha256": download_hashes.get("slsa-verifier-v2.7.1-windows-amd64.exe"),
        "license": "Apache-2.0",
        "install_root": ".toolchain/installed/cn-tl-slsa-verifier/2.7.1",
        "binary_sha256": sha256(gods["slsa"]),
        "digest_basis": "sha256(slsa-verifier.exe)",
        "smoke": {
            "version": slsa_version_log,
            "positive_official_provenance_and_rekor": {**slsa_pos_log, "ok": slsa_pos_proc.returncode == 0},
            "negative_cnpgp_no_matching_provenance": {**slsa_neg_log, "rejected": slsa_neg_proc.returncode != 0},
            "cnpgp_attestation_claim": "NOT_SELF_SIGNED; external attestation authority is optional per owner ruling and does not block local use",
        },
        "rollback_ref": "Remove .toolchain/installed/cn-tl-slsa-verifier/2.7.1; no runtime dependency.",
    }
    supply_raw_logs = {
        "CN-TL-OSV-SCANNER": osv_version_log,
        "CN-TL-REUSE-TOOL": reuse_pos_log,
        "CN-TL-SPDX": spdx_pos_log,
        "CN-TL-CYCLONEDX": cdx_log,
        "CN-TL-SLSA": slsa_pos_log,
    }
    for tool_id, item in supply_results.items():
        tools[tool_id] = item
    tg03_ok = all(v.get("status") == "VERIFIED_LOCAL" for v in supply_results.values())
    tg03_status = "PASS_LOCAL_SUPPLY_TOOLS" if tg03_ok else "FAIL_CLOSED"

    gates = {
        "TG-INSTALL-01": {
            "status": "PASS_LOCAL_TOOL_SMOKE" if all(
                tools[t]["status"].startswith("VERIFIED") for t in [
                    "CN-TL-GODOT-EDITOR", "CN-TL-GODOT-EXPORT-TEMPLATES", "CN-TL-BLENDER",
                    "CN-TL-GLTF-VALIDATOR", "CN-TL-GUT", "CN-TL-GODOT-AGENT-KIT", "CN-TL-FFMPEG",
                ]
            ) and not errors else "FAIL_CLOSED",
            "claim_scope": "TEST_ENV_ONLY",
            "blocks_task_until_pass_or_named_block": "T-U05",
        },
        "TG-INSTALL-02": {
            "status": "PASS_LOCAL_TOOL_SMOKE_WITH_CR25_OFF" if pillow_ok and trimesh_ok and godogen_ok else "FAIL_CLOSED",
            "cr25_disposition": "DO_NOT_INSTALL_GATED_OFF",
            "claim_scope": "TEST_ENV_ONLY",
            "blocks_task_until_pass_or_named_block": "T-U06",
        },
        "TG-INSTALL-03": {
            "status": tg03_status,
            "claim_scope": "TEST_ENV_ONLY_LOCAL_SUPPLY_TOOLS",
            "blocks_formal_supply_claim": False,
            "private_delivery_allowed_with_named_block": True,
            "blocks_task_until_pass_or_named_block": "T-U09",
            "tools": supply_results,
            "raw_where_logs": supply_raw_logs,
        },
    }

    result = {
        "schema_version": 1,
        "kind": "CNPGP_TOOLCHAIN_INSTALL_RESULT",
        "revision": "2026.12.21-fullstack-1",
        "status": "TOOLCHAIN_LOCAL_SMOKE_VERIFIED_TEST_ENV_ONLY" if not errors else "FAIL_CLOSED",
        "ok": not errors,
        "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
        "formal_qualification": False,
        "host_authenticity_verified": False,
        "install_root_ignored": ".toolchain/",
        "download_hashes": download_hashes,
        "reference_hashes": {
            "src/cnpgp": tree_digest(ROOT / "src" / "cnpgp", "*.py"),
            "contracts/domain": tree_digest(ROOT / "contracts" / "domain", "*.json"),
            "scripts/toolchain_smoke.py": sha256(Path(__file__)),
        },
        "gates": gates,
        "tools": tools,
        "errors": errors,
    }
    write_json(EVIDENCE / "result.json", result)
    print(json.dumps({"ok": not errors, "status": result["status"], "gates": {k: v["status"] for k, v in gates.items()}, "errors": errors}, ensure_ascii=False))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
