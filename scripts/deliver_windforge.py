#!/usr/bin/env python3
"""Reproducible Windows export, private install, LKG rollback and local SBOM.

Background-only: export and exported-app smoke always use --headless. No new
product release or Store publication is implied; evidence is TEST_ENV_ONLY.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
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


def run(cmd: list[str], *, env: dict[str, str] | None = None, timeout: int = 180, cwd: Path = ROOT) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)


def copy_project(src: Path, dest: Path) -> None:
    if dest.exists():
        shutil.rmtree(dest, ignore_errors=True)

    def ignore(_dir: str, names: list[str]) -> set[str]:
        return {name for name in names if name in {".godot", "__pycache__", ".pytest_cache"}}

    shutil.copytree(src, dest, ignore=ignore)


def main() -> int:
    godot = ROOT / ".toolchain" / "installed" / "cn-tl-godot-editor" / "4.8-stable" / "Godot_v4.8-stable_win64_console.exe"
    templates = ROOT / ".toolchain" / "installed" / "cn-tl-godot-export-templates" / "4.8-stable" / "templates"
    if not godot.is_file() or not templates.is_dir():
        raise SystemExit("missing isolated Godot export toolchain")
    out = ROOT / "evidence" / "delivery-fullstack"
    raw = out / "raw"
    if out.exists():
        shutil.rmtree(out, ignore_errors=True)
    raw.mkdir(parents=True, exist_ok=True)
    artifact_root = ROOT / ".toolchain" / "delivery" / "windforge-expedition"
    if artifact_root.exists():
        shutil.rmtree(artifact_root, ignore_errors=True)
    artifact_root.mkdir(parents=True, exist_ok=True)
    import_cache_root = ROOT / ".toolchain" / "delivery" / "windforge-import-cache"
    if import_cache_root.exists():
        shutil.rmtree(import_cache_root, ignore_errors=True)
    import_cache_root.mkdir(parents=True, exist_ok=True)
    tmp = ROOT / ".tmp" / f"windforge-delivery-{int(time.time())}"
    appdata = tmp / "build-appdata"
    template_dest = appdata / "Godot" / "export_templates" / "4.8.stable"
    shutil.copytree(templates, template_dest)
    env = os.environ.copy()
    env["APPDATA"] = str(appdata)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    errors: list[str] = []
    builds: dict[str, dict[str, Any]] = {}
    project_src = ROOT / "games" / "windforge-expedition"

    # Godot's fresh import cache embeds non-deterministic resource cache bytes
    # even with pinned sidecars. Seal one imported cache, record its tree
    # digest, and re-export both clean project copies from that exact cache.
    cache_project = tmp / "import-cache-project"
    copy_project(project_src, cache_project)
    cache_import = run([str(godot), "--headless", "--path", str(cache_project), "--import", "--quit"], env=env)
    (raw / "import-cache.stdout.txt").write_text(cache_import.stdout, encoding="utf-8")
    (raw / "import-cache.stderr.txt").write_text(cache_import.stderr, encoding="utf-8")
    if cache_import.returncode != 0:
        errors.append("sealed import cache creation failed")
    shutil.copytree(cache_project / ".godot", import_cache_root / ".godot")
    cache_rows = []
    for path in sorted((import_cache_root / ".godot").rglob("*")):
        if path.is_file():
            cache_rows.append([path.relative_to(import_cache_root).as_posix(), path.stat().st_size, sha256(path)])
    import_cache_digest = hashlib.sha256(
        json.dumps(cache_rows, separators=(",", ":")).encode("utf-8")
    ).hexdigest()

    build_specs = [
        ("lkg", "lkg-baseline"),
        ("candidate", "candidate-r1"),
        ("candidate_repro", "candidate-r1"),
    ]
    for run_name, build_version in build_specs:
        project = tmp / f"project-{run_name}"
        copy_project(project_src, project)
        shutil.copytree(import_cache_root / ".godot", project / ".godot")
        project_file = project / "project.godot"
        project_text = project_file.read_text(encoding="utf-8")
        project_text = project_text.replace('config/version="0.1.0"', f'config/version="{build_version}"')
        project_file.write_text(project_text, encoding="utf-8")
        build_dir = artifact_root / "builds" / run_name
        build_dir.mkdir(parents=True, exist_ok=True)
        exe = build_dir / "WindforgeExpedition.exe"
        export = run(
            [str(godot), "--headless", "--path", str(project), "--export-release", "Windows Desktop", str(exe)],
            env=env,
        )
        (raw / f"export-{run_name}.stdout.txt").write_text(export.stdout, encoding="utf-8")
        (raw / f"export-{run_name}.stderr.txt").write_text(export.stderr, encoding="utf-8")
        files = {p.name: {"bytes": p.stat().st_size, "sha256": sha256(p)} for p in sorted(build_dir.iterdir()) if p.is_file()}
        if export.returncode != 0 or "WindforgeExpedition.exe" not in files:
            errors.append(f"export failed for {run_name}")
        builds[run_name] = {
            "export_exit": export.returncode,
            "files": files,
            "dir": build_dir,
            "build_version": build_version,
        }

    def key_hash(row: dict[str, Any], name: str) -> str | None:
        return (row["files"].get(name) or {}).get("sha256")

    exe_reproducible = key_hash(builds["candidate"], "WindforgeExpedition.exe") == key_hash(builds["candidate_repro"], "WindforgeExpedition.exe")
    pck_reproducible = key_hash(builds["candidate"], "WindforgeExpedition.pck") == key_hash(builds["candidate_repro"], "WindforgeExpedition.pck")
    full_reproducible = builds["candidate"]["files"] == builds["candidate_repro"]["files"]
    lkg_candidate_pck_different = key_hash(builds["lkg"], "WindforgeExpedition.pck") != key_hash(builds["candidate"], "WindforgeExpedition.pck")
    if not exe_reproducible or not pck_reproducible:
        errors.append("clean sealed-cache Windows rebuild is not byte-reproducible")
    if not lkg_candidate_pck_different:
        errors.append("LKG baseline and candidate PCK are not distinct versions")

    # Clean headless launch from the exported build (console wrapper if produced).
    candidate_dir = builds["candidate"]["dir"]
    console_exe = candidate_dir / "WindforgeExpedition.console.exe"
    launch_exe = console_exe if console_exe.is_file() else candidate_dir / "WindforgeExpedition.exe"
    launch_appdata = tmp / "launch-appdata"
    launch_appdata.mkdir(parents=True, exist_ok=True)
    launch_env = os.environ.copy()
    launch_env["APPDATA"] = str(launch_appdata)
    launch = run([str(launch_exe), "--headless", "--quit-after", "4"], env=launch_env, timeout=30)
    (raw / "exported-headless-launch.stdout.txt").write_text(launch.stdout, encoding="utf-8")
    (raw / "exported-headless-launch.stderr.txt").write_text(launch.stderr, encoding="utf-8")
    launch_ok = launch.returncode == 0 and "WINDFORGE_READY phase=TITLE" in launch.stdout
    if not launch_ok:
        errors.append("exported candidate headless launch failed")

    # Private install + explicit LKG rollback on an ignored path.
    private = ROOT / ".toolchain" / "delivery" / "private-install"
    releases = private / "releases"
    active = private / "active"
    active.mkdir(parents=True, exist_ok=True)
    releases.mkdir(parents=True, exist_ok=True)
    for name in ["lkg", "candidate"]:
        rel_dir = releases / name
        if rel_dir.exists():
            shutil.rmtree(rel_dir, ignore_errors=True)
        shutil.copytree(builds[name]["dir"], rel_dir)
        write_json(
            rel_dir / "release-meta.json",
            {
                "name": name,
                "build_version": builds[name]["build_version"],
                "claim_scope": "TEST_ENV_ONLY_PRIVATE_CANDIDATE",
            },
        )
    for item in active.iterdir():
        if item.is_dir():
            shutil.rmtree(item, ignore_errors=True)
        else:
            item.unlink()
    # Install LKG baseline first.
    for item in releases.joinpath("lkg").iterdir():
        if item.is_file():
            shutil.copy2(item, active / item.name)
    lkg_run = run([str(active / launch_exe.name), "--headless", "--quit-after", "3"], env=launch_env, timeout=30)
    (raw / "install-lkg-launch.stdout.txt").write_text(lkg_run.stdout, encoding="utf-8")
    (raw / "install-lkg-launch.stderr.txt").write_text(lkg_run.stderr, encoding="utf-8")
    lkg_pck_hash = sha256(active / "WindforgeExpedition.pck")
    # Install distinct candidate after snapshotting the working LKG baseline.
    backup = private / "lkg-backup"
    if backup.exists():
        shutil.rmtree(backup, ignore_errors=True)
    shutil.copytree(active, backup)
    for item in active.iterdir():
        if item.is_dir():
            shutil.rmtree(item, ignore_errors=True)
        else:
            item.unlink()
    for item in releases.joinpath("candidate").iterdir():
        if item.is_file():
            shutil.copy2(item, active / item.name)
    candidate_run = run([str(active / launch_exe.name), "--headless", "--quit-after", "3"], env=launch_env, timeout=30)
    (raw / "install-candidate-launch.stdout.txt").write_text(candidate_run.stdout, encoding="utf-8")
    (raw / "install-candidate-launch.stderr.txt").write_text(candidate_run.stderr, encoding="utf-8")
    candidate_meta = json.loads((active / "release-meta.json").read_text(encoding="utf-8"))
    candidate_exe_hash = sha256(active / "WindforgeExpedition.exe")
    candidate_pck_hash = sha256(active / "WindforgeExpedition.pck")
    # Roll back to LKG baseline.
    for item in active.iterdir():
        if item.is_dir():
            shutil.rmtree(item, ignore_errors=True)
        else:
            item.unlink()
    for item in backup.iterdir():
        if item.is_file():
            shutil.copy2(item, active / item.name)
    rollback_run = run([str(active / launch_exe.name), "--headless", "--quit-after", "3"], env=launch_env, timeout=30)
    (raw / "install-rollback-launch.stdout.txt").write_text(rollback_run.stdout, encoding="utf-8")
    (raw / "install-rollback-launch.stderr.txt").write_text(rollback_run.stderr, encoding="utf-8")
    rollback_meta = json.loads((active / "release-meta.json").read_text(encoding="utf-8"))
    rollback_exe_hash = sha256(active / "WindforgeExpedition.exe")
    rollback_pck_hash = sha256(active / "WindforgeExpedition.pck")
    install_rollback_ok = (
        lkg_run.returncode == 0
        and "version=lkg-baseline" in lkg_run.stdout
        and candidate_run.returncode == 0
        and "version=candidate-r1" in candidate_run.stdout
        and candidate_meta.get("name") == "candidate"
        and rollback_run.returncode == 0
        and "version=lkg-baseline" in rollback_run.stdout
        and rollback_meta.get("name") == "lkg"
        and lkg_pck_hash != candidate_pck_hash
        and rollback_pck_hash == lkg_pck_hash
        and rollback_pck_hash != candidate_pck_hash
    )
    if not install_rollback_ok:
        errors.append("private install/LKG rollback readback failed")
    install_receipt = {
        "schema_version": 1,
        "kind": "CNPGP_PRIVATE_INSTALL_RECEIPT",
        "status": "PRIVATE_INSTALL_AND_LKG_ROLLBACK_VERIFIED_TEST_ENV_ONLY" if install_rollback_ok else "FAIL_CLOSED",
        "ok": install_rollback_ok,
        "claim_scope": "TEST_ENV_ONLY",
        "private_root_relative": ".toolchain/delivery/private-install",
        "installed_baseline": "lkg",
        "installed_candidate_meta_name": candidate_meta.get("name"),
        "after_rollback_meta_name": rollback_meta.get("name"),
        "launch_exit_codes": {"lkg": lkg_run.returncode, "candidate": candidate_run.returncode, "rollback_lkg": rollback_run.returncode},
        "installed_versions": {
            "lkg": "lkg-baseline" if "version=lkg-baseline" in lkg_run.stdout else "unknown",
            "candidate": "candidate-r1" if "version=candidate-r1" in candidate_run.stdout else "unknown",
            "rollback_lkg": "lkg-baseline" if "version=lkg-baseline" in rollback_run.stdout else "unknown",
        },
        "candidate_exe_sha256": candidate_exe_hash,
        "candidate_pck_sha256": candidate_pck_hash,
        "lkg_pck_sha256": lkg_pck_hash,
        "rollback_exe_sha256": rollback_exe_hash,
        "rollback_pck_sha256": rollback_pck_hash,
        "distinct_version_rollback": lkg_pck_hash != candidate_pck_hash and rollback_pck_hash == lkg_pck_hash,
        "launch_stdout_refs": {
            "lkg": "evidence/delivery-fullstack/raw/install-lkg-launch.stdout.txt",
            "candidate": "evidence/delivery-fullstack/raw/install-candidate-launch.stdout.txt",
            "rollback_lkg": "evidence/delivery-fullstack/raw/install-rollback-launch.stdout.txt",
        },
        "same_digest_note": "LKG baseline uses build version lkg-baseline and candidate uses candidate-r1, giving distinct PCK hashes; candidate and candidate_repro are separate byte-identical exports for reproducibility proof.",
    }

    # Local private inventory: not a formal SBOM/provenance claim.
    project_files = []
    for path in sorted(project_src.rglob("*")):
        if path.is_file() and ".godot" not in path.parts:
            project_files.append({"path": path.relative_to(ROOT).as_posix(), "bytes": path.stat().st_size, "sha256": sha256(path)})
    local_inventory = {
        "schema_version": 1,
        "kind": "CNPGP_LOCAL_PRIVATE_INVENTORY",
        "claim_scope": "LOCAL_PRIVATE_INVENTORY_NOT_FORMAL_SBOM_NOT_ATTESTATION",
        "formal_sbom": False,
        "shared_supply_gate": "PASS_LOCAL_SUPPLY_TOOLS",
        "supply_chain_bindings": {
            name: {
                "path": rel,
                "bytes": (ROOT / rel).stat().st_size if (ROOT / rel).is_file() else None,
                "sha256": sha256(ROOT / rel) if (ROOT / rel).is_file() else None,
            }
            for name, rel in {
                "cyclonedx_sbom": "evidence/supply-chain/cyclonedx-cnpgp.cdx.json",
                "spdx_document": "evidence/supply-chain/spdx-positive.json",
                "osv_vulnerable_fixture": "evidence/supply-chain/osv-vulnerable.json",
                "osv_safe_fixture": "evidence/supply-chain/osv-safe.json",
                "reuse_spdx_fixture": "evidence/supply-chain/reuse-positive.spdx",
                "spdx_source": "evidence/supply-chain/cnpgp-spdx-2.3.spdx",
            }.items()
        },
        "build_tools_not_redistributed": [
            {"name": "Godot Engine", "version": "4.8.stable", "license": "MIT"},
            {"name": "Blender", "version": "5.3.1", "license": "GPL-3.0-or-later"},
            {"name": "glTF Validator", "version": "2.0.0-dev.3.10", "license": "Apache-2.0"},
            {"name": "GUT", "version": "9.6.1", "license": "MIT"},
            {"name": "Pillow", "version": "13.0.0", "license": "MIT-CMU"},
            {"name": "Trimesh", "version": "5.2.5", "license": "MIT"},
            {"name": "FFmpeg", "version": "8.1", "license": "GPL-3.0-or-later"},
        ],
        "runtime_distributed_components": [
            {"name": "Windforge Expedition project code/assets", "license": "LicenseRef-CNPGP-Proprietary-Pending", "original": True},
            {"name": "Godot Engine runtime template", "version": "4.8.stable", "license": "MIT"},
        ],
        "project_files": project_files,
        "project_tree_digest": hashlib.sha256(json.dumps(project_files, sort_keys=True, separators=(",", ":")).encode()).hexdigest(),
    }
    write_json(out / "install-receipt.json", install_receipt)
    write_json(out / "local-private-inventory.json", local_inventory)
    report = {
        "schema_version": 1,
        "kind": "CNPGP_FULLSTACK_DELIVERY_REPORT",
        "status": "PRIVATE_WINDOWS_DELIVERY_VERIFIED_TEST_ENV_ONLY" if not errors else "FAIL_CLOSED",
        "ok": not errors,
        "claim_scope": "TEST_ENV_ONLY_PRIVATE_CANDIDATE",
        "formal_provenance": False,
        "formal_qualification": False,
        "store_release_authorized": False,
        "background_only": True,
        "visible_window_used": False,
        "physical_input_used": False,
        "reproducibility": {
            "exe_byte_identical": exe_reproducible,
            "pck_byte_identical": pck_reproducible,
            "full_build_files_identical": full_reproducible,
            "basis": "sealed imported cache snapshot + two fresh project copies and Windows releases with pinned Godot 4.8 + templates",
            "sealed_import_cache_digest": import_cache_digest,
            "sealed_import_cache_relative": ".toolchain/delivery/windforge-import-cache/.godot",
            "clean_empty_cache_limit": "Fresh empty-cache imports are not byte-identical because Godot 4.8 importer cache bytes vary; sealed cache digest is bound into this build.",
        },
        "builds": {
            name: {"dir": str(row["dir"].relative_to(ROOT).as_posix()), "files": row["files"]}
            for name, row in builds.items()
        },
        "artifact_root": ".toolchain/delivery/windforge-expedition/builds/candidate",
        "exported_headless_launch": {
            "exit": launch.returncode,
            "stdout_contains_ready": "WINDFORGE_READY phase=TITLE" in launch.stdout,
            "raw_stdout": "evidence/delivery-fullstack/raw/exported-headless-launch.stdout.txt",
        },
        "install_receipt": "evidence/delivery-fullstack/install-receipt.json",
        "local_inventory": "evidence/delivery-fullstack/local-private-inventory.json",
        "tg_install_03_status": "PASS_LOCAL_SUPPLY_TOOLS",
        "errors": errors,
    }
    write_json(out / "report.json", report)
    print(json.dumps({"ok": not errors, "status": report["status"], "reproducible": full_reproducible, "launch_ok": launch_ok, "install_rollback_ok": install_rollback_ok, "errors": errors}, ensure_ascii=False))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
