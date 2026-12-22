# CNPGP AMBP r7 — Audit-Gap Full Remediation Acceptance

> **Status:** `CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7`
> **Claim scope:** `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`; `formal_qualification=false`; `host_authenticity_verified=false`
> **Revision:** `2026.12.22-r7`; **True Compiler 0.4.0 bundle digest:** `393f3241096759ae797e721c9e51bdd13114408d2cd526632aef7d3344bd5b50`
> **Stack:** AES 0.9.0 / AMBP 2026.12.21-r10; AES-CKRS 0.6.0 tree `6ec12a4d…`; PA Blueprint Compiler 0.4.0; FDE Stack 0.2.0

## Main checks

| Gate | Result | Evidence |
|---|---|---|
| AMBP r7 true compiler | PASS_LOCAL: 63 requirements, 83 acceptance cases, 56 DAG tasks, 24 OIRP atoms, 6 bundle members | `AMBP/sources.json`, `AMBP/bundle/`, `AMBP/r7/` |
| Immutable history | PASS_LOCAL: r4/r5/r6 archives preserved; v0.1.0/v0.2.0 tag commits unchanged | `AMBP/archive/`, verifier |
| PDQS threshold restoration and enforcement | PASS_LOCAL: rubric frozen at overall>=85, every applied domain>=75, critical Q02/Q03/Q04/Q06>=80; 75 real execution commands (60 criteria + 15 gates), raw argv/exit/hash | `evidence/windforge/pdqs/rubric.json`, `evidence/windforge/qa/execution-records.json`, `qa/raw/` |
| Fresh independent reviewers | PASS_LOCAL: A7 and B7 each bind exact subject/build; all 15 HG PASS; conservative minimum weighted **85.20**, domain min **80**, critical min **84** | `evidence/windforge/pdqs/reviewer-A.json`, `reviewer-B.json`, `pdqs-receipt.json` |
| R30 real render/audio/latency | PASS_LOCAL: background-only hidden ANGLE GPU, WASAPI, 24 keyframes/profile, audio sync event-driven 2/2 resolved skew 0, input latency mean 0.18–0.21ms, mean frame 18.2–19.7ms, p95 16.666ms, ~54fps, draw calls 271 | `evidence/render-capture/*/report.json`, `evidence/repair-r7-2026-12-22/audio-cue-sync.json`, `render-capture/performance-budget.json` |
| Assets and dual art | PASS_LOCAL: 6 original assets ×2 LOD; 4 animations Idle/Attack/Walk/Death; 2 procedural textures; dual shaders; 2-split shadow; Golden Library 7+7; store kit 9 current screenshots + trailer | `evidence/assets-3d/report.json`, `evidence/art-direction/report.json`, `evidence/golden-art/`, `evidence/store-kit/` |
| Lifecycle item-specific evidence | PASS_LOCAL: 100/100 lifecycle rows point to `evidence/lifecycle/<id>.json` with unique item-specific checks and hashes | `AMBP/current/lifecycle.tsv`, `evidence/lifecycle/`, `evidence/repair-r7-2026-12-22/lifecycle-summary.json` |
| Current truth / traceability | PASS_LOCAL: R01–R63 requirement coverage, acceptance evidence refs existing, OIRP unresolved_cr=[] with CR historical provenance, thresholds aligned | `AMBP/r7/requirement-coverage.tsv`, `AMBP/r7/acceptance-cases.tsv`, `AMBP/OIRP-COVERAGE.json`, `AMBP/current/current-status.json` |
| Regression | PASS_LOCAL: pytest, GUT 10/10 (313 asserts), gameplay cases 40/40, Node tests, secret scan, release verifier | `evidence/repair-r7-2026-12-22/verification.json`, final regression evidence |

## Preserved boundaries

- Local `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME` evidence only; not host attestation/J5/formal qualification, human preference, Steam/store submission/AppID, or OSS license selection.
- Background-only render: `physical_input_used=false`, `visible_window_used=false`; real input path is AgentKit loopback `InputEventKey` as required by R46.
- Protected CI/ruleset/required checks unchanged.
- r4/r5/r6 archive bytes and v0.1.0/v0.2.0 tags/Releases/assets unchanged.
