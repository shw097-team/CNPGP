import json
import shutil
from pathlib import Path

from scripts.verify_capability_registry import CAPABILITY_IDS, GATES, validate


ROOT = Path(__file__).resolve().parents[1]


def _mini_root(tmp_path: Path) -> Path:
    """Create a minimal root with the stack files, schemas and evidence stubs."""
    root = tmp_path / "mini"
    (root / "stack").mkdir(parents=True)
    (root / "contracts/domain").mkdir(parents=True)
    for name in (
        "provider-registry.json", "toolchain.lock.json", "provider-identity-crosswalk.json",
        "capability-registry.json", "provider-canonical-records.json",
        "provider-license-audit.json", "capability-taxonomy.json",
    ):
        shutil.copy2(ROOT / "stack" / name, root / "stack" / name)
    for name in (
        "provider.schema.json", "provider-registry.schema.json", "toolchain-lock.schema.json",
        "provider-canonical-records.schema.json", "capability-registry.schema.json",
    ):
        shutil.copy2(ROOT / "contracts/domain" / name, root / "contracts/domain" / name)
    reg = json.loads((ROOT / "stack/capability-registry.json").read_text(encoding="utf-8"))
    for cap in reg["capabilities"]:
        for ref in cap.get("evidence_refs", []):
            p = root / ref
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text("stub\n", encoding="utf-8")
    for rel in (
        "scripts/verify_full_landing.py",
        "tests/test_capability_registry.py",
        "tests/test_procedural_capabilities.py",
    ):
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("stub\n", encoding="utf-8")
    return root


def test_registry_valid_and_23_capabilities(tmp_path):
    root = _mini_root(tmp_path)
    res = validate(root)
    assert res["ok"] is True, res["errors"]
    assert res["rfcc_gate_pass_count"] == 10
    assert all(res["rfcc_gates"][name] for name in GATES)
    assert res["gaps_recorded"]["deferred_nonblocking_capabilities"] == []
    assert res["gaps_recorded"]["license_coverage_percent"] == 100.0
    assert res["gaps_recorded"]["license_missing_providers"] == []
    assert res["gaps_recorded"]["duplicate_tool_identity_count"] == 0
    assert res["gaps_recorded"]["critical_gaps"] == []


def test_missing_capability_rejected(tmp_path):
    root = _mini_root(tmp_path)
    p = root / "stack/capability-registry.json"
    reg = json.loads(p.read_text(encoding="utf-8"))
    reg["capabilities"] = reg["capabilities"][:-1]
    p.write_text(json.dumps(reg), encoding="utf-8")
    res = validate(root)
    assert res["ok"] is False
    assert "capability ids are not the exact 23 GPCR ids in order" in res["errors"]


def test_deferred_without_reactivation_rejected(tmp_path):
    root = _mini_root(tmp_path)
    p = root / "stack/capability-registry.json"
    reg = json.loads(p.read_text(encoding="utf-8"))
    for cap in reg["capabilities"]:
        if cap["capability_id"] == "terrain.generate":
            cap["disposition"] = "DEFER"
            cap["scope_class"] = "DEFERRED_FUTURE_SCOPE"
            cap["reactivation_condition"] = ""
    p.write_text(json.dumps(reg), encoding="utf-8")
    res = validate(root)
    assert res["ok"] is False
    assert any("DEFER needs reactivation_condition" in e for e in res["errors"])
    assert res["rfcc_gates"]["unresolved_critical_gap"] is False


def test_current_scope_cannot_be_deferred(tmp_path):
    root = _mini_root(tmp_path)
    p = root / "stack/capability-registry.json"
    reg = json.loads(p.read_text(encoding="utf-8"))
    for cap in reg["capabilities"]:
        if cap["capability_id"] == "audio.generate":
            cap["disposition"] = "DEFER"
            cap["reactivation_condition"] = "would be a silent downgrade"
    p.write_text(json.dumps(reg), encoding="utf-8")
    res = validate(root)
    assert res["ok"] is False
    assert any("current-scope capability cannot be deferred/NA" in e for e in res["errors"])


def test_bogus_provider_and_missing_evidence_rejected(tmp_path):
    root = _mini_root(tmp_path)
    p = root / "stack/capability-registry.json"
    reg = json.loads(p.read_text(encoding="utf-8"))
    reg["capabilities"][0]["provider_refs"] = ["not-a-real-provider"]
    reg["capabilities"][0]["evidence_refs"] = ["evidence/does-not-exist.json"]
    p.write_text(json.dumps(reg), encoding="utf-8")
    res = validate(root)
    assert res["ok"] is False
    assert any("provider ref not in provider-registry" in e for e in res["errors"])
    assert any("evidence ref missing" in e for e in res["errors"])


def test_build_delta_requires_justification(tmp_path):
    root = _mini_root(tmp_path)
    p = root / "stack/capability-registry.json"
    reg = json.loads(p.read_text(encoding="utf-8"))
    cap = reg["capabilities"][0]
    cap["disposition"] = "BUILD_DELTA"
    cap["build_justification"] = ""
    p.write_text(json.dumps(reg), encoding="utf-8")
    res = validate(root)
    assert res["ok"] is False
    assert any("BUILD_DELTA needs build_justification" in e for e in res["errors"])


def test_provider_schema_invalid_and_license_gap_fail_closed(tmp_path):
    root = _mini_root(tmp_path)
    p = root / "stack/provider-canonical-records.json"
    canon = json.loads(p.read_text(encoding="utf-8"))
    canon["records"][0]["unexpected_field"] = "not allowed by provider.schema.json"
    p.write_text(json.dumps(canon), encoding="utf-8")
    res = validate(root)
    assert res["ok"] is False
    assert any("canonical provider" in e for e in res["errors"])

    root2 = _mini_root(tmp_path / "b")
    lp = root2 / "stack/provider-license-audit.json"
    audit = json.loads(lp.read_text(encoding="utf-8"))
    audit["entries"] = [e for e in audit["entries"] if e["provider_id"] != "git"]
    lp.write_text(json.dumps(audit), encoding="utf-8")
    # remove cached canonical license for git too
    cp = root2 / "stack/provider-canonical-records.json"
    canon2 = json.loads(cp.read_text(encoding="utf-8"))
    for rec in canon2["records"]:
        if rec["provider_id"] == "git":
            rec["license"] = None
    cp.write_text(json.dumps(canon2), encoding="utf-8")
    res2 = validate(root2)
    assert res2["ok"] is False
    assert "git" in res2["gaps_recorded"]["license_missing_providers"]
    assert res2["rfcc_gates"]["license_coverage"] is False


def test_gate_ids_are_the_ten_rfcc_gates():
    from scripts.verify_capability_registry import CAPABILITY_IDS as IDS
    assert len(GATES) == 10
    assert len(IDS) == 23
    assert IDS == CAPABILITY_IDS
