"""Fail-closed runtime gates for the CNPGP full-landing contract.

This module implements the local, executable controls that were previously
only schemas or documents:

* SBB acquisition decisions and provider realization checks;
* per-work-package AES grant/lease verification before effects;
* bounded unattended-loop / no-progress decisions;
* QA evidence semantic chain validation (preregistration vs execution vs review);
* RCA/B0-B3 classification that refuses game-local patches as engine evolution.

All results remain TEST_ENV_ONLY local structural evidence.  A passing local
check is never host attestation, PA-ASES J5, or formal qualification.
"""

from __future__ import annotations

import hashlib
import json
import math
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


HEX64 = re.compile(r"^[0-9a-f]{64}$")
HEX40 = re.compile(r"^[0-9a-f]{40}$")
DECISIONS = {"Reuse", "Adapt", "Build Delta", "Defer", "Reject"}
RESEARCH_DEPTHS = {"R0", "R1", "R2", "R3"}
PROVIDER_STATES = {"Named", "Selected", "Installed", "Qualified", "Active", "NOT_APPLICABLE"}
MODES = {"M0", "M1", "M2", "M3", "M4"}
ROLES = {"implementer", "reviewer", "research", "verifier"}
DOMAINS = [f"Q{i:02d}" for i in range(1, 13)]
WEIGHTS = {
    "Q01": 8, "Q02": 10, "Q03": 16, "Q04": 12, "Q05": 8, "Q06": 14,
    "Q07": 7, "Q08": 7, "Q09": 6, "Q10": 7, "Q11": 2, "Q12": 3,
}
CRITICAL_DOMAINS = {"Q02", "Q03", "Q04", "Q06"}
CRITERIA_IDS = [f"Q{d:02d}.{i}" for d in range(1, 13) for i in range(1, 6)]
HARD_GATE_IDS = [f"HG{i:02d}" for i in range(1, 16)]
SHARED_PREFIXES = ("src/cnpgp/", "adapters/", "generators/")
CORE_PREFIXES = ("src/cnpgp/",)


class FullLandingError(ValueError):
    """Raised when a full-landing gate rejects input."""


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: str | Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def is_hex64(value: Any) -> bool:
    return isinstance(value, str) and bool(HEX64.match(value))


def is_nonzero_digest(value: Any) -> bool:
    return is_hex64(value) and value != "0" * 64


def _safe_rel(value: Any) -> bool:
    return (
        isinstance(value, str)
        and bool(value)
        and "\\" not in value
        and ":" not in value
        and not value.startswith("/")
        and all(part not in ("", ".", "..") for part in value.split("/"))
    )


def _parse_timestamp(value: Any) -> float | None:
    if isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(float(value)):
        return float(value)
    if isinstance(value, str) and value.strip():
        text = value.strip()
        try:
            if text.endswith("Z"):
                text = text[:-1] + "+00:00"
            parsed = datetime.fromisoformat(text)
            if parsed.tzinfo is None:
                parsed = parsed.replace(tzinfo=timezone.utc)
            return parsed.timestamp()
        except ValueError:
            return None
    return None


def _now_epoch(now: float | str | None) -> float:
    if now is None:
        return datetime.now(timezone.utc).timestamp()
    parsed = _parse_timestamp(now)
    if parsed is None:
        raise FullLandingError("NOW_INVALID")
    return parsed


def _ref_exists(root: Path, ref: Any) -> bool:
    return _safe_rel(ref) and (root / ref).is_file()


def validate_command_record(
    entry: dict[str, Any],
    *,
    root: str | Path | None,
    errors: list[str],
    prefix: str,
) -> None:
    """Require a real executed command plus hashed raw stdout/stderr record."""
    command = entry.get("command")
    argv = entry.get("argv")
    if not isinstance(command, str) or not command.strip():
        errors.append(f"{prefix}_COMMAND_MISSING:{entry.get('id')}")
    if not isinstance(argv, list) or not argv or not all(isinstance(x, str) and x for x in argv):
        errors.append(f"{prefix}_ARGV_INVALID:{entry.get('id')}")
    if entry.get("cwd") != ".":
        errors.append(f"{prefix}_CWD_INVALID:{entry.get('id')}")
    raw_rel = entry.get("command_raw_ref")
    raw_sha = entry.get("command_raw_sha256")
    if not is_hex64(raw_sha):
        errors.append(f"{prefix}_RAW_SHA_INVALID:{entry.get('id')}")
    if root is None:
        if not _safe_rel(raw_rel):
            errors.append(f"{prefix}_COMMAND_RAW_INVALID:{entry.get('id')}")
        return
    base = Path(root).resolve()
    if not _ref_exists(base, raw_rel):
        errors.append(f"{prefix}_COMMAND_RAW_MISSING:{entry.get('id')}")
        return
    actual_sha = sha256_file(base / raw_rel)
    if actual_sha != raw_sha:
        errors.append(f"{prefix}_COMMAND_RAW_HASH_MISMATCH:{entry.get('id')}")
    try:
        raw = json.loads((base / raw_rel).read_text(encoding="utf-8"))
    except Exception:
        errors.append(f"{prefix}_COMMAND_RAW_UNREADABLE:{entry.get('id')}")
        return
    if raw.get("exit") != entry.get("exit"):
        errors.append(f"{prefix}_RAW_EXIT_MISMATCH:{entry.get('id')}")
    if raw.get("argv") != argv:
        errors.append(f"{prefix}_RAW_ARGV_MISMATCH:{entry.get('id')}")


