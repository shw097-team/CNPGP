---
name: cnpgp-ambp-domain
description: Use to project an approved game GDD into CNPGP domain obligations and the existing PA-ASES Blueprint Compiler four PACK AMBP. Keeps traceability, missing/revoked requirements, and game-neutral core boundaries.
---

# CNPGP AMBP Domain Adapter

## Preconditions

- Approved GDD/requirements or explicit candidate scope; real PA-ASES compiler available; no second AMBP authority.

## Authorized capabilities

- Map A00–A15 domains into compiler `sources.json` fields: turns, attachments, requirements, domain terms, components, contracts, hosts, acceptance cases, non-goals, DAG.
- Validate bundle digest and `scope_state`.

## Inputs

- GDD + intent ledger + architecture + acceptance gates + build/test evidence.

## Outputs

- `AMBP/sources.json`, contract/profile refs, trace table to requirements/tests/evidence.
- Real compiler bundle under `AMBP/bundle/`; never hand-edit `bundle.json` or PACK hashes.

## Scope

- Game-specific rules live in the game profile/pack references; generic CNPGP contracts remain in core domain.

## Evidence

- Record compiler version, bundle digest, file hashes, scope state, and any missing blocking source.

## Negative / stop / rollback

- Stop if a mandatory source is missing, a revoked feature is reintroduced, a conflicting source lacks an ADR, or a fake/duplicate bundle appears.
- Roll back by restoring previous immutable bundle and rejecting evidence produced against the new digest.

## Acceptance refs

- G01, CNPGP-AC-01, `AMBP/README.md`, `AMBP/MASTER-BLUEPRINT.md`.


## R8 Current Entry
- Current AMBP R8: `AMBP/r8/acceptance-cases.tsv`, `AMBP/r8/requirement-coverage.tsv`, `evidence/r8/acceptance/<id>.json`; legacy `AMBP/current/upgrade-cases.tsv` points to per-case `evidence/r8/upgrade/U-Txx.json`.
