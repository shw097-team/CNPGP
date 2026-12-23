# CNPGP v0.2.2 — Main Primary Release

> **Release status:** `MAIN_PRIMARY_RELEASED_V0_2_2`
> **Package version:** `0.2.2`
> **Git tag / GitHub Release:** `v0.2.2`
> **Historical releases:** `v0.1.0`、`v0.2.0`、`v0.2.1` remain immutable (tags, Releases and assets are not rewritten).
> **Claim scope:** `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME` / `TEST_ENV_ONLY_LOCAL_STRUCTURAL`; `formal_qualification=false`; `host_authenticity_verified=false`.

## What is promoted in 0.2.2

`0.2.2` promotes the 2026-12-22 AES-fullstack audit-loop repair on top of
`0.2.1` into the Main Primary release:

- **Truth repair (D1–D11)**: `AMBP/MASTER-BLUEPRINT.md` and `AMBP/README.md`
  rewritten to r7/v0.2.2 truth (no stale r6 digest, no 75/65/70 downgrade,
  no duplicate addendum, R01–R63 traceability); `AMBP/sources.json` stale
  glossary (`SBB PLANNED runtime`, `Windforge only contract`), R22 historical
  pin note, DAG `(future implementation)` markers, stale non-goals/hosts
  fixed and genuinely recompiled with PA-ASES Compiler 0.4.0.
  Current AMBP r7 bundle digest:
  `393f3241096759ae797e721c9e51bdd13114408d2cd526632aef7d3344bd5b50`.
- **Historical immutability restored**: `dist/cnpgp-0.2.0-*` bytes restored
  from tag `v0.2.0` (full 21,870,000 / plugin 1,023,318 / wheel 45,944);
  `dist/*0.1.0*`, `dist/*0.2.0*`, `dist/*0.2.1*` preserved and historical
  tags/Releases untouched.
- **GPCR capability layer**: `stack/capability-registry.json` (23 capabilities:
  REUSE 4 / ADAPT 16 / DEFER 3), `contracts/domain/capability-registry.schema.json`,
  `scripts/verify_capability_registry.py`, `tests/test_capability_registry.py`
  (7 tests incl. negative cases), `stack/provider-identity-crosswalk.json`
  (7 mappings + 9 exact + 1 internal covering all 17 lock providers).
  RFCC gates 9/10 PASS; `license_coverage` 63.64% recorded as gap.
- **Current truth alignment**: `AMBP/machine/machine_summary.json`
  (`open_cr=[]`, `cnpgp=0.2.2`, Godot active local-smoke, product hold false,
  release authorized true), `AMBP/OIRP-ATOMS.jsonl` (7 statuses ->
  `RESOLVED_PROVENANCE_R7` with `historical_status`), requirement-coverage
  atom ids rebuilt from real OIRP mapping (42/63 mapped, 21 historical),
  `semantic-audit` latency 0.195 with basis, r7 metadata kinds/refs.
- **Review remediation**: 4 blocking issues from fresh review (manifest not
  rebuilt, old digest in HANDOFF, control-char corruption, machine_summary
  authority) fixed; `verify_release.py` `checks.delivery_manifest` now driven
  by real verification result.
- **All v0.2.1 construction retained**: AMBP r7 (63 requirements, 83
  acceptance cases, 56 DAG tasks, 24 OIRP atoms); PDQS 85/75/80 enforced,
  conservative weighted 85.20, domain min 82, critical min 84, HG 15/15 PASS,
  75 real command records; background-only ANGLE GPU render + WASAPI audio
  (2 profiles x 24 frames, sync skew 0, input latency 0.178/0.212ms,
  draw_calls_max 271); 100 lifecycle item-specific receipts; 9/9 per-WP
  AES E2E; 9 wp SBB runtime; Windforge action-workshop loop; gameplay 40/40;
  GUT 10/10 (313 asserts); Node R1 5/5, R2 7/7; pytest 90 passed.