def validate_acquisition_decision(
    decision: dict[str, Any],
    *,
    root: str | Path | None = None,
    now: float | str | None = None,
) -> list[str]:
    """Validate one AcquisitionDecision / SBB work-package gate.

    Selected/Installed/Qualified/Active remain distinct.  A Reuse/Adapt
    decision must select a provider that has actual local qualification
    evidence, exact version and nonzero content/schema digests, rights, smoke
    and rollback references, and an unexpired decision.
    """
    errors: list[str] = []
    if not isinstance(decision, dict):
        return ["SBB_DECISION_NOT_OBJECT"]
    required = (
        "decision_id", "work_package_id", "requirement_refs", "decision",
        "research_depth", "candidates", "rights", "provider_state",
        "created_at", "expires_at",
    )
    for key in required:
        if key not in decision:
            errors.append(f"SBB_FIELD_MISSING:{key}")
    if errors:
        return errors
    if not isinstance(decision["decision_id"], str) or not decision["decision_id"].strip():
        errors.append("SBB_DECISION_ID_INVALID")
    if not isinstance(decision["work_package_id"], str) or not decision["work_package_id"].strip():
        errors.append("SBB_WORK_PACKAGE_INVALID")
    reqs = decision["requirement_refs"]
    if not isinstance(reqs, list) or not reqs or any(not isinstance(x, str) or not x.strip() for x in reqs):
        errors.append("SBB_REQUIREMENT_REFS_INVALID")
    if decision["decision"] not in DECISIONS:
        errors.append("SBB_DECISION_INVALID")
    if decision["research_depth"] not in RESEARCH_DEPTHS:
        errors.append("SBB_RESEARCH_DEPTH_INVALID")
    candidates = decision["candidates"]
    if not isinstance(candidates, list) or not candidates:
        errors.append("SBB_CANDIDATES_EMPTY")
    elif any(not isinstance(c, (str, dict)) or (isinstance(c, str) and not c.strip()) for c in candidates):
        errors.append("SBB_CANDIDATE_INVALID")
    if decision["provider_state"] not in PROVIDER_STATES:
        errors.append("SBB_PROVIDER_STATE_INVALID")
    rights = decision["rights"]
    if not isinstance(rights, dict) or rights.get("license") in (None, "", "UNKNOWN"):
        errors.append("SBB_RIGHTS_UNKNOWN")
    elif rights.get("reviewed") is not True:
        errors.append("SBB_RIGHTS_NOT_REVIEWED")
    elif rights.get("conflicts") not in (None, [], False):
        errors.append("SBB_RIGHTS_CONFLICT")
    created = _parse_timestamp(decision["created_at"])
    expires = _parse_timestamp(decision["expires_at"])
    if created is None:
        errors.append("SBB_CREATED_AT_INVALID")
    if expires is None:
        errors.append("SBB_EXPIRES_AT_INVALID")
    elif expires <= _now_epoch(now):
        errors.append("SBB_DECISION_EXPIRED")
    if created is not None and expires is not None and created >= expires:
        errors.append("SBB_DECISION_TTL_INVALID")
    claim = decision.get("claim_scope")
    if not isinstance(claim, str) or "TEST_ENV_ONLY" not in claim:
        errors.append("SBB_CLAIM_CEILING_INVALID")
    if decision.get("formal_qualification_claimed") is True:
        errors.append("SBB_FORMAL_OVERCLAIM")

    selected = decision.get("selected")
    if decision["decision"] in ("Defer", "Reject"):
        if selected not in (None, {}):
            errors.append("SBB_DEFER_REJECT_MUST_NOT_SELECT")
    elif decision["decision"] in ("Reuse", "Adapt", "Build Delta"):
        if not isinstance(selected, dict):
            errors.append("SBB_SELECTED_MISSING")
        else:
            for key in (
                "provider_id", "version", "digest", "schema_digest", "origin",
                "license", "rights_ref", "smoke_receipt_ref", "rollback_ref",
                "qualification_level", "qualification_evidence_ref",
            ):
                if key not in selected or selected[key] in (None, ""):
                    errors.append(f"SBB_SELECTED_FIELD_MISSING:{key}")
            version = selected.get("version")
            if version in (None, "", "latest", "UNRESOLVED") or (isinstance(version, str) and version.strip().lower() == "latest"):
                errors.append("SBB_PROVIDER_VERSION_UNRESOLVED")
            if not is_nonzero_digest(selected.get("digest")):
                errors.append("SBB_PROVIDER_DIGEST_INVALID")
            if not is_nonzero_digest(selected.get("schema_digest")):
                errors.append("SBB_PROVIDER_SCHEMA_DIGEST_INVALID")
            if selected.get("license") in (None, "", "UNKNOWN"):
                errors.append("SBB_PROVIDER_LICENSE_UNKNOWN")
            if selected.get("formal_qualified") is True:
                errors.append("SBB_PROVIDER_FORMAL_OVERCLAIM")
            if decision["decision"] in ("Reuse", "Adapt"):
                if decision["provider_state"] not in ("Qualified", "Active"):
                    errors.append("SBB_SELECTED_PROVIDER_NOT_QUALIFIED")
            if decision["provider_state"] == "Active" and decision["decision"] in ("Reuse", "Adapt"):
                if not selected.get("active_grant_ref"):
                    errors.append("SBB_ACTIVE_REQUIRES_GRANT")
            if selected.get("qualification_level") in ("Selected", "Named", "Installed"):
                errors.append("SBB_STATE_CONFUSION")
            elif not isinstance(selected.get("qualification_level"), str) or "LOCAL" not in str(selected.get("qualification_level")):
                errors.append("SBB_LOCAL_QUALIFICATION_MISSING")
            if root is not None:
                base = Path(root).resolve()
                for ref_key in ("rights_ref", "smoke_receipt_ref", "rollback_ref", "qualification_evidence_ref"):
                    if not _ref_exists(base, selected.get(ref_key)):
                        errors.append(f"SBB_REF_MISSING:{ref_key}")
                if selected.get("active_grant_ref") and not _ref_exists(base, selected.get("active_grant_ref")):
                    errors.append("SBB_REF_MISSING:active_grant_ref")
    return sorted(set(errors))


