# CNPGP — Session CLOSEOUT（v0.2.1 Main Primary Release）

> **結案日期：** 2026-12-22（Asia/Taipei）  
> **Product／main-primary：** `CNPGP 0.2.1` / `MAIN_PRIMARY_RELEASED_V0_2_1`  
> **Release commit：** `cf42873c02f329c26ac2ff73071e0bc7afa51fac`  
> **Annotated tag `v0.2.1` object：** `97cfff9a1b4ca37fb81f5c01c76e2bb7f7498c0c`  
> **GitHub Release：** id `492059356`，<https://github.com/shw097-team/CNPGP/releases/tag/v0.2.1>  
> **證據上限：** `TEST_ENV_ONLY_LOCAL_STRUCTURAL`；`formal_qualification=false`、`host_authenticity_verified=false`。

## 1. 審計結論

| 項目 | 結論 | 證據 |
|---|---|---|
| 套件／CLI／plugin 版本 | 已升格並讀回 `0.2.1` / `MAIN_PRIMARY_RELEASED_V0_2_1` | `dist/ARTIFACTS.json`、`evidence/release-v0.2.1/*version-readback.json` |
| HTTP／git 遠端合併 | `main` 與 tag `v0.2.1` 已推送；release commit `cf42873…`；tag peeled commit `cf42873…` | `evidence/release-v0.2.1/remote-readback.json` |
| GitHub Release／assets | Release id `492059356`；6 assets 的 size 與 SHA-256 全部讀回一致（audit 修補後替換上傳） | `evidence/release-v0.2.1/github-release.json`、`remote-readback.json` |
| 首頁／Agents 重構 | `README.md`、`AGENTS.md` 已按 v0.2.1、AMBP r7 與 Owner 邊界重構 | `README.md`、`AGENTS.md`、`RELEASE-v0.2.1.md` |
| 歷史 immutable | `v0.1.0` tag object `8905ccc…`、`v0.2.0` tag object `0dd911c…` 未改寫；歷史 dist 保留 | `remote-readback.json`、`dist/` |
| AMBP current | r7 `2026.12.22-r7`、bundle digest `141aac46…d159`、`scope_state=OPEN` 未變 | `AMBP/current/current-status.json`、`verification/AMBP-R7-ACCEPTANCE.md` |
| Release 證據 | 建置、tests、verifiers、wheel／plugin readback、private install/rollback、secret scan、Release 與 remote readback 具名保存 | `evidence/release-v0.2.1/` |
| Toolchain binding audit | `toolchain_bindings=true`；engine digest、lock SHA-256、profile SHA-256、版本 rebind 一致 | `release-verification.json`、`audit-remediation.json` |
| 本地衛生 | `.tmp`（96 entries／13,020 files／1,794.99 MB）與 2 個 `__pycache__` 清理；`credential helper` 位於 repo 外並於最後推送後刪除 | `audit-remediation.json`、`closeout-audit.json` |

### 1.1 本輪 post-release audit 發現與修補

- **發現：** v0.2.1 初次建置後，`stack/toolchain.lock.json` 的 `cnpgp-local-engine` digest、`profiles/production/godot-hybrid-3d-active.json` 的 `lock_digest`、`evidence/toolchain-install/lock-profile-update.json` 的 `lock_sha256`／`active_profile_sha256`／`version_rebind` 仍保留 LF 正規化前或前一版本的數值，與 committed bytes 不一致。
- **修補：** 重新計算 engine source-tree digest `abd48c59…`、lock raw SHA-256 `ebaf51fe…`、active-profile SHA-256 `bd32610a…`，同步 `version_rebind.to_version=0.2.1`；並在 `scripts/verify_release.py` 新增 fail-closed `toolchain_bindings` 檢查（engine digest basis、lock/profile/update SHA-256、rebind 版本與 digest）。
- **重新發布：** 重建 dist/plugin/manifest，重新跑全部 verifiers／readbacks；更新 tag `v0.2.1` 指向 release commit `cf42873…`（歷史 `v0.1.0`、`v0.2.0` 未動），替換 GitHub Release 6 個 assets 並讀回 SHA-256 一致。
- **判定：** 原問題屬本地 provenance 自洽性漂移，不影響遊戲 runtime 與 AMBP r7 內容；現已修補、強化檢查並重新發布，無殘留阻斷。

## 2. 驗證結果

| 檢查 | 結果 | 證據 |
|---|---|---|
| Python tests | 83 passed | `evidence/release-v0.2.1/pytest.txt` |
| R1 / R2 Node tests | 5/5、7/7 PASS | `evidence/release-v0.2.1/node-r1.txt`、`node-r2.txt` |
| Full-landing verifier | `CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7`、ok=true | `full-landing-verification.json` |
| AMBP upgrade verifier | PASS（`STRUCTURAL_OK_NOT_FORMAL`） | `ambp-verification.json` |
| Full-landing guard | `STRUCTURAL_PASS_ONLY`、errors=[] | `full-landing-guard.json` |
| Full-stack verifier | `FULLSTACK_LOCAL_VERIFIED_COMPLETE`、completion=true | `fullstack-verification.json` |
| Toolchain adjudication verifier | PASS | `toolchain-adjudication-verification.json` |
| Release toolchain bindings | `toolchain_bindings=true` | `release-verification.json` |
| Release verifier | `RELEASE_VERIFIED_LOCAL_STRUCTURAL`、errors=[] | `release-verification.json` |
| Wheel／plugin／plugin ZIP readback | `0.2.1`／`MAIN_PRIMARY_RELEASED_V0_2_1` | `wheel-version-readback.json`、`wheel-entrypoint-version-readback.json`、`plugin-version-readback.json`、`plugin-zip-version-readback.json` |
| Private install／LKG rollback | 真實 v0.1.0 baseline → v0.2.1 candidate → rollback v0.1.0 PASS | `install-*.json`、`lkg-rollback.json`、`rollback-version-readback.json` |
| Secret scan | 主樹與 plugin tree 皆 0 findings（bounded high-confidence） | `secret-scan.json`、`secret-scan-plugin-tree.json` |
| GUT／gameplay 回歸 | GUT 10/10（313 asserts）、gameplay 40/40 | `gut.log`、`gameplay-cases-results.json`（繼承自 r7 final regression） |

