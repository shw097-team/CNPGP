# CNPGP AMBP — 2026.12.22-r7 Full-Landing Executable Construction Baseline

此目錄是 CNPGP 的 Agent-Ready Master Blueprint Package。`AMBP/sources.json` 是 r7 唯一編譯輸入；`AMBP/bundle/` 是 PA-ASES Blueprint Compiler `0.4.0` 的真實產物（不得手改）。r4/r5 的 sources、bundle、OIRP、machine、current、contracts 已完整封存在 `AMBP/archive/`。

## 目前狀態（唯一入口）

- **Revision：** `2026.12.22-r7`
- **驗證狀態：** `CNPGP_FULL_LANDING_VERIFIED_LOCAL`（`TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`）
- **狀態：** `MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`；`scope_state=OPEN`
- **Bundle digest：** `e14fa2458109a3f455c4ded828c20ac41652cbfe77f382b7c4dac39ba91ef29a`
- **Current stack：** AES `0.9.0` / AMBP `2026.12.21-r10`、CKRS `0.6.0` tree `6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1`、Compiler `0.4.0`、FDE `0.2.0`
- **歷史：** r5 (`5869006a…3018`)、r4 (`e7494047…814e`)、r3；r4/r5 archive immutable；`v0.1.0`／`v0.2.0` tags/Release/assets 未移動
- **外部邊界：** 不是新產品 tag/Release、Steam AppID/提交、host attestation/J5、formal qualification、人類偏好或 OSS 授權選擇

## 唯一入口

1. `AMBP/OWNER-AUTHORIZATION-2026-12-21-AMBP-R6.md` — Owner Full-Landing 授權與邊界。
2. `AMBP/MASTER-BLUEPRINT.md` — r7 完整施工藍圖、R45–R57、實際落地與證據索引。
3. `AMBP/current/current-status.json` / `.tsv` 與 `AMBP/current/*.tsv` — 100 lifecycle／33 U-T／60 PDQS／15 HG 的 derived current truth。
4. `AMBP/r7/per-wp-aes-e2e.json` — F02–F10 的 AES 0.9.0/r10 per-WP tickets/grants/ALLOW/DENY/result。
5. `AMBP/r7/semantic-audit.json`、`evidence/windforge/pdqs-receipt.json` — execution-first QA。
6. `AMBP/r7/stack-binding.json`、`AMBP/r7/tool-coverage.json` — stack 與 346/267/12/255/0/0 + local SBB 邊界；`AMBP/TOOLCHAIN-INSTALLATION-ADJUDICATION.md` 與 `TG-INSTALL-01` 收據維持歷史 provenance。
7. `AMBP/HANDOFF-AMBP-R6.md` — 新 session／子代理接手。

## 真編譯

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "C:\Projects\Agent_Workspace\AES_Workspace\AES-PA-ASES\src"
python -B -m pa_ases compile --sources AMBP\sources.json --out AMBP\bundle
python -B -m pa_ases bundle-info --bundle AMBP\bundle
```

註：bundle digest 包含 `created_at`；變更 sources 後由 Main 授權重編並同步 docs/evidence。

## Full-Landing 驗證

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "$PWD\src"
python -B scripts\verify_full_landing.py --out evidence\full-landing-2026-12-21\verification.json
python -B scripts\ambp_full_landing_guard.py
python -B scripts\cnpgp_domain_guard.py --out evidence\windforge\pdqs\guard-result.json
python -B scripts\capture_window_audit.py
python -B scripts\full_landing_runtime.py verify-sbb
python -B -m pytest -q -rs -p no:cacheprovider
```

完整收據入口：`verification/AMBP-R6-ACCEPTANCE.md`、`evidence/full-landing-2026-12-21/`、`evidence/render-capture/`、`evidence/golden-art/`、`evidence/windforge/`、`evidence/sbb-runtime/`、`evidence/store-kit/`。

## 歷史檔案

- `AMBP/archive/sources-2026.12.21-r5.json`、`AMBP/archive/bundle-2026.12.21-r5/`、`AMBP/archive/r5-metadata-2026.12.21/` — r5 LKG。
- `AMBP/archive/bundle-2026.12.21-r4/`、`AMBP/archive/sources-2026.12.21-r4.json`、`AMBP/archive/r4-metadata-2026.12.21/` — r4 LKG。
- `AMBP/HANDOFF-AMBP-R5.md`、`AMBP/OWNER-AUTHORIZATION-2026-12-21-AMBP-R5.md`、r4 handoff/auth 只作 historical provenance；current 一律讀 r7 入口。
- `AMBP/upgrade/` 與 legacy TSV 為 r4 baseline；不改寫，current 解讀只看 `AMBP/current/`、`AMBP/r7/`。
