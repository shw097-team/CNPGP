# CNPGP AMBP — 2026.12.22-r7 Audit-Gap Full Remediation · v0.2.1

此目錄是 CNPGP 的 Agent-Ready Master Blueprint Package。`AMBP/sources.json` 是 r7 唯一編譯輸入；`AMBP/bundle/` 是 PA-ASES Blueprint Compiler `0.4.0` 的真實產物（不得手改）。r4/r5/r6 的 sources、bundle、OIRP、machine、current、contracts 已完整封存在 `AMBP/archive/`。

## 目前狀態（唯一入口）

- **Revision：** `2026.12.22-r7`
- **驗證狀態：** `CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7`（`TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`）
- **狀態：** `MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`；`scope_state=OPEN`
- **Product release：** `CNPGP 0.2.2` / `MAIN_PRIMARY_RELEASED_V0_2_2`（tag／GitHub Release `v0.2.2`；`v0.2.1` 歷史 immutable）
- **Bundle digest：** `393f3241096759ae797e721c9e51bdd13114408d2cd526632aef7d3344bd5b50`
- **Current stack：** AES `0.9.0` / AMBP `2026.12.21-r10`、CKRS `0.6.0` tree `6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1`、Compiler `0.4.0`、FDE `0.2.0`
- **歷史：** r6 (`e14fa245…ef29a`)、r5 (`5869006a…3018`)、r4 (`e7494047…814e`)、r3；r4/r5/r6 archive immutable；`v0.1.0`／`v0.2.0` tags/Releases/assets 未移動
- **外部邊界：** 不是 Steam AppID/提交、host attestation/J5、formal qualification、人類偏好或 OSS 授權選擇

## 唯一入口

1. `AMBP/OWNER-AUTHORIZATION-2026-12-22-AMBP-R7.md`（r7 施工授權）與 `AMBP/OWNER-AUTHORIZATION-2026-12-22-RELEASE-v0.2.1.md`（v0.2.1 發布授權）。
2. `AMBP/MASTER-BLUEPRINT.md` — r7 完整施工藍圖、R01–R63、實際落地與證據索引。
3. `AMBP/current/current-status.json` / `.tsv` 與 `AMBP/current/*.tsv` — 100 lifecycle／33 U-T／60 PDQS／15 HG 的 derived current truth。
4. `AMBP/r7/per-wp-aes-e2e.json` — F02–F10 的 AES 0.9.0/r10 per-WP tickets/grants/ALLOW/DENY/result。
5. `AMBP/r7/semantic-audit.json`、`evidence/windforge/pdqs-receipt.json` — execution-first QA。
6. `AMBP/r7/stack-binding.json`、`AMBP/r7/tool-coverage.json`、`stack/capability-registry.json` — stack、346/267/12/255/0/0 邊界與能力層 registry；`AMBP/TOOLCHAIN-INSTALLATION-ADJUDICATION.md` 與 `TG-INSTALL-01` 收據維持歷史 provenance。
7. `AMBP/HANDOFF-AMBP-R7.md`、`verification/AMBP-R7-ACCEPTANCE.md` — 接手與驗收。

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
python -B scripts\verify_capability_registry.py
python -B scripts\capture_window_audit.py
python -B scripts\full_landing_runtime.py verify-sbb
python -B -m pytest -q -rs -p no:cacheprovider
```

完整收據入口：`verification/AMBP-R7-ACCEPTANCE.md`、`evidence/full-landing-2026-12-21/`、`evidence/render-capture/`、`evidence/golden-art/`、`evidence/windforge/`、`evidence/sbb-runtime/`、`evidence/store-kit/`。

## 歷史檔案

- `AMBP/archive/sources-2026.12.21-r6.json`、`AMBP/archive/bundle-2026.12.21-r6/`、`AMBP/archive/r6-metadata-2026.12.21/` — r6。
- `AMBP/archive/sources-2026.12.21-r5.json`、`AMBP/archive/bundle-2026.12.21-r5/`、`AMBP/archive/r5-metadata-2026.12.21/` — r5 LKG。
- `AMBP/archive/bundle-2026.12.21-r4/`、`AMBP/archive/sources-2026.12.21-r4.json`、`AMBP/archive/r4-metadata-2026.12.21/` — r4 LKG。
- `AMBP/HANDOFF-AMBP-R6.md`、`AMBP/HANDOFF-AMBP-R5.md`、舊 authorization 只作 historical provenance；current 一律讀 r7 入口。
- `AMBP/upgrade/` 與 legacy TSV 為 r4 baseline；不改寫，current 解讀只看 `AMBP/current/`、`AMBP/r7/`。
