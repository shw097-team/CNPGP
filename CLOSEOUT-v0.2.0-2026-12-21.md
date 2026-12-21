# CNPGP — Session CLOSEOUT（v0.2.0 Main Primary Release）

> **結案日期：** 2026-12-21（Asia/Taipei）  
> **Session 範圍：** CNPGP 全棧已完成版本升格為主用、併入 `main`、建立 `v0.2.0` tag 與 GitHub Release、上傳測試證據，並重構首頁 `README.md` 與 `AGENTS.md`；結案時追加發布後審計、本地工程衛生與移交。  
> **Product／main-primary：** `CNPGP 0.2.0` / `MAIN_PRIMARY_RELEASED_V0_2_0`  
> **Release commit／tag commit：** `c1011d9db434d4f435d05bf7bdd2951c48d6bf39`  
> **Annotated tag `v0.2.0` object：** `0dd911cd1e5db19f7c0d9c80e148831db9980089`  
> **GitHub Release：** id `491169012`，<https://github.com/shw097-team/CNPGP/releases/tag/v0.2.0>  
> **證據上限：** `TEST_ENV_ONLY_LOCAL_STRUCTURAL`；`formal_qualification=false`、`host_authenticity_verified=false`。

## 1. 審計結論：升格、上推與本地歸位

| 審計項目 | 結論 | 證據 |
|---|---|---|
| 套件／CLI／plugin 版本身分 | 已升格為主用 `0.2.0` | `src/cnpgp/__init__.py`、`src/cnpgp/cli.py`、`pyproject.toml`、`plugin.json`、`.codex-plugin/plugin.json`、`dist/ARTIFACTS.json`、`evidence/release-v0.2.0/*-version-readback.json` |
| GitHub `main` 併入 | 已推送並同步 | `e244039`（source）、`c1011d9`（artifacts/evidence）、`41f69ec`（remote readback）；結案前 `main...origin/main` 同步，結案提交再 push |
| Tag `v0.2.0` | 已建立並推送 | annotated tag object `0dd911c…`；peeled commit `c1011d9…`；`remote-readback.json` |
| GitHub Release／assets | 已發布並讀回 | Release id `491169012`；6 assets 的 size 與 digest 全部與本地一致 |
| 首頁重構 | 已完成並在 `main` | `README.md`、`AGENTS.md`；`docs/PLUGIN-INSTALL.md`、`LICENSE-PENDING.md`、`RELEASE-v0.2.0.md` |
| 本地指定資料夾 | 已在 `C:\Projects\Agent_Workspace\CNPGP_Workspace` | 源碼、AMBP r4、契約、工具鏈設定、遊戲、測試、evidence、research、`dist/`、`plugin-dist/` 全在同一 workspace；未修改 AES upstream |
| 歷史 `v0.1.0` | 保持 immutable | tag object `8905ccc…`、commit `6b82f2c…`、GitHub Release 與 assets 未改寫；`dist/` 同時保留 v0.1.0 舊產物 |
| `AMBP` r4 bundle | 保持歷史基線 | `2026.12.21-r4`、digest `e7494047…814e`、`scope_state=OPEN`；r3 archive 保留可回滾 |

### 候選／可棄層分類檢查

- **真正的產品狀態**已全部升格：`version=0.2.0`、`releaseStatus=MAIN_PRIMARY_RELEASED_V0_2_0`、plugin tree digest `13ffee80a650a89f932f450aa5ea2f74afb39da92784f900471c44423ce81608`；不存在仍以 `0.1.0` 或候選版為目前主用的產品文件。
- `evidence/release-v0.2.0/install-*.json` 的 `LOCAL_PRIVATE_CANDIDATE` 是 `install_private.py` 本機私人安裝測試的**收據類別**，不是產品版本或發布狀態；其驗證結果已作 RC/LKG 證據保存，不應移入候選發布區。
- `stack/toolchain.lock.json` 的 `LOCAL_TESTED_CANDIDATE`、`profiles/production/godot-hybrid-3d-active.json` 的 `LOCAL_TOOL_SMOKE_VERIFIED_NOT_FORMAL` 是 **provider qualification／host 安全狀態**，不是 CNPGP 產品版本；依 Owner ruling 與 `formalAdmission=false` 必須保留，不冒稱 formal qualified。
- `AMBP/machine/machine_summary.json` 的 `public_release_authorized_for_new_version=false`、`p8_runtime=PLANNED` 等屬 r4 歷史施工快照，`verify_ambp_upgrade.py` 以它作為 fail-closed 基線；不可用 v0.2.0 發布去改寫 r4 歷史證據。
- `evidence/holdout/frost-lantern-result.json`、`AMBP/archive/`、舊 `evidence/dogfood/iter04/`、舊 browser 截圖與 `RELEASE-v0.1.0.md` 都是不可變歷史／回滾／holdout 證據，不是漏升格候選。
- 結案前檢查清除了本次審計期間的 `.tmp_closeout`；沒有未追蹤的暫存、憑證 helper、`.venv`、`__pycache__`、`.pytest_cache`、`build/` 或 `*.egg-info` 殘留。