所有新驗證均為背景／headless；無前景 Godot 視窗、無實體鍵鼠、未修改規則或歷史發布。

## 3. Manifest 與回滾

- Release 上傳的 `DELIVERY-MANIFEST.json` 是 tag commit 當下的發布快照；後續 readback／closeout 文件提交只更新 `main` 的 manifest／evidence，不回寫已發布 tag、Release 或 assets。
- 產品回滾：歷史 tag／Release `v0.2.0`、`v0.1.0`（immutable）。
- AMBP 回滾：`AMBP/archive/sources-2026.12.21-r6.json` + `AMBP/archive/bundle-2026.12.21-r6/`（或更早 archive）。
- Private delivery 回滾：`evidence/release-v0.2.1/lkg-rollback.json`。
- 工具鏈回滾：`evidence/toolchain-install/ROLLBACK.md`。

### 3.1 本地工程衛生清理（2026-12-22）

- 已刪除 `.tmp/`（ignored）：96 entries、13,020 files、約 1,794.99 MB，內容為本次及先前 QA 的臨時 render／delivery／runtime 輸出；無 tracked 檔案或 strict verifier 依賴 `.tmp/`。清理後重新執行 pytest、Node、full-landing、AMBP、guard、fullstack、adjudication verifiers 全部 PASS。
- 已刪除 `scripts/__pycache__/` 與 `src/cnpgp/__pycache__/`（2 個目錄、5 個 `.pyc`）。
- 已保留 `.toolchain/installed/`（13,891 files、1,983.17 MB）與 `.toolchain/delivery/`（96 files、703.35 MB）供嚴格 verifier 與本地 headless 重跑；`.toolchain/downloads/` 不存在。
- 已保留歷史 `dist/*0.1.0*`、`dist/*0.2.0*` 產物；v0.1.0／v0.2.0 tags／Releases／assets 未改寫。
- 暫存 credential helper 位於 repo 外的 `AES_Workspace/research/cnpgp-v021-release-recut-tmp`，已於最後 push 後刪除；secret scan 0 findings。

### 3.2 Windforge Expedition Windows 最終驗收 EXE

- 交付檔：`.toolchain/delivery/acceptance-v0.2.1/WindforgeExpedition-v0.2.1-win64.exe`（105,157,232 bytes；SHA-256 `41776b6be3714e0269090e105af0e0cc52aa8261b7a6baf6d09634ab931127aa`）。
- 由 `scripts/package_windforge_exe.py` 以背景 headless Godot 4.8 匯出，單一 EXE 內嵌 PCK；`binary_format/embed_pck=true`、`application/modify_resources=true`；PE metadata 為 `FileVersion 0.2.1.0` / `ProductVersion 0.2.1` / `ProductName Windforge Expedition`。
- 乾淨目錄只放此單一 EXE 後執行 `--headless --quit-after 6`：exit 0、stdout `WINDFORGE_READY phase=TITLE version=0.2.1 art_profile=painted-frontier`、無外部 `.pck`。實際視覺／音訊／手感由使用者雙擊 EXE 做最終驗收。
- 說明與證據：`ACCEPTANCE-v0.2.1-WINDFORGE-EXE.md`、`evidence/acceptance-v0.2.1/exe-package.json`、`clean-room-recheck.json`、`file-version-info.json`。

## 4. 限制與非阻斷可選項

- 全部證據為 `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`／`TEST_ENV_ONLY_LOCAL_STRUCTURAL`，不是 host attestation、PA-ASES J5、formal qualification、人類偏好、Steam/store 上架或 OSS 授權。
- 作品授權維持 `LicenseRef-CNPGP-Proprietary-Pending`（全部權利保留）。
- 外部獨立評測、J5／宿主簽章、OSS 授權選擇、Steam/store 提交維持非阻斷 Owner／外部決策。
- 本次 release 的 toolchain readback 為 AES 0.9.0/r10、CKRS 0.6.0、Compiler 0.4.0、FDE 0.2.0；歷史 full-stack receipts 的 AES 0.6.0/r7 保持歷史 provenance，不冒充 recompile／reinstall。

**最終狀態：** `MAIN_PRIMARY_RELEASED_V0_2_1 / RELEASE_VERIFIED_LOCAL_STRUCTURAL / TOOLCHAIN_BINDINGS_VERIFIED / FULL_LANDING_VERIFIED_LOCAL_R7 / REMOTE_READBACK_VERIFIED / HISTORY_V0_1_0_V0_2_0_IMMUTABLE / AMBP_R7_CURRENT / LOCAL_HYGIENE_CLEAN / BACKGROUND_ONLY / SESSION_CLOSED`


## R8 Amendment Note

The verifier-state wording in this historical closeout describes the v0.2.1 snapshot only; current main is AMBP `2026.12.23-r8`, `CNPGP_FULL_LANDING_VERIFIED_LOCAL_R8`, with closed R-A1..R-D2 evidence under `evidence/r8/`. Historical tags/release assets remain immutable.
