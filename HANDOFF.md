# CNPGP v0.1.0 — HANDOFF

## Current state

- **Main primary release:** `MAIN_PRIMARY_RELEASED_V0_1_0`, tag/Release `v0.1.0`.
- **Main branch:** `main` (public repository <https://github.com/shw097-team/CNPGP>).
- **Engine version:** `0.1.0`; CLI status `MAIN_PRIMARY_RELEASED_V0_1_0_TEST_ENV_ONLY`.
- **Evidence ceiling:** local structural evidence `TEST_ENV_ONLY`; no host attestation, J5 or formal qualification claimed.
- **AMBP:** r3, `scope_state=OPEN`, PA-ASES Blueprint Compiler bundle digest `0432c2db…6cddd`.

## Read first

1. `README.md` → `RELEASE-v0.1.0.md` → `CLOSEOUT.md`
2. `AMBP/OWNER-AUTHORIZATION-2026-12-21-RELEASE-v0.1.0.md`
3. `verification/ACCEPTANCE.md`, `verification/DOGFOOD-ITER04.md`
4. `AMBP/README.md`, `docs/ARCHITECTURE.md`, `docs/PLUGIN-INSTALL.md`
5. `evidence/dogfood/iter04/summary.json`, `aes-dogfood/README.md`

## Verify locally

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "$PWD\src"
python -B -m cnpgp version
python -B -m pytest -q -p no:cacheprovider
Push-Location games\spectrum-harbor; node --test tests/*.test.mjs; Pop-Location
Push-Location games\neon-tactics; node --test tests/*.test.mjs; Pop-Location
python -B scripts\secret_scan.py --root .
```

For a byte-exact manifest check, export `git archive HEAD` to a clean directory and run:

```powershell
python -B -m cnpgp evidence manifest-verify --manifest <clean>\DELIVERY-MANIFEST.json --root <clean>
```

## Residual HOLD queue

1. AES upstream fix/proposal for B5 CR-16 `goal_bindings`/RoundGuard same-DB bootstrap.
2. Protected host attestation, PA-ASES J5, formal provider admission and independent verifier if formal qualification is desired.
3. Independent unseen-game holdout and human/audio/GPU review if G08/GLOBAL claims are desired.
4. License decision remains with Owner; public source/release authorization does not select OSS terms.
