# Frost Lantern (Third Original Holdout Game)

Original deterministic grid-puzzle fixture used only by the protected third-game
holdout under `verification/holdout/frost-lantern/`.

- 6×4 grid, frost lantern pickup, exit gate, wall cells and bounded actions.
- Pure Python standard library; no external asset or runtime dependency.
- Uses the generic CNPGP evidence manifest/verify contract; no Frost Lantern
  rule or name is placed in `src/cnpgp/` core.
- Local holdout is `TEST_ENV_ONLY`; owner ruling keeps external independent
  evaluation non-blocking.