- **README.md / AGENTS.md fully rebuilt** for the v0.2.2 release, truth,
  architecture, capability layer, commands, known residuals and boundaries.

## Artifacts

- `dist/wheel/cnpgp-0.2.2-py3-none-any.whl`
- `dist/cnpgp-0.2.2-plugin.zip`
- `dist/cnpgp-0.2.2-full.zip`
- `dist/SHA256SUMS.txt`
- `dist/ARTIFACTS.json`
- `DELIVERY-MANIFEST.json`

## Verification summary

| Check | Result | Evidence |
|---|---|---|
| pytest | 90 passed | `evidence/release-v0.2.2/pytest.txt` |
| Node R1 / R2 | 5/5 / 7/7 PASS | `evidence/release-v0.2.2/node-r1.txt`, `node-r2.txt` |
| full landing verifier | `CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7` | `evidence/release-v0.2.2/full-landing-verification.json` |
| capability registry verifier | `CAPABILITY_REGISTRY_STRUCTURAL_OK` (gates 9/10) | `evidence/release-v0.2.2/capability-registry.json` |
| toolchain adjudication | PASS | `evidence/release-v0.2.2/toolchain-adjudication-verification.json` |
| release verifier | `RELEASE_VERIFIED_LOCAL_STRUCTURAL` | `evidence/release-v0.2.2/release-verification.json` |
| wheel / plugin readback | version `0.2.2`, `MAIN_PRIMARY_RELEASED_V0_2_2` | `evidence/release-v0.2.2/wheel-version-readback.json`, `plugin-version-readback.json` |
| secret scan | 0 findings | `evidence/release-v0.2.2/secret-scan.json` |
| remote readback | main / tag / Release / 6 assets verified | `evidence/release-v0.2.2/remote-readback.json` |

## Known residuals (OPEN_BLOCKING/RECORDED, not overclaimed)

See `research/audit-v021-2026-12-22/findings.json`: R-A1 (33 U-T no
independent raw), R-A2 (case/task traceability templated), R-A3 (64/83
acceptance historical baseline), R-B1 (SBB decisions not domain-schema-valid),
R-B2 (provider schema unused), R-B3 (license coverage 63.64%, 3 DEFER),
R-C1 (lifecycle templated), R-D1 (checkrun_contract old HOLD rows), R-D2
(docs/timestamp/skills residuals). These do not block local v0.2.2 delivery
but must not be described as full global completion or formal qualification.

## Boundaries

- Local `TEST_ENV_ONLY` only; no host attestation, PA-ASES J5, formal
  qualification, human preference, Steam/store readiness or protected CI
  claim.
- Workspace rights remain `LicenseRef-CNPGP-Proprietary-Pending` (all rights
  reserved).
- Historical `v0.1.0` / `v0.2.0` / `v0.2.1` tags, Releases, assets and
  `AMBP/archive/` r4/r5/r6 remain immutable.

## Rollback

- Product rollback: historical tags/Releases `v0.2.1`, `v0.2.0`, `v0.1.0`.
- AMBP rollback: `AMBP/archive/sources-2026.12.21-r6.json` +
  `AMBP/archive/bundle-2026.12.21-r6/`.
- Toolchain rollback: `evidence/toolchain-install/ROLLBACK.md`.


## R8 Amendment Note

Current main after the R8 AES full-stack loop is AMBP `2026.12.23-r8` (`CNPGP_FULL_LANDING_VERIFIED_LOCAL_R8`, bundle `04ea206f25d89f4da8fda26b1fc6f93a47d1964edbe6b66e7452ca7ec03db5f6`, 75 requirements / 95 acceptance cases / 65 DAG tasks). Product version and tag `v0.2.2` remain immutable; see `docs/CURRENT-TRUTH-INDEX.md` and `verification/AMBP-R8-ACCEPTANCE.md`.
