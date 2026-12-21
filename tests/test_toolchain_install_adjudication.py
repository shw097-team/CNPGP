from __future__ import annotations

import atexit
import importlib.util
import json
import shutil
import uuid
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "verify_toolchain_install_adjudication_test_target",
    REPO_ROOT / "scripts" / "verify_toolchain_install_adjudication.py",
)
verifier = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(verifier)

_CLONES: list[Path] = []


def _cleanup() -> None:
    for path in _CLONES:
        shutil.rmtree(path.parent, ignore_errors=True)


atexit.register(_cleanup)


def clone_minimal_repo(tmp_path: Path) -> Path:
    target = REPO_ROOT / ".tmp" / f"tl-{uuid.uuid4().hex[:10]}" / "repo"
    target.mkdir(parents=True, exist_ok=False)
    _CLONES.append(target)
    files = [
        "AMBP/upgrade/toolchain-installation-adjudication.json",
        "AMBP/upgrade/toolchain-installation-adjudication.tsv",
        "AMBP/upgrade/toolchain-installation-adjudication.schema.json",
        "stack/provider-registry.json",
        "profiles/production/godot-hybrid-3d.json",
        "AMBP/machine/checkrun_contract.tsv",
        "AMBP/MASTER-BLUEPRINT.md",
        "AMBP/README.md",
        "AMBP/HANDOFF-AMBP-R4.md",
        "PLAN.md",
        "TASKS.md",
        "verification/AMBP-R4-ACCEPTANCE.md",
    ]
    for rel in files:
        src = REPO_ROOT / rel
        if not src.exists():
            # The schema file is informational for this verifier; tolerate it
            # only if a future refactor moves it outside the repo.
            continue
        dst = target / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    return target


def _load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def _dump(path: Path, obj) -> None:
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _tool(tools: list[dict], tool_id: str) -> dict:
    return next(item for item in tools if item.get("tool_id") == tool_id)


def test_repository_toolchain_installation_adjudication_passes():
    result = verifier.validate(REPO_ROOT)
    assert result["ok"] is True, result["errors"]
    assert result["status"] == "ADJUDICATION_VERIFIED_LOCAL_NOT_INSTALL"
    assert result["actual_install_performed"] is False
    checks = result["checks"]
    assert checks["selected_provider_count"] == 12
    assert checks["selected_providers_covered"] == 12
    assert checks["mandatory_before_T_U05"] == 7
    assert checks["mandatory_before_T_U06"] == 4
    assert checks["shared_before_T_U09"] == 5
    assert checks["actual_installs"] == 0


def test_selected_provider_cannot_be_omitted_from_adjudication(tmp_path: Path):
    root = clone_minimal_repo(tmp_path)
    path = root / "AMBP" / "upgrade" / "toolchain-installation-adjudication.json"
    adj = _load(path)
    _tool(adj["tools"], "CN-TL-GODOT-EDITOR")["registry_provider_ids"] = []
    _dump(path, adj)
    result = verifier.validate(root)
    assert result["ok"] is False
    assert any("selected providers without install decision" in err for err in result["errors"])


def test_mandatory_profile_tool_cannot_be_downgraded_to_conditional_or_reference(tmp_path: Path):
    root = clone_minimal_repo(tmp_path)
    path = root / "AMBP" / "upgrade" / "toolchain-installation-adjudication.json"
    adj = _load(path)
    _tool(adj["tools"], "CN-TL-GODOT-EDITOR")["install_decision"] = "CONDITIONAL_INSTALL_ON_TRIGGER"
    _dump(path, adj)
    result = verifier.validate(root)
    assert result["ok"] is False
    assert any("must require install/attempt" in err for err in result["errors"])


