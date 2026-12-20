"""AAF-CN procedural asset recipes, deterministic output, and tamper-evident cache."""

from __future__ import annotations

import html
import math
import os
import re
import shutil
import tempfile
from pathlib import Path
from typing import Any

from .canon import (
    CnpgpError,
    atomic_write_bytes,
    load_json,
    object_digest,
    resolve_within,
    safe_relpath,
    sha256_bytes,
    sha256_file,
)

GENERATOR = "cnpgp.svg-glyph.v1"
SUPPORTED_KINDS = {"lantern", "banner", "emblem", "token", "beacon", "crest"}
HEX_COLOR = re.compile(r"^#[0-9a-fA-F]{6}$")
ASSET_ID = re.compile(r"^[a-z0-9][a-z0-9_-]{1,63}$")


def _stream(seed: int, label: str, count: int) -> list[int]:
    out: list[int] = []
    for i in range(count):
        digest = sha256_bytes(f"{seed}:{label}:{i}".encode("utf-8"))
        out.append(int(digest[:8], 16))
    return out


def _num(seed: int, label: str, idx: int, low: float, high: float) -> float:
    value = _stream(seed, label, idx + 1)[idx] / 0xFFFFFFFF
    return low + (high - low) * value


def _validate_asset(asset: Any, index: int) -> dict[str, Any]:
    if not isinstance(asset, dict):
        raise CnpgpError("ASSET_INVALID", f"assets[{index}] must be object")
    required = ("id", "kind", "seed", "palette", "label")
    missing = [k for k in required if k not in asset]
    if missing:
        raise CnpgpError("ASSET_FIELD_MISSING", f"assets[{index}] missing {','.join(missing)}")
    asset_id = asset["id"]
    if not isinstance(asset_id, str) or not ASSET_ID.fullmatch(asset_id):
        raise CnpgpError("ASSET_ID_INVALID", f"bad asset id: {asset_id!r}")
    if asset["kind"] not in SUPPORTED_KINDS:
        raise CnpgpError("ASSET_KIND_UNSUPPORTED", f"unsupported kind: {asset['kind']!r}")
    seed = asset["seed"]
    if isinstance(seed, bool) or not isinstance(seed, int) or seed < 0 or seed > 0xFFFFFFFF:
        raise CnpgpError("ASSET_SEED_INVALID", "seed must be integer in [0, 4294967295]")
    palette = asset["palette"]
    if (
        not isinstance(palette, list)
        or not (2 <= len(palette) <= 6)
        or any(not isinstance(c, str) or not HEX_COLOR.fullmatch(c) for c in palette)
    ):
        raise CnpgpError("ASSET_PALETTE_INVALID", "palette must be 2..6 #RRGGBB colors")
    if not isinstance(asset["label"], str) or not asset["label"].strip():
        raise CnpgpError("ASSET_LABEL_INVALID", "label must be non-empty text")
    cn_class = asset.get("cnClass", "CN-2")
    if cn_class in ("CN-0", "CN-1"):
        if not asset.get("externalApprovalRef"):
            raise CnpgpError("EXTERNAL_ASSET_APPROVAL_MISSING", "CN-0/CN-1 needs externalApprovalRef")
        raise CnpgpError("EXTERNAL_ASSET_PROVIDER_NOT_ADMITTED", "this build only admits code-generated assets")
    if cn_class not in ("CN-2", "CN-3", "CN-4", "CN-5"):
        raise CnpgpError("ASSET_CLASS_INVALID", f"unsupported cnClass: {cn_class!r}")
    return asset


