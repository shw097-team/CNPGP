"""Canonical encoding, integrity and path-safety primitives."""

from __future__ import annotations

import hashlib
import json
import math
import os
import re
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

HEX40 = re.compile(r"^[0-9a-f]{40}$")
HEX64 = re.compile(r"^[0-9a-f]{64}$")


class CnpgpError(Exception):
    """Fail-closed domain error with a stable machine code."""

    def __init__(self, code: str, message: str, exit_code: int = 2):
        super().__init__(f"{code}: {message}")
        self.code = code
        self.message = message
        self.exit_code = exit_code

    def as_dict(self) -> dict[str, Any]:
        return {"ok": False, "error": {"code": self.code, "message": self.message}}


def now_utc() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def parse_time(value: str) -> datetime:
    if not isinstance(value, str) or not value:
        raise CnpgpError("TIME_INVALID", "timestamp must be non-empty ISO-8601")
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise CnpgpError("TIME_INVALID", f"bad timestamp: {value!r}") from exc
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def _check_finite(obj: Any) -> None:
    if isinstance(obj, float) and not math.isfinite(obj):
        raise CnpgpError("NON_FINITE_NUMBER", "NaN/Infinity is not canonical JSON")
    if isinstance(obj, dict):
        for key, value in obj.items():
            if not isinstance(key, str):
                raise CnpgpError("NON_STRING_KEY", "JSON object keys must be strings")
            _check_finite(value)
    elif isinstance(obj, (list, tuple)):
        for value in obj:
            _check_finite(value)


def canonical_json(obj: Any) -> str:
    _check_finite(obj)
    try:
        return json.dumps(
            obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False
        )
    except (TypeError, ValueError) as exc:
        raise CnpgpError("JSON_CANONICAL_INVALID", str(exc)) from exc


def canonical_bytes(obj: Any) -> bytes:
    return canonical_json(obj).encode("utf-8")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_text(text: str) -> str:
    return sha256_bytes(text.encode("utf-8"))


def sha256_file(path: str | Path) -> str:
    h = hashlib.sha256()
    with Path(path).open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def object_digest(obj: dict[str, Any], exclude: tuple[str, ...] = ("digest",)) -> str:
    if not isinstance(obj, dict):
        raise CnpgpError("OBJECT_INVALID", "digest input must be an object")
    return sha256_bytes(canonical_bytes({k: v for k, v in obj.items() if k not in exclude}))


def _reject_duplicates(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for key, value in pairs:
        if key in out:
            raise CnpgpError("JSON_DUPLICATE_KEY", f"duplicate JSON key: {key}")
        out[key] = value
    return out


def _reject_constant(value: str) -> Any:
    raise CnpgpError("NON_FINITE_NUMBER", f"forbidden JSON constant: {value}")


def loads_strict(raw: str | bytes) -> Any:
    try:
        text = raw.decode("utf-8-sig") if isinstance(raw, bytes) else raw
        return json.loads(
            text,
            object_pairs_hook=_reject_duplicates,
            parse_constant=_reject_constant,
        )
    except CnpgpError:
        raise
    except (UnicodeDecodeError, json.JSONDecodeError, TypeError) as exc:
        raise CnpgpError("JSON_INVALID", str(exc)) from exc


def load_json(path: str | Path) -> dict[str, Any] | list[Any]:
    p = Path(path)
    if p.is_symlink():
        raise CnpgpError("SYMLINK_REJECTED", f"refusing symlink: {p}")
    data = loads_strict(p.read_bytes())
    if not isinstance(data, (dict, list)):
        raise CnpgpError("JSON_ROOT_INVALID", "JSON root must be object or array")
    return data


def _is_reparse(path: Path) -> bool:
    if path.is_symlink():
        return True
    if os.name == "nt":
        try:
            attrs = getattr(os.stat(path, follow_symlinks=False), "st_file_attributes", 0)
            return bool(attrs & 0x400)  # FILE_ATTRIBUTE_REPARSE_POINT
        except OSError:
            return False
    return False


def safe_relpath(rel: str | Path) -> str:
    if not isinstance(rel, (str, Path)):
        raise CnpgpError("PATH_INVALID", "path must be text")
    raw = str(rel).replace("\\", "/")
    if not raw or "\x00" in raw:
        raise CnpgpError("PATH_INVALID", "empty or NUL path")
    if raw.startswith("/") or re.match(r"^[A-Za-z]:", raw) or raw.startswith("//"):
        raise CnpgpError("PATH_INVALID", f"absolute/UNC path rejected: {raw}")
    parts = raw.split("/")
    if any(part in ("", ".", "..") for part in parts):
        raise CnpgpError("PATH_INVALID", f"traversal/alias path rejected: {raw}")
    return "/".join(parts)


def resolve_within(root: str | Path, rel: str | Path, *, must_exist: bool = False) -> Path:
    root_path = Path(root).resolve()
    safe = safe_relpath(rel)
    cur = root_path
    for part in safe.split("/"):
        cur = cur / part
        if cur.exists() or cur.is_symlink():
            if _is_reparse(cur):
                raise CnpgpError("SYMLINK_REJECTED", f"reparse/symlink rejected: {cur}")
    try:
        resolved = cur.resolve(strict=must_exist)
    except FileNotFoundError as exc:
        raise CnpgpError("PATH_MISSING", f"missing path: {safe}") from exc
    if not resolved.is_relative_to(root_path):
        raise CnpgpError("PATH_ESCAPE", f"path escaped root: {safe}")
    return resolved


def _fsync_dir(path: Path) -> None:
    if os.name == "nt":
        return
    try:
        fd = os.open(path, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)
    except OSError:
        pass


def atomic_write_bytes(path: str | Path, data: bytes) -> Path:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists() and _is_reparse(target):
        raise CnpgpError("SYMLINK_REJECTED", f"refusing reparse target: {target}")
    # Keep temp basename short: Windows legacy MAX_PATH can otherwise be exceeded by
    # 64-hex evidence names stored under deep pytest/workspace paths.
    fd, tmp_name = tempfile.mkstemp(prefix=".t-", suffix=".tmp", dir=target.parent)
    tmp = Path(tmp_name)
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, target)
        _fsync_dir(target.parent)
    except Exception:
        try:
            tmp.unlink(missing_ok=True)
        except OSError:
            pass
        raise
    return target


def atomic_write_json(path: str | Path, obj: Any) -> Path:
    return atomic_write_bytes(path, (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))


def require_hex64(value: str, label: str = "digest") -> str:
    if not isinstance(value, str) or not HEX64.fullmatch(value):
        raise CnpgpError("DIGEST_INVALID", f"{label} must be 64 lowercase hex")
    return value


def require_hex40(value: str, label: str = "commit") -> str:
    if not isinstance(value, str) or not HEX40.fullmatch(value):
        raise CnpgpError("COMMIT_INVALID", f"{label} must be 40 lowercase hex")
    return value


def require_keys(obj: Any, keys: list[str] | tuple[str, ...], label: str) -> None:
    if not isinstance(obj, dict):
        raise CnpgpError("OBJECT_INVALID", f"{label} must be object")
    missing = [k for k in keys if k not in obj or obj[k] in (None, "")]
    if missing:
        raise CnpgpError("FIELD_MISSING", f"{label} missing: {', '.join(missing)}")


def reject_unknown_fields(obj: dict[str, Any], allowed: set[str], label: str) -> None:
    unknown = sorted(set(obj) - allowed)
    if unknown:
        raise CnpgpError("UNKNOWN_FIELD", f"{label} unknown fields: {', '.join(unknown)}")

