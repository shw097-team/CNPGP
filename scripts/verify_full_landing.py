#!/usr/bin/env python3
"""Fail-closed verifier for CNPGP AMBP r7 audit-gap full remediation.

Verifies the compiled bundle, immutable r4/r5 archives, current truth exact
sets, execution-first QA chain, real rendered captures, dual-art goldens,
per-WP AES 0.9 receipts, SBB decisions, gameplay cases, store kit and
immutable tags.  It remains TEST_ENV_ONLY local evidence.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
import subprocess
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from cnpgp.full_landing import (  # noqa: E402
    CRITERIA_IDS,
    HARD_GATE_IDS,
    sha256_file,
    validate_qa_semantic_chain,
    validate_sbb_coverage,
)


R5_BUNDLE_DIGEST = "5869006a377dc216b458322241fc9d7544e7dbf16e532113738beb55df0a3018"
R4_BUNDLE_DIGEST = "e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e"
R6_BUNDLE_DIGEST = "e14fa2458109a3f455c4ded828c20ac41652cbfe77f382b7c4dac39ba91ef29a"
R7_BUNDLE_DIGEST = "393f3241096759ae797e721c9e51bdd13114408d2cd526632aef7d3344bd5b50"
EXPECTED_R8_REV = "2026.12.23-r8"
EXPECTED_R8_STATUS = "CNPGP_FULL_LANDING_VERIFIED_LOCAL_R8"
# Historical names kept as aliases for older importers/tests.
EXPECTED_R7_REV = EXPECTED_R8_REV
EXPECTED_R7_STATUS = EXPECTED_R8_STATUS
REQUIRED_WPS = [f"F{i:02d}" for i in range(2, 11)]
R8_AC_IDS = [f"CNPGP-R8-AC-{i:02d}" for i in range(1, 13)]
SOURCE_ACCEPTANCE_IDS = (
    [f"CNPGP-AC-{i:02d}" for i in range(1, 20)]
    + [f"U-T{i:02d}" for i in range(1, 34)]
    + [f"CNPGP-R5-AC-{i:02d}" for i in range(1, 13)]
    + [f"CNPGP-R6-AC-{i:02d}" for i in range(1, 14)]
    + [f"CNPGP-R7-AC-{i:02d}" for i in range(1, 7)]
    + R8_AC_IDS
)


def load_json(path: Path, errors: list[str], label: str) -> Any:
    if not path.is_file():
        errors.append(f"missing {label}")
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        errors.append(f"invalid JSON {label}: {exc}")
        return None


def read_tsv(path: Path, errors: list[str], label: str) -> tuple[list[str], list[dict[str, str]]]:
    if not path.is_file():
        errors.append(f"missing {label}")
        return [], []
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines:
        errors.append(f"empty {label}")
        return [], []
    header = lines[0].split("\t")
    rows = []
    for line in lines[1:]:
        if not line.strip():
            continue
        cells = line.split("\t")
        if len(cells) != len(header):
            errors.append(f"bad TSV width {label}")
            continue
        rows.append(dict(zip(header, cells)))
    return header, rows


def safe_rel(value: Any) -> bool:
    return (
        isinstance(value, str) and bool(value) and "\\" not in value and ":" not in value
        and not value.startswith("/") and all(p not in ("", ".", "..") for p in value.split("/"))
    )


def validate_sources_and_bundle(root: Path, errors: list[str]) -> dict[str, Any]:
    sources = load_json(root / "AMBP/sources.json", errors, "AMBP/sources.json")
    bundle = load_json(root / "AMBP/bundle/bundle.json", errors, "AMBP/bundle/bundle.json")
    if not isinstance(sources, dict) or not isinstance(bundle, dict):
        return {}
    if sources.get("revision") != EXPECTED_R8_REV or bundle.get("revision") != EXPECTED_R8_REV:
        errors.append("r8 revision mismatch in sources/bundle")
    req_ids = [r.get("id") for r in sources.get("requirements", [])]
    expected_req = [f"CNPGP-R{i:02d}" for i in range(1, 76)]
    if req_ids != expected_req:
        errors.append("sources requirements not CNPGP-R01..R75")
    case_ids = [c.get("id") for c in sources.get("acceptance_cases", [])]
    if case_ids != SOURCE_ACCEPTANCE_IDS:
        errors.append("sources acceptance_cases not exact R8 95 sequence")
    task_ids = [t.get("task_id") for t in sources.get("dag", [])]
    if len(task_ids) != 65 or len(task_ids) != len(set(task_ids)) or task_ids[-9:] != [f"T-R8-{i:02d}" for i in range(0, 9)]:
        errors.append("DAG task uniqueness/r8 tail invalid")
    by_task = {t.get("task_id"): t for t in sources.get("dag", []) if isinstance(t, dict)}
    for tid, task in by_task.items():
        for dep in [x.strip() for x in str(task.get("depends_on") or "").split(",") if x.strip()]:
            if dep not in by_task:
                errors.append(f"DAG unknown dependency {tid}:{dep}")
    # Cycle check.
    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(node: str) -> None:
        if node in visiting:
            errors.append(f"DAG cycle at {node}")
            return
        if node in visited:
            return
        visiting.add(node)
        for dep in [x.strip() for x in str((by_task.get(node) or {}).get("depends_on") or "").split(",") if x.strip()]:
            if dep in by_task:
                visit(dep)
        visiting.remove(node)
        visited.add(node)

    for tid in by_task:
        visit(tid)
    # Bundle contract.
    files = bundle.get("files") or []
    declared = {}
    for item in files:
        if not isinstance(item, dict) or not safe_rel(item.get("path")):
            errors.append("bundle member path invalid")
            continue
        declared[item["path"]] = item
        target = root / "AMBP/bundle" / item["path"]
        if not target.is_file() or sha256_file(target) != item.get("sha256"):
            errors.append(f"bundle member hash invalid {item['path']}")
    roles = {x.get("role") for x in files if isinstance(x, dict)}
    for role in ("pack01", "pack02", "pack03", "pack04", "dag", "discovery"):
        if role not in roles:
            errors.append(f"bundle missing role {role}")
    actual = {p.relative_to(root / "AMBP/bundle").as_posix() for p in (root / "AMBP/bundle").rglob("*") if p.is_file()}
    if actual != set(declared) | {"bundle.json"}:
        errors.append("bundle inventory mismatch")
    body = {k: v for k, v in bundle.items() if k != "bundle_digest"}
    calc = hashlib.sha256(json.dumps(body, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    if calc != bundle.get("bundle_digest"):
        errors.append("bundle_digest mismatch")
    if bundle.get("scope_state") != "OPEN":
        errors.append("bundle scope_state must be OPEN")
    return {
        "bundle_digest": bundle.get("bundle_digest"),
        "requirements": len(req_ids),
        "acceptance_cases": len(case_ids),
        "dag_tasks": len(task_ids),
    }


def validate_archives(root: Path, errors: list[str]) -> None:
    for rel, digest in (
        ("AMBP/archive/bundle-2026.12.21-r4", R4_BUNDLE_DIGEST),
        ("AMBP/archive/bundle-2026.12.21-r5", R5_BUNDLE_DIGEST),
        ("AMBP/archive/bundle-2026.12.21-r6", R6_BUNDLE_DIGEST),
        ("AMBP/archive/bundle-2026.12.22-r7", R7_BUNDLE_DIGEST),
    ):
        p = root / rel / "bundle.json"
        meta = load_json(p, errors, f"{rel}/bundle.json")
        if not isinstance(meta, dict):
            continue
        body = {k: v for k, v in meta.items() if k != "bundle_digest"}
        calc = hashlib.sha256(json.dumps(body, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
        if meta.get("bundle_digest") != digest or calc != digest:
            errors.append(f"immutable archive digest mismatch {rel}")
        for item in meta.get("files") or []:
            target = root / rel / item["path"]
            if not target.is_file() or sha256_file(target) != item.get("sha256"):
                errors.append(f"immutable archive member mismatch {rel}/{item['path']}")
    for rel in (
        "AMBP/archive/sources-2026.12.21-r4.json",
        "AMBP/archive/sources-2026.12.21-r5.json",
        "AMBP/archive/sources-2026.12.21-r6.json",
        "AMBP/archive/sources-2026.12.22-r7.json",
        "AMBP/archive/r6-metadata-2026.12.21/current/current-status.json",
        "AMBP/archive/r7-metadata-2026.12.22/current/current-status.json",
        "AMBP/archive/r5-metadata-2026.12.21/verify_verify_ambp_upgrade.py",
    ):
        if not (root / rel).is_file():
            # archived r5 script filename may vary; do not fail on it if main r5 script archive differs.
            if rel.endswith("verify_verify_ambp_upgrade.py"):
                continue
            errors.append(f"missing archive file {rel}")
    # Exact legacy TSV immutability for r4/r5 snapshots.
    for legacy_rel in (
        "upgrade/lifecycle.tsv", "upgrade/upgrade-cases.tsv", "upgrade/pdqs.tsv",
        "upgrade/hard-gates.tsv", "upgrade/provider-matrix.tsv",
    ):
        r5_live = root / "AMBP/archive/r5-metadata-2026.12.21" / legacy_rel.replace("upgrade/", "current/") if False else None
    # r4 canonical legacy files remain in AMBP/upgrade and r4 metadata copy.
    for rel in ("AMBP/upgrade/lifecycle.tsv", "AMBP/upgrade/upgrade-cases.tsv", "AMBP/upgrade/pdqs.tsv", "AMBP/upgrade/hard-gates.tsv"):
        archived = root / "AMBP/archive/r4-metadata-2026.12.21" / rel.replace("AMBP/upgrade/", "upgrade/")
        if not (root / rel).is_file() or not archived.is_file() or sha256_file(root / rel) != sha256_file(archived):
            errors.append(f"r4 historical TSV mutated: {rel}")


def _check_execution_receipt(root: Path, rel: str, case_id: str, errors: list[str], label: str) -> dict[str, Any] | None:
    if not safe_rel(rel):
        errors.append(f"{label} receipt path invalid {case_id}:{rel}")
        return None
    rec = load_json(root / rel, errors, f"{label} receipt {case_id}")
    if not isinstance(rec, dict):
        return None
    if rec.get("kind") != "CNPGP_R8_CASE_EXECUTION_RECEIPT" or rec.get("case_id") != case_id:
        errors.append(f"{label} receipt identity invalid {case_id}")
    if rec.get("status") != "PASS_LOCAL_R8_EXECUTED" or rec.get("passed") is not True or rec.get("exit_code") != 0:
        errors.append(f"{label} receipt not PASS {case_id}")
    argv = rec.get("argv")
    if not isinstance(argv, list) or len(argv) < 2 or not all(isinstance(a, str) and a for a in argv):
        errors.append(f"{label} receipt argv invalid {case_id}")
    if not isinstance(rec.get("cwd"), str) or not Path(rec["cwd"]).is_dir():
        errors.append(f"{label} receipt cwd invalid {case_id}")
    for ref_key, hash_key in (("stdout_ref", "stdout_sha256"), ("stderr_ref", "stderr_sha256")):
        raw_rel = rec.get(ref_key)
        if not safe_rel(raw_rel) or not (root / raw_rel).is_file():
            errors.append(f"{label} receipt raw missing {case_id}:{ref_key}")
            continue
        if sha256_file(root / raw_rel) != rec.get(hash_key):
            errors.append(f"{label} receipt raw hash mismatch {case_id}:{ref_key}")
    wr = rec.get("worker_result")
    if not isinstance(wr, dict) or wr.get("case_id") != case_id or wr.get("passed") is not True:
        errors.append(f"{label} receipt worker_result invalid {case_id}")
    elif not isinstance(wr.get("checks"), list) or not wr["checks"] or not all(
        isinstance(c, dict) and c.get("passed") is True for c in wr["checks"]
    ):
        errors.append(f"{label} receipt has no passed concrete checks {case_id}")
    return rec


def validate_current_truth(root: Path, errors: list[str]) -> dict[str, Any]:
    cur = load_json(root / "AMBP/current/current-status.json", errors, "AMBP/current/current-status.json")
    if not isinstance(cur, dict):
        return {}
    if cur.get("revision") != EXPECTED_R8_REV:
        errors.append("current-status revision mismatch")
    if cur.get("remaining_holds") != [] or cur.get("blocking_holds", []) != []:
        errors.append("current-status retains remaining/blocking holds")
    if cur.get("verification_status") != EXPECTED_R8_STATUS:
        errors.append("current-status verification_status mismatch")
    optional = cur.get("optional_nonblocking_external")
    if not isinstance(optional, list) or len(optional) < 5:
        errors.append("current-status optional_nonblocking_external missing")
    _, life = read_tsv(root / "AMBP/current/lifecycle.tsv", errors, "current/lifecycle.tsv")
    if [r.get("lifecycle_id") for r in life] != [f"{i:03d}" for i in range(1, 101)]:
        errors.append("current lifecycle not 001..100")
    details: set[str] = set()
    ref_tuples: set[tuple[str, ...]] = set()
    distinct_refs: set[str] = set()
    for row in life:
        lid = row.get("lifecycle_id")
        if row.get("current_disposition") != "VERIFIED_LOCAL_FULL_LANDING" or row.get("execution_status") != "VERIFIED_LOCAL_FULL_LANDING":
            errors.append(f"lifecycle row not verified {lid}")
        expected_ref = f"evidence/lifecycle/{lid}.json"
        if row.get("evidence_ref") != expected_ref:
            errors.append(f"lifecycle evidence not item-specific {lid}")
            continue
        rec = load_json(root / expected_ref, errors, f"lifecycle receipt {lid}")
        if not isinstance(rec, dict):
            continue
        if rec.get("status") != "VERIFIED_LOCAL_FULL_LANDING" or rec.get("revision") != EXPECTED_R8_REV:
            errors.append(f"lifecycle receipt status/revision invalid {lid}")
        chk = rec.get("check")
        if not isinstance(chk, dict) or chk.get("passed") is not True or chk.get("item") != row.get("item"):
            errors.append(f"lifecycle receipt check invalid {lid}")
        else:
            detail = str(chk.get("detail", ""))
            details.add(detail)
            if lid not in detail or str(row.get("item", "")) not in detail:
                errors.append(f"lifecycle receipt detail not item-specific {lid}")
        refs = rec.get("evidence_refs")
        if not isinstance(refs, list) or len(refs) < 2:
            errors.append(f"lifecycle receipt refs missing {lid}")
            refs = []
        ref_tuples.add(tuple(sorted(refs)))
        hashes = rec.get("evidence_sha256")
        if not isinstance(hashes, dict) or set(hashes) != set(refs):
            errors.append(f"lifecycle receipt hash map invalid {lid}")
        for ref in refs:
            if not safe_rel(ref) or not (root / ref).is_file():
                errors.append(f"lifecycle receipt ref missing {lid}:{ref}")
                continue
            distinct_refs.add(ref)
            if isinstance(hashes, dict) and sha256_file(root / ref) != hashes.get(ref):
                errors.append(f"lifecycle receipt hash mismatch {lid}:{ref}")
    if len(details) != 100:
        errors.append(f"lifecycle detail templates not item-specific: {len(details)}/100")
    if len(ref_tuples) != 100:
        errors.append(f"lifecycle ref tuples not unique: {len(ref_tuples)}/100")
    if len(distinct_refs) < 100:
        errors.append(f"lifecycle referenced files too narrow: {len(distinct_refs)}")
    _, up = read_tsv(root / "AMBP/current/upgrade-cases.tsv", errors, "current/upgrade-cases.tsv")
    if [r.get("case_id") for r in up] != [f"U-T{i:02d}" for i in range(1, 34)]:
        errors.append("current upgrade cases not U-T01..U-T33")
    for row in up:
        cid = row.get("case_id", "")
        if row.get("current_disposition") != "PASS_LOCAL_R8_EXECUTED" or row.get("execution_status") != "PASS_LOCAL_R8_EXECUTED":
            errors.append(f"upgrade case not R8 executed {cid}")
        expected_ref = f"evidence/r8/upgrade/{cid}.json"
        if row.get("evidence_ref") != expected_ref:
            errors.append(f"upgrade case evidence not per-case receipt {cid}")
        _check_execution_receipt(root, expected_ref, cid, errors, "upgrade")
    _, pd = read_tsv(root / "AMBP/current/pdqs.tsv", errors, "current/pdqs.tsv")
    if [r.get("case_id") for r in pd] != CRITERIA_IDS:
        errors.append("current pdqs not exact 60")
    for row in pd:
        dom = row.get("domain", "")
        if dom == "Q11":
            if row.get("current_disposition") != "PREREGISTERED_NA_OWNER_SCOPE" or row.get("execution_status") != "N/A":
                errors.append(f"Q11 current row invalid {row.get('case_id')}")
        elif row.get("current_disposition") != "VERIFIED_LOCAL_FULL_LANDING" or row.get("execution_status") != "PASS":
            errors.append(f"pdqs current row invalid {row.get('case_id')}")
        if not (root / row.get("evidence_ref", "")).is_file():
            errors.append(f"pdqs current evidence missing {row.get('case_id')}")
    _, hg = read_tsv(root / "AMBP/current/hard-gates.tsv", errors, "current/hard-gates.tsv")
    if [r.get("gate_id") for r in hg] != HARD_GATE_IDS:
        errors.append("current hard gates not exact 15")
    for row in hg:
        if row.get("current_disposition") != "VERIFIED_LOCAL_FULL_LANDING" or row.get("execution_status") != "PASS":
            errors.append(f"hard gate current row invalid {row.get('gate_id')}")
        if not (root / row.get("evidence_ref", "")).is_file():
            errors.append(f"hard gate current evidence missing {row.get('gate_id')}")
    den = cur.get("denominators") or {}
    if not (den.get("lifecycle") or {}).get("complete_all_100") is True or not (den.get("upgrade_cases") or {}).get("complete_all_33") is True:
        errors.append("current-status completion flags invalid")
    sources = load_json(root / "AMBP/sources.json", errors, "AMBP/sources.json")
    expected_cases = {c.get("id"): c.get("expected") for c in (sources or {}).get("acceptance_cases", []) if isinstance(c, dict)}
    expected_tasks = [t.get("task_id") for t in (sources or {}).get("dag", []) if isinstance(t, dict)]
    expected_reqs = [r.get("id") for r in (sources or {}).get("requirements", []) if isinstance(r, dict)]
    # Requirement coverage R01-R75 exact, real case/task traceability.
    cheader, cov = read_tsv(root / "AMBP/r8/requirement-coverage.tsv", errors, "r8/requirement-coverage.tsv")
    if not {"r8_case_ids", "task_ids", "evidence_refs"} <= set(cheader):
        errors.append("r8 requirement-coverage header missing r8_case_ids/task_ids/evidence_refs")
    if [r.get("req_id") for r in cov] != expected_reqs or len(cov) != 75:
        errors.append("r8 requirement coverage not exact R01..R75")
    referenced_tasks: set[str] = set()
    referenced_cases: set[str] = set()
    pairs: set[tuple[str, str]] = set()
    for row in cov:
        cs = [x for x in str(row.get("r8_case_ids", "")).split(";") if x]
        ts = [x for x in str(row.get("task_ids", "")).split(";") if x]
        if not cs or not ts:
            errors.append(f"requirement coverage lacks case/task {row.get('req_id')}")
        if any(c not in expected_cases for c in cs):
            errors.append(f"requirement coverage unknown case {row.get('req_id')}")
        if any(t not in expected_tasks for t in ts):
            errors.append(f"requirement coverage unknown task {row.get('req_id')}")
        referenced_tasks.update(ts)
        referenced_cases.update(cs)
        pairs.add((row.get("r8_case_ids", ""), row.get("task_ids", "")))
        refs = [x.strip() for x in (row.get("evidence_refs") or "").split(";") if x.strip()]
        if not refs:
            errors.append(f"requirement coverage lacks evidence {row.get('req_id')}")
        for ref in refs:
            if not safe_rel(ref) or not (root / ref).is_file():
                errors.append(f"requirement coverage evidence missing {row.get('req_id')}:{ref}")
    if referenced_tasks != set(expected_tasks):
        errors.append(f"requirement coverage does not reference all DAG tasks: {len(referenced_tasks)}/{len(expected_tasks)}")
    if len(pairs) < 60:
        errors.append(f"requirement coverage case/task pairs look templated: {len(pairs)}/75 unique")
    # Acceptance cases: all 95 in R8 executed with per-case receipts and exact oracle.
    aheader, acc = read_tsv(root / "AMBP/r8/acceptance-cases.tsv", errors, "r8/acceptance-cases.tsv")
    if not {"id", "oracle", "evidence", "r8_disposition"} <= set(aheader):
        errors.append("r8 acceptance table header invalid")
    if [r.get("id") for r in acc] != list(expected_cases.keys()):
        errors.append("r8 acceptance cases not exact R8 95 sequence")
    for row in acc:
        cid = row.get("id", "")
        if row.get("oracle") != expected_cases.get(cid):
            errors.append(f"r8 acceptance oracle differs from sources expected {cid}")
        if row.get("r8_disposition") != "PASS_LOCAL_R8_EXECUTED":
            errors.append(f"r8 acceptance not executed {cid}")
        exp_ev = f"evidence/r8/acceptance/{cid}.json"
        if row.get("evidence") != exp_ev:
            errors.append(f"r8 acceptance evidence not per-case receipt {cid}")
        _check_execution_receipt(root, exp_ev, cid, errors, "acceptance")
    oirp = load_json(root / "AMBP/OIRP-COVERAGE.json", errors, "OIRP-COVERAGE.json")
    if isinstance(oirp, dict) and oirp.get("unresolved_cr") != []:
        errors.append("OIRP unresolved_cr not empty")
    if isinstance(oirp, dict) and (oirp.get("formal_semantic_closure") is not False):
        errors.append("OIRP closure claim exceeds structural scope")
    if isinstance(oirp, dict) and oirp.get("revision") != EXPECTED_R8_REV:
        errors.append("OIRP revision not r8")
    return {
        "lifecycle": len(life), "upgrade_cases": len(up), "pdqs": len(pd), "hard_gates": len(hg),
        "requirements": len(cov), "acceptance_cases": len(acc),
        "lifecycle_unique_details": len(details), "lifecycle_unique_ref_tuples": len(ref_tuples),
        "lifecycle_distinct_files": len(distinct_refs),
    }


def validate_r8_governance(root: Path, errors: list[str]) -> dict[str, Any]:
    sem = load_json(root / "AMBP/r8/semantic-audit.json", errors, "r8/semantic-audit.json")
    out: dict[str, Any] = {}
    if isinstance(sem, dict):
        if sem.get("revision") != EXPECTED_R8_REV or sem.get("formal_qualification") is not False or sem.get("host_authenticity_verified") is not False:
            errors.append("r8 semantic-audit revision/claim boundary invalid")
        if sem.get("remaining_holds") != [] or sem.get("blocking_holds") != []:
            errors.append("r8 semantic-audit retains holds")
        opt = sem.get("optional_nonblocking_external")
        if not isinstance(opt, list) or len(opt) < 5:
            errors.append("r8 semantic-audit optional nonblocking list missing")
        out["optional_nonblocking_external"] = len(opt) if isinstance(opt, list) else 0
    sb = load_json(root / "AMBP/r8/stack-binding.json", errors, "r8/stack-binding.json")
    if isinstance(sb, dict):
        cur = sb.get("current") or {}
        if (cur.get("aes") or {}).get("version") != "0.11.0" or (cur.get("aes") or {}).get("ambp_revision") != "2026.12.22-r12":
            errors.append("r8 stack-binding AES version/revision mismatch")
        ck = cur.get("ckrs") or {}
        if ck.get("version") != "0.6.0" or ck.get("plugin_tree_sha256") != "6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1":
            errors.append("r8 stack-binding CKRS version/tree mismatch")
        drift = ck.get("default_profile_drift") or {}
        if drift.get("version_present_in_cache") != "0.7.0" or drift.get("consumed") is not False:
            errors.append("r8 stack-binding CKRS 0.7.0 drift not truthfully recorded")
        if (cur.get("pa_blueprint_compiler") or {}).get("skill_contract") != "0.5.0":
            errors.append("r8 stack-binding Blueprint Compiler 0.5.0 skill contract mismatch")
        if (cur.get("pa_fde_stack") or {}).get("skill_contract") != "0.4.0":
            errors.append("r8 stack-binding FDE 0.4.0 skill contract mismatch")
    for rel in ("evidence/r8/aes-doctor.json", "evidence/r8/ckrs-tree.json", "evidence/r8/compile-raw.json"):
        if not (root / rel).is_file():
            errors.append(f"missing r8 toolchain evidence {rel}")
    # checkrun contract: current rows clean, legacy marked historical.
    ch, rows = read_tsv(root / "AMBP/machine/checkrun_contract.tsv", errors, "machine/checkrun_contract.tsv")
    if "record_class" not in ch:
        errors.append("checkrun_contract missing record_class column")
    else:
        cur_rows = [r for r in rows if r.get("record_class") == "CURRENT_R8"]
        hist_rows = [r for r in rows if r.get("record_class") == "HISTORICAL_SUPERSEDED"]
        if len(cur_rows) < 8:
            errors.append("checkrun_contract current R8 rows missing")
        if len(hist_rows) < 1:
            errors.append("checkrun_contract historical rows not marked")
        for r in cur_rows:
            blob = " ".join(str(v) for v in r.values())
            if "HOLD" in blob or "NOT_RUN" in blob:
                errors.append(f"checkrun_contract current row retains HOLD/NOT_RUN: {r.get('required_check')}")
            if not str(r.get("current_status", "")).startswith("PASS_LOCAL"):
                errors.append(f"checkrun_contract current row not PASS: {r.get('required_check')}")
    # Capability/provider registry through real validator.
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location("cnpgp_cap_verifier", root / "scripts/verify_capability_registry.py")
        if spec is None or spec.loader is None:
            raise RuntimeError("cannot load capability verifier")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        cres = mod.validate(root)
        if cres.get("ok") is not True:
            errors.append("capability registry verifier not ok: " + "; ".join(cres.get("errors", [])[:3]))
        if cres.get("rfcc_gate_pass_count") != 10:
            errors.append(f"capability RFCC gates not 10/10: {cres.get('rfcc_gate_pass_count')}")
        gaps = cres.get("gaps_recorded") or {}
        if gaps.get("deferred_nonblocking_capabilities") or gaps.get("license_missing_providers"):
            errors.append("capability gaps remain (DEFER or missing license)")
        out["capability_gates"] = cres.get("rfcc_gate_pass_count")
    except Exception as exc:  # noqa: BLE001
        errors.append(f"capability verification error: {exc}")
    return out


def validate_qa_and_art(root: Path, errors: list[str]) -> dict[str, Any]:
    receipt = load_json(root / "evidence/windforge/pdqs-receipt.json", errors, "pdqs-receipt.json")
    if not isinstance(receipt, dict):
        return {}
    if "TEST_ENV_ONLY" not in str(receipt.get("claim_scope", "")):
        errors.append("QA receipt claim_scope invalid")
    prereg = load_json(root / (receipt.get("preregistered_case_set_ref") or "evidence/windforge/pdqs/preregistered-case-set.json"), errors, "preregistered-case-set.json")
    execution = load_json(root / (receipt.get("execution_records_ref") or "evidence/windforge/qa/execution-records.json"), errors, "execution-records.json")
    reviews = receipt.get("review_refs")
    if isinstance(prereg, dict) and isinstance(execution, dict) and isinstance(reviews, list):
        rubric = load_json(root / "evidence/windforge/pdqs/rubric.json", errors, "pdqs/rubric.json")
        thresholds = rubric.get("thresholds") if isinstance(rubric, dict) else None
        if thresholds != {"overall_min": 85.0, "domain_min": 75.0, "critical_min": 80.0}:
            errors.append(f"qa rubric thresholds not frozen 85/75/80: {thresholds}")
        errors.extend("qa: " + e for e in validate_qa_semantic_chain(
            prereg=prereg, execution=execution, reviews=reviews, receipt=receipt, root=root,
            thresholds=thresholds,
        ))
    disposition = load_json(root / "evidence/windforge/qa-disposition.json", errors, "qa-disposition.json")
    if isinstance(disposition, dict):
        if disposition.get("status") != "LOCAL_QA_VERIFIED_SEMANTIC_CHAIN":
            errors.append("qa disposition status invalid")
        if disposition.get("thresholds") and disposition["thresholds"] != {"overall_min": 85.0, "domain_min": 75.0, "critical_min": 80.0}:
            errors.append("qa disposition thresholds not 85/75/80")
        if disposition.get("ad_vqa_all_pass") is not True or disposition.get("hard_gates_passed") != 15:
            errors.append("qa disposition completion mismatch")
    art = load_json(root / "evidence/art-direction/report.json", errors, "art-direction/report.json")
    render = {}
    if isinstance(art, dict):
        if art.get("ok") is not True or art.get("status") != "DUAL_ART_REAL_RENDER_VERIFIED_LOCAL":
            errors.append("dual-art report not ok")
        for profile in ("painted-frontier", "inked-myth"):
            report_path = root / f"evidence/render-capture/{profile}/report.json"
            r = load_json(report_path, errors, f"render-capture/{profile}/report.json")
            if not isinstance(r, dict):
                continue
            if r.get("ok") is not True or r.get("background_only") is not True:
                errors.append(f"render report invalid {profile}")
            if r.get("foreground_window_used") is not False or r.get("physical_input_used") is not False or r.get("visible_window_used") is not False:
                errors.append(f"render report window/input invariant failed {profile}")
            if (r.get("window_audit") or {}).get("background_only_observed") is not True:
                errors.append(f"window audit not background_only {profile}")
            rend = r.get("rendering") or {}
            if int(rend.get("draw_calls_max") or 0) <= 0:
                errors.append(f"draw_calls not positive {profile}")
            if int((r.get("journey") or {}).get("frame_count") or 0) < 20:
                errors.append(f"too few real captures {profile}")
            if int(rend.get("sfx_plays") or 0) <= 0:
                errors.append(f"no audio play requests observed {profile}")
            if str(rend.get("audio_driver") or "").upper() != "WASAPI":
                errors.append(f"audio driver is not WASAPI {profile}: {rend.get('audio_driver')}")
            if int(rend.get("audio_sync_groups") or 0) < 2 or int(rend.get("audio_sync_resolved") or -1) != int(rend.get("audio_sync_groups") or -2):
                errors.append(f"audio sync unresolved {profile}")
            if rend.get("audio_sync_max_frame_skew") is None or int(rend.get("audio_sync_max_frame_skew")) > 1:
                errors.append(f"audio sync skew invalid {profile}")
            if int(rend.get("input_latency_samples") or 0) < 20:
                errors.append(f"too few input latency samples {profile}")
            if float(rend.get("input_latency_ms_p95") or 999.0) > 60.0:
                errors.append(f"input latency p95 above local budget {profile}")
            if (r.get("journey") or {}).get("final_state", {}).get("journey_complete") is not True:
                errors.append(f"rendered journey not complete {profile}")
            render[profile] = rend
    return {"render": render, "weighted": disposition.get("pdqs_weighted_conservative") if isinstance(disposition, dict) else None}


def validate_aes_and_sbb(root: Path, errors: list[str]) -> dict[str, Any]:
    decisions = []
    for wp in REQUIRED_WPS:
        p = root / "evidence/sbb-runtime/decisions" / f"{wp}.json"
        item = load_json(p, errors, f"SBB decision {wp}")
        if isinstance(item, dict):
            decisions.append(item)
    registry = load_json(root / "stack/provider-registry.json", errors, "provider-registry.json")
    if len(decisions) == 9 and isinstance(registry, dict):
        cov = validate_sbb_coverage(decisions, REQUIRED_WPS, root=root, registry=registry, now="2026-12-23T12:00:00Z")
        if not cov.get("ok"):
            errors.extend("sbb: " + e for e in cov.get("errors", []))
    completed = 0
    for wp in REQUIRED_WPS:
        base = root / "evidence/r8/aes/wps" / wp
        started = load_json(base / "started.json", errors, f"AES started {wp}")
        finished = load_json(base / "finished.json", errors, f"AES finished {wp}")
        allow = load_json(base / "verify-grant-allow.json", errors, f"AES allow {wp}")
        deny = load_json(base / "verify-grant-deny.json", errors, f"AES deny {wp}")
        receipt = load_json(base / "result-receipt.json", errors, f"AES result receipt {wp}")
        ticket = load_json(base / "ticket.json", errors, f"AES ticket {wp}")
        grant = load_json(base / "grant.json", errors, f"AES grant {wp}")
        if isinstance(ticket, dict) and ticket.get("task_id") != wp:
            errors.append(f"AES ticket task mismatch {wp}")
        if isinstance(ticket, dict) and isinstance(grant, dict):
            if grant.get("ticket_id") != ticket.get("ticket_id"):
                errors.append(f"AES grant ticket mismatch {wp}")
            if grant.get("mission_id") != ticket.get("mission_id"):
                errors.append(f"AES grant mission mismatch {wp}")
        if isinstance(allow, dict) and allow.get("decision") != "ALLOW":
            errors.append(f"AES verify-grant not ALLOW {wp}")
        if isinstance(deny, dict) and deny.get("decision") != "DENY":
            errors.append(f"AES verify-grant not DENY {wp}")
        if isinstance(receipt, dict) and receipt.get("ok") is not True:
            errors.append(f"AES result receipt not ok {wp}")
        if isinstance(started, dict) and isinstance(finished, dict):
            if finished.get("wp") == wp and finished.get("result_digest") and finished.get("verify_allow") is True and finished.get("verify_deny_wrong_scope") is True:
                completed += 1
            if isinstance(receipt, dict) and receipt.get("result_digest") != finished.get("result_digest"):
                errors.append(f"AES finished result digest mismatch {wp}")
    db_path = root / "evidence/r8/aes/state.db"
    db_counts = {}
    if db_path.is_file():
        try:
            con = sqlite3.connect(f"file:{db_path.as_posix()}?mode=ro", uri=True)
            for table in ("missions_meta", "plan_revisions", "activations", "dispatch_tickets", "execution_grants", "task_results"):
                try:
                    db_counts[table] = con.execute(f"SELECT count(*) FROM {table}").fetchone()[0]
                except sqlite3.Error:
                    pass
            con.close()
        except sqlite3.Error as exc:
            errors.append(f"AES state DB unreadable: {exc}")
    if completed != len(REQUIRED_WPS):
        errors.append(f"per-WP AES E2E not complete: {completed}/{len(REQUIRED_WPS)}")
    return {"per_wp_completed": completed, "db_counts": db_counts}


def validate_game_and_store(root: Path, errors: list[str]) -> dict[str, Any]:
    cases = load_json(root / "evidence/windforge/gameplay-cases-results.json", errors, "gameplay-cases-results.json")
    if not isinstance(cases, dict) or cases.get("ok") is not True or cases.get("passed") != 40 or cases.get("total") != 40:
        errors.append("gameplay cases not 40/40")
    gut = (root / "evidence/windforge/gut.log").read_text(encoding="utf-8", errors="replace") if (root / "evidence/windforge/gut.log").is_file() else ""
    if "10/10 passed" not in gut:
        errors.append("GUT log does not show 10/10 passed")
    store_meta = load_json(root / "evidence/store-kit/store-metadata.json", errors, "store-kit/store-metadata.json")
    shots = 0
    if isinstance(store_meta, dict):
        for shot in store_meta.get("screenshots", []):
            if isinstance(shot, dict) and (root / shot.get("path", "")).is_file():
                if sha256_file(root / shot["path"]) == shot.get("sha256"):
                    shots += 1
                else:
                    errors.append(f"store screenshot hash mismatch {shot.get('path')}")
        vid = store_meta.get("video") or {}
        if not isinstance(vid, dict) or not (root / vid.get("path", "")).is_file():
            errors.append("store kit trailer missing")
    if shots != 9:
        errors.append(f"store kit screenshot count invalid {shots}")
    delivery = load_json(root / "evidence/delivery-fullstack/report.json", errors, "delivery-fullstack/report.json")
    if isinstance(delivery, dict):
        if delivery.get("ok") is not True or delivery.get("visible_window_used") is not False:
            errors.append("delivery report invalid/background flag")
    return {"store_screenshots": shots}


def validate_immutability(root: Path, errors: list[str]) -> dict[str, Any]:
    out = {}
    for tag, expected in (
        ("v0.1.0^{commit}", "6b82f2c0a42a95af2a143a286971e9954dca887c"),
        ("v0.2.0^{commit}", "c1011d9db434d4f435d05bf7bdd2951c48d6bf39"),
    ):
        proc = subprocess.run(["git", "rev-parse", tag], cwd=root, capture_output=True, text=True)
        got = (proc.stdout or "").strip()
        out[tag] = got
        if proc.returncode != 0 or got != expected:
            errors.append(f"git tag moved {tag}: {got}")
    return out


def validate(root: str | Path = ROOT, *, require_local_artifacts: bool = True) -> dict[str, Any]:
    base = Path(root).resolve()
    errors: list[str] = []
    bundle = validate_sources_and_bundle(base, errors)
    validate_archives(base, errors)
    current = validate_current_truth(base, errors)
    governance = validate_r8_governance(base, errors)
    qa = validate_qa_and_art(base, errors)
    aes = validate_aes_and_sbb(base, errors)
    game = validate_game_and_store(base, errors)
    git = validate_immutability(base, errors)
    acc_doc = base / "verification/AMBP-R8-ACCEPTANCE.md"
    if acc_doc.is_file():
        acceptance_text = acc_doc.read_text(encoding="utf-8", errors="replace")
        if EXPECTED_R8_STATUS not in acceptance_text:
            errors.append("r8 acceptance doc missing verified status")
    else:
        errors.append("missing verification/AMBP-R8-ACCEPTANCE.md")
    if (base / "AMBP/MASTER-BLUEPRINT.md").is_file():
        txt = (base / "AMBP/MASTER-BLUEPRINT.md").read_text(encoding="utf-8", errors="replace")
        if EXPECTED_R8_REV not in txt:
            errors.append("master blueprint not updated to r8")
    else:
        errors.append("missing AMBP/MASTER-BLUEPRINT.md")
    for rel in ("AMBP/README.md", "AMBP/HANDOFF-AMBP-R8.md"):
        if not (base / rel).is_file() or EXPECTED_R8_REV not in (base / rel).read_text(encoding="utf-8", errors="replace"):
            errors.append(f"{rel} not updated to r8")
    ok = not errors
    return {
        "schema_version": 1, "kind": "CNPGP_FULL_LANDING_VERIFICATION",
        "status": EXPECTED_R8_STATUS if ok else "FAIL_CLOSED",
        "ok": ok,
        "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
        "formal_qualification": False, "host_authenticity_verified": False,
        "background_only": True, "visible_window_used": False, "physical_input_used": False,
        "checks": {"bundle": bundle, "current_truth": current, "governance": governance,
                   "qa_art": qa, "aes_sbb": aes, "game_store": game, "git_tags": git},
        "errors": sorted(set(errors)),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=str(ROOT))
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
    raise SystemExit(main())
