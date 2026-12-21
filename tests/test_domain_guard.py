from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import math
import os
import subprocess
from pathlib import Path

import pytest


REPO_ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "cnpgp_domain_guard_test_target",
    REPO_ROOT / "scripts" / "cnpgp_domain_guard.py",
)
guard = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(guard)

WEIGHTS = {
    "Q01": 8,
    "Q02": 10,
    "Q03": 16,
    "Q04": 12,
    "Q05": 8,
    "Q06": 14,
    "Q07": 7,
    "Q08": 7,
    "Q09": 6,
    "Q10": 7,
    "Q11": 2,
    "Q12": 3,
}
PDQS_IDS = [f"Q{d:02d}.{i}" for d in range(1, 13) for i in range(1, 6)]


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _receipt_fixture(tmp_path: Path) -> tuple[Path, dict]:
    root = tmp_path / "repo"
    (root / "artifacts").mkdir(parents=True)
    (root / "evidence").mkdir(parents=True)
    artifact = root / "artifacts" / "subject.bin"
    artifact.write_bytes(b"build-subject-r4\n")
    subject = _sha(artifact)

    gates = []
    for index in range(1, 16):
        rel = f"evidence/hg{index:02d}.txt"
        path = root / rel
        path.write_text(f"HG{index:02d} verified fixture\n", encoding="utf-8")
        gates.append(
            {
                "id": f"HG{index:02d}",
                "verdict": "PASS",
                "subject_digest": subject,
                "evidence_path": rel,
                "evidence_sha256": _sha(path),
            }
        )

    scores = {}
    for domain in WEIGHTS:
        rel = f"evidence/score-{domain}.txt"
        path = root / rel
        path.write_text(f"{domain} score evidence 90\n", encoding="utf-8")
        scores[domain] = {
            "score": 90,
            "subject_digest": subject,
            "evidence_path": rel,
            "evidence_sha256": _sha(path),
        }

    criteria = []
    for criterion_id in PDQS_IDS:
        domain = criterion_id.split(".", 1)[0]
        rel = f"evidence/score-{domain}.txt"
        criteria.append(
            {
                "id": criterion_id,
                "verdict": "PASS",
                "subject_digest": subject,
                "evidence_path": rel,
                "evidence_sha256": _sha(root / rel),
            }
        )

    receipt = {
        "schema_version": 1,
        "kind": "CNPGP_PDQS_RECEIPT",
        "claim_scope": "TEST_ENV_ONLY",
        "subject_digest": subject,
        "artifact_path": "artifacts/subject.bin",
        "build_digest": subject,
        "preregistered_case_set_digest": "a" * 64,
        "profile_ref": "profiles/pdqs-fixture.json",
        "reviewer_ref": "reviewer-a",
        "maker_ref": "maker-owner",
        "independent_from_maker": True,
        "review_refs": [
            {
                "reviewer_ref": "reviewer-a",
                "independent_from_maker": True,
                "scores": {key: 90 for key in WEIGHTS},
            },
            {
                "reviewer_ref": "reviewer-b",
                "independent_from_maker": True,
                "scores": {key: 90 for key in WEIGHTS},
            },
        ],
        "discrepancy_review_ref": None,
        "hard_gates": gates,
        "scores": scores,
        "criteria": criteria,
        "unresolved_major_gaps": [],
    }
    return root, receipt


def _mutate(receipt: dict) -> dict:
    return copy.deepcopy(receipt)


def test_valid_pdqs_receipt_returns_structural_only_not_formal(tmp_path: Path):
    root, receipt = _receipt_fixture(tmp_path)
    result = guard.validate(receipt, root)
    assert result["status"] == "STRUCTURAL_OK_NOT_FORMAL"
    assert result["weighted_score"] == 90
    assert result["formal_release"] is False
    assert result["limitations"]


@pytest.mark.parametrize(
    "mutator,error_token",
    [
        (lambda r: r["hard_gates"].pop(), "hard gate exact-set"),
        (
            lambda r: (r["hard_gates"].__setitem__(-1, copy.deepcopy(r["hard_gates"][0]))),
            "duplicate hard gate",
        ),
        (lambda r: r["hard_gates"][0].__setitem__("verdict", "FAIL"), "hard gate failed"),
    ],
)
def test_hard_gate_omission_duplication_and_failure_are_rejected(
    tmp_path: Path, mutator, error_token: str
):
    root, receipt = _receipt_fixture(tmp_path)
    mutated = _mutate(receipt)
    mutator(mutated)
    with pytest.raises(guard.DomainGuardError, match=error_token):
        guard.validate(mutated, root)


