---
name: cnpgp-observatory-qa
description: Use for CNPGP Observatory and multi-oracle verification: real launch, synchronized capture, real pointer/keyboard/touch input, defect triage, exact-set tests, evidence manifests, and negative/tamper tests.
---

# CNPGP Observatory QA

## Preconditions

- Tested build/artifact identity, approved scenarios and Oracle refs, disposable/isolated test state.

## Authorized capabilities

- Launch through the real entry, drive visible controls with native/CDP input, collect screenshot/video/trace/audio/perf, compare identities, classify blockers.
- Run exact-set checks and manifest verification; reject stale/foreign/skip/tamper.

## Inputs

- Scenario, seed, camera, build digest, exact required case IDs, output evidence root.

## Outputs

- Raw logs/screenshots/traces + identity-bound receipts + exact-set report + triage record.

## Scope

- Measurement tools may inspect DOM/geometry; they must not call game handlers or inject state to “win”. Headless logic cannot pass visual gate.

## Evidence

- Use `python -B -m cnpgp evidence exact-set|manifest-build|manifest-verify`; browser scripts must record zero console/HTTP error.

## Negative / stop / rollback

- Missing/duplicate/extra/skip case, stale digest, wrong SHA, debug bypass, empty canvas, mixed revision → fail/stop.
- Preserve failure evidence; rollback/rerun all affected cases after source/oracle change.

## Acceptance refs

- G03/G07, F07–F12, NL15, `verification/ACCEPTANCE.md`.


## R8 Current Entry
- Current AMBP R8: `AMBP/r8/acceptance-cases.tsv`, `AMBP/r8/requirement-coverage.tsv`, `evidence/r8/acceptance/<id>.json`; legacy `AMBP/current/upgrade-cases.tsv` points to per-case `evidence/r8/upgrade/U-Txx.json`.
