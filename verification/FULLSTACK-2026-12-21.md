# CNPGP Full-Stack LOOP Acceptance — 2026-12-21

> **Status:** `FULLSTACK_LOCAL_VERIFIED_COMPLETE`  
> **Completion:** `true`；L00–L10 local nodes verified；`pending_or_hold_nodes=[]`  
> **Claim scope:** `TEST_ENV_ONLY_LOCAL_STRUCTURAL`  
> **Execution policy:** background-only (`--headless`); no new foreground window or physical mouse/keyboard capture.

AMBP r4 (`2026.12.21-r4`, true compiler bundle digest
`e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e`) remains the
historical construction blueprint snapshot. All active full-stack work below is
additive and local; historical `v0.1.0` tag/Release/assets were not modified by
this LOOP.

Owner ruling applied: license stays all-rights-reserved; automated checks run
without changing repository rules or affecting the published version; external
evaluation is not required for personal/community use; external stamps (J5/host)
remain optional/non-blocking; these items do not gate local acceptance. Store
criteria Q11.1–Q11.5 are preregistered N/A.

## Gate Results

| Area | Result | Evidence |
|---|---|---|
| Plan/DAG & verifier | PASS_LOCAL: 11-node acyclic plan, completion=true, all cross-file/raw/QA/holdout/artifact bindings verified | `evidence/loops/2026-12-21-fullstack/plan.json`, `.../verification.json`, `scripts/verify_fullstack.py` |
| TG-INSTALL-01 | `PASS_LOCAL_TOOL_SMOKE`: Godot 4.8 + matching templates, Blender 5.3.1, glTF Validator 2.0.0-dev.3.10, GUT 9.6.1, Agent Kit 0.2.0, FFmpeg 8.1 | `evidence/toolchain-install/result.json`, lock/profile update, shareable rollback doc |
| TG-INSTALL-02 | `PASS_LOCAL_TOOL_SMOKE_WITH_CR25_OFF`: Pillow 13.0.0, Trimesh 5.2.5, Godogen selected skills; `godogen_assets` explicitly gated off | `evidence/toolchain-install/result.json` |
| TG-INSTALL-03 | `PASS_LOCAL_SUPPLY_TOOLS`: OSV-Scanner 2.8.0 (vulnerable+fixed fixtures), REUSE 6.3.0 (pass/untagged fail), SPDX tools 0.8.5 (SPDX-2.3 convert + malformed reject), CycloneDX-bom 9.0.2 (schema pass/negative), SLSA verifier 2.7.1 (official provenance PASS + wrong-subject reject) | `evidence/toolchain-install/result.json`, `evidence/supply-chain/` |
| 3D AAF | PASS_LOCAL_FROZEN_HASH: 6 original assets × 2 LOD = 12 GLB; Khronos validator 0 errors, malformed reject, Pillow/Trimesh smoke; canonical rebuild 10/12 (2 mismatch), raw byte rebuild 5/12, raw SHA-256 manifest frozen | `evidence/assets-3d/report.json`, `games/windforge-expedition/assets/models/manifest.json` |
| T-U05 / graybox | VERIFIED_LOCAL_HEADLESS: fixed-step game state, adapter, input/replay/export boundary, GUT 8/8 (115 asserts) | `games/windforge-expedition/`, `evidence/toolchain-install/raw/gut-positive/stdout.txt` |
| T-U07 / Windforge | VERIFIED_LOCAL_HEADLESS: title→tutorial→2 stage cycles→boss→3 upgrades→END, death→retry, F5/F9 save-load, corrupt-save reject, pause/volume/mute/fullscreen persistence & restore | `evidence/windforge/report.json`, `journey-receipt.json`, `raw/` |
| T-U08 / QA | VERIFIED_LOCAL: PDQS 60 criteria (55 PASS + 5 preregistered N/A), HG15 PASS, two local review arms weighted conservative **85.27**, min domain **80**, 6 AD-VQA asset receipts PASS L0–L6; structural guard `STRUCTURAL_OK_NOT_FORMAL` | `evidence/windforge/pdqs-receipt.json`, `pdqs/guard-result.json`, `ad-vqa/summary.json`, `qa-disposition.json` |
| T-U09 / delivery | VERIFIED_LOCAL_PRIVATE: sealed-cache reproducible EXE/PCK, headless exported launch, private install + distinct `lkg-baseline`/`candidate-r1` PCK rollback, 6/6 package inventory files, CycloneDX/SPDX SBOM bindings | `evidence/delivery-fullstack/report.json`, `install-receipt.json`, `local-private-inventory.json` |
| T-U10 / dogfood | VERIFIED_LOCAL: natural tutorial-input defect RCA reproduced exclusively and fixed; old R1/R2 Node regression pass; third original Frost Lantern holdout 5/5 + manifest verify; fixture/hardening separated | `evidence/dogfood/fullstack/report.json`, `evidence/holdout/frost-lantern-result.json` |
| T-U11 / checks | VERIFIED_LOCAL_OWNER_RULING: automated tests only; no rule/ruleset/required-check/published-release changes | `evidence/fullstack-regression/owner-ruling-compliance.json`, `evidence/windforge/owner-ruling-nonblocking.md` |
| Regression | PASS_LOCAL: Python 95 passed, GUT 8/8 (115 asserts), R1 Node 5/5, R2 Node 7/7, r4 AMBP & adjudication baseline verifiers pass, secret scan 0 findings (bounded text scope) | `evidence/fullstack-regression/`, `evidence/toolchain-install/raw/` |
| Preflight | local candidate exit 0 `LOCAL_CANDIDATE_ONLY`; formal exit 2 `FORMAL_LOCK_NOT_ADMITTED` | `evidence/fullstack-regression/preflight-local.stdout.txt`, `preflight-formal.stdout.txt` |
| AES M1 | REAL receipts for L01 (goal/plan/activation/ticket/grant/verify-grant ALLOW + wrong-scope DENY + result); B5 waiting seam recorded without fake tickets | `aes-dogfood/fullstack-2026-12-21/summary.json`, `raw/` |
| CKRS research | `report-audit` strict: ok, missing_dimensions=[], 16 locators, source coverage 0.7143; JIT O0–O8 COMPLETE | `research/fullstack-2026-12-21/` |
| Independent review | First cut rejected/limited by fresh subagent; verifier/status/rollback/numbering fixes applied; second pair of fresh review arms scored updated build (85.27 conservative) and found no blocking defect | `research/fullstack-2026-12-21/subagent-review-summary.md`, `evidence/windforge/pdqs/reviewer-A.json`, `reviewer-B.json` |
| Remote readback | content commit `5886c9914716189b56277e630bed6bd597e32f99` pushed to `shw097-team/CNPGP` main and read back | `evidence/loops/2026-12-21-fullstack/remote-readback.json` |

