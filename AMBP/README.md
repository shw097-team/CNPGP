# CNPGP AMBP — 2026.12.23-r8 AES Full-Stack Full Remediation

`AMBP/sources.json` is the R8 single compilation input; `AMBP/bundle/` is the real output of the local PA-ASES Blueprint Compiler (0.5.0 skill contract + pa-ases 0.1.0 runtime; do not hand-edit). r4/r5/r6/r7 sources, bundles, OIRP, machine, current and contracts are archived immutably under `AMBP/archive/`.

## Current status (single entry)
- **Revision:** `2026.12.23-r8`
- **Verification status:** `CNPGP_FULL_LANDING_VERIFIED_LOCAL_R8` (`TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`)
- **Status:** `MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`; `scope_state=OPEN`
- **Product release:** `CNPGP 0.2.2` / `MAIN_PRIMARY_RELEASED_V0_2_2`; tags `v0.1.0`..`v0.2.2` immutable
- **Bundle digest:** `04ea206f25d89f4da8fda26b1fc6f93a47d1964edbe6b66e7452ca7ec03db5f6`
- **Bound stack:** AES 0.11.0 / AMBP 2026.12.22-r12; AES-CKRS 0.6.0 explicit tree `6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1`; Blueprint Compiler 0.5.0 skill contract + local pa-ases 0.1.0 runtime; FDE Stack 0.4.0 skill contract. CKRS 0.7.0 cache drift recorded as not selected/consumed.
- **History:** r7 `393f3241...5b50`; r6 `e14fa245...ef29a`; r5 `5869006a...3018`; r4 `e7494047...814e` all immutable.
- **Residual core gaps:** none (R-A1..R-D2 closed). **External optional nonblocking:** independent external evaluation, J5/host signature, Steam/store submission, OSS license choice, protected CI/ruleset changes — not HOLDs, not claimed passed.

## Single entry points
1. `AMBP/OWNER-AUTHORIZATION-2026-12-23-AMBP-R8.md` — R8 Owner authorization.
2. `AMBP/MASTER-BLUEPRINT.md` — R8 blueprint, R01-R75, remediation and evidence index.
3. `AMBP/current/current-status.json` and `AMBP/current/*.tsv` — derived current truth.
4. `AMBP/r8/requirement-coverage.tsv`, `AMBP/r8/acceptance-cases.tsv`, `AMBP/r8/semantic-audit.json`, `AMBP/r8/stack-binding.json`.
5. `AMBP/r8/per-wp-aes-e2e.json` — AES 0.11.0/r12 per-WP receipts in `evidence/r8/aes/`.
6. `evidence/r8/` — per-case acceptance/U-T raw receipts, procedural capability receipts, compile/AES/doctor receipts.
7. `AMBP/HANDOFF-AMBP-R8.md`, `verification/AMBP-R8-ACCEPTANCE.md`, `docs/CURRENT-TRUTH-INDEX.md`.

8. `AMBP/TOOLCHAIN-INSTALLATION-ADJUDICATION.md` and `TG-INSTALL-01` receipts remain historical/local toolchain provenance.
