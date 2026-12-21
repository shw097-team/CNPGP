#!/usr/bin/env python3
"""Run the protected third-game Frost Lantern holdout against CNPGP evidence."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "games" / "frost-lantern"))

from cnpgp.evidence import build_manifest, verify_manifest  # noqa: E402
from state import FrostLantern  # noqa: E402


def snapshot_digest(snapshot: dict) -> str:
    raw = json.dumps(snapshot, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def main() -> int:
    holdout_dir = ROOT / "verification" / "holdout" / "frost-lantern"
    evidence_dir = ROOT / "evidence" / "holdout"
    evidence_dir.mkdir(parents=True, exist_ok=True)
    cases = json.loads((holdout_dir / "cases.json").read_text(encoding="utf-8"))
    results = []
    errors = []
    for case in cases["cases"]:
        game = FrostLantern.new(case["seed"])
        for action in case["actions"]:
            game.step(action)
        snap = game.snapshot()
        checks = {
            "status": snap["status"] == case["expected_status"],
            "steps_left": snap["steps_left"] == case["expected_steps_left"],
            "has_lantern": snap["has_lantern"] == case["expected_has_lantern"],
            "player": snap["player"] == case["expected_player"],
        }
        if "expected_snapshot_sha256" in case:
            checks["snapshot_digest"] = snapshot_digest(snap) == case["expected_snapshot_sha256"]
        if not all(checks.values()):
            errors.append({"case": case["id"], "checks": checks, "snapshot": snap})
        results.append({"id": case["id"], "checks": checks, "snapshot_sha256": snapshot_digest(snap), "status": snap["status"]})
    manifest_path = evidence_dir / "frost-lantern-manifest.json"
    manifest = build_manifest(holdout_dir, manifest_path)
    verified = verify_manifest(manifest_path, holdout_dir)
    result = {
        "schema_version": 1,
        "kind": "CNPGP_THIRD_GAME_HOLDOUT_RESULT",
        "status": "FROST_LANTERN_HOLDOUT_PASS_LOCAL" if not errors and verified.get("ok") else "FAIL_CLOSED",
        "ok": not errors and verified.get("ok") is True,
        "claim_scope": "TEST_ENV_ONLY_LOCAL_PROTECTED_PATH",
        "third_game": "frost-lantern",
        "protected_path": "verification/holdout/frost-lantern",
        "cases_total": len(cases["cases"]),
        "cases_passed": sum(1 for r in results if all(r["checks"].values())),
        "results": results,
        "evidence_manifest": "evidence/holdout/frost-lantern-manifest.json",
        "evidence_manifest_digest": manifest.get("manifest_digest"),
        "manifest_verify": verified,
        "errors": errors,
    }
    out = evidence_dir / "frost-lantern-result.json"
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"ok": result["ok"], "status": result["status"], "cases_passed": result["cases_passed"], "manifest_digest": result["evidence_manifest_digest"]}))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
