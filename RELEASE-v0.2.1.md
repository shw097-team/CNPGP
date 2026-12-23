# CNPGP v0.2.1 — Main Primary Release

> **Release status:** `MAIN_PRIMARY_RELEASED_V0_2_1`  
> **Package version:** `0.2.1`  
> **Git tag / GitHub Release:** `v0.2.1`  
> **Historical releases:** `v0.1.0`、`v0.2.0` remain immutable (tags, Releases and assets are not rewritten).  
> **Claim scope:** `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME` / `TEST_ENV_ONLY_LOCAL_STRUCTURAL`; `formal_qualification=false`; `host_authenticity_verified=false`.

## Ownership and promotion authority

The single Owner explicitly authorized this promotion in the current session:
promote the upgraded CNPGP version to main primary, merge it into `main`,
publish tag / GitHub Release `v0.2.1`, push the related test evidence, and
fully restructure the repository homepage `README.md` and `AGENTS.md`.
The written authorization record is
[`AMBP/OWNER-AUTHORIZATION-2026-12-22-RELEASE-v0.2.1.md`](AMBP/OWNER-AUTHORIZATION-2026-12-22-RELEASE-v0.2.1.md).
This is an Owner publication decision, not host attestation, PA-ASES J5,
formal qualification, independent human review or an OSS license choice.

## What is promoted in 0.2.1

- Product identity is now `0.2.1` / `MAIN_PRIMARY_RELEASED_V0_2_1` in the
  Python package, CLI, pyproject metadata, plugin manifests, plugin tree,
  contracts, toolchain lock and release verifiers.
- The release promotes the complete AMBP r7 audit-gap remediation:
  - AMBP `2026.12.22-r7`, `MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`,
    `scope_state=OPEN`, `CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7`; compiled by
    the real PA-ASES Blueprint Compiler 0.4.0 to bundle digest
    `141aac460e89c3ba45fa622554c76d894f41233f4d7849c01ee20f025a1dd159`
    (63 requirements, 83 acceptance cases, 56 DAG tasks, 24 OIRP atoms).
  - The blueprint's PDQS `85/75/80` thresholds are restored and enforced;
    independent A7/B7 reviewers bind the same subject/build digest and report
    conservative weighted `85.20`, domain minimum `82`, critical minimum `84`
    and Hard Gates `15/15 PASS`.
  - Real execution-first QA: 60 criteria plus 15 hard gates are backed by 75
    actual commands with `command / argv / cwd / exit / raw stdout SHA-256`;
    Q11.1–Q11.5 remain preregistered Owner-ruling N/A.
  - Background-only hidden/offscreen Godot 4.8 ANGLE GPU render and real
    WASAPI audio: two art profiles × 24 × 1280×720 frames, audio/animation
    sync skew `0`, input latency mean about `0.18–0.21ms`, mean frame time
    `18.2–18.4ms`, p95 `16.666ms`, about `54fps`, draw calls `271`.
  - 100 lifecycle rows now have item-specific evidence under
    `evidence/lifecycle/<id>.json`; OIRP `unresolved_cr=[]`; requirement,
    acceptance-case, DAG and rubric truth are aligned to r7.
  - Original game and asset closure: six original GLB assets × two LODs,
    Windforge Expedition, Spectrum Harbor, Neon Tactics and Frost Lantern
    sealed holdout; GUT `10/10` (313 asserts) and gameplay `40/40`.
- `README.md` and `AGENTS.md` were rebuilt around the v0.2.1 current state,
  authority order, background-only execution policy, non-blocking Owner
  ruling, install paths, verification commands, release artifacts and
  compatibility boundaries.
- `docs/PLUGIN-INSTALL.md`, `GOAL.md`, `PLAN.md`, `TASKS.md`, `HANDOFF.md`
  and `LICENSE-PENDING.md` reflect the v0.2.1 release while retaining prior
  releases as historical records.
- Historical `v0.1.0` / `v0.2.0` tags, GitHub Releases, assets and AMBP
  r4/r5/r6 archives remain unchanged.

## Artifacts

- `dist/wheel/cnpgp-0.2.1-py3-none-any.whl`
- `dist/cnpgp-0.2.1-plugin.zip`
- `dist/cnpgp-0.2.1-full.zip`
- `dist/SHA256SUMS.txt`
- `dist/ARTIFACTS.json`
- `DELIVERY-MANIFEST.json`

The full ZIP excludes `.git`, `.toolchain`, `.tmp`, `.godot`, caches, build
intermediates, `dist`, `plugin-dist` and release evidence directories.
External binaries remain only under ignored `.toolchain/` paths and are not
included in release assets. Historical dist files for `0.1.0` and `0.2.0`
remain present for provenance.

## Verification summary

All new verification is background/headless; no foreground Godot window or
physical mouse/keyboard input was used.

