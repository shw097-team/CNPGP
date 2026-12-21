from __future__ import annotations

import importlib.util
import json
import atexit
import shutil
import uuid
from pathlib import Path

import pytest
from cnpgp.evolution import PROTECTED_PREFIXES, _is_protected


REPO_ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "verify_ambp_upgrade_test_target",
    REPO_ROOT / "scripts" / "verify_ambp_upgrade.py",
)
verifier = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(verifier)

_CLONES: list[Path] = []


def _cleanup_clones() -> None:
    for path in _CLONES:
        shutil.rmtree(path.parent, ignore_errors=True)


atexit.register(_cleanup_clones)


def _copy_file(src: Path, dst: Path) -> None:
    if src.is_dir():
        shutil.copytree(src, dst, dirs_exist_ok=True)
    else:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)


def clone_repo(tmp_path: Path) -> Path:
    # Keep the clone path short: Windows MAX_PATH can be exceeded when pytest's
    # sandboxed tmp_path prefix is combined with the nested archive paths.
    target = REPO_ROOT / ".tmp" / f"r4-{uuid.uuid4().hex[:10]}" / "repo"
    target.mkdir(parents=True, exist_ok=False)
    _CLONES.append(target)
    for dirname in ("AMBP", "source", "contracts", "stack", "profiles", "tests"):
        shutil.copytree(REPO_ROOT / dirname, target / dirname)
    for rel in (
        "verification/GENERICITY.md",
        "evidence/assets",
        "evidence/browser/browser-report.json",
        "evidence/delivery",
        "evidence/dogfood/iter04/summary.json",
        "aes-dogfood/summary.json",
    ):
        _copy_file(REPO_ROOT / rel, target / rel)
    return target


def _load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def _dump(path: Path, obj) -> None:
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def test_repository_ambp_r4_structural_validation_passes():
    result = verifier.validate(REPO_ROOT)
    assert result["ok"] is True, result["errors"]
    assert result["status"] == "STRUCTURAL_OK_NOT_FORMAL"
    assert result["formal_qualification"] is False
    assert result["host_authenticity_verified"] is False
    checks = result["checks"]
    assert checks["requirements"] == 32
    assert checks["cases_in_compiler_input"] == 52
    assert checks["dag_tasks"] == 24
    assert checks["lifecycle_rows"] == 100
    assert checks["pdqs_rows"] == 60
    assert checks["hard_gate_rows"] == 15
    assert checks["upgrade_case_rows"] == 33
    assert checks["provider_matrix_rows"] == 346
    assert checks["bundle_revision"] == "2026.12.21-r4"


def test_r4_governance_guard_lock_and_contracts_are_protected_paths():
    for path in (
        "AMBP/acceptance/cases.tsv",
        "AMBP/bundle/bundle.json",
        "AMBP/machine/machine_summary.json",
        "AMBP/sources.json",
        "contracts/cac/collaboration.json",
        "contracts/domain/pdqs-receipt.schema.json",
        "scripts/cnpgp_domain_guard.py",
        "scripts/verify_ambp_upgrade.py",
        "scripts/secret_scan.py",
        "stack/toolchain.lock.json",
        "profiles/production/godot-hybrid-3d.json",
        "verification/AMBP-R4-ACCEPTANCE.md",
    ):
        assert _is_protected(path, PROTECTED_PREFIXES), path


def test_source_attachment_hash_or_size_tamper_is_rejected(tmp_path: Path):
    root = clone_repo(tmp_path)
    source = root / "source" / "CNPGP_升級_討論.md"
    with source.open("ab") as handle:
        handle.write(b"\nTAMPER\n")
    result = verifier.validate(root)
    assert result["ok"] is False
    assert any("attachment bytes mismatch" in err or "attachment sha256 mismatch" in err for err in result["errors"])