def test_score_exact_set_floor_bool_and_conservative_lower_are_enforced(tmp_path: Path):
    root, receipt = _receipt_fixture(tmp_path)

    low_critical = _mutate(receipt)
    low_critical["scores"]["Q04"]["score"] = 79
    for review in low_critical["review_refs"]:
        review["scores"]["Q04"] = 79
    with pytest.raises(guard.DomainGuardError, match="domain below floor: Q04"):
        guard.validate(low_critical, root)

    low_normal = _mutate(receipt)
    low_normal["scores"]["Q05"]["score"] = 74
    for review in low_normal["review_refs"]:
        review["scores"]["Q05"] = 74
    with pytest.raises(guard.DomainGuardError, match="domain below floor: Q05"):
        guard.validate(low_normal, root)

    low_mean = _mutate(receipt)
    for key in WEIGHTS:
        value = 80 if key in {"Q02", "Q03", "Q04", "Q06"} else 75
        low_mean["scores"][key]["score"] = value
        for review in low_mean["review_refs"]:
            review["scores"][key] = value
    with pytest.raises(guard.DomainGuardError, match="overall below floor"):
        guard.validate(low_mean, root)

    extra = _mutate(receipt)
    extra["scores"]["Q13"] = copy.deepcopy(extra["scores"]["Q01"])
    with pytest.raises(guard.DomainGuardError, match="score exact-set"):
        guard.validate(extra, root)

    boolean = _mutate(receipt)
    boolean["scores"]["Q01"]["score"] = True
    with pytest.raises(guard.DomainGuardError, match="invalid score"):
        guard.validate(boolean, root)

    mismatch = _mutate(receipt)
    mismatch["review_refs"][0]["scores"]["Q01"] = 85
    with pytest.raises(guard.DomainGuardError, match="conservative lower"):
        guard.validate(mismatch, root)


def test_reviewer_independence_disagreement_and_maker_collision_are_enforced(tmp_path: Path):
    root, receipt = _receipt_fixture(tmp_path)

    disagreement = _mutate(receipt)
    disagreement["review_refs"][0]["scores"]["Q01"] = 78
    disagreement["scores"]["Q01"]["score"] = 78
    with pytest.raises(guard.DomainGuardError, match="discrepancy >10"):
        guard.validate(disagreement, root)
    disagreement["discrepancy_review_ref"] = "evidence/discrepancy-review.json"
    guarded = guard.validate(disagreement, root)
    assert guarded["weighted_score"] == pytest.approx(89.04)

    maker_collision = _mutate(receipt)
    maker_collision["review_refs"][0]["reviewer_ref"] = "maker-owner"
    with pytest.raises(guard.DomainGuardError, match="maker cannot be reviewer"):
        guard.validate(maker_collision, root)

    same_reviewer = _mutate(receipt)
    same_reviewer["review_refs"][1]["reviewer_ref"] = "reviewer-a"
    with pytest.raises(guard.DomainGuardError, match="reviewers must be distinct"):
        guard.validate(same_reviewer, root)


def test_pdqs_60_exact_set_fail_and_na_rules_are_enforced(tmp_path: Path):
    root, receipt = _receipt_fixture(tmp_path)

    missing = _mutate(receipt)
    missing["criteria"].pop()
    with pytest.raises(guard.DomainGuardError, match="exact-set of 60"):
        guard.validate(missing, root)

    wrong_id = _mutate(receipt)
    wrong_id["criteria"][0]["id"] = "Q01.6"
    with pytest.raises(guard.DomainGuardError, match="PDQS 60 criteria exact-set"):
        guard.validate(wrong_id, root)

    failed = _mutate(receipt)
    failed["criteria"][0]["verdict"] = "FAIL"
    with pytest.raises(guard.DomainGuardError, match="PDQS criterion failed"):
        guard.validate(failed, root)

    critical_na = _mutate(receipt)
    critical_na["criteria"][15].update(
        verdict="N/A",
        preregistered_na=True,
        na_reason="not applicable fixture",
        na_authority_ref="owner-fixture",
    )
    with pytest.raises(guard.DomainGuardError, match="critical domain cannot be N/A"):
        guard.validate(critical_na, root)

    unauthorized_na = _mutate(receipt)
    unauthorized_na["criteria"][0].update(verdict="N/A", preregistered_na=True)
    with pytest.raises(guard.DomainGuardError, match="N/A reason missing"):
        guard.validate(unauthorized_na, root)

    allowed_na = _mutate(receipt)
    allowed_na["criteria"][0].update(
        verdict="N/A",
        preregistered_na=True,
        na_reason="pre-registered non-applicable subcriterion",
        na_authority_ref="independent-authority-fixture",
    )
    assert guard.validate(allowed_na, root)["status"] == "STRUCTURAL_OK_NOT_FORMAL"