def validate_sbb_coverage(
    decisions: list[dict[str, Any]],
    required_work_packages: list[str],
    *,
    root: str | Path | None = None,
    registry: dict[str, Any] | None = None,
    now: float | str | None = None,
) -> dict[str, Any]:
    errors: list[str] = []
    if not isinstance(decisions, list):
        return {"ok": False, "status": "FAIL_CLOSED", "errors": ["SBB_DECISIONS_NOT_LIST"]}
    required = list(required_work_packages)
    if len(required) != len(set(required)) or not required:
        errors.append("SBB_REQUIRED_WORK_PACKAGES_INVALID")
    by_wp: dict[str, dict[str, Any]] = {}
    for item in decisions:
        if not isinstance(item, dict):
            errors.append("SBB_DECISION_NOT_OBJECT")
            continue
        wp = str(item.get("work_package_id", ""))
        if wp in by_wp:
            errors.append(f"SBB_DUPLICATE_WORK_PACKAGE:{wp}")
        by_wp[wp] = item
        errors.extend(validate_acquisition_decision(item, root=root, now=now))
    if set(by_wp) != set(required):
        errors.append("SBB_REQUIRED_COVERAGE_MISMATCH")
        missing = sorted(set(required) - set(by_wp))
        extra = sorted(set(by_wp) - set(required))
        if missing:
            errors.append("SBB_MISSING_WORK_PACKAGES:" + ",".join(missing))
        if extra:
            errors.append("SBB_EXTRA_WORK_PACKAGES:" + ",".join(extra))
    if registry is not None:
        known = {
            p.get("provider_id")
            for p in registry.get("providers", [])
            if isinstance(p, dict) and isinstance(p.get("provider_id"), str)
        }
        for wp, item in by_wp.items():
            selected = item.get("selected") if isinstance(item, dict) else None
            if isinstance(selected, dict):
                pid = selected.get("provider_id")
                if not isinstance(pid, str) or pid not in known:
                    errors.append(f"SBB_UNKNOWN_PROVIDER:{wp}:{pid}")
    return {
        "ok": not errors,
        "status": "SBB_RUNTIME_VERIFIED_LOCAL" if not errors else "FAIL_CLOSED",
        "checked_work_packages": len(by_wp),
        "required_work_packages": len(required),
        "errors": sorted(set(errors)),
        "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
        "formal_qualification": False,
        "host_authenticity_verified": False,
    }


def _path_covered(path: str, allowed: list[str]) -> bool:
    return any(path == prefix.rstrip("/") or path.startswith(prefix.rstrip("/") + "/") for prefix in allowed)


