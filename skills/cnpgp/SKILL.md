---
name: cnpgp
description: CNPGP entry and admission skill. Use when an AI agent must produce, modify, run, or verify any original game through the generic CNPGP pipeline, including genre-agnostic game production, procedural assets, browser/native runtime, observability, and governed evolution.
---

# CNPGP Entry / Admission

## Preconditions

- Read the target workspace's `AGENTS.md`, user authorization, and active AES profile.
- CNPGP is **game-neutral**. Do not assume Kouya, RTS, 2.5D, puzzle, a specific engine, or any single genre.
- Discover the real host toolchain before claiming capabilities. Missing mandatory capability is `BLOCKED_*`, never a silent substitute.

## Authorized capabilities

- Read authorized game intent, profiles, recipes, build outputs, and evidence.
- Create only domain candidate artifacts in the canonical writer's allowed workspace.
- Route top-level work through AES Goal/Plan when AES is admitted; CNPGP must not create a second scheduler or task store.
- Call `python -B -m cnpgp ...` for preflight, assets, triage, checkpoint, evolution, experience, and evidence checks.

## Inputs

- `objective`, game profile path, target platforms, asset policy, budgets, acceptance refs, and authorization scope.

## Outputs

- CAC preflight result (`formal` fail-closed or explicit `LOCAL_CANDIDATE_ONLY`),
- capability/provider inventory,
- selected domain skills and write scope,
- next READY obligation or stop reason.

## Scope and authority

- Formal admission requires protected AES/PA-ASES/provider authority. A local JSON cannot self-admit.
- Main is the single canonical writer; subagents are read-only unless given disjoint worktrees by AES.

## Evidence

- Preserve argv, cwd, exit, tool identity, tested commit, core digest, UI/screenshot/audio/test refs; label local receipts `TEST_ENV_ONLY`.

## Negative / stop / rollback

- Stop on wrong profile/license/tree, missing host attestation for a formal claim, expired grant, scope escape, or untrusted producer.
- Use `cnpgp preflight` first; formal mode must fail closed when host/J5/formal locks are absent.
- Roll back by restoring the pinned whole bundle, profile, asset cache, and game save from the version journal.

## Acceptance refs

- `contracts/cac/collaboration.json`, `verification/ACCEPTANCE.md`, G00/G01/G09.


## R8 Current Entry
- Current AMBP R8: `AMBP/r8/acceptance-cases.tsv`, `AMBP/r8/requirement-coverage.tsv`, `evidence/r8/acceptance/<id>.json`; legacy `AMBP/current/upgrade-cases.tsv` points to per-case `evidence/r8/upgrade/U-Txx.json`.
