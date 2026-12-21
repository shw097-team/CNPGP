#!/usr/bin/env python3
"""Refresh local store-kit screenshots/trailer/metadata from current r7 rendered keyframes."""

from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
STORE = ROOT / "evidence/store-kit"
SHOTS = STORE / "screenshots"
FFMPEG = ROOT / ".toolchain/installed/cn-tl-ffmpeg/8.1-full_build/ffmpeg.exe"


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def rjson(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def wjson(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


SHOT_SPECS = [
    ("01-painted-title.png", "painted-frontier", "00-title-start", "Title screen — Painted Frontier profile"),
    ("02-painted-explore.png", "painted-frontier", "03-zone0-explore", "Exploration zone 1 — gathering resources near the workshop"),
    ("03-painted-repaired.png", "painted-frontier", "05-zone0-repaired", "Workshop repaired — gate powered"),
    ("04-painted-combat.png", "painted-frontier", "07-zone0-combat", "Combat encounter — Storm Edge strike"),
    ("05-painted-boss-extract.png", "painted-frontier", "21-boss-defeated-extract", "Boss defeated — extraction objective"),
    ("06-inked-title.png", "inked-myth", "00-title-start", "Title screen — Inked Myth profile"),
    ("07-inked-explore.png", "inked-myth", "03-zone0-explore", "Exploration zone 1 — Inked Myth high-contrast palette"),
    ("08-inked-combat.png", "inked-myth", "07-zone0-combat", "Combat — Inked Myth crimson accents"),
    ("09-inked-end.png", "inked-myth", "23-end", "Expedition complete — extraction secured"),
]


def main() -> int:
    STORE.mkdir(parents=True, exist_ok=True)
    if SHOTS.exists():
        shutil.rmtree(SHOTS)
    SHOTS.mkdir(parents=True, exist_ok=True)
    shots = []
    for name, profile, label, caption in SHOT_SPECS:
        src = ROOT / f"evidence/render-capture/{profile}/keyframes/{label}.png"
        if not src.is_file():
            raise SystemExit(f"missing current rendered keyframe {src}")
        dst = SHOTS / name
        shutil.copy2(src, dst)
        shots.append({
            "name": name,
            "profile": profile,
            "source_label": label,
            "caption": caption,
            "bytes": dst.stat().st_size,
            "sha256": sha(dst),
            "path": f"evidence/store-kit/screenshots/{name}",
            "rights": "Original CNPGP procedural render; LicenseRef-CNPGP-Proprietary-Pending",
        })
    trailer = STORE / "keyframe-trailer.mp4"
    if FFMPEG.is_file():
        tmp_dir = ROOT / ".tmp" / "store-kit-r7"
        tmp_dir.mkdir(parents=True, exist_ok=True)
        list_file = tmp_dir / "files.txt"
        lines = []
        for shot in shots:
            p = (ROOT / shot["path"]).resolve()
            lines.append(f"file '{p.as_posix()}'")
            lines.append("duration 1.15")
        lines.append(f"file '{(ROOT / shots[-1]['path']).resolve().as_posix()}'")
        list_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
        proc = subprocess.run(
            [str(FFMPEG), "-y", "-f", "concat", "-safe", "0", "-i", str(list_file),
             "-vf", "scale=1280:720,format=yuv420p", "-r", "30", "-c:v", "libx264",
             "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(trailer)],
            cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120,
        )
        if proc.returncode != 0:
            raise SystemExit(f"ffmpeg store trailer failed: {proc.stderr[-500:]}")
    old_path = STORE / "store-metadata.json"
    meta = rjson(old_path) if old_path.is_file() else {}
    meta.update({
        "schema_version": 1,
        "kind": "CNPGP_LOCAL_STORE_KIT_READINESS",
        "revision": "2026.12.22-r7",
        "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
        "formal_release": False,
        "steam_submission_performed": False,
        "steam_account_or_appid_claimed": False,
        "title": "Windforge Expedition — Painted Frontier / Inked Myth playable prototype (r7)",
        "screenshots": shots,
        "video": {
            "path": "evidence/store-kit/keyframe-trailer.mp4",
            "bytes": trailer.stat().st_size if trailer.is_file() else 0,
            "sha256": sha(trailer) if trailer.is_file() else "",
            "note": "9 current r7 real rendered keyframes encoded locally by FFmpeg; labelled keyframe-trailer, not continuous gameplay capture",
        },
        "local_readiness_only": True,
        "owner_authorization_ref": "AMBP/OWNER-AUTHORIZATION-2026-12-22-AMBP-R7.md",
        "limitations": [
            "Steam AppID, store page submission, platform review and trailer upload are not authorized/performed in this local scope.",
            "Local prototype readiness only; no human preference, sales claim or formal qualification.",
        ],
    })
    wjson(old_path, meta)
    (STORE / "README.md").write_text(
        "# Windforge Expedition — Local Store Kit (r7)\n\n"
        "All nine screenshots are copied from current r7 real rendered keyframes with SHA-256 in `store-metadata.json`. "
        "`keyframe-trailer.mp4` is encoded from those frames by local FFmpeg. No Steam AppID/submission is claimed.\n",
        encoding="utf-8",
    )
    print(json.dumps({"ok": True, "screenshots": len(shots), "trailer_sha256": meta["video"]["sha256"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
