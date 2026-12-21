"""Bounded LOOP B domain contracts: RCA, candidates, admission, atomic switch, resume, rollback."""

from __future__ import annotations

import json
import math
import os
import re
import shutil
import tempfile
import uuid
from pathlib import Path
from typing import Any

from .canon import (
    CnpgpError,
    atomic_write_bytes,
    atomic_write_json,
    canonical_bytes,
    load_json,
    now_utc,
    object_digest,
    parse_time,
    require_hex40,
    require_hex64,
    require_keys,
    resolve_within,
    safe_relpath,
    sha256_bytes,
    sha256_file,
)
from .checkpoint import restore_checkpoint, verify_checkpoint

PROTECTED_PREFIXES = (
    "verification/holdout",
    "verification/oracles",
    "verification/required-checks.json",
    "verification/AMBP-R4-ACCEPTANCE.md",
    "verification/AMBP-R5-ACCEPTANCE.md",
    ".github/workflows",
    "profiles/gates",
    "profiles/production/godot-hybrid-3d.json",
    "AMBP/acceptance",
    "AMBP/bundle",
    "AMBP/machine",
    "AMBP/sources.json",
    "AMBP/OIRP-ATOMS.jsonl",
    "AMBP/OIRP-COVERAGE.json",
    "AMBP/OWNER-AUTHORIZATION-2026-12-21-AMBP-R5.md",
    "AMBP/current",
    "AMBP/r5",
    "AMBP/archive",
    "contracts/cac",
    "contracts/domain",
    "scripts/cnpgp_domain_guard.py",
    "scripts/ambp_r5_guard.py",
    "scripts/build_ambp_r5.py",
    "scripts/verify_ambp_upgrade.py",
    "scripts/secret_scan.py",
    "stack/toolchain.lock.json",
    "evidence/ambp-upgrade-r5",
)
RESUME_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")


class SimulatedCrash(RuntimeError):
    """Test-only crash inserted at a durable boundary."""

    def __init__(self, boundary: str):
        super().__init__(f"SIMULATED_CRASH:{boundary}")
        self.boundary = boundary


def _append_event(root: Path, event: dict[str, Any]) -> None:
    events = root / "events.jsonl"
    events.parent.mkdir(parents=True, exist_ok=True)
    line = canonical_bytes(event) + b"\n"
    with events.open("ab") as fh:
        fh.write(line)
        fh.flush()
        os.fsync(fh.fileno())


def _event(root: Path, kind: str, **data: Any) -> None:
    _append_event(root, {"schema_version": 1, "kind": kind, "at": now_utc(), **data})


