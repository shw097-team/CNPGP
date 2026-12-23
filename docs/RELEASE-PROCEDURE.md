# CNPGP Release Procedure — Current (AMBP R8)

## Current truth
- AMBP revision: `2026.12.23-r8`; compiled bundle digest recorded in `AMBP/bundle/bundle.json` and `evidence/r8/compile-raw.json`.
- Toolchain binding: AES 0.11.0 / AMBP 2026.12.22-r12, AES-CKRS 0.6.0 explicit, Blueprint Compiler 0.5.0 skill contract + local pa-ases 0.1.0 runtime, FDE Stack 0.4.0 skill contract. CKRS 0.7.0 cache drift is recorded as not selected/consumed.
- Product release remains `CNPGP 0.2.2` / `MAIN_PRIMARY_RELEASED_V0_2_2`; tags `v0.1.0`, `v0.2.0`, `v0.2.1`, `v0.2.2` and their release assets are immutable and must never be moved or rewritten.

## Procedure
1. Run `python -B scripts/build_r8_stack.py` and `python -B scripts/full_landing_runtime.py build-sbb`.
2. Rebuild evidence with `python -B scripts/build_r8_evidence.py`; run cases with `python -B scripts/run_r8_cases.py --all`.
3. Compile AMBP with the real local PA-ASES compiler: `python -B -m pa_ases compile --sources AMBP/sources.json --out AMBP/bundle`.
4. Run fail-closed verifiers: `scripts/verify_capability_registry.py`, `scripts/verify_full_landing.py`, `scripts/ambp_full_landing_guard.py`, `scripts/cnpgp_domain_guard.py`, `scripts/verify_release.py`, `scripts/secret_scan.py`.
5. Rebuild `DELIVERY-MANIFEST.json`, commit, push `main` with the Owner-authorized credential kept out of argv/logs/repo, and verify remote readback.

## Protected CI / external optional
Protected CI, repository rulesets, required checks, host attestation/J5, external independent evaluation, Steam/store submission/AppID and OSS license legal choice are OPTIONAL_NONBLOCKING Owner/external items. They are not HOLDs, not blockers, and are not claimed as completed by local verification.
