# R8 AES Full-Stack LOOP — Final Results

- Mission: CNPGP-R8-AES-FULLSTACK-LOOP-2026-12-23; Owner: user; canonical writer: Main (single writer).
- AMBP revision: `2026.12.23-r8`; compiled bundle digest: `04ea206f25d89f4da8fda26b1fc6f93a47d1964edbe6b66e7452ca7ec03db5f6`.
- Requirement/acceptance/DAG: 75 requirements, 95 acceptance cases, 65 DAG tasks, 27 OIRP atoms.
- Real per-case execution: 33/33 U-T upgrade receipts + 95/95 acceptance receipts PASS (`evidence/r8/upgrade/`, `evidence/r8/acceptance/`, raw under `evidence/r8/raw/`).
- Toolchain truth: AES 0.11.0 / AMBP 2026.12.22-r12; AES-CKRS 0.6.0 explicit tree `6ec12a4d...`; Compiler 0.5.0 skill contract + local pa-ases 0.1.0 runtime; FDE Stack 0.4.0 skill contract; CKRS 0.7.0 cache drift recorded as not selected/consumed.
- Remediation closures: R-A1, R-A2, R-A3, R-B1, R-B2, R-B3, R-C1, R-D1, R-D2.
  - R-A1/A3: 128 per-case receipts with argv/cwd/exit/raw SHA-256 (33 U-T + 95 acceptance), no shared template evidence.
  - R-A2: `AMBP/r8/requirement-coverage.tsv` maps all 75 requirements to real cases/tasks, all 65 tasks referenced; 95 oracles equal `AMBP/sources.json` expected.
  - R-B1: 9 SBB decisions validated by `acquisition-decision.schema.json` via jsonschema; honest `technology_state=Selected`.
  - R-B2: versioned registry/lock schemas plus 274 canonical provider records validated by `provider.schema.json`; capability taxonomy backs capability_ids.
  - R-B3: `src/cnpgp/procedural.py` implements `terrain.generate`, `physics.simulate`, `navigation.solve`; 0 DEFER; license coverage 100%; `verify_capability_registry.py` 10/10 RFCC gates.
  - R-C1: 100 lifecycle receipts, 100 unique details, 100 unique evidence-ref tuples, 166 distinct referenced files, recomputed SHA-256.
  - R-D1: checkrun contract has 9 CURRENT_R8 PASS rows + 34 HISTORICAL_SUPERSEDED rows; no current HOLD/NOT_RUN.
  - R-D2: README/AGENTS/HANDOFF/CLOSEOUT/release docs/skills updated to R8 truth; release timestamp anomaly recorded as observation only.
- Verification: pytest 96 passed; Node logic 5/5 and sim 7/7; verify_capability_registry 10/10; verify_full_landing `CNPGP_FULL_LANDING_VERIFIED_LOCAL_R8` ok=true; ambp_full_landing_guard ok=true; cnpgp_domain_guard ok=true; verify_release `RELEASE_VERIFIED_LOCAL_STRUCTURAL` ok=true; secret scan ok=true findings=[].
- Per-WP AES 0.11.0/r12: 9/9 WP complete in `evidence/r8/aes/` (ALLOW + wrong-scope DENY + result receipt each).
- Claim boundary: TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME / local structural; formal_qualification=false; host_authenticity_verified=false.
- Optional nonblocking (not HOLD, not claimed passed): external independent evaluation, J5/host signature, Steam/store/AppID submission, OSS license legal choice, protected CI/ruleset changes.

- Remote readback: `evidence/r8/remote-readback.json` confirms `main = d764d1f598e266cdac9b42a91286d61b3c6b5344` matches the implementation commit; tags v0.1.0..v0.2.2 unchanged.
