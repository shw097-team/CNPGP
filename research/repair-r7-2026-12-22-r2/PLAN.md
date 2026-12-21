# CNPGP AMBP r7 — Continuation Plan (Audit-Gap Closure R2)

> Status: `COMPLETED_LOCAL_VERIFIED_AND_PUSHED_R7`（C00–C09 完成；內容 commit `c994625…` 已推送並 readback；follow-up doc commit 還原 v0.1.0 dist 並保存 readback）；JIT orchestration + HARNESS + LOOP + dynamic DAG
> Inputs: B4 fresh reviewer findings (`fresh-local-review-arm-B4-2026-12-22-r7`) + remaining r7 tasks.
> Stack: AES 0.9.0/r10, CKRS 0.6.0, PA Blueprint Compiler 0.4.0, FDE Stack 0.2.0.
> Single canonical writer: Main; subagents read-only review.

## Remaining closure DAG

| ID | Depends | Work package | Exit evidence |
|---|---|---|---|
| C00 | — | Rebind goal/PLAN/TASKS; audit current partial state | this folder, goal tool |
| C01 | C00 | Fix QA runner stale performance budget path (Q10.4/HG10 must read r7 perf budget) and command record validator | `scripts/qa_execution_runner.py`, tests |
| C02 | C00 | Raise game quality for 85/75/80: richer UI (bars/panels/real HUD), zone-specific scene props, end/New Game+ hook, audio/visual polish | game code, rerender both profiles |
| C03 | C02 | Rebuild traversal chain: delivery, art-direction/Golden, store kit, audio sync, target hardware, perf budget, build-size/load | evidence/repair-r7 + delivery |
| C04 | C01,C03 | Rebuild QA execution/pre-subject, provisional receipt; verify all 75 commands pass | execution-records/raw/domain/gate |
| C05 | C00 | Fix AMBP r7 builder: no missing verification refs, stale acceptance dirs, lifecycle refs rebuilt after final AMBP; compile true r7 bundle | AMBP/r7, AMBP/bundle, archive r6 |
| C06 | C04,C05 | Fresh independent reviewer A5/B5 bound to current subject/build; if below 85/75/80 iterate C02/C03/C04 | reviewer JSONs incl subject_digest/build_digest |
| C07 | C06 | Finalize QA receipt/disposition, rebuild AMBP r7/compile, rebuild 100 lifecycle receipts, full verifier + tests | pdqs-receipt, verification.json, AMBP-R7-ACCEPTANCE.md |
| C08 | C07 | Full regression: pytest, GUT, gameplay 40, Node, secret scan, release verifier, dist/manifest/docs | evidence/repair-r7 final-regression |
| C09 | C08 | Commit, credential-safe push, remote readback, immutable tags/archive check, clean worktree | remote-readback.json, commit SHAs |

## Claims ceiling

Local `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME` only; no host attestation/J5/formal qualification/Steam submission/human preference/OSS license claim. PDQS thresholds remain 85/75/80 with no downgrade. No historical tags/r4/r5/r6 archive rewrite.
