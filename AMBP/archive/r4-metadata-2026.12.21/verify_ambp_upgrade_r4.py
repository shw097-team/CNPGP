#!/usr/bin/env python3
"""Fail-closed verifier for the AMBP r4 upgrade artifacts.

The verifier checks structural integrity, source reverse-trace, compiler
bundle digests, provider-qualification claims, and acceptance ledger truth.
It is a local TEST_ENV_ONLY check, not a protected formal verdict.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any


ROOT_DEFAULT = Path(__file__).resolve().parents[1]
ALLOWED_ROLES = {"explicit", "inferred", "missing", "conflict", "rejected", "delegation"}
ALLOWED_ATOM_ROLES = {"explicit", "inferred", "conflict", "rejected", "missing"}
HEX64 = set("0123456789abcdef")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def tree_digest(root: Path, directory: Path, pattern: str) -> str:
    entries = [
        {
            "path": path.relative_to(root).as_posix(),
            "sha256": sha256_file(path),
            "bytes": path.stat().st_size,
        }
        for path in sorted(directory.glob(pattern))
    ]
    return hashlib.sha256(canonical_json(entries).encode("utf-8")).hexdigest()


def is_hex64(value: Any) -> bool:
    return (
        isinstance(value, str)
        and len(value) == 64
        and set(value) <= HEX64
    )


def is_nonzero_sha(value: Any) -> bool:
    return is_hex64(value) and value != "0" * 64


def load_json(path: Path, errors: list[str], label: str) -> Any:
    def unique_pairs(items: list[tuple[str, Any]]) -> dict[str, Any]:
        out: dict[str, Any] = {}
        for key, value in items:
            if key in out:
                raise ValueError(f"duplicate JSON key: {key}")
            out[key] = value
        return out

    try:
        return json.loads(
            path.read_text(encoding="utf-8"),
            object_pairs_hook=unique_pairs,
        )
    except Exception as exc:  # noqa: BLE001 - surface exact parsing failure
        errors.append(f"{label}: unreadable/invalid JSON: {exc}")
        return None


def read_tsv(path: Path, errors: list[str], label: str) -> tuple[list[str], list[dict[str, str]]]:
    if not path.is_file():
        errors.append(f"{label}: missing file")
        return [], []
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines:
        errors.append(f"{label}: empty TSV")
        return [], []
    header = lines[0].split("\t")
    if len(set(header)) != len(header):
        errors.append(f"{label}: duplicate header")
    rows: list[dict[str, str]] = []
    for index, line in enumerate(lines[1:], start=2):
        if not line.strip():
            continue
        cells = line.split("\t")
        if len(cells) != len(header):
            errors.append(f"{label}: line {index} width {len(cells)} != {len(header)}")
            continue
        rows.append(dict(zip(header, cells)))
    return header, rows


def parse_line_range(locator: str) -> tuple[int, int] | None:
    if not isinstance(locator, str):
        return None
    text = locator.strip().upper().replace(" ", "")
    if not text.startswith("L") or "-L" not in text:
        return None
    left, right = text.split("-L", 1)
    try:
        start, end = int(left[1:]), int(right)
    except ValueError:
        return None
    if start < 1 or end < start:
        return None
    return start, end


def expand_lifecycle_ids(spec: str) -> list[int]:
    values: list[int] = []
    for part in [item.strip() for item in spec.split(",") if item.strip()]:
        if "-" in part:
            left, right = part.split("-", 1)
            values.extend(range(int(left), int(right) + 1))
        else:
            values.append(int(part))
    return values


def valid_pdqs_spec(spec: str) -> bool:
    for part in [item.strip() for item in spec.split(",") if item.strip()]:
        if part == "-":
            continue
        if "-" in part:
            left, right = part.split("-", 1)
            if not (
                left.startswith("Q")
                and right.startswith("Q")
                and left[1:].isdigit()
                and right[1:].isdigit()
                and 1 <= int(left[1:]) <= int(right[1:]) <= 12
            ):
                return False
        elif not (
            part.startswith("Q")
            and part[1:].isdigit()
            and 1 <= int(part[1:]) <= 12
        ):
            return False
    return True


def validate_sources(root: Path, errors: list[str]) -> dict[str, Any] | None:
    path = root / "AMBP" / "sources.json"
    sources = load_json(path, errors, "sources.json")
    if not isinstance(sources, dict):
        errors.append("sources.json: root must be object")
        return None
    if sources.get("revision") != "2026.12.21-r4":
        errors.append("sources.json: revision must be 2026.12.21-r4")
    for key in ("mission_id", "target_ref", "acceptance_ref", "scope_ref"):
        if not isinstance(sources.get(key), str) or not sources[key].strip():
            errors.append(f"sources.json: missing {key}")
    if "2026.12.21-r3" not in str(sources.get("base_ref")) or "0432c2db" not in str(sources.get("base_ref")):
        errors.append("sources.json: base_ref must bind archived r3 bundle digest")

    reqs = sources.get("requirements") or []
    req_ids = [item.get("id") for item in reqs if isinstance(item, dict)]
    expected_reqs = [f"CNPGP-R{i:02d}" for i in range(1, 33)]
    if req_ids != expected_reqs:
        errors.append("sources.json: requirements must be unique contiguous CNPGP-R01..R32")
    for item in reqs:
        if not isinstance(item, dict) or not isinstance(item.get("text"), str) or not item["text"].strip():
            errors.append("sources.json: requirement has empty text")

    attachments = sources.get("attachments") or []
    att_ids = [item.get("id") for item in attachments]
    if len(att_ids) != len(set(att_ids)):
        errors.append("sources.json: duplicate attachment id")
    if "SRC-UPGRADE-BLUEPRINT" not in att_ids or "SRC-UPGRADE-DISCUSSION" not in att_ids:
        errors.append("sources.json: missing r4 upgrade attachments")
    for item in attachments:
        if not isinstance(item, dict):
            errors.append("sources.json: attachment must be object")
            continue
        name = item.get("name")
        target = root / "source" / str(name)
        if not name or not target.is_file():
            errors.append(f"sources.json: attachment missing on disk: {name}")
            continue
        if item.get("bytes") != target.stat().st_size:
            errors.append(f"sources.json: attachment bytes mismatch: {name}")
        if item.get("sha256") != sha256_file(target):
            errors.append(f"sources.json: attachment sha256 mismatch: {name}")

    turns = sources.get("turns") or []
    turn_ids = [item.get("id") for item in turns if isinstance(item, dict)]
    if len(turn_ids) != len(set(turn_ids)):
        errors.append("sources.json: duplicate turn id")
    conflict_ids: list[str] = []
    for item in turns:
        if not isinstance(item, dict):
            errors.append("sources.json: turn must be object")
            continue
        if item.get("role") not in ALLOWED_ROLES:
            errors.append(f"sources.json: invalid turn role {item.get('role')}")
        if item.get("role") == "conflict":
            conflict_ids.append(str(item.get("conflict_id") or item.get("id")))
        if not isinstance(item.get("text"), str) or not item["text"].strip():
            errors.append(f"sources.json: empty turn text {item.get('id')}")
    if len(conflict_ids) != len(set(conflict_ids)):
        errors.append("sources.json: duplicate conflict id")
    for required_turn in (
        "OWNER-AMBP-R4-DIRECTIVE",
        "CONFLICT-AES-PIN-R4",
        "CONFLICT-SBB-GRANULARITY",
        "CONFLICT-PROMPT-QUESTION-ADOPTION",
    ):
        if required_turn not in turn_ids:
            errors.append(f"sources.json: missing required turn {required_turn}")

    cases = sources.get("acceptance_cases") or []
    case_ids = [item.get("id") for item in cases if isinstance(item, dict)]
    expected_cases = [f"CNPGP-AC-{i:02d}" for i in range(1, 20)] + [
        f"U-T{i:02d}" for i in range(1, 34)
    ]
    if case_ids != expected_cases:
        errors.append("sources.json: acceptance_cases must be AC01..AC19 + U-T01..U-T33 without duplicates")

    dag = sources.get("dag") or []
    task_ids = [item.get("task_id") for item in dag if isinstance(item, dict)]
    if len(task_ids) != len(set(task_ids)):
        errors.append("sources.json: duplicate DAG task_id")
    deps: dict[str, list[str]] = {}
    for item in dag:
        if not isinstance(item, dict):
            continue
        raw = str(item.get("depends_on") or "")
        deps[item.get("task_id")] = [part.strip() for part in raw.split(",") if part.strip()]
    for task_id, dependencies in deps.items():
        for dependency in dependencies:
            if dependency not in deps:
                errors.append(f"DAG: {task_id} depends on unknown {dependency}")
            if dependency == task_id:
                errors.append(f"DAG: self dependency {task_id}")
    # Kahn topological cycle check.
    pending = {key: set(value) for key, value in deps.items()}
    while True:
        ready = [key for key, value in pending.items() if not value]
        if not ready:
            break
        for key in ready:
            pending.pop(key)
        for value in pending.values():
            value.difference_update(ready)
    if pending:
        errors.append(f"DAG: cycle detected among {sorted(pending)}")
    for required_task in ["T01", "T12", "T-U00", "T-U11"]:
        if required_task not in task_ids:
            errors.append(f"DAG: missing task {required_task}")

    non_goals = sources.get("non_goals") or []
    joined = "\n".join(non_goals)
    for token in ("Godot", "v0.1.0", "PDQS", "人類偏好"):
        if token not in joined:
            errors.append(f"sources.json: non-goals missing boundary token {token}")

    return {
        "sources": sources,
        "req_ids": set(req_ids),
        "case_ids": set(case_ids),
        "task_ids": set(task_ids),
    }


def validate_bundle(root: Path, errors: list[str], sources: dict[str, Any] | None) -> dict[str, Any]:
    bundle_dir = root / "AMBP" / "bundle"
    bundle = load_json(bundle_dir / "bundle.json", errors, "AMBP/bundle/bundle.json")
    if not isinstance(bundle, dict):
        return {}
    for key in ("mission_id", "revision", "base_ref", "target_ref", "acceptance_ref", "scope_ref"):
        if not isinstance(bundle.get(key), str) or not bundle[key].strip():
            errors.append(f"bundle: missing {key}")
    if bundle.get("revision") != "2026.12.21-r4":
        errors.append("bundle: revision must be 2026.12.21-r4")
    if bundle.get("scope_state") != "OPEN":
        errors.append("bundle: scope_state must be OPEN")
    if sources is not None and bundle.get("mission_id") != sources.get("mission_id"):
        errors.append("bundle: mission_id mismatch with sources")
    files = bundle.get("files") or []
    if not isinstance(files, list) or not files:
        errors.append("bundle: files list missing")
        files = []
    declared: dict[str, dict[str, Any]] = {}
    for item in files:
        if not isinstance(item, dict):
            errors.append("bundle: file entry not object")
            continue
        rel = item.get("path")
        if (
            not isinstance(rel, str)
            or not rel
            or "\\" in rel
            or ":" in rel
            or rel.startswith("/")
            or any(part in ("", ".", "..") for part in rel.split("/"))
        ):
            errors.append(f"bundle: unsafe member path {rel!r}")
            continue
        if rel in declared:
            errors.append(f"bundle: duplicate member {rel}")
        declared[rel] = item
        target = bundle_dir / rel
        if not target.is_file():
            errors.append(f"bundle: missing member {rel}")
            continue
        if sha256_file(target) != item.get("sha256"):
            errors.append(f"bundle: digest mismatch {rel}")
        if not isinstance(item.get("role"), str) or not item["role"]:
            errors.append(f"bundle: missing role {rel}")
    roles = {item.get("role") for item in files if isinstance(item, dict)}
    for role in ("pack01", "pack02", "pack03", "pack04", "dag", "discovery"):
        if role not in roles:
            errors.append(f"bundle: missing role {role}")
    actual_files = {
        path.relative_to(bundle_dir).as_posix()
        for path in bundle_dir.rglob("*")
        if path.is_file()
    }
    expected_files = set(declared) | {"bundle.json"}
    if actual_files != expected_files:
        errors.append(
            f"bundle: inventory mismatch extra={sorted(actual_files - expected_files)} missing={sorted(expected_files - actual_files)}"
        )
    body = {k: v for k, v in bundle.items() if k not in {"bundle_digest", "content_digest", "created_at"}}
    expected_content = hashlib.sha256(canonical_json(body).encode("utf-8")).hexdigest()
    if bundle.get("content_digest") != expected_content:
        errors.append("bundle: content_digest mismatch")
    body_for_bundle = {k: v for k, v in bundle.items() if k != "bundle_digest"}
    expected_bundle = hashlib.sha256(canonical_json(body_for_bundle).encode("utf-8")).hexdigest()
    if bundle.get("bundle_digest") != expected_bundle:
        errors.append("bundle: bundle_digest mismatch")

    pack2 = bundle_dir / "packs" / "02-domain-requirements.md"
    pack1 = bundle_dir / "packs" / "01-intent-outcomes.md"
    pack4 = bundle_dir / "packs" / "04-implementation-verification.md"
    dag_file = bundle_dir / "dag.tsv"
    if pack2.is_file():
        text = pack2.read_text(encoding="utf-8")
        for index in range(22, 33):
            if f"CNPGP-R{index:02d}" not in text:
                errors.append(f"bundle/PACK02: missing CNPGP-R{index:02d}")
    if pack1.is_file():
        text = pack1.read_text(encoding="utf-8")
        for token in ("OWNER-PROMPT-01", "CONFLICT-AES-PIN-R4", "CONFLICT-SBB-GRANULARITY"):
            if token not in text:
                errors.append(f"bundle/PACK01: missing {token}")
    if pack4.is_file():
        text = pack4.read_text(encoding="utf-8")
        for index in range(1, 34):
            if f"U-T{index:02d}" not in text:
                errors.append(f"bundle/PACK04: missing U-T{index:02d}")
    if dag_file.is_file() and sources is not None:
        _, dag_rows = read_tsv(dag_file, errors, "bundle/dag.tsv")
        if [row.get("task_id") for row in dag_rows] != [item.get("task_id") for item in sources.get("dag", [])]:
            errors.append("bundle/dag.tsv: task order/content differs from sources DAG")
    return bundle


def validate_oirp(root: Path, errors: list[str], sources_info: dict[str, Any] | None) -> None:
    atoms_path = root / "AMBP" / "OIRP-ATOMS.jsonl"
    if not atoms_path.is_file():
        errors.append("OIRP-ATOMS.jsonl: missing")
        return
    raw_lines = [line for line in atoms_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    atoms: list[dict[str, Any]] = []
    for index, line in enumerate(raw_lines, start=1):
        try:
            atom = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"OIRP-ATOMS.jsonl:{index}: invalid JSON: {exc}")
            continue
        atoms.append(atom)
    ids = [atom.get("id") for atom in atoms]
    if len(ids) != len(set(ids)):
        errors.append("OIRP: duplicate atom id")
    req_ids = sources_info["req_ids"] if sources_info else set()
    source_lines: dict[str, list[str]] = {}
    for atom in atoms:
        for key in ("id", "source_id", "locator", "quote", "owner_role", "kind", "status", "confidence"):
            if not isinstance(atom.get(key), str) or not atom[key].strip():
                errors.append(f"OIRP: missing field {key} on {atom.get('id')}")
        if atom.get("owner_role") not in ALLOWED_ATOM_ROLES:
            errors.append(f"OIRP: invalid owner_role on {atom.get('id')}")
        mapped = atom.get("mapped_requirements") or []
        if not isinstance(mapped, list) or not mapped:
            errors.append(f"OIRP: atom without mapped requirement {atom.get('id')}")
        for req_id in mapped:
            if req_ids and req_id not in req_ids:
                errors.append(f"OIRP: {atom.get('id')} maps unknown requirement {req_id}")
        source_file = root / "source" / atom["source_id"]
        if source_file.is_file():
            if atom["source_id"] not in source_lines:
                source_lines[atom["source_id"]] = source_file.read_text(encoding="utf-8").splitlines()
            lines = source_lines[atom["source_id"]]
            line_range = parse_line_range(atom.get("locator", ""))
            if line_range is None:
                errors.append(f"OIRP: bad locator on {atom.get('id')}")
                continue
            start, end = line_range
            if end > len(lines):
                errors.append(f"OIRP: locator out of range on {atom.get('id')}")
                continue
            segment = "\n".join(lines[start - 1 : end])
            if atom["quote"] not in segment:
                errors.append(f"OIRP: verbatim quote not found for {atom.get('id')} at {atom.get('locator')}")
        elif atom.get("source_id") != "current_user_turn_2026-12-21_AMBP_R4":
            errors.append(f"OIRP: source file missing for {atom.get('id')}: {atom.get('source_id')}")

    coverage_path = root / "AMBP" / "OIRP-COVERAGE.json"
    coverage = load_json(coverage_path, errors, "AMBP/OIRP-COVERAGE.json")
    if not isinstance(coverage, dict):
        return
    counts = coverage.get("counts") or {}
    if counts.get("atoms_total") != len(atoms):
        errors.append("OIRP-COVERAGE: atoms_total mismatch")
    for role in ("explicit", "inferred", "conflict", "rejected", "missing"):
        expected = sum(1 for atom in atoms if atom.get("owner_role") == role)
        if counts.get(role) != expected:
            errors.append(f"OIRP-COVERAGE: role count mismatch for {role}")
    if coverage.get("owner_roles_are_not_upgraded") is not True:
        errors.append("OIRP-COVERAGE: owner_roles_are_not_upgraded must be true")
    if coverage.get("formal_semantic_closure") is not False:
        errors.append("OIRP-COVERAGE: formal_semantic_closure must remain false")
    covered = coverage.get("requirements_covered") or []
    for index in range(22, 33):
        if f"CNPGP-R{index:02d}" not in covered:
            errors.append(f"OIRP-COVERAGE: missing CNPGP-R{index:02d}")
    if coverage.get("atoms_without_requirement"):
        errors.append("OIRP-COVERAGE: orphan atoms present")
    if coverage.get("requirements_without_atom"):
        errors.append("OIRP-COVERAGE: requirements without atom present")
    for item in coverage.get("source_inventory") or []:
        target = root / "source" / str(item.get("name"))
        if not target.is_file():
            errors.append(f"OIRP-COVERAGE: source missing {item.get('name')}")
            continue
        if item.get("sha256") != sha256_file(target) or item.get("bytes") != target.stat().st_size:
            errors.append(f"OIRP-COVERAGE: source digest/size mismatch {item.get('name')}")
    opener = root / "AMBP" / "OIRP-CR-OPEN.md"
    if not opener.is_file():
        errors.append("OIRP-CR-OPEN.md: missing")
    else:
        text = opener.read_text(encoding="utf-8")
        for index in range(1, 26):
            if f"CR-{index:02d}" not in text:
                errors.append(f"OIRP-CR-OPEN: missing CR-{index:02d}")


def validate_extraction(root: Path, errors: list[str]) -> dict[str, list[dict[str, str]]]:
    out: dict[str, list[dict[str, str]]] = {}
    _, lifecycle = read_tsv(root / "AMBP" / "upgrade" / "lifecycle.tsv", errors, "lifecycle.tsv")
    out["lifecycle"] = lifecycle
    if [row.get("lifecycle_id") for row in lifecycle] != [f"{i:03d}" for i in range(1, 101)]:
        errors.append("lifecycle.tsv: must contain unique 001..100")
    for row in lifecycle:
        if row.get("execution_status") != "PENDING_IMPLEMENTATION":
            errors.append(f"lifecycle.tsv: unexpected execution status at {row.get('lifecycle_id')}")
        if not row.get("gate") or not row.get("artifact"):
            errors.append(f"lifecycle.tsv: empty gate/artifact at {row.get('lifecycle_id')}")

    _, pdqs = read_tsv(root / "AMBP" / "upgrade" / "pdqs.tsv", errors, "pdqs.tsv")
    out["pdqs"] = pdqs
    expected_pdqs = [f"Q{d:02d}.{i}" for d in range(1, 13) for i in range(1, 6)]
    if [row.get("case_id") for row in pdqs] != expected_pdqs:
        errors.append("pdqs.tsv: must contain unique Q01.1..Q12.5")
    if any(row.get("execution_status") != "NOT_RUN" for row in pdqs):
        errors.append("pdqs.tsv: all target rows must remain NOT_RUN")

    _, hg = read_tsv(root / "AMBP" / "upgrade" / "hard-gates.tsv", errors, "hard-gates.tsv")
    out["hard_gates"] = hg
    if [row.get("gate_id") for row in hg] != [f"HG{i:02d}" for i in range(1, 16)]:
        errors.append("hard-gates.tsv: must contain HG01..HG15")
    if any(row.get("execution_status") != "NOT_RUN" for row in hg):
        errors.append("hard-gates.tsv: all target rows must remain NOT_RUN")

    _, cases = read_tsv(root / "AMBP" / "upgrade" / "upgrade-cases.tsv", errors, "upgrade-cases.tsv")
    out["upgrade_cases"] = cases
    if [row.get("case_id") for row in cases] != [f"U-T{i:02d}" for i in range(1, 34)]:
        errors.append("upgrade-cases.tsv: must contain U-T01..U-T33")
    if any(row.get("execution_status") != "NOT_RUN" for row in cases):
        errors.append("upgrade-cases.tsv: source extraction must remain NOT_RUN")

    _, providers = read_tsv(root / "AMBP" / "upgrade" / "provider-matrix.tsv", errors, "provider-matrix.tsv")
    out["provider_matrix"] = providers
    if len([row for row in providers if row.get("layer") == "B1"]) != 225:
        errors.append("provider-matrix.tsv: B1 rows must be 225")
    if len([row for row in providers if row.get("layer") == "B2_LEGACY"]) != 72:
        errors.append("provider-matrix.tsv: B2 legacy rows must be 72")
    if not [row for row in providers if row.get("layer") == "B3_SHARED_SUPPLEMENT"]:
        errors.append("provider-matrix.tsv: missing B3 supplement rows")
    summary = load_json(
        root / "AMBP" / "upgrade" / "extraction-summary.json",
        errors,
        "extraction-summary.json",
    )
    if isinstance(summary, dict):
        counts = summary.get("counts") or {}
        expected_counts = {
            "lifecycle": 100,
            "pdqs": 60,
            "hard_gates": 15,
            "upgrade_cases": 33,
            "provider_b1": 225,
            "provider_b2_legacy": 72,
            "provider_total": len(providers),
        }
        for key, expected in expected_counts.items():
            if counts.get(key) != expected:
                errors.append(f"extraction-summary: {key} mismatch")
        if summary.get("source_sha256") != sha256_file(root / "source" / "CNPGP x AES_全域升級藍圖.md"):
            errors.append("extraction-summary: source_sha256 mismatch")
    return out


def validate_coverage(
    root: Path,
    errors: list[str],
    sources_info: dict[str, Any] | None,
    extraction: dict[str, list[dict[str, str]]],
    atoms_path: Path,
) -> None:
    _, rows = read_tsv(
        root / "AMBP" / "upgrade" / "requirement-coverage.tsv",
        errors,
        "requirement-coverage.tsv",
    )
    expected = [f"CNPGP-R{i:02d}" for i in range(22, 33)]
    if [row.get("req_id") for row in rows] != expected:
        errors.append("requirement-coverage.tsv: must map CNPGP-R22..R32 exactly once")
    atom_ids: set[str] = set()
    if atoms_path.is_file():
        for line in atoms_path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                try:
                    atom_ids.add(json.loads(line).get("id"))
                except json.JSONDecodeError:
                    pass
    case_ids = {row.get("case_id") for row in extraction.get("upgrade_cases", [])}
    for row in rows:
        req_id = row.get("req_id")
        if row.get("accountable_owner") != "Main":
            errors.append(f"coverage: {req_id} accountable_owner must be single Main")
        for atom_id in [part for part in row.get("atom_ids", "").split(",") if part]:
            if atom_id not in atom_ids:
                errors.append(f"coverage: {req_id} references unknown atom {atom_id}")
        try:
            lifecycle_ids = expand_lifecycle_ids(row.get("lifecycle_ids", ""))
        except (TypeError, ValueError):
            errors.append(f"coverage: {req_id} invalid lifecycle ids")
            lifecycle_ids = []
        if not lifecycle_ids or any(value < 1 or value > 100 for value in lifecycle_ids):
            errors.append(f"coverage: {req_id} lifecycle ids out of range/empty")
        if not valid_pdqs_spec(row.get("pdqs_domains", "")):
            errors.append(f"coverage: {req_id} invalid PDQS domains")
        mapped_cases = [part for part in row.get("case_ids", "").split(",") if part]
        if not mapped_cases or any(case not in case_ids for case in mapped_cases):
            errors.append(f"coverage: {req_id} maps missing U-T cases")
        surface = row.get("implementation_surface", "")
        if not surface:
            errors.append(f"coverage: {req_id} empty implementation_surface")
        for ref in [part.strip() for part in surface.split(";") if part.strip()]:
            candidate = root / ref
            # Implementation files are surface references; missing future files
            # are allowed only when the status explicitly says NOT_RUN/HOLD.
            if not candidate.exists() and not any(
                marker in row.get("current_status", "")
                for marker in ("NOT_RUN", "HOLD", "PLANNED", "PENDING", "FUTURE")
            ):
                errors.append(f"coverage: {req_id} claims existing surface but missing {ref}")
        status = row.get("current_status", "")
        if "FORMAL_PASS" in status or status == "PASS":
            errors.append(f"coverage: {req_id} overclaims formal pass")


def validate_machine(root: Path, errors: list[str]) -> None:
    summary = load_json(
        root / "AMBP" / "machine" / "machine_summary.json",
        errors,
        "machine_summary.json",
    )
    if not isinstance(summary, dict):
        return
    if summary.get("decision") != "APPROVED_FOR_CONSTRUCTION_BASELINE":
        errors.append("machine_summary: decision mismatch")
    if summary.get("proof_status") != "AMBP_STRUCTURAL_VERIFIED_LOCAL__TARGET_IMPLEMENTATION_NOT_RUN":
        errors.append("machine_summary: proof_status must stay local structural / target NOT_RUN")
    authority = summary.get("authority") or {}
    expected = {
        "controller": "AES",
        "canonical_writer": "Main",
        "single_accountable_owner": "Main",
        "new_scheduler": False,
        "game_neutral": True,
        "amBp_main_primary_approved_for_construction": True,
        "formal_qualification": False,
        "public_release_authorized_for_new_version": False,
        "host_authenticity_verified": False,
        "pa_product_hold": True,
        "p8_runtime": "PLANNED",
        "cee": "DESCRIPTIVE_ONLY",
    }
    for key, value in expected.items():
        if authority.get(key) != value:
            errors.append(f"machine_summary.authority.{key}: expected {value!r}, got {authority.get(key)!r}")
    if summary.get("open_cr") != [f"CR-{i:02d}" for i in range(1, 26)]:
        errors.append("machine_summary: open_cr must be CR-01..CR-25")
    counts = summary.get("required_case_counts") or {}
    for key, expected_count in {
        "lifecycle": 100,
        "pdqs": 60,
        "hard_gates": 15,
        "upgrade_regression": 33,
        "oird_owner_prompts": 8,
    }.items():
        if counts.get(key) != expected_count:
            errors.append(f"machine_summary.required_case_counts.{key}: mismatch")
    pdqs = summary.get("pdqs_candidate") or {}
    if pdqs.get("overall_min") != 85 or pdqs.get("domain_min") != 75 or pdqs.get("critical_min") != 80:
        errors.append("machine_summary.pdqs_candidate: thresholds drift")
    if pdqs.get("no_human_preference_claim") is not True or pdqs.get("not_valve_official") is not True:
        errors.append("machine_summary.pdqs_candidate: truthfulness flags missing")
    profiles = summary.get("profiles") or []
    if not any(p.get("id") == "godot-hybrid-3d" and p.get("state") == "SELECTED_NOT_QUALIFIED" for p in profiles):
        errors.append("machine_summary: godot-hybrid-3d must be SELECTED_NOT_QUALIFIED")

    _, change_rows = read_tsv(
        root / "AMBP" / "machine" / "change_plan.tsv",
        errors,
        "change_plan.tsv",
    )
    change_paths = {row.get("path") for row in change_rows}
    for required_path in (
        "AMBP/sources.json",
        "AMBP/bundle/",
        "contracts/cac/collaboration.json",
        "stack/toolchain.lock.json",
        "games/original-demo/",
        "dist/",
        "AES repo",
    ):
        if required_path not in change_paths:
            errors.append(f"change_plan.tsv: missing {required_path}")

    _, check_rows = read_tsv(
        root / "AMBP" / "machine" / "checkrun_contract.tsv",
        errors,
        "checkrun_contract.tsv",
    )
    if len(check_rows) < 12:
        errors.append("checkrun_contract.tsv: must contain at least the 12 base projected checks")
    check_map = {row.get("required_check"): row for row in check_rows}
    for required_install_check in (
        "cnpgp-tg-install-01-toolchain-install",
        "cnpgp-tg-install-02-asset-toolchain",
        "cnpgp-tg-install-03-shared-supply",
    ):
        row = check_map.get(required_install_check)
        if row is None:
            errors.append(f"checkrun_contract.tsv: missing {required_install_check}")
        elif row.get("current_status") != "NOT_RUN":
            errors.append(f"checkrun_contract.tsv: {required_install_check} must remain NOT_RUN")
    if not any(row.get("current_status") == "BLOCKED_FORMAL" for row in check_rows):
        errors.append("checkrun_contract.tsv: formal checks must remain blocked")
    if any("PASS" in row.get("current_status", "") for row in check_rows):
        errors.append("checkrun_contract.tsv: no check may claim PASS")


def validate_contracts_and_stack(root: Path, errors: list[str]) -> None:
    cac = load_json(root / "contracts" / "cac" / "collaboration.json", errors, "collaboration.json")
    if isinstance(cac, dict):
        controller = cac.get("controller") or {}
        authority = cac.get("authority") or {}
        ambp = cac.get("amBp") or {}
        claim = cac.get("claimCeiling") or {}
        pq = cac.get("providerQualification") or {}
        expected_pairs = [
            ("controller.provider", controller.get("provider"), "AES"),
            ("controller.candidateAdmittedVersion", controller.get("candidateAdmittedVersion"), "0.6.0"),
            ("controller.ambpRevision", controller.get("ambpRevision"), "2026.12.21-r7"),
            ("authority.canonicalWriter", authority.get("canonicalWriter"), "main"),
            ("authority.singleAccountableOwner", authority.get("singleAccountableOwner"), "main"),
            ("authority.duplicateScheduler", authority.get("duplicateScheduler"), False),
            ("amBp.revision", ambp.get("revision"), "2026.12.21-r4"),
            ("amBp.status", ambp.get("status"), "MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION"),
            ("amBp.scopeState", ambp.get("scopeState"), "OPEN"),
            ("amBp.releaseSeparate", ambp.get("releaseSeparate"), True),
            ("claim.hostAttestation", claim.get("hostAttestation"), False),
            ("claim.formalQualification", claim.get("formalQualification"), False),
            ("providerQualification.selectedIsNotQualified", pq.get("selectedIsNotQualified"), True),
            ("providerQualification.zeroHashAllowedForNewQualification", pq.get("zeroHashAllowedForNewQualification"), False),
        ]
        for label, actual, expected in expected_pairs:
            if actual != expected:
                errors.append(f"CAC {label}: expected {expected!r}, got {actual!r}")

    lock = load_json(root / "stack" / "toolchain.lock.json", errors, "toolchain.lock.json")
    if isinstance(lock, dict):
        if lock.get("status") != "LOCAL_TESTED_CANDIDATE":
            errors.append("toolchain.lock: status must remain LOCAL_TESTED_CANDIDATE")
        if lock.get("formalAdmission") is not False:
            errors.append("toolchain.lock: formalAdmission must remain false")
        compatibility = lock.get("compatibility") or {}
        if compatibility.get("aes") != "0.6.0" or compatibility.get("aesAmbP") != "2026.12.21-r7":
            errors.append("toolchain.lock: compatibility AES pin mismatch")
        if compatibility.get("paCompiler") != "0.3.5" or compatibility.get("fdeStack") != "0.1.1":
            errors.append("toolchain.lock: compatibility PA/FDE pin mismatch")
        providers = lock.get("providers") or []
        ids = [p.get("id") for p in providers if isinstance(p, dict)]
        if len(ids) < 2 or len(ids) != len(set(ids)):
            errors.append("toolchain.lock: provider ids invalid/duplicate")
        for provider in providers:
            if not isinstance(provider, dict):
                errors.append("toolchain.lock: provider not object")
                continue
            if not is_nonzero_sha(provider.get("digest")):
                errors.append(f"toolchain.lock: {provider.get('id')} digest must be nonzero sha256")
            if not is_nonzero_sha(provider.get("schemaDigest")):
                errors.append(f"toolchain.lock: {provider.get('id')} schemaDigest must be sha256, not a directory")
            for key in ("smokeReceiptRef", "rollbackRef"):
                ref = provider.get(key)
                if not isinstance(ref, str) or not ref.strip():
                    errors.append(f"toolchain.lock: {provider.get('id')} missing {key}")
                elif ref.endswith("/"):
                    errors.append(f"toolchain.lock: {provider.get('id')} {key} must point to a file/receipt, not a directory")
        by_id = {p.get("id"): p for p in providers if isinstance(p, dict)}
        engine = by_id.get("cnpgp-local-engine") or {}
        if engine.get("digest") != tree_digest(root, root / "src" / "cnpgp", "*.py"):
            errors.append("toolchain.lock: cnpgp-local-engine digest does not match actual src/cnpgp tree")
        if engine.get("schemaDigest") != tree_digest(root, root / "contracts" / "domain", "*.json"):
            errors.append("toolchain.lock: cnpgp-local-engine schemaDigest does not match actual contracts/domain tree")
        edge = by_id.get("edge-cdp-local") or {}
        if edge.get("version") != "159.0.4402.72":
            errors.append("toolchain.lock: Edge version must match actual local version 159.0.4402.72")
        if not is_nonzero_sha(edge.get("digest")):
            errors.append("toolchain.lock: Edge digest must be real nonzero hash")
        browser_driver = root / "scripts" / "browser-e2e.mjs"
        if browser_driver.is_file() and edge.get("schemaDigest") != sha256_file(browser_driver):
            errors.append("toolchain.lock: edge-cdp-local schemaDigest does not match scripts/browser-e2e.mjs")

    registry = load_json(root / "stack" / "provider-registry.json", errors, "provider-registry.json")
    if isinstance(registry, dict):
        providers = registry.get("providers") or []
        counts = registry.get("counts") or {}
        if counts.get("unique_provider_names") != len(providers):
            errors.append("provider-registry: unique_provider_names mismatch")
        if counts.get("qualified") != 0 or counts.get("active_new") != 0:
            errors.append("provider-registry: no new provider may be Qualified/Active")
        for provider in providers:
            if not isinstance(provider, dict):
                errors.append("provider-registry: provider not object")
                continue
            if provider.get("qualification_status") != "NOT_QUALIFIED":
                errors.append(f"provider-registry: {provider.get('provider_id')} overclaims qualification")
            if provider.get("active_allowed") is not False:
                errors.append(f"provider-registry: {provider.get('provider_id')} active_allowed must be false")
            for key in ("version", "digest", "origin", "license", "schema_digest", "smoke_receipt_ref", "rollback_ref"):
                if provider.get(key) is not None:
                    errors.append(f"provider-registry: {provider.get('provider_id')} has non-null {key} without qualification")
        display = {str(p.get("display_name", "")).casefold() for p in providers if isinstance(p, dict)}
        for expected_name in ("godot", "blender", "ffmpeg", "gut", "gltf validator", "godogen", "godot-agent-kit"):
            if not any(expected_name in name for name in display):
                errors.append(f"provider-registry: named provider missing {expected_name}")
        if counts.get("selected", 0) < 8:
            errors.append("provider-registry: selected coverage unexpectedly low")

    profiles = load_json(root / "profiles" / "toolchain-profiles.json", errors, "toolchain-profiles.json")
    if isinstance(profiles, dict):
        ids = {item.get("id") for item in profiles.get("profiles", []) if isinstance(item, dict)}
        for expected_id in ("core", "web-code-native", "godot-hybrid-3d", "extended-on-demand"):
            if expected_id not in ids:
                errors.append(f"toolchain-profiles: missing {expected_id}")

    godot = load_json(
        root / "profiles" / "production" / "godot-hybrid-3d.json",
        errors,
        "godot-hybrid-3d.json",
    )
    if isinstance(godot, dict):
        expected_pairs = [
            ("state", "SELECTED_NOT_QUALIFIED"),
            ("lock_digest", None),
            ("qualification_receipt", None),
            ("isAesActiveProfile", False),
            ("publicRelease", False),
        ]
        for key, expected in expected_pairs:
            if godot.get(key) != expected:
                errors.append(f"godot-hybrid-3d.{key}: expected {expected!r}, got {godot.get(key)!r}")
        release = godot.get("release") or {}
        if release.get("allow_publication") is not False or release.get("requires_protected_assure") is not True:
            errors.append("godot-hybrid-3d.release: must hold publication and require protected assure")


def validate_acceptance_ledger(root: Path, errors: list[str]) -> None:
    header, rows = read_tsv(root / "AMBP" / "acceptance" / "cases.tsv", errors, "acceptance/cases.tsv")
    if "r4_disposition" not in header:
        errors.append("acceptance/cases.tsv: missing r4_disposition column")
    ids = [row.get("id") for row in rows]
    expected = [f"CNPGP-AC-{i:02d}" for i in range(1, 20)] + [
        f"U-T{i:02d}" for i in range(1, 34)
    ]
    if ids != expected:
        errors.append("acceptance/cases.tsv: must contain AC01..AC19 + U-T01..U-T33 exactly once")
    for row in rows:
        status = row.get("status", "")
        disposition = row.get("r4_disposition", "")
        case_id = row.get("id", "")
        if any(token in status for token in ("FORMAL", "QUALIFIED")):
            errors.append(f"acceptance/cases.tsv: forbidden claim status {status} at {row.get('id')}")
        if any(token in disposition for token in ("FORMAL", "QUALIFIED")):
            errors.append(f"acceptance/cases.tsv: forbidden r4_disposition {disposition} at {case_id}")
        if case_id.startswith("CNPGP-AC-") and disposition != "LEGACY_ONLY_NOT_R4_BASELINE":
            errors.append(f"acceptance/cases.tsv: {case_id} must be legacy-only for r4")
        if not disposition:
            errors.append(f"acceptance/cases.tsv: {case_id} missing r4_disposition")
        if status != "NOT_RUN":
            evidence_ref = row.get("evidence", "").strip()
            if not evidence_ref or not (root / evidence_ref).exists():
                errors.append(f"acceptance/cases.tsv: {row.get('id')} status {status} has missing evidence {evidence_ref}")
        if disposition not in ("NOT_RUN", "") and not (root / row.get("evidence", "").strip()).exists():
            errors.append(f"acceptance/cases.tsv: {case_id} r4_disposition {disposition} has missing evidence")
    # 100 lifecycle rows must be dispositioned in lifecycle.tsv; none may be
    # silently claimed as executed by the AMBP upgrade verifier.
    if not (root / "AMBP" / "MASTER-BLUEPRINT.md").is_file():
        errors.append("AMBP/MASTER-BLUEPRINT.md: missing")
    else:
        text = (root / "AMBP" / "MASTER-BLUEPRINT.md").read_text(encoding="utf-8")
        for token in ("2026.12.21-r4", "MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION", "CR-22", "Windforge"):
            if token not in text:
                errors.append(f"AMBP/MASTER-BLUEPRINT.md: missing {token}")
    readme = root / "AMBP" / "README.md"
    if not readme.is_file():
        errors.append("AMBP/README.md: missing")
    else:
        text = readme.read_text(encoding="utf-8")
        for token in ("2026.12.21-r4", "MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION", "0.3.5"):
            if token not in text:
                errors.append(f"AMBP/README.md: missing {token}")
    bundle_meta = load_json(root / "AMBP" / "bundle" / "bundle.json", errors, "AMBP/bundle/bundle.json")
    if isinstance(bundle_meta, dict):
        digest_token = str(bundle_meta.get("bundle_digest"))
        for doc_name in ("MASTER-BLUEPRINT.md", "README.md"):
            doc = root / "AMBP" / doc_name
            if doc.is_file() and digest_token not in doc.read_text(encoding="utf-8"):
                errors.append(f"AMBP/{doc_name}: does not reference current bundle_digest {digest_token}")


def validate(root: str | Path = ROOT_DEFAULT) -> dict[str, Any]:
    root_path = Path(root).resolve()
    errors: list[str] = []
    sources_info = validate_sources(root_path, errors)
    bundle = validate_bundle(root_path, errors, sources_info["sources"] if sources_info else None)
    validate_oirp(root_path, errors, sources_info)
    extraction = validate_extraction(root_path, errors)
    validate_coverage(
        root_path,
        errors,
        sources_info,
        extraction,
        root_path / "AMBP" / "OIRP-ATOMS.jsonl",
    )
    validate_machine(root_path, errors)
    validate_contracts_and_stack(root_path, errors)
    validate_acceptance_ledger(root_path, errors)
    return {
        "schema_version": 1,
        "kind": "CNPGP_AMBP_R4_STRUCTURAL_VERIFICATION",
        "status": "STRUCTURAL_OK_NOT_FORMAL" if not errors else "FAIL_CLOSED",
        "ok": not errors,
        "claim_scope": "TEST_ENV_ONLY",
        "formal_qualification": False,
        "host_authenticity_verified": False,
        "errors": errors,
        "checks": {
            "sources_revision": sources_info["sources"].get("revision") if sources_info else None,
            "requirements": len(sources_info["req_ids"]) if sources_info else 0,
            "cases_in_compiler_input": len(sources_info["case_ids"]) if sources_info else 0,
            "dag_tasks": len(sources_info["task_ids"]) if sources_info else 0,
            "bundle_digest": bundle.get("bundle_digest"),
            "content_digest": bundle.get("content_digest"),
            "bundle_revision": bundle.get("revision"),
            "lifecycle_rows": len(extraction.get("lifecycle", [])),
            "pdqs_rows": len(extraction.get("pdqs", [])),
            "hard_gate_rows": len(extraction.get("hard_gates", [])),
            "upgrade_case_rows": len(extraction.get("upgrade_cases", [])),
            "provider_matrix_rows": len(extraction.get("provider_matrix", [])),
        },
        "limitations": [
            "Local structural verification only; not host attestation, PA-ASES J5, formal qualification, or human preference evidence.",
            "Target Godot/Windforge/PDQS runtime and independent review remain NOT_RUN/HOLD.",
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
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(text, encoding="utf-8", newline="\n")
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
