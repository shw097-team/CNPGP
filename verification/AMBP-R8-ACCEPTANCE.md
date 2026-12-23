# AMBP R8 Acceptance — CNPGP_FULL_LANDING_VERIFIED_LOCAL_R8

- Revision: `2026.12.23-r8`
- Status: `CNPGP_FULL_LANDING_VERIFIED_LOCAL_R8`
- Claim scope: `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`
- Formal qualification: false; host authenticity verified: false.

## Acceptance basis
- All 23 GPCR capabilities resolved (0 DEFER); `verify_capability_registry.py` returns 10/10 RFCC gates and 100% referenced-provider license coverage.
- Requirements: 75 (R01-R63 plus R64-R75) with real case/task/evidence traceability and oracle equality to `AMBP/sources.json`.
- Acceptance cases: 95 (original 83 plus R8-AC-01..12), each executed in R8 with per-case receipt `evidence/r8/acceptance/<id>.json` and raw stdout/stderr hashes.
- Upgrade cases: 33 U-T, each with per-case receipt `evidence/r8/upgrade/U-Txx.json` and raw stdout/stderr hashes.
- Lifecycle: 100 item-specific receipts with 100 unique details/ref tuples and recomputable SHA-256 maps.
- SBB: 9 canonical acquisition decisions validated by `contracts/domain/acquisition-decision.schema.json` via jsonschema; honest `Selected` state.
- Provider stack: versioned registry/lock schemas validated; 274 canonical provider records valid under `provider.schema.json`.
- Historical immutability: r4/r5/r6/r7 archives and tags `v0.1.0`..`v0.2.2` unchanged.
- Optional nonblocking external items are listed in `AMBP/r8/semantic-audit.json`; no HOLD.

## Verification command
`python -B scripts/verify_full_landing.py --out evidence/r8/full-landing-verification.json`
