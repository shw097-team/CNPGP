# CNPGP Full-Stack LOOP Acceptance — 2026-12-21

> **Status:** `FULLSTACK_LOCAL_SLICE_VERIFIED_WITH_HOLD`（`completion=false`；L06/L08/L09 HOLD）  
> **Claim scope:** `TEST_ENV_ONLY_LOCAL_STRUCTURAL`  
> **Formal qualification:** `false`  
> **Host authenticity verified:** `false`  
> **Execution policy:** background-only (`--headless`); no new foreground window or physical mouse/keyboard capture.

AMBP r4 (`2026.12.21-r4`, true compiler bundle digest
`e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e`) remains the
construction baseline and is not rebuilt or replaced. Historical `v0.1.0` tag,
Release, assets, old two Web games and r4 baseline evidence remain immutable.

## Gate Results

| Area | Result | Evidence |
|---|---|---|
| Plan/DAG & verifier | PASS_LOCAL: 11-node acyclic plan; fail-closed tamper tests | `evidence/loops/2026-12-21-fullstack/plan.json`, `evidence/loops/2026-12-21-fullstack/verification.json`, `scripts/verify_fullstack.py` |
| TG-INSTALL-01 | `PASS_LOCAL_TOOL_SMOKE`: Godot 4.8 + templates, Blender 5.3.1, glTF Validator 2.0.0-dev.3.10, GUT 9.6.1, Agent Kit 0.2.0, FFmpeg 8.1 | `evidence/toolchain-install/result.json`, lock/profile update, rollback doc |
| TG-INSTALL-02 | `PASS_LOCAL_TOOL_SMOKE_WITH_CR25_OFF`: Pillow 13.0.0, Trimesh 5.2.5, Godogen selected skills; `godogen_assets=DO_NOT_INSTALL_GATED_OFF` | `evidence/toolchain-install/result.json` |
| TG-INSTALL-03 | `BLOCKED_SHARED_AVAILABILITY`: OSV/REUSE/SPDX/CycloneDX CLI/SLSA shared tools not available; no self-signed formal supply claim | `evidence/toolchain-install/result.json`, `evidence/delivery-fullstack/local-private-inventory.json` |
| 3D AAF | PASS_LOCAL_FROZEN_HASH: 6 original assets × 2 LOD = 12 GLB; Khronos validator 0 errors, malformed reject, Pillow/Trimesh smoke; canonical rebuild 10/12 (2 mismatch), raw byte rebuild 5/12, raw hashes frozen | `evidence/assets-3d/report.json`, `games/windforge-expedition/assets/models/manifest.json` |
| T-U05 / graybox | PAS_LOCAL_HEADLESS: GDScript fixed-step state, save/retry/upgrade/boss loop, Godot adapter config, old Web games unchanged | `games/windforge-expedition/`, `evidence/toolchain-install/raw/gut-positive/stdout.txt` |
| T-U07 / Windforge | PASS_LOCAL_HEADLESS_ENGINE_INPUT: headless Agent Kit loopback injected `InputEventKey`, full start→tutorial→3 stages→boss→3 upgrades→END, death→retry, F9 restore, corrupt-save reject | `evidence/windforge/report.json`, `evidence/windforge/journey-receipt.json`, `evidence/windforge/raw/` |
| T-U09 / delivery | PASS_LOCAL_PRIVATE_DELIVERY: sealed-import-cache two-copy Windows export byte-identical EXE/PCK, headless exported launch, private install/LKG rollback; formal supply gate blocked | `evidence/delivery-fullstack/report.json`, `install-receipt.json`, `local-private-inventory.json` |
| Regression | PASS_LOCAL: Python **95 passed**, GUT **7/7 (68 asserts)**, R1 Node **5/5**, R2 Node **7/7**, AMBP verifier & adjudication baseline verifier pass | `evidence/fullstack-regression/`, `evidence/toolchain-install/raw/` |
| Preflight | local candidate exit 0 `LOCAL_CANDIDATE_ONLY`; formal exit 2 `FORMAL_LOCK_NOT_ADMITTED` | `evidence/fullstack-regression/preflight-local.stdout.txt`, `preflight-formal.stdout.txt` |
| AES M1 | REAL receipts for L01 (goal/plan/activation/ticket/grant/verify-grant ALLOW + wrong-scope DENY + result); B5 waiting seam recorded, no fake downstream tickets | `aes-dogfood/fullstack-2026-12-21/summary.json`, raw files |
| CKRS research | `report-audit` strict: ok, missing_dimensions=[], 18 locators, source coverage 0.7143; JIT O0–O8 COMPLETE | `research/fullstack-2026-12-21/` |
| Independent review | Fresh read-only subagent LIMITED on first cut; verifier/status/rollback/numbering fixes applied; residuals kept HOLD | `research/fullstack-2026-12-21/subagent-review-summary.md` |
| Remote readback | commit `46427a2ec742d8aa59af9dc4ad6b223907a128e4` pushed to `shw097-team/CNPGP` main and read back | `evidence/loops/2026-12-21-fullstack/remote-readback.json` |

