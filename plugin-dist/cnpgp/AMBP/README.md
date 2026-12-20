# CNPGP AMBP（2026.12.21-r3 · 泛用版＋B3 DOGFOOD 修補）

此目錄是 CNPGP 的 Agent-Ready Master Blueprint Package。`sources.json` 是唯一的 AMBP 編譯輸入，`bundle/` 是實際 PA-ASES Blueprint Compiler 0.3.4 產物，禁止手改。

## 編譯

```powershell
$env:PYTHONPATH = "C:\Projects\Agent_Workspace\AES_Workspace\AES-PA-ASES\src"
python -B -m pa_ases compile --sources AMBP\sources.json --out AMBP\bundle
```

## 邊界

- `scope_state` 為 `OPEN`：CNPGP 是泛用 AI Agent 全自動化遊戲製作引擎；不依賴口牙爭霸或任何特定遊戲資料。
- r3 新增 `DOGFOOD-ITER04-B3`、`CNPGP-R21`、`CNPGP-AC-19`：resume 全 digest/journal 綁定、counter/path 硬化、GLOBAL holdout 退化拒收。
- 真 compiler 產生的四 PACK 可能比手寫企畫短；其內容由 `sources.json` 投影。`MASTER-BLUEPRINT.md` 與 `intent-ledger.tsv` 提供更完整的施工索引，但不取代四 PACK 或 OpenSpec 權威。
- 正式執行前仍須解除 host attestation、J5 與 formal provider 准入的 CR；本輪依授權做隔離、可逆、明標 `TEST_ENV_ONLY` 的工程候選施工。

