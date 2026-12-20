from __future__ import annotations

import json
from pathlib import Path

import pytest

from cnpgp.canon import CnpgpError, sha256_file
from cnpgp.evidence import build_manifest, validate_exact_set, verify_manifest
from cnpgp.evolution import SimulatedCrash
from cnpgp.experience import advance_experience, query_experience, register_experience


def exp_payload():
    return {
        "failure_signature": "a" * 64,
        "title": "Asset cache digest drift",
        "summary": "Validate canonical recipe digest before cache reuse.",
        "version": "0.1.0",
        "scope_games": ["spectrum-harbor"],
        "capabilities": ["assets.build"],
        "producer_ref": "engine-maker",
        "minimum_fix_ref": "changes/fix.patch",
        "reproduce_ref": "cases/repro.log",
        "causal_ref": "cases/rca.json",
        "regression_refs": ["cases/reg.log"],
        "negative_refs": ["cases/neg.log"],
        "contraindications": ["not for external CN-0 assets"],
    }


def test_experience_only_authorized_scoped_versions_are_returned(tmp_path: Path):
    rec = register_experience(exp_payload(), tmp_path)
    path = tmp_path / "experience" / f"{rec['experience_id']}.json"
    q0 = query_experience(tmp_path, game="spectrum-harbor", capability="assets.build", version="0.1.0")
    assert q0["hits"] == []
    for status in ("REPRODUCED", "VERIFIED", "DOCUMENTED", "SKILLIZED", "COMPILED", "ADAPTER"):
        rec = advance_experience(path, to_status=status, actor_ref="engine-maker", evidence_ref="evidence/step.log")
    with pytest.raises(CnpgpError) as exc:
        advance_experience(path, to_status="AUTHORIZED", actor_ref="engine-maker", evidence_ref="evidence/approve.log")
    assert exc.value.code == "EXPERIENCE_SELF_APPROVAL_REJECTED"
    rec = advance_experience(path, to_status="AUTHORIZED", actor_ref="independent-approver", evidence_ref="evidence/approve.log")
    assert rec["status"] == "AUTHORIZED"
    hits = query_experience(tmp_path, game="spectrum-harbor", capability="assets.build", version="0.1.0")
    assert len(hits["hits"]) == 1
    assert hits["hits"][0]["minimum_fix_ref"] == "changes/fix.patch"
    assert query_experience(tmp_path, game="other-game", capability="assets.build", version="0.1.0")["hits"] == []
    assert query_experience(tmp_path, game="spectrum-harbor", capability="x", version="0.1.0")["hits"] == []
    assert query_experience(tmp_path, game="spectrum-harbor", capability="assets.build", version="9.9.9")["hits"] == []
    advance_experience(path, to_status="REVOKED", actor_ref="independent-approver", evidence_ref="evidence/revoke.log")
    assert query_experience(tmp_path, game="spectrum-harbor", capability="assets.build", version="0.1.0")["hits"] == []


def test_experience_cannot_skip_lifecycle_state(tmp_path: Path):
    rec = register_experience(exp_payload(), tmp_path)
    path = tmp_path / "experience" / f"{rec['experience_id']}.json"
    with pytest.raises(CnpgpError) as exc:
        advance_experience(path, to_status="VERIFIED", actor_ref="independent-approver", evidence_ref="evidence/x.log")
    assert exc.value.code == "EXPERIENCE_TRANSITION_INVALID"


def _exact_payload(root: Path):
    identity = {"build_digest": "1" * 64, "oracle_digest": "2" * 64, "plan_revision": 3}
    results = []
    for tid in ("T01", "T02", "T03"):
        p = root / "cases" / f"{tid}.log"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(f"raw {tid} exit=0\n", encoding="utf-8")
        results.append(
            {"id": tid, "status": "PASS", "skipped": 0, "raw_ref": f"cases/{tid}.log", "raw_sha256": sha256_file(p), "identity": dict(identity)}
        )
    return {"required": ["T01", "T02", "T03"], "results": results, "expected_identity": identity}


def test_exact_set_requires_exact_pass_and_matching_raw(tmp_path: Path):
    good = _exact_payload(tmp_path)
    res = validate_exact_set(good, root=tmp_path)
    assert res["ok"] is True
    assert res["status"] == "STRUCTURAL_OK_NOT_FORMAL"
    for mutate, code in [
        (lambda p: p["results"].pop(), "EXACT_SET_MISSING_CASE"),
        (lambda p: p["results"].append({**p["results"][0]}), "EXACT_SET_DUPLICATE_RESULT"),
        (lambda p: p["results"][0].update(status="SKIP"), "EXACT_SET_NOT_PASS"),
        (lambda p: p["results"][0]["identity"].update(build_digest="f" * 64), "EXACT_SET_STALE_OR_FOREIGN"),
        (lambda p: p["results"][0].update(raw_sha256="0" * 64), "RAW_HASH_MISMATCH"),
        (lambda p: p["results"].append({**p["results"][0], "id": "T99", "raw_ref": "cases/T01.log"}), "EXACT_SET_EXTRA_CASE"),
    ]:
        payload = json.loads(json.dumps(good))
        mutate(payload)
        with pytest.raises(CnpgpError) as exc:
            validate_exact_set(payload, root=tmp_path)
        assert exc.value.code == code
    formal = dict(good, requireFormal=True)
    with pytest.raises(CnpgpError) as exc:
        validate_exact_set(formal, root=tmp_path)
    assert exc.value.code == "FORMAL_ATTESTATION_REQUIRED"


def test_manifest_verify_rejects_tamper_missing_and_unlisted(tmp_path: Path):
    root = tmp_path / "bundle"
    (root / "cases").mkdir(parents=True)
    (root / "cases" / "a.log").write_text("A\n", encoding="utf-8")
    (root / "report.md").write_text("# report\n", encoding="utf-8")
    manifest_path = root / "manifest.json"
    m = build_manifest(root, manifest_path)
    assert len(m["files"]) == 2
    ok = verify_manifest(manifest_path, root)
    assert ok["ok"] is True
    assert ok["file_count"] == 2
    (root / "cases" / "a.log").write_text("tampered\n", encoding="utf-8")
    with pytest.raises(CnpgpError) as exc:
        verify_manifest(manifest_path, root)
    assert exc.value.code == "MANIFEST_HASH_MISMATCH"
    (root / "cases" / "a.log").write_text("A\n", encoding="utf-8")
    (root / "extra.log").write_text("extra\n", encoding="utf-8")
    with pytest.raises(CnpgpError) as exc:
        verify_manifest(manifest_path, root)
    assert exc.value.code == "MANIFEST_UNLISTED"
    (root / "extra.log").unlink()
    (root / "report.md").unlink()
    with pytest.raises(CnpgpError) as exc:
        verify_manifest(manifest_path, root)
    assert exc.value.code == "MANIFEST_MISSING"