def _nonempty_str(value: Any, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise CnpgpError("FIELD_INVALID", f"{label} must be non-empty text")
    return value


def _ref_list(value: Any, label: str, *, allow_empty: bool = False) -> list[str]:
    if not isinstance(value, list):
        raise CnpgpError("FIELD_INVALID", f"{label} must be a list")
    if not allow_empty and not value:
        raise CnpgpError("FIELD_INVALID", f"{label} must be non-empty")
    out = []
    for item in value:
        out.append(safe_relpath(_nonempty_str(item, f"{label} item")))
    if len(set(out)) != len(out):
        raise CnpgpError("FIELD_DUPLICATE", f"{label} has duplicates")
    return out


# ---------------------------------------------------------------------------
# Whole-bundle immutability and active pointer
# ---------------------------------------------------------------------------


def _bundle_root(root: Path) -> Path:
    return root / "bundles"


def stage_bundle(root: str | Path, bundle_id: str, files: dict[str, str | bytes]) -> dict[str, Any]:
    """Create an immutable whole bundle; all files are verified before publication."""
    root_path = Path(root)
    _nonempty_str(bundle_id, "bundle_id")
    if not isinstance(files, dict) or not files:
        raise CnpgpError("BUNDLE_EMPTY", "bundle files must be non-empty mapping")
    normalized: list[tuple[str, bytes]] = []
    for rel, content in files.items():
        safe = safe_relpath(rel)
        if safe == "bundle.json":
            raise CnpgpError("BUNDLE_FILE_RESERVED", "bundle.json is generated")
        raw = content.encode("utf-8") if isinstance(content, str) else bytes(content)
        normalized.append((safe, raw))
    normalized.sort()
    manifest_files = [
        {"path": rel, "sha256": sha256_bytes(raw), "bytes": len(raw)} for rel, raw in normalized
    ]
    base = {
        "schema_version": 1,
        "kind": "CNPGP_WHOLE_BUNDLE",
        "bundle_id": bundle_id,
        "files": manifest_files,
    }
    digest = object_digest(base, exclude=("bundle_digest",))
    manifest = {**base, "bundle_digest": digest}
    root_path.mkdir(parents=True, exist_ok=True)
    bundles = _bundle_root(root_path)
    bundles.mkdir(parents=True, exist_ok=True)
    target = bundles / digest
    if target.exists():
        existing = verify_bundle(root_path, digest)
        if existing["bundle_id"] != bundle_id:
            raise CnpgpError("BUNDLE_ID_COLLISION", digest)
        return existing
    staging = Path(tempfile.mkdtemp(prefix=".bundle-", dir=bundles))
    try:
        for rel, raw in normalized:
            atomic_write_bytes(staging / rel, raw)
        atomic_write_json(staging / "bundle.json", manifest)
        # Verify staging before publishing.
        for row in manifest_files:
            p = staging / row["path"]
            if sha256_file(p) != row["sha256"] or p.stat().st_size != row["bytes"]:
                raise CnpgpError("BUNDLE_STAGING_INVALID", row["path"])
        os.replace(staging, target)
        return verify_bundle(root_path, digest)
    finally:
        if staging.exists():
            shutil.rmtree(staging, ignore_errors=True)


def verify_bundle(root: str | Path, bundle_digest: str) -> dict[str, Any]:
    require_hex64(bundle_digest, "bundle_digest")
    bundle_dir = _bundle_root(Path(root)) / bundle_digest
    if not bundle_dir.is_dir() or bundle_dir.is_symlink():
        raise CnpgpError("BUNDLE_MISSING", bundle_digest)
    manifest_path = bundle_dir / "bundle.json"
    if manifest_path.is_symlink() or not manifest_path.is_file():
        raise CnpgpError("BUNDLE_MISSING", "bundle.json missing")
    manifest = load_json(manifest_path)
    if not isinstance(manifest, dict) or manifest.get("kind") != "CNPGP_WHOLE_BUNDLE":
        raise CnpgpError("BUNDLE_INVALID", "wrong bundle kind")
    if manifest.get("schema_version") != 1:
        raise CnpgpError("BUNDLE_INVALID", "schema_version must be 1")
    if manifest.get("bundle_digest") != object_digest(manifest, exclude=("bundle_digest",)):
        raise CnpgpError("BUNDLE_TAMPER", "bundle_digest mismatch")
    if manifest.get("bundle_digest") != bundle_digest:
        raise CnpgpError("BUNDLE_TAMPER", "manifest digest differs from directory digest")
    files = manifest.get("files")
    if not isinstance(files, list) or not files:
        raise CnpgpError("BUNDLE_INVALID", "bundle files empty")
    listed: set[str] = set()
    for row in files:
        if not isinstance(row, dict):
            raise CnpgpError("BUNDLE_INVALID", "file row not object")
        rel = safe_relpath(row.get("path", ""))
        if rel in listed:
            raise CnpgpError("BUNDLE_DUPLICATE_FILE", rel)
        listed.add(rel)
        path = resolve_within(bundle_dir, rel, must_exist=True)
        if path.stat().st_size != row.get("bytes") or sha256_file(path) != row.get("sha256"):
            raise CnpgpError("BUNDLE_TAMPER", f"file mismatch: {rel}")
    actual = {
        p.relative_to(bundle_dir).as_posix()
        for p in bundle_dir.rglob("*")
        if p.is_file() and p.name != "bundle.json"
    }
    if actual - listed:
        raise CnpgpError("BUNDLE_UNLISTED_FILE", sorted(actual - listed)[0])
    return manifest


def initialize_pointer(root: str | Path, bundle_digest: str, *, plan_revision: int = 1) -> dict[str, Any]:
    root_path = Path(root)
    verify_bundle(root_path, bundle_digest)
    if isinstance(plan_revision, bool) or not isinstance(plan_revision, int) or plan_revision < 1:
        raise CnpgpError("POINTER_PLAN_REVISION_INVALID", "plan_revision must be positive int")
    pointer_path = root_path / "pointer.json"
    if pointer_path.exists():
        raise CnpgpError("POINTER_EXISTS", "active pointer already exists")
    pointer = {
        "schema_version": 1,
        "kind": "CNPGP_ACTIVE_POINTER",
        "current": bundle_digest,
        "plan_revision": plan_revision,
        "generation": 1,
        "updated_at": now_utc(),
    }
    atomic_write_json(pointer_path, pointer)
    return pointer


def load_pointer(root: str | Path) -> dict[str, Any]:
    pointer = load_json(Path(root) / "pointer.json")
    if not isinstance(pointer, dict) or pointer.get("kind") != "CNPGP_ACTIVE_POINTER":
        raise CnpgpError("POINTER_INVALID", "wrong pointer kind")
    require_hex64(pointer.get("current"), "pointer.current")
    return pointer


def _write_pointer_cas(
    root: Path,
    *,
    expected_current: str,
    expected_generation: int,
    expected_plan_revision: int,
    new_current: str,
    new_plan_revision: int | None = None,
) -> dict[str, Any]:
    current = load_pointer(root)
    if (
        current.get("current") != expected_current
        or current.get("generation") != expected_generation
        or current.get("plan_revision") != expected_plan_revision
    ):
        raise CnpgpError("POINTER_CAS_CONFLICT", "active pointer changed since checkpoint")
    updated = {
        "schema_version": 1,
        "kind": "CNPGP_ACTIVE_POINTER",
        "current": new_current,
        "plan_revision": current["plan_revision"] if new_plan_revision is None else new_plan_revision,
        "generation": current["generation"] + 1,
        "updated_at": now_utc(),
    }
    atomic_write_json(root / "pointer.json", updated)
    return updated


# ---------------------------------------------------------------------------
# RCA with exclusive causal discrimination
# ---------------------------------------------------------------------------


def evaluate_rca(payload: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(payload, dict):
        raise CnpgpError("RCA_INVALID", "RCA payload must be object")
    require_keys(payload, ("failure_ref", "control", "hypotheses", "constraints"), "rca")
    failure_ref = safe_relpath(payload["failure_ref"])
    control = payload["control"]
    if not isinstance(control, dict) or not isinstance(control.get("result_pass"), bool):
        raise CnpgpError("RCA_CONTROL_INVALID", "control.result_pass must be bool")
    safe_relpath(control.get("raw_ref", ""))
    if control["result_pass"] is True:
        raise CnpgpError("RCA_NOT_REPRODUCED", "baseline control already passes; no failure to investigate")
    hypotheses = payload["hypotheses"]
    if not isinstance(hypotheses, list) or not hypotheses:
        raise CnpgpError("RCA_HYPOTHESIS_MISSING", "hypotheses must be non-empty")
    seen: set[str] = set()
    normalized = []
    for idx, item in enumerate(hypotheses):
        if not isinstance(item, dict):
            raise CnpgpError("RCA_HYPOTHESIS_INVALID", f"hypotheses[{idx}] must be object")
        require_keys(item, ("id", "intervention", "raw_ref", "result_pass"), f"hypotheses[{idx}]")
        hid = _nonempty_str(item["id"], "hypothesis id")
        if hid in seen:
            raise CnpgpError("RCA_HYPOTHESIS_DUPLICATE", hid)
        seen.add(hid)
        if not isinstance(item["result_pass"], bool):
            raise CnpgpError("RCA_HYPOTHESIS_INVALID", "result_pass must be bool")
        normalized.append(
            {
                "id": hid,
                "intervention": _nonempty_str(item["intervention"], "intervention"),
                "raw_ref": safe_relpath(item["raw_ref"]),
                "result_pass": item["result_pass"],
            }
        )
    passing = [h for h in normalized if h["result_pass"]]
    # One passing intervention alone cannot exclude an untested co-factor.
    confirmed = len(passing) == 1 and len(normalized) >= 2
    root_cause = passing[0]["id"] if confirmed else None
    return {
        "schema_version": 1,
        "kind": "CNPGP_RCA",
        "failure_ref": failure_ref,
        "control": {"raw_ref": safe_relpath(control["raw_ref"]), "result_pass": False},
        "hypotheses": normalized,
        "constraints": list(payload["constraints"]) if isinstance(payload["constraints"], list) else [],
        "causal_status": "CONFIRMED" if confirmed else "UNVERIFIED",
        "root_cause": root_cause,
        "patch_authorized": confirmed,
        "limitations": [
            "Exclusive discrimination is structural evidence; independent reproduction is still required."
        ],
    }


def evaluate_holdout(payload: dict[str, Any]) -> dict[str, Any]:
    """F12/GLOBAL promotion gate: primary improvement with zero hard regression."""
    if not isinstance(payload, dict):
        raise CnpgpError("HOLDOUT_INVALID", "holdout payload must be object")
    require_keys(
        payload,
        (
            "candidate_bundle_digest",
            "oracle_digest",
            "baseline",
            "candidate",
            "primary_metric",
            "primary_margin",
            "hard_metrics",
        ),
        "holdout",
    )
    require_hex64(payload["candidate_bundle_digest"], "candidate_bundle_digest")
    require_hex64(payload["oracle_digest"], "oracle_digest")
    baseline = payload["baseline"]
    candidate = payload["candidate"]
    if not isinstance(baseline, dict) or not isinstance(candidate, dict) or not baseline:
        raise CnpgpError("HOLDOUT_METRICS_INVALID", "baseline/candidate must be non-empty objects")
    if set(baseline) != set(candidate):
        raise CnpgpError("HOLDOUT_METRICS_MISMATCH", "baseline and candidate metric keys must match")
    for name, value in {**{"baseline:" + k: v for k, v in baseline.items()}, **{"candidate:" + k: v for k, v in candidate.items()}}.items():
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
            raise CnpgpError("HOLDOUT_METRICS_INVALID", f"{name} must be a finite number")
    primary = payload["primary_metric"]
    if primary not in baseline:
        raise CnpgpError("HOLDOUT_PRIMARY_INVALID", primary)
    margin = payload["primary_margin"]
    if isinstance(margin, bool) or not isinstance(margin, (int, float)) or not math.isfinite(margin) or margin < 0:
        raise CnpgpError("HOLDOUT_MARGIN_INVALID", "primary_margin must be finite and >= 0")
    hard = payload["hard_metrics"]
    if not isinstance(hard, list) or not hard or len(set(hard)) != len(hard):
        raise CnpgpError("HOLDOUT_HARD_METRICS_INVALID", "hard_metrics must be unique non-empty list")
    for metric in hard:
        if metric not in baseline:
            raise CnpgpError("HOLDOUT_HARD_METRICS_INVALID", f"unknown hard metric: {metric}")
    holdout_refs = _ref_list(payload.get("holdout_refs", []), "holdout_refs", allow_empty=True)
    deltas = {key: candidate[key] - baseline[key] for key in baseline}
    regressions = [metric for metric in hard if candidate[metric] < baseline[metric] - 1e-12]
    primary_delta = deltas[primary]
    if payload.get("leaked") is True or payload.get("contaminated") is True:
        decision, reason = "REJECT", "HOLDOUT_CONTAMINATED"
    elif regressions:
        decision, reason = "REJECT", "HOLDOUT_REGRESSION"
    elif primary_delta + 1e-12 < margin:
        decision, reason = "REJECT", "HOLDOUT_PRIMARY_NOT_IMPROVED"
    else:
        decision, reason = "PROMOTE_ALLOWED", None
    record = {
        "schema_version": 1,
        "kind": "CNPGP_HOLDOUT_EVALUATION",
        "candidate_bundle_digest": payload["candidate_bundle_digest"],
        "oracle_digest": payload["oracle_digest"],
        "holdout_refs": holdout_refs,
        "baseline": {k: baseline[k] for k in sorted(baseline)},
        "candidate": {k: candidate[k] for k in sorted(candidate)},
        "deltas": {k: deltas[k] for k in sorted(deltas)},
        "primary_metric": primary,
        "primary_margin": margin,
        "primary_delta": primary_delta,
        "hard_metrics": hard,
        "regressions": regressions,
        "decision": decision,
        "reason": reason,
        "ok": decision == "PROMOTE_ALLOWED",
        "scope": "LOCAL_STRUCTURAL_HOLDOUT_GATE_NOT_INDEPENDENT_QUALIFICATION",
    }
    record["holdout_digest"] = object_digest(record, exclude=("holdout_digest",))
    return record


# ---------------------------------------------------------------------------
# Candidate isolation and admission
# ---------------------------------------------------------------------------


def _is_protected(path: str, protected_prefixes: tuple[str, ...]) -> bool:
    for prefix in protected_prefixes:
        p = safe_relpath(prefix)
        if path == p or path.startswith(p + "/"):
            return True
    return False


def create_candidate(
    payload: dict[str, Any],
    out_root: str | Path,
    *,
    protected_prefixes: tuple[str, ...] = PROTECTED_PREFIXES,
) -> dict[str, Any]:
    if not isinstance(payload, dict):
        raise CnpgpError("CANDIDATE_INVALID", "candidate payload must be object")
    required = (
        "parent_digest",
        "producer_ref",
        "patch_ref",
        "changed_paths",
        "new_bundle_digest",
        "change_authority",
        "oracle_digest",
        "old_fail_ref",
        "new_pass_ref",
        "regression_refs",
        "compatibility_refs",
        "holdout_refs",
        "required_test_ids",
        "rollback_ref",
    )
    require_keys(payload, required, "candidate")
    require_hex64(payload["parent_digest"], "parent_digest")
    require_hex64(payload["new_bundle_digest"], "new_bundle_digest")
    require_hex64(payload["oracle_digest"], "oracle_digest")
    _nonempty_str(payload["producer_ref"], "producer_ref")
    _nonempty_str(payload["change_authority"], "change_authority")
    safe_relpath(payload["patch_ref"])
    safe_relpath(payload["old_fail_ref"])
    safe_relpath(payload["new_pass_ref"])
    safe_relpath(payload["rollback_ref"])
    _ref_list(payload["regression_refs"], "regression_refs")
    _ref_list(payload["compatibility_refs"], "compatibility_refs")
    _ref_list(payload["holdout_refs"], "holdout_refs", allow_empty=True)
    changed = _ref_list(payload["changed_paths"], "changed_paths")
    if payload.get("oracle_mutated") is True:
        raise CnpgpError("PROTECTED_PATH_MUTATION", "oracle_mutated cannot be true")
    for path in changed:
        if _is_protected(path, protected_prefixes):
            raise CnpgpError("PROTECTED_PATH_MUTATION", f"protected path changed: {path}")
    tests = payload["required_test_ids"]
    if not isinstance(tests, list) or not tests or any(not isinstance(t, str) or not t for t in tests):
        raise CnpgpError("CANDIDATE_TESTS_INVALID", "required_test_ids must be non-empty strings")
    if len(set(tests)) != len(tests):
        raise CnpgpError("CANDIDATE_TESTS_DUPLICATE", "duplicate required_test_ids")

    base = {
        "schema_version": 1,
        "kind": "CNPGP_CANDIDATE",
        "parent_digest": payload["parent_digest"],
        "producer_ref": payload["producer_ref"],
        "patch_ref": safe_relpath(payload["patch_ref"]),
        "changed_paths": changed,
        "new_bundle_digest": payload["new_bundle_digest"],
        "change_authority": payload["change_authority"],
        "oracle_digest": payload["oracle_digest"],
        "old_fail_ref": safe_relpath(payload["old_fail_ref"]),
        "new_pass_ref": safe_relpath(payload["new_pass_ref"]),
        "regression_refs": _ref_list(payload["regression_refs"], "regression_refs"),
        "compatibility_refs": _ref_list(payload["compatibility_refs"], "compatibility_refs"),
        "holdout_refs": _ref_list(payload["holdout_refs"], "holdout_refs", allow_empty=True),
        "required_test_ids": sorted(tests),
        "rollback_ref": safe_relpath(payload["rollback_ref"]),
        "oracle_mutated": False,
        "status": "CANDIDATE",
        "created_at": now_utc(),
    }
    digest = object_digest(base, exclude=("candidate_digest", "candidate_id"))
    base["candidate_id"] = f"CND-{digest[:16]}"
    base["candidate_digest"] = object_digest(base, exclude=("candidate_digest",))
    target = Path(out_root) / "candidates" / f"{base['candidate_digest']}.json"
    if target.exists():
        existing = load_candidate(target)
        if existing["candidate_digest"] != base["candidate_digest"]:
            raise CnpgpError("CANDIDATE_ID_COLLISION", base["candidate_id"])
        return existing
    atomic_write_json(target, base)
    return base


def load_candidate(path: str | Path) -> dict[str, Any]:
    record = load_json(path)
    if not isinstance(record, dict) or record.get("kind") != "CNPGP_CANDIDATE":
        raise CnpgpError("CANDIDATE_INVALID", "wrong candidate kind")
    if record.get("candidate_digest") != object_digest(record, exclude=("candidate_digest",)):
        raise CnpgpError("CANDIDATE_TAMPER", "candidate digest mismatch")
    return record


def admit_candidate(payload: dict[str, Any], out_root: str | Path) -> dict[str, Any]:
    if not isinstance(payload, dict):
        raise CnpgpError("ADMISSION_INVALID", "admission payload must be object")
    required = (
        "candidate_path",
        "checkpoint_path",
        "testset",
        "oracle_digest",
        "verifier_ref",
        "signer_ref",
        "mode",
        "allowed_goals",
        "allowed_paths",
        "allowed_capabilities",
        "expires_at",
        "rollback_verified",
        "reasons",
    )
    require_keys(payload, required, "admission")
    root = Path(out_root)
    candidate = load_candidate(payload["candidate_path"])
    checkpoint = verify_checkpoint(payload["checkpoint_path"])
    if checkpoint["unknown_count"] != 0:
        raise CnpgpError("UNKNOWN_EFFECTS_BLOCK_ADMISSION", "checkpoint has unknown effects")
    require_hex64(payload["oracle_digest"], "oracle_digest")
    if payload["oracle_digest"] != checkpoint["oracle_digest"]:
        raise CnpgpError("ORACLE_MISMATCH", "admission oracle digest must match frozen checkpoint")
    if payload["oracle_digest"] != candidate["oracle_digest"]:
        raise CnpgpError("ORACLE_MISMATCH", "candidate was made against a different oracle")
    verifier = _nonempty_str(payload["verifier_ref"], "verifier_ref")
    signer = _nonempty_str(payload["signer_ref"], "signer_ref")
    if verifier == candidate["producer_ref"]:
        raise CnpgpError("INDEPENDENT_VERIFIER_REQUIRED", "producer cannot verify itself")
    if signer == candidate["producer_ref"]:
        raise CnpgpError("INDEPENDENT_SIGNER_REQUIRED", "producer cannot authorize itself")
    if payload["rollback_verified"] is not True:
        raise CnpgpError("ROLLBACK_NOT_VERIFIED", "admission requires verified rollback")
    mode = payload["mode"]
    if mode not in ("MISSION_LOCAL", "GLOBAL"):
        raise CnpgpError("ADMISSION_MODE_INVALID", mode)
    goals = payload["allowed_goals"]
    if not isinstance(goals, list) or not goals or len(set(goals)) != len(goals):
        raise CnpgpError("ADMISSION_GOALS_INVALID", "allowed_goals must be unique non-empty list")
    for goal in goals:
        require_hex64(goal, "allowed_goal")
    if checkpoint["goal_key"] not in goals:
        raise CnpgpError("ADMISSION_CHECKPOINT_GOAL_MISMATCH", "checkpoint goal not allowed")
    if mode == "MISSION_LOCAL" and len(goals) != 1:
        raise CnpgpError("ADMISSION_LOCAL_SCOPE_INVALID", "mission-local admission is single-goal only")
    if mode == "GLOBAL":
        if not candidate["holdout_refs"] or not payload.get("holdout_refs"):
            raise CnpgpError("GLOBAL_HOLDOUT_REQUIRED", "global admission requires holdout evidence")
        safe_refs = _ref_list(payload["holdout_refs"], "holdout_refs")
        if not set(safe_refs).issubset(set(candidate["holdout_refs"])):
            raise CnpgpError("GLOBAL_HOLDOUT_NOT_BOUND", "holdout refs not bound to candidate")
        evaluation = payload.get("holdout_evaluation")
        if not isinstance(evaluation, dict):
            raise CnpgpError("GLOBAL_HOLDOUT_EVALUATION_REQUIRED", "global admission requires a holdout evaluation record")
        if evaluation.get("kind") != "CNPGP_HOLDOUT_EVALUATION":
            raise CnpgpError("HOLDOUT_EVALUATION_INVALID", "wrong holdout evaluation kind")
        if evaluation.get("holdout_digest") != object_digest(evaluation, exclude=("holdout_digest",)):
            raise CnpgpError("HOLDOUT_EVALUATION_TAMPER", "holdout digest mismatch")
        if evaluation.get("decision") != "PROMOTE_ALLOWED" or evaluation.get("ok") is not True:
            raise CnpgpError("GLOBAL_HOLDOUT_REGRESSION", f"holdout decision is {evaluation.get('decision')}")
        if evaluation.get("candidate_bundle_digest") != candidate["new_bundle_digest"]:
            raise CnpgpError("HOLDOUT_CANDIDATE_MISMATCH", "holdout evaluation is for another candidate bundle")
        if evaluation.get("oracle_digest") != payload["oracle_digest"]:
            raise CnpgpError("HOLDOUT_ORACLE_MISMATCH", "holdout evaluation oracle differs")
        ev_refs = evaluation.get("holdout_refs")
        if not isinstance(ev_refs, list) or not ev_refs or not set(_ref_list(ev_refs, "holdout_refs")).issubset(set(safe_refs)):
            raise CnpgpError("HOLDOUT_REFS_NOT_BOUND", "evaluation holdout refs not bound to admission")
    allowed_paths = _ref_list(payload["allowed_paths"], "allowed_paths")
    caps = payload["allowed_capabilities"]
    if not isinstance(caps, list) or not caps or any(not isinstance(c, str) or not c for c in caps):
        raise CnpgpError("ADMISSION_CAPABILITY_INVALID", "allowed_capabilities required")
    if len(set(caps)) != len(caps):
        raise CnpgpError("ADMISSION_CAPABILITY_DUPLICATE", "duplicate capabilities")

    tests = payload["testset"]
    if not isinstance(tests, list) or not tests:
        raise CnpgpError("ADMISSION_TESTSET_EMPTY", "testset required")
    ids: list[str] = []
    normalized_tests = []
    for idx, row in enumerate(tests):
        if not isinstance(row, dict):
            raise CnpgpError("ADMISSION_TESTSET_INVALID", f"testset[{idx}] must be object")
        require_keys(row, ("id", "status", "raw_ref"), f"testset[{idx}]")
        tid = _nonempty_str(row["id"], "test id")
        if tid in ids:
            raise CnpgpError("ADMISSION_TESTSET_DUPLICATE", tid)
        ids.append(tid)
        if row["status"] != "PASS":
            raise CnpgpError("ADMISSION_TEST_NOT_PASS", f"{tid}: {row['status']}")
        normalized_tests.append(
            {"id": tid, "status": "PASS", "raw_ref": safe_relpath(row["raw_ref"])}
        )
    if sorted(ids) != sorted(candidate["required_test_ids"]):
        raise CnpgpError("ADMISSION_TESTSET_NOT_EXACT", "testset must equal candidate required_test_ids")
    expires = parse_time(payload["expires_at"])
    now = parse_time(payload.get("now", now_utc()))
    if expires <= now:
        raise CnpgpError("ADMISSION_ALREADY_EXPIRED", "expiry must be in the future")
    reasons = payload["reasons"]
    if not isinstance(reasons, list) or not reasons or any(
        not isinstance(r, str) or not r.strip() for r in reasons
    ):
        raise CnpgpError("ADMISSION_REASONS_INVALID", "reasons must be non-empty strings")

    base = {
        "schema_version": 1,
        "kind": "CNPGP_ADMISSION",
        "candidate_digest": candidate["candidate_digest"],
        "candidate_bundle_digest": candidate["new_bundle_digest"],
        "checkpoint_digest": checkpoint["checkpoint_digest"],
        "goal_key": checkpoint["goal_key"],
        "oracle_digest": payload["oracle_digest"],
        "testset": normalized_tests,
        "testset_digest": sha256_bytes(canonical_bytes(normalized_tests)),
        "verifier_ref": verifier,
        "signer_ref": signer,
        "mode": mode,
        "allowed_goals": goals,
        "allowed_paths": allowed_paths,
        "allowed_capabilities": caps,
        "expires_at": payload["expires_at"],
        "rollback_verified": True,
        "holdout_refs": _ref_list(payload.get("holdout_refs", []), "holdout_refs", allow_empty=True),
        "reasons": reasons,
        "decision": "APPROVE",
        "status": "ACTIVE_SCOPE",
        "created_at": now_utc(),
    }
    digest = object_digest(base, exclude=("admission_digest", "admission_id"))
    base["admission_id"] = f"ADM-{digest[:16]}"
    base["admission_digest"] = object_digest(base, exclude=("admission_digest",))
    target = root / "admissions" / f"{base['admission_id']}.json"
    atomic_write_json(target, base)
    return base


def load_admission(path_or_record: str | Path | dict[str, Any]) -> dict[str, Any]:
    record = load_json(path_or_record) if not isinstance(path_or_record, dict) else path_or_record
    if not isinstance(record, dict) or record.get("kind") != "CNPGP_ADMISSION":
        raise CnpgpError("ADMISSION_INVALID", "wrong admission kind")
    if record.get("admission_digest") != object_digest(record, exclude=("admission_digest",)):
        raise CnpgpError("ADMISSION_TAMPER", "admission digest mismatch")
    return record


def verify_admission(
    admission: str | Path | dict[str, Any],
    *,
    goal_key: str,
    path: str,
    capability: str,
    candidate_digest: str,
    oracle_digest: str,
    now: str | None = None,
) -> dict[str, Any]:
    record = load_admission(admission)
    require_hex64(goal_key, "goal_key")
    require_hex64(candidate_digest, "candidate_digest")
    require_hex64(oracle_digest, "oracle_digest")
    rel = safe_relpath(path)
    if parse_time(now or now_utc()) > parse_time(record["expires_at"]):
        raise CnpgpError("ADMISSION_EXPIRED", record["admission_id"])
    if record["candidate_digest"] != candidate_digest:
        raise CnpgpError("ADMISSION_STALE_CANDIDATE", "candidate digest differs")
    if record["oracle_digest"] != oracle_digest:
        raise CnpgpError("ADMISSION_ORACLE_MISMATCH", "oracle digest differs")
    if goal_key not in record["allowed_goals"]:
        raise CnpgpError("ADMISSION_GOAL_OUT_OF_SCOPE", goal_key)
    if not any(rel == p or rel.startswith(p + "/") for p in record["allowed_paths"]):
        raise CnpgpError("ADMISSION_PATH_OUT_OF_SCOPE", rel)
    if capability not in record["allowed_capabilities"]:
        raise CnpgpError("ADMISSION_CAPABILITY_OUT_OF_SCOPE", capability)
    return {
        "ok": True,
        "decision": "ALLOW",
        "admission_id": record["admission_id"],
        "mode": record["mode"],
        "allowed_goals": record["allowed_goals"],
        "checked_path": rel,
        "checked_capability": capability,
    }


# ---------------------------------------------------------------------------
# Journaled whole-bundle switch, crash reconciliation, resume and rollback
# ---------------------------------------------------------------------------


def _journal_path(root: Path) -> Path:
    return root / "journal.json"


def load_journal(root: str | Path) -> dict[str, Any] | None:
    p = _journal_path(Path(root))
    if not p.exists():
        return None
    record = load_json(p)
    if not isinstance(record, dict) or record.get("kind") != "CNPGP_SWITCH_JOURNAL":
        raise CnpgpError("JOURNAL_INVALID", "wrong journal kind")
    expected = record.get("journal_digest")
    if not expected or expected != object_digest(record, exclude=("journal_digest",)):
        raise CnpgpError("JOURNAL_TAMPER", "journal digest mismatch")
    return record


def _save_journal(root: Path, journal: dict[str, Any]) -> None:
    record = dict(journal)
    record["journal_digest"] = object_digest(record, exclude=("journal_digest",))
    atomic_write_json(_journal_path(root), record)
    journal.clear()
    journal.update(record)


def _write_activation(root: Path, journal: dict[str, Any], *, canary_status: str, status: str) -> dict[str, Any]:
    base = {
        "schema_version": 1,
        "kind": "CNPGP_ACTIVATION",
        "effect_id": journal["effect_id"],
        "attempt_id": journal["attempt_id"],
        "goal_key": journal["goal_key"],
        "old_bundle": journal["old_bundle"],
        "new_bundle": journal["new_bundle"],
        "checkpoint_ref": journal["checkpoint_ref"],
        "admission_ref": journal["admission_ref"],
        "pointer_writes": journal["pointer_writes"],
        "canary_status": canary_status,
        "status": status,
        "created_at": now_utc(),
    }
    digest = object_digest(base, exclude=("activation_digest", "activation_id"))
    base["activation_id"] = f"ACT-{digest[:16]}"
    base["activation_digest"] = object_digest(base, exclude=("activation_digest",))
    target = root / "activations" / f"{base['activation_id']}.json"
    atomic_write_json(target, base)
    return base


def activate_candidate(
    root: str | Path,
    *,
    admission_path: str | Path,
    checkpoint_path: str | Path,
    new_bundle_digest: str,
    canary_result: str = "pass",
    crash_at: str | None = None,
) -> dict[str, Any]:
    root_path = Path(root)
    admission = load_admission(admission_path)
    checkpoint = verify_checkpoint(checkpoint_path, require_resumable=True)
    require_hex64(new_bundle_digest, "new_bundle_digest")
    verify_bundle(root_path, new_bundle_digest)
    if admission["decision"] != "APPROVE" or admission["status"] != "ACTIVE_SCOPE":
        raise CnpgpError("ADMISSION_NOT_ACTIVE", admission["admission_id"])
    if parse_time(now_utc()) > parse_time(admission["expires_at"]):
        raise CnpgpError("ADMISSION_EXPIRED", admission["admission_id"])
    if admission["candidate_bundle_digest"] != new_bundle_digest:
        raise CnpgpError("ADMISSION_STALE_CANDIDATE", "admission candidate differs from new bundle")
    if admission["checkpoint_digest"] != checkpoint["checkpoint_digest"]:
        raise CnpgpError("ADMISSION_CHECKPOINT_MISMATCH", "admission checkpoint differs")
    if admission["goal_key"] != checkpoint["goal_key"]:
        raise CnpgpError("ADMISSION_GOAL_MISMATCH", "admission goal differs from checkpoint")
    if admission["oracle_digest"] != checkpoint["oracle_digest"]:
        raise CnpgpError("ADMISSION_ORACLE_MISMATCH", "oracle digest differs from checkpoint")
    pointer = load_pointer(root_path)
    verify_bundle(root_path, pointer["current"])
    if pointer["current"] == new_bundle_digest:
        raise CnpgpError("BUNDLE_ALREADY_ACTIVE", "new bundle is already active")
    if pointer["current"] != checkpoint["old_bundle"]:
        raise CnpgpError("POINTER_PLAN_STALE", "active bundle differs from checkpoint old_bundle")
    if pointer["plan_revision"] != checkpoint["plan_revision"]:
        raise CnpgpError("POINTER_PLAN_STALE", "plan revision differs from checkpoint")
    existing = load_journal(root_path)
    effect_id = sha256_bytes(
        f"switch:{admission['admission_id']}:{checkpoint['old_bundle']}:{new_bundle_digest}".encode()
    )
    attempts = 0
    if existing:
        if existing["effect_id"] == effect_id:
            if existing["state"] in ("PREPARED", "POINTER_REPLACED", "UNKNOWN"):
                raise CnpgpError("RECONCILE_REQUIRED", "active switch journal is not settled")
            if existing["state"] == "APPLIED":
                raise CnpgpError("ADMISSION_ALREADY_APPLIED", effect_id)
            if existing["state"] == "ROLLED_BACK":
                raise CnpgpError("ADMISSION_ALREADY_TERMINAL", "rolled-back switch cannot be replayed")
            if existing["state"] != "NOT_APPLIED":
                raise CnpgpError("JOURNAL_STATE_INVALID", existing["state"])
            attempts = existing["attempts"]
            if attempts >= 2:
                raise CnpgpError("RETRY_EXHAUSTED", "NOT_APPLIED permits one true retry")
        elif existing["state"] in ("PREPARED", "POINTER_REPLACED", "UNKNOWN"):
            raise CnpgpError("ACTIVE_SWITCH_PENDING", "reconcile active switch journal first")
    journal = {
        "schema_version": 1,
        "kind": "CNPGP_SWITCH_JOURNAL",
        "effect_id": effect_id,
        "attempt_id": uuid.uuid4().hex,
        "state": "PREPARED",
        "old_bundle": checkpoint["old_bundle"],
        "new_bundle": new_bundle_digest,
        "expected_generation": pointer["generation"],
        "expected_plan_revision": pointer["plan_revision"],
        "checkpoint_ref": checkpoint["checkpoint_id"],
        "checkpoint_digest": checkpoint["checkpoint_digest"],
        "checkpoint_path": str(Path(checkpoint_path).resolve()),
        "admission_ref": admission["admission_id"],
        "admission_path": str(Path(admission_path).resolve()),
        "goal_key": checkpoint["goal_key"],
        "attempts": attempts + 1,
        "pointer_writes": 0,
        "prepared_at": now_utc(),
    }
    _save_journal(root_path, journal)
    _event(root_path, "SWITCH_PREPARED", effect_id=effect_id, attempt_id=journal["attempt_id"])
    if crash_at == "after_prepared":
        raise SimulatedCrash("after_prepared")

    # CAS replace after durable PREPARED journal.
    pointer = _write_pointer_cas(
        root_path,
        expected_current=journal["old_bundle"],
        expected_generation=journal["expected_generation"],
        expected_plan_revision=journal["expected_plan_revision"],
        new_current=journal["new_bundle"],
    )
    journal["pointer_writes"] = 1
    journal["state"] = "POINTER_REPLACED"
    _save_journal(root_path, journal)
    _event(root_path, "POINTER_REPLACED", effect_id=effect_id, generation=pointer["generation"])
    if crash_at == "after_pointer":
        raise SimulatedCrash("after_pointer")

    # Readback after replace; if this fails, state is UNKNOWN and must reconcile.
    readback = load_pointer(root_path)
    try:
        verify_bundle(root_path, readback["current"])
    except CnpgpError as exc:
        journal["state"] = "UNKNOWN"
        _save_journal(root_path, journal)
        raise CnpgpError("POINTER_READBACK_FAILED", str(exc)) from exc
    if readback["current"] != new_bundle_digest:
        journal["state"] = "UNKNOWN"
        _save_journal(root_path, journal)
        raise CnpgpError("POINTER_READBACK_MISMATCH", "pointer did not confirm new bundle")

    if canary_result == "fail":
        rollback = _rollback(root_path, journal, reason="CANARY_FAILED", checkpoint_path=checkpoint_path)
        return {
            "ok": False,
            "status": "ROLLED_BACK_CANARY_FAILED",
            "activation": None,
            "rollback": rollback,
        }
    if canary_result != "pass":
        raise CnpgpError("CANARY_RESULT_INVALID", canary_result)

    journal["state"] = "APPLIED"
    journal["completed_at"] = now_utc()
    _save_journal(root_path, journal)
    activation = _write_activation(root_path, journal, canary_status="PASS", status="APPLIED")
    _event(root_path, "SWITCH_APPLIED", effect_id=effect_id, activation_id=activation["activation_id"])
    return {"ok": True, "status": "APPLIED", "activation": activation, "journal": journal}


def reconcile_switch(root: str | Path) -> dict[str, Any]:
    """Reconcile from target pointer and bundle; never blindly re-send the pointer write."""
    root_path = Path(root)
    journal = load_journal(root_path)
    if journal is None:
        return {"ok": True, "status": "NO_JOURNAL", "outcome": "NONE"}
    if journal["state"] in ("APPLIED", "ROLLED_BACK"):
        return {"ok": True, "status": journal["state"], "outcome": journal["state"]}
    if journal["state"] == "NOT_APPLIED":
        return {"ok": True, "status": "NOT_APPLIED", "outcome": "NOT_APPLIED", "retryAllowed": journal["attempts"] < 2}
    pointer = load_pointer(root_path)
    try:
        current_manifest = verify_bundle(root_path, pointer["current"])
    except CnpgpError as exc:
        journal["state"] = "UNKNOWN"
        _save_journal(root_path, journal)
        return {
            "ok": False,
            "status": "HOLD",
            "outcome": "UNKNOWN",
            "error": exc.code,
            "message": exc.message,
        }
    if pointer["current"] == journal["new_bundle"]:
        journal["state"] = "APPLIED"
        journal["completed_at"] = now_utc()
        _save_journal(root_path, journal)
        activation = _write_activation(
            root_path, journal, canary_status="NOT_RUN_AFTER_CRASH", status="APPLIED_PENDING_CANARY"
        )
        _event(
            root_path,
            "SWITCH_RECONCILED_APPLIED",
            effect_id=journal["effect_id"],
            pointer_writes=journal["pointer_writes"],
        )
        return {
            "ok": True,
            "status": "APPLIED_PENDING_CANARY",
            "outcome": "APPLIED",
            "pointer_writes": journal["pointer_writes"],
            "duplicate_writes": 0,
            "activation": activation,
            "bundle_id": current_manifest["bundle_id"],
            "needsResumeCanary": True,
        }
    if pointer["current"] == journal["old_bundle"]:
        journal["state"] = "NOT_APPLIED"
        _save_journal(root_path, journal)
        _event(root_path, "SWITCH_RECONCILED_NOT_APPLIED", effect_id=journal["effect_id"])
        return {
            "ok": True,
            "status": "NOT_APPLIED",
            "outcome": "NOT_APPLIED",
            "pointer_writes": journal["pointer_writes"],
            "retryAllowed": journal["attempts"] < 2,
        }
    journal["state"] = "UNKNOWN"
    _save_journal(root_path, journal)
    return {"ok": False, "status": "HOLD", "outcome": "UNKNOWN", "reason": "POINTER_NOT_OLD_OR_NEW"}


def _rollback(
    root: Path,
    journal: dict[str, Any],
    *,
    reason: str,
    checkpoint_path: str | Path | None = None,
) -> dict[str, Any]:
    pointer = load_pointer(root)
    old = journal["old_bundle"]
    verify_bundle(root, old)
    expected_checkpoint_digest = journal.get("checkpoint_digest")
    expected_checkpoint_id = journal.get("checkpoint_ref")
    if not isinstance(expected_checkpoint_digest, str) or not isinstance(expected_checkpoint_id, str):
        raise CnpgpError(
            "ROLLBACK_CHECKPOINT_BINDING_MISSING",
            "switch journal lacks checkpoint_digest/checkpoint_ref; fail closed",
        )
    ckpt_path = checkpoint_path or journal.get("checkpoint_path")
    if not ckpt_path or not Path(ckpt_path).is_file():
        raise CnpgpError("ROLLBACK_CHECKPOINT_MISSING", "bound checkpoint file is missing")
    record = verify_checkpoint(ckpt_path, require_resumable=True)
    if (
        record["checkpoint_digest"] != expected_checkpoint_digest
        or record["checkpoint_id"] != expected_checkpoint_id
        or record["old_bundle"] != old
    ):
        raise CnpgpError(
            "ROLLBACK_CHECKPOINT_MISMATCH",
            "checkpoint is not the exact sealed checkpoint bound by the switch journal",
        )
    restored = restore_checkpoint(ckpt_path)
    # Validate the checkpoint binding BEFORE any pointer mutation. A rejected
    # rollback must leave pointer and journal unchanged.
    pointer_writes = 0
    if pointer["current"] == journal["new_bundle"]:
        pointer = _write_pointer_cas(
            root,
            expected_current=journal["new_bundle"],
            expected_generation=pointer["generation"],
            expected_plan_revision=pointer["plan_revision"],
            new_current=old,
        )
        pointer_writes = 1
    elif pointer["current"] != old:
        raise CnpgpError("ROLLBACK_POINTER_INVALID", "pointer is neither new nor old")
    journal["state"] = "ROLLED_BACK"
    journal["completed_at"] = now_utc()
    _save_journal(root, journal)
    _event(root, "SWITCH_ROLLED_BACK", effect_id=journal["effect_id"], reason=reason)
    receipt = {
        "schema_version": 1,
        "kind": "CNPGP_ROLLBACK",
        "effect_id": journal["effect_id"],
        "reason": reason,
        "old_pointer": old,
        "new_pointer_before": journal["new_bundle"],
        "current_pointer": old,
        "restored_checkpoint": restored["checkpoint_id"] if restored else None,
        "restored_save_digest": restored["restored_save_digest"] if restored else None,
        "pointer_writes": pointer_writes,
        "state": "HOLD",
        "residual_effects": [],
        "at": now_utc(),
    }
    receipt["rollback_digest"] = object_digest(receipt, exclude=("rollback_digest",))
    atomic_write_json(root / "rollbacks" / f"{journal['effect_id']}.json", receipt)
    return receipt


def rollback_switch(root: str | Path, *, reason: str = "MANUAL_ROLLBACK") -> dict[str, Any]:
    root_path = Path(root)
    journal = load_journal(root_path)
    if journal is None or journal["state"] not in ("APPLIED", "POINTER_REPLACED", "UNKNOWN"):
        raise CnpgpError("NO_ROLLBACK_TARGET", "no active/uncertain switch to roll back")
    return _rollback(root_path, journal, reason=reason)


def resume_from_checkpoint(
    root: str | Path,
    *,
    checkpoint_path: str | Path,
    fresh_grant_ref: str,
    session_id: str,
    engine_schema_version: str,
    canary_result: str,
    rounds_used: int,
    strategies_used: dict[str, int],
    resume_id: str | None = None,
) -> dict[str, Any]:
    root_path = Path(root)
    checkpoint = verify_checkpoint(checkpoint_path, require_resumable=True)
    journal = load_journal(root_path)
    if journal is None or journal["state"] != "APPLIED":
        raise CnpgpError("RESUME_SWITCH_NOT_APPLIED", "switch must be reconciled/APPLIED first")
    pointer = load_pointer(root_path)
    verify_bundle(root_path, pointer["current"])
    if pointer["current"] != journal["new_bundle"]:
        raise CnpgpError("RESUME_POINTER_MISMATCH", "active pointer is not new bundle")
    # Resume must bind to the exact sealed checkpoint referenced by the applied
    # switch journal. Goal/counter checks alone would allow a different
    # checkpoint from the same goal (or another old bundle) to be substituted.
    if journal.get("checkpoint_digest") != checkpoint["checkpoint_digest"]:
        raise CnpgpError(
            "RESUME_CHECKPOINT_MISMATCH",
            "checkpoint digest differs from the applied switch journal",
        )
    if checkpoint["old_bundle"] != journal["old_bundle"]:
        raise CnpgpError(
            "RESUME_CHECKPOINT_MISMATCH",
            "checkpoint old_bundle differs from the applied switch journal",
        )
    if checkpoint["checkpoint_id"] != journal["checkpoint_ref"]:
        raise CnpgpError(
            "RESUME_CHECKPOINT_MISMATCH",
            "checkpoint id differs from the applied switch journal",
        )
    if canary_result != "pass":
        raise CnpgpError("RESUME_CANARY_FAILED", "canary must pass before resume")
    _nonempty_str(fresh_grant_ref, "fresh_grant_ref")
    _nonempty_str(session_id, "session_id")
    if fresh_grant_ref == checkpoint["aes_refs"]["grant_ref"]:
        raise CnpgpError("FRESH_GRANT_REQUIRED", "resume cannot reuse checkpoint grant")
    if engine_schema_version != checkpoint["migration_policy"]:
        raise CnpgpError("RESUME_SCHEMA_MISMATCH", "engine schema/migration policy differs")
    if checkpoint["goal_key"] != journal["goal_key"]:
        raise CnpgpError("RESUME_GOAL_CHANGED", "goal_key must remain identical")
    if isinstance(rounds_used, bool) or not isinstance(rounds_used, int) or rounds_used < checkpoint["rounds_used"] or rounds_used > 3:
        raise CnpgpError("COUNTERS_RESET_REJECTED", "rounds_used must be monotonic and <= 3")
    if not isinstance(strategies_used, dict):
        raise CnpgpError("COUNTERS_INVALID", "strategies_used must be object")
    for key, old_count in checkpoint["strategies_used"].items():
        new_count = strategies_used.get(key, 0)
        if isinstance(new_count, bool) or not isinstance(new_count, int) or new_count < old_count:
            raise CnpgpError("COUNTERS_RESET_REJECTED", f"strategy counter reset: {key}")
    for key, count in strategies_used.items():
        if not isinstance(key, str) or not key:
            raise CnpgpError("COUNTERS_INVALID", "strategy key must be non-empty text")
        if isinstance(count, bool) or not isinstance(count, int) or count < 0:
            raise CnpgpError("COUNTERS_INVALID", f"strategy counter must be non-negative: {key}")
        if count > 2:
            raise CnpgpError("STRATEGY_CAP_EXCEEDED", f"{key}: {count}")

    base = {
        "schema_version": 1,
        "kind": "CNPGP_RESUME",
        "goal_key": checkpoint["goal_key"],
        "game_goal_id": checkpoint["game_goal_id"],
        "old_bundle": journal["old_bundle"],
        "new_bundle": journal["new_bundle"],
        "plan_revision": checkpoint["plan_revision"],
        "checkpoint_ref": checkpoint["checkpoint_id"],
        "admission_ref": journal["admission_ref"],
        "effect_id": journal["effect_id"],
        "old_grant_ref": checkpoint["aes_refs"]["grant_ref"],
        "fresh_grant_ref": fresh_grant_ref,
        "session_id": session_id,
        "engine_schema_version": engine_schema_version,
        "canary": "PASS",
        "rounds_used": rounds_used,
        "strategies_used": strategies_used,
        "result": "RESUMED",
        "created_at": now_utc(),
    }
    if resume_id is not None:
        if not isinstance(resume_id, str) or not RESUME_ID_RE.fullmatch(resume_id):
            raise CnpgpError("RESUME_ID_INVALID", "resume_id must be a safe 1..64 character basename")
        base["resume_id"] = resume_id
    else:
        digest = object_digest(base, exclude=("resume_digest",))
        base["resume_id"] = f"RES-{digest[:16]}"
    base["resume_digest"] = object_digest(base, exclude=("resume_digest",))
    target = root_path / "resumes" / f"{base['resume_id']}.json"
    atomic_write_json(target, base)
    _event(root_path, "RESUME_VALIDATED", effect_id=journal["effect_id"], resume_id=base["resume_id"])
    return base