| Check | Result | Evidence |
|---|---|---|
| Source/Python tests | 83 passed (`pytest -q -rs -p no:cacheprovider`) | `evidence/release-v0.2.1/pytest.txt` |
| R1 Spectrum Harbor / R2 Neon Tactics Node tests | 5/5 / 7/7 PASS | `evidence/release-v0.2.1/node-r1.txt`, `node-r2.txt` |
| AMBP upgrade verifier | PASS (`STRUCTURAL_OK_NOT_FORMAL`) | `evidence/release-v0.2.1/ambp-verification.json` |
| Full-landing verifier | PASS (`CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7`) | `evidence/release-v0.2.1/full-landing-verification.json` |
| Toolchain adjudication verifier | PASS | `evidence/release-v0.2.1/toolchain-adjudication-verification.json` |
| Toolchain lock/profile/update bindings | `toolchain_bindings=true`；engine source-tree digest、lock raw SHA-256、active-profile SHA-256 與 `version_rebind` 一致 | `evidence/release-v0.2.1/release-verification.json` |
| Full-stack structural verifier | `FULLSTACK_LOCAL_VERIFIED_COMPLETE`, `completion=true` | `evidence/release-v0.2.1/fullstack-verification.json` |
| Release artifact/manifest verifier | `RELEASE_VERIFIED_LOCAL_STRUCTURAL`, `errors=[]` | `evidence/release-v0.2.1/release-verification.json` |
| Clean wheel / plugin readback | version `0.2.1`, release status `MAIN_PRIMARY_RELEASED_V0_2_1` | `evidence/release-v0.2.1/wheel-version-readback.json`, `plugin-version-readback.json` |
| Private install + LKG rollback | real v0.1.0 baseline → v0.2.1 candidate → rollback verified | `evidence/release-v0.2.1/install-*.json`, `lkg-rollback.json` |
| Secret scan | 0 findings (high-confidence bounded scan) | `evidence/release-v0.2.1/secret-scan.json` |
| GUT / gameplay regression | GUT `10/10` (313 asserts), gameplay `40/40` | `evidence/release-v0.2.1/gut.log`, `gameplay-cases-results.json` (inherited from r7 final regression) |
| Remote publication readback | main / tag / Release / 6 assets verified | `evidence/release-v0.2.1/remote-readback.json` (post-tag evidence commit) |

## Version and provenance notes

- CNPGP AMBP remains `2026.12.22-r7` (`scope_state=OPEN`); the compiled r7
  bundle digest is
  `141aac460e89c3ba45fa622554c76d894f41233f4d7849c01ee20f025a1dd159`.
  r4/r5/r6 are preserved under `AMBP/archive/` as history, not current.
- Current stack: AES `0.9.0` / AMBP `2026.12.21-r10`, AES-CKRS `0.6.0`
  matching tree, PA-ASES Blueprint Compiler `0.4.0`, FDE Stack `0.2.0`.
- `stack/toolchain.lock.json` binds the current `cnpgp-local-engine` digest
  to the `0.2.1` source tree; `profiles/production/godot-hybrid-3d-active.json`
  and `evidence/toolchain-install/lock-profile-update.json` are synchronized.
  Historical tool-install receipts remain historical rather than being
  rewritten as a new installation event.
- Historical evidence fixtures under `evidence/` keep their recorded
  versions; current release identity is established by fresh 0.2.1 source
  readbacks, tests and release verification.
- `godogen_assets` remains `DO_NOT_INSTALL_GATED_OFF`. External tool binaries
  are not committed.

## Boundaries and non-blocking Owner ruling

- Evidence is local `TEST_ENV_ONLY`; it is not host attestation, PA-ASES J5,
  formal qualification, human preference validation, Steam/store readiness
  or protected CI evidence.
- Workspace rights remain `LicenseRef-CNPGP-Proprietary-Pending` (all rights
  reserved); no OSS license is selected.
- Automated checks do not alter repository rules, branch protection,
  required checks or historical published releases.
- External independent evaluation, host/J5 signatures, license selection and
  store submission remain optional non-blocking Owner/external decisions and
  are not claimed here.

## Rollback

- Product rollback: use historical tag `v0.2.0` or `v0.1.0` and their
  immutable Release assets.
- Private delivery rollback receipt: `evidence/release-v0.2.1/lkg-rollback.json`.
- AMBP rollback: `AMBP/archive/sources-2026.12.21-r6.json` +
  `AMBP/archive/bundle-2026.12.21-r6/` (or earlier archived revisions).
- Toolchain rollback: `evidence/toolchain-install/ROLLBACK.md`.

## Post-release amendment (2026-12-22 main)

The v0.2.1 tag/Release assets remain immutable at the published snapshot (pre-amendment r7 bundle digest `141aac460e89c3ba45fa622554c76d894f41233f4d7849c01ee20f025a1dd159`).  A post-release audit-loop repair fixed stale glossary/host/non-goal text in `AMBP/sources.json`, recompiled with the real Compiler 0.4.0, and current main now carries AMBP r7 bundle digest `393f3241096759ae797e721c9e51bdd13114408d2cd526632aef7d3344bd5b50`.  See `research/audit-v021-2026-12-22/AUDIT-REPORT.md` and `evidence/loops/2026-12-22-aes-fullstack-loop-v021/`.


## R8 Amendment Note

The verifier outputs in the v0.2.1 table above are the original local evidence files at that snapshot; the actual current `evidence/ambp-verification.json`/`evidence/fullstack-verification.json` paths were later advanced by r7 and now by r8. Current truth is AMBP `2026.12.23-r8` (`CNPGP_FULL_LANDING_VERIFIED_LOCAL_R8`, bundle `04ea206f25d89f4da8fda26b1fc6f93a47d1964edbe6b66e7452ca7ec03db5f6`); see `docs/CURRENT-TRUTH-INDEX.md`. The GitHub Release API readback observed `created_at` about 26 minutes later than `published_at`; that upstream anomaly is recorded as an observation, not falsified or edited. Tags/release assets remain immutable.
