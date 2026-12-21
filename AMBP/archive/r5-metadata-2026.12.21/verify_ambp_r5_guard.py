#!/usr/bin/env python3
"""Fail-closed local structural guards for CNPGP AMBP r5.

These checks are deterministic, stdlib-only auxiliaries.  They do not replace
AES/PA-ASES authority, host attestation, independent review, or formal
qualification.  They intentionally reject overclaims and stale/contradictory
evidence.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


ROOT_DEFAULT = Path(__file__).resolve().parents[1]
HEX64 = re.compile(r"^[0-9a-f]{64}$")
VALID_CLAIM_PREFIX = "TEST_ENV_ONLY"
VALID_DISPOSITIONS = {
    "PASS_LOCAL_STRUCTURAL_R5",
    "NOT_RUN",
    "HOLD",
    "HOLD_SEMANTIC_CHAIN",
    "PARTIAL",
}


class R5GuardError(ValueError):
    """Fail-closed validation error."""


def need(ok: bool, message: str) -> None:
    if not ok:
        raise R5GuardError(message)


def load_json_strict(path: str | Path) -> Any:
    def unique_pairs(items: list[tuple[str, Any]]) -> dict[str, Any]:
        out: dict[str, Any] = {}
        for key, value in items:
            if key in out:
                raise R5GuardError(f"duplicate JSON key: {key}")
            out[key] = value
        return out

    return json.loads(
        Path(path).read_text(encoding="utf-8"),
        object_pairs_hook=unique_pairs,
    )


def sha256_file(path: str | Path) -> str:
    import hashlib

    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _safe_rel(value: Any) -> bool:
    return (
        isinstance(value, str)
        and bool(value)
        and "\\" not in value
        and ":" not in value
        and not value.startswith("/")
        and all(part not in ("", ".", "..") for part in value.split("/"))
    )


def read_tsv(path: str | Path) -> tuple[list[str], list[dict[str, str]]]:
    p = Path(path)
    need(p.is_file(), f"missing TSV: {p}")
    lines = p.read_text(encoding="utf-8").splitlines()
    need(bool(lines), f"empty TSV: {p}")
    header = lines[0].split("\t")
    need(len(header) == len(set(header)), f"duplicate TSV header: {p}")
    rows: list[dict[str, str]] = []
    for index, line in enumerate(lines[1:], start=2):
        if not line.strip():
            continue
        cells = line.split("\t")
        need(len(cells) == len(header), f"bad TSV width {p}:{index}")
        rows.append(dict(zip(header, cells)))
    return header, rows


def _require_claim_ceiling(value: Any, label: str, errors: list[str]) -> None:
    if not isinstance(value, str) or VALID_CLAIM_PREFIX not in value:
        errors.append(f"{label}: invalid claim ceiling {value!r}")


def _require_existing_ref(root: Path, rel: Any, label: str, errors: list[str]) -> None:
    if not _safe_rel(rel):
        errors.append(f"{label}: unsafe evidence ref {rel!r}")
        return
    if not (root / rel).is_file():
        errors.append(f"{label}: missing evidence ref {rel}")


def validate_current_truth(root: str | Path = ROOT_DEFAULT) -> dict[str, Any]:
    root_path = Path(root).resolve()
    errors: list[str] = []
    status_path = root_path / "AMBP/current/current-status.json"
    try:
        status = load_json_strict(status_path)
    except Exception as exc:  # noqa: BLE001
        return {
            "ok": False,
            "status": "FAIL_CLOSED",
            "errors": [f"current-status: unreadable/invalid: {exc}"],
        }
    if not isinstance(status, dict):
        return {
            "ok": False,
            "status": "FAIL_CLOSED",
            "errors": ["current-status: root must be object"],
        }
    if status.get("kind") != "CNPGP_AMBP_CURRENT_STATUS":
        errors.append("current-status: wrong kind")
    if status.get("status") != "MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION":
        errors.append("current-status: status invalid")
    if status.get("scope_state") != "OPEN":
        errors.append("current-status: scope_state must be OPEN")
    _require_claim_ceiling(status.get("claim_scope"), "current-status.claim_scope", errors)
    if status.get("canonical_writer") != "main":
        errors.append("current-status: canonical_writer must be main")

    den = status.get("denominators") or {}
    # lifecycle
    _, life = read_tsv(root_path / "AMBP/current/lifecycle.tsv")
    expected_life = [f"{i:03d}" for i in range(1, 101)]
    if [row.get("lifecycle_id") for row in life] != expected_life:
        errors.append("current/lifecycle.tsv: must contain unique 001..100")
    for row in life:
        if not str(row.get("current_disposition") or "").strip():
            errors.append(f"current/lifecycle.tsv: empty disposition {row.get('lifecycle_id')}")
        _require_claim_ceiling(row.get("claim_ceiling"), f"lifecycle {row.get('lifecycle_id')}", errors)
        _require_existing_ref(root_path, row.get("evidence_ref"), f"lifecycle {row.get('lifecycle_id')}", errors)

    # upgrade cases
    _, cases = read_tsv(root_path / "AMBP/current/upgrade-cases.tsv")
    expected_cases = [f"U-T{i:02d}" for i in range(1, 34)]
    if [row.get("case_id") for row in cases] != expected_cases:
        errors.append("current/upgrade-cases.tsv: must contain unique U-T01..U-T33")
    for row in cases:
        if not str(row.get("current_disposition") or "").strip():
            errors.append(f"current/upgrade-cases.tsv: empty disposition {row.get('case_id')}")
        _require_claim_ceiling(
            row.get("claim_ceiling"), f"upgrade case {row.get('case_id')}", errors
        )
        _require_existing_ref(
            root_path, row.get("evidence_ref"), f"upgrade case {row.get('case_id')}", errors
        )

    # PDQS
    _, pdqs = read_tsv(root_path / "AMBP/current/pdqs.tsv")
    expected_pdqs = [f"Q{d:02d}.{i}" for d in range(1, 13) for i in range(1, 6)]
    if [row.get("case_id") for row in pdqs] != expected_pdqs:
        errors.append("current/pdqs.tsv: must contain unique Q01.1..Q12.5")
    if any(row.get("current_disposition") != "HOLD_SEMANTIC_CHAIN" for row in pdqs):
        errors.append("current/pdqs.tsv: all rows must remain HOLD_SEMANTIC_CHAIN until receipts are coherent")
    for row in pdqs:
        _require_claim_ceiling(row.get("claim_ceiling"), f"pdqs {row.get('case_id')}", errors)
        _require_existing_ref(root_path, row.get("evidence_ref"), f"pdqs {row.get('case_id')}", errors)
        _require_existing_ref(
            root_path, row.get("semantic_audit_ref"), f"pdqs semantic {row.get('case_id')}", errors
        )

    # hard gates
    _, gates = read_tsv(root_path / "AMBP/current/hard-gates.tsv")
    expected_gates = [f"HG{i:02d}" for i in range(1, 16)]
    if [row.get("gate_id") for row in gates] != expected_gates:
        errors.append("current/hard-gates.tsv: must contain unique HG01..HG15")
    if any(row.get("current_disposition") != "HOLD_SEMANTIC_CHAIN" for row in gates):
        errors.append("current/hard-gates.tsv: all rows must remain HOLD_SEMANTIC_CHAIN")
    for row in gates:
        _require_claim_ceiling(row.get("claim_ceiling"), f"gate {row.get('gate_id')}", errors)
        _require_existing_ref(root_path, row.get("evidence_ref"), f"gate {row.get('gate_id')}", errors)
        _require_existing_ref(
            root_path, row.get("semantic_audit_ref"), f"gate semantic {row.get('gate_id')}", errors
        )

    # counts vs current status
    expected_counts = {
        "lifecycle": 100,
        "upgrade_cases": 33,
        "pdqs": 60,
        "hard_gates": 15,
    }
    for key, count in expected_counts.items():
        block = den.get(key) or {}
        if block.get("current_rows") != count or block.get("baseline_rows") != count:
            errors.append(f"current-status: {key} baseline/current row count mismatch")
    for key in ("lifecycle", "upgrade_cases", "pdqs", "hard_gates"):
        if (den.get(key) or {}).get("complete") is True or (den.get(key) or {}).get("complete_all_100") is True:
            errors.append(f"current-status: {key} cannot claim completion")

    # semantic audit must agree with current status
    audit_path = root_path / "AMBP/r5/semantic-audit.json"
    try:
        audit = load_json_strict(audit_path)
    except Exception as exc:  # noqa: BLE001
        errors.append(f"semantic-audit: unreadable/invalid: {exc}")
        audit = {}
    pdqs_block = den.get("pdqs") or {}
    if (pdqs_block.get("current_disposition") != "HOLD_SEMANTIC_CHAIN"
            or audit.get("result") != "FAIL_CLOSED_HOLDS_RECORDED"):
        errors.append("semantic-audit: PDQS semantic chain must be recorded as HOLD")
    if (audit.get("pdqs") or {}).get("pass_verdict_with_nonpass_execution_evidence") != pdqs_block.get(
        "pass_verdict_with_nonpass_evidence"
    ):
        errors.append("semantic-audit: pass mismatch count differs from current-status")
    if (audit.get("rca") or {}).get("required_classification") != "B0_GAME_LOCAL_REPAIR":
        errors.append("semantic-audit: tutorial RCA must be game-local B0")

    return {
        "ok": not errors,
        "status": "STRUCTURAL_PASS_ONLY" if not errors else "FAIL_CLOSED",
        "errors": sorted(set(errors)),
        "checks": {
            "lifecycle_rows": len(life),
            "upgrade_case_rows": len(cases),
            "pdqs_rows": len(pdqs),
            "hard_gate_rows": len(gates),
            "pdqs_pass_mismatches": (audit.get("pdqs") or {}).get(
                "pass_verdict_with_nonpass_execution_evidence"
            ),
            "claim_ceiling": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
        },
    }


def qa_semantic_errors(
    root: str | Path,
    *,
    receipt_rel: str = "evidence/windforge/pdqs-receipt.json",
    prereg_rel: str = "evidence/windforge/pdqs/preregistered-case-set.json",
) -> list[str]:
    """Return every contradiction in the PDQS receipt -> evidence chain."""
    root_path = Path(root).resolve()
    errors: list[str] = []
    try:
        receipt = load_json_strict(root_path / receipt_rel)
        prereg = load_json_strict(root_path / prereg_rel)
    except Exception as exc:  # noqa: BLE001
        return [f"QA_EVIDENCE_UNREADABLE:{exc}"]

    criteria = receipt.get("criteria")
    if not isinstance(criteria, list):
        return ["QA_RECEIPT_CRITERIA_NOT_LIST"]
    expected_ids = [f"Q{d:02d}.{i}" for d in range(1, 13) for i in range(1, 6)]
    ids = [c.get("id") for c in criteria if isinstance(c, dict)]
    if ids != expected_ids:
        errors.append("QA_RECEIPT_CRITERIA_EXACT_SET_INVALID")

    prereg_gates = {
        g.get("gate_id"): g
        for g in (prereg.get("hard_gates") or [])
        if isinstance(g, dict)
    }
    gates = receipt.get("hard_gates")
    if not isinstance(gates, list) or len(gates) != 15:
        errors.append("QA_RECEIPT_HARD_GATES_NOT_15")
        gates = gates if isinstance(gates, list) else []

    domains: dict[str, dict[str, dict[str, Any]]] = {}
    for crit in criteria:
        if not isinstance(crit, dict):
            errors.append("QA_RECEIPT_CRITERION_NOT_OBJECT")
            continue
        cid = str(crit.get("id"))
        verdict = crit.get("verdict")
        rel = crit.get("evidence_path")
        if verdict not in ("PASS", "FAIL", "N/A"):
            errors.append(f"QA_VERDICT_INVALID:{cid}:{verdict}")
            continue
        if not _safe_rel(rel):
            errors.append(f"QA_EVIDENCE_PATH_INVALID:{cid}:{rel}")
            continue
        if rel not in domains:
            try:
                domain = load_json_strict(root_path / rel)
            except Exception as exc:  # noqa: BLE001
                errors.append(f"QA_EVIDENCE_UNREADABLE:{cid}:{exc}")
                domains[rel] = {}
                continue
            domains[rel] = {
                str(item.get("case_id")): item
                for item in domain.get("criteria", [])
                if isinstance(item, dict)
            }
        ev = domains[rel].get(cid)
        if ev is None:
            errors.append(f"QA_CRITERION_MISSING_IN_EVIDENCE:{cid}")
            continue
        execution_state = ev.get("execution_status")
        if verdict == "PASS" and execution_state != "PASS":
            errors.append(
                f"PDQS_EXECUTION_NOT_PASS:{cid}:receipt=PASS:evidence={execution_state}"
            )
        if verdict == "N/A":
            if not (
                crit.get("preregistered_na") is True
                and isinstance(crit.get("na_reason"), str)
                and crit.get("na_reason").strip()
                and isinstance(crit.get("na_authority_ref"), str)
                and (root_path / crit["na_authority_ref"]).exists()
            ):
                errors.append(f"PDQS_NA_NOT_PREREGISTERED:{cid}")
            elif execution_state not in ("N/A", "NOT_APPLICABLE", "NOT_RUN"):
                errors.append(f"PDQS_NA_EVIDENCE_STATUS_UNEXPECTED:{cid}:{execution_state}")
        if execution_state not in ("PASS", "N/A", "NOT_RUN", "NOT_APPLICABLE"):
            errors.append(f"PDQS_EXECUTION_STATUS_INVALID:{cid}:{execution_state}")

    for gate in gates:
        if not isinstance(gate, dict):
            errors.append("QA_GATE_NOT_OBJECT")
            continue
        gid = str(gate.get("id"))
        if gate.get("verdict") == "PASS":
            prereg_gate = prereg_gates.get(gid) or {}
            if prereg_gate.get("execution_status") != "PASS":
                errors.append(
                    f"PDQS_GATE_WITHOUT_EXECUTION_PASS:{gid}:receipt=PASS:"
                    f"prereg={prereg_gate.get('execution_status')}"
                )
        elif gate.get("verdict") != "FAIL":
            errors.append(f"QA_GATE_VERDICT_INVALID:{gid}:{gate.get('verdict')}")

    # Reviewer arms, conservative lower score and discrepancy evidence.
    refunds = receipt.get("review_refs")
    if not isinstance(refunds, list) or len(refunds) != 2:
        errors.append("QA_REVIEW_REFS_NOT_TWO")
        refunds = []
    names = [r.get("reviewer_ref") for r in refunds if isinstance(r, dict)]
    if len(set(names)) != 2:
        errors.append("QA_REVIEWERS_NOT_DISTINCT")
    if receipt.get("maker_ref") in names:
        errors.append("QA_MAKER_SELF_REVIEW")
    scores_by_domain: list[dict[str, float]] = []
    for review in refunds:
        if not isinstance(review, dict):
            errors.append("QA_REVIEW_REF_NOT_OBJECT")
            continue
        if review.get("independent_from_maker") is not True:
            errors.append("QA_REVIEW_NOT_DECLARED_INDEPENDENT")
        arm = review.get("scores") or {}
        if set(arm) != {f"Q{d:02d}" for d in range(1, 13)}:
            errors.append("QA_REVIEW_DOMAIN_NOT_EXACT_12")
            continue
        vals: dict[str, float] = {}
        for key, val in arm.items():
            if type(val) not in (int, float):
                errors.append(f"QA_REVIEW_SCORE_INVALID:{key}")
                break
            vals[key] = float(val)
        if len(vals) == 12:
            scores_by_domain.append(vals)
    if len(scores_by_domain) == 2:
        declared = receipt.get("scores") or {}
        if set(declared) != {f"Q{d:02d}" for d in range(1, 13)}:
            errors.append("QA_SCORES_NOT_EXACT_12")
        else:
            for key in scores_by_domain[0]:
                want = min(scores_by_domain[0][key], scores_by_domain[1][key])
                got = (declared.get(key) or {}).get("score")
                if got != want:
                    errors.append(f"QA_SCORE_NOT_CONSERVATIVE_MIN:{key}")
                if abs(scores_by_domain[0][key] - scores_by_domain[1][key]) > 10:
                    ref = receipt.get("discrepancy_review_ref")
                    if not isinstance(ref, str) or not (root_path / ref).exists():
                        errors.append(f"QA_DISCREPANCY_REF_MISSING:{key}")
    return sorted(set(errors))


def current_repo_qa_is_hold(root: str | Path = ROOT_DEFAULT) -> dict[str, Any]:
    root_path = Path(root).resolve()
    errors = qa_semantic_errors(root_path)
    audit_path = root_path / "AMBP/r5/semantic-audit.json"
    audit = load_json_strict(audit_path) if audit_path.is_file() else {}
    pass_mismatch_count = sum(1 for e in errors if e.startswith("PDQS_EXECUTION_NOT_PASS:"))
    gate_mismatch_count = sum(1 for e in errors if e.startswith("PDQS_GATE_WITHOUT_EXECUTION_PASS:"))
    matches = (
        pass_mismatch_count == 55
        and gate_mismatch_count == 15
        and (audit.get("pdqs") or {}).get("pass_verdict_with_nonpass_execution_evidence") == 55
        and (audit.get("pdqs") or {}).get("semantic_chain_status") == "HOLD_SEMANTIC_CHAIN"
    )
    return {
        "ok": matches,
        "status": "HOLD_SEMANTIC_CHAIN_CONFIRMED" if matches else "FAIL_CLOSED",
        "errors": [] if matches else errors[:20] + ([] if matches else ["QA_HOLD_STATE_NOT_RECORDED"]),
        "semantic_error_count": len(errors),
        "pass_mismatch_count": pass_mismatch_count,
        "gate_mismatch_count": gate_mismatch_count,
        "receipt_must_not_claim_verified": True,
    }


def validate_qa_fixture_consistency(receipt_path: str | Path, prereg_path: str | Path, root: str | Path) -> list[str]:
    """Public helper for tests/verifier: validate arbitrary receipt/prereg paths."""
    root_path = Path(root).resolve()
    try:
        receipt = load_json_strict(receipt_path)
        prereg = load_json_strict(prereg_path)
        criteria = receipt.get("criteria")
        if not isinstance(criteria, list) or len(criteria) != 60:
            return ["QA_FIXTURE_CRITERIA_NOT_60"]
        prereg_gates = {g.get("gate_id"): g for g in prereg.get("hard_gates", [])}
        errors: list[str] = []
        cached: dict[str, dict[str, dict[str, Any]]] = {}
        for crit in criteria:
            rel = crit.get("evidence_path")
            if not _safe_rel(rel):
                errors.append(f"QA_FIXTURE_PATH_INVALID:{crit.get('id')}")
                continue
            if rel not in cached:
                domain = load_json_strict(root_path / rel)
                cached[rel] = {str(x.get("case_id")): x for x in domain.get("criteria", [])}
            ev = cached[rel].get(str(crit.get("id")))
            if ev is None:
                errors.append(f"QA_FIXTURE_EVIDENCE_MISSING:{crit.get('id')}")
                continue
            if crit.get("verdict") == "PASS" and ev.get("execution_status") != "PASS":
                errors.append(f"PDQS_EXECUTION_NOT_PASS:{crit.get('id')}")
            if crit.get("verdict") == "N/A" and crit.get("preregistered_na") is not True:
                errors.append(f"PDQS_NA_NOT_PREREGISTERED:{crit.get('id')}")
        for gate in receipt.get("hard_gates", []):
            if gate.get("verdict") == "PASS":
                pg = prereg_gates.get(gate.get("id")) or {}
                if pg.get("execution_status") != "PASS":
                    errors.append(f"PDQS_GATE_WITHOUT_EXECUTION_PASS:{gate.get('id')}")
        return sorted(set(errors))
    except Exception as exc:  # noqa: BLE001
        return [f"QA_FIXTURE_UNREADABLE:{exc}"]


def rca_classification_errors(
    *,
    classification: str,
    changed_paths: list[str],
    natural_first_observation: str = "UNVERIFIED",
    natural_raw_ref: str | None = None,
    control: dict[str, Any] | None = None,
    root: str | Path | None = None,
) -> list[str]:
    errors: list[str] = []
    if not changed_paths:
        return ["RCA_CHANGED_PATHS_EMPTY"]
    shared = any(
        path.startswith("src/cnpgp/") or path.startswith("adapters/")
        for path in changed_paths
    )
    game_only = all(path.startswith("games/") for path in changed_paths)
    if classification in ("B2_SHARED_ADAPTER_REPAIR", "B3_SHARED_ENGINE_REPAIR"):
        if not shared:
            errors.append("RCA_ENGINE_EVOLUTION_REQUIRES_SHARED_PATH")
        ctrl = control or {}
        for key in ("candidate_ref", "admission_ref", "activation_ref", "resume_ref"):
            if not isinstance(ctrl.get(key), str) or not ctrl[key].strip():
                errors.append(f"RCA_LOOP_B_CONTROL_MISSING:{key}")
        if natural_first_observation == "CONFIRMED" and not natural_raw_ref:
            errors.append("RCA_NATURAL_RAW_MISSING")
    elif classification == "B0_GAME_LOCAL_REPAIR":
        if game_only is False and not any(path.startswith("games/") for path in changed_paths):
            errors.append("RCA_B0_REQUIRES_GAME_PATH")
    elif classification in ("B1_OWNER_CR", "B4_PROVIDER_INVESTIGATION", "B5_AES_SERIES_PROPOSAL_HOLD", "B6_HOLD", "UNVERIFIED"):
        if game_only:
            errors.append("RCA_GAME_LOCAL_CANNOT_BE_ROUTED_TO_NON_B0")
    else:
        errors.append(f"RCA_CLASS_INVALID:{classification}")
    if natural_first_observation == "CONFIRMED":
        if not natural_raw_ref:
            errors.append("RCA_NATURAL_RAW_MISSING")
        elif root is not None and not (Path(root) / natural_raw_ref).is_file():
            errors.append("RCA_NATURAL_RAW_MISSING")
    elif natural_first_observation not in ("UNVERIFIED", "NOT_APPLICABLE", "SEPARATE_SYNTHETIC"):
        errors.append(f"RCA_NATURAL_PROVENANCE_INVALID:{natural_first_observation}")
    return sorted(set(errors))


def current_rca_audit(root: str | Path = ROOT_DEFAULT) -> dict[str, Any]:
    root_path = Path(root).resolve()
    raw = load_json_strict(root_path / "evidence/dogfood/fullstack/rca-tutorial-input.json")
    errs = rca_classification_errors(
        classification=str(raw.get("classification")),
        changed_paths=["games/windforge-expedition/scripts/main.gd"],
        natural_first_observation="UNVERIFIED",
        natural_raw_ref=None,
        root=root_path,
    )
    return {
        "ok": bool(errs),
        "status": "MISCLASSIFIED_GAME_LOCAL_RECORDED" if errs else "NO_DEFECT_DETECTED",
        "errors": errs,
        "recorded_classification": raw.get("classification"),
        "required_classification": "B0_GAME_LOCAL_REPAIR",
        "natural_first_observation": "UNVERIFIED",
    }


def _path_covered(path: str, scope: list[str]) -> bool:
    return any(path == prefix or path.startswith(prefix.rstrip("/") + "/") for prefix in scope)


def per_wp_control_errors(record: dict[str, Any], *, now: float) -> list[str]:
    errors: list[str] = []
    required = (
        "mission_id", "task_id", "ticket_task_id", "ticket_lane_id", "lane_id",
        "grant_task_id", "grant_lane_id", "ticket_id", "grant_id", "grant_state",
        "verify_grant_result", "mode", "allowed_write_scope", "requested_write_scope",
        "expires_at", "replay",
    )
    for key in required:
        if key not in record:
            errors.append(f"PER_WP_FIELD_MISSING:{key}")
    if errors:
        return errors
    if record["ticket_task_id"] != record["task_id"] or record["grant_task_id"] != record["task_id"]:
        errors.append("PER_WP_TASK_MISMATCH")
    if record["ticket_lane_id"] != record["lane_id"] or record["grant_lane_id"] != record["lane_id"]:
        errors.append("PER_WP_LANE_MISMATCH")
    if record["grant_state"] != "ACTIVE":
        errors.append("PER_WP_GRANT_NOT_ACTIVE")
    if record["verify_grant_result"] != "ALLOW":
        errors.append("PER_WP_GRANT_NOT_ALLOWED")
    if record["replay"] is not False:
        errors.append("PER_WP_TICKET_REPLAYED")
    if type(record["expires_at"]) not in (int, float) or record["expires_at"] <= now:
        errors.append("PER_WP_GRANT_EXPIRED")
    if record["mode"] not in ("M1", "M2", "M3", "M4"):
        errors.append("PER_WP_MODE_INVALID")
    allowed = record["allowed_write_scope"]
    requested = record["requested_write_scope"]
    if not isinstance(allowed, list) or not allowed or not isinstance(requested, list) or not requested:
        errors.append("PER_WP_SCOPE_EMPTY")
    else:
        for path in requested:
            if not _safe_rel(path):
                errors.append(f"PER_WP_SCOPE_UNSAFE:{path}")
            elif not _path_covered(path, [str(x) for x in allowed]):
                errors.append(f"PER_WP_SCOPE_OUTSIDE_GRANT:{path}")
    return sorted(set(errors))


def tool_coverage_errors(root: str | Path = ROOT_DEFAULT) -> dict[str, Any]:
    root_path = Path(root).resolve()
    errors: list[str] = []
    cov = load_json_strict(root_path / "AMBP/r5/tool-coverage.json")
    registry = load_json_strict(root_path / "stack/provider-registry.json")
    lock = load_json_strict(root_path / "stack/toolchain.lock.json")
    install = load_json_strict(root_path / "evidence/toolchain-install/result.json")
    if cov.get("matrix_rows") != 346:
        errors.append("TOOL_MATRIX_ROWS_NOT_346")
    if cov.get("normalized_provider_names") != 267:
        errors.append("TOOL_NORMALIZED_PROVIDER_NAMES_NOT_267")
    counts = registry.get("counts") or {}
    for key, want in (
        ("unique_provider_names", 267),
        ("selected", 12),
        ("named", 255),
        ("qualified", 0),
        ("active_new", 0),
    ):
        if counts.get(key) != want:
            errors.append(f"TOOL_REGISTRY_{key.upper()}_MISMATCH")
    if lock.get("formalAdmission") is not False:
        errors.append("TOOL_LOCK_FORMAL_ADMISSION_MUST_BE_FALSE")
    if cov.get("lock_formal_admission") is not False:
        errors.append("TOOL_COVERAGE_LOCK_FORMAL_ADMISSION_MISMATCH")
    tools = install.get("tools") or {}
    verified = sum(1 for x in tools.values() if str(x.get("status", "")).startswith("VERIFIED"))
    gated = sum(1 for x in tools.values() if x.get("status") == "DO_NOT_INSTALL_GATED_OFF")
    if len(tools) != 16 or verified != 15 or gated != 1:
        errors.append("TOOL_LOCAL_REALIZATION_COUNTS_MISMATCH")
    anti = cov.get("anti_downgrade") or {}
    if any(
        anti.get(key) is not want
        for key, want in (
            ("selected_is_installed", False),
            ("installed_is_qualified", False),
            ("qualified_is_active", False),
            ("zero_hash_qualified_allowed", False),
            ("directory_schema_digest_allowed", False),
            ("latest_or_unresolved_version_allowed", False),
            ("requires_exact_pin", True),
            ("requires_license_and_rights", True),
            ("requires_positive_and_negative_smoke", True),
            ("requires_rollback_LKG", True),
            ("requires_ttl_and_grant", True),
        )
    ):
        errors.append("TOOL_ANTI_DOWNGRADE_CONTRACT_INVALID")
    return {
        "ok": not errors,
        "status": "STRUCTURAL_PASS_ONLY" if not errors else "FAIL_CLOSED",
        "errors": errors,
        "counts": {
            "matrix_rows": cov.get("matrix_rows"),
            "normalized_provider_names": cov.get("normalized_provider_names"),
            "registry": counts,
            "local_tools": len(tools),
            "local_tools_verified": verified,
            "local_tools_gated_off": gated,
        },
    }


def sbb_decision_errors(decision: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    required = (
        "decision_id", "work_package_id", "requirement_refs", "decision",
        "research_depth", "candidates", "selected", "rights", "provider_state",
    )
    for key in required:
        if key not in decision:
            errors.append(f"SBB_FIELD_MISSING:{key}")
    if errors:
        return errors
    if decision["decision"] not in ("Reuse", "Adapt", "Build Delta", "Defer", "Reject"):
        errors.append("SBB_DECISION_INVALID")
    if decision["research_depth"] not in ("R0", "R1", "R2", "R3"):
        errors.append("SBB_DEPTH_INVALID")
    if not isinstance(decision["candidates"], list) or not decision["candidates"]:
        errors.append("SBB_CANDIDATES_EMPTY")
    if decision["decision"] in ("Reuse", "Adapt") and decision["provider_state"] not in ("Qualified", "Active"):
        errors.append("SBB_SELECTED_PROVIDER_NOT_QUALIFIED")
    selected = decision["selected"]
    if isinstance(selected, dict):
        version = selected.get("version")
        digest = selected.get("digest")
        schema = selected.get("schema_digest")
        if version in (None, "", "latest", "UNRESOLVED"):
            errors.append("SBB_PROVIDER_VERSION_UNRESOLVED")
        if not isinstance(digest, str) or not HEX64.match(digest) or set(digest) == {"0"}:
            errors.append("SBB_PROVIDER_ZERO_OR_INVALID_DIGEST")
        if not isinstance(schema, str) or not HEX64.match(schema):
            errors.append("SBB_PROVIDER_SCHEMA_DIGEST_INVALID")
    rights = decision["rights"]
    if not isinstance(rights, dict) or rights.get("license") in (None, "", "UNKNOWN"):
        errors.append("SBB_PROVIDER_RIGHTS_UNKNOWN")
    return sorted(set(errors))


def render_capture_errors(record: dict[str, Any], *, root: str | Path | None = None) -> list[str]:
    errors: list[str] = []
    required = (
        "subject_digest", "background_only", "foreground_window_used",
        "physical_input_used", "renderer", "draw_calls", "frame_refs",
        "audio_ref", "frame_time_ref", "process_audit_ref", "claim_ceiling",
    )
    for key in required:
        if key not in record:
            errors.append(f"RENDER_FIELD_MISSING:{key}")
    if errors:
        return errors
    if type(record["background_only"]) is not bool or record["background_only"] is not True:
        errors.append("RENDER_NOT_BACKGROUND_ONLY")
    if record["foreground_window_used"] is not False:
        errors.append("RENDER_FOREGROUND_WINDOW_USED")
    if record["physical_input_used"] is not False:
        errors.append("RENDER_PHYSICAL_INPUT_USED")
    renderer = str(record["renderer"]).casefold()
    if renderer in ("headless_dummy", "dummy", "blender_cycles", "offline_preview_only"):
        errors.append("RENDER_RENDERER_NOT_REAL_GAMEPLAY")
    if type(record["draw_calls"]) not in (int, float) or record["draw_calls"] <= 0:
        errors.append("RENDER_DRAW_CALLS_NOT_POSITIVE")
    if not isinstance(record["frame_refs"], list) or not record["frame_refs"]:
        errors.append("RENDER_FRAME_REFS_EMPTY")
    if record.get("offline_preview_only") is True:
        errors.append("RENDER_OFFLINE_PREVIEW_NOT_RUNTIME")
    if root is not None:
        for key in ("audio_ref", "frame_time_ref", "process_audit_ref"):
            rel = record.get(key)
            if not _safe_rel(rel) or not (Path(root) / rel).is_file():
                errors.append(f"RENDER_EVIDENCE_REF_MISSING:{key}")
        for rel in record.get("frame_refs", []):
            if not _safe_rel(rel) or not (Path(root) / rel).is_file():
                errors.append(f"RENDER_FRAME_REF_MISSING:{rel}")
    if VALID_CLAIM_PREFIX not in str(record.get("claim_ceiling")):
        errors.append("RENDER_CLAIM_CEILING_INVALID")
    return sorted(set(errors))


def dual_art_errors(record: dict[str, Any], *, root: str | Path | None = None) -> list[str]:
    errors: list[str] = []
    profiles = record.get("profiles")
    if not isinstance(profiles, dict) or set(profiles) != {"Painted Frontier", "Inked Myth"}:
        return ["ART_PROFILES_INVALID"]
    for name, prof in profiles.items():
        if not isinstance(prof, dict):
            errors.append(f"ART_PROFILE_NOT_OBJECT:{name}")
            continue
        for key in ("golden_refs", "anti_reference_refs", "layer_receipts"):
            if not prof.get(key):
                errors.append(f"ART_PROFILE_FIELD_MISSING:{name}:{key}")
        layers = prof.get("layer_receipts")
        if not isinstance(layers, dict) or set(layers) != {f"L{i}" for i in range(7)}:
            errors.append(f"ART_LAYER_EXACT_SET_INVALID:{name}")
            continue
        for layer, ref in layers.items():
            if not isinstance(ref, dict):
                errors.append(f"ART_LAYER_RECEIPT_NOT_OBJECT:{name}:{layer}")
                continue
            if not ref.get("frame_refs") or not ref.get("reviewer_ref"):
                errors.append(f"ART_LAYER_FRAME_OR_REVIEWER_MISSING:{name}:{layer}")
            if root is not None and not ref.get("frame_refs"):
                errors.append(f"ART_LAYER_FRAMES_MISSING:{name}:{layer}")
    return sorted(set(errors))


def unattended_policy_errors(policy: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    checks = (
        ("single_owner", True),
        ("single_canonical_writer", True),
        ("canonical_writer", "main"),
        ("new_scheduler", False),
        ("no_progress_detector", True),
        ("unknown_effect_policy", "RECONCILE_BEFORE_RETRY"),
        ("auto_publish", False),
    )
    for key, want in checks:
        if policy.get(key) != want:
            errors.append(f"UNATTENDED_POLICY_INVALID:{key}")
    limits = (
        ("max_strategies_per_root", 2),
        ("max_delivery_rounds", 3),
        ("max_engineering_iterations", 5),
        ("max_active_children", 3),
    )
    for key, cap in limits:
        value = policy.get(key)
        if type(value) is not int or not 1 <= value <= cap:
            errors.append(f"UNATTENDED_LIMIT_INVALID:{key}")
    if not isinstance(policy.get("owner_decision_request"), str) or not policy["owner_decision_request"].strip():
        errors.append("UNATTENDED_OWNER_REQUEST_MISSING")
    return sorted(set(errors))


def governance_budget_errors(doc: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    for key, want in (
        ("single_owner", True),
        ("canonical_writer", "main"),
        ("new_scheduler", False),
        ("second_task_store", False),
        ("second_canonical_writer", False),
        ("fourth_plugin", False),
        ("formal_qualification_claimed", False),
        ("host_attestation_claimed", False),
        ("optional_store_nonblocking", True),
        ("owner_decision_only_on_real_scope_change", True),
    ):
        if doc.get(key) != want:
            errors.append(f"GOVERNANCE_BUDGET_INVALID:{key}")
    return errors


def stack_binding_errors(root: str | Path = ROOT_DEFAULT) -> list[str]:
    root_path = Path(root).resolve()
    errors: list[str] = []
    binding = load_json_strict(root_path / "AMBP/r5/stack-binding.json")
    cur = binding.get("current") or {}
    if (cur.get("aes") or {}).get("version") != "0.9.0":
        errors.append("STACK_BINDING_AES_VERSION_MISMATCH")
    if (cur.get("aes") or {}).get("ambp_revision") != "2026.12.21-r10":
        errors.append("STACK_BINDING_AES_AMBP_MISMATCH")
    ckrs = cur.get("ckrs") or {}
    if ckrs.get("version") != "0.6.0" or ckrs.get("plugin_tree_sha256") != (
        "6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1"
    ):
        errors.append("STACK_BINDING_CKRS_TREE_MISMATCH")
    if cur.get("pa_blueprint_compiler") != "0.4.0" or cur.get("pa_fde_stack") != "0.2.0":
        errors.append("STACK_BINDING_COMPILER_OR_FDE_MISMATCH")
    if binding.get("binding_status") != "CURRENT_R5_BOUND_TO_AES_0_9_0_R10":
        errors.append("STACK_BINDING_STATUS_INVALID")
    doctor = root_path / "evidence/ambp-upgrade-r5/aes-v090-doctor.json"
    if not doctor.is_file():
        errors.append("STACK_BINDING_DOCTOR_RECEIPT_MISSING")
    else:
        d = load_json_strict(doctor)
        if d.get("ok") is not True:
            errors.append("STACK_BINDING_DOCTOR_NOT_OK")
        checks = d.get("checks") or {}
        if ((checks.get("version") or {}).get("version") != "0.9.0"
                or (checks.get("ckrs_live_binding") or {}).get("ok") is not True):
            errors.append("STACK_BINDING_DOCTOR_CONTENT_MISMATCH")
    ckrs_ver = root_path / "evidence/ambp-upgrade-r5/ckrs-v060-version.json"
    if not ckrs_ver.is_file():
        errors.append("STACK_BINDING_CKRS_VERSION_RECEIPT_MISSING")
    else:
        cv = load_json_strict(ckrs_ver)
        if cv.get("plugin_tree_sha256") != "6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1":
            errors.append("STACK_BINDING_CKRS_RECEIPT_TREE_MISMATCH")
    return errors


def all_errors(root: str | Path = ROOT_DEFAULT) -> dict[str, list[str]]:
    root_path = Path(root).resolve()
    out: dict[str, list[str]] = {}
    cur = validate_current_truth(root_path)
    out["current_truth"] = cur["errors"]
    qa_hold = current_repo_qa_is_hold(root_path)
    out["qa_semantic_hold"] = qa_hold["errors"]
    rca = current_rca_audit(root_path)
    out["rca_classification"] = [] if rca["ok"] else rca["errors"]
    out["tool_coverage"] = tool_coverage_errors(root_path)["errors"]
    for rel, fn in (
        ("AMBP/r5/unattended-policy.json", unattended_policy_errors),
        ("AMBP/r5/governance-budget.json", governance_budget_errors),
    ):
        try:
            out[rel] = fn(load_json_strict(root_path / rel))
        except Exception as exc:  # noqa: BLE001
            out[rel] = [f"unreadable/invalid: {exc}"]
    out["stack_binding"] = stack_binding_errors(root_path)
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=str(ROOT_DEFAULT))
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    sections = all_errors(root)
    errors = [f"{section}: {err}" for section, errs in sections.items() for err in errs]
    result = {
        "schema_version": 1,
        "kind": "CNPGP_AMBP_R5_GUARD",
        "status": "STRUCTURAL_PASS_ONLY" if not errors else "FAIL_CLOSED",
        "ok": not errors,
        "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
        "formal_qualification": False,
        "host_authenticity_verified": False,
        "errors": errors,
        "sections": sections,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
