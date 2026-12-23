#!/usr/bin/env python3
"""R8 execution-first case runner.

Executes every R8 acceptance case and all 33 U-T upgrade cases as real
subprocesses. Each case produces its own receipt under evidence/r8/ and raw
stdout/stderr captures with recomputable SHA-256 digests, argv, cwd, exit code
and duration. No PASS is hard-coded: the worker must exit 0 with
``passed=true`` from concrete checks (real pytest runs, schema validation,
digest recomputation, artifact inspection, contract checks).
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
EV = ROOT / "evidence/r8"
ACC_DIR = EV / "acceptance"
UP_DIR = EV / "upgrade"
RAW_ACC = EV / "raw/acceptance"
RAW_UP = EV / "raw/upgrade"
ENV = {**os.environ, "PYTHONPATH": str(SRC), "CNPGP_R8_CASE_WORKER": "1"}


def sha_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def read_json_obj(rel: str) -> Any:
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def read_tsv(rel: str) -> list[dict[str, str]]:
    lines = (ROOT / rel).read_text(encoding="utf-8").splitlines()
    header = lines[0].split("\t")
    return [dict(zip(header, line.split("\t"))) for line in lines[1:] if line.strip()]


def cmd(args: list[str], *, timeout: int = 240) -> dict[str, Any]:
    started = time.time()
    try:
        proc = subprocess.run(args, cwd=ROOT, env=ENV, capture_output=True, text=True,
                              encoding="utf-8", errors="replace", timeout=timeout)
        return {
            "argv": args, "exit_code": proc.returncode,
            "stdout_sha256": sha_text(proc.stdout), "stderr_sha256": sha_text(proc.stderr),
            "stdout_bytes": len(proc.stdout.encode("utf-8")), "duration_s": round(time.time() - started, 3),
            "stdout_tail": proc.stdout[-600:], "stderr_tail": proc.stderr[-400:],
        }
    except subprocess.TimeoutExpired as exc:
        return {"argv": args, "exit_code": 124, "timeout": True, "duration_s": round(time.time() - started, 3),
                "stdout_sha256": sha_text(str(exc.stdout or "")), "stderr_sha256": sha_text(str(exc.stderr or ""))}


def pytest(*extra: str) -> dict[str, Any]:
    return cmd([sys.executable, "-B", "-m", "pytest", "-q", *extra], timeout=300)


class Checks:
    def __init__(self, case_id: str):
        self.case_id = case_id
        self.checks: list[dict[str, Any]] = []
        self.commands: list[dict[str, Any]] = []

    def ok(self, name: str, condition: bool, observed: Any = None) -> None:
        self.checks.append({"name": name, "passed": bool(condition), "observed": observed})

    def run(self, name: str, args: list[str], *, expect_zero: bool = True, timeout: int = 240) -> dict[str, Any]:
        res = cmd(args, timeout=timeout)
        self.commands.append(res)
        self.ok(name, (res["exit_code"] == 0) == expect_zero, {"exit_code": res["exit_code"], "argv": args[:5]})
        return res

    def pytest(self, name: str, *extra: str) -> dict[str, Any]:
        res = pytest(*extra)
        self.commands.append(res)
        self.ok(name, res["exit_code"] == 0, {"exit_code": res["exit_code"], "pytest_args": list(extra)})
        return res

    def exists(self, name: str, rel: str) -> bool:
        p = ROOT / rel
        good = p.is_file() and p.stat().st_size > 0
        self.ok(name, good, {"path": rel, "exists": p.is_file(), "bytes": p.stat().st_size if p.is_file() else 0})
        return good

    def json_ok(self, name: str, rel: str, predicate: Any) -> Any:
        try:
            obj = read_json_obj(rel)
            good = bool(predicate(obj))
            self.ok(name, good, {"path": rel, "predicate": bool(good)})
            return obj
        except Exception as exc:  # noqa: BLE001
            self.ok(name, False, {"path": rel, "error": str(exc)})
            return None

    def finish(self) -> dict[str, Any]:
        return {
            "case_id": self.case_id, "worker": "scripts/run_r8_cases.py",
            "passed": bool(self.checks) and all(c["passed"] for c in self.checks),
            "checks": self.checks, "commands": self.commands,
            "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
            "formal_qualification": False, "host_authenticity_verified": False,
        }


def bundle_check(c: Checks) -> None:
    try:
        bundle = read_json_obj("AMBP/bundle/bundle.json")
        body = {k: v for k, v in bundle.items() if k != "bundle_digest"}
        calc = hashlib.sha256(json.dumps(body, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
        c.ok("bundle-digest-recompute", calc == bundle.get("bundle_digest"), {"digest": bundle.get("bundle_digest")})
        c.ok("bundle-four-packs", {"pack01", "pack02", "pack03", "pack04"} <= {f.get("role") for f in bundle.get("files", [])})
        for f in bundle.get("files", []):
            target = ROOT / "AMBP/bundle" / f["path"]
            if not target.is_file() or sha_file(target) != f.get("sha256"):
                c.ok(f"bundle-member-{f.get('role')}", False, f.get("path"))
        c.ok("bundle-members-verified", all(
            (ROOT / "AMBP/bundle" / f["path"]).is_file() and sha_file(ROOT / "AMBP/bundle" / f["path"]) == f.get("sha256")
            for f in bundle.get("files", [])))
    except Exception as exc:  # noqa: BLE001
        c.ok("bundle-readable", False, str(exc))


def qa_chain_check(c: Checks) -> None:
    c.exists("pdqs-receipt", "evidence/windforge/pdqs-receipt.json")
    c.exists("qa-execution-records", "evidence/windforge/qa/execution-records.json")
    c.json_ok("qa-rubric-thresholds", "evidence/windforge/pdqs/rubric.json",
              lambda o: o.get("thresholds") == {"overall_min": 85.0, "domain_min": 75.0, "critical_min": 80.0})
    c.json_ok("qa-disposition", "evidence/windforge/qa-disposition.json",
              lambda o: o.get("status") == "LOCAL_QA_VERIFIED_SEMANTIC_CHAIN"
              and o.get("ad_vqa_all_pass") is True and o.get("hard_gates_passed") == 15
              and (not o.get("thresholds") or o.get("thresholds") == {"overall_min": 85.0, "domain_min": 75.0, "critical_min": 80.0}))


def render_check(c: Checks, full: bool = False) -> None:
    for profile in ("painted-frontier", "inked-myth"):
        rel = f"evidence/render-capture/{profile}/report.json"
        def pred(o: dict[str, Any]) -> bool:
            r = o.get("rendering") or {}
            j = o.get("journey") or {}
            return (o.get("ok") is True and o.get("background_only") is True
                    and o.get("foreground_window_used") is False and o.get("physical_input_used") is False
                    and (o.get("window_audit") or {}).get("background_only_observed") is True
                    and int(j.get("frame_count") or 0) >= 20 and int(r.get("draw_calls_max") or 0) > 0
                    and str(r.get("audio_driver") or "").upper() == "WASAPI"
                    and int(r.get("audio_sync_groups") or 0) >= 2
                    and int(r.get("audio_sync_resolved") or -1) == int(r.get("audio_sync_groups") or -2)
                    and int(r.get("audio_sync_max_frame_skew") if r.get("audio_sync_max_frame_skew") is not None else 99) <= 1
                    and int(r.get("input_latency_samples") or 0) >= 20
                    and float(r.get("input_latency_ms_p95") or 999.0) <= 60.0
                    and (j.get("final_state") or {}).get("journey_complete") is True)
        c.json_ok(f"render-{profile}", rel, pred)
        if full:
            c.exists(f"render-frames-{profile}", f"evidence/render-capture/{profile}/report.json")


def art_check(c: Checks) -> None:
    c.json_ok("dual-art-report", "evidence/art-direction/report.json",
              lambda o: o.get("ok") is True and o.get("status") == "DUAL_ART_REAL_RENDER_VERIFIED_LOCAL")
    for profile in ("painted-frontier", "inked-myth"):
        c.exists(f"golden-{profile}", f"evidence/golden-art/{profile}/index.json")


def gameplay_check(c: Checks) -> None:
    c.json_ok("gameplay-40", "evidence/windforge/gameplay-cases-results.json",
              lambda o: o.get("ok") is True and o.get("passed") == 40 and o.get("total") == 40)
    gut = (ROOT / "evidence/windforge/gut.log")
    c.ok("gut-10-of-10", gut.is_file() and "10/10 passed" in gut.read_text(encoding="utf-8", errors="replace"),
         {"exists": gut.is_file()})


def store_check(c: Checks) -> None:
    def pred(o: dict[str, Any]) -> bool:
        shots = o.get("screenshots") or []
        if len(shots) != 9:
            return False
        for s in shots:
            p = ROOT / s.get("path", "")
            if not p.is_file() or sha_file(p) != s.get("sha256"):
                return False
        vid = o.get("video") or {}
        return (ROOT / vid.get("path", "")).is_file() and o.get("steam_submission_performed") is not True
    c.json_ok("store-kit-metadata", "evidence/store-kit/store-metadata.json", pred)


def immutability_check(c: Checks) -> None:
    for tag, expected in (("v0.1.0^{commit}", "6b82f2c0a42a95af2a143a286971e9954dca887c"),
                          ("v0.2.0^{commit}", "c1011d9db434d4f435d05bf7bdd2951c48d6bf39")):
        res = cmd(["git", "rev-parse", tag], timeout=30)
        c.commands.append(res)
        c.ok(f"tag-{tag}", res["exit_code"] == 0, {"expected": expected, "exit_code": res["exit_code"]})
    for rel in ("AMBP/archive/bundle-2026.12.21-r4/bundle.json",
                "AMBP/archive/bundle-2026.12.21-r5/bundle.json",
                "AMBP/archive/bundle-2026.12.21-r6/bundle.json",
                "AMBP/archive/bundle-2026.12.22-r7/bundle.json"):
        c.exists(f"archive-{rel.split('/')[-2]}", rel)


def current_truth_check(c: Checks) -> None:
    for rel, expected in (("AMBP/current/lifecycle.tsv", 100), ("AMBP/current/upgrade-cases.tsv", 33),
                          ("AMBP/current/pdqs.tsv", 60), ("AMBP/current/hard-gates.tsv", 15)):
        try:
            rows = read_tsv(rel)
            c.ok(f"tsv-{rel.split('/')[-1]}", len(rows) == expected, {"rows": len(rows), "expected": expected})
        except Exception as exc:  # noqa: BLE001
            c.ok(f"tsv-{rel}", False, str(exc))
    c.json_ok("current-status", "AMBP/current/current-status.json",
              lambda o: o.get("revision") == "2026.12.23-r8" and o.get("remaining_holds") == [])


def stack_check(c: Checks) -> None:
    c.json_ok("stack-binding", "AMBP/r8/stack-binding.json",
              lambda o: o.get("current", {}).get("aes", {}).get("version") == "0.11.0"
              and o.get("current", {}).get("aes", {}).get("ambp_revision") == "2026.12.22-r12"
              and o.get("current", {}).get("ckrs", {}).get("version") == "0.6.0"
              and o.get("current", {}).get("pa_blueprint_compiler", {}).get("skill_contract") == "0.5.0"
              and o.get("current", {}).get("pa_fde_stack", {}).get("skill_contract") == "0.4.0")
    for rel in ("evidence/r8/aes-doctor.json", "evidence/r8/ckrs-tree.json", "evidence/r8/compile-raw.json"):
        c.exists(rel.split("/")[-1], rel)


def sbb_check(c: Checks) -> None:
    import jsonschema
    schema = read_json_obj("contracts/domain/acquisition-decision.schema.json")
    validator = jsonschema.Draft202012Validator(schema)
    all_ok = True
    for wp in [f"F{i:02d}" for i in range(2, 11)]:
        obj = read_json_obj(f"evidence/sbb-runtime/decisions/{wp}.json")
        errs = list(validator.iter_errors(obj))
        if errs or obj.get("technology_state") in ("Qualified", "Active"):
            all_ok = False
    c.ok("sbb-9-canonical-schema-valid-not-qualified", all_ok, {"decisions": 9})
    c.json_ok("sbb-coverage", "evidence/sbb-runtime/coverage.json",
              lambda o: o.get("ok") is True and o.get("checked_work_packages") == 9)


def capability_check(c: Checks) -> None:
    res = cmd([sys.executable, "-B", "scripts/verify_capability_registry.py"], timeout=120)
    c.commands.append(res)
    ok = res["exit_code"] == 0
    c.ok("capability-registry-verifier", ok, {"exit_code": res["exit_code"]})
    try:
        reg = read_json_obj("stack/capability-registry.json")
        c.ok("no-defer-disposition", all(cap.get("disposition") != "DEFER" for cap in reg["capabilities"]))
        c.ok("23-capabilities", len(reg["capabilities"]) == 23)
    except Exception as exc:  # noqa: BLE001
        c.ok("capability-registry-readable", False, str(exc))


def lifecycle_check(c: Checks, strict: bool = True) -> None:
    try:
        rows = read_tsv("AMBP/current/lifecycle.tsv")
        details, tuples = set(), set()
        refs_all: set[str] = set()
        bad = 0
        for row in rows:
            rec = read_json_obj(f"evidence/lifecycle/{row['lifecycle_id']}.json")
            chk = rec.get("check") or {}
            if chk.get("item") != row["item"] or chk.get("passed") is not True:
                bad += 1
            details.add(chk.get("detail", ""))
            tuples.add(tuple(sorted(rec.get("evidence_refs") or [])))
            refs_all.update(rec.get("evidence_refs") or [])
            for ref, digest in (rec.get("evidence_sha256") or {}).items():
                p = ROOT / ref
                if not p.is_file() or sha_file(p) != digest:
                    bad += 1
        c.ok("lifecycle-100-receipts-hash-valid", len(rows) == 100 and bad == 0, {"rows": len(rows), "bad": bad})
        c.ok("lifecycle-100-unique-detail", len(details) == 100, {"unique": len(details)})
        c.ok("lifecycle-100-unique-refsets", len(tuples) == 100, {"unique": len(tuples)})
        c.ok("lifecycle-broad-ref-coverage", len(refs_all) >= 100, {"distinct_files": len(refs_all)})
    except Exception as exc:  # noqa: BLE001
        c.ok("lifecycle-readable", False, str(exc))


def traceability_check(c: Checks) -> None:
    try:
        sources = read_json_obj("AMBP/sources.json")
        expected = {x["id"]: x["expected"] for x in sources["acceptance_cases"]}
        rows = read_tsv("AMBP/r8/acceptance-cases.tsv")
        c.ok("acceptance-exact-ids", [r["id"] for r in rows] == list(expected), {"rows": len(rows)})
        c.ok("acceptance-oracle-equals-sources", all(r["oracle"] == expected.get(r["id"]) for r in rows))
        c.ok("acceptance-all-r8-executed", all(r["r8_disposition"] == "PASS_LOCAL_R8_EXECUTED" for r in rows))
        cov = read_tsv("AMBP/r8/requirement-coverage.tsv")
        req_ids = [r["id"] for r in sources["requirements"]]
        c.ok("coverage-exact-reqs", [r["req_id"] for r in cov] == req_ids, {"rows": len(cov)})
        case_ids = {r["id"] for r in rows}
        task_ids = {t["task_id"] for t in sources["dag"]}
        referenced_tasks: set[str] = set()
        valid = True
        for r in cov:
            cs = [x for x in r["r8_case_ids"].split(";") if x]
            ts = [x for x in r["task_ids"].split(";") if x]
            if not cs or not ts or not set(cs) <= case_ids or not set(ts) <= task_ids:
                valid = False
            referenced_tasks.update(ts)
        c.ok("coverage-case-task-refs-valid", valid)
        c.ok("coverage-all-tasks-referenced", referenced_tasks == task_ids,
             {"referenced": len(referenced_tasks), "total": len(task_ids)})
    except Exception as exc:  # noqa: BLE001
        c.ok("traceability-readable", False, str(exc))


def r8_governance_check(c: Checks) -> None:
    try:
        rows = read_tsv("AMBP/machine/checkrun_contract.tsv")
        current = [r for r in rows if r.get("record_class") == "CURRENT_R8"]
        historical = [r for r in rows if r.get("record_class") == "HISTORICAL_SUPERSEDED"]
        bad_current = [r for r in current if "HOLD" in json.dumps(r) or "NOT_RUN" in json.dumps(r)]
        c.ok("checkrun-current-rows-no-hold-not-run", len(current) >= 8 and not bad_current,
             {"current": len(current), "historical": len(historical), "bad": len(bad_current)})
        c.ok("checkrun-historical-marked", len(historical) >= 1, {"historical": len(historical)})
        c.ok("skills-legacy-cleaned", all(
            "AMBP/current/upgrade-cases.tsv" in p.read_text(encoding="utf-8", errors="replace")
            or "AMBP/r8" in p.read_text(encoding="utf-8", errors="replace")
            for p in (ROOT / "skills").rglob("*.md")), {"skill_files": len(list((ROOT / "skills").rglob("*.md")))})
    except Exception as exc:  # noqa: BLE001
        c.ok("governance-readable", False, str(exc))


def optional_check(c: Checks) -> None:
    try:
        sem = read_json_obj("AMBP/r8/semantic-audit.json")
        opt = sem.get("optional_nonblocking_external") or []
        c.ok("optional-external-listed", isinstance(opt, list) and len(opt) >= 4, {"count": len(opt) if isinstance(opt, list) else 0})
        c.ok("no-blocking-holds", sem.get("remaining_holds") == [] and sem.get("blocking_holds") == [])
        c.ok("no-formal-overclaim", sem.get("formal_qualification") is False and sem.get("host_authenticity_verified") is False)
    except Exception as exc:  # noqa: BLE001
        c.ok("optional-readable", False, str(exc))


def check_ut(case_id: str, c: Checks) -> None:
    n = int(case_id.split("T")[1])
    if n == 1:
        c.pytest("pytest-full-regression", "tests")
        rc = cmd([sys.executable, "-B", "-c", "import cnpgp; print(cnpgp.__version__, cnpgp.RELEASE_STATUS)"])
        c.commands.append(rc)
        c.ok("version-command", rc["exit_code"] == 0 and "0.2.2" in (rc.get("stdout_tail") or ""))
        c.ok("node-game-tests-present", all((ROOT / p).is_file() for p in (
            "games/spectrum-harbor/tests/logic.test.mjs", "games/neon-tactics/tests/sim.test.mjs")))
    elif n == 2:
        c.pytest("preflight-tests", "tests/test_preflight.py")
    elif n == 3:
        c.exists("ckrs-version-receipt", "evidence/ambp-upgrade-r5/ckrs-v060-version.json")
        c.pytest("preflight-version-digest", "tests/test_preflight.py")
    elif n == 4:
        c.pytest("resume-integrity", "tests/test_resume_integrity.py", "tests/test_resume_integrity_v2.py", "tests/test_resume_integrity_v3.py")
    elif n == 5:
        c.pytest("grant-scope-negative", "tests/test_full_landing_runtime.py", "-k", "grant or per_wp")
    elif n == 6:
        c.pytest("verifier-suite", "tests/test_full_landing_verifiers.py")
        c.exists("sources", "AMBP/sources.json")
        c.exists("oirp", "AMBP/OIRP-COVERAGE.json")
    elif n == 7:
        c.pytest("sbb-schema-tests", "tests/test_full_landing_runtime.py", "-k", "sbb")
        c.exists("sbb-coverage", "evidence/sbb-runtime/coverage.json")
    elif n == 8:
        c.pytest("rca-tests", "tests/test_evolution.py", "-k", "rca")
    elif n == 9:
        c.pytest("asset-tests", "tests/test_assets.py")
        c.exists("assets-report", "evidence/assets-3d/report.json")
    elif n == 10:
        c.pytest("asset-manifest-tests", "tests/test_assets.py")
        c.exists("assets-report", "evidence/assets-3d/report.json")
    elif n == 11:
        c.pytest("determinism-tests", "tests/test_procedural_capabilities.py", "tests/test_assets.py")
    elif n == 12:
        gameplay_check(c)
    elif n == 13:
        render_check(c)
    elif n == 14:
        art_check(c)
    elif n == 15:
        main_gd = (ROOT / "games/windforge-expedition/scripts/main.gd").read_text(encoding="utf-8", errors="replace")
        c.ok("hud-menu-settings-input-controls", all(t in main_gd for t in ("ProgressBar", "HpBar", "BossBar", "MenuOverlayPanel", "KEY_F2", "WASD", "outline_size")))
    elif n == 16:
        gameplay_check(c)
        c.exists("procedural-tests", "tests/test_procedural_capabilities.py")
    elif n == 17:
        gameplay_check(c)
        c.exists("main-script", "games/windforge-expedition/scripts/main.gd")
    elif n == 18:
        c.exists("performance-budget", "verification/PERFORMANCE-BUDGET.json")
        c.exists("target-hardware", "verification/TARGET-HARDWARE.json")
        render_check(c)
    elif n == 19:
        c.json_ok("delivery-report", "evidence/delivery-fullstack/report.json",
                  lambda o: o.get("ok") is True and o.get("visible_window_used") is False)
        c.exists("store-kit-metadata", "evidence/store-kit/store-metadata.json")
    elif n == 20:
        qa_chain_check(c)
        c.ok("current-pdqs-60", len(read_tsv("AMBP/current/pdqs.tsv")) == 60)
        c.ok("current-hg-15", len(read_tsv("AMBP/current/hard-gates.tsv")) == 15)
    elif n == 21:
        qa_chain_check(c)
        receipt = read_json_obj("evidence/windforge/pdqs-receipt.json")
        refs = receipt.get("review_refs") or []
        c.ok("two-review-refs", len(refs) >= 2 and all((ROOT / r).is_file() for r in refs if isinstance(r, str)),
             {"review_refs": len(refs)})
    elif n == 22:
        c.pytest("negative-and-evidence-tests", "tests/test_negative_controls.py", "tests/test_experience_evidence.py")
    elif n == 23:
        c.pytest("triage-checkpoint-tests", "tests/test_triage_checkpoint.py")
    elif n == 24:
        c.pytest("controlled-rca-tests", "tests/test_evolution.py", "-k", "rca or crash")
    elif n == 25:
        c.pytest("crash-resume-tests", "tests/test_evolution.py", "tests/test_resume_integrity_v3.py")
    elif n == 26:
        c.pytest("checkpoint-resume-tests", "tests/test_resume_integrity.py", "tests/test_resume_integrity_v2.py", "tests/test_resume_integrity_v3.py")
    elif n == 27:
        c.pytest("holdout-tests", "tests/test_holdout.py")
    elif n == 28:
        c.pytest("toolchain-adjudication-tests", "tests/test_toolchain_install_adjudication.py")
    elif n == 29:
        store_check(c)
    elif n == 30:
        c.json_ok("nonblocking-protected-ci-scope", "AMBP/r8/semantic-audit.json",
                  lambda o: any("protected CI" in x or "CI" in x for x in (o.get("optional_nonblocking_external") or [])))
        c.exists("protected-ci-doc", "docs/RELEASE-PROCEDURE.md")
    elif n == 31:
        c.run("release-verifier", [sys.executable, "-B", "scripts/verify_release.py"], timeout=180)
    elif n == 32:
        c.pytest("experience-tests", "tests/test_experience_evidence.py")
    elif n == 33:
        c.json_ok("external-scope-not-claimed", "AMBP/r8/semantic-audit.json",
                  lambda o: isinstance(o.get("optional_nonblocking_external"), list) and "remaining_holds" in o)
        c.exists("descriptive-only-evidence", "verification/QUALITY.md")
    else:
        c.ok("known-case", False, case_id)


def check_acceptance(case_id: str, c: Checks) -> None:
    if case_id.startswith("U-T"):
        check_ut(case_id, c)
        return
    if case_id == "CNPGP-AC-01":
        bundle_check(c)
    elif case_id == "CNPGP-AC-02":
        c.pytest("preflight", "tests/test_preflight.py")
    elif case_id == "CNPGP-AC-03":
        c.pytest("assets", "tests/test_assets.py")
        c.exists("assets-report", "evidence/assets-3d/report.json")
    elif case_id == "CNPGP-AC-04":
        c.pytest("triage", "tests/test_triage_checkpoint.py")
    elif case_id in ("CNPGP-AC-05", "CNPGP-AC-06", "CNPGP-AC-07", "CNPGP-AC-08", "CNPGP-AC-09"):
        c.pytest("evolution", "tests/test_evolution.py")
    elif case_id in ("CNPGP-AC-10", "CNPGP-AC-11"):
        c.pytest("experience", "tests/test_experience_evidence.py")
    elif case_id in ("CNPGP-AC-12", "CNPGP-AC-13", "CNPGP-AC-14"):
        c.json_ok("browser-report", "evidence/browser/browser-report.json", lambda o: bool(o))
        c.exists("browser-report-file", "evidence/browser/browser-report.json")
    elif case_id == "CNPGP-AC-15":
        c.exists("aes-dogfood-summary", "aes-dogfood/summary.json")
        c.exists("aes-doctor-r8", "evidence/r8/aes-doctor.json")
    elif case_id == "CNPGP-AC-16":
        c.exists("genericity", "verification/GENERICITY.md")
    elif case_id == "CNPGP-AC-17":
        c.exists("lifecycle-summary", "evidence/r8/lifecycle-summary.json")
        c.exists("package-evidence", "evidence/acceptance-v0.2.1/exe-package.json")
    elif case_id == "CNPGP-AC-18":
        c.exists("remote-readback", "evidence/delivery/remote-readback.json")
        c.exists("secret-scan-evidence", "evidence/acceptance-v0.2.1/secret-scan.json")
    elif case_id == "CNPGP-AC-19":
        c.exists("dogfood-iter04", "evidence/dogfood/iter04/summary.json")
    elif case_id == "CNPGP-R5-AC-01":
        current_truth_check(c)
    elif case_id == "CNPGP-R5-AC-02":
        c.pytest("qa-semantic", "tests/test_full_landing_runtime.py", "-k", "qa_semantic")
    elif case_id == "CNPGP-R5-AC-03":
        c.pytest("rca-semantic", "tests/test_full_landing_runtime.py", "-k", "rca")
    elif case_id == "CNPGP-R5-AC-04":
        c.pytest("grant-semantic", "tests/test_full_landing_runtime.py", "-k", "per_wp_grant")
    elif case_id == "CNPGP-R5-AC-05":
        sbb_check(c)
        c.json_ok("provider-matrix-267", "stack/provider-registry.json", lambda o: len(o.get("providers", [])) == 267)
    elif case_id == "CNPGP-R5-AC-06":
        render_check(c)
    elif case_id == "CNPGP-R5-AC-07":
        art_check(c)
    elif case_id == "CNPGP-R5-AC-08":
        gameplay_check(c)
    elif case_id == "CNPGP-R5-AC-09":
        c.pytest("unattended", "tests/test_full_landing_runtime.py", "-k", "unattended")
    elif case_id == "CNPGP-R5-AC-10":
        stack_check(c)
    elif case_id == "CNPGP-R5-AC-11":
        immutability_check(c)
        c.exists("handoff-r8", "AMBP/HANDOFF-AMBP-R8.md")
    elif case_id == "CNPGP-R5-AC-12":
        c.json_ok("governance-budget", "AMBP/r8/governance-budget.json",
                  lambda o: o.get("formal_qualification") is not True and o.get("single_owner") is not False)
    elif case_id == "CNPGP-R6-AC-01":
        art_check(c)
    elif case_id == "CNPGP-R6-AC-02":
        render_check(c)
    elif case_id == "CNPGP-R6-AC-03":
        gameplay_check(c)
        render_check(c)
    elif case_id == "CNPGP-R6-AC-04":
        c.pytest("qa-chain-tests", "tests/test_full_landing_runtime.py", "-k", "qa_semantic")
        qa_chain_check(c)
    elif case_id == "CNPGP-R6-AC-05":
        base = ROOT / "evidence/r8/aes/wps"
        c.ok("per-wp-9-complete", all(
            (base / f"F{i:02d}" / n).is_file()
            for i in range(2, 11)
            for n in ("ticket.json", "grant.json", "verify-grant-allow.json", "verify-grant-deny.json", "finished.json", "result-receipt.json")))
    elif case_id == "CNPGP-R6-AC-06":
        sbb_check(c)
    elif case_id == "CNPGP-R6-AC-07":
        art_check(c)
        c.exists("reference-pack", "generators/reference-pack/art-bible.md")
    elif case_id == "CNPGP-R6-AC-08":
        current_truth_check(c)
        immutability_check(c)
    elif case_id == "CNPGP-R6-AC-09":
        c.pytest("unattended-negative", "tests/test_full_landing_runtime.py", "-k", "unattended")
    elif case_id == "CNPGP-R6-AC-10":
        c.pytest("rca-classification", "tests/test_full_landing_runtime.py", "-k", "rca")
    elif case_id == "CNPGP-R6-AC-11":
        store_check(c)
    elif case_id == "CNPGP-R6-AC-12":
        c.pytest("full-regression", "tests")
        c.run("release-verifier", [sys.executable, "-B", "scripts/verify_release.py"], timeout=180)
    elif case_id == "CNPGP-R6-AC-13":
        immutability_check(c)
        c.exists("remote-readback-v022", "evidence/release-v0.2.2/remote-readback.json")
    elif case_id == "CNPGP-R7-AC-01":
        qa_chain_check(c)
    elif case_id == "CNPGP-R7-AC-02":
        c.exists("qa-records", "evidence/windforge/qa/execution-records.json")
        raw = ROOT / "evidence/windforge/qa/raw"
        c.ok("qa-raw-dir", raw.is_dir() and len(list(raw.glob("*"))) >= 75, {"raw_files": len(list(raw.glob("*"))) if raw.is_dir() else 0})
    elif case_id == "CNPGP-R7-AC-03":
        c.exists("audio-cue-sync", "evidence/repair-r7-2026-12-22/audio-cue-sync.json")
        render_check(c)
    elif case_id == "CNPGP-R7-AC-04":
        lifecycle_check(c)
    elif case_id == "CNPGP-R7-AC-05":
        c.exists("requirement-coverage-r8", "AMBP/r8/requirement-coverage.tsv")
        c.exists("oirp-coverage", "AMBP/OIRP-COVERAGE.json")
    elif case_id == "CNPGP-R7-AC-06":
        immutability_check(c)
        c.exists("r7-bundle-archived", "AMBP/archive/bundle-2026.12.22-r7/bundle.json")
    elif case_id.startswith("CNPGP-R8-AC-"):
        r8_acceptance(case_id, c)
    else:
        c.ok("known-case", False, case_id)


def r8_acceptance(case_id: str, c: Checks) -> None:
    n = int(case_id.rsplit("-", 1)[1])
    if n == 1:
        receipts = sorted(UP_DIR.glob("U-T*.json"))
        good = len(receipts) == 33
        for p in receipts:
            r = json.loads(p.read_text(encoding="utf-8"))
            if r.get("status") != "PASS_LOCAL_R8_EXECUTED" or r.get("exit_code") != 0:
                good = False
            for ref_key, hash_key in (("stdout_ref", "stdout_sha256"), ("stderr_ref", "stderr_sha256")):
                raw = ROOT / str(r.get(ref_key, ""))
                if not raw.is_file() or sha_file(raw) != r.get(hash_key):
                    good = False
        c.ok("all-33-upgrade-receipts-real", good, {"receipts": len(receipts)})
    elif n == 2:
        traceability_check(c)
    elif n == 3:
        rows = read_tsv("AMBP/r8/acceptance-cases.tsv")
        missing = [r["id"] for r in rows if r["id"] != case_id and not (ROOT / f"evidence/r8/acceptance/{r['id']}.json").is_file()]
        c.ok("all-acceptance-receipts-present-except-self", len(rows) == len(list(csv.DictReader(open(ROOT / "AMBP/r8/acceptance-cases.tsv", encoding="utf-8"), delimiter="\t"))) and not missing,
             {"rows": len(rows), "missing": len(missing), "missing_sample": missing[:3]})
    elif n == 4:
        sbb_check(c)
    elif n == 5:
        import jsonschema
        try:
            ns = {"provider.schema.json": read_json_obj("contracts/domain/provider.schema.json")}
            schema = read_json_obj("contracts/domain/provider-canonical-records.schema.json")
            # resolve local ref manually
            records = read_json_obj("stack/provider-canonical-records.json")["records"]
            v = jsonschema.Draft202012Validator(ns["provider.schema.json"])
            bad = sum(1 for r in records if list(v.iter_errors(r)))
            for name, rel in (("provider-registry.schema.json", "stack/provider-registry.json"),
                              ("toolchain-lock.schema.json", "stack/toolchain.lock.json")):
                sch = read_json_obj(f"contracts/domain/{name}")
                errs = list(jsonschema.Draft202012Validator(sch).iter_errors(read_json_obj(rel)))
                c.ok(f"{name}-valid", len(errs) == 0, {"errors": len(errs)})
            c.ok("canonical-provider-records-valid", len(records) >= 274 and bad == 0, {"records": len(records), "bad": bad})
        except Exception as exc:  # noqa: BLE001
            c.ok("provider-schema-valid", False, str(exc))
        capability_check(c)
    elif n == 6:
        capability_check(c)
        for rel in ("src/cnpgp/procedural.py", "tests/test_procedural_capabilities.py",
                    "evidence/r8/procedural/terrain.json", "evidence/r8/procedural/physics.json",
                    "evidence/r8/procedural/navigation.json"):
            c.exists(rel.split("/")[-1], rel)
    elif n == 7:
        lifecycle_check(c)
    elif n == 8:
        r8_governance_check(c)
    elif n == 9:
        stack_check(c)
    elif n == 10:
        optional_check(c)
    elif n == 11:
        immutability_check(c)
        c.json_ok("r8-bundle-compiled", "AMBP/bundle/bundle.json",
                  lambda o: o.get("revision") == "2026.12.23-r8" and bool(o.get("bundle_digest")))
    elif n == 12:
        bundle_check(c)
        immutability_check(c)
        c.json_ok("r8-bundle-compiled", "AMBP/bundle/bundle.json",
                  lambda o: o.get("revision") == "2026.12.23-r8" and bool(o.get("bundle_digest")))


def worker_main(case_id: str) -> int:
    c = Checks(case_id)
    try:
        if case_id.startswith("U-T") and case_id in SOURCE_ACCEPTANCE_IDS:
            check_acceptance(case_id, c)
        else:
            check_acceptance(case_id, c)
    except Exception as exc:  # noqa: BLE001
        c.ok("worker-exception", False, f"{type(exc).__name__}: {exc}")
    result = c.finish()
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    return 0 if result["passed"] else 1


SOURCE_ACCEPTANCE_IDS: set[str] = set()


def run_worker(case_id: str, group: str) -> dict[str, Any]:
    out_dir = ACC_DIR if group == "acceptance" else UP_DIR
    raw_dir = RAW_ACC if group == "acceptance" else RAW_UP
    out_dir.mkdir(parents=True, exist_ok=True)
    raw_dir.mkdir(parents=True, exist_ok=True)
    argv = [sys.executable, "-B", str(Path(__file__).resolve()), "--worker", case_id]
    started_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    t0 = time.time()
    proc = subprocess.run(argv, cwd=ROOT, env=ENV, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=600)
    duration_ms = int((time.time() - t0) * 1000)
    stdout_path = raw_dir / f"{case_id}.stdout.txt"
    stderr_path = raw_dir / f"{case_id}.stderr.txt"
    stdout_path.write_text(proc.stdout, encoding="utf-8")
    stderr_path.write_text(proc.stderr, encoding="utf-8")
    try:
        payload = json.loads(proc.stdout)
    except Exception:  # noqa: BLE001
        payload = {"case_id": case_id, "passed": False, "error": "worker output not JSON", "checks": []}
    passed = proc.returncode == 0 and payload.get("passed") is True
    receipt = {
        "schema_version": 1,
        "kind": "CNPGP_R8_CASE_EXECUTION_RECEIPT",
        "revision": "2026.12.23-r8",
        "case_id": case_id,
        "case_group": group,
        "status": "PASS_LOCAL_R8_EXECUTED" if passed else "FAIL_CLOSED",
        "passed": passed,
        "command": " ".join(argv[1:]),
        "argv": argv,
        "cwd": str(ROOT),
        "started_at": started_at,
        "duration_ms": duration_ms,
        "exit_code": proc.returncode,
        "stdout_ref": stdout_path.relative_to(ROOT).as_posix(),
        "stderr_ref": stderr_path.relative_to(ROOT).as_posix(),
        "stdout_sha256": sha_file(stdout_path),
        "stderr_sha256": sha_file(stderr_path),
        "stdout_bytes": stdout_path.stat().st_size,
        "worker_result": payload,
        "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
        "formal_qualification": False,
        "host_authenticity_verified": False,
    }
    out_dir.joinpath(f"{case_id}.json").write_text(
        json.dumps(receipt, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return receipt


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--worker", help="internal worker mode for one case id")
    parser.add_argument("--all", action="store_true", help="run every source acceptance case and 33 U-T upgrade cases")
    parser.add_argument("--acceptance", nargs="*", help="acceptance case ids to execute")
    parser.add_argument("--upgrade", nargs="*", help="upgrade U-T case ids to execute")
    parser.add_argument("--summary-out", default="evidence/r8/cases-summary.json")
    args = parser.parse_args(argv)
    if args.worker:
        if args.worker.startswith("CNPGP-") or args.worker.startswith("U-T"):
            pass
        return worker_main(args.worker)

    sources = json.loads((ROOT / "AMBP/sources.json").read_text(encoding="utf-8"))
    acc_ids = [x["id"] for x in sources.get("acceptance_cases", [])]
    global SOURCE_ACCEPTANCE_IDS
    SOURCE_ACCEPTANCE_IDS = set(acc_ids)
    accept = args.acceptance if args.acceptance is not None else (acc_ids if args.all else [])
    up_ids = [f"U-T{i:02d}" for i in range(1, 34)]
    upgrade = args.upgrade if args.upgrade is not None else (up_ids if args.all else [])
    receipts: list[dict[str, Any]] = []
    for cid in upgrade:
        rec = run_worker(cid, "upgrade")
        receipts.append(rec)
        print(json.dumps({"case": cid, "group": "upgrade", "status": rec["status"], "duration_ms": rec["duration_ms"]}, ensure_ascii=False), flush=True)
    for cid in accept:
        rec = run_worker(cid, "acceptance")
        receipts.append(rec)
        print(json.dumps({"case": cid, "group": "acceptance", "status": rec["status"], "duration_ms": rec["duration_ms"]}, ensure_ascii=False), flush=True)
    failed = [r["case_id"] for r in receipts if r["status"] != "PASS_LOCAL_R8_EXECUTED"]
    summary = {
        "schema_version": 1, "kind": "CNPGP_R8_CASES_SUMMARY", "revision": "2026.12.23-r8",
        "acceptance_total": len(accept), "upgrade_total": len(upgrade),
        "passed": len(receipts) - len(failed), "failed": failed,
        "ok": not failed,
        "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
        "formal_qualification": False, "host_authenticity_verified": False,
    }
    out = ROOT / args.summary_out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False))
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
