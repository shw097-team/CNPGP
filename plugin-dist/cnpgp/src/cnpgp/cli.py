"""Command-line entry for the CNPGP engineering candidate."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from . import AMBP_REVISION, AMBP_STATUS, RELEASE_STATUS, __version__
from .assets import build_assets, verify_assets
from .canon import CnpgpError, atomic_write_json, load_json
from .checkpoint import restore_checkpoint, seal_checkpoint, verify_checkpoint
from .evidence import build_manifest, validate_exact_set, verify_manifest
from .evolution import (
    SimulatedCrash,
    activate_candidate,
    admit_candidate,
    create_candidate,
    evaluate_holdout,
    evaluate_rca,
    initialize_pointer,
    load_pointer,
    reconcile_switch,
    resume_from_checkpoint,
    rollback_switch,
    stage_bundle,
    verify_admission,
    verify_bundle,
)
from .experience import advance_experience, query_experience, register_experience
from .full_landing import (
    classify_rca,
    unattended_step,
    validate_per_wp_grant,
    validate_qa_semantic_chain,
    validate_sbb_coverage,
)
from .identity import core_manifest
from .preflight import formal_preflight, local_candidate_preflight
from .triage import failure_signature, record_blocker, triage_route


def _emit(obj: Any) -> None:
    print(json.dumps(obj, ensure_ascii=False, indent=2))


def _parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="cnpgp", description="CNPGP engineering candidate CLI")
    sub = p.add_subparsers(dest="group", required=True)
    sub.add_parser("version")
    sub.add_parser("core-manifest")

    pf = sub.add_parser("preflight")
    pf.add_argument("--repo-root", default=".")
    pf.add_argument("--profile", required=True)
    pf.add_argument("--lock", required=True)
    pf.add_argument("--local-candidate", action="store_true")

    assets = sub.add_parser("assets").add_subparsers(dest="action", required=True)
    ab = assets.add_parser("build")
    ab.add_argument("--recipe", required=True)
    ab.add_argument("--out", required=True)
    ab.add_argument("--repair", action="store_true")
    av = assets.add_parser("verify")
    av.add_argument("--manifest", required=True)
    av.add_argument("--out", required=True)
    av.add_argument("--recipe")

    tri = sub.add_parser("triage").add_subparsers(dest="action", required=True)
    tc = tri.add_parser("classify")
    tc.add_argument("--class", dest="classification", required=True)
    tc.add_argument("--causal-status")
    tc.add_argument("--authorized", action="store_true")
    ts = tri.add_parser("signature")
    ts.add_argument("--oracle-id", required=True)
    ts.add_argument("--subsystem", required=True)
    ts.add_argument("--invariant", required=True)
    ts.add_argument("--minimized-input-digest", required=True)
    ts.add_argument("--failure-class", required=True)
    tr = tri.add_parser("record")
    tr.add_argument("--input", required=True)
    tr.add_argument("--store", required=True)

    ck = sub.add_parser("checkpoint").add_subparsers(dest="action", required=True)
    cs = ck.add_parser("seal")
    cs.add_argument("--input", required=True)
    cs.add_argument("--root", required=True)
    cv = ck.add_parser("verify")
    cv.add_argument("--checkpoint", required=True)
    cv.add_argument("--require-resumable", action="store_true")
    cr = ck.add_parser("restore")
    cr.add_argument("--checkpoint", required=True)
    cr.add_argument("--save-destination")

    ev = sub.add_parser("evolve").add_subparsers(dest="action", required=True)
    rr = ev.add_parser("rca")
    rr.add_argument("--input", required=True)
    ho = ev.add_parser("holdout")
    ho.add_argument("--input", required=True)
    cc = ev.add_parser("candidate")
    cc.add_argument("--input", required=True)
    cc.add_argument("--root", required=True)
    ac = ev.add_parser("admit")
    ac.add_argument("--input", required=True)
    ac.add_argument("--root", required=True)
    avp = ev.add_parser("verify-admission")
    avp.add_argument("--admission", required=True)
    avp.add_argument("--goal-key", required=True)
    avp.add_argument("--path", required=True)
    avp.add_argument("--capability", required=True)
    avp.add_argument("--candidate-digest", required=True)
    avp.add_argument("--oracle-digest", required=True)
    avp.add_argument("--now")

    sw = sub.add_parser("switch").add_subparsers(dest="action", required=True)
    bs = sw.add_parser("stage")
    bs.add_argument("--root", required=True)
    bs.add_argument("--bundle-id", required=True)
    bs.add_argument("--from-dir", required=True)
    bv = sw.add_parser("verify-bundle")
    bv.add_argument("--root", required=True)
    bv.add_argument("--bundle-digest", required=True)
    pi = sw.add_parser("pointer-init")
    pi.add_argument("--root", required=True)
    pi.add_argument("--bundle-digest", required=True)
    pi.add_argument("--plan-revision", type=int, default=1)
    ps = sw.add_parser("pointer-show")
    ps.add_argument("--root", required=True)
    sa = sw.add_parser("activate")
    sa.add_argument("--root", required=True)
    sa.add_argument("--admission", required=True)
    sa.add_argument("--checkpoint", required=True)
    sa.add_argument("--new-bundle", required=True)
    sa.add_argument("--canary", choices=("pass", "fail"), default="pass")
    sa.add_argument("--crash-at", choices=("after_prepared", "after_pointer"))
    sr = sw.add_parser("reconcile")
    sr.add_argument("--root", required=True)
    rs = sw.add_parser("resume")
    rs.add_argument("--root", required=True)
    rs.add_argument("--checkpoint", required=True)
    rs.add_argument("--fresh-grant-ref", required=True)
    rs.add_argument("--session-id", required=True)
    rs.add_argument("--engine-schema-version", required=True)
    rs.add_argument("--canary", choices=("pass", "fail"), default="pass")
    rs.add_argument("--rounds-used", type=int, required=True)
    rs.add_argument("--strategies-used", required=True)
    rb = sw.add_parser("rollback")
    rb.add_argument("--root", required=True)
    rb.add_argument("--reason", default="MANUAL_ROLLBACK")

    ex = sub.add_parser("experience").add_subparsers(dest="action", required=True)
    er = ex.add_parser("register")
    er.add_argument("--input", required=True)
    er.add_argument("--root", required=True)
    ea = ex.add_parser("advance")
    ea.add_argument("--experience", required=True)
    ea.add_argument("--to", dest="to_status", required=True)
    ea.add_argument("--actor", required=True)
    ea.add_argument("--evidence", required=True)
    eq = ex.add_parser("query")
    eq.add_argument("--root", required=True)
    eq.add_argument("--game", required=True)
    eq.add_argument("--capability", required=True)
    eq.add_argument("--experience-version", required=True)

    ef = sub.add_parser("evidence").add_subparsers(dest="action", required=True)
    eex = ef.add_parser("exact-set")
    eex.add_argument("--input", required=True)
    eex.add_argument("--root")
    emb = ef.add_parser("manifest-build")
    emb.add_argument("--root", required=True)
    emb.add_argument("--out", required=True)
    emb.add_argument("--exclude", action="append", default=[])
    emv = ef.add_parser("manifest-verify")
    emv.add_argument("--manifest", required=True)
    emv.add_argument("--root", required=True)

    fl = sub.add_parser("full-landing").add_subparsers(dest="action", required=True)
    fs = fl.add_parser("sbb-validate")
    fs.add_argument("--decisions", required=True)
    fs.add_argument("--required")
    fs.add_argument("--registry")
    fs.add_argument("--root")
    fs.add_argument("--now")
    fg = fl.add_parser("grant-validate")
    fg.add_argument("--record", required=True)
    fg.add_argument("--now")
    fu = fl.add_parser("unattended-step")
    fu.add_argument("--policy", required=True)
    fu.add_argument("--state", required=True)
    fu.add_argument("--signature", required=True)
    fu.add_argument("--new-digest", action="store_true")
    fu.add_argument("--unknown-effect", action="store_true")
    fu.add_argument("--attempted-publish", action="store_true")
    fu.add_argument("--now")
    fq = fl.add_parser("qa-validate")
    fq.add_argument("--prereg", required=True)
    fq.add_argument("--execution", required=True)
    fq.add_argument("--reviews", required=True)
    fq.add_argument("--receipt", required=True)
    fq.add_argument("--root")
    fr = fl.add_parser("rca-classify")
    fr.add_argument("--input", required=True)
    fr.add_argument("--root")
    return p


def _dir_manifest(source: Path) -> dict[str, bytes]:
    if not source.is_dir():
        raise CnpgpError("BUNDLE_SOURCE_INVALID", "from-dir must be a directory")
    files: dict[str, bytes] = {}
    for path in sorted(source.rglob("*")):
        if path.is_dir():
            continue
        if path.is_symlink():
            raise CnpgpError("SYMLINK_REJECTED", str(path))
        rel = path.relative_to(source).as_posix()
        if rel == "bundle.json":
            continue
        files[rel] = path.read_bytes()
    return files


def run(args: argparse.Namespace) -> Any:
    if args.group == "version":
        return {
            "ok": True,
            "name": "cnpgp",
            "version": __version__,
            "status": f"{RELEASE_STATUS}_TEST_ENV_ONLY",
            "releaseStatus": RELEASE_STATUS,
            "ambpRevision": AMBP_REVISION,
            "ambpStatus": AMBP_STATUS,
            "evidenceScope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
            "publicReleaseAuthorized": True,
            "formalQualification": False,
            "hostAuthenticityVerified": False,
        }
    if args.group == "core-manifest":
        return core_manifest()
    if args.group == "preflight":
        if args.local_candidate:
            return local_candidate_preflight(args.repo_root, args.profile, args.lock)
        return formal_preflight(args.repo_root, args.profile, args.lock)
    if args.group == "assets":
        if args.action == "build":
            res = build_assets(args.recipe, args.out, repair=args.repair)
            return {
                "ok": True,
                "reused": res["reused"],
                "repaired": res.get("repaired", False),
                "out": res["out"],
                "recipe_digest": res["manifest"]["recipe_digest"],
                "manifest_digest": res["manifest"]["manifest_digest"],
                "asset_count": len(res["manifest"]["assets"]),
            }
        return verify_assets(args.manifest, args.out, recipe_path=args.recipe)
    if args.group == "triage":
        if args.action == "classify":
            return triage_route(args.classification, causal_status=args.causal_status, authorized=args.authorized)
        if args.action == "signature":
            return {
                "ok": True,
                "failure_signature": failure_signature(
                    args.oracle_id,
                    args.subsystem,
                    args.invariant,
                    args.minimized_input_digest,
                    args.failure_class,
                ),
            }
        res = record_blocker(load_json(args.input), args.store)
        return {k: v for k, v in res.items() if k != "record"} | {"record_ref": res["path"]}
    if args.group == "checkpoint":
        if args.action == "seal":
            return seal_checkpoint(load_json(args.input), args.root)
        if args.action == "verify":
            return verify_checkpoint(args.checkpoint, require_resumable=args.require_resumable)
        return restore_checkpoint(args.checkpoint, save_destination=args.save_destination)
    if args.group == "evolve":
        if args.action == "rca":
            return evaluate_rca(load_json(args.input))
        if args.action == "holdout":
            return evaluate_holdout(load_json(args.input))
        if args.action == "candidate":
            return create_candidate(load_json(args.input), args.root)
        if args.action == "admit":
            return admit_candidate(load_json(args.input), args.root)
        return verify_admission(
            args.admission,
            goal_key=args.goal_key,
            path=args.path,
            capability=args.capability,
            candidate_digest=args.candidate_digest,
            oracle_digest=args.oracle_digest,
            now=args.now,
        )
    if args.group == "switch":
        if args.action == "stage":
            return stage_bundle(args.root, args.bundle_id, _dir_manifest(Path(args.from_dir)))
        if args.action == "verify-bundle":
            return verify_bundle(args.root, args.bundle_digest)
        if args.action == "pointer-init":
            return initialize_pointer(args.root, args.bundle_digest, plan_revision=args.plan_revision)
        if args.action == "pointer-show":
            return load_pointer(args.root)
        if args.action == "activate":
            return activate_candidate(
                args.root,
                admission_path=args.admission,
                checkpoint_path=args.checkpoint,
                new_bundle_digest=args.new_bundle,
                canary_result=args.canary,
                crash_at=args.crash_at,
            )
        if args.action == "reconcile":
            return reconcile_switch(args.root)
        if args.action == "resume":
            strategies = json.loads(args.strategies_used)
            return resume_from_checkpoint(
                args.root,
                checkpoint_path=args.checkpoint,
                fresh_grant_ref=args.fresh_grant_ref,
                session_id=args.session_id,
                engine_schema_version=args.engine_schema_version,
                canary_result=args.canary,
                rounds_used=args.rounds_used,
                strategies_used=strategies,
            )
        return rollback_switch(args.root, reason=args.reason)
    if args.group == "experience":
        if args.action == "register":
            return register_experience(load_json(args.input), args.root)
        if args.action == "advance":
            return advance_experience(args.experience, to_status=args.to_status, actor_ref=args.actor, evidence_ref=args.evidence)
        return query_experience(
            args.root, game=args.game, capability=args.capability, version=args.experience_version
        )
    if args.group == "evidence":
        if args.action == "exact-set":
            return validate_exact_set(load_json(args.input), root=args.root)
        if args.action == "manifest-build":
            m = build_manifest(args.root, args.out, exclude=args.exclude)
            return {"ok": True, "manifest_digest": m["manifest_digest"], "file_count": len(m["files"]), "out": str(Path(args.out).resolve())}
        return verify_manifest(args.manifest, args.root)
    if args.group == "full-landing":
        if args.action == "sbb-validate":
            decisions = load_json(args.decisions)
            required = load_json(args.required) if args.required else sorted({
                d.get("work_package_id") for d in decisions if isinstance(d, dict)
            })
            registry = load_json(args.registry) if args.registry else None
            return validate_sbb_coverage(
                decisions, required, root=args.root, registry=registry, now=args.now
            )
        if args.action == "grant-validate":
            errors = validate_per_wp_grant(load_json(args.record), now=args.now)
            return {
                "ok": not errors,
                "status": "PER_WP_GRANT_VERIFIED_LOCAL" if not errors else "FAIL_CLOSED",
                "errors": errors,
                "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
            }
        if args.action == "unattended-step":
            return unattended_step(
                load_json(args.policy),
                load_json(args.state),
                signature=args.signature,
                new_digest=args.new_digest,
                unknown_effect=args.unknown_effect,
                attempted_publish=args.attempted_publish,
                now=args.now,
            )
        if args.action == "qa-validate":
            errors = validate_qa_semantic_chain(
                prereg=load_json(args.prereg),
                execution=load_json(args.execution),
                reviews=load_json(args.reviews),
                receipt=load_json(args.receipt),
                root=args.root,
            )
            return {
                "ok": not errors,
                "status": "QA_SEMANTIC_CHAIN_VERIFIED_LOCAL" if not errors else "FAIL_CLOSED",
                "errors": errors,
                "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
            }
        if args.action == "rca-classify":
            data = load_json(args.input)
            return classify_rca(
                changed_paths=data.get("changed_paths") or [],
                requested_class=data.get("requested_class") or data.get("classification") or "UNVERIFIED",
                natural_first_observation=data.get("natural_first_observation") or "UNVERIFIED",
                natural_raw_ref=data.get("natural_raw_ref"),
                control=data.get("control"),
                root=args.root,
            )
    raise CnpgpError("COMMAND_UNKNOWN", args.group)


def main(argv: list[str] | None = None) -> int:
    parser = _parser()
    args = parser.parse_args(argv)
    try:
        result = run(args)
        _emit(result)
        if isinstance(result, dict) and result.get("ok") is False:
            return 2
        return 0
    except SimulatedCrash as exc:
        _emit({"ok": False, "error": {"code": "SIMULATED_CRASH", "message": exc.boundary}})
        return 70
    except CnpgpError as exc:
        _emit(exc.as_dict())
        return exc.exit_code
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        _emit({"ok": False, "error": {"code": "UNEXPECTED_INPUT_ERROR", "message": str(exc)}})
        return 2

