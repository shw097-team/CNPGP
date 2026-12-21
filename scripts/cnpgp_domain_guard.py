#!/usr/bin/env python3
"""Execution-first PDQS / HG / AD-VQA semantic guard.

This guard checks the receipt against the preregistered case set, the actual
execution record file, two fresh local review arms, evidence hashes and
subject/build digests.  It rejects PASS against NOT_RUN/FAIL/NOT_APPLICABLE,
missing raw refs, stale subject/build, duplicate/missing IDs, unapproved N/A
and self-review.  It remains a local structural guard, not formal
qualification or host attestation.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from cnpgp.full_landing import validate_qa_semantic_chain  # noqa: E402


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def validate_receipt(root: Path, receipt_path: Path) -> dict[str, Any]:
    errors: list[str] = []
    try:
        receipt = read_json(receipt_path)
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "status": "FAIL_CLOSED", "errors": [f"receipt unreadable: {exc}"]}
    if not isinstance(receipt, dict):
        return {"ok": False, "status": "FAIL_CLOSED", "errors": ["receipt not object"]}
    prereg_ref = receipt.get("preregistered_case_set_ref") or "evidence/windforge/pdqs/preregistered-case-set.json"
    execution_ref = receipt.get("execution_records_ref") or "evidence/windforge/qa/execution-records.json"
    try:
        prereg = read_json(root / prereg_ref)
        execution = read_json(root / execution_ref)
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "status": "FAIL_CLOSED", "errors": [f"chain artifact unreadable: {exc}"]}
    if "execution_records_sha256" in receipt:
        import hashlib
        if hashlib.sha256((root / execution_ref).read_bytes()).hexdigest() != receipt["execution_records_sha256"]:
            errors.append("execution_records_sha256 mismatch")
    if "preregistered_case_set_digest" in receipt:
        import hashlib
        if hashlib.sha256((root / prereg_ref).read_bytes()).hexdigest() != receipt["preregistered_case_set_digest"]:
            errors.append("preregistered_case_set_digest mismatch")
    reviews = receipt.get("review_refs")
    if not isinstance(reviews, list):
        errors.append("review_refs missing")
        reviews = []
    rubric_path = root / "evidence/windforge/pdqs/rubric.json"
    thresholds = None
    try:
        rubric = read_json(rubric_path)
        if rubric.get("kind") != "CNPGP_PDQS_RUBRIC":
            errors.append("rubric kind invalid")
        thresholds = rubric.get("thresholds") if isinstance(rubric.get("thresholds"), dict) else None
        if not thresholds or any(thresholds.get(k) is None for k in ("overall_min", "domain_min", "critical_min")):
            errors.append("rubric thresholds missing")
            thresholds = None
    except Exception as exc:  # noqa: BLE001
        errors.append(f"rubric unreadable: {exc}")
    errors.extend(validate_qa_semantic_chain(
        prereg=prereg, execution=execution, reviews=reviews, receipt=receipt, root=root,
        thresholds=thresholds,
    ))
    errors = sorted(set(errors))
    return {
        "schema_version": 1,
        "kind": "CNPGP_DOMAIN_QA_SEMANTIC_GUARD",
        "status": "STRUCTURAL_OK_NOT_FORMAL" if not errors else "FAIL_CLOSED",
        "ok": not errors,
        "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
        "formal_qualification": False,
        "host_authenticity_verified": False,
        "receipt": str(receipt_path.resolve()),
        "subject_digest": receipt.get("subject_digest"),
        "checks": {
            "criteria_exact_60": len(receipt.get("criteria") or []) == 60,
            "hard_gates_exact_15": len(receipt.get("hard_gates") or []) == 15,
            "two_review_arms": isinstance(reviews, list) and len(reviews) == 2,
            "semantic_chain_errors": len(errors),
        },
        "errors": errors,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=str(ROOT))
    parser.add_argument("--receipt", default=str(ROOT / "evidence/windforge/pdqs-receipt.json"))
    parser.add_argument("--out")
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    receipt_path = Path(args.receipt).resolve()
    result = validate_receipt(root, receipt_path)
    text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8", newline="\n")
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
