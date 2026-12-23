---
name: cnpgp-game-runtime
description: Use to implement or verify game runtime authority, deterministic simulation, input/commands, state machines, save/migration, replay, and packaging for any CNPGP game. Keeps gameplay rules in the game profile, not core.
---

# CNPGP Game Runtime

## Preconditions

- Active game profile, runtime adapter capability, approved gameplay contracts, and write scope.

## Authorized capabilities

- Implement deterministic logic separate from render/DOM/audio.
- Add legal/illegal command handling, fixed-step/replay, save schema + corrupt-save recovery, settings, exit/restart.
- Run native/browser tests on the actual built artifact.

## Inputs

- Gameplay contracts, input map, state schema, save schema, asset manifest, platform targets.

## Outputs

- Runnable game build/source + pure logic tests + launch/serve instructions.
- Runtime receipts: argv, exit, build digest, input trace, state/replay hash, save round-trip.

## Scope

- No game rules in `src/cnpgp`; no debug bypass presented as natural player input; no WAN/LLM unless profile authorizes it.

## Evidence

- Bind observations to build/tick/seed/camera; keep failure, retry, and corrupt-save recovery evidence.

## Negative / stop / rollback

- Stop on authority breach, invalid command accepted, nondeterministic replay outside tolerance, missing save/corrupt handling, or stale build.
- Roll back to prior whole bundle/game/save checkpoint; invalidate downstream evidence.

## Acceptance refs

- G04, CNPGP-AC-07/08/12/13, `evidence/browser/browser-report.json`.


## R8 Current Entry
- Current AMBP R8: `AMBP/r8/acceptance-cases.tsv`, `AMBP/r8/requirement-coverage.tsv`, `evidence/r8/acceptance/<id>.json`; legacy `AMBP/current/upgrade-cases.tsv` points to per-case `evidence/r8/upgrade/U-Txx.json`.
