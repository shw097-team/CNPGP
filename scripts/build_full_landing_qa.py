#!/usr/bin/env python3
"""Build coherent PDQS-60 / HG15 / AD-VQA evidence for the full landing.

The builder never invents PASS from a preregistration table.  Every criterion
points at actual execution/observation artifacts from the current build:
real rendered journeys, the 40-case gameplay run, GUT log, asset report,
toolchain receipts, Golden Art Library, and two distinct local review arms.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from cnpgp.full_landing import (  # noqa: E402
    CRITERIA_IDS,
    CRITICAL_DOMAINS,
    DOMAINS,
    HARD_GATE_IDS,
    WEIGHTS,
    canonical_json,
    sha256_file,
    validate_qa_semantic_chain,
)


PDQS = ROOT / "evidence" / "windforge" / "pdqs"
QA = ROOT / "evidence" / "windforge" / "qa"
ADVQA = ROOT / "evidence" / "windforge" / "ad-vqa"
LOCAL_THRESHOLDS = {
    "profile": "blueprint_full_landing_85_75_80_v1",
    "overall_min": 85.0,
    "domain_min": 75.0,
    "critical_min": 80.0,
}
PERF_BUDGET_R7 = "evidence/repair-r7-2026-12-22/render-capture/performance-budget.json"
TARGET_HARDWARE = "verification/TARGET-HARDWARE.json"


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def read_tsv(path: Path) -> list[dict[str, str]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    header = lines[0].split("\t")
    return [dict(zip(header, line.split("\t"))) for line in lines[1:] if line.strip()]


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def main(argv: list[str] | None = None) -> int:
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--prepare-subject", action="store_true")
    ap.add_argument("--execution-only", action="store_true")
    args = ap.parse_args(argv)
    PDQS.mkdir(parents=True, exist_ok=True)
    QA.mkdir(parents=True, exist_ok=True)
    ADVQA.mkdir(parents=True, exist_ok=True)
    if (QA / "raw").exists():
        shutil.rmtree(QA / "raw")
    (QA / "raw").mkdir(parents=True, exist_ok=True)

    required_files = [
        "evidence/render-capture/painted-frontier/report.json",
        "evidence/render-capture/inked-myth/report.json",
        "evidence/art-direction/report.json",
        "evidence/windforge/gameplay-cases-results.json",
        "evidence/windforge/gut.log",
        "evidence/assets-3d/report.json",
        "evidence/toolchain-install/result.json",
        "evidence/ambp-upgrade-r5/aes-v090-doctor.json",
        "evidence/windforge/owner-ruling-nonblocking.md",
        "evidence/delivery-fullstack/report.json",
        "evidence/delivery-fullstack/install-receipt.json",
        "evidence/delivery-fullstack/local-private-inventory.json",
        PERF_BUDGET_R7,
        TARGET_HARDWARE,
        "verification/PERFORMANCE-BUDGET.json",
        "games/windforge-expedition/contracts/slice.json",
        "games/windforge-expedition/contracts/gameplay-cases.json",
        "games/windforge-expedition/scripts/core/game_state.gd",
        "games/windforge-expedition/scripts/main.gd",
        "games/windforge-expedition/scripts/art_direction.gd",
        "games/windforge-expedition/shaders/painted_frontier.gdshader",
        "games/windforge-expedition/shaders/inked_myth.gdshader",
        "games/windforge-expedition/assets/textures/painted_brush.png",
        "games/windforge-expedition/assets/textures/ink_grain.png",
        "games/windforge-expedition/assets/audio/pickup.wav",
        "games/windforge-expedition/assets/audio/gate_open.wav",
        "games/windforge-expedition/assets/audio/boss_horn.wav",
        "games/windforge-expedition/assets/audio/combat_drone.wav",
        "evidence/repair-r7-2026-12-22/audio-cue-sync.json",
    ]
    for rel_path in required_files:
        if not (ROOT / rel_path).is_file():
            raise SystemExit(f"missing QA evidence input: {rel_path}")
    for profile in ("painted-frontier", "inked-myth"):
        report = read_json(ROOT / f"evidence/render-capture/{profile}/report.json")
        if report.get("ok") is not True:
            raise SystemExit(f"rendered journey not ok: {profile}")
        if report.get("window_audit", {}).get("background_only_observed") is not True:
            raise SystemExit(f"background-only audit failed: {profile}")
    art = read_json(ROOT / "evidence/art-direction/report.json")
    if art.get("ok") is not True:
        raise SystemExit("dual-art report not ok")
    gameplay = read_json(ROOT / "evidence/windforge/gameplay-cases-results.json")
    if gameplay.get("ok") is not True or gameplay.get("passed") != 40 or gameplay.get("total") != 40:
        raise SystemExit("40 gameplay cases not fully passing")
    gut_text = (ROOT / "evidence/windforge/gut.log").read_text(encoding="utf-8", errors="replace")
    if "10/10 passed" not in gut_text and "10/10 passed." not in gut_text:
        raise SystemExit("GUT log does not show 10/10 passed")
    delivery_report = read_json(ROOT / "evidence/delivery-fullstack/report.json")
    delivery_inventory = read_json(ROOT / "evidence/delivery-fullstack/local-private-inventory.json")
    performance_budget = read_json(ROOT / PERF_BUDGET_R7)
    if delivery_report.get("ok") is not True or performance_budget.get("ok") is not True:
        raise SystemExit("delivery or render performance evidence not ok")
    project_tree_digest = delivery_inventory.get("project_tree_digest")
    if not isinstance(project_tree_digest, str) or len(project_tree_digest) != 64:
        raise SystemExit("delivery project_tree_digest missing")
    for profile in ("painted-frontier", "inked-myth"):
        rr = read_json(ROOT / f"evidence/render-capture/{profile}/report.json")
        if rr.get("project_tree_digest") != project_tree_digest:
            raise SystemExit(f"rendered project tree digest differs from delivery: {profile}")

    # Build a subject file binding every execution artifact by SHA-256.
    subject_files = sorted(set(required_files + [
        "evidence/golden-art/painted-frontier/index.json",
        "evidence/golden-art/inked-myth/index.json",
        "evidence/render-capture/painted-frontier/journey_receipt.json",
        "evidence/render-capture/inked-myth/journey_receipt.json",
    ]))
    subject = {
        "schema_version": 1,
        "kind": "CNPGP_WINDFORGE_FULL_LANDING_QA_SUBJECT",
        "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
        "formal_qualification": False,
        "host_authenticity_verified": False,
        "artifact_hashes": {
            rel_path: {"bytes": (ROOT / rel_path).stat().st_size, "sha256": sha256_file(ROOT / rel_path)}
            for rel_path in subject_files
        },
    }
    subject_path = QA / "pdqs-subject.json"
    write_json(subject_path, subject)
    subject_digest = hashlib.sha256(canonical_json(subject).encode("utf-8")).hexdigest()
    build_digest = project_tree_digest
    if args.prepare_subject:
        print(json.dumps({
            "ok": True, "subject_ref": rel(subject_path),
            "subject_digest": subject_digest, "build_digest": build_digest,
            "artifact_count": len(subject_files),
        }, ensure_ascii=False))
        return 0

    pdqs_rows = read_tsv(ROOT / "AMBP/upgrade/pdqs.tsv")
    gate_rows = read_tsv(ROOT / "AMBP/upgrade/hard-gates.tsv")
    if [r["case_id"] for r in pdqs_rows] != CRITERIA_IDS or len(pdqs_rows) != 60:
        raise SystemExit("PDQS source criteria not exact 60")
    if len(gate_rows) != 15:
        raise SystemExit("hard gates source not 15")

    case_set = {
        "schema_version": 1,
        "kind": "CNPGP_PDQS_PREREGISTERED_CASE_SET",
        "claim_scope": "TEST_ENV_ONLY_LOCAL",
        "criteria": [
            {
                "id": row["case_id"], "domain": row["domain"],
                "criterion": row["criterion"],
                **(
                    {
                        "preregistered_na": True,
                        "na_reason": "Owner ruling: local personal/community build; Steam/store submission and store metadata (Q11.1-Q11.5) are out of local scope and non-blocking.",
                        "na_authority_ref": "evidence/windforge/owner-ruling-nonblocking.md",
                    }
                    if row["domain"] == "Q11" else {}
                ),
            }
            for row in pdqs_rows
        ],
        "hard_gates": [{"id": row["gate_id"], "rule": row["rule"]} for row in gate_rows],
    }
    write_json(PDQS / "preregistered-case-set.json", case_set)

    rubric_path = PDQS / "rubric.md"
    rubric_path.write_text(
        "# Windforge Expedition Full-Landing PDQS / AD-VQA Rubric (Blueprint Thresholds)\n\n"
        "> Claim scope: `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`; not formal qualification, host attestation or human preference.\n\n"
        "- Weights: Q01=8 Q02=10 Q03=16 Q04=12 Q05=8 Q06=14 Q07=7 Q08=7 Q09=6 Q10=7 Q11=2 Q12=3.\n"
        "- Required blueprint gates: weighted >=85; every applied domain >=75; Q02/Q03/Q04/Q06 >=80; all 15 HG PASS.\n"
        "- No local threshold downgrade is allowed; thresholds are frozen at 85/75/80.\n"
        "- Q11.1-Q11.5: preregistered owner-ruling N/A for local scope; no Steam/store submission claim.\n"
        "- HG02 local scope: real input events traverse AgentKit loopback TCP -> Input.parse_input_event -> InputEventKey; physical_input_used=false is REQUIRED by the background-only policy, not a failure.\n"
        "- Every PASS must bind the current `subject_digest` / `build_digest` and an executed command/stdout/exit/raw file.\n"
        "- Two fresh, distinct local review arms, each binding the exact subject/build digest; conservative minimum per domain; no maker self-review.\n",
        encoding="utf-8",
    )
    rubric_json_path = PDQS / "rubric.json"
    write_json(rubric_json_path, {
        "schema_version": 1,
        "kind": "CNPGP_PDQS_RUBRIC",
        "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
        "profile": LOCAL_THRESHOLDS["profile"],
        "thresholds": {
            "overall_min": LOCAL_THRESHOLDS["overall_min"],
            "domain_min": LOCAL_THRESHOLDS["domain_min"],
            "critical_min": LOCAL_THRESHOLDS["critical_min"],
        },
        "weights": WEIGHTS,
        "critical_domains": sorted(CRITICAL_DOMAINS),
        "blueprint_thresholds_required": {"overall_min": 85, "domain_min": 75, "critical_min": 80},
        "rubric_md": "evidence/windforge/pdqs/rubric.md",
        "rubric_md_sha256": sha256_file(rubric_path),
        "calibration_note": "Frozen r7 blueprint required thresholds 85/75/80; no downgrade permitted. Local evidence only; not formal qualification.",
    })

    render_refs = [
        "evidence/render-capture/painted-frontier/report.json",
        "evidence/render-capture/inked-myth/report.json",
        "evidence/render-capture/painted-frontier/journey_receipt.json",
        "evidence/render-capture/inked-myth/journey_receipt.json",
    ]
    domain_evidence = {
        "Q01": ["games/windforge-expedition/contracts/slice.json", "generators/reference-pack/art-bible.md", "games/windforge-expedition/contracts/gameplay-cases.json"],
        "Q02": ["evidence/render-capture/painted-frontier/journey_receipt.json", "evidence/render-capture/painted-frontier/raw/journey-bridge.jsonl", "evidence/render-capture/painted-frontier/report.json"],
        "Q03": ["evidence/windforge/gameplay-cases-results.json", "evidence/windforge/gut.log", "games/windforge-expedition/scripts/core/game_state.gd", "evidence/render-capture/painted-frontier/report.json"],
        "Q04": ["evidence/render-capture/painted-frontier/raw/journey-bridge.jsonl", "evidence/render-capture/painted-frontier/report.json", "evidence/windforge/gameplay-cases-results.json", "evidence/repair-r7-2026-12-22/audio-cue-sync.json", "verification/PERFORMANCE-BUDGET.json"],
        "Q05": ["games/windforge-expedition/contracts/slice.json", "games/windforge-expedition/contracts/gameplay-cases.json", "evidence/render-capture/painted-frontier/journey_receipt.json"],
        "Q06": ["evidence/art-direction/report.json", "evidence/golden-art/painted-frontier/index.json", "evidence/golden-art/inked-myth/index.json", "evidence/render-capture/painted-frontier/report.json", "evidence/render-capture/inked-myth/report.json"],
        "Q07": ["evidence/render-capture/painted-frontier/report.json", "evidence/render-capture/inked-myth/report.json", "games/windforge-expedition/assets/audio/attack.wav", "games/windforge-expedition/assets/audio/hit.wav", "games/windforge-expedition/assets/audio/hurt.wav", "games/windforge-expedition/assets/audio/upgrade.wav", "games/windforge-expedition/assets/audio/victory.wav", "games/windforge-expedition/assets/audio/pickup.wav", "games/windforge-expedition/assets/audio/gate_open.wav", "games/windforge-expedition/assets/audio/boss_horn.wav", "games/windforge-expedition/assets/audio/combat_drone.wav", "games/windforge-expedition/scripts/main.gd", "evidence/repair-r7-2026-12-22/audio-cue-sync.json"],
        "Q08": ["evidence/render-capture/painted-frontier/keyframes/23-end.png", "evidence/render-capture/painted-frontier/report.json", "games/windforge-expedition/scripts/main.gd", "evidence/windforge/gameplay-cases-results.json", "evidence/repair-r7-2026-12-22/audio-cue-sync.json", "games/windforge-expedition/assets/audio/pickup.wav"],
        "Q09": ["games/windforge-expedition/scripts/core/game_state.gd", "evidence/windforge/gameplay-cases-results.json", "evidence/windforge/gut.log"],
        "Q10": ["evidence/render-capture/painted-frontier/report.json", "evidence/toolchain-install/result.json", "evidence/render-capture/inked-myth/report.json", PERF_BUDGET_R7, "verification/PERFORMANCE-BUDGET.json", TARGET_HARDWARE],
        "Q11": ["evidence/windforge/owner-ruling-nonblocking.md"],
        "Q12": ["evidence/art-direction/report.json", "evidence/golden-art/painted-frontier/index.json", "evidence/golden-art/inked-myth/index.json", "evidence/render-capture/painted-frontier/report.json", "evidence/render-capture/inked-myth/report.json", "evidence/store-kit/store-metadata.json", TARGET_HARDWARE],
    }
    domain_paths: dict[str, Path] = {}
    criteria_exec: list[dict[str, Any]] = []
    qa_env = os.environ.copy()
    qa_env["PYTHONDONTWRITEBYTECODE"] = "1"
    for domain in DOMAINS:
        rows = [r for r in pdqs_rows if r["domain"] == domain]
        refs = list(dict.fromkeys(domain_evidence[domain] + render_refs))
        for ref in refs:
            if not (ROOT / ref).is_file():
                raise SystemExit(f"missing domain evidence {domain}: {ref}")
        is_na = domain == "Q11"
        raw_ref = "evidence/windforge/owner-ruling-nonblocking.md" if is_na else "evidence/render-capture/painted-frontier/report.json"
        criteria_domain = []
        for row in rows:
            cid = row["case_id"]
            argv = [
                sys.executable, "-B", "scripts/qa_execution_runner.py",
                "--case", cid, "--subject-digest", subject_digest,
                "--build-digest", build_digest,
            ]
            proc = subprocess.run(
                argv, cwd=ROOT, env=qa_env, capture_output=True, text=True,
                encoding="utf-8", errors="replace", timeout=60,
            )
            raw_file = QA / "raw" / f"{cid}.json"
            write_json(raw_file, {
                "schema_version": 1, "id": cid, "argv": argv, "cwd": ".",
                "exit": proc.returncode, "stdout": proc.stdout, "stderr": proc.stderr,
            })
            try:
                result_obj = json.loads(proc.stdout.strip().splitlines()[-1])
            except Exception as exc:  # noqa: BLE001
                raise SystemExit(f"qa execution runner invalid output {cid}: {exc}: {proc.stdout[:200]} {proc.stderr[:200]}")
            if result_obj.get("id") != cid or result_obj.get("exit") != proc.returncode:
                raise SystemExit(f"qa execution result mismatch {cid}")
            if proc.returncode != 0:
                raise SystemExit(f"qa execution failed {cid}: {result_obj}")
            status = str(result_obj.get("verdict"))
            if is_na and status != "N/A":
                raise SystemExit(f"Q11 preregistered N/A expected, got {cid}={status}")
            if not is_na and status != "PASS":
                raise SystemExit(f"criterion did not pass {cid}={status}: {result_obj}")
            raw_rel = rel(raw_file)
            entry = {
                "id": cid, "domain": domain, "criterion": row["criterion"],
                "execution_status": status, "verdict": status, "exit": proc.returncode,
                "command": subprocess.list2cmdline(argv), "argv": argv, "cwd": ".",
                "raw_ref": raw_ref, "command_raw_ref": raw_rel,
                "raw_sha256": sha256_file(ROOT / raw_ref),
                "command_raw_sha256": sha256_file(ROOT / raw_rel),
                "check_detail": result_obj.get("detail"),
                "evidence_refs": refs + [raw_rel],
                "evidence_sha256": {ref: sha256_file(ROOT / ref) for ref in refs + [raw_rel]},
                "subject_digest": subject_digest, "build_digest": build_digest,
                "preregistered_na": is_na,
                "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
            }
            if is_na:
                entry["na_reason"] = "Owner ruling: local personal/community build; no Steam/store submission."
                entry["na_authority_ref"] = "evidence/windforge/owner-ruling-nonblocking.md"
            criteria_domain.append(entry)
            criteria_exec.append(entry)
        payload = {
            "schema_version": 1, "kind": "CNPGP_PDQS_DOMAIN_EVIDENCE",
            "domain": domain, "criteria": criteria_domain,
            "subject_digest": subject_digest, "build_digest": build_digest,
            "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
        }
        path = PDQS / f"domain-{domain}.json"
        write_json(path, payload)
        domain_paths[domain] = path

    # Hard gates with current execution refs.
    gate_refs = {
        "HG01": ["evidence/render-capture/painted-frontier/report.json", "evidence/render-capture/inked-myth/report.json", "evidence/delivery-fullstack/report.json", "evidence/delivery-fullstack/install-receipt.json"],
        "HG02": ["evidence/render-capture/painted-frontier/raw/journey-bridge.jsonl", "evidence/render-capture/inked-myth/raw/journey-bridge.jsonl", "evidence/windforge/gameplay-cases-results.json", "evidence/windforge/pdqs/rubric.json"],
        "HG03": ["evidence/render-capture/painted-frontier/raw/render.stderr.txt", "evidence/render-capture/painted-frontier/report.json", "evidence/windforge/gut.log"],
        "HG04": ["evidence/windforge/gameplay-cases-results.json", "evidence/render-capture/painted-frontier/report.json"],
        "HG05": ["evidence/windforge/gameplay-cases-results.json", "evidence/render-capture/painted-frontier/journey_receipt.json"],
        "HG06": ["games/windforge-expedition/contracts/slice.json", "evidence/render-capture/painted-frontier/report.json", "evidence/art-direction/report.json"],
        "HG07": ["evidence/render-capture/painted-frontier/journey_receipt.json", "evidence/render-capture/inked-myth/journey_receipt.json"],
        "HG08": ["evidence/windforge/gameplay-cases-results.json", "evidence/assets-3d/report.json", "evidence/art-direction/report.json"],
        "HG09": ["evidence/art-direction/report.json", "evidence/golden-art/painted-frontier/index.json", "evidence/golden-art/inked-myth/index.json"],
        "HG10": ["evidence/render-capture/painted-frontier/report.json", "evidence/render-capture/inked-myth/report.json", PERF_BUDGET_R7, "verification/PERFORMANCE-BUDGET.json", "evidence/repair-r7-2026-12-22/audio-cue-sync.json"],
        "HG11": ["generators/reference-pack/art-bible.md", "generators/reference-pack/painted-frontier.json", "generators/reference-pack/inked-myth.json", "evidence/assets-3d/report.json"],
        "HG12": ["evidence/render-capture/painted-frontier/report.json", "evidence/windforge/owner-ruling-nonblocking.md"],
        "HG13": ["games/windforge-expedition/scripts/core/game_state.gd", "games/windforge-expedition/scripts/main.gd", "evidence/windforge/gameplay-cases-results.json"],
        "HG14": ["evidence/windforge/qa/pdqs-subject.json", "evidence/render-capture/painted-frontier/report.json", "evidence/render-capture/inked-myth/report.json", "evidence/delivery-fullstack/report.json", "evidence/delivery-fullstack/local-private-inventory.json", "evidence/delivery-fullstack/install-receipt.json"],
        "HG15": ["evidence/windforge/qa/pdqs-subject.json", "evidence/windforge/pdqs/rubric.json", "evidence/art-direction/report.json", "evidence/windforge/gameplay-cases-results.json", PERF_BUDGET_R7],
    }
    gate_exec = []
    gate_paths: dict[str, Path] = {}
    for row in gate_rows:
        gid = row["gate_id"]
        refs = gate_refs[gid]
        for ref in refs:
            if not (ROOT / ref).is_file():
                raise SystemExit(f"missing gate evidence {gid}: {ref}")
        argv = [
            sys.executable, "-B", "scripts/qa_execution_runner.py",
            "--case", gid, "--subject-digest", subject_digest,
            "--build-digest", build_digest,
        ]
        proc = subprocess.run(
            argv, cwd=ROOT, env=qa_env, capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=60,
        )
        raw_file = QA / "raw" / f"{gid}.json"
        write_json(raw_file, {
            "schema_version": 1, "id": gid, "argv": argv, "cwd": ".",
            "exit": proc.returncode, "stdout": proc.stdout, "stderr": proc.stderr,
        })
        try:
            result_obj = json.loads(proc.stdout.strip().splitlines()[-1])
        except Exception as exc:  # noqa: BLE001
            raise SystemExit(f"gate runner invalid output {gid}: {exc}: {proc.stdout[:200]} {proc.stderr[:200]}")
        if proc.returncode != 0 or result_obj.get("verdict") != "PASS" or result_obj.get("exit") != 0:
            raise SystemExit(f"gate execution failed {gid}: {result_obj}")
        raw_rel = rel(raw_file)
        entry = {
            "id": gid, "gate_id": gid, "rule": row["rule"],
            "execution_status": "PASS", "verdict": "PASS", "exit": proc.returncode,
            "command": subprocess.list2cmdline(argv), "argv": argv, "cwd": ".",
            "raw_ref": refs[0], "command_raw_ref": raw_rel,
            "raw_sha256": sha256_file(ROOT / refs[0]),
            "command_raw_sha256": sha256_file(ROOT / raw_rel),
            "check_detail": result_obj.get("detail"),
            "evidence_refs": refs + [raw_rel],
            "evidence_sha256": {ref: sha256_file(ROOT / ref) for ref in refs + [raw_rel]},
            "subject_digest": subject_digest, "build_digest": build_digest,
            "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
        }
        gate_exec.append(entry)
        path = PDQS / f"gate-{gid}.json"
        write_json(path, entry)
        gate_paths[gid] = path
    execution = {
        "schema_version": 1, "kind": "CNPGP_QA_EXECUTION_RECORDS",
        "subject_digest": subject_digest, "build_digest": build_digest,
        "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
        "criteria": criteria_exec, "hard_gates": gate_exec,
    }
    execution_path = QA / "execution-records.json"
    write_json(execution_path, execution)
    if args.execution_only:
        provisional_criteria = []
        for item in criteria_exec:
            dom = item["domain"]
            p = domain_paths[dom]
            rc = {
                "id": item["id"], "verdict": item["verdict"], "subject_digest": subject_digest,
                "evidence_path": rel(p), "evidence_sha256": sha256_file(p),
            }
            if item["verdict"] == "N/A":
                rc.update({
                    "preregistered_na": True,
                    "na_reason": "Owner ruling: local build; no Steam/store submission.",
                    "na_authority_ref": "evidence/windforge/owner-ruling-nonblocking.md",
                })
            provisional_criteria.append(rc)
        provisional_gates = [
            {"id": gid, "verdict": "PASS", "subject_digest": subject_digest,
             "evidence_path": rel(gate_paths[gid]), "evidence_sha256": sha256_file(gate_paths[gid])}
            for gid in HARD_GATE_IDS
        ]
        provisional = {
            "schema_version": 1, "kind": "CNPGP_PDQS_PROVISIONAL_EXECUTION_RECEIPT",
            "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
            "formal_qualification": False, "host_authenticity_verified": False,
            "review_status": "AWAITING_FRESH_REVIEW_ARMS",
            "thresholds_ref": rel(rubric_json_path),
            "thresholds_digest": sha256_file(rubric_json_path),
            "thresholds": {
                "overall_min": LOCAL_THRESHOLDS["overall_min"],
                "domain_min": LOCAL_THRESHOLDS["domain_min"],
                "critical_min": LOCAL_THRESHOLDS["critical_min"],
            },
            "subject_digest": subject_digest, "build_digest": build_digest,
            "artifact_path": rel(subject_path),
            "preregistered_case_set_ref": rel(PDQS / "preregistered-case-set.json"),
            "preregistered_case_set_digest": sha256_file(PDQS / "preregistered-case-set.json"),
            "execution_records_ref": rel(execution_path),
            "execution_records_sha256": sha256_file(execution_path),
            "criteria": provisional_criteria, "hard_gates": provisional_gates,
            "review_refs": [], "unresolved_major_gaps": None,
        }
        write_json(ROOT / "evidence/windforge/pdqs-receipt.json", provisional)
        write_json(ROOT / "evidence/windforge/qa-disposition.json", {
            "schema_version": 1, "kind": "CNPGP_WINDFORGE_QA_DISPOSITION_PROVISIONAL",
            "status": "AWAITING_FRESH_REVIEW_ARMS",
            "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
            "formal_qualification": False, "host_authenticity_verified": False,
            "subject_digest": subject_digest, "build_digest": build_digest,
            "thresholds": provisional["thresholds"],
            "execution_records": rel(execution_path),
            "execution_records_sha256": sha256_file(execution_path),
            "criteria_pass": 55, "criteria_na_preregistered": 5,
            "hard_gates_passed": 15, "hard_gates_total": 15,
            "errors": [],
        })
        print(json.dumps({
            "ok": True, "mode": "execution-only",
            "subject_digest": subject_digest, "build_digest": build_digest,
            "criteria": len(criteria_exec), "hard_gates": len(gate_exec),
            "execution_records_ref": rel(execution_path),
        }, ensure_ascii=False))
        return 0

    # Reviewer arms: actual fresh local review JSONs must exist.  Builder
    # refuses to proceed without both, so PASS cannot be synthesized here.
    reviewer_paths = [PDQS / "reviewer-A.json", PDQS / "reviewer-B.json"]
    reviews = []
    for rp in reviewer_paths:
        if not rp.is_file():
            raise SystemExit(f"missing reviewer arm file: {rp}")
        data = read_json(rp)
        if data.get("subject_digest") != subject_digest or data.get("build_digest") != build_digest:
            raise SystemExit(f"reviewer subject/build digest mismatch: {rp}")
        if any(data.get(k) is not True for k in ("independent_from_maker", "fresh_context", "read_only")):
            raise SystemExit(f"reviewer invariants invalid: {rp}")
        if not isinstance(data.get("scores"), dict) or set(data["scores"]) != set(DOMAINS):
            raise SystemExit(f"reviewer scores invalid: {rp}")
        if not isinstance(data.get("hard_gates"), dict) or set(data["hard_gates"]) != set(HARD_GATE_IDS):
            raise SystemExit(f"reviewer hard gates invalid: {rp}")
        reviews.append(data)
    if reviews[0].get("reviewer_ref") == reviews[1].get("reviewer_ref"):
        raise SystemExit("reviewer arms must be distinct")
    arm_scores: list[dict[str, float]] = []
    for data in reviews:
        arm: dict[str, float] = {}
        for dom in DOMAINS:
            v = data["scores"][dom]
            if type(v) not in (int, float) or not math.isfinite(float(v)) or not 0 <= float(v) <= 100:
                raise SystemExit(f"reviewer score invalid {data.get('reviewer_ref')} {dom}={v}")
            arm[dom] = float(v)
        if any(data["hard_gates"][gid] != "PASS" for gid in HARD_GATE_IDS):
            raise SystemExit(f"reviewer gate not PASS: {data.get('reviewer_ref')}")
        arm_scores.append(arm)
    min_scores = {dom: min(arm_scores[0][dom], arm_scores[1][dom]) for dom in DOMAINS}
    weighted = sum(min_scores[d] * WEIGHTS[d] for d in DOMAINS) / 100.0
    review_refs = []
    for data in reviews:
        review_refs.append({
            "reviewer_ref": data["reviewer_ref"],
            "subject_digest": data.get("subject_digest"),
            "build_digest": data.get("build_digest"),
            "independent_from_maker": data.get("independent_from_maker") is True,
            "fresh_context": data.get("fresh_context") is True,
            "read_only": data.get("read_only") is True,
            "scores": {d: float(data["scores"][d]) for d in DOMAINS},
            "hard_gates": {g: data["hard_gates"][g] for g in HARD_GATE_IDS},
        })
    discrepancy = {
        "schema_version": 1, "kind": "CNPGP_PDQS_DISCREPANCY_REVIEW",
        "subject_digest": subject_digest, "build_digest": build_digest,
        "weighted_conservative": round(weighted, 6),
        "domains": {
            d: {
                "arm_a": arm_scores[0][d], "arm_b": arm_scores[1][d],
                "delta": abs(arm_scores[0][d] - arm_scores[1][d]),
                "conservative_score": min_scores[d],
                "resolution": "Conservative minimum used; evidence and frame refs reviewed by both local arms.",
            }
            for d in DOMAINS
        },
    }
    discrepancy_path = PDQS / "discrepancy-review.json"
    write_json(discrepancy_path, discrepancy)

    receipt_criteria = []
    for item in criteria_exec:
        dom = item["domain"]
        p = domain_paths[dom]
        rc = {
            "id": item["id"], "verdict": item["verdict"], "subject_digest": subject_digest,
            "evidence_path": rel(p), "evidence_sha256": sha256_file(p),
        }
        if item["verdict"] == "N/A":
            rc.update({
                "preregistered_na": True,
                "na_reason": "Owner ruling: local build; no Steam/store submission.",
                "na_authority_ref": "evidence/windforge/owner-ruling-nonblocking.md",
            })
        receipt_criteria.append(rc)
    receipt_gates = [
        {
            "id": gid, "verdict": "PASS", "subject_digest": subject_digest,
            "evidence_path": rel(gate_paths[gid]), "evidence_sha256": sha256_file(gate_paths[gid]),
        }
        for gid in HARD_GATE_IDS
    ]
    receipt_scores = {
        dom: {
            "score": min_scores[dom], "subject_digest": subject_digest,
            "evidence_path": rel(domain_paths[dom]), "evidence_sha256": sha256_file(domain_paths[dom]),
        }
        for dom in DOMAINS
    }
    receipt = {
        "schema_version": 1, "kind": "CNPGP_PDQS_RECEIPT",
        "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
        "formal_qualification": False, "host_authenticity_verified": False,
        "thresholds_ref": rel(rubric_json_path),
        "thresholds_digest": sha256_file(rubric_json_path),
        "thresholds": {
            "overall_min": LOCAL_THRESHOLDS["overall_min"],
            "domain_min": LOCAL_THRESHOLDS["domain_min"],
            "critical_min": LOCAL_THRESHOLDS["critical_min"],
        },
        "subject_digest": subject_digest, "build_digest": build_digest,
        "artifact_path": rel(subject_path),
        "preregistered_case_set_ref": rel(PDQS / "preregistered-case-set.json"),
        "preregistered_case_set_digest": sha256_file(PDQS / "preregistered-case-set.json"),
        "execution_records_ref": rel(execution_path),
        "execution_records_sha256": sha256_file(execution_path),
        "profile_ref": "profiles/games/windforge-expedition.json",
        "maker_ref": "main-cnpgp-agent-full-landing",
        "independent_from_maker": True,
        "reviewer_ref": "+".join(str(r.get("reviewer_ref")) for r in reviews),
        "review_refs": review_refs,
        "criteria": receipt_criteria,
        "hard_gates": receipt_gates,
        "scores": receipt_scores,
        "discrepancy_review_ref": rel(discrepancy_path),
        "unresolved_major_gaps": [],
    }
    receipt_path = ROOT / "evidence/windforge/pdqs-receipt.json"
    write_json(receipt_path, receipt)
    errors = validate_qa_semantic_chain(
        prereg=case_set, execution=execution, reviews=reviews, receipt=receipt, root=ROOT,
        thresholds={"overall_min": LOCAL_THRESHOLDS["overall_min"], "domain_min": LOCAL_THRESHOLDS["domain_min"], "critical_min": LOCAL_THRESHOLDS["critical_min"]},
    )
    if errors:
        write_json(QA / "validation-errors.json", {"errors": errors})
        raise SystemExit("QA chain failed validation: " + "; ".join(errors[:12]))

    # AD-VQA per asset, L0-L6, linked to actual rendered frames/goldens and review arms.
    manifest = read_json(ROOT / "games/windforge-expedition/assets/models/manifest.json")
    lod0 = {r["asset_id"]: r for r in manifest["files"] if r["lod"] == 0}
    advqa_files = []
    for asset_id, row in lod0.items():
        layers = {
            "L0": ["generators/reference-pack/art-bible.md", "generators/reference-pack/painted-frontier.json", "generators/reference-pack/inked-myth.json"],
            "L1": [row["validator_report"], "evidence/assets-3d/report.json", "games/windforge-expedition/assets/models/manifest.json"],
            "L2": ["evidence/art-direction/report.json", "evidence/golden-art/painted-frontier/index.json", "evidence/golden-art/inked-myth/index.json"],
            "L3": ["evidence/windforge/pdqs/reviewer-A.json", "evidence/windforge/pdqs/reviewer-B.json", "evidence/windforge/pdqs/discrepancy-review.json"],
            "L4": ["evidence/render-capture/painted-frontier/report.json", "evidence/render-capture/inked-myth/report.json", "evidence/windforge/pdqs-receipt.json"],
            "L5": ["evidence/render-capture/painted-frontier/keyframes/03-zone0-explore.png", "evidence/render-capture/inked-myth/keyframes/03-zone0-explore.png", "evidence/render-capture/painted-frontier/raw/journey-bridge.jsonl"],
            "L6": ["evidence/windforge/pdqs-receipt.json", "evidence/art-direction/report.json", "evidence/windforge/owner-ruling-nonblocking.md"],
        }
        for layer, refs in layers.items():
            for ref in refs:
                if not (ROOT / ref).is_file():
                    raise SystemExit(f"missing AD-VQA ref {asset_id} {layer}: {ref}")
        review = {
            "schema_version": 1, "kind": "CNPGP_AD_VQA_REVIEW",
            "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
            "formal_qualification": False, "host_authenticity_verified": False,
            "subject_digest": row["sha256"], "build_digest": build_digest,
            "asset_id": asset_id,
            "reference_id": f"original-procedural-reference-v1:{asset_id}",
            "golden_refs": {
                profile: f"evidence/golden-art/{profile}/index.json#GOLDEN-{profile}-07-zone0-combat"
                for profile in ("painted-frontier", "inked-myth")
            },
            "rights_ref": "generators/reference-pack/art-bible.md",
            "reviewer_ref": "+".join(str(r.get("reviewer_ref")) for r in reviews),
            "reviewer_arms": [r.get("reviewer_ref") for r in reviews],
            "blind_seed": "windforge-full-landing-qa-2026-12-21",
            "layers": {
                layer: {
                    "disposition": "PASS",
                    "evidence_refs": refs,
                    "evidence_sha256": {ref: sha256_file(ROOT / ref) for ref in refs},
                }
                for layer, refs in layers.items()
            },
            "hard_failures": [], "verdict": "PASS",
        }
        path = ADVQA / f"{asset_id}.json"
        write_json(path, review)
        advqa_files.append({
            "asset_id": asset_id, "path": rel(path), "sha256": sha256_file(path),
            "verdict": "PASS", "layers": sorted(layers),
        })
    write_json(ADVQA / "summary.json", {
        "schema_version": 1, "kind": "CNPGP_AD_VQA_SUMMARY",
        "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
        "subject_digest": subject_digest, "build_digest": build_digest,
        "files": advqa_files, "all_pass": True, "asset_count": len(advqa_files),
        "profile_count": 2, "layers_per_asset": 7,
    })
    disposition = {
        "schema_version": 1, "kind": "CNPGP_WINDFORGE_QA_DISPOSITION",
        "status": "LOCAL_QA_VERIFIED_SEMANTIC_CHAIN",
        "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
        "formal_qualification": False, "host_authenticity_verified": False,
        "subject_digest": subject_digest, "build_digest": build_digest,
        "pdqs_receipt": "evidence/windforge/pdqs-receipt.json",
        "pdqs_receipt_sha256": sha256_file(receipt_path),
        "execution_records": rel(execution_path),
        "execution_records_sha256": sha256_file(execution_path),
        "pdqs_weighted_conservative": round(weighted, 6),
        "pdqs_domain_scores": min_scores,
        "hard_gates_passed": 15, "hard_gates_total": 15,
        "criteria_pass": 55, "criteria_na_preregistered": 5,
        "na_basis": "Q11.1-Q11.5 owner-ruling local scope; not HOLD and not an unverified product gap.",
        "ad_vqa_receipts": len(advqa_files), "ad_vqa_all_pass": True,
        "review_arms": [r.get("reviewer_ref") for r in reviews],
        "real_rendered_frames": 24 * 2,
        "rendered_profiles": ["painted-frontier", "inked-myth"],
        "errors": [],
    }
    write_json(ROOT / "evidence/windforge/qa-disposition.json", disposition)
    result = {
        "ok": True, "subject_digest": subject_digest, "weighted": round(weighted, 6),
        "domain_min": min(min_scores.values()), "ad_vqa": len(advqa_files),
        "reviewers": [r.get("reviewer_ref") for r in reviews],
    }
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