def validate_per_wp_grant(
    record: dict[str, Any],
    *,
    now: float | str | None = None,
) -> list[str]:
    """Validate a per-WP effective authorization record."""
    errors: list[str] = []
    if not isinstance(record, dict):
        return ["GRANT_RECORD_NOT_OBJECT"]
    required = (
        "mission_id", "task_id", "lane_id", "ticket_id", "grant_id", "lease_id",
        "ticket_task_id", "ticket_lane_id", "grant_task_id", "grant_lane_id",
        "role", "mode", "grant_state", "ticket_state", "lease_state",
        "verify_grant_result", "allowed_write_scope", "requested_write_scope",
        "expires_at", "replay",
    )
    for key in required:
        if key not in record:
            errors.append(f"GRANT_FIELD_MISSING:{key}")
    if errors:
        return errors
    if not all(isinstance(record[k], str) and record[k].strip() for k in (
        "mission_id", "task_id", "lane_id", "ticket_id", "grant_id", "lease_id", "role"
    )):
        errors.append("GRANT_IDENTITY_INVALID")
    if (record["ticket_task_id"] != record["task_id"]
            or record["grant_task_id"] != record["task_id"]
            or record["ticket_lane_id"] != record["lane_id"]
            or record["grant_lane_id"] != record["lane_id"]):
        errors.append("GRANT_SCOPE_IDENTITY_MISMATCH")
    if record["role"] not in ROLES:
        errors.append("GRANT_ROLE_INVALID")
    if record["mode"] not in MODES:
        errors.append("GRANT_MODE_INVALID")
    if record["grant_state"] != "ACTIVE" or record["ticket_state"] not in ("GRANTED", "ISSUED"):
        errors.append("GRANT_NOT_ACTIVE")
    if record["lease_state"] != "ACTIVE":
        errors.append("LEASE_NOT_ACTIVE")
    if record["verify_grant_result"] != "ALLOW":
        errors.append("VERIFY_GRANT_NOT_ALLOW")
    if record["replay"] is not False:
        errors.append("GRANT_REPLAY_FORBIDDEN")
    expiration = _parse_timestamp(record["expires_at"])
    if expiration is None:
        errors.append("GRANT_EXPIRY_INVALID")
    elif expiration <= _now_epoch(now):
        errors.append("GRANT_EXPIRED")
    allowed = record["allowed_write_scope"]
    requested = record["requested_write_scope"]
    if not isinstance(allowed, list) or not allowed or not isinstance(requested, list) or not requested:
        errors.append("GRANT_SCOPE_EMPTY")
    else:
        clean_allowed = [x for x in allowed if _safe_rel(x)]
        if len(clean_allowed) != len(allowed):
            errors.append("GRANT_ALLOWED_SCOPE_UNSAFE")
        for path in requested:
            if not _safe_rel(path):
                errors.append(f"GRANT_REQUESTED_SCOPE_UNSAFE:{path}")
                continue
            if not _path_covered(path, clean_allowed):
                errors.append(f"GRANT_SCOPE_OUTSIDE_GRANT:{path}")
    return sorted(set(errors))