def load_recipe(recipe_path: str | Path) -> dict[str, Any]:
    p = Path(recipe_path)
    if p.is_symlink():
        raise CnpgpError("SYMLINK_REJECTED", "recipe cannot be a symlink")
    recipe = load_json(p)
    if not isinstance(recipe, dict):
        raise CnpgpError("RECIPE_INVALID", "recipe root must be object")
    required = ("schema_version", "recipe_id", "generator", "license", "source_refs", "assets")
    missing = [k for k in required if not recipe.get(k)]
    if missing:
        raise CnpgpError("RECIPE_FIELD_MISSING", ",".join(missing))
    if recipe["schema_version"] != 1:
        raise CnpgpError("RECIPE_SCHEMA_INVALID", "recipe schema_version must be 1")
    if recipe["generator"] != GENERATOR:
        raise CnpgpError("RECIPE_GENERATOR_INVALID", f"expected {GENERATOR}")
    if not isinstance(recipe["recipe_id"], str) or not ASSET_ID.fullmatch(recipe["recipe_id"]):
        raise CnpgpError("RECIPE_ID_INVALID", "bad recipe_id")
    if not isinstance(recipe["license"], str) or not recipe["license"].startswith("LicenseRef-CNPGP-Original"):
        raise CnpgpError("RECIPE_LICENSE_INVALID", "only original CNPGP license ref admitted in local candidate")
    if not isinstance(recipe["source_refs"], list) or not recipe["source_refs"]:
        raise CnpgpError("RECIPE_SOURCE_MISSING", "source_refs must be non-empty")
    if not isinstance(recipe["assets"], list) or not recipe["assets"]:
        raise CnpgpError("RECIPE_ASSET_MISSING", "assets must be non-empty")
    seen: set[str] = set()
    validated = []
    for idx, asset in enumerate(recipe["assets"]):
        v = _validate_asset(asset, idx)
        if v["id"] in seen:
            raise CnpgpError("ASSET_ID_DUPLICATE", f"duplicate asset id: {v['id']}")
        seen.add(v["id"])
        validated.append(v)
    return recipe


def _svg(asset: dict[str, Any]) -> str:
    """Create deterministic original vector art from seed and palette only."""
    aid = html.escape(asset["id"])
    label = html.escape(asset["label"])
    kind = asset["kind"]
    seed = asset["seed"]
    p = asset["palette"]
    light, mid, dark = p[0], p[min(1, len(p) - 1)], p[min(2, len(p) - 1)]
    gold = p[-1]
    stripe = p[len(p) // 2]
    # bounded seeded variation; all primitives remain inside a 256x256 viewBox.
    rot = _stream(seed, "rot", 1)[0] % 24
    bump = 4 + _stream(seed, "bump", 1)[0] % 14
    star_n = 5 + (_stream(seed, "star", 1)[0] % 3)
    star_r = 34 + (_stream(seed, "sr", 1)[0] % 18)
    star_pts: list[str] = []
    for i in range(star_n * 2):
        ang = -math.pi / 2 + i * math.pi / star_n
        r = star_r if i % 2 == 0 else star_r * 0.45
        star_pts.append(f"{128 + r * math.cos(ang):.1f},{128 + r * math.sin(ang):.1f}")
    stars = " ".join(star_pts)
    patches = []
    for i in range(3):
        r = 55 + ((_stream(seed, f"ring{i}", 1)[0] % 28))
        dash = 10 + (_stream(seed, f"dash{i}", 1)[0] % 14)
        op = 0.20 + i * 0.09
        patches.append(
            f'<circle cx="128" cy="128" r="{r}" fill="none" stroke="{light}" '
            f'stroke-width="{3 + i}" stroke-dasharray="{dash} {dash + 7}" opacity="{op:.2f}"/>'
        )

    body = []
    if kind == "lantern":
        body.append(f'<circle cx="128" cy="128" r="88" fill="{dark}" opacity=".28"/>')
        body.append(f'<circle cx="128" cy="128" r="64" fill="{light}" opacity=".28"/>')
        body.append(
            f'<path d="M92 80 Q128 42 164 80 L151 176 Q128 210 105 176 Z" fill="{mid}" '
            f'stroke="{gold}" stroke-width="7" stroke-linejoin="round"/>'
        )
        body.append(f'<path d="M128 78 C106 102 106 148 128 172 C150 148 150 102 128 78Z" fill="{light}"/>')
        body.append(f'<circle cx="128" cy="124" r="{bump}" fill="{gold}" opacity=".92"/>')
    elif kind == "banner":
        body.append(
            f'<path d="M82 42 H174 V198 L128 170 L82 198 Z" fill="{dark}" '
            f'stroke="{gold}" stroke-width="6" stroke-linejoin="round"/>'
        )
        body.append(f'<path d="M98 64 H158 V154 L128 138 L98 154 Z" fill="{mid}"/>')
        body.append(f'<polygon points="{stars}" fill="{light}" opacity=".92"/>')
        body.append(f'<rect x="118" y="20" width="20" height="28" rx="7" fill="{gold}"/>')
    elif kind == "emblem":
        body.append(f'<circle cx="128" cy="128" r="100" fill="{dark}" stroke="{gold}" stroke-width="5"/>')
        body.append(f'<circle cx="128" cy="128" r="82" fill="{mid}"/>')
        body.append(f'<polygon points="{stars}" fill="{light}" stroke="{gold}" stroke-width="4"/>')
        body.append(f'<circle cx="{128 + bump // 2}" cy="128" r="{bump + 6}" fill="{gold}" opacity=".9"/>')
    elif kind == "token":
        body.append(f'<circle cx="128" cy="128" r="102" fill="{dark}"/>')
        body.append(
            f'<polygon points="128,30 212,84 196,184 128,226 60,184 44,84" fill="{mid}" '
            f'stroke="{gold}" stroke-width="6"/>'
        )
        body.append(f'<polygon points="128,52 182,91 169,161 128,192 87,161 74,91" fill="{light}" opacity=".72"/>')
        body.append(f'<path d="M128 52 L128 192 M74 91 L182 91 M87 161 L169 161" stroke="{gold}" stroke-width="5" opacity=".65"/>')
    elif kind == "beacon":
        body.append(f'<circle cx="128" cy="120" r="100" fill="{dark}" opacity=".25"/>')
        for k in range(8):
            a = k * math.pi / 4 + rot * math.pi / 180
            x1, y1 = 128 + 56 * math.cos(a), 120 + 56 * math.sin(a)
            x2, y2 = 128 + 106 * math.cos(a), 120 + 106 * math.sin(a)
            body.append(f'<path d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}" stroke="{stripe}" stroke-width="8" stroke-linecap="round" opacity=".58"/>')
        body.append(f'<path d="M88 214 L128 46 L168 214 Z" fill="{mid}" stroke="{gold}" stroke-width="6"/>')
        body.append(f'<circle cx="128" cy="108" r="{bump + 12}" fill="{light}"/>')
    else:  # crest
        body.append(f'<path d="M128 26 L210 62 L194 170 L128 230 L62 170 L46 62 Z" fill="{dark}" stroke="{gold}" stroke-width="6"/>')
        body.append(f'<path d="M128 54 L178 78 L168 148 L128 186 L88 148 L78 78 Z" fill="{mid}"/>')
        body.append(f'<polygon points="{stars}" fill="{light}"/>')
        body.append(f'<path d="M80 {128 + bump} Q128 {156 + bump} 176 {128 + bump}" fill="none" stroke="{gold}" stroke-width="7" stroke-linecap="round"/>')

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256" '
        f'role="img" aria-label="{label}" data-asset-id="{aid}">\n'
        f'  <title>{label}</title>\n'
        f'  <desc>Original CNPGP code-generated {html.escape(kind)}; seed {seed}.</desc>\n'
        f'  <rect x="8" y="8" width="240" height="240" rx="48" fill="#071724" opacity=".88"/>\n'
        + "".join(f"  {p}\n" for p in patches)
        + "".join(f"  {elem}\n" for elem in body)
        + f'  <circle cx="128" cy="128" r="118" fill="none" stroke="{gold}" stroke-width="3" opacity=".45"/>\n'
        f"</svg>\n"
    )


