from __future__ import annotations

import importlib.util
import json
import shutil
import uuid
from pathlib import Path

import atexit


REPO_ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "verify_ambp_upgrade_r5_test_target", REPO_ROOT / "scripts" / "verify_ambp_upgrade.py"
)
verifier = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(verifier)

_CLONES: list[Path] = []


def _cleanup() -> None:
    for path in _CLONES:
        shutil.rmtree(path.parent, ignore_errors=True)


atexit.register(_cleanup)


def clone_repo(tmp_path: Path) -> Path:
    target = REPO_ROOT / ".tmp" / f"r5-{uuid.uuid4().hex[:10]}" / "repo"
    target.mkdir(parents=True, exist_ok=False)
    _CLONES.append(target)
    for dirname in (
        "AMBP", "source", "contracts", "stack", "profiles", "scripts",
        "evidence", "verification", "src", "tests",
    ):
        shutil.copytree(REPO_ROOT / dirname, target / dirname)
    return target


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def dump(path: Path, obj) -> None:
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def test_current_ambp_r5_structural_validation_passes():
    result = verifier.validate(REPO_ROOT)
    assert result["ok"] is True, result["errors"]
    assert result["status"] == "STRUCTURAL_OK_NOT_FORMAL"
    assert result["formal_qualification"] is False
    assert result["host_authenticity_verified"] is False
    checks = result["checks"]
    assert checks["requirements"] == 44
    assert checks["cases_in_compiler_input"] == 64
    assert checks["dag_tasks"] == 35
    assert checks["bundle_revision"] == "2026.12.21-r5"
    assert checks["r4_archive_bundle_digest"] == (
        "e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e"
    )
    assert checks["r4_archive_legacy_tsv_immutable"] is True
    assert checks["oirp_atoms"] == 18
    assert checks["r5_acceptance_rows"] == 64
    assert checks["qa_semantic_hold"]["pass_mismatch_count"] == 55
    assert checks["qa_semantic_hold"]["gate_mismatch_count"] == 15


def test_protected_r5_paths_cover_guards_and_current_truth():
    from cnpgp.evolution import PROTECTED_PREFIXES, _is_protected

    for rel in (
        "AMBP/sources.json",
        "AMBP/bundle/bundle.json",
        "AMBP/current/current-status.json",
        "AMBP/r5/acceptance-cases.tsv",
        "AMBP/r5/semantic-audit.json",
        "AMBP/r5/stack-binding.json",
        "scripts/ambp_r5_guard.py",
        "scripts/verify_ambp_upgrade.py",
        "verification/AMBP-R5-ACCEPTANCE.md",
    ):
        assert _is_protected(rel, PROTECTED_PREFIXES), rel


def test_sources_attachment_and_bundle_tamper_are_rejected(tmp_path):
    root = clone_repo(tmp_path)
    source = root / "source" / "CNPGP_升級_討論.md"
    with source.open("ab") as handle:
        handle.write(b"\nTAMPER\n")
    result = verifier.validate(root)
    assert result["ok"] is False
    assert any("attachment sha256 mismatch" in e or "attachment bytes mismatch" in e for e in result["errors"])

    root2 = clone_repo(tmp_path / "bundle")
    pack = root2 / "AMBP" / "bundle" / "packs" / "01-intent-outcomes.md"
    pack.write_text(pack.read_text(encoding="utf-8") + "\ntamper\n", encoding="utf-8")
    result2 = verifier.validate(root2)
    assert result2["ok"] is False
    assert any("bundle: digest mismatch packs/01-intent-outcomes.md" in e for e in result2["errors"])


def test_archived_r4_and_historical_tsv_tamper_are_rejected(tmp_path):
    root = clone_repo(tmp_path)
    archived = root / "AMBP" / "archive" / "sources-2026.12.21-r4.json"
    archived.write_text(archived.read_text(encoding="utf-8") + "\n", encoding="utf-8")
    result = verifier.validate(root)
    assert result["ok"] is False
    assert any("archive r4" in e for e in result["errors"])

    root2 = clone_repo(tmp_path / "historical")
    pdqs = root2 / "AMBP" / "upgrade" / "pdqs.tsv"
    pdqs.write_text(pdqs.read_text(encoding="utf-8").replace("NOT_RUN", "PASS"), encoding="utf-8")
    result2 = verifier.validate(root2)
    assert result2["ok"] is False
    assert any("historical baseline changed" in e for e in result2["errors"])


def test_missing_lifecycle_or_r5_case_is_rejected(tmp_path):
    root = clone_repo(tmp_path)
    life = root / "AMBP" / "current" / "lifecycle.tsv"
    life.write_text("\n".join(life.read_text(encoding="utf-8").splitlines()[:-1]) + "\n", encoding="utf-8")
    result = verifier.validate(root)
    assert result["ok"] is False
    assert any("must contain unique 001..100" in e for e in result["errors"])

    root2 = clone_repo(tmp_path / "case")
    cases = root2 / "AMBP" / "r5" / "acceptance-cases.tsv"
    cases.write_text("\n".join(cases.read_text(encoding="utf-8").splitlines()[:-1]) + "\n", encoding="utf-8")
    result2 = verifier.validate(root2)
    assert result2["ok"] is False
    assert any("r5 acceptance: IDs" in e for e in result2["errors"])