def test_profile_ref_cannot_be_removed_or_disappear_from_mandatory_gate(tmp_path: Path):
    root = clone_minimal_repo(tmp_path)
    path = root / "AMBP" / "upgrade" / "toolchain-installation-adjudication.json"
    adj = _load(path)
    _tool(adj["tools"], "CN-TL-BLENDER")["profile_refs"] = []
    _dump(path, adj)
    result = verifier.validate(root)
    assert result["ok"] is False
    assert any("profile_ref blender must map to exactly one" in err for err in result["errors"])


def test_no_adjudication_entry_may_claim_installed_in_r4_or_installed_without_receipt(tmp_path: Path):
    root = clone_minimal_repo(tmp_path)
    path = root / "AMBP" / "upgrade" / "toolchain-installation-adjudication.json"
    adj = _load(path)
    _tool(adj["tools"], "CN-TL-FFMPEG")["installed_in_r4"] = True
    _tool(adj["tools"], "CN-TL-FFMPEG")["current_install_state"] = "PASS"
    _dump(path, adj)
    result = verifier.validate(root)
    assert result["ok"] is False
    assert any("cannot claim installed_in_r4=true" in err for err in result["errors"])


def test_install_gate_cannot_be_marked_pass_before_actual_receipts(tmp_path: Path):
    root = clone_minimal_repo(tmp_path)
    path = root / "AMBP" / "upgrade" / "toolchain-installation-adjudication.json"
    adj = _load(path)
    next(g for g in adj["install_gates"] if g["gate_id"] == "TG-INSTALL-01")["status"] = "PASS"
    _dump(path, adj)
    result = verifier.validate(root)
    assert result["ok"] is False
    assert any("TG-INSTALL-01 status must be NOT_RUN" in err for err in result["errors"])


def test_checkrun_gate_rows_are_required(tmp_path: Path):
    root = clone_minimal_repo(tmp_path)
    path = root / "AMBP" / "machine" / "checkrun_contract.tsv"
    lines = [line for line in path.read_text(encoding="utf-8").splitlines() if "cnpgp-tg-install-01" not in line]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    result = verifier.validate(root)
    assert result["ok"] is False
    assert any("checkrun: missing cnpgp-tg-install-01-toolchain-install" in err for err in result["errors"])


def test_agent_kit_attempt_fallback_and_godogen_assets_cr25_are_mandatory(tmp_path: Path):
    root = clone_minimal_repo(tmp_path)
    path = root / "AMBP" / "upgrade" / "toolchain-installation-adjudication.json"
    adj = _load(path)
    _tool(adj["tools"], "CN-TL-GODOT-AGENT-KIT")["fallback_if_unavailable"] = None
    _tool(adj["tools"], "CN-TL-GODOGEN-ASSETS")["install_decision"] = "CONDITIONAL_INSTALL_ON_TRIGGER"
    _dump(path, adj)
    result = verifier.validate(root)
    assert result["ok"] is False
    assert any("Godot Agent Kit must be INSTALL_ATTEMPT_REQUIRED" in err for err in result["errors"])
    assert any("godogen_assets must explicitly resolve CR-25" in err for err in result["errors"])


def test_duplicate_registry_mapping_is_rejected(tmp_path: Path):
    root = clone_minimal_repo(tmp_path)
    path = root / "AMBP" / "upgrade" / "toolchain-installation-adjudication.json"
    adj = _load(path)
    _tool(adj["tools"], "CN-TL-FFMPEG")["registry_provider_ids"].append("godot")
    _dump(path, adj)
    result = verifier.validate(root)
    assert result["ok"] is False
    assert any("mapped to multiple tools" in err for err in result["errors"])


def test_docs_and_plan_must_reference_the_install_gate(tmp_path: Path):
    root = clone_minimal_repo(tmp_path)
    plan = root / "PLAN.md"
    plan.write_text(plan.read_text(encoding="utf-8").replace("TG-INSTALL-01", "REMOVED"), encoding="utf-8")
    result = verifier.validate(root)
    assert result["ok"] is False
    assert any("PLAN.md missing token TG-INSTALL-01" in err for err in result["errors"])