def _manifest_for(recipe: dict[str, Any], files: list[dict[str, Any]]) -> dict[str, Any]:
    manifest = {
        "schema_version": 1,
        "kind": "CNPGP_ASSET_MANIFEST",
        "recipe_id": recipe["recipe_id"],
        "recipe_digest": object_digest(recipe),
        "generator": GENERATOR,
        "license": recipe["license"],
        "source_refs": recipe["source_refs"],
        "assets": files,
    }
    manifest["manifest_digest"] = object_digest(manifest)
    return manifest


def _check_existing(out_dir: Path, recipe: dict[str, Any]) -> dict[str, Any] | None:
    manifest_path = out_dir / "manifest.json"
    if not manifest_path.exists():
        return None
    try:
        manifest = load_json(manifest_path)
        if not isinstance(manifest, dict):
            raise CnpgpError("CACHE_TAMPER", "manifest root invalid")
        if manifest.get("recipe_digest") != object_digest(recipe):
            raise CnpgpError("CACHE_TAMPER", "recipe digest differs from cache")
        if manifest.get("manifest_digest") != object_digest(manifest, exclude=("manifest_digest",)):
            raise CnpgpError("CACHE_TAMPER", "manifest self digest mismatch")
        for row in manifest.get("assets", []):
            safe = safe_relpath(row["path"])
            path = resolve_within(out_dir, safe, must_exist=True)
            if path.stat().st_size != row["bytes"] or sha256_file(path) != row["sha256"]:
                raise CnpgpError("CACHE_TAMPER", f"asset digest/size mismatch: {safe}")
        return manifest
    except (CnpgpError, KeyError, OSError, TypeError) as exc:
        if isinstance(exc, CnpgpError) and exc.code == "CACHE_TAMPER":
            raise
        raise CnpgpError("CACHE_TAMPER", f"cache unreadable: {exc}") from exc


