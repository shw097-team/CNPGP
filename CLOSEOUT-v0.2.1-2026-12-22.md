# CNPGP — Session CLOSEOUT（v0.2.1 Main Primary Release）

> **結案日期：** 2026-12-22（Asia/Taipei）  
> **Product／main-primary：** `CNPGP 0.2.1` / `MAIN_PRIMARY_RELEASED_V0_2_1`  
> **Release commit：** `08bf5a7223fcdd48366e0cc5646650681a6f5b08`  
> **Annotated tag `v0.2.1` object：** `b668447589321428b53102e74d3276f73b06ff2b`  
> **GitHub Release：** id `492059356`，<https://github.com/shw097-team/CNPGP/releases/tag/v0.2.1>  
> **證據上限：** `TEST_ENV_ONLY_LOCAL_STRUCTURAL`；`formal_qualification=false`、`host_authenticity_verified=false`。

## 1. 審計結論

| 項目 | 結論 | 證據 |
|---|---|---|
| 套件／CLI／plugin 版本 | 已升格並讀回 `0.2.1` / `MAIN_PRIMARY_RELEASED_V0_2_1` | `dist/ARTIFACTS.json`、`evidence/release-v0.2.1/*version-readback.json` |
| HTTP／git 遠端合併 | `main` 與 tag `v0.2.1` 已推送；tag peeled commit 為 `08bf5a7…` | `evidence/release-v0.2.1/remote-readback.json` |
| GitHub Release／assets | Release id `492059356`；6 assets 的 size 與 SHA-256 全部讀回一致 | `evidence/release-v0.2.1/github-release.json`、`remote-readback.json` |
| 首頁／Agents 重構 | `README.md`、`AGENTS.md` 已按 v0.2.1、AMBP r7 與 Owner 邊界重構 | `README.md`、`AGENTS.md`、`RELEASE-v0.2.1.md` |
| 歷史 immutable | `v0.1.0` tag object `8905ccc…`、`v0.2.0` tag object `0dd911c…` 未改寫；歷史 dist 保留 | `remote-readback.json`、`dist/` |
| AMBP current | r7 `2026.12.22-r7`、bundle digest `141aac46…d159`、`scope_state=OPEN` 未變 | `AMBP/current/current-status.json`、`verification/AMBP-R7-ACCEPTANCE.md` |
| Release 證據 | 建置、tests、verifiers、wheel／plugin readback、private install/rollback、secret scan、Release 與 remote readback 具名保存 | `evidence/release-v0.2.1/` |
| 本地衛生 | 本次 `.tmp/release-v0.2.1*` 測試目錄已清理；憑證 helper 置於 repo 外並於最後推送後刪除 | 結案實際檢查 |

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
| Release verifier | `RELEASE_VERIFIED_LOCAL_STRUCTURAL`、errors=[] | `release-verification.json` |
| Wheel／plugin／plugin ZIP readback | `0.2.1`／`MAIN_PRIMARY_RELEASED_V0_2_1` | `wheel-version-readback.json`、`wheel-entrypoint-version-readback.json`、`plugin-version-readback.json`、`plugin-zip-version-readback.json` |
| Private install／LKG rollback | 真實 v0.1.0 baseline → v0.2.1 candidate → rollback v0.1.0 PASS | `install-*.json`、`lkg-rollback.json`、`rollback-version-readback.json` |
| Secret scan | 主樹與 plugin tree 皆 0 findings（bounded high-confidence） | `secret-scan.json`、`secret-scan-plugin-tree.json` |
| GUT／gameplay 回歸 | GUT 10/10（313 asserts）、gameplay 40/40 | `gut.log`、`gameplay-cases-results.json`（繼承自 r7 final regression） |

所有新驗證均為背景／headless；無前景 Godot 視窗、無實體鍵鼠、未修改規則或歷史發布。

## 3. Manifest 與回滾

- Release 上傳的 `DELIVERY-MANIFEST.json` 是 tag commit `08bf5a7…` 的發布快照；後續 readback／closeout 文件提交只更新 `main` 的 manifest／evidence，不回寫已發布 tag、Release 或 assets。
- 產品回滾：歷史 tag／Release `v0.2.0`、`v0.1.0`（immutable）。
- AMBP 回滾：`AMBP/archive/sources-2026.12.21-r6.json` + `AMBP/archive/bundle-2026.12.21-r6/`（或更早 archive）。
- Private delivery 回滾：`evidence/release-v0.2.1/lkg-rollback.json`。
- 工具鏈回滾：`evidence/toolchain-install/ROLLBACK.md`。

## 4. 限制與非阻斷可選項

- 全部證據為 `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`／`TEST_ENV_ONLY_LOCAL_STRUCTURAL`，不是 host attestation、PA-ASES J5、formal qualification、人類偏好、Steam/store 上架或 OSS 授權。
- 作品授權維持 `LicenseRef-CNPGP-Proprietary-Pending`（全部權利保留）。
- 外部獨立評測、J5／宿主簽章、OSS 授權選擇、Steam/store 提交維持非阻斷 Owner／外部決策。
- 本次 release 的 toolchain readback 為 AES 0.9.0/r10、CKRS 0.6.0、Compiler 0.4.0、FDE 0.2.0；歷史 full-stack receipts 的 AES 0.6.0/r7 保持歷史 provenance，不冒充 recompile／reinstall。

**最終狀態：** `MAIN_PRIMARY_RELEASED_V0_2_1 / RELEASE_VERIFIED_LOCAL_STRUCTURAL / FULL_LANDING_VERIFIED_LOCAL_R7 / REMOTE_READBACK_VERIFIED / HISTORY_V0_1_0_V0_2_0_IMMUTABLE / AMBP_R7_CURRENT / BACKGROUND_ONLY / SESSION_CLOSED`