## 2. 發布後審計與本地驗證

| 檢查 | 結果 | 證據 |
|---|---|---|
| Release verifier | `RELEASE_VERIFIED_LOCAL_STRUCTURAL`、`ok=true`、errors=[] | `evidence/release-v0.2.0/release-verification.json` |
| Full-stack verifier | `FULLSTACK_LOCAL_VERIFIED_COMPLETE`、`completion=true`、`pending_or_hold_nodes=[]` | `evidence/release-v0.2.0/fullstack-verification.json` |
| AMBP r4 verifier | `STRUCTURAL_OK_NOT_FORMAL`、errors=[] | `evidence/release-v0.2.0/ambp-verification.json` |
| Toolchain adjudication verifier | `ADJUDICATION_VERIFIED_LOCAL_NOT_INSTALL`、errors=[] | `evidence/release-v0.2.0/toolchain-adjudication-verification.json` |
| Python | 95 passed | `evidence/release-v0.2.0/pytest.txt` |
| Node R1 / R2 | 5/5、7/7 PASS | `evidence/release-v0.2.0/node-r1.txt`、`node-r2.txt` |
| Frost Lantern 隔離重跑 | 5/5 PASS + manifest verify | `evidence/release-v0.2.0/frost-lantern-holdout.json`、`frost-lantern-holdout-manifest.json` |
| Wheel／plugin／plugin ZIP 入口讀回 | `0.2.0` / `MAIN_PRIMARY_RELEASED_V0_2_0` | `evidence/release-v0.2.0/wheel-version-readback.json`、`wheel-entrypoint-version-readback.json`、`plugin-version-readback.json`、`plugin-zip-version-readback.json` |
| 私人安裝／LKG rollback | v0.1.0 baseline → v0.2.0 candidate → rollback v0.1.0 驗證 | `evidence/release-v0.2.0/install-*.json`、`lkg-rollback.json` |
| Secret scan | 主樹 903 檔 0 findings；解壓 plugin tree 0 findings（bounded high-confidence） | `evidence/release-v0.2.0/secret-scan.json`、`secret-scan-plugin-tree.json` |
| 本地熱身 `pytest`/verifier 後 | cleanup 後再次 `verify_fullstack.py` 與 `verify_release.py` 仍 PASS | 本文件結案時執行輸出 |

> 本輪未重新開啟前景 Godot 視窗、未注入實體鍵鼠；所有新測試皆背景／headless。GUT 8/8（115 asserts）、PDQS 60/HG15/AD-VQA、private delivery 等既有 full-stack 原始證據由 `verify_fullstack.py` 交叉驗證並保留。

## 3. 工程衛生整理（本次結案）

- 刪除審計期間產生的 `.tmp_closeout`（1 file，暫存輸出）。
- 刪除 `.toolchain/downloads/` 已完成的安裝 archive cache：64 files、**1,898.72 MB**。這些 archive 已完成 pin/安裝與 hash 證據記錄，strict verifier 不依賴它們，未來重建時可由 pinned origins 重新下載。
- 保留 `.toolchain/installed/`（15 個 isolated tools、13,891 files、1,983.17 MB）：本地 headless 旅程、GUT、Blender/GLB、供應鏈 smoke 與未來回歸仍需要。
- 保留 `.toolchain/delivery/`（80 files、700.00 MB）：包含 `.toolchain/delivery/windforge-expedition/` 與 sealed import cache／private install LKG 證據；`verify_fullstack.py --require local artifacts` 嚴格模式需要它。
- `.toolchain/` 整體仍為 ignored，**不進 repo、不進 release ZIP、不進 `DELIVERY-MANIFEST.json`**；本輪沒有把 binaries 加入 git。
- 保留 `dist/cnpgp-0.1.0-*`、`dist/wheel/cnpgp-0.1.0-*` 與 tag 歷史，避免任何歷史發布資產遺失；`dist/SHA256SUMS.txt` 與 `ARTIFACTS.json` 只列當前 v0.2.0 artifacts。
- `plugin-dist/` 為當前 v0.2.0 plugin tree（188 files）；`DELIVERY-MANIFEST.json` 為 tracked 全樹 manifest，排除 ignored/cache/toolchain；Release 上傳的 `DELIVERY-MANIFEST.json` 是 tag commit 時的發布快照，main 後續 closeout 文件更新會再由 manifest 綁定。
- 沒有 credential／token 寫入 repo、log、清單或文件；helper 只讀 workspace 外授權檔且已清除暫存 exe。

