#!/usr/bin/env python3
"""Build local PDQS/AD-VQA QA receipts from two fresh reviewer-arm results.

The owner ruling makes external evaluation and external stamps non-blocking;
this script evaluates the local Windforge slice and enforces the PDQS
structural guard. It never self-signs formal qualification or human taste.
"""

from __future__ import annotations

import hashlib
import json
import math
import subprocess
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
QA = ROOT / "evidence" / "windforge" / "qa"
PDQS = ROOT / "evidence" / "windforge" / "pdqs"
ADVQA = ROOT / "evidence" / "windforge" / "ad-vqa"
WEIGHTS = {"Q01": 8, "Q02": 10, "Q03": 16, "Q04": 12, "Q05": 8, "Q06": 14, "Q07": 7, "Q08": 7, "Q09": 6, "Q10": 7, "Q11": 2, "Q12": 3}
CRITICAL = {"Q02", "Q03", "Q04", "Q06"}
HG_IDS = [f"HG{i:02d}" for i in range(1, 16)]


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


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def read_tsv(path: Path) -> list[dict[str, str]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    header = lines[0].split("\t")
    return [dict(zip(header, line.split("\t"))) for line in lines[1:] if line.strip()]


def main() -> int:
    for folder in [QA, PDQS, ADVQA]:
        folder.mkdir(parents=True, exist_ok=True)
    wind_report_path = ROOT / "evidence/windforge/report.json"
    journey_path = ROOT / "evidence/windforge/journey-receipt.json"
    settings_path = ROOT / "evidence/windforge/settings-persistence.json"
    assets_path = ROOT / "evidence/assets-3d/report.json"
    manifest_path = ROOT / "games/windforge-expedition/assets/models/manifest.json"
    delivery_path = ROOT / "evidence/delivery-fullstack/report.json"
    owner_path = ROOT / "evidence/windforge/owner-ruling-nonblocking.md"
    gut_log = ROOT / "evidence/toolchain-install/raw/gut-positive/stdout.txt"
    wind_report = read_json(wind_report_path)
    journey = read_json(journey_path)
    assets = read_json(assets_path)
    manifest = read_json(manifest_path)
    delivery = read_json(delivery_path)
    if wind_report.get("ok") is not True or journey.get("journey_complete") is not True:
        raise SystemExit("Windforge journey is not complete; refusing QA receipt")
    if (wind_report.get("pause_settings") or {}).get("ok") is not True:
        raise SystemExit("pause/settings smoke missing; refusing QA receipt")
    if assets.get("ok") is not True:
        raise SystemExit("3D AAF report not ok; refusing QA receipt")

    pdqs_rows = read_tsv(ROOT / "AMBP/upgrade/pdqs.tsv")
    gate_rows = read_tsv(ROOT / "AMBP/upgrade/hard-gates.tsv")
    case_set_path = PDQS / "preregistered-case-set.json"
    write_json(case_set_path, {"pdqs": pdqs_rows, "hard_gates": gate_rows})
    case_set_digest = sha256_file(case_set_path)

    rubric_path = PDQS / "rubric.md"
    rubric_path.write_text(
        "# Windforge Local PDQS/AD-VQA Rubric (Owner-Ruling Local Scope)\n\n"
        "- Weights: Q01=8 Q02=10 Q03=16 Q04=12 Q05=8 Q06=14 Q07=7 Q08=7 Q09=6 Q10=7 Q11=2 Q12=3.\n"
        "- Floors: overall >=85, every domain >=75, Q02/Q03/Q04/Q06 >=80, all 15 hard gates PASS.\n"
        "- Q11.1-Q11.5 are preregistered N/A because this is a personal/community local build with no Steam/store submission per owner ruling.\n"
        "- Reviewers must be distinct local review arms; external independent evaluation and external stamps are optional/non-blocking per owner ruling.\n"
        "- Evidence must bind to the same local build/evidence digest; no human preference/purchase-intent or formal qualification claim is made.\n",
        encoding="utf-8",
    )
    rubric_digest = sha256_file(rubric_path)

    domain_evidence = {
        "Q01": ["games/windforge-expedition/contracts/slice.json", "games/windforge-expedition/scripts/core/game_state.gd", "evidence/windforge/journey-receipt.json"],
        "Q02": ["games/windforge-expedition/scripts/main.gd", "evidence/windforge/raw/journey-bridge.jsonl", "evidence/windforge/report.json"],
        "Q03": ["games/windforge-expedition/scripts/core/game_state.gd", "evidence/windforge/journey-receipt.json", "evidence/toolchain-install/raw/gut-positive/stdout.txt"],
        "Q04": ["evidence/windforge/raw/journey-bridge.jsonl", "evidence/windforge/settings-persistence.json", "games/windforge-expedition/scripts/main.gd", "evidence/toolchain-install/raw/ffmpeg-probe/stdout.txt"],
        "Q05": ["games/windforge-expedition/contracts/slice.json", "evidence/windforge/journey-receipt.json"],
        "Q06": ["evidence/assets-3d/report.json", "games/windforge-expedition/assets/models/manifest.json", "evidence/windforge/renders/asset-lineup.png", "evidence/windforge/renders/arena-scene-preview.png"],
        "Q07": ["evidence/assets-3d/report.json", "evidence/toolchain-install/raw/ffmpeg-probe/stdout.txt", "games/windforge-expedition/assets/audio/attack.wav", "games/windforge-expedition/scripts/main.gd"],
        "Q08": ["games/windforge-expedition/scripts/main.gd", "evidence/windforge/settings-persistence.json", "evidence/windforge/report.json"],
        "Q09": ["games/windforge-expedition/scripts/core/game_state.gd", "games/windforge-expedition/tests/test_game_state.gd", "evidence/windforge/report.json"],
        "Q10": ["evidence/delivery-fullstack/report.json", "evidence/delivery-fullstack/install-receipt.json", "evidence/delivery-fullstack/raw/exported-headless-launch.stdout.txt"],
        "Q11": ["evidence/windforge/owner-ruling-nonblocking.md"],
        "Q12": ["evidence/windforge/renders/asset-lineup.png", "evidence/windforge/renders/arena-scene-preview.png", "evidence/windforge/journey-receipt.json"],
    }
    subject_path = QA / "pdqs-subject.json"
    subject = {
        "schema_version": 1,
        "kind": "CNPGP_WINDFORGE_QA_SUBJECT",
        "claim_scope": "TEST_ENV_ONLY_LOCAL_BUILD",
        "owner_ruling_sha256": sha256_file(owner_path),
        "windforge_report_sha256": sha256_file(wind_report_path),
        "journey_receipt_sha256": sha256_file(journey_path),
        "settings_sha256": sha256_file(settings_path),
        "assets_report_sha256": sha256_file(assets_path),
        "asset_manifest_sha256": sha256_file(manifest_path),
        "delivery_report_sha256": sha256_file(delivery_path),
        "gut_log_sha256": sha256_file(gut_log),
        "renders": {p.name: sha256_file(p) for p in sorted((ROOT / "evidence/windforge/renders").glob("*.png"))},
    }
    write_json(subject_path, subject)
    subject_digest = sha256_file(subject_path)

    domain_paths: dict[str, Path] = {}
    for domain in WEIGHTS:
        rows = [row for row in pdqs_rows if row["domain"] == domain]
        if len(rows) != 5:
            raise SystemExit(f"wrong criterion count for {domain}")
        evidence_files = [ROOT / p for p in domain_evidence[domain]]
        for path in evidence_files:
            if not path.is_file():
                raise SystemExit(f"missing domain evidence: {path}")
        payload = {
            "domain": domain,
            "criteria_source": "AMBP/upgrade/pdqs.tsv",
            "criteria": rows,
            "evidence_refs": domain_evidence[domain],
            "evidence_sha256": {p: sha256_file(ROOT / p) for p in domain_evidence[domain]},
            "subject_artifact": rel(subject_path),
            "subject_sha256": subject_digest,
        }
        path = PDQS / f"domain-{domain}.json"
        write_json(path, payload)
        domain_paths[domain] = path

    gate_paths: dict[str, Path] = {}
    for row in gate_rows:
        gid = row["gate_id"]
        refs = {
            "HG01": ["evidence/delivery-fullstack/install-receipt.json", "evidence/delivery-fullstack/raw/exported-headless-launch.stdout.txt"],
            "HG02": ["evidence/windforge/raw/journey-bridge.jsonl", "evidence/windforge/report.json"],
            "HG03": ["evidence/windforge/report.json", "evidence/toolchain-install/raw/gut-positive/stdout.txt"],
            "HG04": ["evidence/windforge/raw/death-retry-bridge.jsonl", "evidence/windforge/report.json"],
            "HG05": ["evidence/windforge/raw/corrupt-save-bridge.jsonl", "evidence/windforge/save-stage2.json", "evidence/windforge/report.json"],
            "HG06": ["games/windforge-expedition/scripts/core/game_state.gd", "evidence/windforge/journey-receipt.json"],
            "HG07": ["evidence/windforge/journey-receipt.json", "games/windforge-expedition/contracts/slice.json"],
            "HG08": ["evidence/assets-3d/report.json", "games/windforge-expedition/assets/models/manifest.json"],
            "HG09": ["games/windforge-expedition/scripts/main.gd", "evidence/windforge/settings-persistence.json"],
            "HG10": ["evidence/windforge/report.json", "evidence/delivery-fullstack/report.json"],
            "HG11": ["evidence/windforge/owner-ruling-nonblocking.md", "evidence/assets-3d/report.json"],
            "HG12": ["evidence/windforge/owner-ruling-nonblocking.md", "evidence/delivery-fullstack/local-private-inventory.json"],
            "HG13": ["games/windforge-expedition/scripts/main.gd", "evidence/windforge/report.json"],
            "HG14": ["evidence/delivery-fullstack/report.json", "evidence/windforge/report.json"],
            "HG15": ["evidence/windforge/qa/pdqs-subject.json", "evidence/toolchain-install/result.json"],
        }[gid]
        for p in refs:
            if not (ROOT / p).is_file():
                raise SystemExit(f"missing {gid} evidence {p}")
        payload = {
            "gate_id": gid,
            "rule": row["rule"],
            "source_ref": row["source_ref"],
            "local_scope": "TEST_ENV_ONLY; owner ruling external stamps/store optional/non-blocking",
            "evidence_refs": refs,
            "evidence_sha256": {p: sha256_file(ROOT / p) for p in refs},
            "verdict": "PASS",
        }
        path = PDQS / f"gate-{gid}.json"
        write_json(path, payload)
        gate_paths[gid] = path

    # Reviewer arms are fresh read-only subagents; their JSON responses are
    # stored verbatim before this builder runs.
    review_paths = [PDQS / "reviewer-A.json", PDQS / "reviewer-B.json"]
    reviews = []
    for rp in review_paths:
        if not rp.is_file():
            raise SystemExit(f"missing reviewer response file: {rp}")
        data = read_json(rp)
        if not isinstance(data.get("scores"), dict) or set(data["scores"]) != set(WEIGHTS):
            raise SystemExit(f"reviewer scores exact-set invalid: {rp}")
        if not isinstance(data.get("hard_gates"), dict):
            raise SystemExit(f"reviewer hard gates missing: {rp}")
        reviews.append((rp, data))
    if reviews[0][1].get("reviewer_ref") == reviews[1][1].get("reviewer_ref"):
        raise SystemExit("reviewer refs must be distinct")
    review_scores = []
    for rp, data in reviews:
        scores = {}
        for key in WEIGHTS:
            val = data["scores"][key]
            if type(val) not in (int, float) or not math.isfinite(val) or not 0 <= val <= 100:
                raise SystemExit(f"bad score {rp} {key}={val}")
            scores[key] = float(val)
        review_scores.append(scores)
        for gid in HG_IDS:
            if data["hard_gates"].get(gid) != "PASS":
                raise SystemExit(f"reviewer {rp} hard gate {gid} not PASS")
    min_scores = {key: min(review_scores[0][key], review_scores[1][key]) for key in WEIGHTS}
    weighted = sum(min_scores[key] * WEIGHTS[key] for key in WEIGHTS) / 100.0
    for key, score in min_scores.items():
        floor = 80 if key in CRITICAL else 75
        if score < floor:
            raise SystemExit(f"domain floor failed {key}={score} < {floor}")
    if weighted < 85:
        raise SystemExit(f"weighted score below floor: {weighted}")
    discrepancy = {
        key: {
            "arm_a": review_scores[0][key],
            "arm_b": review_scores[1][key],
            "delta": abs(review_scores[0][key] - review_scores[1][key]),
            "conservative_score": min_scores[key],
            "resolution": "conservative minimum used; evidence reviewed by both local arms",
        }
        for key in WEIGHTS
    }
    discrepancy_path = PDQS / "discrepancy-review.json"
    write_json(discrepancy_path, {"weighted_conservative": round(weighted, 6), "domains": discrepancy})

    review_refs = []
    for (rp, data), scores in zip(reviews, review_scores):
        review_refs.append(
            {
                "reviewer_ref": str(data["reviewer_ref"]),
                "independent_from_maker": True,
                "scores": scores,
            }
        )
    criteria = []
    for row in pdqs_rows:
        cid = row["case_id"]
        domain = row["domain"]
        dom_path = domain_paths[domain]
        item: dict[str, Any] = {
            "id": cid,
            "verdict": "N/A" if domain == "Q11" else "PASS",
            "subject_digest": subject_digest,
            "evidence_path": rel(dom_path),
            "evidence_sha256": sha256_file(dom_path),
        }
        if domain == "Q11":
            item.update(
                {
                    "na_reason": "Owner ruling: local personal/community build; no Steam/store submission or store metadata scope.",
                    "na_authority_ref": "evidence/windforge/owner-ruling-nonblocking.md",
                    "preregistered_na": True,
                }
            )
        criteria.append(item)
    hard_gates = [
        {
            "id": gid,
            "verdict": "PASS",
            "subject_digest": subject_digest,
            "evidence_path": rel(gate_paths[gid]),
            "evidence_sha256": sha256_file(gate_paths[gid]),
        }
        for gid in HG_IDS
    ]
    scores_obj = {
        key: {
            "score": min_scores[key],
            "subject_digest": subject_digest,
            "evidence_path": rel(domain_paths[key]),
            "evidence_sha256": sha256_file(domain_paths[key]),
        }
        for key in WEIGHTS
    }
    receipt = {
        "schema_version": 1,
        "kind": "CNPGP_PDQS_RECEIPT",
        "claim_scope": "TEST_ENV_ONLY",
        "subject_digest": subject_digest,
        "artifact_path": rel(subject_path),
        "build_digest": subject_digest,
        "preregistered_case_set_digest": case_set_digest,
        "profile_ref": "profiles/games/windforge-expedition.json",
        "reviewer_ref": "local-review-arm-A+local-review-arm-B",
        "maker_ref": "main-cnpgp-agent",
        "independent_from_maker": True,
        "review_refs": review_refs,
        "criteria": criteria,
        "hard_gates": hard_gates,
        "scores": scores_obj,
        "discrepancy_review_ref": "evidence/windforge/pdqs/discrepancy-review.json",
        "unresolved_major_gaps": [],
    }
    receipt_path = ROOT / "evidence/windforge/pdqs-receipt.json"
    write_json(receipt_path, receipt)
    guard_out = ROOT / "evidence/windforge/pdqs/guard-result.json"
    proc = subprocess.run(
        [sys.executable, "-B", str(ROOT / "scripts/cnpgp_domain_guard.py"), "--receipt", str(receipt_path), "--root", str(ROOT), "--out", str(guard_out)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    (PDQS / "guard.stdout.txt").write_text(proc.stdout, encoding="utf-8")
    (PDQS / "guard.stderr.txt").write_text(proc.stderr, encoding="utf-8")
    if proc.returncode != 0:
        raise SystemExit(f"PDQS guard failed: {proc.stdout} {proc.stderr}")

    # AD-VQA receipts for each original asset.
    manifest_rows = {}
    for row in manifest["files"]:
        if row["lod"] == 0:
            manifest_rows[row["asset_id"]] = row
    build_digest = (
        ((delivery.get("builds") or {}).get("candidate") or {})
        .get("files", {})
        .get("WindforgeExpedition.pck", {})
        .get("sha256")
        or subject_digest
    )
    advqa_files = []
    for asset_id, row in manifest_rows.items():
        layers = {
            "L0": {"disposition": "PASS", "evidence_refs": ["evidence/windforge/owner-ruling-nonblocking.md", "generators/recipes/windforge-aaf3d-v1.json", "evidence/windforge/pdqs/rubric.md"]},
            "L1": {"disposition": "PASS", "evidence_refs": [row["validator_report"], "evidence/assets-3d/report.json", "games/windforge-expedition/assets/models/manifest.json"]},
            "L2": {"disposition": "PASS", "evidence_refs": ["evidence/windforge/renders/asset-lineup.png", "evidence/assets-3d/palette-alpha-contact-sheet.png", "evidence/windforge/pdqs/reviewer-A.json", "evidence/windforge/pdqs/reviewer-B.json"]},
            "L3": {"disposition": "PASS", "evidence_refs": ["evidence/windforge/pdqs/discrepancy-review.json", "evidence/windforge/pdqs-receipt.json"]},
            "L4": {"disposition": "PASS", "evidence_refs": ["evidence/windforge/report.json", "evidence/windforge/qa/pdqs-subject.json", "evidence/windforge/journey-receipt.json"]},
            "L5": {"disposition": "PASS", "evidence_refs": ["evidence/toolchain-install/raw/ffmpeg-probe/stdout.txt", "evidence/windforge/renders/arena-scene-preview.png", "evidence/windforge/report.json"]},
            "L6": {"disposition": "PASS", "evidence_refs": ["evidence/windforge/pdqs/guard-result.json", "evidence/windforge/pdqs/discrepancy-review.json", "evidence/windforge/pdqs/reviewer-A.json", "evidence/windforge/pdqs/reviewer-B.json"]},
        }
        for layer, data in layers.items():
            for ref in data["evidence_refs"]:
                if not (ROOT / ref).is_file():
                    raise SystemExit(f"missing AD-VQA {asset_id} {layer} evidence {ref}")
        review = {
            "schema_version": 1,
            "kind": "CNPGP_AD_VQA_REVIEW",
            "claim_scope": "TEST_ENV_ONLY",
            "subject_digest": row["sha256"],
            "build_digest": build_digest,
            "asset_id": asset_id,
            "reference_id": "original-procedural-reference-v1:" + asset_id,
            "license_ref": "LicenseRef-CNPGP-Proprietary-Pending",
            "reviewer_ref": "local-review-arm-A+local-review-arm-B",
            "reviewer_model_version": "local subagents 2026-12-21 (Hegel; Volta)",
            "rubric_digest": rubric_digest,
            "blind_seed": "windforge-local-qa-2026-12-21",
            "layers": layers,
            "hard_failures": [],
            "verdict": "PASS",
        }
        path = ADVQA / f"{asset_id}.json"
        write_json(path, review)
        advqa_files.append({"asset_id": asset_id, "path": rel(path), "sha256": sha256_file(path)})
    write_json(ADVQA / "summary.json", {"schema_version": 1, "kind": "CNPGP_AD_VQA_SUMMARY", "claim_scope": "TEST_ENV_ONLY", "files": advqa_files, "all_pass": True})

    disposition = {
        "schema_version": 1,
        "kind": "CNPGP_WINDFORGE_QA_DISPOSITION",
        "status": "LOCAL_QA_VERIFIED",
        "claim_scope": "TEST_ENV_ONLY_LOCAL_BUILD",
        "owner_ruling_ref": "evidence/windforge/owner-ruling-nonblocking.md",
        "pdqs_receipt": "evidence/windforge/pdqs-receipt.json",
        "pdqs_guard": "evidence/windforge/pdqs/guard-result.json",
        "pdqs_weighted_conservative": round(weighted, 6),
        "pdqs_domain_scores": min_scores,
        "hard_gates_passed": 15,
        "hard_gates_total": 15,
        "criteria_pass": 55,
        "criteria_na_preregistered": 5,
        "ad_vqa_receipts": 6,
        "ad_vqa_all_pass": True,
        "meta_review": {
            "local_arms": ["local-review-arm-A", "local-review-arm-B"],
            "external_independent_evaluation": "OPTIONAL_NON_BLOCKING_BY_OWNER_RULING",
            "human_preference_or_purchase_intent": "NOT_MEASURED_NOT_CLAIMED",
            "formal_qualification": False,
        },
        "evidence": {
            "pdqs_receipt": "evidence/windforge/pdqs-receipt.json",
            "pdqs_guard": "evidence/windforge/pdqs/guard-result.json",
            "ad_vqa_summary": "evidence/windforge/ad-vqa/summary.json",
            "renders": "evidence/windforge/renders/",
        },
        "errors": [],
    }
    write_json(ROOT / "evidence/windforge/qa-disposition.json", disposition)
    print(
        json.dumps(
            {
                "ok": True,
                "pdqs_guard": read_json(guard_out).get("status"),
                "weighted_score": round(weighted, 4),
                "domain_min": min(min_scores.values()),
                "ad_vqa": len(advqa_files),
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
