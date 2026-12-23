# CNPGP — Session CLOSEOUT（AMBP r4 + Toolchain Installation Adjudication）

> **結案日期：** 2026-12-21  
> **Session 範圍：** AES 全棧 LOOP 將 AMBP 由 r3 升級至 r4 主用施工基線；補上外部工具鏈選用/安裝初步裁定與防漏裝閘門；完成回歸、破壞性測試、CKRS audit、AES M1 receipts、工程衛生、GitHub 推送與移交。  
> **最終 AMBP：** `2026.12.21-r4` / `MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION` / `scope_state=OPEN`  
> **功能／裁定基線 main commit：** `32b765f1ce936aebc51ec984d45b76744136236e`（本 CLOSEOUT/HANDOFF 文件提交為其後 main 最新 docs commit）  
> **證據上限：** `TEST_ENV_ONLY_LOCAL_STRUCTURAL`；`host_authenticity_verified=false`、`formal_qualification=false`、`actual_install_performed=false`。

## 1. 主用／上推／本地歸位檢查

| 項目 | 狀態 | 證據／位置 |
|---|---|---|
| AMBP r4 升格施工基線 | 已完成並在 main | `7a25dfb`：AMBP `2026.12.21-r4`、R22–R32、OIRP、真 Compiler 0.3.5 bundle `e7494047…814e`；`AMBP/README.md`、`AMBP/MASTER-BLUEPRINT.md` |
| 外部工具鏈安裝初步裁定 | 已完成並在 main | `32b765f`：`TG-INSTALL-01/02/03`、46 tools、12/12 Selected 覆蓋、全部 gate `NOT_RUN`；`AMBP/TOOLCHAIN-INSTALLATION-ADJUDICATION.md`、`AMBP/upgrade/toolchain-installation-adjudication.json/.tsv` |
| 上推 GitHub 並併入 main | 已完成 | `https://github.com/shw097-team/CNPGP`；遠端 `main` 讀回 `32b765f…`（收據：`evidence/toolchain-installation-adjudication/remote-readback.json`）；closeout docs 隨後 push 至 main |
| 候選分支生命週期 | 已清理 | `candidate/cnpgp-ambp-r4`（`7a25dfb`）已由 main 完整包含；本地與遠端分支均已刪除，commit 仍由 main 保留 |
| 本地指定資料夾（CNPGP） | 已在位 | 源碼、AMBP、contracts、profiles、scripts、tests、evidence、research、`dist/`、`plugin-dist/` 全在 `C:\Projects\Agent_Workspace\CNPGP_Workspace` |
| 本地指定資料夾（AES raw） | 已歸位 | `aes-dogfood/ambp-r4/` 已同步至 `C:\Projects\Agent_Workspace\AES_Workspace\cnpgp-dogfood\ambp-r4\`（61 files，含 state.db、raw receipts、inputs、results） |
| 可棄／暫存層 | 無已過審項目滯留 | 無 `.tmp`、`__pycache__`、`.pytest_cache`、askpass 或 credential temp；空 `AES_Workspace\scripts` 目錄已移除 |
| 歷史 v0.1.0 Release | 保持 immutable | tag commit `6b82f2c0a42a95af2a143a286971e9954dca887c`；遠端 tag object `8905ccc…`；`dist/`、`plugin-dist/`、top-level `DELIVERY-MANIFEST.json` 未重建，屬歷史 v0.1.0 release assets，不是未升格候選 |

### 不應誤判的歷史層

- `dist/`、`plugin-dist/`、`DELIVERY-MANIFEST.json`：**v0.1.0 歷史 release 產物**，未包含後續 main 上的 AMBP r4 文檔／preflight /guard 硬化；本 SESSION 沒有新產品版本或新 Release 授權，因此刻意不改寫。
- `stack/toolchain.lock.json` 的 `LOCAL_TESTED_CANDIDATE` 與 profile 的 `publicRelease:false`：是 provider qualification / local safety HOLD，不代表 AMBP r4 未升格。
- `AMBP/archive/` r3：為明確回滾 LKG，不是漏升格的現行 AMBP。
- `AMBP/upgrade/AMBP-R4-DELIVERY-MANIFEST.json`：r4＋installation addendum 的 134-file manifest，已逐檔 bytes/sha256 驗過；頂層 `DELIVERY-MANIFEST.json` 是 v0.1.0 歷史清單。

## 2. 本 SESSION 已交付

1. **AMBP r4**：`sources.json`（R01–R32、7 attachments、21 turns、52 compiler cases、24-task DAG）、真編譯 bundle（4 PACK + DAG + discovery，digest `e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e`）。
2. **OIRP**：15 atoms、8 Owner prompt 保留問句角色、CR-01..CR-25；`OIRP-ATOMS.jsonl`、`OIRP-COVERAGE.json`、`OIRP-CR-OPEN.md`。
3. **機械抽取**：100 lifecycle、60 PDQS、15 HG、33 U-T、346 provider matrix rows（225+72+49；267 unique providers）；`AMBP/upgrade/`。
4. **契約／Profile／Lock**：CAC r4、CAC schema、5 個新 domain schemas、各類 profile、toolchain lock 實際 sha256、provider registry（12 Selected／255 Named／0 Qualified／0 Active）、Godot Hybrid `SELECTED_NOT_QUALIFIED`、protected path 擴大。
5. **工具與測試**：`extract_upgrade_contracts.py`、`build_ambp_r4.py`、`verify_ambp_upgrade.py`、`cnpgp_domain_guard.py`、`run_ambp_r4_aes_dogfood.py`、`build_toolchain_adjudication.py`、`verify_toolchain_install_adjudication.py`；`test_domain_guard.py`、`test_ambp_upgrade.py`、`test_preflight.py` 增量、`test_toolchain_install_adjudication.py`。
6. **工具安裝初步裁定**：`AMBP/TOOLCHAIN-INSTALLATION-ADJUDICATION.md`、`upgrade/toolchain-installation-adjudication.json/.tsv`、checkrun 三列；`TG-INSTALL-01` 阻擋 T-U05（7 工具）、`TG-INSTALL-02` 阻擋 T-U06（4 工具）、`TG-INSTALL-03` 阻擋 T-U09（5 共用供應鏈工具）。
7. **證據**：`evidence/ambp-upgrade-r4/`、`evidence/browser-r4/`、`evidence/toolchain-installation-adjudication/`、`research/ambp-upgrade-r4/`、`aes-dogfood/ambp-r4/`、`verification/AMBP-R4-ACCEPTANCE.md`、`docs/AMBP-R4-UPGRADE-NOTES.md`。

## 3. 驗證結果（本 SESSION 實際執行）

- Python：**87 passed, 0 failed, 0 skipped**（r4 baseline 77 + installation adjudication 10）。
- Node：Spectrum Harbor **5/5**、Neon Tactics **7/7**。
- Edge CDP fresh baseline：**PASS**，15 screenshots，report `evidence/browser-r4/browser-report.json`。
- `verify_ambp_upgrade.py`：`STRUCTURAL_OK_NOT_FORMAL`，errors=[]，bundle digest `e7494047…814e`。
- `verify_toolchain_install_adjudication.py`：`ADJUDICATION_VERIFIED_LOCAL_NOT_INSTALL`，46 tools、3 gates、12/12 Selected covered、**0 actual installs**。
- CKRS 0.5.1：JIT O0–O8 `COMPLETE`、strict report-audit `ok=true`、23 locators、source coverage 1.0、manifest 26 files verified（`research/ambp-upgrade-r4/`）。
- AES 0.6.0 M1：goal/plan/activation/ticket/grant/verify-grant ALLOW + wrong-scope DENY + T-U00 result receipt；`host_probe` 明示 `plan_available=false`（portable fallback）；B5 observation：`RESULT_RECORDED` 後 next 等待，T-U01..T-U04 只 workspace 驗證，不偽造第二張 ticket。
- Secret scan：限定 scanner 0 findings；**不宣稱全 repo 無秘密或 formal scan**（詳見最終 `evidence/toolchain-installation-adjudication/secret-scan.txt`）。
- AMBP manifest：`AMBP/upgrade/AMBP-R4-DELIVERY-MANIFEST.json` 134 entries，missing=0、mismatch=0。

## 4. 工程衛生（本 SESSION 整理）

- 確認 `CNPGP_Workspace/.tmp` 不存在／已清空，無測試 clone、暫存安裝、askpass 或 credential store 殘留；憑證從未進 repo／log／argv。
- 清理 `AES_Workspace\scripts` 空目錄（先前中間路徑失誤所建；無檔案）。
- 將完整 AES M1 raw run（61 files：inputs、raw、results、state.db、summary/ticket/grant/receipt）同步到 `AES_Workspace\cnpgp-dogfood\ambp-r4`。
- 刪除已由 main 完整包含的候選分支 `candidate/cnpgp-ambp-r4`（local + remote），主線歷史仍保留 `7a25dfb`。
- 無 `__pycache__`／`.pytest_cache`／`.pyc`／未追蹤檔案殘留；working tree clean（closeout 提交後）。
- 保留必要證據與歷史 release；未刪除 `dist/`、`plugin-dist/`、`v0.1.0` tag/Release 或 `AMBP/archive/`。
- 未修改 `AES_Workspace\AES`、`AES-PA-ASES`、`AES-CKRS` upstream。

## 5. 尚未關閉（新 SESSION 必須續行）

1. **T-U04B / TG-INSTALL-01（最高優先）**：實際安裝或嘗試 Godot Editor、匹配 Export Templates、Blender、glTF Validator、GUT、Godot Agent Kit、FFmpeg；需 checksum/license/rights/smoke/rollback/lock/profile 證據；目前 gate `NOT_RUN`，不可直接開 T-U05。
2. **TG-INSTALL-02**：Pillow、Trimesh、Godogen（skills only）、godogen_assets CR-25 明示裁定；未過 HOLD T-U06。
3. **TG-INSTALL-03**：T-U09 前經 AES 共用工具確認 OSV-Scanner、REUSE Tool、SPDX、CycloneDX、SLSA 可用性或具名 BLOCKED。
4. **T-U05–T-U11**：Godot adapter/graybox、3D AAF/GLB/rig/LOD、Windforge vertical slice、native PDQS 60/HG15/AD-VQA/GPU/audio/input journey、reproducible export/install/LKG、natural game DOGFOOD/unseen-game holdout、protected CI/required checks、Steam/store kit。
5. **AES/PA 未決**：B5 seam／CR-03 strict same-DB、AES M1 `RESULT_RECORDED` non-terminal waiting seam、P8 runtime（PLANNED）、protected verifier/required CI、host attestation/J5、formal provider admission。
6. **品質與權利**：PDQS/AD-VQA 尚未校準、無獨立人評；目標 3D/GPU/audio 未測；unseen holdout 無；LicenseRef pending（未選 OSS）；Steam AppID/depot/review 未取得。
7. **其他 CR**：CR-01..CR-25 保留；舊 `contracts/domain` 全量 runtime round-trip、browser exact manifest、secret scan 全覆蓋等仍有 HOLD。

## 6. 移交

- 下一 SESSION 第一入口：`HANDOFF.md`。
- AMBP 專門施工移交：`AMBP/HANDOFF-AMBP-R4.md`。
- 工具鏈安裝裁定：`AMBP/TOOLCHAIN-INSTALLATION-ADJUDICATION.md`。
- 驗收：`verification/AMBP-R4-ACCEPTANCE.md`。
- 本地 AES raw：`C:\Projects\Agent_Workspace\AES_Workspace\cnpgp-dogfood\ambp-r4\`。
- 最終 post-push 遠端讀回：`C:\Projects\Agent_Workspace\AES_Workspace\cnpgp-dogfood\ambp-r4\final-remote-readback.json`（由 closeout push 後寫入；repo 內 `evidence/toolchain-installation-adjudication/remote-readback.json` 為 push 前基線）。

## 7. 最終狀態字串

`AMBP_R4_MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION / INSTALL_ADJUDICATION_VERIFIED_LOCAL_NOT_INSTALL / PRODUCT_V0_1_0_IMMUTABLE / EVIDENCE_TEST_ENV_ONLY / SESSION_CLOSED_CLEAN / NEXT_T-U04B_INSTALL_GATE_HOLD`
<!-- R8-CURRENT-TRUTH -->
## R8 CURRENT TRUTH (2026-12-23)

- AMBP revision: `2026.12.23-r8` · verification `CNPGP_FULL_LANDING_VERIFIED_LOCAL_R8` · bundle digest `04ea206f25d89f4da8fda26b1fc6f93a47d1964edbe6b66e7452ca7ec03db5f6`.
- Current truth: `AMBP/current/current-status.json`, `AMBP/r8/requirement-coverage.tsv`, `AMBP/r8/acceptance-cases.tsv`, `docs/CURRENT-TRUTH-INDEX.md`.
- Toolchain: AES 0.11.0/r12 · AES-CKRS 0.6.0 explicit (0.7.0 cache drift recorded, not consumed) · Blueprint Compiler 0.5.0 skill + pa-ases 0.1.0 runtime · FDE Stack 0.4.0 skill contract.
- Product release remains `v0.2.2` / `MAIN_PRIMARY_RELEASED_V0_2_2`; tags and release assets `v0.1.0`..`v0.2.2` immutable.
- All R-A1..R-D2 audit residuals closed with local evidence under `evidence/r8/`; no core gap/DEFER/candidate remains. External independent evaluation/J5/host signature/Steam/OSS license/protected CI are optional nonblocking and are not claimed passed.
