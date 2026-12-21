# CNPGP — HANDOFF FOR NEW SESSION（Full-Stack LOOP 2026-12-21）

> 先讀本檔，再讀 `verification/FULLSTACK-2026-12-21.md`、`docs/FULLSTACK-2026-12-21.md`、`research/fullstack-2026-12-21/research-report.md`、`TASKS.md`。  
> 本移交取代上一版 r4/installation adjudication handoff；舊 `v0.1.0` release、r4 bundle/archive 與歷史證據仍保留。  
> **證據上限：** `FULLSTACK_LOCAL_SLICE_VERIFIED_WITH_HOLD`（`completion=false`）；`formal_qualification=false`、`host_authenticity_verified=false`。  
> **使用者新規則：** 不准再開前景 Godot 視窗或搶實體鍵鼠；新測試一律 `--headless`/背景。先前 pre-policy GPU render 證據只作明確標註的歷史資料，不能重跑前景。

## 1. 目前狀態

- Repo：<https://github.com/shw097-team/CNPGP>；AMBP baseline 仍 `2026.12.21-r4`、`MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`、`scope_state=OPEN`、bundle digest `e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e`，未重建/改寫。
- Product release：`v0.1.0`（immutable）保留；本輪沒有新產品版本、tag 或 Release。
- Full-stack local extension：`FULLSTACK_LOCAL_SLICE_VERIFIED_WITH_HOLD`（L06/L08/L09 具名 HOLD，`completion=false`）。
- TG-INSTALL-01：`PASS_LOCAL_TOOL_SMOKE`（Godot 4.8、匹配 templates、Blender 5.3.1、glTF Validator、GUT 9.6.1、Godot Agent Kit 0.2.0、FFmpeg 8.1，實際隔離安裝/smoke；binary 只在 ignored `.toolchain/installed/`）。
- TG-INSTALL-02：`PASS_LOCAL_TOOL_SMOKE_WITH_CR25_OFF`（Pillow 13.0.0、Trimesh 5.2.5、Godogen selected skills；`godogen_assets=DO_NOT_INSTALL_GATED_OFF`）。
- TG-INSTALL-03：`BLOCKED_SHARED_AVAILABILITY`（OSV/REUSE/SPDX/CycloneDX CLI/SLSA shared CLI 未取得）。
- 3D AAF：6 原創資產 × 2 LOD = 12 GLB；Khronos validator 0 errors、3 malformed negatives rejected、Pillow/Trimesh smoke 通過；raw hash frozen，canonical rebuild 10/12（2 mismatch），raw byte rebuild 5/12。
- Windforge Expedition：`games/windforge-expedition/` Godot 4.8 vertical slice，GUT 7/7（68 asserts）；headless Agent Kit loopback 引擎輸入走完 title→tutorial→3 stages→boss→3 upgrades→END、死亡 retry、F9 save load、corrupt save reject。無新前景視覺截圖/真機 telemetry。
- Private Windows delivery：sealed import-cache 下兩次 clean project copy 匯出 byte-identical EXE/PCK、exported headless launch、private install/LKG rollback 成功；`TG-INSTALL-03` 具名 blocked，local private inventory 非 formal SBOM。
- 回歸：Python 95 passed（含 `tests/test_fullstack.py` negative）、R1 Node 5/5、R2 Node 7/7、AMBP r4 verifier、initial adjudication verifier 通過；local preflight exit 0，formal preflight exit 2 fail-closed。
- AES M1：真 AES 0.6.0 CLI 對 `L01` 有 goal/plan/activation/ticket/grant/verify-grant ALLOW + wrong-scope DENY + result receipt；record-result 後 `orchestrate next` 仍回 waiting（B5 seam），後續 slices 用 workspace 證據，不偽造 ticket。
- CKRS：`research/fullstack-2026-12-21/` brief/JIT O0–O8 COMPLETE/report-audit strict ok；18 locators、source coverage 0.7143。AES M1 raw：`aes-dogfood/fullstack-2026-12-21/`。
- Remote readback：content commit `46427a2ec742d8aa59af9dc4ad6b223907a128e4` 已推送 `shw097-team/CNPGP` main 並以 `git ls-remote` 讀回；見 `evidence/loops/2026-12-21-fullstack/remote-readback.json`。其後本文 closeout/docs commit 為同一 main 的後續 docs commit，不改寫歷史 `v0.1.0`。

## 2. 新 SESSION 先讀

1. `GOAL.md`、`PLAN.md`、`TASKS.md`、`evidence/loops/2026-12-21-fullstack/plan.json`
2. `verification/FULLSTACK-2026-12-21.md`、`docs/FULLSTACK-2026-12-21.md`
3. `research/fullstack-2026-12-21/research-report.md`、`report-audit.json`
4. `evidence/toolchain-install/result.json`、`evidence/toolchain-install/ROLLBACK.md`、`profiles/production/godot-hybrid-3d-active.json`
5. `evidence/assets-3d/report.json`、`games/windforge-expedition/assets/models/manifest.json`
6. `evidence/windforge/report.json`、`evidence/windforge/journey-receipt.json`、`evidence/delivery-fullstack/report.json`
7. `aes-dogfood/fullstack-2026-12-21/summary.json`
8. `AMBP/HANDOFF-AMBP-R4.md`、`AMBP/TOOLCHAIN-INSTALLATION-ADJUDICATION.md`（r4 初始基線保留）