## 4. Owner ruling 與邊界（非阻斷、不重複提醒）

1. 作品授權先維持現狀（全部權利保留、`LicenseRef-CNPGP-Proprietary-Pending`），之後 Owner 主動提出再改。
2. 自動測試／新功能只跑自動測試；不改 gov rules、branch protection、required checks 或 ruleset，不影響已發布版本。
3. 外部獨立評測不使用；本專案為個人與社群使用。
4. 外部蓋章 J5／host 簽章維持待簽，不阻斷日常／本地使用。
5. Store／Steam 不在本次本地範圍；PDQS Q11.1–Q11.5 為 preregistered N/A。
6. 所有本地證據為 `TEST_ENV_ONLY_LOCAL_STRUCTURAL`；不是 host attestation、formal qualification、人類喜好、OSS license 或 Steam/store ready。

## 5. 限制與未完成（新 Session 需知）

- **無阻斷未完成節點**：`evidence/release-v0.2.0/plan.json` 與 `TASKS.md` 的 R00–R08 已全部本地／遠端驗證；`verify_fullstack.py` 回 `pending_or_hold_nodes=[]`。
- **非阻斷可選項目**：作品授權變更、外部獨立評測、J5/host 簽章、Store/Steam 提交。需 Owner 日後另行主動提出，不列入 HOLD。
- **技術限制（非 HOLD）**：空 Godot import cache 不保證 byte-identical，交付以 sealed import cache digest 綁定；3D canonical rebuild 10/12、其餘以 frozen hash manifest 綁定；Windforge 證據為 headless engine input，新截圖/GPU native 驗證受背景-only政策限制；r4 AMBP 由 Compiler 0.3.5 編譯，未用 0.4.0 重編（保持歷史 bundle）；AES 0.7.0／CKRS 0.6.0／Compiler 0.4.0／FDE 0.2.0 為本次升格掛載權威，repo 內歷史 full-stack receipts 仍記錄 AES 0.6.0/r7，未偽造新版收據。
- **回滾**：歷史產品 `v0.1.0` tag/Release/assets；AMBP LKG `AMBP/archive/sources-2026.12.21-r3.json` + `AMBP/archive/bundle-2026.12.21-r3/`；工具鏈 `evidence/toolchain-install/ROLLBACK.md`；private delivery `evidence/release-v0.2.0/lkg-rollback.json`。

## 6. 移交入口與最終狀態

- 首頁：`README.md`、`AGENTS.md`、`RELEASE-v0.2.0.md`
- 交接：`HANDOFF.md`（含新 session 起手檢查與歷史 handoff）
- Release 證據：`evidence/release-v0.2.0/`（含 `plan.json`、`release-verification.json`、`remote-readback.json`、`closeout-audit.json`）
- 全棧證據：`verification/FULLSTACK-2026-12-21.md`、`evidence/loops/2026-12-21-fullstack/verification.json`
- 結案提交：`git log -1 -- CLOSEOUT-v0.2.0-2026-12-21.md`（此文件所在的 main 文件提交；其前 release/tag commit 為 `c1011d9…`）

**最終狀態：** `MAIN_PRIMARY_RELEASED_V0_2_0 / RELEASE_VERIFIED_LOCAL_STRUCTURAL / FULLSTACK_LOCAL_VERIFIED_COMPLETE / HISTORY_V0_1_0_IMMUTABLE / AMBP_R4_IMMUTABLE / BACKGROUND_ONLY / LOCAL_HYGIENE_CLEAN / REMOTE_READBACK_VERIFIED / SESSION_CLOSED`
