# Full-Stack Loop Implementation Notes (2026-12-21)

> **Status:** `FULLSTACK_LOCAL_VERIFIED_COMPLETE` (`completion=true`). All
> L00–L10 nodes verified; see `verification/FULLSTACK-2026-12-21.md`.

## What Changed

- Ignored isolated toolchain root `.toolchain/` (pinned Godot 4.8-stable,
  matching Windows export templates, Blender 5.3.1, Khronos glTF Validator
  2.0.0-dev.3.10, GUT 9.6.1, Godot Agent Kit 0.2.0, FFmpeg 8.1 full build,
  Pillow 13.0.0, Trimesh 5.2.5 + NumPy 2.4.6, Godogen selected skills commit
  `07eaa1d11e82dc15bfdee1fcda994ec09cb6d965`).
- `scripts/toolchain_smoke.py` runs real local positive/negative smokes from
  `.toolchain/installed/` and writes `evidence/toolchain-install/result.json`
  plus raw logs. It never downloads/installs in the smoke pass.
- `scripts/apply_toolchain_install_result.py` adds 10 local-smoke provider
  entries to `stack/toolchain.lock.json` and writes
  `profiles/production/godot-hybrid-3d-active.json` without overwriting the r4
  baseline profile/adjudication.
- `generators/recipes/windforge-aaf3d-v1.json` + Blender generator create
  deterministic original low-poly GLBs and `.lod1` variants:
  `windforge_scout`, `cinder_hound`, `slag_sentry`, `mire_colossus`,
  `aether_crystal`, `forge_gate`.
- `generators/windforge/audio_generator.py` synthesizes six original WAVs.
- `scripts/build_aaf3d.py` runs Blender cleanly, Khronos validation, Trimesh
  inspection, Pillow palette/alpha + malformed-image negative, writes the
  frozen-hash manifest and evidence report.
- `games/windforge-expedition/` is a Godot 4.8 original vertical slice. Core
  fixed-step state (`scripts/core/game_state.gd`) is separate from
  presentation/input/audio/save (`scripts/main.gd`), with GUT tests under
  `tests/`. It includes title/tutorial, two enemy archetypes, three upgrades,
  boss/end, death/retry, F5/F9 save/load, corrupt-save rejection, and HUD.
- `scripts/run_windforge_journey.py` launches only `--headless` Godot, installs
  Agent Kit bridge into a temp copy, connects loopback TCP, injects
  `InputEventKey` via real runtime input path, and verifies full journey,
  save/load, corrupt save, and death/retry.
- `scripts/deliver_windforge.py` seals one Godot import cache, exports two
  fresh project copies with pinned templates, runs exported exe `--headless`,
  and performs private install/LKG rollback; artifact binaries stay under
  ignored `.toolchain/delivery/`, receipts/hashes under
  `evidence/delivery-fullstack/`.
- `scripts/verify_fullstack.py` + `tests/test_fullstack.py` fail closed on
  missing/tampered evidence, wrong lock digest, LOD/hash mismatch, foreground
  use in background-only claims, non-reproducible delivery, formal overclaim
  and cyclic plan DAG.
- `scripts/toolchain_smoke.py` now also installs/smokes OSV-Scanner, REUSE,
  SPDX tools, CycloneDX-bom and SLSA verifier in `.toolchain/installed/`,
  generates `evidence/supply-chain/` SBOM/validation outputs and records
  `TG-INSTALL-03=PASS_LOCAL_SUPPLY_TOOLS`.
- `scripts/run_dogfood_audit.py` reproduces the natural tutorial-input defect
  with exclusive buggy/fixed variants, runs old game Node regressions and the
  protected Frost Lantern third-game holdout.
- `scripts/build_windforge_qa.py` binds two fresh local review arms to PDQS
  60/HG15 and AD-VQA L0–L6 receipts; `evidence/windforge/pdqs/guard-result.json`
  is `STRUCTURAL_OK_NOT_FORMAL` with conservative weighted score 85.27.

## Background-Only Execution Rule

After the user's correction, all newly executed checks use `--headless` and no
physical input. Historical pre-policy GPU render logs/screenshots remain
preserved under `evidence/toolchain-install/pre-background-policy/` and
`evidence/toolchain-install/raw/agent-kit-historical-*.png/jsonl`, explicitly
marked `captured_before_background_only_user_instruction`. New visual evidence
uses Blender headless Cycles previews (`evidence/windforge/renders/`), never a
foreground window or physical HID.

## Reproduce (Background Only)

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "$PWD\src"
python -B scripts\toolchain_smoke.py
python -B scripts\apply_toolchain_install_result.py
python -B scripts\build_aaf3d.py
python -B scripts\run_windforge_journey.py
python -B scripts\deliver_windforge.py
python -B scripts\build_windforge_qa.py
python -B scripts\run_dogfood_audit.py
python -B verification\holdout\frost-lantern\run_holdout.py
python -B scripts\verify_fullstack.py --out evidence\loops\2026-12-21-fullstack\verification.json
python -B -m pytest -q -rs -p no:cacheprovider
```

The toolchain downloads themselves require network and are already pinned in
`evidence/toolchain-install/result.json`; binaries are ignored and must not be
committed. All scripts only claim `TEST_ENV_ONLY`.
