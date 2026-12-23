# AMBP R8 Upgrade Notes — AES Full-Stack Remediation

- Revision `2026.12.23-r8`; compiled bundle `04ea206f25d89f4da8fda26b1fc6f93a47d1964edbe6b66e7452ca7ec03db5f6`.
- Code: `src/cnpgp/procedural.py` implements terrain/physics/navigation; `scripts/run_r8_cases.py` executes 33 U-T + 95 acceptance cases with per-case raw; `scripts/build_r8_evidence.py` generates procedural and 100 unique lifecycle receipts; `scripts/build_r8_stack.py` generates canonical provider records and closes capability gaps; `src/cnpgp/full_landing.py` now uses real jsonschema validation for acquisition decisions.
- Verifiers: `scripts/verify_full_landing.py` upgraded to R8 exact-set, per-case raw hash recomputation, lifecycle uniqueness/hash recomputation, real traceability, stack binding truth and capability 10/10 gates; `scripts/verify_capability_registry.py` fails closed unless all 10 gates pass.
- Docs/skills: current entry points updated; release v0.2.1/v0.2.2 docs amended with R8 current truth and observed GitHub API timestamp anomaly note without altering tags/assets.
