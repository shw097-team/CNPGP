# v0.2.2 Release Promotion Procedure (evidence, 2026-12-22)

These scripts document the session procedure that promoted the AES-fullstack
audit repair to `CNPGP 0.2.2` / `MAIN_PRIMARY_RELEASED_V0_2_2`. They are kept
as evidence of the release process; they contain no credentials (the release
script reads the token from the local credential file at runtime and never
prints it).

- `promote_v022.py` — mechanical version/status bump (v0.2.1 → v0.2.2),
  toolchain lock/profile/lock-profile-update digest rebind, contract/docs/state
  doc updates. Already applied in release commit `556dec3`.
- `create_release_v022.py` — GitHub API release creation and 6-asset upload
  (idempotent: reuses existing release/assets). Already applied for Release id
  `492747830`.
- `note_v022_remote.py` — records remote publication/readback lines in
  GOAL/PLAN/TASKS/HANDOFF. Already applied in commit `1d4a0e8`.

Release sequence: version bump → `scripts/build_dist.py` → tests/verifiers →
manifest rebuild → `verify_release.py`/`secret_scan.py` → commit → push main →
annotated tag `v0.2.2` → push tag → GitHub Release + 6 assets → remote
readback → evidence commit. `v0.1.0` / `v0.2.0` / `v0.2.1` are never rewritten.
