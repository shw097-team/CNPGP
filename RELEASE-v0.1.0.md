# CNPGP v0.1.0 — Main Primary Release

> **Release status:** `MAIN_PRIMARY_RELEASED_V0_1_0`  
> **Release date:** 2026-12-21  
> **Repository:** <https://github.com/shw097-team/CNPGP>  
> **Git tag / GitHub Release:** `v0.1.0`  
> **Main integration:** Owner-authorized release commit merged and pushed to `main`.

## Owner authorization

Owner explicitly authorized promotion, publication and main integration in the current task:

> 「把目前最新版的 CNPGP 升格為主用，並發布+併入 MAIN」

This decision promotes CNPGP `0.1.0` to main-primary release under the existing public repository. It does not fabricate protected host attestation, PA-ASES J5, formal qualification, independent human review, or an OSS license.

## What is included

- **Game-neutral engine** `src/cnpgp/`: preflight, canonical/path safety, deterministic procedural assets, B0–B6 triage, immutable checkpoints, RCA/admission, whole-bundle switch/reconcile/resume/rollback, verified experience, evidence exact-set/manifest, and holdout promotion gate.
- **8 capability Skills** under `skills/`, plugin manifests, installable plugin ZIP and Python wheel.
- **Real PA-ASES Blueprint Compiler AMBP** `2026.12.21-r3`, `scope_state=OPEN`, digest `0432c2dbf1f8e30d9cfcf75d1792d04257a5c2e3fcd40f61dfc861e8fa66cddd`.
- **Two heterogeneous original reference games**:
  - `games/spectrum-harbor/` — complete 2D lantern puzzle journey.
  - `games/neon-tactics/` — original 2.5D tactical auto-battler.
- **AES DOGFOOD evidence**: M1, grants, effects, round drills, natural B3 resume/rollback binding DOGFOOD, two rejected candidates, rollback, final verifier acceptance, same-goal resume and EXPERIENCE authorization.
- **Delivery artifacts** under `dist/` with SHA-256 sums and relative-path delivery manifest.

## Release validation summary

| Check | Result |
|---|---|
| Python suite | **54 passed** |
| R1 Spectrum Harbor Node | **5 passed** |
| R2 Neon Tactics Node | **7 passed** |
| Microsoft Edge CDP E2E | **PASS**, 15 screenshots, console/runtime/HTTP errors **0** |
| Natural B3 DOGFOOD | **VERIFIED_LOCAL** by fresh read-only verifier `Carver`; rollback/switch/resume receipts consistent |
| Holdout gate | local primary 0→1 `PROMOTE_ALLOWED`; injected regression → `HOLDOUT_REGRESSION` reject |
| Clean archive manifest | verified under `MANIFEST_VERIFIED_STRUCTURAL` before release packaging |
| Secret scan | 0 findings |
| AMBP | real PA compiler r3, `scope_state=OPEN` |

## Release artifacts

- `dist/wheel/cnpgp-0.1.0-py3-none-any.whl`
- `dist/cnpgp-0.1.0-plugin.zip`
- `dist/cnpgp-0.1.0-full.zip`
- `dist/SHA256SUMS.txt`, `dist/ARTIFACTS.json`
- `DELIVERY-MANIFEST.json`

GitHub Release attachments mirror the same artifacts. Pin by tag `v0.1.0` or by SHA-256 in `dist/SHA256SUMS.txt`.

## Remaining declared boundaries

- Release evidence remains **`TEST_ENV_ONLY_LOCAL_STRUCTURAL`**; `host_authenticity_verified=false`, PA-ASES J5 pending, formal qualification `NOT_ACHIEVED`.
- AES B5 CR-16 (`GOAL_KEY_CONFLICT` single-DB seam) remains HOLD; AES upstream was not modified.
- Independent unseen-game holdout, independent human playtest/audio review, and target-GPU certification are not claimed.
- Local state files are unsigned self-digest records; simultaneous arbitrary root rewrite of journal+pointer+checkpoint+bundle needs an external host anchor and remains out of local guarantee.
- License remains `LicenseRef-CNPGP-Proprietary-Pending`; this authorized release does not select an OSS license.

## Rollback

Use `evidence/delivery/restore-instructions.md`, `scripts/install_private.py`, and the immutable tag/release history. Do not rewrite tags or historical receipts.

## Post-release audit addendum (2026-12-21)

CKRS 最終 session audit 已對上方 release-time 的 "Natural B3 DOGFOOD" 措辭作分類校正：iteration 4 是 **CNPGP self-hardening / RCA**（有真實功能修補），不是嚴格來源定義下的完整 game-production DOGFOOD；後者為 `NATURAL_GAME_DOGFOOD_NOT_OBSERVED`。此 addendum 不改變 `v0.1.0` tag、Release assets 或證據 hash；詳見 [`docs/SESSION-AUDIT-2026-12-21.md`](docs/SESSION-AUDIT-2026-12-21.md)。