def test_oirp_orphan_or_bad_quote_is_rejected(tmp_path):
    root = clone_repo(tmp_path)
    atoms_path = root / "AMBP" / "OIRP-ATOMS.jsonl"
    atoms = [json.loads(line) for line in atoms_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    atoms[0]["mapped_requirements"] = []
    atoms_path.write_text(
        "\n".join(json.dumps(a, ensure_ascii=False, sort_keys=True) for a in atoms) + "\n",
        encoding="utf-8",
    )
    result = verifier.validate(root)
    assert result["ok"] is False
    assert any("atom without mapped requirement" in e for e in result["errors"])

    root2 = clone_repo(tmp_path / "quote")
    atoms_path2 = root2 / "AMBP" / "OIRP-ATOMS.jsonl"
    atoms2 = [json.loads(line) for line in atoms_path2.read_text(encoding="utf-8").splitlines() if line.strip()]
    r5 = next(a for a in atoms2 if a.get("id") == "OIRP-R5-01")
    r5["quote"] = "quote-not-present-in-authorized-owner-file"
    atoms_path2.write_text(
        "\n".join(json.dumps(a, ensure_ascii=False, sort_keys=True) for a in atoms2) + "\n",
        encoding="utf-8",
    )
    result2 = verifier.validate(root2)
    assert result2["ok"] is False
    assert any("verbatim quote not found" in e for e in result2["errors"])


def test_current_overlay_cannot_turn_hold_into_pass(tmp_path):
    root = clone_repo(tmp_path)
    path = root / "AMBP" / "current" / "pdqs.tsv"
    text = path.read_text(encoding="utf-8")
    path.write_text(text.replace("\tHOLD_SEMANTIC_CHAIN\t", "\tPASS\t", 1), encoding="utf-8")
    result = verifier.validate(root)
    assert result["ok"] is False
    assert any("all rows must remain HOLD_SEMANTIC_CHAIN" in e for e in result["errors"])


def test_stack_binding_rejects_stale_aes_or_old_ckrs_tree(tmp_path):
    root = clone_repo(tmp_path)
    binding_path = root / "AMBP" / "r5" / "stack-binding.json"
    binding = load(binding_path)
    binding["current"]["aes"]["version"] = "0.7.0"
    dump(binding_path, binding)
    result = verifier.validate(root)
    assert result["ok"] is False
    assert any("STACK_BINDING_AES_VERSION_MISMATCH" in e for e in result["errors"])

    root2 = clone_repo(tmp_path / "ckrs")
    doc_path = root2 / "evidence" / "ambp-upgrade-r5" / "ckrs-v060-version.json"
    doc = load(doc_path)
    doc["plugin_tree_sha256"] = "df242325f454a6bd7f9a1ac31e4276dbbc295aec88e5268afbfb7dfb236cd024"
    dump(doc_path, doc)
    result2 = verifier.validate(root2)
    assert result2["ok"] is False
    assert any("STACK_BINDING_CKRS_RECEIPT_TREE_MISMATCH" in e for e in result2["errors"])


def test_tool_or_provider_overclaim_and_zero_digest_are_rejected(tmp_path):
    root = clone_repo(tmp_path)
    registry_path = root / "stack" / "provider-registry.json"
    registry = load(registry_path)
    registry["providers"][0]["qualification_status"] = "QUALIFIED"
    registry["providers"][0]["active_allowed"] = True
    dump(registry_path, registry)
    result = verifier.validate(root)
    assert result["ok"] is False
    assert any("overclaims qualification/active" in e for e in result["errors"])

    root2 = clone_repo(tmp_path / "zero")
    lock_path = root2 / "stack" / "toolchain.lock.json"
    lock = load(lock_path)
    lock["providers"][0]["digest"] = "0" * 64
    dump(lock_path, lock)
    result2 = verifier.validate(root2)
    assert result2["ok"] is False
    assert any("must be nonzero sha256" in e for e in result2["errors"])


def test_acceptance_evidence_or_formal_overclaim_is_rejected(tmp_path):
    root = clone_repo(tmp_path)
    cases = root / "AMBP" / "r5" / "acceptance-cases.tsv"
    lines = cases.read_text(encoding="utf-8").splitlines()
    header = lines[0].split("\t")
    idx = {name: i for i, name in enumerate(header)}
    rows = [line.split("\t") for line in lines[1:]]
    row = next(r for r in rows if r[idx["id"]] == "CNPGP-R5-AC-01")
    row[idx["evidence"]] = "evidence/not-there.json"
    cases.write_text("\n".join(["\t".join(header)] + ["\t".join(r) for r in rows]) + "\n", encoding="utf-8")
    result = verifier.validate(root)
    assert result["ok"] is False
    assert any("missing evidence" in e for e in result["errors"])

    root2 = clone_repo(tmp_path / "formal")
    cases2 = root2 / "AMBP" / "r5" / "acceptance-cases.tsv"
    text = cases2.read_text(encoding="utf-8")
    cases2.write_text(text.replace("PASS_LOCAL_STRUCTURAL_R5", "PASS_FORMAL", 1), encoding="utf-8")
    result2 = verifier.validate(root2)
    assert result2["ok"] is False
    assert any("forbidden status" in e or "must be PASS_LOCAL_STRUCTURAL_R5" in e for e in result2["errors"])
