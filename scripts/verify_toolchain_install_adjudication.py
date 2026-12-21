#!/usr/bin/env python3
"""Fail-closed verifier for the AMBP toolchain installation adjudication.

It proves that Selected tools are not silently forgotten and that the
mandatory install/attempt gates are wired into AMBP/checkrun/profile/docs.
It does not install anything and never claims formal qualification.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


ROOT_DEFAULT = Path(__file__).resolve().parents[1]
EXPECTED_GATES = {
    "TG-INSTALL-01": (
        "T-U05",
        [
            "CN-TL-GODOT-EDITOR",
            "CN-TL-GODOT-EXPORT-TEMPLATES",
            "CN-TL-BLENDER",
            "CN-TL-GLTF-VALIDATOR",
            "CN-TL-GUT",
            "CN-TL-GODOT-AGENT-KIT",
            "CN-TL-FFMPEG",
        ],
    ),
    "TG-INSTALL-02": (
        "T-U06",
        [
            "CN-TL-PILLOW",
            "CN-TL-TRIMESH",
            "CN-TL-GODOGEN",
            "CN-TL-GODOGEN-ASSETS",
        ],
    ),
    "TG-INSTALL-03": (
        "T-U09",
        [
            "CN-TL-OSV-SCANNER",
            "CN-TL-REUSE-TOOL",
            "CN-TL-SPDX",
            "CN-TL-CYCLONEDX",
            "CN-TL-SLSA",
        ],
    ),
}
EXPECTED_PROFILE_REFS = {
    "godot-editor",
    "godot-export-templates",
    "blender",
    "gltf-validator",
    "gut",
    "godot-agent-kit",
    "ffmpeg",
}
ALLOWED_DECISIONS = {
    "INSTALL_REQUIRED",
    "INSTALL_ATTEMPT_REQUIRED",
    "VERIFY_SHARED_AVAILABILITY",
    "CONDITIONAL_INSTALL_ON_TRIGGER",
    "NO_INSTALL_FORMAT_STANDARD",
    "HOLD_CR25_DECIDE_BEFORE_GATE",
    "DO_NOT_INSTALL_ALTERNATIVE_HOLD",
    "DO_NOT_INSTALL_GATED_OFF",
    "DO_NOT_INSTALL_REFERENCE_ONLY",
    "EXISTING_REUSE_VERIFIED",
}
REQUIRED_TOOL_FIELDS = (
    "tool_id",
    "display_name",
    "group",
    "registry_provider_ids",
    "profile_refs",
    "install_decision",
    "install_required_before",
    "install_attempt_required",
    "install_gate",
    "owner",
    "current_install_state",
    "installed_in_r4",
    "installed_verified",
    "verification_required",
    "evidence_required",
    "fallback_if_unavailable",
)
REQUIRED_CHECKRUN = {
    "cnpgp-tg-install-01-toolchain-install": ("NOT_RUN", "HOLD T-U05"),
    "cnpgp-tg-install-02-asset-toolchain": ("NOT_RUN", "HOLD T-U06"),
    "cnpgp-tg-install-03-shared-supply": ("NOT_RUN", "HOLD T-U09"),
}
DOC_REQUIREMENTS = {
    "AMBP/MASTER-BLUEPRINT.md": ("TOOLCHAIN-INSTALLATION-ADJUDICATION.md", "TG-INSTALL-01"),
    "AMBP/README.md": ("TOOLCHAIN-INSTALLATION-ADJUDICATION.md", "TG-INSTALL-01"),
    "AMBP/HANDOFF-AMBP-R4.md": ("TG-INSTALL-01", "T-U04B"),
    "PLAN.md": ("TG-INSTALL-01", "T-U04B"),
    "TASKS.md": ("TG-INSTALL-01", "T-U04B"),
    "verification/AMBP-R4-ACCEPTANCE.md": ("TOOLCHAIN-INSTALLATION-ADJUDICATION", "TG-INSTALL-01"),
}


def load_json(path: Path, errors: list[str], label: str) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        errors.append(f"{label}: unreadable JSON: {exc}")
        return None


def read_tsv(path: Path, errors: list[str], label: str) -> tuple[list[str], list[dict[str, str]]]:
    if not path.is_file():
        errors.append(f"{label}: missing file")
        return [], []
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines:
        errors.append(f"{label}: empty")
        return [], []
    header = lines[0].split("\t")
    rows: list[dict[str, str]] = []
    for number, line in enumerate(lines[1:], start=2):
        if not line.strip():
            continue
        cells = line.split("\t")
        if len(cells) != len(header):
            errors.append(f"{label}: line {number} width mismatch")
            continue
        rows.append(dict(zip(header, cells)))
    return header, rows


def validate(root: str | Path = ROOT_DEFAULT) -> dict[str, Any]:
    root_path = Path(root).resolve()
    errors: list[str] = []
    adj = load_json(
        root_path / "AMBP" / "upgrade" / "toolchain-installation-adjudication.json",
        errors,
        "toolchain-installation-adjudication.json",
    )
    registry = load_json(
        root_path / "stack" / "provider-registry.json",
        errors,
        "provider-registry.json",
    )
    profile = load_json(
        root_path / "profiles" / "production" / "godot-hybrid-3d.json",
        errors,
        "godot-hybrid-3d.json",
    )
    if not isinstance(adj, dict) or not isinstance(registry, dict) or not isinstance(profile, dict):
        return {
            "schema_version": 1,
            "kind": "CNPGP_TOOLCHAIN_ADJUDICATION_VERIFICATION",
            "status": "FAIL_CLOSED",
            "ok": False,
            "errors": errors,
        }
    if adj.get("schema_version") != 1 or adj.get("kind") != "CNPGP_TOOLCHAIN_INSTALLATION_ADJUDICATION":
        errors.append("adjudication: schema/kind mismatch")
    if adj.get("status") != "INITIAL_RULING_ACTIVE_FOR_T-U04B":
        errors.append("adjudication: status mismatch")
    authority = adj.get("authority") or {}
    if authority.get("controller") != "AES" or authority.get("canonical_writer") != "Main":
        errors.append("adjudication: authority must remain AES/Main")
    if authority.get("actual_install_performed_this_turn") is not False:
        errors.append("adjudication: must not claim installation in this turn")
    rules = adj.get("rules") or {}
    expected_rules = {
        "selected_is_not_installed": True,
        "named_is_not_installed": True,
        "profile_artifact_is_not_install": True,
        "no_silent_skip": True,
        "installed_during_this_turn": False,
    }
    for key, expected in expected_rules.items():
        if rules.get(key) != expected:
            errors.append(f"adjudication.rules.{key}: expected {expected!r}")

    tools = adj.get("tools") or []
    if not isinstance(tools, list) or not tools:
        errors.append("adjudication: tools must be non-empty")
        tools = []
    by_id: dict[str, dict[str, Any]] = {}
    registry_map: dict[str, str] = {}
    profile_map: dict[str, list[str]] = {}
    for item in tools:
        if not isinstance(item, dict):
            errors.append("adjudication: tool entry not object")
            continue
        for field in REQUIRED_TOOL_FIELDS:
            if field not in item:
                errors.append(f"adjudication: {item.get('tool_id')} missing {field}")
        tool_id = item.get("tool_id")
        if not isinstance(tool_id, str) or not tool_id:
            errors.append("adjudication: invalid tool_id")
            continue
        if tool_id in by_id:
            errors.append(f"adjudication: duplicate tool_id {tool_id}")
        by_id[tool_id] = item
        if item.get("install_decision") not in ALLOWED_DECISIONS:
            errors.append(f"adjudication: invalid decision on {tool_id}")
        if item.get("owner") != "Main":
            errors.append(f"adjudication: {tool_id} owner must be Main")
        if item.get("installed_in_r4") is not False:
            errors.append(f"adjudication: {tool_id} cannot claim installed_in_r4=true")
        if item.get("installed_verified") is True and item.get("group") != "F_EXISTING_REUSE":
            errors.append(f"adjudication: non-existing tool {tool_id} claims installed_verified=true")
        for rid in item.get("registry_provider_ids") or []:
            if rid in registry_map:
                errors.append(f"adjudication: registry provider {rid} mapped to multiple tools")
            registry_map[rid] = tool_id
        for ref in item.get("profile_refs") or []:
            profile_map.setdefault(ref, []).append(tool_id)

    selected_ids = sorted(
        p.get("provider_id")
        for p in registry.get("providers", [])
        if p.get("minimum_state") == "Selected"
    )
    missing_selected = sorted(set(selected_ids) - set(registry_map))
    if missing_selected:
        errors.append(f"adjudication: selected providers without install decision: {missing_selected}")
    coverage = adj.get("selected_registry_coverage") or {}
    if coverage.get("selected_provider_ids") != selected_ids:
        errors.append("adjudication: selected_registry_coverage selected list differs from registry")
    if coverage.get("selected_provider_count") != len(selected_ids):
        errors.append("adjudication: selected_provider_count mismatch")
    if coverage.get("uncovered_selected_provider_ids") != []:
        errors.append("adjudication: uncovered_selected_provider_ids must be empty")

    gates = adj.get("install_gates") or []
    gate_by_id = {g.get("gate_id"): g for g in gates if isinstance(g, dict)}
    for gate_id, (blocked_task, required_tools) in EXPECTED_GATES.items():
        gate = gate_by_id.get(gate_id)
        if not isinstance(gate, dict):
            errors.append(f"adjudication: missing gate {gate_id}")
            continue
        if gate.get("owner") != "Main":
            errors.append(f"adjudication: {gate_id} owner must be Main")
        if gate.get("status") != "NOT_RUN":
            errors.append(f"adjudication: {gate_id} status must be NOT_RUN")
        if gate.get("blocked_task") != blocked_task:
            errors.append(f"adjudication: {gate_id} blocked_task must be {blocked_task}")
        actual_required = gate.get("required_tools") or []
        if actual_required != required_tools:
            errors.append(f"adjudication: {gate_id} required_tools mismatch")
        if not gate.get("pass_definition") or not gate.get("failure_disposition"):
            errors.append(f"adjudication: {gate_id} pass/failure definition missing")
        for tool_id in required_tools:
            item = by_id.get(tool_id)
            if item is None:
                errors.append(f"adjudication: {gate_id} references unknown tool {tool_id}")
                continue
            if item.get("install_gate") != gate_id:
                errors.append(f"adjudication: {tool_id} gate mismatch")

    profile_refs = set(profile.get("provider_refs") or [])
    if profile_refs != EXPECTED_PROFILE_REFS:
        errors.append("godot-hybrid-3d: provider_refs changed unexpectedly")
    for ref in profile_refs:
        mapped = profile_map.get(ref, [])
        if len(mapped) != 1:
            errors.append(f"godot-hybrid-3d: profile_ref {ref} must map to exactly one adjudication tool")
            continue
        item = by_id[mapped[0]]
        if item.get("install_decision") not in {"INSTALL_REQUIRED", "INSTALL_ATTEMPT_REQUIRED"}:
            errors.append(f"godot-hybrid-3d: {ref} must require install/attempt, got {item.get('install_decision')}")
        if item.get("install_required_before") != "T-U04B":
            errors.append(f"godot-hybrid-3d: {ref} must install/attempt by T-U04B")
        if item.get("install_gate") != "TG-INSTALL-01":
            errors.append(f"godot-hybrid-3d: {ref} must be gated by TG-INSTALL-01")
        if item.get("installed_in_r4") is not False or item.get("current_install_state") != "NOT_INSTALLED":
            errors.append(f"godot-hybrid-3d: {ref} must remain NOT_INSTALLED in r4")
    if profile.get("install_gate") != "TG-INSTALL-01" or profile.get("install_gate_status") != "NOT_RUN":
        errors.append("godot-hybrid-3d: install gate reference/status mismatch")
    if sorted(profile.get("mandatory_install_tools") or []) != sorted(EXPECTED_GATES["TG-INSTALL-01"][1]):
        errors.append("godot-hybrid-3d: mandatory_install_tools mismatch")
    if profile.get("install_receipts") != []:
        errors.append("godot-hybrid-3d: install_receipts must be empty until actual T-U04B install")

    agent_kit = by_id.get("CN-TL-GODOT-AGENT-KIT") or {}
    if agent_kit.get("install_decision") != "INSTALL_ATTEMPT_REQUIRED" or not agent_kit.get("fallback_if_unavailable"):
        errors.append("adjudication: Godot Agent Kit must be INSTALL_ATTEMPT_REQUIRED with explicit fallback/CB record")
    godogen_assets = by_id.get("CN-TL-GODOGEN-ASSETS") or {}
    if godogen_assets.get("install_decision") != "HOLD_CR25_DECIDE_BEFORE_GATE":
        errors.append("adjudication: godogen_assets must explicitly resolve CR-25 before TG-INSTALL-02")
    for tool_id in ("CN-TL-PILLOW", "CN-TL-TRIMESH"):
        if (by_id.get(tool_id) or {}).get("install_decision") != "INSTALL_REQUIRED":
            errors.append(f"adjudication: {tool_id} must be INSTALL_REQUIRED before T-U06")
    for tool_id in ("CN-TL-OSV-SCANNER", "CN-TL-REUSE-TOOL", "CN-TL-SPDX", "CN-TL-CYCLONEDX", "CN-TL-SLSA"):
        if (by_id.get(tool_id) or {}).get("install_decision") != "VERIFY_SHARED_AVAILABILITY":
            errors.append(f"adjudication: {tool_id} must verify shared availability before T-U09")

    header, tsv_rows = read_tsv(
        root_path / "AMBP" / "upgrade" / "toolchain-installation-adjudication.tsv",
        errors,
        "toolchain-installation-adjudication.tsv",
    )
    for col in ("tool_id", "install_decision", "install_required_before", "install_attempt_required", "install_gate", "installed_in_r4"):
        if col not in header:
            errors.append(f"adjudication TSV: missing column {col}")
    if len(tsv_rows) != len(tools):
        errors.append(f"adjudication TSV: row count {len(tsv_rows)} != JSON tools {len(tools)}")
    tsv_by_id = {row.get("tool_id"): row for row in tsv_rows}
    for tool_id, item in by_id.items():
        row = tsv_by_id.get(tool_id)
        if row is None:
            errors.append(f"adjudication TSV: missing {tool_id}")
            continue
        if row.get("install_decision") != item.get("install_decision"):
            errors.append(f"adjudication TSV: decision mismatch {tool_id}")
        if row.get("install_required_before") != item.get("install_required_before"):
            errors.append(f"adjudication TSV: before mismatch {tool_id}")
        if row.get("install_gate") != (item.get("install_gate") or ""):
            errors.append(f"adjudication TSV: gate mismatch {tool_id}")
        if row.get("installed_in_r4") != "false":
            errors.append(f"adjudication TSV: installed_in_r4 must be false {tool_id}")

    _, check_rows = read_tsv(
        root_path / "AMBP" / "machine" / "checkrun_contract.tsv",
        errors,
        "checkrun_contract.tsv",
    )
    checks = {row.get("required_check"): row for row in check_rows}
    for name, (status, degrade_token) in REQUIRED_CHECKRUN.items():
        row = checks.get(name)
        if row is None:
            errors.append(f"checkrun: missing {name}")
            continue
        if row.get("current_status") != status:
            errors.append(f"checkrun: {name} status must be {status}")
        if degrade_token not in row.get("degrade_strategy", ""):
            errors.append(f"checkrun: {name} degrade must mention {degrade_token}")

    for rel, tokens in DOC_REQUIREMENTS.items():
        path = root_path / rel
        if not path.is_file():
            errors.append(f"docs: missing {rel}")
            continue
        text = path.read_text(encoding="utf-8")
        for token in tokens:
            if token not in text:
                errors.append(f"docs: {rel} missing token {token}")

    summary = adj.get("summary") or {}
    actual_counts = {
        "tools_total": len(tools),
        "required_or_attempt_before_T_U04B": sum(
            1 for t in tools if t.get("install_gate") == "TG-INSTALL-01"
        ),
        "required_or_attempt_before_T_U06": sum(
            1 for t in tools if t.get("install_gate") == "TG-INSTALL-02"
        ),
        "verify_shared_before_T_U09": sum(
            1 for t in tools if t.get("install_gate") == "TG-INSTALL-03"
        ),
    }
    for key, expected in actual_counts.items():
        if summary.get(key) != expected:
            errors.append(f"adjudication.summary.{key}: expected {expected}, got {summary.get(key)}")
    if summary.get("actual_install_performed_this_turn") is not False:
        errors.append("adjudication.summary: actual install must be false")

    return {
        "schema_version": 1,
        "kind": "CNPGP_TOOLCHAIN_ADJUDICATION_VERIFICATION",
        "status": "ADJUDICATION_VERIFIED_LOCAL_NOT_INSTALL" if not errors else "FAIL_CLOSED",
        "ok": not errors,
        "actual_install_performed": False,
        "claim_scope": "TEST_ENV_ONLY_ADJUDICATION_ONLY",
        "formal_qualification": False,
        "host_authenticity_verified": False,
        "errors": errors,
        "checks": {
            "tools_total": len(tools),
            "gates_total": len(gates),
            "selected_provider_count": len(selected_ids),
            "selected_providers_covered": len(set(selected_ids) & set(registry_map)),
            "mandatory_before_T_U05": len(EXPECTED_GATES["TG-INSTALL-01"][1]),
            "mandatory_before_T_U06": len(EXPECTED_GATES["TG-INSTALL-02"][1]),
            "shared_before_T_U09": len(EXPECTED_GATES["TG-INSTALL-03"][1]),
            "actual_installs": 0,
        },
        "limitations": [
            "Preliminary adjudication/installation gate only; no external tool was installed in this turn.",
            "Actual install receipts, checksum/license/rights/smoke/rollback remain required before T-U05/T-U06/T-U09.",
            "Local structural verification only; not host attestation, PA-ASES J5, or formal qualification.",
        ],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=str(ROOT_DEFAULT))
    parser.add_argument("--out")
    args = parser.parse_args(argv)
    result = validate(args.root)
    text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8", newline="\n")
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
