# CNPGP AMBP（2026.12.21-r5 · Main-Primary Executable Construction Baseline）

此目錄是 CNPGP 的 Agent-Ready Master Blueprint Package。`sources.json` 是唯一 r5 編譯輸入；`bundle/` 是 PA-ASES Blueprint Compiler 0.4.0 的真實產物，禁止手改。r4 bundle/sources/metadata 已完整封存在 `AMBP/archive/`，供歷史審計與回滾。

## 目前狀態（唯一入口）

- **AMBP revision：** `2026.12.21-r5`
- **狀態：** `MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`
- **scope_state：** `OPEN`
- **current stack：** AES `0.9.0` / AMBP `2026.12.21-r10`；CKRS `0.6.0` tree `6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1`；Compiler `0.4.0`；FDE `0.2.0`
- **bundle digest：** `5869006a377dc216b458322241fc9d7544e7dbf16e532113738beb55df0a3018`
- **歷史 baseline：** r4 digest `e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e`（archive；不是 current）
- **證據上限：** `TEST_ENV_ONLY_LOCAL_STRUCTURAL`；`host_authenticity_verified=false`、`formal_qualification=false`。
- **產品 release 分離：** CNPGP `v0.2.0` 已發布歷史保持不變；r5 AMBP 升格**不是**新產品版本、tag、GitHub Release、Steam/store、host attestation、J5、formal qualification 或 license 選擇。

## 單一現行入口

1. `AMBP/OWNER-AUTHORIZATION-2026-12-21-AMBP-R5.md` — 本次 Owner 授權及邊界。
2. `AMBP/MASTER-BLUEPRINT.md` — r5 主施工藍圖與 current truth索引。
3. `AMBP/current/current-status.json` / `.tsv` 與 `AMBP/current/*.tsv` — 由 r4 immutable baseline＋receipts 推導的現行 disposition。
4. `AMBP/r5/semantic-audit.json` — PDQS/RCA 現況 hold；`AMBP/r5/tool-coverage.json` — 346/267/12/255/0/0 工具覆蓋。
5. `AMBP/r5/stack-binding.json` — current AES 0.9.0/r10 與 CKRS tree；`evidence/ambp-upgrade-r5/aes-v090-doctor.json` 是實際 doctor 讀回。
6. `AMBP/r5/acceptance-cases.tsv` — 12 個 r5 AMBP structural acceptance cases；`AMBP/r5/requirement-coverage.tsv` — R33–R44 反向追蹤。
7. `AMBP/HANDOFF-AMBP-R5.md` — 新 session/子代理接手機制。

## 真編譯

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "C:\Projects\Agent_Workspace\AES_Workspace\AES-PA-ASES\src"
python -B -m pa_ases compile --sources AMBP\sources.json --out AMBP\bundle
python -B -m pa_ases bundle-info --bundle AMBP\bundle
```

註：bundle digest 包含 `created_at`；未授權重編時不要任意重跑 compiler。若重編，必須同步更新 current docs/evidence 並重跑 verifier。

## 現況重點（不美化）

- 工具安裝裁定的原文件為 `AMBP/TOOLCHAIN-INSTALLATION-ADJUDICATION.md`（含 `TG-INSTALL-01`／`TG-INSTALL-02`／`TG-INSTALL-03`）；r4 的 `NOT_RUN` 是歷史初步裁定，後續 local smoke receipts 已在 `evidence/toolchain-install/`，但 formal qualification 仍 false。
- **100 lifecycle：** `AMBP/current/lifecycle.tsv` 100 列均有 current disposition 與 claim ceiling；不是 100/100 完成。
- **33 U-T：** `AMBP/current/upgrade-cases.tsv` 為 26 local/headless、2 partial、1 HOLD、2 NOT_RUN、1 Owner N/A、1 NOT_MEASURED；不是 33 PASS。
- **60 PDQS／15 HG：** `AMBP/current/pdqs.tsv`、`hard-gates.tsv` 全部 `HOLD_SEMANTIC_CHAIN`；receipt 的 55 PASS + 5 N/A、HG15 PASS 與 domain `NOT_RUN` 矛盾，85.27 只算 review arms 算術分。
- **RCA：** tutorial-input bug 應屬 `B0_GAME_LOCAL_REPAIR`，自然首次觀察 `UNVERIFIED`；不能稱 B3 共用引擎 Loop B。
- **控制面：** 歷史 fullstack 只有 AES 0.6.0/r7 的 L01 ticket；L02–L10 是 workspace slices；r5 current 已綁 AES 0.9.0/r10，但 per-WP E2E 留待後續授權施工。
- **未完能力：** 背景離屏真實 render、Painted Frontier × Inked Myth 雙美術、Golden Art Library、Windforge 完整探索/採集/修復/Boss 循環、SBB runtime enforcement、自然共用引擎 Loop B 仍未完成。

## 驗證

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "$PWD\src"
python -B scripts\verify_ambp_upgrade.py --out evidence\ambp-upgrade-r5\verification.json
python -B -m pytest -q -rs -p no:cacheprovider
python -B scripts\secret_scan.py --root .
```

完整驗收證據見 `verification/AMBP-R5-ACCEPTANCE.md`、`evidence/ambp-upgrade-r5/`。任何 PASS 都只能是 local structural；target Godot/GPU/audio/PDQS 仍需後續授權施工與真 receipts。

## 歷史檔案標記

- `AMBP/archive/bundle-2026.12.21-r4/`、`sources-2026.12.21-r4.json`、`r4-metadata-2026.12.21/`：r4 LKG，不可改寫。
- `AMBP/HANDOFF-AMBP-R4.md`、`AMBP/OWNER-AUTHORIZATION-2026-12-21-AMBP-R4.md`、root `CLOSEOUT.md`、`CLOSEOUT-v0.2.0-2026-12-21.md` 等：**historical，不代表 r5 current**；只作 provenance。
- `AMBP/upgrade/`：r4 抽取清冊（100/60/15/33/346）保留；current 解讀一律看 `AMBP/current/` 與 `AMBP/r5/`。
