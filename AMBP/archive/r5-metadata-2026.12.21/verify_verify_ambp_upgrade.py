#!/usr/bin/env python3
"""Fail-closed verifier for CNPGP AMBP r5 (local structural only).

Checks the current r5 source/bundle/OIRP/acceptance/current overlay, retained
r4 archive, AES 0.9.0/r10 stack binding, tool coverage/anti-downgrade, and
semantic/RCA holds.  It does not modify the repo and never claims formal
qualification or host attestation.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any


ROOT_DEFAULT = Path(__file__).resolve().parents[1]
ALLOWED_ROLES = {"explicit", "inferred", "missing", "conflict", "rejected", "delegation"}
ALLOWED_ATOM_ROLES = {"explicit", "inferred", "conflict", "rejected", "missing"}
R5_REVISION = "2026.12.21-r5"
R4_BUNDLE_DIGEST = "e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e"
R4_SOURCES_SHA256 = "e1156ddd9a19a7ae467ebad0e52e6d753f981d3e5f57712d2f83f58b4b9580a1"
HEX64 = set("0123456789abcdef")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def tree_digest(root: Path, directory: Path, pattern: str) -> str:
    rows = [
        [path.relative_to(directory).as_posix(), sha256_file(path)]
        for path in sorted(directory.rglob(pattern))
        if path.is_file()
    ]
    return hashlib.sha256(json.dumps(rows, separators=(",", ":")).encode()).hexdigest()


def is_hex64(value: Any) -> bool:
    return isinstance(value, str) and len(value) == 64 and set(value) <= HEX64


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
        return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_pairs)
    except Exception as exc:  # noqa: BLE001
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
            errors.append(f"{label}: line {index} width mismatch")
            continue
        rows.append(dict(zip(header, cells)))
    return header, rows


def _safe_rel(value: Any) -> bool:
    return (
        isinstance(value, str)
        and bool(value)
        and "\\" not in value
        and ":" not in value
        and not value.startswith("/")
        and all(part not in ("", ".", "..") for part in value.split("/"))
    )


def _load_guard(root: Path):
    path = root / "scripts" / "ambp_r5_guard.py"
    if not path.is_file():
        return None
    spec = importlib.util.spec_from_file_location("ambp_r5_guard_verify_target", path)
    if spec is None or spec.loader is None:
        return None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def parse_line_range(locator: str) -> tuple[int, int] | None:
    text = str(locator or "").strip().upper().replace(" ", "")
    match = re.fullmatch(r"L(\d+)-L?(\d+)", text)
    if not match:
        return None
    start, end = int(match.group(1)), int(match.group(2))
    if start < 1 or end < start:
        return None
    return start, end


def validate_sources(root: Path, errors: list[str]) -> dict[str, Any] | None:
    path = root / "AMBP" / "sources.json"
    sources = load_json(path, errors, "sources.json")
    if not isinstance(sources, dict):
        return None
    if sources.get("revision") != R5_REVISION:
        errors.append(f"sources.json: revision must be {R5_REVISION}")
    for key in ("mission_id", "target_ref", "acceptance_ref", "scope_ref"):
        if not isinstance(sources.get(key), str) or not sources[key].strip():
            errors.append(f"sources.json: missing {key}")
    if sources.get("acceptance_ref") != "AMBP/r5/acceptance-cases.tsv":
        errors.append("sources.json: acceptance_ref must point to AMBP/r5/acceptance-cases.tsv")
    if "2026.12.21-r4" not in str(sources.get("base_ref")) or R4_BUNDLE_DIGEST not in str(
        sources.get("base_ref")
    ):
        errors.append("sources.json: base_ref must bind immutable r4 bundle digest")

    reqs = sources.get("requirements") or []
    req_ids = [r.get("id") for r in reqs if isinstance(r, dict)]
    expected_reqs = [f"CNPGP-R{i:02d}" for i in range(1, 45)]
    if req_ids != expected_reqs:
        errors.append("sources.json: requirements must be unique contiguous CNPGP-R01..R44")
    for item in reqs:
        if not isinstance(item, dict) or not isinstance(item.get("text"), str) or not item["text"].strip():
            errors.append("sources.json: requirement has empty text")

    base_path = root / "AMBP" / "archive" / "sources-2026.12.21-r4.json"
    base = load_json(base_path, errors, "archive/sources-2026.12.21-r4.json")
    if isinstance(base, dict):
        if reqs[:32] != base.get("requirements", []):
            errors.append("sources.json: R01-R32 must preserve r4 requirements exactly")
        if (sources.get("acceptance_cases") or [])[: len(base.get("acceptance_cases", []))] != base.get(
            "acceptance_cases", []
        ):
            errors.append("sources.json: historical r4 acceptance cases must be preserved")
        if (sources.get("dag") or [])[: len(base.get("dag", []))] != base.get("dag", []):
            errors.append("sources.json: historical r4 DAG tasks must be preserved")

    turns = sources.get("turns") or []
    turn_ids = [t.get("id") for t in turns if isinstance(t, dict)]
    if len(turn_ids) != len(set(turn_ids)):
        errors.append("sources.json: duplicate turn id")
    for turn in turns:
        if not isinstance(turn, dict) or turn.get("role") not in ALLOWED_ROLES:
            errors.append(f"sources.json: invalid turn role {turn.get('id')}")
        if not str(turn.get("text") or "").strip():
            errors.append(f"sources.json: empty turn text {turn.get('id')}")
    for required_turn in (
        "OWNER-AMBP-R5-DIRECTIVE", "OWNER-AMBP-R5-PREAUTH",
        "R5-DELEGATION-MAIN-WRITER", "R5-CONFLICT-STACK-REBIND",
        "OWNER-R5-REJECTIONS",
    ):
        if required_turn not in turn_ids:
            errors.append(f"sources.json: missing r5 turn {required_turn}")

    attachments = sources.get("attachments") or []
    att_ids = [a.get("id") for a in attachments if isinstance(a, dict)]
    if len(att_ids) != len(set(att_ids)):
        errors.append("sources.json: duplicate attachment id")
    for att in attachments:
        if not isinstance(att, dict):
            errors.append("sources.json: attachment not object")
            continue
        name = att.get("name")
        candidate = root / "source" / str(name)
        if not candidate.is_file():
            candidate = root / "AMBP" / str(name)
        if not candidate.is_file():
            errors.append(f"sources.json: attachment missing {name}")
            continue
        if att.get("bytes") != candidate.stat().st_size:
            errors.append(f"sources.json: attachment bytes mismatch {name}")
        if att.get("sha256") != sha256_file(candidate):
            errors.append(f"sources.json: attachment sha256 mismatch {name}")
    if "SRC-OWNER-AMBP-R5" not in att_ids:
        errors.append("sources.json: missing r5 owner authorization attachment")

    cases = sources.get("acceptance_cases") or []
    case_ids = [c.get("id") for c in cases if isinstance(c, dict)]
    expected_cases = (
        [f"CNPGP-AC-{i:02d}" for i in range(1, 20)]
        + [f"U-T{i:02d}" for i in range(1, 34)]
        + [f"CNPGP-R5-AC-{i:02d}" for i in range(1, 13)]
    )
    if case_ids != expected_cases:
        errors.append("sources.json: acceptance_cases must be AC01..AC19 + U-T01..U-T33 + R5-AC01..R5-AC12")
    if any(not isinstance(c, dict) or not str(c.get("expected") or "").strip() for c in cases):
        errors.append("sources.json: acceptance case has empty expected")

    dag = sources.get("dag") or []
    task_ids = [t.get("task_id") for t in dag if isinstance(t, dict)]
    expected_r5_tasks = [f"T-R5-{i:02d}" for i in range(0, 11)]
    if len(task_ids) != len(set(task_ids)):
        errors.append("sources.json: duplicate DAG task id")
    if len(task_ids) != 35 or task_ids[-11:] != expected_r5_tasks:
        errors.append("sources.json: DAG must be 24 r4 tasks + T-R5-00..T-R5-10")
    by_task = {t["task_id"]: t for t in dag if isinstance(t, dict) and t.get("task_id")}
    for tid, spec in by_task.items():
        for dep in [d.strip() for d in re.split(r"[,;]", str(spec.get("depends_on") or "")) if d.strip()]:
            if dep not in by_task:
                errors.append(f"sources.json: DAG dependency missing {tid}:{dep}")
    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(tid: str) -> None:
        if tid in visiting:
            errors.append(f"sources.json: DAG cycle at {tid}")
            return
        if tid in visited:
            return
        visiting.add(tid)
        for dep in re.split(r"[,;]", str((by_task.get(tid) or {}).get("depends_on") or "")):
            dep = dep.strip()
            if dep in by_task:
                visit(dep)
        visiting.discard(tid)
        visited.add(tid)

    for tid in by_task:
        visit(tid)
    return {
        "sources": sources,
        "req_ids": req_ids,
        "case_ids": case_ids,
        "task_ids": task_ids,
    }


def validate_bundle(root: Path, errors: list[str], sources_info: dict[str, Any] | None) -> dict[str, Any] | None:
    bundle_dir = root / "AMBP" / "bundle"
    bundle = load_json(bundle_dir / "bundle.json", errors, "AMBP/bundle/bundle.json")
    if not isinstance(bundle, dict):
        return None
    if bundle.get("schema_version") != 1:
        errors.append("bundle: schema_version must be 1")
    if bundle.get("revision") != R5_REVISION:
        errors.append(f"bundle: revision must be {R5_REVISION}")
    if bundle.get("scope_state") != "OPEN":
        errors.append("bundle: scope_state must be OPEN")
    if bundle.get("acceptance_ref") != "AMBP/r5/acceptance-cases.tsv":
        errors.append("bundle: acceptance_ref mismatch")
    for key in ("mission_id", "base_ref", "target_ref", "scope_ref"):
        if not isinstance(bundle.get(key), str) or not bundle[key].strip():
            errors.append(f"bundle: missing {key}")
    files = bundle.get("files")
    if not isinstance(files, list) or not files:
        errors.append("bundle: files list missing")
        return bundle
    declared: dict[str, dict[str, Any]] = {}
    for item in files:
        if not isinstance(item, dict):
            errors.append("bundle: file entry not object")
            continue
        rel = item.get("path")
        if not _safe_rel(rel):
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
    actual_files = {p.relative_to(bundle_dir).as_posix() for p in bundle_dir.rglob("*") if p.is_file()}
    expected_files = set(declared) | {"bundle.json"}
    if actual_files != expected_files:
        errors.append(
            f"bundle: inventory mismatch extra={sorted(actual_files - expected_files)} "
            f"missing={sorted(expected_files - actual_files)}"
        )
    body_content = {k: v for k, v in bundle.items() if k not in {"bundle_digest", "content_digest", "created_at"}}
    if bundle.get("content_digest") != hashlib.sha256(canonical_json(body_content).encode("utf-8")).hexdigest():
        errors.append("bundle: content_digest mismatch")
    body_bundle = {k: v for k, v in bundle.items() if k != "bundle_digest"}
    if bundle.get("bundle_digest") != hashlib.sha256(canonical_json(body_bundle).encode("utf-8")).hexdigest():
        errors.append("bundle: bundle_digest mismatch")
    discovery = load_json(bundle_dir / "discovery.json", errors, "bundle/discovery.json")
    if isinstance(discovery, dict) and discovery.get("missing_attachments"):
        errors.append("bundle/discovery.json: missing_attachments present")
    pack2 = bundle_dir / "packs" / "02-domain-requirements.md"
    if pack2.is_file():
        text = pack2.read_text(encoding="utf-8")
        for i in range(33, 45):
            if f"CNPGP-R{i:02d}" not in text:
                errors.append(f"bundle/PACK02: missing CNPGP-R{i:02d}")
    pack4 = bundle_dir / "packs" / "04-implementation-verification.md"
    if pack4.is_file():
        text = pack4.read_text(encoding="utf-8")
        for i in range(1, 13):
            if f"CNPGP-R5-AC-{i:02d}" not in text:
                errors.append(f"bundle/PACK04: missing CNPGP-R5-AC-{i:02d}")
        for i in range(0, 11):
            if f"T-R5-{i:02d}" not in text:
                errors.append(f"bundle/PACK04: missing T-R5-{i:02d}")
    if isinstance(sources_info, dict):
        dag_text = (bundle_dir / "dag.tsv").read_text(encoding="utf-8").splitlines()
        expected_tasks = [str(t.get("task_id")) for t in sources_info["sources"].get("dag", [])]
        got_tasks = [line.split("\t")[0] for line in dag_text[1:] if line.strip()]
        if got_tasks != expected_tasks:
            errors.append("bundle/dag.tsv: task order/content differs from sources DAG")
    return bundle


def validate_archive(root: Path, errors: list[str]) -> dict[str, Any]:
    archive_bundle = root / "AMBP" / "archive" / "bundle-2026.12.21-r4"
    meta = load_json(archive_bundle / "bundle.json", errors, "archive r4 bundle.json")
    result: dict[str, Any] = {"bundle_digest": None, "files": 0}
    if isinstance(meta, dict):
        body = {k: v for k, v in meta.items() if k != "bundle_digest"}
        recomputed = hashlib.sha256(canonical_json(body).encode("utf-8")).hexdigest()
        result["bundle_digest"] = meta.get("bundle_digest")
        if meta.get("revision") != "2026.12.21-r4":
            errors.append("archive r4 bundle: revision must be 2026.12.21-r4")
        if meta.get("bundle_digest") != R4_BUNDLE_DIGEST or recomputed != R4_BUNDLE_DIGEST:
            errors.append("archive r4 bundle: digest must equal recorded r4 bundle digest")
        files = meta.get("files") or []
        result["files"] = len(files)
        for item in files:
            rel = item.get("path")
            if not _safe_rel(rel) or not (archive_bundle / rel).is_file():
                errors.append(f"archive r4 bundle: missing member {rel}")
                continue
            if sha256_file(archive_bundle / rel) != item.get("sha256"):
                errors.append(f"archive r4 bundle: digest mismatch {rel}")
    archived_sources_path = root / "AMBP" / "archive" / "sources-2026.12.21-r4.json"
    archived_sources = load_json(archived_sources_path, errors, "archive r4 sources")
    if isinstance(archived_sources, dict):
        if sha256_file(archived_sources_path) != R4_SOURCES_SHA256:
            errors.append("archive r4 sources: byte hash mismatch")
        if archived_sources.get("revision") != "2026.12.21-r4":
            errors.append("archive r4 sources: revision mismatch")
        if len(archived_sources.get("requirements", [])) != 32:
            errors.append("archive r4 sources: requirements must be 32")
        if len(archived_sources.get("acceptance_cases", [])) != 52:
            errors.append("archive r4 sources: acceptance cases must be 52")
    snap = root / "AMBP" / "archive" / "r4-metadata-2026.12.21"
    before = len(errors)
    for rel in (
        "acceptance/cases.tsv",
        "upgrade/lifecycle.tsv",
        "upgrade/pdqs.tsv",
        "upgrade/hard-gates.tsv",
        "upgrade/upgrade-cases.tsv",
        "upgrade/provider-matrix.tsv",
    ):
        live = root / "AMBP" / rel
        saved = snap / rel
        if not live.is_file() or not saved.is_file():
            errors.append(f"archive/compat: missing {rel}")
        elif sha256_file(live) != sha256_file(saved):
            errors.append(f"archive/compat: historical baseline changed {rel}")
    result["legacy_tsv_immutable"] = len(errors) == before
    return result


def validate_oirp(root: Path, errors: list[str], sources_info: dict[str, Any] | None) -> dict[str, Any]:
    atoms_path = root / "AMBP" / "OIRP-ATOMS.jsonl"
    raw_lines = [line for line in atoms_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    atoms: list[dict[str, Any]] = []
    for index, line in enumerate(raw_lines, start=1):
        try:
            atoms.append(json.loads(line))
        except json.JSONDecodeError as exc:
            errors.append(f"OIRP-ATOMS.jsonl:{index}: invalid JSON: {exc}")
    ids = [a.get("id") for a in atoms]
    if len(ids) != len(set(ids)):
        errors.append("OIRP: duplicate atom id")
    if len(atoms) != 18:
        errors.append("OIRP: expected 18 atoms (15 r4 + 3 r5)")
    req_ids = set(sources_info["req_ids"]) if sources_info else set()
    for atom in atoms:
        aid = atom.get("id")
        for key in ("id", "source_id", "locator", "quote", "owner_role", "kind", "status", "confidence"):
            if not isinstance(atom.get(key), str) or not atom[key].strip():
                errors.append(f"OIRP: missing field {key} on {aid}")
        if atom.get("owner_role") not in ALLOWED_ATOM_ROLES:
            errors.append(f"OIRP: invalid owner_role on {aid}")
        mapped = atom.get("mapped_requirements") or []
        if not isinstance(mapped, list) or not mapped:
            errors.append(f"OIRP: atom without mapped requirement {aid}")
        for rid in mapped:
            if req_ids and rid not in req_ids:
                errors.append(f"OIRP: {aid} maps unknown requirement {rid}")
        source_id = str(atom.get("source_id", ""))
        source_path = None
        if source_id.startswith("AMBP/"):
            source_path = root / source_id
        else:
            candidate = root / "source" / source_id
            if candidate.is_file():
                source_path = candidate
        if source_path is None or not source_path.is_file():
            if source_id.startswith("current_user_turn"):
                continue
            errors.append(f"OIRP: source file missing for {aid}: {source_id}")
            continue
        text = source_path.read_text(encoding="utf-8")
        if source_id.startswith("AMBP/"):
            if str(atom.get("quote", "")) not in text:
                errors.append(f"OIRP: verbatim quote not found for {aid}")
            continue
        line_range = parse_line_range(atom.get("locator", ""))
        if line_range is None:
            errors.append(f"OIRP: bad locator on {aid}")
            continue
        start, end = line_range
        lines = text.splitlines()
        if end > len(lines):
            errors.append(f"OIRP: locator out of range on {aid}")
            continue
        if str(atom.get("quote", "")) not in "\n".join(lines[start - 1:end]):
            errors.append(f"OIRP: verbatim quote not found for {aid} at {atom.get('locator')}")

    coverage = load_json(root / "AMBP" / "OIRP-COVERAGE.json", errors, "AMBP/OIRP-COVERAGE.json")
    if isinstance(coverage, dict):
        if coverage.get("revision") != R5_REVISION:
            errors.append("OIRP-COVERAGE: revision mismatch")
        counts = coverage.get("counts") or {}
        if counts.get("atoms_total") != len(atoms):
            errors.append("OIRP-COVERAGE: atoms_total mismatch")
        for role in ("explicit", "inferred", "conflict", "rejected", "missing"):
            if counts.get(role) != sum(1 for a in atoms if a.get("owner_role") == role):
                errors.append(f"OIRP-COVERAGE: role count mismatch for {role}")
        if coverage.get("owner_roles_are_not_upgraded") is not True:
            errors.append("OIRP-COVERAGE: owner_roles_are_not_upgraded must be true")
        if coverage.get("formal_semantic_closure") is not False:
            errors.append("OIRP-COVERAGE: formal_semantic_closure must remain false")
        covered = set(coverage.get("requirements_covered") or [])
        expected_covered = {f"CNPGP-R{i:02d}" for i in range(22, 45)}
        if covered != expected_covered:
            errors.append("OIRP-COVERAGE: requirements_covered must equal R22-R44")
        if coverage.get("requirements_without_atom") != []:
            errors.append("OIRP-COVERAGE: requirements without atom present")
        if coverage.get("atoms_without_requirement") != []:
            errors.append("OIRP-COVERAGE: orphan atoms present")
        if coverage.get("unresolved_cr") != [f"CR-{i:02d}" for i in range(1, 32)]:
            errors.append("OIRP-COVERAGE: unresolved_cr must be CR-01..CR-31")
        for item in coverage.get("source_inventory") or []:
            rel = item.get("path")
            if not _safe_rel(rel):
                errors.append(f"OIRP-COVERAGE: unsafe source path {rel}")
                continue
            target = root / rel
            if not target.is_file():
                errors.append(f"OIRP-COVERAGE: source missing {rel}")
                continue
            if item.get("sha256") != sha256_file(target) or item.get("bytes") != target.stat().st_size:
                errors.append(f"OIRP-COVERAGE: source digest/size mismatch {rel}")
    cr_path = root / "AMBP" / "OIRP-CR-OPEN.md"
    if not cr_path.is_file():
        errors.append("OIRP-CR-OPEN.md: missing")
    else:
        text = cr_path.read_text(encoding="utf-8")
        for i in range(1, 32):
            if f"CR-{i:02d}" not in text:
                errors.append(f"OIRP-CR-OPEN: missing CR-{i:02d}")
    return {"atoms": len(atoms)}


def validate_acceptance(root: Path, errors: list[str]) -> dict[str, Any]:
    header, rows = read_tsv(root / "AMBP" / "r5" / "acceptance-cases.tsv", errors, "AMBP/r5/acceptance-cases.tsv")
    for col in ("r4_disposition", "r5_disposition"):
        if col not in header:
            errors.append(f"r5 acceptance: missing column {col}")
    expected_ids = (
        [f"CNPGP-AC-{i:02d}" for i in range(1, 20)]
        + [f"U-T{i:02d}" for i in range(1, 34)]
        + [f"CNPGP-R5-AC-{i:02d}" for i in range(1, 13)]
    )
    if [row.get("id") for row in rows] != expected_ids:
        errors.append("r5 acceptance: IDs must be AC01..AC19 + U-T01..U-T33 + R5-AC01..R5-AC12")
    for row in rows:
        cid = row.get("id", "")
        disp_r5 = row.get("r5_disposition", "")
        if any(token in row.get("status", "") for token in ("FORMAL", "QUALIFIED")):
            errors.append(f"r5 acceptance: forbidden status at {cid}")
        if cid.startswith("CNPGP-R5-AC-"):
            if disp_r5 != "PASS_LOCAL_STRUCTURAL_R5" or row.get("status") != "PASS_LOCAL_STRUCTURAL_R5":
                errors.append(f"r5 acceptance: {cid} must be PASS_LOCAL_STRUCTURAL_R5")
            ev = row.get("evidence", "")
            if not _safe_rel(ev) or not (root / ev).is_file():
                errors.append(f"r5 acceptance: {cid} missing evidence {ev}")
        else:
            if disp_r5 != "HISTORICAL_BASELINE_NOT_R5_EXECUTION":
                errors.append(f"r5 acceptance: historical row {cid} marker invalid")
            ev = row.get("evidence", "").strip()
            if ev and _safe_rel(ev) and not (root / ev).exists():
                errors.append(f"r5 acceptance: historical evidence missing {cid}:{ev}")
    return {"rows": len(rows)}


def validate_current_and_guards(root: Path, errors: list[str]) -> dict[str, Any]:
    guard = _load_guard(root)
    if guard is None:
        errors.append("AMBP r5 guard missing: scripts/ambp_r5_guard.py")
        return {}
    result: dict[str, Any] = {}
    cur = guard.validate_current_truth(root)
    for e in cur.get("errors", []):
        errors.append(f"current-truth: {e}")
    result["current_truth"] = cur.get("checks")
    qa_hold = guard.current_repo_qa_is_hold(root)
    if qa_hold.get("ok") is not True:
        errors.append("QA semantic HOLD audit failed: " + "; ".join(str(x) for x in qa_hold.get("errors", [])))
    result["qa_semantic_hold"] = {
        k: qa_hold.get(k)
        for k in ("ok", "status", "pass_mismatch_count", "gate_mismatch_count", "semantic_error_count")
    }
    rca = guard.current_rca_audit(root)
    if rca.get("ok") is not True:
        errors.append("RCA classification audit did not detect the expected hold")
    result["rca_hold"] = rca
    tools = guard.tool_coverage_errors(root)
    for e in tools.get("errors", []):
        errors.append(f"tool-coverage: {e}")
    result["tool_coverage"] = tools.get("counts")
    for rel, fn in (
        ("AMBP/r5/unattended-policy.json", guard.unattended_policy_errors),
        ("AMBP/r5/governance-budget.json", guard.governance_budget_errors),
    ):
        try:
            doc = guard.load_json_strict(root / rel)
            for e in fn(doc):
                errors.append(f"{rel}: {e}")
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{rel}: unreadable/invalid: {exc}")
    for e in guard.stack_binding_errors(root):
        errors.append(f"stack-binding: {e}")
    return result


def validate_machine(root: Path, errors: list[str]) -> dict[str, Any]:
    summary = load_json(root / "AMBP" / "machine" / "machine_summary.json", errors, "machine_summary.json")
    if not isinstance(summary, dict):
        return {}
    base = summary.get("base") or {}
    for key, want in {
        "cnpgp_ambp_previous": "2026.12.21-r4",
        "cnpgp_ambp_target": R5_REVISION,
        "aes": "0.9.0",
        "aes_ambp": "2026.12.21-r10",
        "ckrs": "0.6.0",
        "compiler": "0.4.0",
        "fde": "0.2.0",
    }.items():
        if base.get(key) != want:
            errors.append(f"machine_summary.base.{key}: expected {want!r}, got {base.get(key)!r}")
    authority = summary.get("authority") or {}
    for key, want in {
        "controller": "AES",
        "canonical_writer": "Main",
        "single_accountable_owner": "Main",
        "new_scheduler": False,
        "game_neutral": True,
        "amBp_main_primary_approved_for_construction": True,
        "formal_qualification": False,
        "host_authenticity_verified": False,
    }.items():
        if authority.get(key) != want:
            errors.append(f"machine_summary.authority.{key}: expected {want!r}")
    if summary.get("open_cr") != [f"CR-{i:02d}" for i in range(1, 32)]:
        errors.append("machine_summary: open_cr must be CR-01..CR-31")
    counts = summary.get("required_case_counts") or {}
    for key, want in {
        "lifecycle": 100, "pdqs": 60, "hard_gates": 15, "upgrade_regression": 33,
        "oird_owner_prompts": 8, "r5_acceptance": 12, "r5_dag_tasks": 11,
    }.items():
        if counts.get(key) != want:
            errors.append(f"machine_summary.required_case_counts.{key} mismatch")
    if summary.get("proof_status") != "AMBP_R5_STRUCTURAL_VERIFIED_LOCAL__TARGET_IMPLEMENTATION_NOT_RUN":
        errors.append("machine_summary.proof_status mismatch")
    if len(summary.get("r5_contracts") or []) != 9:
        errors.append("machine_summary.r5_contracts must contain 9 contracts")
    return {"r5_contracts": len(summary.get("r5_contracts") or [])}


def validate_contracts_stack(root: Path, errors: list[str]) -> dict[str, Any]:
    cac = load_json(root / "contracts" / "cac" / "collaboration.json", errors, "collaboration.json")
    if isinstance(cac, dict):
        ctl = cac.get("controller") or {}
        auth = cac.get("authority") or {}
        ambp = cac.get("amBp") or {}
        claim = cac.get("claimCeiling") or {}
        pq = cac.get("providerQualification") or {}
        for label, actual, want in [
            ("controller.provider", ctl.get("provider"), "AES"),
            ("controller.candidateAdmittedVersion", ctl.get("candidateAdmittedVersion"), "0.9.0"),
            ("controller.ambpRevision", ctl.get("ambpRevision"), "2026.12.21-r10"),
            ("authority.canonicalWriter", auth.get("canonicalWriter"), "main"),
            ("authority.singleAccountableOwner", auth.get("singleAccountableOwner"), "main"),
            ("authority.duplicateScheduler", auth.get("duplicateScheduler"), False),
            ("amBp.revision", ambp.get("revision"), R5_REVISION),
            ("amBp.status", ambp.get("status"), "MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION"),
            ("amBp.scopeState", ambp.get("scopeState"), "OPEN"),
            ("amBp.releaseSeparate", ambp.get("releaseSeparate"), True),
            ("claim.hostAttestation", claim.get("hostAttestation"), False),
            ("claim.formalQualification", claim.get("formalQualification"), False),
            ("providerQualification.selectedIsNotQualified", pq.get("selectedIsNotQualified"), True),
            ("providerQualification.zeroHashAllowedForNewQualification", pq.get("zeroHashAllowedForNewQualification"), False),
        ]:
            if actual != want:
                errors.append(f"CAC {label}: expected {want!r}, got {actual!r}")
        compat = ctl.get("compatibility") or {}
        if compat.get("lockedActualPin") != {
            "aes": "0.9.0", "aesAmbP": "2026.12.21-r10", "paCompiler": "0.4.0",
            "fdeStack": "0.2.0", "ckrs": "0.6.0",
        }:
            errors.append("CAC controller.compatibility.lockedActualPin mismatch")

    schema = load_json(root / "contracts" / "cac" / "collaboration.schema.json", errors, "collaboration.schema.json")
    if isinstance(schema, dict):
        props = schema.get("properties") or {}
        cprops = (props.get("controller") or {}).get("properties") or {}
        if (cprops.get("candidateAdmittedVersion") or {}).get("const") != "0.9.0":
            errors.append("CAC schema: candidateAdmittedVersion const must be 0.9.0")
        if (cprops.get("ambpRevision") or {}).get("const") != "2026.12.21-r10":
            errors.append("CAC schema: ambpRevision const must be 2026.12.21-r10")
        if ((((props.get("amBp") or {}).get("properties") or {}).get("revision") or {}).get("const")) != R5_REVISION:
            errors.append("CAC schema: amBp.revision const must be r5")

    lock_path = root / "stack" / "toolchain.lock.json"
    lock = load_json(lock_path, errors, "toolchain.lock.json")
    if isinstance(lock, dict):
        if lock.get("status") != "LOCAL_TESTED_CANDIDATE" or lock.get("formalAdmission") is not False:
            errors.append("toolchain.lock: status/formalAdmission invalid")
        compat = lock.get("compatibility") or {}
        for key, want in {
            "aes": "0.9.0", "aesAmbP": "2026.12.21-r10", "paCompiler": "0.4.0",
            "fdeStack": "0.2.0", "ckrs": "0.6.0",
        }.items():
            if compat.get(key) != want:
                errors.append(f"toolchain.lock.compatibility.{key}: expected {want!r}")
        if compat.get("ckrsPluginTreeSha256") != "6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1":
            errors.append("toolchain.lock.compatibility.ckrsPluginTreeSha256 mismatch")
        providers = lock.get("providers") or []
        ids = [p.get("id") for p in providers if isinstance(p, dict)]
        if len(ids) != len(set(ids)) or len(ids) < 2:
            errors.append("toolchain.lock: provider ids invalid")
        for provider in providers:
            if not isinstance(provider, dict):
                errors.append("toolchain.lock: provider not object")
                continue
            for key in ("digest", "schemaDigest"):
                if not is_nonzero_sha(provider.get(key)):
                    errors.append(f"toolchain.lock: {provider.get('id')} {key} must be nonzero sha256")
            for key in ("smokeReceiptRef", "rollbackRef"):
                ref = provider.get(key)
                if not isinstance(ref, str) or not ref.strip() or ref.endswith("/"):
                    errors.append(f"toolchain.lock: {provider.get('id')} invalid {key}")
                elif _safe_rel(ref) and not (root / ref).exists():
                    errors.append(f"toolchain.lock: {provider.get('id')} missing {key} {ref}")
        by_id = {p.get("id"): p for p in providers if isinstance(p, dict)}
        current_src_tree = tree_digest(root, root / "src" / "cnpgp", "*.py")
        current_schema_tree = tree_digest(root, root / "contracts" / "domain", "*.json")
        if (by_id.get("cnpgp-local-engine") or {}).get("digest") != current_src_tree:
            errors.append("toolchain.lock: cnpgp-local-engine digest does not match actual src/cnpgp tree")
        if (by_id.get("cnpgp-local-engine") or {}).get("schemaDigest") != current_schema_tree:
            errors.append("toolchain.lock: cnpgp-local-engine schemaDigest does not match contracts/domain tree")
        edge = by_id.get("edge-cdp-local") or {}
        driver = root / "scripts" / "browser-e2e.mjs"
        if driver.is_file() and edge.get("schemaDigest") != sha256_file(driver):
            errors.append("toolchain.lock: edge-cdp-local schemaDigest mismatch")
        lock_sha = sha256_file(lock_path)
        active_path = root / "profiles" / "production" / "godot-hybrid-3d-active.json"
        active = load_json(active_path, errors, "godot-hybrid-3d-active.json")
        if isinstance(active, dict):
            if active.get("lock_digest") != lock_sha:
                errors.append("profile: lock_digest does not match actual lock")
            if active.get("state") != "LOCAL_TOOL_SMOKE_VERIFIED_NOT_FORMAL":
                errors.append("profile: state invalid")
            if active.get("publicRelease") is not False or active.get("isAesActiveProfile") is not False:
                errors.append("profile: overclaims public or AES active status")
        update = load_json(
            root / "evidence" / "toolchain-install" / "lock-profile-update.json",
            errors,
            "lock-profile-update.json",
        )
        if isinstance(update, dict):
            if update.get("lock_sha256") != lock_sha:
                errors.append("toolchain update: lock_sha256 mismatch")
            if update.get("active_profile_sha256") != sha256_file(active_path):
                errors.append("toolchain update: active_profile_sha256 mismatch")
            base_profile = root / "profiles" / "production" / "godot-hybrid-3d.json"
            if update.get("r4_base_profile_sha256") != sha256_file(base_profile):
                errors.append("toolchain update: r4_base_profile_sha256 mismatch")
            result = load_json(root / "evidence" / "toolchain-install" / "result.json", errors, "toolchain result")
            if isinstance(result, dict):
                refs = result.get("reference_hashes") or {}
                recorded = refs.get("src/cnpgp")
                if recorded != current_src_tree:
                    rebind = update.get("version_rebind") or {}
                    if not (
                        rebind.get("from_version") == "0.1.0"
                        and rebind.get("to_version") == "0.2.0"
                        and rebind.get("historical_src_tree_digest") == recorded
                        and rebind.get("current_src_tree_digest") == current_src_tree
                    ):
                        errors.append("toolchain: src/cnpgp reference hash mismatch and rebind invalid")
                if refs.get("contracts/domain") != current_schema_tree:
                    errors.append("toolchain: contracts/domain reference hash mismatch")

    registry = load_json(root / "stack" / "provider-registry.json", errors, "provider-registry.json")
    if isinstance(registry, dict):
        providers = registry.get("providers") or []
        counts = registry.get("counts") or {}
        if counts.get("unique_provider_names") != len(providers) or len(providers) != 267:
            errors.append("provider-registry: unique_provider_names must be 267")
        if counts.get("qualified") != 0 or counts.get("active_new") != 0:
            errors.append("provider-registry: qualified/active_new must be 0")
        if counts.get("selected") != 12 or counts.get("named") != 255:
            errors.append("provider-registry: selected/named counts mismatch")
        for provider in providers:
            if not isinstance(provider, dict):
                errors.append("provider-registry: provider not object")
                continue
            if provider.get("qualification_status") != "NOT_QUALIFIED" or provider.get("active_allowed") is not False:
                errors.append(f"provider-registry: {provider.get('provider_id')} overclaims qualification/active")
            for key in ("version", "digest", "origin", "license", "schema_digest", "smoke_receipt_ref", "rollback_ref"):
                if provider.get(key) is not None:
                    errors.append(f"provider-registry: {provider.get('provider_id')} non-null {key} without qualification")
    return {"lock_sha256": sha256_file(lock_path) if lock_path.is_file() else None}


def validate_r5_files(root: Path, errors: list[str]) -> dict[str, Any]:
    required = [
        "AMBP/current/current-status.json",
        "AMBP/current/current-status.tsv",
        "AMBP/current/lifecycle.tsv",
        "AMBP/current/upgrade-cases.tsv",
        "AMBP/current/pdqs.tsv",
        "AMBP/current/hard-gates.tsv",
        "AMBP/r5/acceptance-cases.tsv",
        "AMBP/r5/requirement-coverage.tsv",
        "AMBP/r5/tool-coverage.json",
        "AMBP/r5/semantic-audit.json",
        "AMBP/r5/stack-binding.json",
        "AMBP/r5/governance-budget.json",
        "AMBP/r5/unattended-policy.json",
        "AMBP/r5/contracts/current-status.schema.json",
        "AMBP/r5/contracts/evidence-semantics.schema.json",
        "AMBP/r5/contracts/rca-classification.schema.json",
        "AMBP/r5/contracts/per-wp-control.schema.json",
        "AMBP/r5/contracts/sbb-acquisition-gate.schema.json",
        "AMBP/r5/contracts/render-capture.schema.json",
        "AMBP/r5/contracts/unattended-loop.schema.json",
        "AMBP/r5/contracts/governance-budget.schema.json",
        "AMBP/archive/bundle-2026.12.21-r4/bundle.json",
        "AMBP/archive/sources-2026.12.21-r4.json",
        "AMBP/OWNER-AUTHORIZATION-2026-12-21-AMBP-R5.md",
        "AMBP/HANDOFF-AMBP-R5.md",
        "AMBP/MASTER-BLUEPRINT.md",
        "AMBP/README.md",
    ]
    missing = [rel for rel in required if not (root / rel).is_file()]
    if missing:
        errors.append(f"r5 required files missing: {missing[:5]}")
    _, cov = read_tsv(root / "AMBP" / "r5" / "requirement-coverage.tsv", errors, "requirement-coverage.tsv")
    if [row.get("req_id") for row in cov] != [f"CNPGP-R{i:02d}" for i in range(33, 45)]:
        errors.append("requirement-coverage.tsv: must contain R33-R44 exactly")
    for row in cov:
        for col in ("atom_ids", "r5_case_ids", "task_ids", "contract_surface", "current_status"):
            if not row.get(col, "").strip():
                errors.append(f"requirement-coverage.tsv: empty {col} at {row.get('req_id')}")
    return {"required_files": len(required), "missing": missing}


def validate_git_immutability(root: Path, errors: list[str]) -> dict[str, Any]:
    if not (root / ".git").exists():
        return {"checked": False, "reason": "not a git worktree"}
    expected = {
        "v0.1.0^{commit}": "6b82f2c0a42a95af2a143a286971e9954dca887c",
        "v0.2.0^{commit}": "c1011d9db434d4f435d05bf7bdd2951c48d6bf39",
    }
    out: dict[str, Any] = {"checked": True}
    for ref, want in expected.items():
        proc = subprocess.run(
            ["git", "rev-parse", ref],
            cwd=root,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        got = proc.stdout.strip()
        out[ref] = got
        if proc.returncode != 0 or got != want:
            errors.append(f"git immutable tag drift: {ref} expected {want}, got {got!r}")
    return out


def validate(root: str | Path = ROOT_DEFAULT) -> dict[str, Any]:
    root_path = Path(root).resolve()
    errors: list[str] = []
    sources_info = validate_sources(root_path, errors)
    bundle = validate_bundle(root_path, errors, sources_info)
    archive = validate_archive(root_path, errors)
    oirp = validate_oirp(root_path, errors, sources_info)
    acceptance = validate_acceptance(root_path, errors)
    current = validate_current_and_guards(root_path, errors)
    machine = validate_machine(root_path, errors)
    contracts = validate_contracts_stack(root_path, errors)
    r5_files = validate_r5_files(root_path, errors)
    git_refs = validate_git_immutability(root_path, errors)
    return {
        "schema_version": 1,
        "kind": "CNPGP_AMBP_R5_STRUCTURAL_VERIFICATION",
        "status": "STRUCTURAL_OK_NOT_FORMAL" if not errors else "FAIL_CLOSED",
        "ok": not errors,
        "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
        "formal_qualification": False,
        "host_authenticity_verified": False,
        "errors": errors,
        "checks": {
            "sources_revision": sources_info["sources"].get("revision") if sources_info else None,
            "requirements": len(sources_info["req_ids"]) if sources_info else 0,
            "cases_in_compiler_input": len(sources_info["case_ids"]) if sources_info else 0,
            "dag_tasks": len(sources_info["task_ids"]) if sources_info else 0,
            "bundle_digest": bundle.get("bundle_digest") if isinstance(bundle, dict) else None,
            "content_digest": bundle.get("content_digest") if isinstance(bundle, dict) else None,
            "bundle_revision": bundle.get("revision") if isinstance(bundle, dict) else None,
            "r4_archive_bundle_digest": archive.get("bundle_digest"),
            "r4_archive_legacy_tsv_immutable": archive.get("legacy_tsv_immutable"),
            "oirp_atoms": oirp.get("atoms"),
            "r5_acceptance_rows": acceptance.get("rows"),
            "current_truth": current.get("current_truth"),
            "qa_semantic_hold": current.get("qa_semantic_hold"),
            "tool_coverage": current.get("tool_coverage"),
            "r5_machine_contracts": machine.get("r5_contracts"),
            "required_r5_files": r5_files.get("required_files"),
            "git_tags": git_refs,
        },
        "limitations": [
            "Local structural verification only; not host attestation, PA-ASES J5, formal qualification, or human preference evidence.",
            "Target Godot/Windforge/PDQS/render/core-loop outcomes remain NOT_RUN/HOLD where no coherent execution evidence exists.",
            "r5 current overlay and guards detect contradictions; they do not make underlying target QA/test artifacts valid.",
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