def test_bundle_member_tamper_and_missing_member_are_rejected(tmp_path: Path):
    root = clone_repo(tmp_path)
    pack = root / "AMBP" / "bundle" / "packs" / "01-intent-outcomes.md"
    pack.write_text(pack.read_text(encoding="utf-8") + "\ntamper\n", encoding="utf-8")
    result = verifier.validate(root)
    assert result["ok"] is False
    assert any("bundle: digest mismatch packs/01-intent-outcomes.md" in err for err in result["errors"])

    root2 = clone_repo(tmp_path / "missing")
    (root2 / "AMBP" / "bundle" / "packs" / "04-implementation-verification.md").unlink()
    result2 = verifier.validate(root2)
    assert result2["ok"] is False
    assert any("bundle: missing member packs/04-implementation-verification.md" in err for err in result2["errors"])


def test_missing_lifecycle_or_pdqs_row_is_rejected(tmp_path: Path):
    root = clone_repo(tmp_path)
    lifecycle = root / "AMBP" / "upgrade" / "lifecycle.tsv"
    lines = lifecycle.read_text(encoding="utf-8").splitlines()
    lifecycle.write_text("\n".join(lines[:-1]) + "\n", encoding="utf-8")
    result = verifier.validate(root)
    assert result["ok"] is False
    assert any("lifecycle.tsv: must contain unique 001..100" in err for err in result["errors"])

    root2 = clone_repo(tmp_path / "pdqs")
    pdqs = root2 / "AMBP" / "upgrade" / "pdqs.tsv"
    lines = pdqs.read_text(encoding="utf-8").splitlines()
    pdqs.write_text("\n".join(lines[:-1]) + "\n", encoding="utf-8")
    result2 = verifier.validate(root2)
    assert result2["ok"] is False
    assert any("pdqs.tsv: must contain unique Q01.1..Q12.5" in err for err in result2["errors"])


def test_sources_missing_case_or_duplicate_requirement_is_rejected(tmp_path: Path):
    root = clone_repo(tmp_path)
    path = root / "AMBP" / "sources.json"
    sources = _load(path)
    sources["acceptance_cases"].pop()
    _dump(path, sources)
    result = verifier.validate(root)
    assert result["ok"] is False
    assert any("acceptance_cases must be AC01..AC19 + U-T01..U-T33" in err for err in result["errors"])

    root2 = clone_repo(tmp_path / "duplicate")
    path2 = root2 / "AMBP" / "sources.json"
    sources2 = _load(path2)
    sources2["requirements"].append(dict(sources2["requirements"][-1]))
    _dump(path2, sources2)
    result2 = verifier.validate(root2)
    assert result2["ok"] is False
    assert any("requirements must be unique contiguous CNPGP-R01..R32" in err for err in result2["errors"])


