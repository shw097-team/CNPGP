# AMBP R8 Handoff — AES Full-Stack Full Remediation

- Revision: `2026.12.23-r8`; previous r7 archived immutably at `AMBP/archive/bundle-2026.12.22-r7/`, `AMBP/archive/sources-2026.12.22-r7.json`, `AMBP/archive/r7-metadata-2026.12.22/`.
- Bundle: `AMBP/bundle/bundle.json` digest `04ea206f25d89f4da8fda26b1fc6f93a47d1964edbe6b66e7452ca7ec03db5f6` compiled by local PA-ASES compiler (Compiler 0.5.0 skill contract + pa-ases 0.1.0 runtime).
- Closed audit findings: R-A1 (per-case U-T real execution receipts), R-A2 (real requirement-case-task traceability and oracle alignment), R-A3 (all 95 acceptance cases executed in R8), R-B1 (9 canonical SBB acquisition decisions), R-B2 (versioned provider/lock schemas + canonical provider records), R-B3 (code-native terrain/physics/navigation capabilities, license coverage 100%, 10/10 RFCC gates), R-C1 (100 unique item-specific lifecycle receipts), R-D1 (checkrun contract historical marking), R-D2 (docs/skills truth cleanup).
- Implemented modules: `src/cnpgp/procedural.py` (`terrain.generate`, `physics.simulate`, `navigation.solve`), `scripts/run_r8_cases.py`, `scripts/build_r8_evidence.py`, `scripts/build_r8_stack.py`, updated canonical validators.
- Evidence roots: `evidence/r8/`, `evidence/lifecycle/`, `evidence/sbb-runtime/`, `evidence/windforge/qa/raw/`.
- Toolchain binding: AES 0.11.0 / AMBP 2026.12.22-r12; AES-CKRS 0.6.0 explicit tree `6ec12a4d...` (0.7.0 cache drift recorded, not consumed); Compiler 0.5.0 skill + pa-ases 0.1.0 runtime; FDE 0.4.0 skill contract.
- Claim ceiling: `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`; no formal qualification, host attestation, J5, independent external evaluation, Steam/store submission, human preference or OSS license choice is claimed.
- External optional items (nonblocking, never HOLD): external independent evaluation, J5/host signature, Steam/store/AppID, OSS license legal choice, protected CI/ruleset changes.