def validate_unattended_policy(policy: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if not isinstance(policy, dict):
        return ["UNATTENDED_POLICY_NOT_OBJECT"]
    fixed = {
        "single_owner": True,
        "single_canonical_writer": True,
        "canonical_writer": "main",
        "new_scheduler": False,
        "no_progress_detector": True,
        "unknown_effect_policy": "RECONCILE_BEFORE_RETRY",
        "auto_publish": False,
    }
    for key, want in fixed.items():
        if policy.get(key) != want:
            errors.append(f"UNATTENDED_POLICY_INVALID:{key}")
    caps = {
        "max_strategies_per_root": 2,
        "max_delivery_rounds": 3,
        "max_engineering_iterations": 5,
        "max_active_children": 3,
    }
    for key, cap in caps.items():
        val = policy.get(key)
        if type(val) is not int or not 1 <= val <= cap:
            errors.append(f"UNATTENDED_CAP_INVALID:{key}")
    if not isinstance(policy.get("owner_decision_request"), str) or not policy["owner_decision_request"].strip():
        errors.append("UNATTENDED_OWNER_REQUEST_MISSING")
    return errors


def unattended_step(
    policy: dict[str, Any],
    state: dict[str, Any],
    *,
    signature: str,
    new_digest: bool,
    unknown_effect: bool = False,
    attempted_publish: bool = False,
    now: float | str | None = None,
) -> dict[str, Any]:
    """Decide whether a bounded unattended step may continue or must HOLD."""
    errors = validate_unattended_policy(policy)
    if not isinstance(state, dict):
        errors.append("UNATTENDED_STATE_NOT_OBJECT")
        state = {}
    if not isinstance(signature, str) or not signature.strip():
        errors.append("UNATTENDED_SIGNATURE_INVALID")
    if state.get("auto_publish") is True or attempted_publish:
        errors.append("AUTO_PUBLISH_FORBIDDEN")
    if unknown_effect or state.get("unknown_effects"):
        errors.append("UNKNOWN_EFFECT_RECONCILE_BEFORE_RETRY")
    if policy.get("single_owner") is not True or policy.get("single_canonical_writer") is not True:
        errors.append("OWNER_WRITER_INVARIANT_BROKEN")
    strategies = state.get("strategies_by_signature") or {}
    if not isinstance(strategies, dict):
        errors.append("UNATTENDED_STRATEGIES_INVALID")
        strategies = {}
    count_for_root = strategies.get(signature, 0)
    if type(count_for_root) is not int or count_for_root < 0:
        errors.append("UNATTENDED_STRATEGY_COUNT_INVALID")
        count_for_root = 0
    if not new_digest and count_for_root >= int(policy.get("max_strategies_per_root", 2)):
        errors.append("NO_PROGRESS_STRATEGY_CAP")
    if state.get("no_progress_ticks", 0) >= 3 and not new_digest:
        errors.append("NO_PROGRESS_LIVELOCK")
    for key, cap_key in (
        ("engineering_iterations", "max_engineering_iterations"),
        ("delivery_rounds", "max_delivery_rounds"),
        ("active_children", "max_active_children"),
    ):
        value = state.get(key, 0)
        if type(value) is not int or value < 0:
            errors.append(f"UNATTENDED_{key.upper()}_INVALID")
        elif value >= int(policy.get(cap_key, 0)):
            errors.append(f"UNATTENDED_CAP_REACHED:{key}")
    budget = state.get("remaining_budget")
    if budget is not None and (not isinstance(budget, (int, float)) or isinstance(budget, bool) or budget <= 0):
        errors.append("UNATTENDED_BUDGET_EXHAUSTED")
    decision = "CONTINUE" if not errors else "HOLD"
    request = None
    if errors:
        request = {
            "schema_version": 1,
            "kind": "OWNER_DECISION_REQUEST",
            "status": "HOLD_PENDING_OWNER_OR_RECONCILE",
            "mission_id": state.get("mission_id"),
            "work_package_id": state.get("work_package_id"),
            "reasons": sorted(set(errors)),
            "requested_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
            "owner_options": ["RESUME_WITH_NEW_SCOPE", "PROVIDE_BUDGET", "RECONCILE_EFFECT", "STOP_MISSION"],
            "default_if_no_reply": "HOLD",
            "auto_publish": False,
            "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
        }
    return {
        "ok": not errors,
        "decision": decision,
        "errors": sorted(set(errors)),
        "owner_decision_request": request,
        "next_signature": signature,
        "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
        "formal_qualification": False,
        "host_authenticity_verified": False,
    }


def _load_json_from_root(root: Path, ref: Any, errors: list[str], label: str) -> Any:
    if not _ref_exists(root, ref):
        errors.append(f"{label}:missing_ref:{ref}")
        return None
    try:
        return json.loads((root / ref).read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        errors.append(f"{label}:unreadable_json:{ref}:{exc}")
        return None


def validate_qa_semantic_chain(
    *,
    prereg: dict[str, Any],
    execution: dict[str, Any],
    reviews: list[dict[str, Any]],
    receipt: dict[str, Any],
    root: str | Path | None = None,
    thresholds: dict[str, float] | None = None,
) -> list[str]:
    """Validate the full PDQS/AD-VQA evidence semantic chain fail-closed.

    Receipt verdicts cannot exist without matching current execution records,
    same subject/build digest, real raw references, and two fresh independent
    review arms.  PASS against NOT_RUN, missing evidence, skipped execution,
    stale subject/build digests, duplicate IDs, self-review and unapproved N/A
    are rejected.
    """
    errors: list[str] = []
    limits = {"overall_min": 85.0, "domain_min": 75.0, "critical_min": 80.0}
    if isinstance(thresholds, dict):
        floors = {"overall_min": 85.0, "domain_min": 75.0, "critical_min": 80.0}
        for key, required in floors.items():
            value = thresholds.get(key)
            if not isinstance(value, (int, float)) or isinstance(value, bool):
                errors.append(f"QA_THRESHOLD_INVALID:{key}")
                continue
            if float(value) < required:
                errors.append(f"QA_THRESHOLD_DOWNGRADE_FORBIDDEN:{key}:{value}<{required}")
            else:
                limits[key] = float(value)
    base = Path(root).resolve() if root is not None else None
    if not all(isinstance(x, dict) for x in (prereg, execution, receipt)):
        return ["QA_CHAIN_INPUT_NOT_OBJECT"]
    if not isinstance(reviews, list) or len(reviews) != 2:
        return ["QA_REVIEW_ARMS_NOT_TWO"]
    subject_digest = execution.get("subject_digest")
    build_digest = execution.get("build_digest")
    if not is_nonzero_digest(subject_digest):
        errors.append("QA_SUBJECT_DIGEST_INVALID")
    if not is_nonzero_digest(build_digest):
        errors.append("QA_BUILD_DIGEST_INVALID")
    if receipt.get("subject_digest") != subject_digest:
        errors.append("QA_RECEIPT_SUBJECT_MISMATCH")
    if receipt.get("build_digest") != build_digest:
        errors.append("QA_RECEIPT_BUILD_MISMATCH")
    if "TEST_ENV_ONLY" not in str(receipt.get("claim_scope", "")):
        errors.append("QA_CLAIM_CEILING_INVALID")
    if receipt.get("formal_qualification") is True or receipt.get("host_authenticity_verified") is True:
        errors.append("QA_FORMAL_OVERCLAIM")

    prereg_items = prereg.get("criteria")
    exec_items = execution.get("criteria")
    receipt_items = receipt.get("criteria")
    if not isinstance(prereg_items, list) or not isinstance(exec_items, list) or not isinstance(receipt_items, list):
        return sorted(set(errors + ["QA_CRITERIA_LIST_MISSING"]))
    p_ids = [c.get("id") for c in prereg_items if isinstance(c, dict)]
    e_ids = [c.get("id") for c in exec_items if isinstance(c, dict)]
    r_ids = [c.get("id") for c in receipt_items if isinstance(c, dict)]
    if p_ids != CRITERIA_IDS:
        errors.append("QA_PREREG_CRITERIA_NOT_EXACT_60")
    if e_ids != CRITERIA_IDS:
        errors.append("QA_EXECUTION_CRITERIA_NOT_EXACT_60")
    if r_ids != CRITERIA_IDS:
        errors.append("QA_RECEIPT_CRITERIA_NOT_EXACT_60")
    prereg_by = {c.get("id"): c for c in prereg_items if isinstance(c, dict)}
    exec_by = {c.get("id"): c for c in exec_items if isinstance(c, dict)}
    receipt_by = {c.get("id"): c for c in receipt_items if isinstance(c, dict)}

    for cid in CRITERIA_IDS:
        pr = prereg_by.get(cid)
        ex = exec_by.get(cid)
        rc = receipt_by.get(cid)
        if not all(isinstance(x, dict) for x in (pr, ex, rc)):
            errors.append(f"QA_CRITERION_MISSING:{cid}")
            continue
        domain = cid.split(".")[0]
        if pr.get("domain") != domain:
            errors.append(f"QA_PREREG_DOMAIN_MISMATCH:{cid}")
        prereg_na = pr.get("preregistered_na") is True
        if prereg_na:
            if domain not in {"Q11"}:
                errors.append(f"QA_NA_CORE_DOMAIN_FORBIDDEN:{cid}")
            if not isinstance(pr.get("na_reason"), str) or not pr["na_reason"].strip():
                errors.append(f"QA_NA_REASON_MISSING:{cid}")
            auth = pr.get("na_authority_ref")
            if base is not None and not _ref_exists(base, auth):
                errors.append(f"QA_NA_AUTHORITY_MISSING:{cid}")
        if ex.get("subject_digest") != subject_digest:
            errors.append(f"QA_EXECUTION_SUBJECT_MISMATCH:{cid}")
        if ex.get("build_digest") != build_digest:
            errors.append(f"QA_EXECUTION_BUILD_MISMATCH:{cid}")
        status = ex.get("execution_status", ex.get("verdict"))
        if status not in ("PASS", "FAIL", "N/A", "NOT_APPLICABLE", "NOT_RUN"):
            errors.append(f"QA_EXECUTION_STATUS_INVALID:{cid}:{status}")
        if status in ("NOT_RUN", "FAIL", None):
            errors.append(f"QA_EXECUTION_NOT_PASS:{cid}:{status}")
        if status in ("N/A", "NOT_APPLICABLE") and not prereg_na:
            errors.append(f"QA_NA_NOT_PREREGISTERED:{cid}")
        if ex.get("exit") not in (0, "0"):
            errors.append(f"QA_EXECUTION_NONZERO_EXIT:{cid}:{ex.get('exit')}")
        validate_command_record(ex, root=base, errors=errors, prefix="QA_EXECUTION")
        raw_ref = ex.get("raw_ref")
        if base is not None:
            if not _ref_exists(base, raw_ref):
                errors.append(f"QA_EXECUTION_RAW_MISSING:{cid}")
            for ref in ex.get("evidence_refs") or []:
                if not _ref_exists(base, ref):
                    errors.append(f"QA_EXECUTION_REF_MISSING:{cid}:{ref}")
        elif not _safe_rel(raw_ref):
            errors.append(f"QA_EXECUTION_RAW_INVALID:{cid}")
        exp_verdict = "N/A" if prereg_na and status in ("N/A", "NOT_APPLICABLE") else "PASS"
        if rc.get("verdict") != exp_verdict:
            errors.append(f"QA_RECEIPT_VERDICT_MISMATCH:{cid}:{rc.get('verdict')}")
        if rc.get("subject_digest") != subject_digest:
            errors.append(f"QA_RECEIPT_SUBJECT_ITEM_MISMATCH:{cid}")
        if base is not None:
            ev_path = rc.get("evidence_path")
            if not _ref_exists(base, ev_path):
                errors.append(f"QA_RECEIPT_EVIDENCE_MISSING:{cid}")
            elif rc.get("evidence_sha256") != sha256_file(base / ev_path):
                errors.append(f"QA_RECEIPT_EVIDENCE_HASH_MISMATCH:{cid}")
        if status == "PASS" and prereg_na:
            errors.append(f"QA_PREREG_NA_DATA_CONFLICT:{cid}")
        if ex.get("preregistered_na") is True and not prereg_na:
            errors.append(f"QA_EXECUTION_NA_NOT_PREREGISTERED:{cid}")

    # Hard gates exact set and raw binding.
    p_gates = prereg.get("hard_gates")
    e_gates = execution.get("hard_gates")
    r_gates = receipt.get("hard_gates")
    if not all(isinstance(x, list) for x in (p_gates, e_gates, r_gates)):
        errors.append("QA_HARD_GATES_LIST_MISSING")
        p_gates, e_gates, r_gates = [], [], []
    if [g.get("id") or g.get("gate_id") for g in p_gates if isinstance(g, dict)] != HARD_GATE_IDS:
        errors.append("QA_PREREG_GATES_NOT_EXACT_15")
    if [g.get("id") or g.get("gate_id") for g in e_gates if isinstance(g, dict)] != HARD_GATE_IDS:
        errors.append("QA_EXECUTION_GATES_NOT_EXACT_15")
    if [g.get("id") or g.get("gate_id") for g in r_gates if isinstance(g, dict)] != HARD_GATE_IDS:
        errors.append("QA_RECEIPT_GATES_NOT_EXACT_15")
    exec_gate_by = {(g.get("id") or g.get("gate_id")): g for g in e_gates if isinstance(g, dict)}
    rec_gate_by = {(g.get("id") or g.get("gate_id")): g for g in r_gates if isinstance(g, dict)}
    for gid in HARD_GATE_IDS:
        eg = exec_gate_by.get(gid)
        rg = rec_gate_by.get(gid)
        if not isinstance(eg, dict) or not isinstance(rg, dict):
            errors.append(f"QA_GATE_MISSING:{gid}")
            continue
        status = eg.get("execution_status", eg.get("verdict"))
        if status != "PASS" or eg.get("subject_digest") != subject_digest or eg.get("exit") not in (0, "0"):
            errors.append(f"QA_GATE_NOT_EXECUTED_PASS:{gid}:{status}")
        validate_command_record(eg, root=base, errors=errors, prefix="QA_GATE")
        if base is not None:
            if not _ref_exists(base, eg.get("raw_ref")):
                errors.append(f"QA_GATE_RAW_MISSING:{gid}")
            for ref in eg.get("evidence_refs") or []:
                if not _ref_exists(base, ref):
                    errors.append(f"QA_GATE_REF_MISSING:{gid}:{ref}")
        if rg.get("verdict") != "PASS" or rg.get("subject_digest") != subject_digest:
            errors.append(f"QA_RECEIPT_GATE_INVALID:{gid}")
        if base is not None:
            gp = rg.get("evidence_path")
            if not _ref_exists(base, gp):
                errors.append(f"QA_GATE_RECEIPT_EVIDENCE_MISSING:{gid}")
            elif rg.get("evidence_sha256") != sha256_file(base / gp):
                errors.append(f"QA_GATE_RECEIPT_HASH_MISMATCH:{gid}")

    # Reviews and conservative scores.
    seen_reviewers: set[str] = set()
    model_scores: list[dict[str, float]] = []
    maker = receipt.get("maker_ref")
    for review in reviews:
        if not isinstance(review, dict):
            errors.append("QA_REVIEW_NOT_OBJECT")
            continue
        rid = review.get("reviewer_ref") or review.get("reviewer_id")
        if not isinstance(rid, str) or not rid.strip():
            errors.append("QA_REVIEWER_ID_MISSING")
            continue
        if rid in seen_reviewers:
            errors.append("QA_REVIEWERS_NOT_DISTINCT")
        seen_reviewers.add(rid)
        if maker and rid == maker:
            errors.append("QA_MAKER_SELF_REVIEW")
        for key in ("independent_from_maker", "fresh_context", "read_only"):
            if review.get(key) is not True:
                errors.append(f"QA_REVIEW_INVARIANT:{rid}:{key}")
        if review.get("no_repair") is False:
            errors.append(f"QA_REVIEW_REPAIRED: {rid}")
        if review.get("subject_digest") != subject_digest:
            errors.append(f"QA_REVIEW_SUBJECT_MISSING_OR_STALE:{rid}")
        if review.get("build_digest") != build_digest:
            errors.append(f"QA_REVIEW_BUILD_MISSING_OR_STALE:{rid}")
        scores = review.get("scores")
        if not isinstance(scores, dict) or set(scores) != set(DOMAINS):
            errors.append(f"QA_REVIEW_SCORES_NOT_EXACT_12:{rid}")
            continue
        arm: dict[str, float] = {}
        for dom in DOMAINS:
            val = scores[dom]
            if type(val) not in (int, float) or not math.isfinite(float(val)) or not 0 <= float(val) <= 100:
                errors.append(f"QA_REVIEW_SCORE_INVALID:{rid}:{dom}")
            else:
                arm[dom] = float(val)
        if len(arm) == 12:
            model_scores.append(arm)
        gates = review.get("hard_gates")
        if not isinstance(gates, dict) or set(gates) != set(HARD_GATE_IDS) or any(gates[g] != "PASS" for g in HARD_GATE_IDS):
            errors.append(f"QA_REVIEW_GATES_NOT_PASS:{rid}")
    if len(model_scores) != 2:
        errors.append("QA_REVIEW_ARMS_INVALID")
    else:
        min_scores = {d: min(model_scores[0][d], model_scores[1][d]) for d in DOMAINS}
        for dom, val in min_scores.items():
            floor = limits["critical_min"] if dom in CRITICAL_DOMAINS else limits["domain_min"]
            if val < floor:
                errors.append(f"QA_DOMAIN_FLOOR_FAILED:{dom}:{val}")
        weighted = sum(min_scores[d] * WEIGHTS[d] for d in DOMAINS) / 100.0
        if weighted < limits["overall_min"]:
            errors.append(f"QA_WEIGHTED_FLOOR_FAILED:{weighted:.4f}")
        r_scores = receipt.get("scores")
        if not isinstance(r_scores, dict) or set(r_scores) != set(DOMAINS):
            errors.append("QA_RECEIPT_SCORES_NOT_EXACT_12")
        else:
            for dom in DOMAINS:
                item = r_scores[dom]
                got = item.get("score") if isinstance(item, dict) else None
                if got != min_scores[dom]:
                    errors.append(f"QA_RECEIPT_SCORE_NOT_CONSERVATIVE_MIN:{dom}")
                if isinstance(item, dict) and item.get("subject_digest") != subject_digest:
                    errors.append(f"QA_RECEIPT_SCORE_STALE:{dom}")
                if base is not None and isinstance(item, dict):
                    if not _ref_exists(base, item.get("evidence_path")):
                        errors.append(f"QA_RECEIPT_SCORE_EVIDENCE_MISSING:{dom}")
                    elif item.get("evidence_sha256") != sha256_file(base / item["evidence_path"]):
                        errors.append(f"QA_RECEIPT_SCORE_HASH_MISMATCH:{dom}")
        if receipt.get("discrepancy_review_ref") and base is not None:
            if not _ref_exists(base, receipt["discrepancy_review_ref"]):
                errors.append("QA_DISCREPANCY_REVIEW_MISSING")
        if receipt.get("unresolved_major_gaps") not in ([], None):
            errors.append("QA_UNRESOLVED_MAJOR_GAPS")
    return sorted(set(errors))


def classify_rca(
    *,
    changed_paths: list[str],
    requested_class: str,
    natural_first_observation: str = "UNVERIFIED",
    natural_raw_ref: str | None = None,
    control: dict[str, Any] | None = None,
    root: str | Path | None = None,
) -> dict[str, Any]:
    """Classify an incident and enforce Loop-B eligibility."""
    errors: list[str] = []
    if not isinstance(changed_paths, list) or not changed_paths:
        errors.append("RCA_CHANGED_PATHS_EMPTY")
        changed_paths = []
    clean_paths = [p for p in changed_paths if _safe_rel(p)]
    if len(clean_paths) != len(changed_paths):
        errors.append("RCA_CHANGED_PATHS_INVALID")
    game_only = bool(clean_paths) and all(p.startswith("games/") for p in clean_paths)
    shared = any(p.startswith(SHARED_PREFIXES) for p in clean_paths)
    core = any(p.startswith(CORE_PREFIXES) for p in clean_paths)
    allowed = {"B0_GAME_LOCAL_REPAIR", "B1_OWNER_CR", "B2_SHARED_ADAPTER_REPAIR",
               "B3_SHARED_ENGINE_REPAIR", "B4_PROVIDER_INVESTIGATION",
               "B5_AES_SERIES_PROPOSAL_HOLD", "B6_HOLD", "UNVERIFIED"}
    if requested_class not in allowed:
        errors.append(f"RCA_CLASS_INVALID:{requested_class}")
    if game_only and requested_class != "B0_GAME_LOCAL_REPAIR":
        errors.append("RCA_GAME_LOCAL_MUST_B0")
    if requested_class == "B0_GAME_LOCAL_REPAIR" and clean_paths and not any(p.startswith("games/") for p in clean_paths):
        errors.append("RCA_B0_REQUIRES_GAME_PATH")
    if requested_class in ("B2_SHARED_ADAPTER_REPAIR", "B3_SHARED_ENGINE_REPAIR"):
        if not shared:
            errors.append("RCA_SHARED_EVOLUTION_REQUIRES_SHARED_PATH")
        if requested_class == "B3_SHARED_ENGINE_REPAIR" and not core:
            errors.append("RCA_B3_REQUIRES_CORE_PATH")
        ctrl = control if isinstance(control, dict) else {}
        base = Path(root).resolve() if root is not None else None
        for key in ("candidate_ref", "admission_ref", "activation_ref", "resume_ref"):
            ref = ctrl.get(key)
            if not isinstance(ref, str) or not ref.strip():
                errors.append(f"RCA_LOOP_B_CONTROL_MISSING:{key}")
            elif base is not None and not _ref_exists(base, ref):
                errors.append(f"RCA_LOOP_B_CONTROL_REF_MISSING:{key}")
    if natural_first_observation not in ("CONFIRMED", "UNVERIFIED", "NOT_APPLICABLE", "SEPARATE_SYNTHETIC"):
        errors.append("RCA_NATURAL_PROVENANCE_INVALID")
    if natural_first_observation == "CONFIRMED":
        if not isinstance(natural_raw_ref, str) or not natural_raw_ref.strip():
            errors.append("RCA_NATURAL_RAW_MISSING")
        elif root is not None and not _ref_exists(Path(root).resolve(), natural_raw_ref):
            errors.append("RCA_NATURAL_RAW_REF_MISSING")
    loop_b_eligible = (
        requested_class in ("B2_SHARED_ADAPTER_REPAIR", "B3_SHARED_ENGINE_REPAIR")
        and not errors
        and shared
        and isinstance(control, dict)
        and all(isinstance(control.get(k), str) and control[k].strip() for k in (
            "candidate_ref", "admission_ref", "activation_ref", "resume_ref"
        ))
    )
    return {
        "ok": not errors,
        "classification": requested_class if not errors else "HOLD",
        "requested_class": requested_class,
        "changed_paths": clean_paths,
        "natural_first_observation": natural_first_observation,
        "engine_evolution_candidate_allowed": loop_b_eligible,
        "errors": sorted(set(errors)),
        "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
    }
