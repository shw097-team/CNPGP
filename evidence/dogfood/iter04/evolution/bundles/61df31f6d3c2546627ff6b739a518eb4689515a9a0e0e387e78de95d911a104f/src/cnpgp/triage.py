"""Blocker triage, stable failure signatures, and dedup."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from .canon import (
    CnpgpError,
    atomic_write_json,
    canonical_bytes,
    load_json,
    now_utc,
    object_digest,
    reject_unknown_fields,
    require_hex40,
    require_hex64,
    require_keys,
    safe_relpath,
    sha256_bytes,
)

CLASS_ROUTES = {
    "B0": ("GAME_LOCAL_REPAIR", False),
    "B1": ("OWNER_CR", False),
    "B2": ("ENGINE_EVOLUTION", True),
    "B3": ("ENGINE_EVOLUTION", True),
    "B4": ("PROVIDER_INVESTIGATION", False),
    "B5": ("AES_SERIES_PROPOSAL_HOLD", False),
    "B6": ("HOLD", False),
    "UNVERIFIED": ("READ_ONLY_INVESTIGATION", False),
}

CLASSES = set(CLASS_ROUTES)
ALLOWED_BLOCKER_FIELDS = {
    "schema_version",
    "game_goal_ref",
    "game_goal_key",
    "game_goal_id",
    "task_ref",
    "plan_revision",
    "game_sha",
    "game_tree",
    "cnpgp_bundle_digest",
    "oracle_id",
    "subsystem",
    "invariant",
    "failure_class",
    "minimized_input_digest",
    "expected",
    "actual",
    "repro_ref",
    "evidence_refs",
    "failure_signature",
    "classification",
    "status",
    "checkpoint_ref",
    "label",
    "producer_ref",
    "created_at",
}


def _norm_text(value: Any, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise CnpgpError("TRIAGE_FIELD_INVALID", f"{label} must be non-empty text")
    return " ".join(value.strip().lower().split())


def failure_signature(
    oracle_id: str,
    subsystem: str,
    invariant: str,
    minimized_input_digest: str,
    failure_class: str,
) -> str:
    require_hex64(minimized_input_digest, "minimized_input_digest")
    payload = {
        "oracle_id": _norm_text(oracle_id, "oracle_id"),
        "subsystem": _norm_text(subsystem, "subsystem"),
        "invariant": _norm_text(invariant, "invariant"),
        "minimized_input_digest": minimized_input_digest,
        "failure_class": _norm_text(failure_class, "failure_class"),
    }
    return sha256_bytes(canonical_bytes(payload))


def triage_route(
    classification: str,
    *,
    causal_status: str | None = None,
    authorized: bool = False,
    has_evidence: bool = True,
) -> dict[str, Any]:
    if classification not in CLASSES:
        raise CnpgpError("TRIAGE_CLASS_INVALID", f"unknown class: {classification}")
    route, engine = CLASS_ROUTES[classification]
    allowed = bool(
        engine
        and causal_status == "CONFIRMED"
        and authorized is True
        and has_evidence is True
    )
    reasons: list[str] = []
    if classification not in ("B2", "B3"):
        reasons.append("NOT_ENGINE_CLASS")
    if causal_status != "CONFIRMED":
        reasons.append("CAUSAL_STATUS_NOT_CONFIRMED")
    if authorized is not True:
        reasons.append("NO_ENGINE_CHANGE_AUTHORITY")
    if has_evidence is not True:
        reasons.append("NO_PROVENANCE_EVIDENCE")
    return {
        "ok": True,
        "classification": classification,
        "route": route,
        "engineEvolutionCandidateAllowed": allowed,
        "reasons": reasons if not allowed else [],
        "limitations": [
            "Classification is not root-cause proof; confirmed causality requires ruling out alternatives."
        ],
    }


def record_blocker(payload: dict[str, Any], store_dir: str | Path) -> dict[str, Any]:
    if not isinstance(payload, dict):
        raise CnpgpError("BLOCKER_INVALID", "blocker payload must be object")
    reject_unknown_fields(payload, ALLOWED_BLOCKER_FIELDS, "blocker")
    required = (
        "game_goal_ref",
        "game_goal_key",
        "task_ref",
        "plan_revision",
        "game_sha",
        "game_tree",
        "cnpgp_bundle_digest",
        "oracle_id",
        "subsystem",
        "invariant",
        "failure_class",
        "minimized_input_digest",
        "expected",
        "actual",
        "repro_ref",
        "evidence_refs",
        "classification",
    )
    require_keys(payload, required, "blocker")
    require_hex64(payload["game_goal_key"], "game_goal_key")
    require_hex40(payload["game_sha"], "game_sha")
    require_hex40(payload["game_tree"], "game_tree")
    require_hex64(payload["cnpgp_bundle_digest"], "cnpgp_bundle_digest")
    require_hex64(payload["minimized_input_digest"], "minimized_input_digest")
    if payload["classification"] not in CLASSES:
        raise CnpgpError("TRIAGE_CLASS_INVALID", payload["classification"])
    plan_rev = payload["plan_revision"]
    if isinstance(plan_rev, bool) or not isinstance(plan_rev, int) or plan_rev < 1:
        raise CnpgpError("BLOCKER_PLAN_REVISION_INVALID", "plan_revision must be positive int")
    safe_relpath(payload["repro_ref"])
    refs = payload["evidence_refs"]
    if not isinstance(refs, list) or not refs:
        raise CnpgpError("BLOCKER_EVIDENCE_MISSING", "evidence_refs must be non-empty list")
    for ref in refs:
        safe_relpath(ref)

    signature = failure_signature(
        payload["oracle_id"],
        payload["subsystem"],
        payload["invariant"],
        payload["minimized_input_digest"],
        payload["failure_class"],
    )
    supplied = payload.get("failure_signature")
    if supplied is not None and supplied != signature:
        raise CnpgpError("SIGNATURE_MISMATCH", "supplied failure_signature does not match canonical fields")

    store = Path(store_dir)
    objects = store / "objects"
    objects.mkdir(parents=True, exist_ok=True)
    target = objects / f"{signature}.json"
    if target.exists():
        existing = load_json(target)
        return {
            "ok": True,
            "duplicate": True,
            "blocker_id": existing["blocker_id"],
            "failure_signature": signature,
            "record": existing,
            "path": str(target),
        }

    blocker_id = f"BLK-{signature[:16]}"
    record = dict(payload)
    record.update(
        {
            "schema_version": 1,
            "kind": "CNPGP_BLOCKER",
            "blocker_id": blocker_id,
            "failure_signature": signature,
            "status": "TRIAGED",
            "checkpoint_ref": record.get("checkpoint_ref"),
            "producer_ref": record.get("producer_ref", "main"),
            "created_at": record.get("created_at", now_utc()),
        }
    )
    record["payload_digest"] = object_digest(record, exclude=("payload_digest",))
    atomic_write_json(target, record)
    return {
        "ok": True,
        "duplicate": False,
        "blocker_id": blocker_id,
        "failure_signature": signature,
        "record": record,
        "path": str(target),
    }


def load_blocker(path: str | Path) -> dict[str, Any]:
    record = load_json(path)
    if not isinstance(record, dict) or record.get("kind") != "CNPGP_BLOCKER":
        raise CnpgpError("BLOCKER_INVALID", "wrong record kind")
    expected = object_digest(record, exclude=("payload_digest",))
    if record.get("payload_digest") != expected:
        raise CnpgpError("BLOCKER_TAMPER", "payload_digest mismatch")
    return record