## Current Case Disposition (additive to r4 ledger)

`AMBP/acceptance/cases.tsv` r4 rows are preserved as historical baseline; this
table records the additive full-stack disposition without claiming formal PASS:

| Case | Disposition | Note |
|---|---|---|
| U-T09 | PASS_LOCAL_TOOL_SMOKE | good/malformed GLB, wrong template negative, Godot/Blender smokes |
| U-T10 | PASS_LOCAL_FROZEN_HASH | bounds/tri/LOD/rig/collision rules + validator; raw GLB hashes frozen |
| U-T11 | PASS_LOCAL_FROZEN_HASH | canonical rebuild 10/12 + frozen manifest; 2 canonical mismatches disclosed; stale/tamper rejected by verifier tests |
| U-T12 | PASS_LOCAL_HEADLESS_ENGINE_INPUT | Agent Kit loopback `InputEventKey` state loop; not physical hardware |
| U-T13 | HOLD_BACKGROUND_POLICY | native camera/render/audio capture visual journey not rerun after background-only instruction |
| U-T14 | HOLD_NO_INDEPENDENT_REVIEWER | no fresh independent AD-VQA reviewer/human golden approval |
| U-T15 | PARTIAL_LOCAL_HEADLESS | keyboard controls/UI text exist; no visual/layout/native screenshot validation |
| U-T16 | PARTIAL_LOCAL_HEADLESS | deterministic replay + fixed-slice loop tests; no broad seed-set difficulty/economy property suite |
| U-T17 | PASS_LOCAL_HEADLESS_SAVE | F9 restore, malformed JSON reject, bad schema/HP/missing fields covered by GUT |
| U-T18 | HOLD_NO_TARGET_TELEMETRY | no target-machine GPU/CPU/VRAM/frame/loading/audio raw telemetry |
| U-T19 | PARTIAL_LOCAL_PRIVATE | clean export/install/headless launch/LKG rollback; full visual journey not rerun |
| U-T20 | HOLD_GAME_PDQS | PDQS 60/HG15 game score not run (no independent reviewer/visual data) |
| U-T21 | HOLD_NO_INDEPENDENT_REVIEWER | no fresh non-maker reviewer |
| U-T22 | PASS_LOCAL_STRUCTURAL | verifier tests cover tamper/missing/duplicate/malformed/path/overclaim; not protected verifier |
| U-T23 | HOLD_NATURAL_NOT_OBSERVED | no natural game incident observed; no fake incident fabricated |
| U-T24 | PARTIAL_LOCAL_RCA | engineering defects and minimal fixes logged; no formal two-hypothesis discriminating RCA harness |
| U-T25 | NOT_RUN | crash/CAS boundary drill not rerun this loop |
| U-T26 | NOT_RUN | checkpoint forged-ID drill not rerun this loop (existing core tests preserved) |
| U-T27 | HOLD_NO_UNSEEN_HOLDOUT | third-game sealed holdout absent |
| U-T28 | HOLD_LIMITED_SUPPLY | secret scan bounded; local private inventory only; TG-INSTALL-03 blocked |
| U-T29 | NOT_RUN_NO_STORE_AUTH | no Steam/Store account/AppID/review authority |
| U-T30 | HOLD_NO_PROTECTED_CI | no protected required-check/attestation authority |
| U-T31 | PASS_LOCAL_PRIVATE | manifest/clean private install/LKG rollback; not a public release |
| U-T32 | NOT_RUN | experience authorization drill not rerun this loop |
| U-T33 | NOT_RUN_NO_TELEMETRY | cost/effectiveness host telemetry absent |

## Hard Holds / Non-Claims

- `PDQS` 60 criteria and `HG15` hard gates remain uncalibrated/not run for
  Windforge; no human preference/purchase intent claim.
- No target-machine GPU/audio/frame/input-latency/VRAM trace; no fresh
  independent visual reviewer; no native visual journey after the user's
  background-only instruction.
- TG-INSTALL-03 shared supply-chain availability is blocked; local private
  inventory is not a formal SBOM, SLSA provenance or signed attestation.
- Natural game B2/B3, unseen-game sealed holdout, protected CI required checks,
  store kit submission and formal/J5 promotion remain HOLD.
- `godogen_assets` gated service remains OFF; Godogen selected skills only.
- Empty-cache Godot import is not byte-identical; only sealed import-cache
  exports are byte-identical. This limitation is recorded in
  `evidence/delivery-fullstack/report.json`.

## Rollback

Keep r4 bundle/archive and historical release untouched. For toolchain/profile
rollback, follow `evidence/toolchain-install/ROLLBACK.md`; private delivery
receipts record LKG restore metadata/hash. For AMBP LKG use
`AMBP/archive/sources-2026.12.21-r3.json` + `AMBP/archive/bundle-2026.12.21-r3/`.
