# CNPGP — Full-Stack LOOP Closeout (2026-12-21)

> **Scope:** AES 全棧 LOOP 從 r4 HANDOFF 續作工具鏈安裝閘門、3D AAF、Windforge
> vertical slice、headless 旅程、private Windows delivery、回歸與獨立審查。  
> **Status:** `FULLSTACK_LOCAL_SLICE_VERIFIED_WITH_HOLD`（`completion=false`，L06/L08/L09 HOLD）；`formal_qualification=false`、
> `host_authenticity_verified=false`。  
> **Boundary:** 背景-only 政策；不再開前景視窗/搶實體鍵鼠；舊 `v0.1.0`
> Release 與 r4 bundle/archive 保持 immutable。

## Delivered

- 隔離工具鏈與 receipts：`.toolchain/installed/`（ignored）、
  `evidence/toolchain-install/result.json`、`ROLLBACK.md`、
  `stack/toolchain.lock.json`、`profiles/production/godot-hybrid-3d-active.json`。
- 原創 3D AAF：`generators/recipes/windforge-aaf3d-v1.json`、
  `generators/blender/aaf3d_generator.py`、`generators/windforge/audio_generator.py`、
  12 GLB + WAVs、`evidence/assets-3d/`。
- 原創 Windforge Expedition Godot 4.8 vertical slice：
  `games/windforge-expedition/`、GUT 7/7、headless Agent Kit loopback journey、
  save/load/corrupt/death-retry evidence 在 `evidence/windforge/`。
- Private Windows delivery：`evidence/delivery-fullstack/`（sealed-cache
  reproducible EXE/PCK、headless launch、install/LKG rollback、local inventory）；
  binary 留在 ignored `.toolchain/delivery/`。
- Verification/test/research：`scripts/verify_fullstack.py`、`tests/test_fullstack.py`、
  `research/fullstack-2026-12-21/`、`verification/FULLSTACK-2026-12-21.md`、
  `docs/FULLSTACK-2026-12-21.md`。
- AES M1：`aes-dogfood/fullstack-2026-12-21/`（L01 real receipts；B5 seam 保留）。

## Verified

- `scripts/verify_fullstack.py`: `FULLSTACK_LOCAL_SLICE_VERIFIED_WITH_HOLD`。
- Python 95 passed、GUT 7/7、R1 Node 5/5、R2 Node 7/7、r4 AMBP/adjudication
  verifiers pass、formal/local preflight fail-closed split pass、secret scan
  bounded scope clean（見 evidence）。
- CKRS strict report-audit ok（18 locators、source coverage 0.7143；JIT O0–O8 COMPLETE）。

## Holds

- TG-INSTALL-03 shared supply CLI unavailable -> `BLOCKED_SHARED_AVAILABILITY`；
  local private inventory 不是 formal SBOM/SLSA。
- PDQS 60/HG15/AD-VQA fresh independent review、native visual/GPU/audio telemetry
  因背景-only政策及缺資料維持 HOLD。
- Godogen `asset_gen.py` paid dependency 未安裝/未呼叫；`godogen_assets` 為
  `DO_NOT_INSTALL_GATED_OFF` (CR-25)。
- 自然 game incident、unseen-game holdout、protected CI/required checks、
  Store/Steam、host/J5/formal qualification 均未取得，維持 HOLD/NOT_RUN。
- Godot fresh empty-cache PCK 非 byte-identical；只在 sealed import-cache
  digest 下重現，限制已寫入 delivery report。

## Rollback / Handoff

- 新 session 入口：`HANDOFF.md`；rollback：`evidence/toolchain-install/ROLLBACK.md`、
  `AMBP/archive/` r3 LKG、private delivery LKG receipt。
- 歷史資料保留：`CLOSEOUT.md`（r4）、`AMBP/` r4 bundle/archive、`v0.1.0` assets。
