# Owner Authorization — CNPGP v0.2.2 Main Primary Release

日期：2026-12-22（Asia/Taipei）
Authority：current user explicit directive in this session:
"核准 push b355640 到 https://github.com/shw097-team/CNPGP.git 的 main；你使用憑證把「升級新版」升格為主用並發布，併入MAIN，連帶把相關測試證據也上推；然後把REPO首頁的README和AGENTS，進行「升級新版」對應的完整重構升級。"

## 生效範圍

- 將 2026-12-22 AES 全棧 LOOP 審查修補後的升級內容（AMBP r7 truth repair bundle digest `393f3241096759ae797e721c9e51bdd13114408d2cd526632aef7d3344bd5b50`、capability registry GPCR 23、provider identity crosswalk、還原 v0.2.0 歷史 dist bytes、README/AGENTS 完整重構）升格為 CNPGP `0.2.2`、`MAIN_PRIMARY_RELEASED_V0_2_2`。
- 併入 `main`，建立 annotated tag `v0.2.2` 與 GitHub Release `v0.2.2`，上傳 wheel、plugin ZIP、full ZIP、`SHA256SUMS.txt`、`ARTIFACTS.json`、`DELIVERY-MANIFEST.json` 共 6 assets，並讀回。
- `v0.1.0`、`v0.2.0`、`v0.2.1` tags／Releases／assets 與 AMBP archive r4/r5/r6 保持 immutable。
- 證據上限維持 `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`／`TEST_ENV_ONLY_LOCAL_STRUCTURAL`；不宣稱 host attestation、J5、formal qualification、人類偏好、Steam/store 提交或 OSS 授權選擇。
