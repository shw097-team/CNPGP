"""Verified Experience Registry: only approved, scoped knowledge is reusable."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from .canon import (
    CnpgpError,
    atomic_write_json,
    load_json,
    now_utc,
    object_digest,
    require_hex64,
    require_keys,
    safe_relpath,
)

LIFECYCLE = (
    "OBSERVED",
    "REPRODUCED",
    "VERIFIED",
    "DOCUMENTED",
    "SKILLIZED",
    "COMPILED",
    "ADAPTER",
    "AUTHORIZED",
    "PINNED",
)
TERMINAL = {"REJECTED", "ROLLBACK", "REVOKED"}


def _refs(value: Any, label: str, *, allow_empty: bool = False) -> list[str]:
    if not isinstance(value, list):
        raise CnpgpError("EXPERIENCE_FIELD_INVALID", f"{label} must be list")
    if not allow_empty and not value:
        raise CnpgpError("EXPERIENCE_FIELD_INVALID", f"{label} must be non-empty")
    out = [safe_relpath(item) for item in value]
    if len(set(out)) != len(out):
        raise CnpgpError("EXPERIENCE_FIELD_DUPLICATE", f"{label} has duplicates")
    return out


def register_experience(payload: dict[str, Any], root: str | Path) -> dict[str, Any]:
    if not isinstance(payload, dict):
        raise CnpgpError("EXPERIENCE_INVALID", "payload must be object")
    required = (
        "failure_signature",
        "title",
        "summary",
        "version",
        "scope_games",
        "capabilities",
        "producer_ref",
        "minimum_fix_ref",
        "reproduce_ref",
        "causal_ref",
        "regression_refs",
        "negative_refs",
        "contraindications",
    )
    require_keys(payload, required, "experience")
    require_hex64(payload["failure_signature"], "failure_signature")
    safe_relpath(payload["minimum_fix_ref"])
    safe_relpath(payload["reproduce_ref"])
    safe_relpath(payload["causal_ref"])
    _refs(payload["regression_refs"], "regression_refs")
    _refs(payload["negative_refs"], "negative_refs")
    for key in ("scope_games", "capabilities"):
        if not isinstance(payload[key], list) or not payload[key] or any(not isinstance(x, str) or not x for x in payload[key]):
            raise CnpgpError("EXPERIENCE_FIELD_INVALID", f"{key} must be non-empty strings")
    if not isinstance(payload["contraindications"], list):
        raise CnpgpError("EXPERIENCE_FIELD_INVALID", "contraindications must be list")

    base = {
        "schema_version": 1,
        "kind": "CNPGP_EXPERIENCE",
        "failure_signature": payload["failure_signature"],
        "title": payload["title"],
        "summary": payload["summary"],
        "version": payload["version"],
        "scope_games": payload["scope_games"],
        "capabilities": payload["capabilities"],
        "producer_ref": payload["producer_ref"],
        "minimum_fix_ref": safe_relpath(payload["minimum_fix_ref"]),
        "reproduce_ref": safe_relpath(payload["reproduce_ref"]),
        "causal_ref": safe_relpath(payload["causal_ref"]),
        "regression_refs": _refs(payload["regression_refs"], "regression_refs"),
        "negative_refs": _refs(payload["negative_refs"], "negative_refs"),
        "contraindications": payload["contraindications"],
        "status": "OBSERVED",
        "lifecycle": ["OBSERVED"],
        "transitions": [],
        "revoked": False,
        "created_at": now_utc(),
    }
    digest = object_digest(base, exclude=("experience_id", "experience_digest"))
    base["experience_id"] = f"EXP-{digest[:16]}"
    base["experience_digest"] = object_digest(base, exclude=("experience_digest",))
    target = Path(root) / "experience" / f"{base['experience_id']}.json"
    atomic_write_json(target, base)
    return base


def load_experience(path: str | Path) -> dict[str, Any]:
    record = load_json(path)
    if not isinstance(record, dict) or record.get("kind") != "CNPGP_EXPERIENCE":
        raise CnpgpError("EXPERIENCE_INVALID", "wrong experience kind")
    if record.get("experience_digest") != object_digest(record, exclude=("experience_digest",)):
        raise CnpgpError("EXPERIENCE_TAMPER", "experience digest mismatch")
    return record


def advance_experience(
    path: str | Path,
    *,
    to_status: str,
    actor_ref: str,
    evidence_ref: str,
) -> dict[str, Any]:
    record = load_experience(path)
    safe_relpath(evidence_ref)
    if not isinstance(actor_ref, str) or not actor_ref.strip():
        raise CnpgpError("EXPERIENCE_ACTOR_INVALID", "actor_ref required")
    previous = record["status"]
    if to_status in ("REJECTED", "ROLLBACK", "REVOKED"):
        record["status"] = to_status
        record["revoked"] = True
        record["lifecycle"].append(to_status)
        record["transitions"].append(
            {"from": previous, "to": to_status, "actor_ref": actor_ref, "evidence_ref": evidence_ref, "at": now_utc()}
        )
    else:
        if to_status not in LIFECYCLE:
            raise CnpgpError("EXPERIENCE_STATUS_INVALID", to_status)
        current = record["status"]
        if current not in LIFECYCLE:
            raise CnpgpError("EXPERIENCE_TERMINAL", current)
        expected_next = LIFECYCLE[LIFECYCLE.index(current) + 1] if LIFECYCLE.index(current) + 1 < len(LIFECYCLE) else None
        if to_status != expected_next:
            raise CnpgpError("EXPERIENCE_TRANSITION_INVALID", f"{current} -> {to_status}")
        if to_status in ("AUTHORIZED", "PINNED"):
            if actor_ref == record["producer_ref"]:
                raise CnpgpError("EXPERIENCE_SELF_APPROVAL_REJECTED", "producer cannot authorize own experience")
        record["status"] = to_status
        record["lifecycle"].append(to_status)
        record["transitions"].append(
            {"from": previous, "to": to_status, "actor_ref": actor_ref, "evidence_ref": evidence_ref, "at": now_utc()}
        )
        if to_status == "AUTHORIZED":
            record["authorized_by"] = actor_ref
            record["authorization_evidence_ref"] = evidence_ref
    record["experience_digest"] = object_digest(record, exclude=("experience_digest",))
    atomic_write_json(path, record)
    return record


def query_experience(
    root: str | Path,
    *,
    game: str,
    capability: str,
    version: str,
) -> dict[str, Any]:
    exp_dir = Path(root) / "experience"
    hits: list[dict[str, Any]] = []
    excluded = 0
    if exp_dir.exists():
        for path in sorted(exp_dir.glob("*.json")):
            record = load_experience(path)
            approved = record.get("status") in ("AUTHORIZED", "PINNED") and record.get("revoked") is False
            game_ok = game in record["scope_games"] or "*" in record["scope_games"]
            cap_ok = capability in record["capabilities"]
            version_ok = record["version"] == version or record["version"] == "*"
            if not (approved and game_ok and cap_ok and version_ok):
                excluded += 1
                continue
            hits.append(
                {
                    "experience_id": record["experience_id"],
                    "failure_signature": record["failure_signature"],
                    "title": record["title"],
                    "summary": record["summary"],
                    "version": record["version"],
                    "minimum_fix_ref": record["minimum_fix_ref"],
                    "contraindications": record["contraindications"],
                    "status": record["status"],
                }
            )
    return {
        "ok": True,
        "query": {"game": game, "capability": capability, "version": version},
        "hits": hits,
        "excluded": excluded,
        "limitations": ["Only AUTHORIZED/PINNED, non-revoked, scope/version-matching experiences are returned."],
    }

