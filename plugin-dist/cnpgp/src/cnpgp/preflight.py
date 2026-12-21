"""Fail-closed admission preflight, with explicit local-candidate boundary."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from .canon import CnpgpError, load_json, require_keys, safe_relpath

PROFILE_LIMIT_KEYS = ("wallSeconds", "costBudget", "maxRetries")
QUALITY_KEYS = ("rubricRef", "hardwareProfileRef", "requiredOracleIds", "requiredJourneys")
PROVIDER_REQUIRED = (
    "id",
    "version",
    "digest",
    "capabilities",
    "origin",
    "license",
    "schemaDigest",
    "smokeReceiptRef",
    "rollbackRef",
)
FORMAL_BLOCKERS = [
    "AES_HOST_ATTESTATION_NOT_PROVIDED",
    "PA_ASES_J5_PENDING",
    "PROVIDER_FORMAL_ADMISSION_PENDING",
]


def _validate_profile(profile: Any) -> dict[str, Any]:
    require_keys(
        profile,
        ("profileId", "controllerRef", "gameId", "runtimeCapability", "targets", "assetPolicy", "quality", "limits"),
        "profile",
    )
    if profile.get("isAesActiveProfile") is not False:
        raise CnpgpError("PROFILE_INVALID", "domain profile must not claim AES active profile")
    safe_relpath(profile["controllerRef"])
    quality = profile.get("quality") or {}
    for key in QUALITY_KEYS:
        if not quality.get(key):
            raise CnpgpError("PROFILE_QUALITY_MISSING", f"profile.quality.{key} missing")
    limits = profile.get("limits") or {}
    for key in PROFILE_LIMIT_KEYS:
        value = limits.get(key)
        if value is None or isinstance(value, bool):
            raise CnpgpError("PROFILE_LIMIT_MISSING", f"profile.limits.{key} must be set")
        if not isinstance(value, (int, float)) or value <= 0:
            raise CnpgpError("PROFILE_LIMIT_INVALID", f"profile.limits.{key} must be positive")
    policy = profile.get("assetPolicy") or {}
    if policy.get("requireProvenance") is not True or policy.get("reconstructibleSource") is not True:
        raise CnpgpError("PROFILE_ASSET_POLICY_INVALID", "provenance and reconstructibility required")
    if profile.get("publicRelease") is not False:
        raise CnpgpError("PROFILE_RELEASE_INVALID", "candidate profile cannot enable publicRelease")
    return profile


def _validate_lock(lock: Any, *, local: bool) -> list[dict[str, Any]]:
    require_keys(lock, ("schemaVersion", "status", "providers"), "toolchain.lock")
    if lock.get("schemaVersion") != 1:
        raise CnpgpError("LOCK_SCHEMA_INVALID", "toolchain.lock schemaVersion must be 1")
    providers = lock.get("providers")
    if not isinstance(providers, list) or not providers:
        raise CnpgpError("LOCK_PROVIDER_MISSING", "no provider in lock")
    seen: set[str] = set()
    for provider in providers:
        require_keys(provider, PROVIDER_REQUIRED, "provider")
        if provider["id"] in seen:
            raise CnpgpError("LOCK_PROVIDER_DUPLICATE", f"duplicate provider: {provider['id']}")
        seen.add(provider["id"])
        if not isinstance(provider["capabilities"], list) or not provider["capabilities"]:
            raise CnpgpError("LOCK_CAPABILITY_MISSING", f"{provider['id']} has no capability")
        if len(provider["digest"]) != 64 or any(c not in "0123456789abcdef" for c in provider["digest"]):
            raise CnpgpError("LOCK_DIGEST_INVALID", f"{provider['id']} digest invalid")
        if provider["digest"] == "0" * 64:
            raise CnpgpError("LOCK_DIGEST_INVALID", f"{provider['id']} zero digest is not evidence")
        schema_digest = provider.get("schemaDigest")
        if (
            not isinstance(schema_digest, str)
            or len(schema_digest) != 64
            or any(c not in "0123456789abcdef" for c in schema_digest)
            or schema_digest == "0" * 64
        ):
            raise CnpgpError(
                "LOCK_SCHEMA_DIGEST_INVALID",
                f"{provider['id']} schemaDigest must be a nonzero sha256, not a directory/string label",
            )
        for ref_key in ("smokeReceiptRef", "rollbackRef"):
            ref_value = provider.get(ref_key)
            if not isinstance(ref_value, str) or not ref_value.strip() or ref_value.endswith("/"):
                raise CnpgpError(
                    "LOCK_EVIDENCE_REF_INVALID",
                    f"{provider['id']} {ref_key} must point to a concrete receipt/file",
                )
        if local and provider.get("localTested") is not True:
            raise CnpgpError("LOCK_LOCAL_NOT_TESTED", f"{provider['id']} is not local-tested")
    if local:
        if lock.get("status") != "LOCAL_TESTED_CANDIDATE":
            raise CnpgpError("LOCK_STATUS_INVALID", "local candidate mode requires LOCAL_TESTED_CANDIDATE lock")
        if lock.get("formalAdmission") is True:
            raise CnpgpError("LOCK_FORMAL_CLAIM_REJECTED", "local lock cannot claim formal admission")
    return providers


def formal_preflight(repo_root: str | Path, profile_path: str | Path, lock_path: str | Path) -> dict[str, Any]:
    """Validate candidate inputs, then always fail closed for formal admission."""
    repo = Path(repo_root).resolve()
    profile_file = Path(profile_path)
    lock_file = Path(lock_path)
    if not profile_file.is_absolute():
        profile_file = repo / profile_file
    if not lock_file.is_absolute():
        lock_file = repo / lock_file
    profile = _validate_profile(load_json(profile_file))
    controller_ref = profile.get("controllerRef")
    if not isinstance(controller_ref, str) or not (repo / controller_ref).is_file():
        raise CnpgpError("PROFILE_CONTROLLER_MISSING", "profile controllerRef does not resolve to a file")
    lock = load_json(lock_file)
    _validate_lock(lock, local=False)
    # A self-declared JSON status is never a protected host verifier.
    if lock.get("status") != "ADMITTED" or lock.get("formalAdmission") is not True:
        raise CnpgpError("FORMAL_LOCK_NOT_ADMITTED", "formal provider lock is not admitted")
    return {
        "ok": False,
        "status": "BLOCKED_FORMAL_ADMISSION",
        "scope": "FORMAL",
        "profileId": profile["profileId"],
        "blockers": FORMAL_BLOCKERS,
        "limitations": [
            "A user-controlled JSON cannot replace protected AES/PA/host attestation.",
            "Use --local-candidate only for explicit TEST_ENV_ONLY engineering work.",
        ],
    }


def local_candidate_preflight(
    repo_root: str | Path, profile_path: str | Path, lock_path: str | Path
) -> dict[str, Any]:
    repo = Path(repo_root).resolve()
    profile_file = Path(profile_path)
    lock_file = Path(lock_path)
    if not profile_file.is_absolute():
        profile_file = repo / profile_file
    if not lock_file.is_absolute():
        lock_file = repo / lock_file
    profile = _validate_profile(load_json(profile_file))
    controller_ref = profile.get("controllerRef")
    if not isinstance(controller_ref, str) or not (repo / controller_ref).is_file():
        raise CnpgpError("PROFILE_CONTROLLER_MISSING", "profile controllerRef does not resolve to a file")
    lock = load_json(lock_file)
    providers = _validate_lock(lock, local=True)
    return {
        "ok": True,
        "status": "LOCAL_CANDIDATE_ONLY",
        "scope": "TEST_ENV_ONLY",
        "profileId": profile["profileId"],
        "gameId": profile["gameId"],
        "providerIds": [p["id"] for p in providers],
        "formalAdmission": False,
        "hostAuthenticityVerified": False,
        "blockersRemain": FORMAL_BLOCKERS,
        "limitations": [
            "Not host attestation, not PA-ASES J5, not formal qualification.",
            "Not a public release authorization.",
        ],
    }