def test_oirp_missing_requirement_or_bad_quote_is_rejected(tmp_path: Path):
    root = clone_repo(tmp_path)
    atoms_path = root / "AMBP" / "OIRP-ATOMS.jsonl"
    atoms = [json.loads(line) for line in atoms_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    atoms[0]["mapped_requirements"] = []
    atoms_path.write_text(
        "\n".join(json.dumps(atom, ensure_ascii=False, sort_keys=True) for atom in atoms) + "\n",
        encoding="utf-8",
    )
    result = verifier.validate(root)
    assert result["ok"] is False
    assert any("atom without mapped requirement" in err for err in result["errors"])

    root2 = clone_repo(tmp_path / "quote")
    atoms_path2 = root2 / "AMBP" / "OIRP-ATOMS.jsonl"
    atoms2 = [json.loads(line) for line in atoms_path2.read_text(encoding="utf-8").splitlines() if line.strip()]
    atoms2[0]["quote"] = "this quote is not in the authorized source segment"
    atoms_path2.write_text(
        "\n".join(json.dumps(atom, ensure_ascii=False, sort_keys=True) for atom in atoms2) + "\n",
        encoding="utf-8",
    )
    result2 = verifier.validate(root2)
    assert result2["ok"] is False
    assert any("verbatim quote not found" in err for err in result2["errors"])


def test_zero_digest_directory_schema_and_wrong_versions_are_rejected(tmp_path: Path):
    root = clone_repo(tmp_path)
    lock_path = root / "stack" / "toolchain.lock.json"
    lock = _load(lock_path)
    lock["providers"][0]["digest"] = "0" * 64
    _dump(lock_path, lock)
    result = verifier.validate(root)
    assert result["ok"] is False
    assert any("digest must be nonzero sha256" in err for err in result["errors"])

    root2 = clone_repo(tmp_path / "schema")
    lock_path2 = root2 / "stack" / "toolchain.lock.json"
    lock2 = _load(lock_path2)
    lock2["providers"][0]["schemaDigest"] = "contracts/domain"
    _dump(lock_path2, lock2)
    result2 = verifier.validate(root2)
    assert result2["ok"] is False
    assert any("schemaDigest must be sha256" in err for err in result2["errors"])

    root3 = clone_repo(tmp_path / "pin")
    cac_path = root3 / "contracts" / "cac" / "collaboration.json"
    cac = _load(cac_path)
    cac["controller"]["candidateAdmittedVersion"] = "0.5.0"
    _dump(cac_path, cac)
    result3 = verifier.validate(root3)
    assert result3["ok"] is False
    assert any("controller.candidateAdmittedVersion" in err for err in result3["errors"])


def test_provider_or_godot_profile_overclaim_is_rejected(tmp_path: Path):
    root = clone_repo(tmp_path)
    registry_path = root / "stack" / "provider-registry.json"
    registry = _load(registry_path)
    registry["providers"][0]["qualification_status"] = "QUALIFIED"
    registry["providers"][0]["active_allowed"] = True
    _dump(registry_path, registry)
    result = verifier.validate(root)
    assert result["ok"] is False
    assert any("overclaims qualification" in err for err in result["errors"])
    assert any("active_allowed must be false" in err for err in result["errors"])

    root2 = clone_repo(tmp_path / "godot")
    profile_path = root2 / "profiles" / "production" / "godot-hybrid-3d.json"
    profile = _load(profile_path)
    profile["lock_digest"] = "a" * 64
    profile["qualification_receipt"] = "claimed-qualified"
    profile["publicRelease"] = True
    _dump(profile_path, profile)
    result2 = verifier.validate(root2)
    assert result2["ok"] is False
    assert any("godot-hybrid-3d.lock_digest" in err for err in result2["errors"])
    assert any("godot-hybrid-3d.publicRelease" in err for err in result2["errors"])


def test_acceptance_pass_without_evidence_or_formal_status_is_rejected(tmp_path: Path):
    root = clone_repo(tmp_path)
    cases_path = root / "AMBP" / "acceptance" / "cases.tsv"
    lines = cases_path.read_text(encoding="utf-8").splitlines()
    header = lines[0].split("\t")
    idx = {name: i for i, name in enumerate(header)}
    rows = [line.split("\t") for line in lines[1:]]
    target = next(row for row in rows if row[idx["id"]] == "U-T33")
    target[idx["status"]] = "PASS_LOCAL_STRUCTURAL_R4"
    target[idx["r4_disposition"]] = "PASS_LOCAL_STRUCTURAL_R4"
    target[idx["evidence"]] = "evidence/ambp-upgrade-r4/not-there.json"
    cases_path.write_text(
        "\n".join(["\t".join(header)] + ["\t".join(row) for row in rows]) + "\n",
        encoding="utf-8",
    )
    result = verifier.validate(root)
    assert result["ok"] is False
    assert any("missing evidence evidence/ambp-upgrade-r4/not-there.json" in err for err in result["errors"])

    root2 = clone_repo(tmp_path / "formal")
    cases_path2 = root2 / "AMBP" / "acceptance" / "cases.tsv"
    text = cases_path2.read_text(encoding="utf-8")
    cases_path2.write_text(text.replace("PASS_LOCAL\t", "PASS_FORMAL\t", 1), encoding="utf-8")
    result2 = verifier.validate(root2)
    assert result2["ok"] is False
    assert any("forbidden claim status" in err for err in result2["errors"])
