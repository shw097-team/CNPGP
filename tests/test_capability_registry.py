import json
import shutil
from pathlib import Path

from scripts.verify_capability_registry import CAPABILITY_IDS, validate


ROOT = Path(__file__).resolve().parents[1]


def _mini_root(tmp_path: Path) -> Path:
    """Create a minimal root with the stack files and referenced evidence stubs."""
    root = tmp_path / "mini"
    (root / "stack").mkdir(parents=True)
    for name in ("provider-registry.json", "toolchain.lock.json", "provider-identity-crosswalk.json", "capability-registry.json"):
        shutil.copy2(ROOT / "stack" / name, root / "stack" / name)
    reg = json.loads((ROOT / "stack/capability-registry.json").read_text(encoding="utf-8"))
    for cap in reg["capabilities"]:
        for ref in cap.get("evidence_refs", []):
            p = root / ref
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text("stub\n", encoding="utf-8")
    for rel in ("scripts/verify_full_landing.py", "tests/test_capability_registry.py"):
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("stub\n", encoding="utf-8")
    return root


def test_registry_valid_and_23_capabilities(tmp_path):
    root = _mini_root(tmp_path)
    res = validate(root)
    assert res["ok"] is True, res["errors"]
    assert res["rfcc_gates"]["capability_coverage"] is True
    assert res["rfcc_gates"]["unresolved_critical_gap"] is True
    assert res["rfcc_gates"]["capability_coverage"] is True
    assert res["gaps_recorded"]["deferred_nonblocking_capabilities"] == [
        "terrain.generate", "physics.simulate", "navigation.solve"
    ]
    assert res["rfcc_gates"]["license_coverage"] is False
    assert res["gaps_recorded"]["license_coverage_percent"] == 63.64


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
            cap["reactivation_condition"] = ""
    p.write_text(json.dumps(reg), encoding="utf-8")
    res = validate(root)
    assert res["ok"] is False
    assert any("DEFER needs reactivation_condition" in e for e in res["errors"])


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


def test_gate_ids_are_the_ten_rfcc_gates():
    _, *rest = [None]
    from scripts.verify_capability_registry import GATES
    assert len(GATES) == 10
    assert len(CAPABILITY_IDS) == 23