def build_assets(recipe_path: str | Path, out_dir: str | Path, *, repair: bool = False) -> dict[str, Any]:
    recipe = load_recipe(recipe_path)
    target = Path(out_dir)
    target.parent.mkdir(parents=True, exist_ok=True)
    try:
        existing = _check_existing(target, recipe)
        if existing is not None:
            return {"ok": True, "reused": True, "out": str(target), "manifest": existing}
    except CnpgpError:
        if not repair:
            raise

    staging = Path(tempfile.mkdtemp(prefix=f".{target.name}.staging-", dir=target.parent))
    try:
        files: list[dict[str, Any]] = []
        for asset in recipe["assets"]:
            svg = _svg(asset)
            rel = f"{asset['id']}.svg"
            raw = svg.encode("utf-8")
            atomic_write_bytes(staging / rel, raw)
            files.append(
                {
                    "id": asset["id"],
                    "kind": asset["kind"],
                    "label": asset["label"],
                    "seed": asset["seed"],
                    "cnClass": asset.get("cnClass", "CN-2"),
                    "path": rel,
                    "sha256": sha256_bytes(raw),
                    "bytes": len(raw),
                    "width": 256,
                    "height": 256,
                    "finite": all(math.isfinite(x) for x in (256.0, 256.0, 0.0, 0.0)),
                    "bounds": [0, 0, 256, 256],
                    "source": "code-generated",
                    "generator": GENERATOR,
                }
            )
        manifest = _manifest_for(recipe, files)
        atomic_write_bytes(
            staging / "manifest.json",
            (__import__("json").dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8"),
        )
        # Readback validate staging before promotion.
        for row in files:
            p = staging / row["path"]
            if sha256_file(p) != row["sha256"]:
                raise CnpgpError("STAGING_VERIFY_FAILED", row["path"])
        backup: Path | None = None
        if target.exists():
            backup = target.with_name(f".{target.name}.bak-{os.getpid()}-{sha256_bytes(str(os.urandom(8)).encode())[:8]}")
            os.replace(target, backup)
        try:
            os.replace(staging, target)
        except Exception:
            if backup is not None and backup.exists() and not target.exists():
                os.replace(backup, target)
            raise
        if backup is not None and backup.exists():
            shutil.rmtree(backup)
        return {"ok": True, "reused": False, "repaired": repair, "out": str(target), "manifest": manifest}
    finally:
        if staging.exists():
            shutil.rmtree(staging, ignore_errors=True)


def verify_assets(
    manifest_path: str | Path,
    out_dir: str | Path,
    *,
    recipe_path: str | Path | None = None,
) -> dict[str, Any]:
    root = Path(out_dir)
    manifest_file = Path(manifest_path)
    manifest = load_json(manifest_file)
    if not isinstance(manifest, dict) or manifest.get("kind") != "CNPGP_ASSET_MANIFEST":
        raise CnpgpError("ASSET_MANIFEST_INVALID", "wrong manifest kind")
    if manifest.get("manifest_digest") != object_digest(manifest, exclude=("manifest_digest",)):
        raise CnpgpError("CACHE_TAMPER", "manifest self digest mismatch")
    if recipe_path is not None:
        recipe = load_recipe(recipe_path)
        if manifest.get("recipe_digest") != object_digest(recipe):
            raise CnpgpError("CACHE_TAMPER", "recipe digest mismatch")
    seen: set[str] = set()
    for row in manifest.get("assets", []):
        if row["id"] in seen:
            raise CnpgpError("ASSET_ID_DUPLICATE", row["id"])
        seen.add(row["id"])
        rel = safe_relpath(row["path"])
        path = resolve_within(root, rel, must_exist=True)
        if path.stat().st_size != row["bytes"] or sha256_file(path) != row["sha256"]:
            raise CnpgpError("CACHE_TAMPER", f"asset mismatch: {rel}")
    if not seen:
        raise CnpgpError("ASSET_MANIFEST_EMPTY", "no assets")
    return {
        "ok": True,
        "status": "ASSET_CACHE_VERIFIED",
        "count": len(seen),
        "recipe_digest": manifest.get("recipe_digest"),
        "manifest_digest": manifest.get("manifest_digest"),
    }

