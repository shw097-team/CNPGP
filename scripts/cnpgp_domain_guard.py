#!/usr/bin/env python3
"""CNPGP PDQS/AD-VQA auxiliary structural guard.

This is a domain-specific, standard-library guard for a local TEST_ENV_ONLY
receipt.  It does not replace AES/PA-ASES authority, protected verification,
host attestation, independent review, or a human quality judgment.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path
from typing import Any


HEX = re.compile(r"[0-9a-f]{64}")
WEIGHTS = dict(
    zip(
        [f"Q{i:02d}" for i in range(1, 13)],
        [8, 10, 16, 12, 8, 14, 7, 7, 6, 7, 2, 3],
    )
)
CRITICAL = {"Q02", "Q03", "Q04", "Q06"}
HG = {f"HG{i:02d}" for i in range(1, 16)}
PDQS_IDS = [f"Q{domain:02d}.{index}" for domain in range(1, 13) for index in range(1, 6)]
CRITICAL_DOMAINS = {"Q02", "Q03", "Q04", "Q06"}


class DomainGuardError(ValueError):
    """Fail-closed structural validation error."""


def need(ok: bool, reason: str) -> None:
    if not ok:
        raise DomainGuardError(reason)


def is_digest(value: Any) -> bool:
    return (
        isinstance(value, str)
        and bool(HEX.fullmatch(value))
        and value != "0" * 64
    )


def read_json(path: str | Path) -> Any:
    def unique_pairs(items: list[tuple[str, Any]]) -> dict[str, Any]:
        out: dict[str, Any] = {}
        for key, value in items:
            need(key not in out, "duplicate JSON field")
            out[key] = value
        return out

    return json.loads(
        Path(path).read_text(encoding="utf-8"),
        object_pairs_hook=unique_pairs,
    )


def file_digest(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def checked_file(root: str | Path, relative: Any, expected: Any) -> Path:
    need(
        isinstance(relative, str)
        and bool(relative)
        and not any(ch in relative for ch in ("\\", ":", "\x00"))
        and not relative.startswith("/")
        and all(part not in ("", ".", "..") for part in relative.split("/")),
        "unsafe relative path",
    )
    need(is_digest(expected), "bad digest")
    try:
        root_path = Path(root).resolve(strict=True)
    except OSError as exc:
        raise DomainGuardError("root missing/unreadable") from exc
    current = root_path
    for component in relative.split("/"):
        current = current / component
        try:
            stat = current.lstat()
        except OSError as exc:
            raise DomainGuardError("missing evidence file") from exc
        need(not current.is_symlink(), "symlink not permitted")
        need(
            not (getattr(stat, "st_file_attributes", 0) & 0x400),
            "reparse point not permitted",
        )
    try:
        resolved = current.resolve(strict=True)
    except OSError as exc:
        raise DomainGuardError("missing/escaped file") from exc
    need(resolved != root_path and resolved.is_relative_to(root_path), "path escaped root")
    need(resolved.is_file(), "missing/escaped file")
    need(file_digest(resolved) == expected, "tampered file")
    return resolved


def validate(receipt: Any, root: str | Path) -> dict[str, Any]:
    """Validate one PDQS receipt and return STRUCTURAL_OK_NOT_FORMAL.

    All supplied digests are evidence references, not self-authenticating
    identities.  Independence and content quality require a fresh verifier.
    """

    need(isinstance(receipt, dict), "receipt must be an object")
    need(receipt.get("schema_version") == 1, "unsupported schema_version")
    need(receipt.get("kind") == "CNPGP_PDQS_RECEIPT", "wrong receipt kind")
    need(receipt.get("claim_scope") == "TEST_ENV_ONLY", "wrong local scope")

    subject = receipt.get("subject_digest")
    need(is_digest(subject), "missing subject")
    checked_file(root, receipt.get("artifact_path"), subject)
    need(
        receipt.get("build_digest") == subject,
        "build digest must equal subject digest for same-build evidence",
    )
    need(
        is_digest(receipt.get("preregistered_case_set_digest")),
        "case set missing",
    )
    need(isinstance(receipt.get("profile_ref"), str) and receipt["profile_ref"].strip(), "profile ref missing")
    need(isinstance(receipt.get("reviewer_ref"), str) and receipt["reviewer_ref"].strip(), "reviewer ref missing")
    need(isinstance(receipt.get("maker_ref"), str) and receipt["maker_ref"].strip(), "maker ref missing")
    need(receipt.get("independent_from_maker") is True, "reviewer is not declared independent")

    # Two fresh review arms are required; the official score must be the
    # conservative lower score per domain.  A large disagreement (>10) is
    # rejected unless an evidence-discrepancy resolution reference exists.
    review_refs = receipt.get("review_refs")
    need(isinstance(review_refs, list) and len(review_refs) == 2, "two review_refs required")
    reviewer_names: list[str] = []
    review_scores: list[dict[str, float]] = []
    for review in review_refs:
        need(isinstance(review, dict), "bad review_refs entry")
        need(
            set(review) == {"reviewer_ref", "independent_from_maker", "scores"},
            "review_refs fields mismatch",
        )
        name = review.get("reviewer_ref")
        need(isinstance(name, str) and name.strip(), "reviewer_ref name missing")
        reviewer_names.append(name)
        need(review.get("independent_from_maker") is True, "review not independent")
        arm = review.get("scores")
        need(isinstance(arm, dict) and set(arm) == set(WEIGHTS), "review score exact-set")
        checked: dict[str, float] = {}
        for key, value in arm.items():
            need(
                type(value) in (int, float) and math.isfinite(value) and 0 <= value <= 100,
                f"invalid review score: {key}",
            )
            checked[key] = float(value)
        review_scores.append(checked)
    need(len(set(reviewer_names)) == 2, "reviewers must be distinct")
    need(receipt["maker_ref"] not in reviewer_names, "maker cannot be reviewer")
    for key in WEIGHTS:
        if abs(review_scores[0][key] - review_scores[1][key]) > 10:
            need(
                isinstance(receipt.get("discrepancy_review_ref"), str)
                and bool(receipt["discrepancy_review_ref"].strip()),
                f"reviewer discrepancy >10 requires evidence review: {key}",
            )

    gates = receipt.get("hard_gates")
    need(isinstance(gates, list), "bad gate list")
    gate_ids: list[str] = []
    for gate in gates:
        need(isinstance(gate, dict), "bad gate entry")
        need(set(gate) == {"id", "verdict", "subject_digest", "evidence_path", "evidence_sha256"}, "gate fields mismatch")
        gate_id = gate["id"]
        need(isinstance(gate_id, str), "bad gate id")
        gate_ids.append(gate_id)
        need(gate["verdict"] == "PASS", "hard gate failed")
        need(gate["subject_digest"] == subject, "stale hard gate subject")
        checked_file(root, gate["evidence_path"], gate["evidence_sha256"])
    need(len(gate_ids) == len(set(gate_ids)), "duplicate hard gate")
    need(set(gate_ids) == HG, "hard gate exact-set")

    scores = receipt.get("scores")
    need(isinstance(scores, dict), "scores must be an object")
    need(set(scores) == set(WEIGHTS), "score exact-set")
    for key, value in scores.items():
        need(isinstance(value, dict), f"bad score object: {key}")
        need(
            set(value)
            == {"score", "subject_digest", "evidence_path", "evidence_sha256"},
            f"score fields mismatch: {key}",
        )
        score = value["score"]
        need(
            type(score) in (int, float) and math.isfinite(score) and 0 <= score <= 100,
            f"invalid score: {key}",
        )
        floor = 80 if key in CRITICAL else 75
        need(score >= floor, f"domain below floor: {key}")
        need(
            float(score) == min(review_scores[0][key], review_scores[1][key]),
            f"score must be conservative lower of two reviews: {key}",
        )
        need(value["subject_digest"] == subject, f"stale score subject: {key}")
        checked_file(root, value["evidence_path"], value["evidence_sha256"])

    criteria = receipt.get("criteria")
    need(isinstance(criteria, list) and len(criteria) == 60, "PDQS criteria exact-set of 60 required")
    criterion_ids: list[str] = []
    for item in criteria:
        need(isinstance(item, dict), "bad PDQS criterion entry")
        allowed = {
            "id",
            "verdict",
            "subject_digest",
            "evidence_path",
            "evidence_sha256",
            "na_reason",
            "na_authority_ref",
            "preregistered_na",
        }
        need(set(item) <= allowed, "PDQS criterion extra field")
        need(
            {"id", "verdict", "subject_digest", "evidence_path", "evidence_sha256"} <= set(item),
            "PDQS criterion missing field",
        )
        criterion_id = item["id"]
        need(isinstance(criterion_id, str), "bad criterion id")
        criterion_ids.append(criterion_id)
        need(item["subject_digest"] == subject, f"stale criterion subject: {criterion_id}")
        need(item["verdict"] in {"PASS", "FAIL", "N/A"}, f"bad criterion verdict: {criterion_id}")
        need(item["verdict"] != "FAIL", f"PDQS criterion failed: {criterion_id}")
        if item["verdict"] == "N/A":
            domain_id = criterion_id.split(".", 1)[0]
            need(domain_id not in CRITICAL_DOMAINS, f"critical domain cannot be N/A: {criterion_id}")
            need(item.get("preregistered_na") is True, f"N/A not preregistered: {criterion_id}")
            need(
                isinstance(item.get("na_reason"), str) and item["na_reason"].strip(),
                f"N/A reason missing: {criterion_id}",
            )
            need(
                isinstance(item.get("na_authority_ref"), str) and item["na_authority_ref"].strip(),
                f"N/A authority missing: {criterion_id}",
            )
        checked_file(root, item["evidence_path"], item["evidence_sha256"])
    need(len(criterion_ids) == len(set(criterion_ids)), "duplicate PDQS criterion")
    need(criterion_ids == PDQS_IDS, "PDQS 60 criteria exact-set/order")

    weighted = sum(scores[key]["score"] * weight for key, weight in WEIGHTS.items()) / 100
    need(weighted >= 85, "overall below floor")
    need(receipt.get("unresolved_major_gaps") == [], "major gaps not closed")

    # Structural success never proves reviewer/source identity, content truth,
    # human preference, host attestation, J5, or formal release authority.
    return {
        "status": "STRUCTURAL_OK_NOT_FORMAL",
        "weighted_score": round(weighted, 6),
        "subject_digest": subject,
        "formal_release": False,
        "limitations": [
            "Caller-supplied digests are references, not self-authenticating identities.",
            "Run in an isolated read-only verifier snapshot with host path-TOCTOU controls for higher assurance.",
            "Does not prove evidence content, reviewer independence, player preference, J5, or formal qualification.",
        ],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--receipt", required=True)
    parser.add_argument("--root", default=".")
    parser.add_argument("--out")
    args = parser.parse_args(argv)
    try:
        result = validate(read_json(args.receipt), Path(args.root))
        print(json.dumps(result, ensure_ascii=False))
        if args.out:
            Path(args.out).write_text(
                json.dumps(result, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
                newline="\n",
            )
        return 0
    except (DomainGuardError, ValueError, KeyError, TypeError, OSError, IndexError) as exc:
        failure = {"status": "FAIL_CLOSED", "error": str(exc)}
        print(json.dumps(failure, ensure_ascii=False))
        return 1


if __name__ == "__main__":
    sys.exit(main())
