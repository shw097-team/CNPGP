#!/usr/bin/env python3
"""Package CNPGP v0.2.1 Windforge Expedition as one standalone Windows x64 EXE.

The export is a background/headless build only. It embeds the PCK into the
Windows release executable, copies the resulting single file to an ignored
delivery path, and verifies it from a clean directory containing only that
EXE. It never opens a foreground game window or sends physical input.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
PROJECT_SRC = ROOT / "games" / "windforge-expedition"
GODOT = (
    ROOT
    / ".toolchain"
    / "installed"
    / "cn-tl-godot-editor"
    / "4.8-stable"
    / "Godot_v4.8-stable_win64_console.exe"
)
TEMPLATES = (
    ROOT
    / ".toolchain"
    / "installed"
    / "cn-tl-godot-export-templates"
    / "4.8-stable"
    / "templates"
)
SEALED_IMPORT_CACHE = (
    ROOT / ".toolchain" / "delivery" / "windforge-import-cache" / ".godot"
)
DELIVERY_DIR = ROOT / ".toolchain" / "delivery" / "acceptance-v0.2.1"
DELIVERY_EXE = DELIVERY_DIR / "WindforgeExpedition-v0.2.1-win64.exe"
EVIDENCE = ROOT / "evidence" / "acceptance-v0.2.1"
PRODUCT_VERSION = "0.2.1"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def ensure_inside(path: Path, base: Path) -> Path:
    resolved = path.resolve()
    root = base.resolve()
    if resolved != root and not resolved.is_relative_to(root):
        raise RuntimeError(f"refusing path outside {root}: {resolved}")
    return resolved


def run(
    cmd: list[str],
    *,
    env: dict[str, str] | None = None,
    timeout: int = 300,
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
    )


def write_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def main() -> int:
    if not GODOT.is_file():
        raise SystemExit(f"missing Godot console editor: {GODOT}")
    if not TEMPLATES.is_dir():
        raise SystemExit(f"missing Godot export templates: {TEMPLATES}")
    if not PROJECT_SRC.is_dir():
        raise SystemExit(f"missing Windforge project: {PROJECT_SRC}")

    EVIDENCE.mkdir(parents=True, exist_ok=True)
    DELIVERY_DIR.mkdir(parents=True, exist_ok=True)
    # Only replace this script's own known delivery files.
    for name in (
        "WindforgeExpedition-v0.2.1-win64.exe",
        "README-ACCEPTANCE.txt",
        "SHA256SUMS.txt",
        "BUILD-INFO.json",
    ):
        target = DELIVERY_DIR / name
        if target.exists():
            ensure_inside(target, DELIVERY_DIR)
            target.unlink()

    tmp_root = ROOT / ".tmp"
    tmp_root.mkdir(parents=True, exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix="windforge-exe-", dir=tmp_root)).resolve()
    errors: list[str] = []
    export_stdout = ""
    export_stderr = ""
    smoke_stdout = ""
    smoke_stderr = ""
    export_exit: int | None = None
    smoke_exit: int | None = None
    staging_files: list[str] = []
    import_mode = "sealed-import-cache"

    try:
        project = work / "project"
        appdata = work / "appdata"
        staging = work / "export"
        smoke_dir = work / "standalone-smoke"
        smoke_appdata = work / "smoke-appdata"
        export_templates = appdata / "Godot" / "export_templates" / "4.8.stable"
        env = os.environ.copy()
        env["APPDATA"] = str(appdata)
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        shutil.copytree(
            TEMPLATES,
            export_templates,
            ignore=shutil.ignore_patterns("__pycache__"),
        )

        def ignore_project(_dir: str, names: list[str]) -> set[str]:
            return {
                name
                for name in names
                if name in {".godot", "__pycache__", ".pytest_cache"}
            }

        shutil.copytree(PROJECT_SRC, project, ignore=ignore_project)
        if SEALED_IMPORT_CACHE.is_dir():
            shutil.copytree(SEALED_IMPORT_CACHE, project / ".godot")
        else:
            import_mode = "fresh-headless-import"
            imported = run(
                [str(GODOT), "--headless", "--path", str(project), "--import", "--quit"],
                env=env,
                timeout=300,
            )
            (EVIDENCE / "import.stdout.txt").write_text(
                imported.stdout, encoding="utf-8"
            )
            (EVIDENCE / "import.stderr.txt").write_text(
                imported.stderr, encoding="utf-8"
            )
            if imported.returncode != 0:
                errors.append(f"fresh import failed: exit={imported.returncode}")

        project_file = project / "project.godot"
        project_text = project_file.read_text(encoding="utf-8")
        old_setting = 'config/version="0.1.0"'
        if old_setting not in project_text:
            errors.append("project.godot config/version=0.1.0 not found")
        project_text = project_text.replace(
            old_setting, f'config/version="{PRODUCT_VERSION}"', 1
        )
        project_file.write_text(project_text, encoding="utf-8", newline="\n")

        preset_file = project / "export_presets.cfg"
        preset_text = preset_file.read_text(encoding="utf-8")
        replacements = {
            "application/modify_resources=false": "application/modify_resources=true",
            'application/icon=""': 'application/icon="res://icon.svg"',
            "binary_format/embed_pck=false": "binary_format/embed_pck=true",
            'application/file_version=""': 'application/file_version="0.2.1.0"',
            'application/product_version=""': f'application/product_version="{PRODUCT_VERSION}"',
        }
        for old, new in replacements.items():
            if old not in preset_text:
                errors.append(f"export preset missing expected setting: {old}")
            preset_text = preset_text.replace(old, new, 1)
        preset_file.write_text(preset_text, encoding="utf-8", newline="\n")

        staging.mkdir(parents=True, exist_ok=True)
        staged_exe = staging / "WindforgeExpedition-v0.2.1-win64.exe"
        exported = run(
            [
                str(GODOT),
                "--headless",
                "--path",
                str(project),
                "--export-release",
                "Windows Desktop",
                str(staged_exe),
            ],
            env=env,
            timeout=600,
        )
        export_exit = exported.returncode
        export_stdout = exported.stdout
        export_stderr = exported.stderr
        (EVIDENCE / "export.stdout.txt").write_text(export_stdout, encoding="utf-8")
        (EVIDENCE / "export.stderr.txt").write_text(export_stderr, encoding="utf-8")
        if export_exit != 0:
            errors.append(f"Godot export failed: exit={export_exit}")
        staging_files = sorted(
            p.name for p in staging.iterdir() if p.is_file()
        )
        if not staged_exe.is_file():
            errors.append("embedded-PCK export did not produce the expected EXE")
        if errors:
            raise RuntimeError("; ".join(errors))

        # Copy the finished single EXE to the ignored acceptance delivery path.
        shutil.copy2(staged_exe, DELIVERY_EXE)
        exe_bytes = DELIVERY_EXE.stat().st_size
        exe_sha = sha256(DELIVERY_EXE)

        # Clean-room check: the directory contains ONLY the single EXE.
        smoke_dir.mkdir(parents=True, exist_ok=True)
        smoke_exe = smoke_dir / DELIVERY_EXE.name
        shutil.copy2(DELIVERY_EXE, smoke_exe)
        smoke_appdata.mkdir(parents=True, exist_ok=True)
        smoke_env = os.environ.copy()
        smoke_env["APPDATA"] = str(smoke_appdata)
        smoke_env["PYTHONDONTWRITEBYTECODE"] = "1"
        smoke = run(
            [str(smoke_exe), "--headless", "--quit-after", "6"],
            env=smoke_env,
            timeout=60,
        )
        smoke_exit = smoke.returncode
        smoke_stdout = smoke.stdout
        smoke_stderr = smoke.stderr
        (EVIDENCE / "standalone-smoke.stdout.txt").write_text(
            smoke_stdout, encoding="utf-8"
        )
        (EVIDENCE / "standalone-smoke.stderr.txt").write_text(
            smoke_stderr, encoding="utf-8"
        )
        ready_token = f"WINDFORGE_READY phase=TITLE version={PRODUCT_VERSION}"
        standalone_ready = smoke_exit == 0 and ready_token in smoke_stdout
        script_errors = [
            line
            for line in (smoke_stdout + "\n" + smoke_stderr).splitlines()
            if "SCRIPT ERROR" in line or "Parse Error" in line
        ]
        if not standalone_ready:
            errors.append("standalone headless EXE smoke did not reach WINDFORGE_READY")
        if script_errors:
            errors.append("standalone headless EXE smoke reported script errors")

        # Acceptance notes and checksums are small and live beside the EXE.
        readme = (
            "CNPGP v0.2.1 — Windforge Expedition 最終驗收 EXE\n"
            "====================================================\n\n"
            f"檔案：{DELIVERY_EXE.name}\n"
            f"SHA-256：{exe_sha}\n"
            "平台：Windows x64；Godot 4.8 stable；內嵌 PCK（單一 EXE）\n\n"
            "啟動方式：\n"
            "  直接雙擊 WindforgeExpedition-v0.2.1-win64.exe。\n"
            "  不需要安裝，也不需要另外保留 .pck 檔。\n\n"
            "操作：\n"
            "  ENTER 開始 / END 後再開新遠征；WASD 移動；E 互動、採集、修復、進門；\n"
            "  SPACE 或 J 攻擊；1/2/3 選擇強化；死亡後 R 重試；F5 / F9 存讀檔；\n"
            "  F2 切換美術 profile；P 暫停；M 音訊；+/- 音量；F11 全螢幕；Q 離開。\n\n"
            "證據邊界：\n"
            "  這是本地測試環境 (TEST_ENV_ONLY_LOCAL_RUNTIME) 驗收檔案，不是 host attestation、\n"
            "  PA-ASES J5、formal qualification、OSS 授權或 Steam / store 上架版本。\n"
            "  本機背景 headless 啟動已驗證；實際視窗與人工遊玩體驗由使用者最終驗收。\n"
            "  作品授權：LicenseRef-CNPGP-Proprietary-Pending（全部權利保留）。\n"
        )
        (DELIVERY_DIR / "README-ACCEPTANCE.txt").write_text(
            readme, encoding="utf-8", newline="\r\n"
        )
        (DELIVERY_DIR / "SHA256SUMS.txt").write_text(
            f"{exe_sha}  {DELIVERY_EXE.name}\n", encoding="utf-8", newline="\n"
        )
        summary = {
            "schema_version": 1,
            "kind": "CNPGP_WINDFORGE_ACCEPTANCE_EXE_PACKAGE",
            "status": "PACKAGED_AND_HEADLESS_SMOKE_VERIFIED"
            if not errors
            else "FAIL_CLOSED",
            "ok": not errors,
            "claim_scope": "TEST_ENV_ONLY_LOCAL_RUNTIME",
            "formal_qualification": False,
            "host_authenticity_verified": False,
            "created_at": datetime.now(timezone.utc)
            .replace(microsecond=0)
            .isoformat()
            .replace("+00:00", "Z"),
            "product_version": PRODUCT_VERSION,
            "game": "Windforge Expedition",
            "platform": "Windows x64",
            "godot_version": "4.8.stable",
            "export_mode": "release",
            "embedded_pck": True,
            "single_executable": True,
            "import_mode": import_mode,
            "project_source": "games/windforge-expedition",
            "project_version_override_in_build_copy": PRODUCT_VERSION,
            "delivery_exe": {
                "path": DELIVERY_EXE.relative_to(ROOT).as_posix(),
                "name": DELIVERY_EXE.name,
                "bytes": exe_bytes,
                "sha256": exe_sha,
            },
            "staging_files": staging_files,
            "export_exit": export_exit,
            "standalone_clean_dir": {
                "only_file_in_dir": [smoke_exe.name],
                "external_pck_present": False,
                "exit": smoke_exit,
                "stdout_contains_ready": standalone_ready,
                "ready_token": ready_token,
                "script_errors": script_errors,
                "visible_window_used": False,
                "physical_input_used": False,
            },
            "artifacts": [
                "README-ACCEPTANCE.txt",
                "SHA256SUMS.txt",
                "BUILD-INFO.json",
            ],
            "errors": errors,
            "limitations": [
                "Background/headless packaging and smoke verification only; no foreground Godot window or physical input was used.",
                "Visual play, audio playback and human acceptance remain for the user to perform.",
                "Not host attestation, PA-ASES J5, formal qualification, OSS license grant, or Steam/store submission.",
            ],
        }
        (EVIDENCE / "exe-package.json").write_text(
            json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
            newline="\n",
        )
        (DELIVERY_DIR / "BUILD-INFO.json").write_text(
            json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
            newline="\n",
        )
        print(
            json.dumps(
                {
                    "ok": not errors,
                    "status": summary["status"],
                    "exe": summary["delivery_exe"],
                    "export_exit": export_exit,
                    "standalone_smoke_exit": smoke_exit,
                    "ready": standalone_ready,
                    "errors": errors,
                },
                ensure_ascii=False,
                indent=2,
            )
        )
        return 0 if not errors else 1
    except Exception as exc:  # fail closed with a bounded reason
        if not errors:
            errors.append(str(exc))
        failure = {
            "schema_version": 1,
            "kind": "CNPGP_WINDFORGE_ACCEPTANCE_EXE_PACKAGE",
            "status": "FAIL_CLOSED",
            "ok": False,
            "claim_scope": "TEST_ENV_ONLY_LOCAL_RUNTIME",
            "formal_qualification": False,
            "host_authenticity_verified": False,
            "product_version": PRODUCT_VERSION,
            "export_exit": export_exit,
            "smoke_exit": smoke_exit,
            "staging_files": staging_files,
            "errors": errors,
            "export_stdout_tail": export_stdout[-4000:],
            "export_stderr_tail": export_stderr[-4000:],
            "smoke_stdout_tail": smoke_stdout[-4000:],
            "smoke_stderr_tail": smoke_stderr[-4000:],
        }
        (EVIDENCE / "exe-package.json").write_text(
            json.dumps(failure, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
            newline="\n",
        )
        print(json.dumps(failure, ensure_ascii=False, indent=2))
        return 1
    finally:
        ensure_inside(work, tmp_root)
        shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
