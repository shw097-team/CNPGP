# CNPGP v0.2.0 — Main Primary Release

> **Release status:** `MAIN_PRIMARY_RELEASED_V0_2_0`  
> **Package version:** `0.2.0`  
> **Git tag / GitHub Release:** `v0.2.0`  
> **Historical release:** `v0.1.0` remains immutable (tag, Release and assets are not rewritten).  
> **Claim scope:** `TEST_ENV_ONLY_LOCAL_STRUCTURAL`; `formal_qualification=false`; `host_authenticity_verified=false`.

## Ownership and promotion authority

The single Owner authorized this promotion in this session: promote the upgraded
CNPGP version to main primary, integrate it on `main`, publish tag/GitHub
Release `v0.2.0`, push test evidence, and fully restructure the repository
homepage `README.md` and `AGENTS.md`. The written authorization record is
[`AMBP/OWNER-AUTHORIZATION-2026-12-21-RELEASE-v0.2.0.md`](AMBP/OWNER-AUTHORIZATION-2026-12-21-RELEASE-v0.2.0.md).
This is an Owner publication decision, not a host attestation, PA-ASES J5,
formal qualification or independent human review.

## What is promoted in 0.2.0

- Product identity is now `0.2.0` / `MAIN_PRIMARY_RELEASED_V0_2_0` in the
  Python package, CLI, pyproject metadata, plugin manifests and plugin tree.
- The game-neutral core, eight skills, compiled AMBP r4 construction baseline,
  isolated toolchain/supply-chain receipts, original 3D AAF assets, Windforge
  Expedition vertical slice, PDQS/HG/AD-VQA local QA, private Windows delivery
  with distinct LKG rollback, natural RCA, old-game regression and Frost
  Lantern holdout are released together as one main-primary package.
- `README.md` and `AGENTS.md` were rebuilt around the current full-stack state,
  authority order, background-only execution policy, non-blocking Owner ruling,
  install paths, verification commands, release artifacts and compatibility
  boundaries.
- `docs/PLUGIN-INSTALL.md` and `LICENSE-PENDING.md` were updated for v0.2.0.
- Historical v0.1.0 files, tag, GitHub Release and assets remain untouched.

## Artifacts

- `dist/wheel/cnpgp-0.2.0-py3-none-any.whl`
- `dist/cnpgp-0.2.0-plugin.zip`
- `dist/cnpgp-0.2.0-full.zip`
- `dist/SHA256SUMS.txt`
- `dist/ARTIFACTS.json`
- `DELIVERY-MANIFEST.json`

The full ZIP excludes `.git`, `.toolchain`, `.tmp`, `.godot`, caches, build
intermediates, `dist` and `plugin-dist`. External binaries remain only under
ignored `.toolchain/` paths and are not included in release assets.

## Verification summary

All new verification is background/headless; no foreground Godot window or
physical mouse/keyboard input was used.

| Check | Result | Evidence |
|---|---|---|
| Source/Python tests | 95 passed (`pytest -q -rs -p no:cacheprovider`) | `evidence/release-v0.2.0/pytest.txt` |
| R1 Spectrum Harbor / R2 Neon Tactics Node tests | 5/5 / 7/7 PASS | `evidence/release-v0.2.0/node-r1.txt`, `node-r2.txt` |
| AMBP r4 structural verifier | PASS (`STRUCTURAL_OK_NOT_FORMAL`, errors=[]) | `evidence/release-v0.2.0/ambp-verification.json` |
| Toolchain adjudication verifier | PASS | `evidence/release-v0.2.0/toolchain-adjudication-verification.json` |
| Full-stack structural verifier | `FULLSTACK_LOCAL_VERIFIED_COMPLETE`, completion=true | `evidence/release-v0.2.0/fullstack-verification.json` |
| Release artifact/manifest verifier | `RELEASE_VERIFIED_LOCAL_STRUCTURAL`, errors=[] | `evidence/release-v0.2.0/release-verification.json` |
| Clean wheel / plugin CLI readback | version `0.2.0`, release status `MAIN_PRIMARY_RELEASED_V0_2_0` | `evidence/release-v0.2.0/wheel-version-readback.json`, `plugin-version-readback.json` |
| Private install + LKG rollback | baseline v0.1.0 → candidate v0.2.0 → rollback v0.1.0 verified | `evidence/release-v0.2.0/install-*.json`, `lkg-rollback.json` |
| Secret scan | 0 findings (high-confidence bounded scan) | `evidence/release-v0.2.0/secret-scan.json` |
| Frozen holdout | Frost Lantern 5/5 + manifest verify | `evidence/release-v0.2.0/frost-lantern-holdout.json` |
| Remote publication readback | main/tag/Release/assets verified after push | `evidence/release-v0.2.0/remote-readback.json` (post-tag evidence commit) |

## Version and provenance notes

- CNPGP AMBP remains `2026.12.21-r4` (`scope_state=OPEN`); bundle digest
  `e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e` is unchanged.
  Its compiled provenance is Compiler 0.3.5 / legacy AES 0.6.0-r7 compatibility.
- This promotion and verification session used the mounted new stack:
  AES `0.7.0` (AMBP `2026.12.21-r8`), AES-CKRS `0.6.0`, PA-ASES Blueprint
  Compiler `0.4.0`, PA-ASES FDE Stack `0.2.0`.
- `stack/toolchain.lock.json` keeps historical r4 compatibility pins while
  updating the current `cnpgp-local-engine` digest to the 0.2.0 source tree.
  `evidence/toolchain-install/result.json` and tool smoke raw results are not
  rewritten; `evidence/toolchain-install/lock-profile-update.json` records a
  `version_rebind` binding the historical 0.1.0 installation receipt to the
  current 0.2.0 source tree.
- Historical tool smoke fixtures and local supply-chain sample documents under
  `evidence/supply-chain/` retain their v0.1.0 fixture text and inventory
  hashes; they are not rewritten as 0.2.0 release metadata. The v0.2.0 release
  identity is validated by fresh tests, readbacks and release verification.
- `godogen_assets` remains `DO_NOT_INSTALL_GATED_OFF`. External tool binaries
  are not committed.

## Boundaries and non-blocking Owner ruling

- Evidence is local structural `TEST_ENV_ONLY`; not host attestation, J5,
  formal qualification, human preference validation or store readiness.
- Workspace rights remain `LicenseRef-CNPGP-Proprietary-Pending`.
- Automated checks do not alter repository rules, branch protection, required
  checks or the published historical release.
- External independent evaluation is not required for this personal/community
  build. J5/host signature, license changes and store submission remain
  optional non-blocking items and are not to be repeated as blockers.

## Rollback

- Product rollback: use historical tag `v0.1.0` / Release assets (immutable).
- Private delivery rollback receipt: `evidence/release-v0.2.0/lkg-rollback.json`.
- AMBP rollback: `AMBP/archive/sources-2026.12.21-r3.json` +
  `AMBP/archive/bundle-2026.12.21-r3/`.
- Toolchain rollback: `evidence/toolchain-install/ROLLBACK.md`.
