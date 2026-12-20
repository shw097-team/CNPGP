from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest

from cnpgp.assets import build_assets, load_recipe, verify_assets
from cnpgp.canon import CnpgpError


def recipe():
    return {
        "schema_version": 1,
        "recipe_id": "test-glyphs",
        "generator": "cnpgp.svg-glyph.v1",
        "license": "LicenseRef-CNPGP-Original",
        "source_refs": ["generators/svg-glyph-v1.md"],
        "assets": [
            {"id": "lantern_one", "kind": "lantern", "seed": 42, "palette": ["#ffcc66", "#1c7ed6", "#0b2239", "#fff4cf"], "label": "Lantern One"},
            {"id": "banner_two", "kind": "banner", "seed": 4294967295, "palette": ["#c7f9cc", "#2a9d8f", "#123c35", "#ffd166"], "label": "Banner Two"},
        ],
    }


def write_recipe(path: Path, data: dict) -> Path:
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


def test_same_seed_rebuild_is_reused_and_verified(tmp_path: Path):
    rp = write_recipe(tmp_path / "recipe.json", recipe())
    out = tmp_path / "generated"
    first = build_assets(rp, out)
    assert first["reused"] is False
    assert len(first["manifest"]["assets"]) == 2
    for row in first["manifest"]["assets"]:
        assert row["finite"] is True
        assert row["bounds"] == [0, 0, 256, 256]
        assert row["source"] == "code-generated"
        assert (out / row["path"]).is_file()
    second = build_assets(rp, out)
    assert second["reused"] is True
    assert second["manifest"]["manifest_digest"] == first["manifest"]["manifest_digest"]
    ver = verify_assets(out / "manifest.json", out, recipe_path=rp)
    assert ver["ok"] is True and ver["count"] == 2


def test_cache_tamper_rejected_and_repair_rebuilds_atomically(tmp_path: Path):
    rp = write_recipe(tmp_path / "recipe.json", recipe())
    out = tmp_path / "generated"
    first = build_assets(rp, out)
    (out / "lantern_one.svg").write_text("<svg>tampered</svg>", encoding="utf-8")
    with pytest.raises(CnpgpError) as exc:
        verify_assets(out / "manifest.json", out)
    assert exc.value.code == "CACHE_TAMPER"
    with pytest.raises(CnpgpError) as exc:
        build_assets(rp, out)
    assert exc.value.code == "CACHE_TAMPER"
    repaired = build_assets(rp, out, repair=True)
    assert repaired["repaired"] is True
    assert repaired["manifest"]["manifest_digest"] == first["manifest"]["manifest_digest"]
    verify_assets(out / "manifest.json", out)


@pytest.mark.parametrize(
    "mutate,code",
    [
        (lambda r: r["assets"][0].update(seed=-1), "ASSET_SEED_INVALID"),
        (lambda r: r["assets"][0].update(kind="external_mesh"), "ASSET_KIND_UNSUPPORTED"),
        (lambda r: r["assets"][1].update(id="lantern_one"), "ASSET_ID_DUPLICATE"),
        (lambda r: r["assets"][0].update(cnClass="CN-0"), "EXTERNAL_ASSET_APPROVAL_MISSING"),
        (lambda r: r.update(license="LicenseRef-ThirdParty"), "RECIPE_LICENSE_INVALID"),
        (lambda r: r["assets"][0].update(palette=["red", "#ffffff"]), "ASSET_PALETTE_INVALID"),
    ],
)
def test_malformed_assets_fail_closed(tmp_path: Path, mutate, code):
    data = copy.deepcopy(recipe())
    mutate(data)
    rp = write_recipe(tmp_path / "bad.json", data)
    with pytest.raises(CnpgpError) as exc:
        load_recipe(rp)
    assert exc.value.code == code


def test_unlisted_or_escaped_manifest_path_rejected(tmp_path: Path):
    rp = write_recipe(tmp_path / "recipe.json", recipe())
    out = tmp_path / "generated"
    build_assets(rp, out)
    manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
    manifest["assets"][0]["path"] = "../escape.svg"
    (out / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    with pytest.raises(CnpgpError) as exc:
        verify_assets(out / "manifest.json", out)
    assert exc.value.code in ("CACHE_TAMPER", "PATH_INVALID")

