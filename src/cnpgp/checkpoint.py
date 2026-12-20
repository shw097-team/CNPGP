"""Immutable durable checkpoint records for checkpoint-restart-resume."""

from __future__ import annotations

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
    require_hex40,
    require_hex64,
    require_keys,
    safe_relpath,
    sha256_bytes,
)

REQUIRED_CHECKPOINT_KEYS = (
    "goal_key",
    "game_goal_id",
    "plan_ref",
    "plan_revision",
    "game",
    "old_bundle",
    "provider_lock_digest",
    "generator",
    "oracle_digest",
    "testset_digest",
    "tasks",
    "aes_refs",
    "rounds_used",
    "strategies_used",
    "budget",
    "unknown_count",
    "evidence_manifest_digest",
    "migration_policy",
)


def _nonempty_str(value: Any, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise CnpgpError("CHECKPOINT_FIELD_INVALID", f"{label} must be non-empty text")
    return value


def _normalize_state(state: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(state, dict):
        raise CnpgpError("CHECKPOINT_INVALID", "state must be object")
    require_keys(state, REQUIRED_CHECKPOINT_KEYS, "checkpoint.state")
    out = dict(state)
    require_hex64(out["goal_key"], "goal_key")
    _nonempty_str(out["game_goal_id"], "game_goal_id")
    safe_relpath(out["plan_ref"])
    rev = out["plan_revision"]
    if isinstance(rev, bool) or not isinstance(rev, int) or rev < 1:
        raise CnpgpError("CHECKPOINT_FIELD_INVALID", "plan_revision must be positive integer")
    require_hex64(out["old_bundle"], "old_bundle")
    require_hex64(out["provider_lock_digest"], "provider_lock_digest")
    require_hex64(out["oracle_digest"], "oracle_digest")
    require_hex64(out["testset_digest"], "testset_digest")
    require_hex64(out["evidence_manifest_digest"], "evidence_manifest_digest")
    _nonempty_str(out["migration_policy"], "migration_policy")

    game = out["game"]
    if not isinstance(game, dict):
        raise CnpgpError("CHECKPOINT_GAME_INVALID", "game must be object")
    require_keys(game, ("head", "tree", "save_state", "dirty_manifest"), "game")
    require_hex40(game["head"], "game.head")
    require_hex40(game["tree"], "game.tree")
    if not isinstance(game["save_state"], dict):
        raise CnpgpError("CHECKPOINT_SAVE_INVALID", "game.save_state must be object")
    dirty = game["dirty_manifest"]
    if not isinstance(dirty, list):
        raise CnpgpError("CHECKPOINT_DIRTY_INVALID", "dirty_manifest must be list")
    dirty_norm = []
    for idx, row in enumerate(dirty):
        if not isinstance(row, dict):
            raise CnpgpError("CHECKPOINT_DIRTY_INVALID", f"dirty_manifest[{idx}] not object")
        safe = safe_relpath(row.get("path", ""))
        require_hex64(row.get("sha256", ""), "dirty sha256")
        size = row.get("bytes")
        if isinstance(size, bool) or not isinstance(size, int) or size < 0:
            raise CnpgpError("CHECKPOINT_DIRTY_INVALID", "dirty bytes invalid")
        dirty_norm.append({"path": safe, "sha256": row["sha256"], "bytes": size})
    game_out = dict(game)
    game_out["dirty_manifest"] = dirty_norm
    game_out["save_digest"] = sha256_bytes(canonical_bytes(game["save_state"]))
    game_out["dirty_manifest_digest"] = sha256_bytes(canonical_bytes(dirty_norm))
    out["game"] = game_out

    gen = out["generator"]
    if not isinstance(gen, dict):
        raise CnpgpError("CHECKPOINT_GENERATOR_INVALID", "generator must be object")
    require_keys(gen, ("seeds", "cache_digest"), "generator")
    if not isinstance(gen["seeds"], list) or not gen["seeds"]:
        raise CnpgpError("CHECKPOINT_GENERATOR_INVALID", "generator.seeds must be non-empty")
    require_hex64(gen["cache_digest"], "generator.cache_digest")

    tasks = out["tasks"]
    if not isinstance(tasks, dict):
        raise CnpgpError("CHECKPOINT_TASKS_INVALID", "tasks must be object")
    completed = tasks.get("completed")
    pending = tasks.get("pending")
    if not isinstance(completed, list) or not isinstance(pending, list):
        raise CnpgpError("CHECKPOINT_TASKS_INVALID", "tasks completed/pending must be lists")
    if len(set(completed)) != len(completed) or len(set(pending)) != len(pending):
        raise CnpgpError("CHECKPOINT_TASKS_DUPLICATE", "duplicate task refs")
    if set(completed) & set(pending):
        raise CnpgpError("CHECKPOINT_TASKS_OVERLAP", "task cannot be completed and pending")

    aes_refs = out["aes_refs"]
    if not isinstance(aes_refs, dict):
        raise CnpgpError("CHECKPOINT_AES_REFS_INVALID", "aes_refs must be object")
    require_keys(aes_refs, ("goal_id", "plan_revision", "grant_ref", "lease_ref", "effect_refs"), "aes_refs")
    if not isinstance(aes_refs["effect_refs"], list):
        raise CnpgpError("CHECKPOINT_AES_REFS_INVALID", "effect_refs must be list")

    rounds = out["rounds_used"]
    if isinstance(rounds, bool) or not isinstance(rounds, int) or not (0 <= rounds <= 3):
        raise CnpgpError("CHECKPOINT_ROUNDS_INVALID", "rounds_used must be 0..3")
    strategies = out["strategies_used"]
    if not isinstance(strategies, dict):
        raise CnpgpError("CHECKPOINT_STRATEGIES_INVALID", "strategies_used must be object")
    for key, count in strategies.items():
        if not isinstance(key, str) or not key:
            raise CnpgpError("CHECKPOINT_STRATEGIES_INVALID", "strategy key invalid")
        if isinstance(count, bool) or not isinstance(count, int) or not (0 <= count <= 2):
            raise CnpgpError("CHECKPOINT_STRATEGY_CAP_EXCEEDED", f"{key}: {count}")
    budget = out["budget"]
    if not isinstance(budget, dict):
        raise CnpgpError("CHECKPOINT_BUDGET_INVALID", "budget must be object")
    require_keys(budget, ("remaining_wall_seconds", "remaining_cost"), "budget")
    unknown = out["unknown_count"]
    if isinstance(unknown, bool) or not isinstance(unknown, int) or unknown < 0:
        raise CnpgpError("CHECKPOINT_UNKNOWN_COUNT_INVALID", "unknown_count must be non-negative int")
    return out


def seal_checkpoint(state: dict[str, Any], out_root: str | Path) -> dict[str, Any]:
    normalized = _normalize_state(state)
    base = dict(normalized)
    base.update(
        {
            "schema_version": 1,
            "kind": "CNPGP_CHECKPOINT",
            "created_at": now_utc(),
            "producer_ref": "main",
        }
    )
    digest = object_digest(base, exclude=("checkpoint_digest", "checkpoint_id"))
    base["checkpoint_id"] = f"CKP-{digest[:16]}"
    base["checkpoint_digest"] = object_digest(base, exclude=("checkpoint_digest",))
    target = Path(out_root) / "checkpoints" / base["checkpoint_id"] / "checkpoint.json"
    if target.exists():
        existing = verify_checkpoint(target)
        if existing["checkpoint_digest"] != base["checkpoint_digest"]:
            raise CnpgpError("CHECKPOINT_ID_COLLISION", base["checkpoint_id"])
        return existing
    atomic_write_json(target, base)
    return base


def verify_checkpoint(path_or_record: str | Path | dict[str, Any], *, require_resumable: bool = False) -> dict[str, Any]:
    record = load_json(path_or_record) if not isinstance(path_or_record, dict) else path_or_record
    if not isinstance(record, dict) or record.get("kind") != "CNPGP_CHECKPOINT":
        raise CnpgpError("CHECKPOINT_INVALID", "wrong record kind")
    if record.get("schema_version") != 1:
        raise CnpgpError("CHECKPOINT_SCHEMA_INVALID", "schema_version must be 1")
    supplied = record.get("checkpoint_digest")
    if not isinstance(supplied, str) or supplied != object_digest(record, exclude=("checkpoint_digest",)):
        raise CnpgpError("CHECKPOINT_TAMPER", "checkpoint_digest mismatch")
    expected_id = "CKP-" + object_digest(record, exclude=("checkpoint_digest", "checkpoint_id"))[:16]
    if record.get("checkpoint_id") != expected_id:
        raise CnpgpError("CHECKPOINT_ID_MISMATCH", "checkpoint_id does not derive from canonical record")
    # Recompute derived hashes from the stored state.
    normalized = _normalize_state({k: record[k] for k in REQUIRED_CHECKPOINT_KEYS})
    if normalized["game"]["save_digest"] != record["game"].get("save_digest"):
        raise CnpgpError("CHECKPOINT_TAMPER", "save_digest mismatch")
    if normalized["game"]["dirty_manifest_digest"] != record["game"].get("dirty_manifest_digest"):
        raise CnpgpError("CHECKPOINT_TAMPER", "dirty_manifest_digest mismatch")
    if require_resumable and record["unknown_count"] != 0:
        raise CnpgpError("UNKNOWN_EFFECTS_BLOCK_RESUME", "unknown_count must be zero before resume")
    return record


def restore_checkpoint(
    checkpoint_path: str | Path,
    *,
    save_destination: str | Path | None = None,
) -> dict[str, Any]:
    record = verify_checkpoint(checkpoint_path, require_resumable=True)
    save = record["game"]["save_state"]
    if save_destination is not None:
        expected = (__import__("json").dumps(save, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
        atomic_write_bytes(save_destination, expected)
        if sha256_bytes(Path(save_destination).read_bytes()) != sha256_bytes(expected):
            raise CnpgpError("CHECKPOINT_RESTORE_FAILED", "save readback digest mismatch")
    return {
        "ok": True,
        "checkpoint_id": record["checkpoint_id"],
        "checkpoint_digest": record["checkpoint_digest"],
        "goal_key": record["goal_key"],
        "restored_save_digest": record["game"]["save_digest"],
        "game_save_state": save,
        "rounds_used": record["rounds_used"],
        "strategies_used": record["strategies_used"],
    }

