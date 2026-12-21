# CNPGP AMBP r6 — Full-Landing Acceptance

> **Status:** `CNPGP_FULL_LANDING_VERIFIED_LOCAL`
> **Claim scope:** `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`; `formal_qualification=false`; `host_authenticity_verified=false`
> **Revision:** `2026.12.21-r6`; **Bundle digest:** `e14fa2458109a3f455c4ded828c20ac41652cbfe77f382b7c4dac39ba91ef29a`
> **Stack:** AES 0.9.0 / AMBP 2026.12.21-r10; CKRS 0.6.0 tree `6ec12a4d…`; Compiler 0.4.0; FDE 0.2.0

## Main checks

| Gate | Result | Evidence |
|---|---|---|
| AMBP r6 true compiler | PASS_LOCAL: 57 requirements, 77 acceptance cases, 46 DAG tasks, 21 OIRP atoms, 6 bundle members | `AMBP/sources.json`, `AMBP/bundle/`, `evidence/full-landing-2026-12-21/bundle-info.json` |
| Immutable r4/r5 archive + tags | PASS_LOCAL: r4/r5 bundle/source/metadata preserved; v0.1.0/v0.2.0 commits unchanged | `evidence/full-landing-2026-12-21/verification.json` |
| Current truth exact-set | PASS_LOCAL: lifecycle 100, U-T 33, PDQS 60 (55 PASS+5 Q11 preregistered N/A), HG 15; remaining_holds=[] | `AMBP/current/current-status.json`, `AMBP/current/*.tsv` |
| Execution-first QA | PASS_LOCAL: 60 criteria/15 gates execution records + 2 fresh local review arms; local rubric 75/65/70; no PASS vs NOT_RUN | `evidence/windforge/pdqs-receipt.json`, `evidence/windforge/qa/execution-records.json`, `evidence/windforge/pdqs/rubric.json` |
| Real background render capture | PASS_LOCAL: hidden/offscreen ANGLE GPU; draw_calls 199/208; 24 keyframes/profile; frame mean ~35ms/p95 ~39–41ms; window audit background-only | `evidence/render-capture/*/report.json`, `evidence/full-landing-2026-12-21/render-capture/performance-budget.json` |
| Windforge full core loop | PASS_LOCAL: 40/40 gameplay cases, GUT 10/10 (313 asserts), rendered journey reaches END with 3 boons + boss + extraction | `evidence/windforge/gameplay-cases-results.json`, `evidence/windforge/gut.log`, `evidence/render-capture/*/report.json` |
| Dual art + Golden + AD-VQA | PASS_LOCAL: Painted Frontier/Inked Myth switch + distinct real frames; 14 goldens + contact sheets + 6 asset L0–L6 receipts | `evidence/art-direction/report.json`, `evidence/golden-art/`, `evidence/windforge/ad-vqa/summary.json` |
| Per-WP AES 0.9 E2E | PASS_LOCAL: 9 single-task missions F02–F10 with ticket/grant/lease/ALLOW/DENY/result | `evidence/full-landing-2026-12-21/aes/`, `AMBP/r6/per-wp-aes-e2e.json` |
| SBB runtime | PASS_LOCAL: 9 local AcquisitionDecisions + registry coverage check | `evidence/sbb-runtime/coverage.json`, `AMBP/r6/tool-coverage.json` |
| Store kit readiness | PASS_LOCAL: 9 real rendered screenshots + metadata + FFmpeg keyframe trailer; no Steam claim | `evidence/store-kit/` |
| Python/Node/GUT/verifiers | PASS_LOCAL: Python 82 passed; R1 Node 5/5; R2 Node 7/7; GUT 10/10 (313 asserts); domain guard/full landing guard/render audit/SBB/toolchain adjudication/secret scan exit 0 | `evidence/full-landing-2026-12-21/final-regression/` |
| Remote push/readback | PASS_REMOTE_READBACK: r6 content commit `e708d223…` pushed to `shw097-team/CNPGP` main and read back via `git ls-remote`; immutable `v0.1.0`/`v0.2.0` tags unchanged | `evidence/full-landing-2026-12-21/remote-readback.json` |

## Preserved boundaries

- External Steam/store submission/AppID, host attestation/J5/formal qualification, human preference and OSS license selection are not claimed; they remain external/optional scope per Owner authorization/rulings.
- Protected CI/ruleset/required checks unchanged (`NOT_ADOPTED_OWNER_SCOPE`).
- `v0.1.0`/`v0.2.0` tags/Release/assets and r4/r5 archive bytes unchanged.
- No foreground window or physical input used in render evidence; all captures from hidden/offscreen ANGLE GPU with Agent Kit loopback InputEventKey.