## 3. 快速驗證（全部背景/headless）

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "$PWD\src"
python -B -m cnpgp version
python -B scripts\verify_ambp_upgrade.py --out evidence\ambp-upgrade-r4\verification.json
python -B scripts\verify_toolchain_install_adjudication.py --out evidence\toolchain-installation-adjudication\verification.json
python -B scripts\verify_fullstack.py --out evidence\loops\2026-12-21-fullstack\verification.json
python -B -m pytest -q -rs -p no:cacheprovider
python -B scripts\secret_scan.py --root .
```

Headless Godot/Agent Kit 重跑（不得去掉 `--headless`，不得開前景）：

```powershell
python -B scripts\toolchain_smoke.py
python -B scripts\build_aaf3d.py
python -B scripts\run_windforge_journey.py
python -B scripts\deliver_windforge.py
```

注意：`toolchain_smoke.py` 會重用 `evidence/toolchain-install/pre-background-policy/` 的既有 GPU render 歷史證據；不會開新前景視窗。`run_windforge_journey.py` 只跑 headless；`deliver_windforge.py` export/launch 也只跑 headless。

## 4. 本地路徑與 ignored 邊界

- Accepted source/assets/evidence：`games/windforge-expedition/`（GLB、WAV、`.import`/`.uid` sidecars）、`generators/`、`scripts/`、`evidence/`、`research/`、`profiles/`。
- Ignored isolated tools：`.toolchain/installed/`、`.toolchain/downloads/`、`.toolchain/delivery/`；不可提交 binary，`git status` 不應包含它們。
- 私有交付 binary 留在 `.toolchain/delivery/windforge-expedition/builds/`（repo 只存 hash/receipts）。
- `.tmp/`、`.godot/`、`__pycache__/` 都是可棄生成物；closeout 前清空 `.tmp`。
- 不可修改：AES/AES-CKRS/PA 上游 repo、`AMBP/bundle/` 手改、歷史 `v0.1.0` tag/Release/assets、r4 archive、舊兩款 Web games 的行為（只做回歸）。

## 5. 尚未完成／硬 HOLD

1. **T-U08 / PDQS / HG / AD-VQA**：未有 fresh 雙獨立 reviewer、沒有新 native visual journey（背景-only 政策）、沒有目標 GPU/audio/frame/input-latency/VRAM raw telemetry；PDQS 60 與 HG15 仍 NOT_RUN/HOLD，`evidence/windforge/qa-disposition.json` 已明列。
2. **TG-INSTALL-03 / formal supply**：OSV-Scanner、REUSE Tool、SPDX、CycloneDX CLI、SLSA 未取得 shared availability；`local-private-inventory.json` 只是 local inventory，不是 formal SBOM/provenance。
3. **T-U10**：自然 game B2/B3 incident 未觀察到；第三款 unseen-game sealed holdout 無；不可製造假 incident 或把 fixture 當自然事件。
4. **T-U11**：protected required checks / CI provenance / 最終 Owner formal decision 未有受保護權面；不自簽。
5. **Store/License**：Steam/商店帳號、AppID、depot、審查、OSS license 選擇未取得；License 仍 `LicenseRef-CNPGP-Proprietary-Pending`。
6. **Reproducibility boundary**：Godot 4.8 fresh empty-cache import 的 PCK 非 byte-identical；本輪 delivery 只在 sealed import-cache digest 下 byte-identical，不能外推 clean-room 任意新機。
7. **AES B5 seam**：M1 `RESULT_RECORDED` 非 terminal，record-result 後 next 回 waiting；需 AES 權面提供合法 transition 或分 mission plan，不可改 AES。
8. **CR-01..25**：r4 OIRP/CR 與歷史缺口保留；本輪沒有關閉 formal semantic closure、Question/採納、工具 alias drift、SBB 粒度等 CR。

## 6. 回滾

- AMBP LKG：`AMBP/archive/sources-2026.12.21-r3.json` + `AMBP/archive/bundle-2026.12.21-r3/`。
- 工具鏈/profile：依 `evidence/toolchain-install/ROLLBACK.md` 移除 ignored `.toolchain/installed/`、還原 r4 `profiles/production/godot-hybrid-3d.json` `SELECTED_NOT_QUALIFIED` HOLD；保留 receipts。
- Private delivery：`.toolchain/delivery/private-install` 已有 LKG backup/rollback receipt；repo 內 receipt 在 `evidence/delivery-fullstack/install-receipt.json`。
- 歷史 release `v0.1.0` 不可改寫；若需新版本/新 tag 需 Owner 另行明示 CR。

## 7. 目前狀態字串

`AMBP_R4_MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION / FULLSTACK_LOCAL_SLICE_VERIFIED_WITH_HOLD / TG_INSTALL_01_PASS_LOCAL / TG_INSTALL_02_PASS_LOCAL_CR25_OFF / TG_INSTALL_03_BLOCKED_SHARED_AVAILABILITY / WINDFORGE_HEADLESS_ENGINE_INPUT_JOURNEY_PASS / PRIVATE_WINDOWS_DELIVERY_DISTINCT_LKG_ROLLBACK_PASS / PDQS_HG_ADVQA_NATURAL_HOLDOUT_PROTECTED_CI_HOLD / PRODUCT_V0_1_0_IMMUTABLE / BACKGROUND_ONLY_NO_FOREGROUND`