def test_stale_subject_build_scope_case_digest_and_gaps_are_rejected(tmp_path: Path):
    root, receipt = _receipt_fixture(tmp_path)

    stale = _mutate(receipt)
    stale["scores"]["Q01"]["subject_digest"] = "f" * 64
    with pytest.raises(guard.DomainGuardError, match="stale score subject"):
        guard.validate(stale, root)

    build = _mutate(receipt)
    build["build_digest"] = "e" * 64
    with pytest.raises(guard.DomainGuardError, match="build digest must equal"):
        guard.validate(build, root)

    scope = _mutate(receipt)
    scope["claim_scope"] = "FORMAL"
    with pytest.raises(guard.DomainGuardError, match="wrong local scope"):
        guard.validate(scope, root)

    case_set = _mutate(receipt)
    case_set["preregistered_case_set_digest"] = "not-a-digest"
    with pytest.raises(guard.DomainGuardError, match="case set missing"):
        guard.validate(case_set, root)

    gaps = _mutate(receipt)
    gaps["unresolved_major_gaps"] = ["unclosed-major-gap"]
    with pytest.raises(guard.DomainGuardError, match="major gaps not closed"):
        guard.validate(gaps, root)

    missing_artifact = _mutate(receipt)
    missing_artifact["artifact_path"] = "artifacts/not-there.bin"
    with pytest.raises(guard.DomainGuardError, match="missing evidence file"):
        guard.validate(missing_artifact, root)


def test_evidence_tamper_missing_path_escape_duplicate_json_and_nan_are_rejected(tmp_path: Path):
    root, receipt = _receipt_fixture(tmp_path)

    tampered = _mutate(receipt)
    evidence_path = root / tampered["hard_gates"][0]["evidence_path"]
    evidence_path.write_text("tampered after hash\n", encoding="utf-8")
    with pytest.raises(guard.DomainGuardError, match="tampered file"):
        guard.validate(tampered, root)
    root, receipt = _receipt_fixture(tmp_path / "second")

    missing = _mutate(receipt)
    (root / missing["scores"]["Q01"]["evidence_path"]).unlink()
    with pytest.raises(guard.DomainGuardError, match="missing evidence file"):
        guard.validate(missing, root)
    root, receipt = _receipt_fixture(tmp_path / "third")

    outside = tmp_path / "outside.txt"
    outside.write_text("outside fixture\n", encoding="utf-8")
    escape = _mutate(receipt)
    escape["hard_gates"][0]["evidence_path"] = "../outside.txt"
    escape["hard_gates"][0]["evidence_sha256"] = _sha(outside)
    with pytest.raises(guard.DomainGuardError, match="unsafe relative path"):
        guard.validate(escape, root)

    duplicate_path = tmp_path / "duplicate.json"
    duplicate_path.write_text('{"a": 1, "a": 2}', encoding="utf-8")
    with pytest.raises(guard.DomainGuardError, match="duplicate JSON field"):
        guard.read_json(duplicate_path)

    nan_receipt = _mutate(receipt)
    nan_receipt["scores"]["Q01"]["score"] = math.nan
    with pytest.raises(guard.DomainGuardError, match="invalid score"):
        guard.validate(nan_receipt, root)


def test_symlink_or_reparse_evidence_is_rejected_when_supported(
    tmp_path: Path, monkeypatch
):
    root, receipt = _receipt_fixture(tmp_path)
    outside = tmp_path / "outside-link-target.txt"
    outside.write_text("outside symlink target\n", encoding="utf-8")
    link = root / "evidence" / "link.txt"
    try:
        os.symlink(outside, link)
        rel = "evidence/link.txt"
        target_digest = _sha(outside)
    except (OSError, NotImplementedError):
        # Windows without developer mode may refuse file symlinks; a directory
        # junction is still a reparse point and must be rejected.
        outside_dir = tmp_path / "outside-dir"
        outside_dir.mkdir()
        (outside_dir / "payload.txt").write_text("junction target\n", encoding="utf-8")
        link_dir = root / "evidence" / "linkdir"
        proc = subprocess.run(
            ["cmd", "/c", "mklink", "/J", str(link_dir), str(outside_dir)],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode == 0:
            rel = "evidence/linkdir/payload.txt"
            target_digest = _sha(outside_dir / "payload.txt")
        else:
            # No OS symlink privilege: still exercise the guard's reparse/symlink
            # rejection branch with a real file whose Path.is_symlink is simulated.
            normal = root / "evidence" / "simulated-link.txt"
            normal.write_text("simulated symlink component\n", encoding="utf-8")
            real_is_symlink = Path.is_symlink

            def fake_is_symlink(path_self: Path) -> bool:
                if path_self.name == "simulated-link.txt":
                    return True
                return real_is_symlink(path_self)

            monkeypatch.setattr(Path, "is_symlink", fake_is_symlink)
            rel = "evidence/simulated-link.txt"
            target_digest = _sha(normal)
    linked = _mutate(receipt)
    linked["hard_gates"][0]["evidence_path"] = rel
    linked["hard_gates"][0]["evidence_sha256"] = target_digest
    with pytest.raises(guard.DomainGuardError, match="symlink not permitted|reparse point not permitted"):
        guard.validate(linked, root)
