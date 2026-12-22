# Owner Authorization — CNPGP v0.2.1 Main Primary Release

日期：2026-12-22（Asia/Taipei）
Authority：current user explicit directive in this session.

## 原話

> 明確授權新 tag／Release，正式發布：`0.2.1`
>
> 你使用憑證把「升級新版」升格為主用並發布，併入MAIN，連帶把相關測試證據也上推；
>
> 然後把REPO首頁的README和AGENTS，進行「升級新版」對應的完整重構升級。

## 生效範圍

- 將 CNPGP 產品版本由 `0.2.0` 升為 `0.2.1`；release status 升為 `MAIN_PRIMARY_RELEASED_V0_2_1`。
- 以既有 r7 (`2026.12.22-r7`) full-landing 實作、A7/B7 review 與全部回歸／驗收證據為本次發布內容。
- 保留 `v0.1.0` 與 `v0.2.0` tags／GitHub Releases／assets、以及 AMBP 歷史 archive 不改寫。
- 重建 `dist/`（wheel、plugin ZIP、full ZIP）、`plugin-dist/`、`DELIVERY-MANIFEST.json` 與 `evidence/release-v0.2.1/`。
- 使用指定本機憑證推送 main、建立並推送 annotated tag `v0.2.1`、建立 GitHub Release `v0.2.1` 並上傳 6 個資產：wheel、plugin ZIP、full ZIP、`SHA256SUMS.txt`、`ARTIFACTS.json`、`DELIVERY-MANIFEST.json`。
- 完整重構 `README.md` 與 `AGENTS.md` 對齊 v0.2.1 現行狀態；更新 release docs、handoff、contracts 與版號讀回。
- 證據維持 `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`／`TEST_ENV_ONLY_LOCAL_STRUCTURAL`；不宣稱 host attestation、PA-ASES J5、formal qualification、人類偏好、Steam/store submission 或 OSS 授權選擇。
- 憑證只由 workspace 外 helper 讀取；不得進入 repo、log、argv 或任何產物。
