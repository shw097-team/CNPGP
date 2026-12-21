# CNPGP AMBP（2026.12.21-r4 · Main-Primary Construction Baseline）

此目錄是 CNPGP 的 Agent-Ready Master Blueprint Package。`sources.json` 是唯一 AMBP 編譯輸入；`bundle/` 是實際 PA-ASES Blueprint Compiler 0.3.5 的四 PACK 產物，禁止手改。

## 狀態與權威

- AMBP revision：`2026.12.21-r4`；`scope_state=OPEN`。
- 狀態：`MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`（本次用戶明示委託將修補升級後的新版 AMBP 升格為主用＋可執行施工）。
- 產品 release 分離：CNPGP `0.1.0`／`v0.1.0` tag/Release 保持歷史 immutable；本 AMBP 升格**不是**新版本軟體發布、formal qualification、host attestation、J5 或付費/安裝/上架授權。
- 證據上限：`TEST_ENV_ONLY_LOCAL_STRUCTURAL`；所有新 U-T/PDQS/HG/lifecycle 目標實作未有實測證據即 `NOT_RUN`／HOLD，不把文件、guard 或工具清單當 PASS。
- 單一責任 Owner：Main（唯一 canonical writer）；AES 控制面、CKRS 研究、PA-ASES compiler/SBB/FDE 各守原權面。
- 舊 `AMBP/archive/sources-2026.12.21-r3.json` 與 `AMBP/archive/bundle-2026.12.21-r3/` 保留為 r3 LKG；回滾用舊 bundle digest `0432c2db…cddd`，不可手改歷史 release。

## 真編譯

```powershell
$env:PYTHONPATH = "C:\Projects\Agent_Workspace\AES_Workspace\AES-PA-ASES\src"
python -B -m pa_ases compile --sources AMBP\sources.json --out AMBP\bundle
```

編譯器版本：PA-ASES Blueprint Compiler **0.3.5**（AES 0.6.0 / AMBP r7、FDE 0.1.1、CKRS 0.5.1 對應 lock）。

目前 r4 bundle：

- revision：`2026.12.21-r4`
- `scope_state`：`OPEN`
- `bundle_digest`：`e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e`
- `content_digest`：見 `bundle/bundle.json`
- 成員：4 PACK + `dag.tsv` + `discovery.json`（compiler 0.3.5 實際產物）

## r4 新增索引

- `MASTER-BLUEPRINT.md`：r4 主施工藍圖（R22–R32、OIRP、SBB/provider、AD-VQA/PDQS、100 lifecycle、DAG、CR/降級/回滾）。
- `TOOLCHAIN-INSTALLATION-ADJUDICATION.md`：外部工具鏈選用/安裝初步裁定；`TG-INSTALL-01` 阻擋 T-U05、`TG-INSTALL-02` 阻擋 T-U06、`TG-INSTALL-03` 阻擋 T-U09；Selected 不等於 Installed。
- `OIRP-ATOMS.jsonl`、`OIRP-COVERAGE.json`、`OIRP-CR-OPEN.md`：原意原子、來源反向追蹤與 CR-01..CR-25。
- `upgrade/lifecycle.tsv`：附錄 A 100 個 lifecycle 項目（001–100，全部 `PENDING_IMPLEMENTATION`）。
- `upgrade/pdqs.tsv`、`upgrade/hard-gates.tsv`：PDQS 60 criteria（Q01.1–Q12.5）＋15 HG（全部 `NOT_RUN`）。
- `upgrade/upgrade-cases.tsv`：U-T01..U-T33 新 regression 清單（除已標 local structural 的 AMBP/guard 檢查外，其餘 NOT_RUN/HOLD）。
- `upgrade/provider-matrix.tsv`：225 個 B.1 + 72 個 B.2 + 49 個 B.3 具名工具/技術/工作流/開源項目列；`stack/provider-registry.json` 為 267 個正規化 provider 名稱之狀態投影（0 新增 Qualified/Active）。
- `upgrade/toolchain-installation-adjudication.json/.tsv`：46 個工具的初步安裝裁定（7 個必須在 T-U04B/TG-INSTALL-01 前實際安裝/嘗試、4 個 T-U06 前、5 個 T-U09 前確認共用可用、7 個按需、14 個預設不裝、8 個既有重用）。
- `upgrade/requirement-coverage.tsv`：R22–R32 → atom / lifecycle / PDQS / U-T / 實作面 / Owner / 狀態。
- `machine/machine_summary.json`、`machine/change_plan.tsv`、`machine/checkrun_contract.tsv`：機器契約投影；正式 gate 仍 HOLD。
- `OWNER-AUTHORIZATION-2026-12-21-AMBP-R4.md`：本次升格授權與邊界。

## 驗證

```powershell
python -B scripts\verify_ambp_upgrade.py --out evidence\ambp-upgrade-r4\verification.json
python -B -m pytest -q -p no:cacheprovider
python -B scripts\secret_scan.py --root .
```

驗收摘要與 destructive/negative 證據見 `verification/AMBP-R4-ACCEPTANCE.md` 與 `evidence/ambp-upgrade-r4/`。

## 邊界

- 保留既有兩款原創 Web 參考遊戲與 0.1.0 engine；Godot Hybrid 3D profile 只是 `SELECTED_NOT_QUALIFIED`，`lock_digest=null`、`qualification_receipt=null` 必須 HOLD。
- 所有外部工具版本/digest/license/smoke/rollback/指派 grant 未取得前，不進 Qualified/Active；不自動下載 latest、不 bulk install、不安裝全域 skills。
- 工具「已選定」不等於「已安裝」；`TG-INSTALL-01/02/03` 與 `AMBP/upgrade/toolchain-installation-adjudication.*` 逐項具名追蹤，未安裝/未嘗試/未留證不得進入 T-U05/T-U06/T-U09。
- PDQS 是 CNPGP 內部候選品質協議，不是 Valve 官方規格，不用訪談/問卷，也不證明人類喜歡或購買意願。
- `scripts/cnpgp_domain_guard.py` 只是 local structural aux；不得當 protected verifier、J5、formal qualification 或 trust root。
