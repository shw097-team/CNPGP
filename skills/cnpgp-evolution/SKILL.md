---
name: cnpgp-evolution
description: Use when a game production blocker may require governed CNPGP engine improvement: classify B0–B6, freeze checkpoint, reproduce and RCA, isolate candidate, verify exact regressions/holdout, admit scope, atomically switch whole bundle, resume same goal, or rollback.
---

# CNPGP Evolution (LOOP B)

## Preconditions

- Real failing raw evidence, active Goal/Plan/checkpoint refs, authorized investigation scope, frozen Oracle.

## Authorized capabilities

- Record/dedup blocker with stable failure signature.
- Seal and restore checkpoint only after quiescing and reconciling UNKNOWN effects.
- Evaluate hypotheses one-variable-at-a-time; return `UNVERIFIED` when causality is not exclusive.
- Build immutable candidate in isolation, then subject it to exact tests, regression, compatibility, holdout, independent verifier, scoped admission with expiry, journaled pointer switch, canary, fresh-grant resume.

## Inputs

- Blocker record, checkpoint state, RCA control/interventions, candidate manifest, exact testset, Oracle digest, scope/expiry/approver.

## Outputs

- Blocker/checkpoint/RCA/candidate/admission/activation/resume/rollback receipts; verified experience candidate.

## Scope

- Only B2/B3 with confirmed causality and authority may enter engine evolution. B0 stays game-local; B1 CR; B4 provider investigation; B5 AES proposal/HOLD; B6 HOLD.
- Never edit Oracle/holdout/gate/protected policy inside a candidate.

## Evidence

- `python -B -m cnpgp triage|checkpoint|evolve|experience ...`; retain crash boundaries, denied candidates, restored old tests, counter monotonicity.

## Negative / stop / rollback

- Stop on insufficient causality, missing independent verifier, testset not exact, expired/stale admission, unknown effect, pointer CAS conflict, mixed bundle, canary fail, goal/counter reset.
- Roll back pointer and game/save to checkpoint and keep engine state `HOLD` if the blocker remains.

## Acceptance refs

- G08, F01–F12, NL01–NL15, `contracts/cac/nested-evolution.json`.


## R8 Current Entry
- Current AMBP R8: `AMBP/r8/acceptance-cases.tsv`, `AMBP/r8/requirement-coverage.tsv`, `evidence/r8/acceptance/<id>.json`; legacy `AMBP/current/upgrade-cases.tsv` points to per-case `evidence/r8/upgrade/U-Txx.json`.