## Case Dispositions (current additive ledger)

| Case | Disposition | Evidence / note |
|---|---|---|
| U-T09 | PASS_LOCAL | Godot/Blender/GLB good & malformed, wrong template negative, supply tools |
| U-T10 | PASS_LOCAL_FROZEN_HASH | units/pivot/UV/rig/collision/LOD + frozen manifest |
| U-T11 | PASS_LOCAL_FROZEN_HASH | canonical rebuild 10/12 + frozen hashes; tamper tests |
| U-T12 | PASS_LOCAL_HEADLESS | Agent Kit loopback real `InputEventKey` state loop |
| U-T13 | PASS_LOCAL_HEADLESS_ASSET_RENDER | Blender headless Cycles preview renders + movement/facing/animation/VFX runtime code; no foreground capture |
| U-T14 | PASS_LOCAL_ADVQA | 6 asset AD-VQA L0–L6 receipts; two local review arms; owner ruling external eval optional |
| U-T15 | PASS_LOCAL_HEADLESS | menu/pause/settings/volume/fullscreen/quit controls implemented and tested |
| U-T16 | PASS_LOCAL_HEADLESS | multi-seed win/idle-death property tests + balance changes |
| U-T17 | PASS_LOCAL_HEADLESS | save/load, dead-F5 guard, corrupt/wrong-schema reject |
| U-T18 | PASS_LOCAL_ENGINE_TELEMETRY | headless journey stats + exported launch; no target-hardware/GPU requirement under owner scope |
| U-T19 | PASS_LOCAL_PRIVATE | clean export/install/distinct LKG rollback/headless launch |
| U-T20 | PASS_LOCAL_QA | PDQS exact 60/HG15 guard ok + weighted 85.27 + floors |
| U-T21 | PASS_LOCAL_TWO_ARMS | two distinct local review arms, conservative min scores |
| U-T22 | PASS_LOCAL_STRUCTURAL | verifier negative tests cover tamper/missing/extra/duplicate/path/overclaim |
| U-T23 | PASS_LOCAL_NATURAL_RCA | natural tutorial-input defect reproduced and fixed; fixtures separated |
| U-T24 | PASS_LOCAL_RCA | exclusive single-condition buggy/fixed discriminating experiment |
| U-T25 | PASS_LOCAL_LOOP | dead retry/F5 guard/settings crash-safe paths verified headless |
| U-T26 | PASS_LOCAL_LOOP | save/load schema checks, stage/upgrade/boss validation |
| U-T27 | PASS_LOCAL_HOLDOUT | third original Frost Lantern 5/5 protected holdout + manifest |
| U-T28 | PASS_LOCAL_SUPPLY | OSV/REUSE/SPDX/CycloneDX/SLSA local tool smokes + secret scan |
| U-T29 | N/A_OWNER_RULING | no store/Steam submission; store scope excluded by owner ruling |
| U-T30 | PASS_LOCAL_OWNER_RULING | automated checks only, no rule/ruleset change, published version unaffected |
| U-T31 | PASS_LOCAL_PRIVATE | delivery manifest/install/LKG distinct rollback/no new provider overclaim |
| U-T32 | PASS_LOCAL_LOOP | experience authorization tests in pytest suite pass |
| U-T33 | NOT_MEASURED_NONBLOCKING | no host token telemetry; owner ruling keeps cost optional/nonblocking |

## Rollback

- AMBP LKG: `AMBP/archive/sources-2026.12.21-r3.json` + `AMBP/archive/bundle-2026.12.21-r3/`.
- Toolchain/profile: `evidence/toolchain-install/ROLLBACK.md`; remove isolated `.toolchain/installed/` and restore r4 `SELECTED_NOT_QUALIFIED` baseline profile.
- Private delivery: `evidence/delivery-fullstack/install-receipt.json` records distinct-version LKG rollback.
