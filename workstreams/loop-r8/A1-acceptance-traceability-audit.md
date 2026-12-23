# R8A1 — CNPGP AMBP Acceptance & Traceability Audit / R8 Remediation Design

> **Lane:** R8A1（acceptance/traceability）  
> **Mode:** READ_ONLY_AUDIT + 設計；本檔為本 lane 唯一寫入檔。  
> **Inspection root:** `C:\Projects\Agent_Workspace\CNPGP_Workspace`  
> **Inspected baseline:** AMBP `2026.12.22-r7`；bundle digest `393f3241096759ae797e721c9e51bdd13114408d2cd526632aef7d3344bd5b50`；產品 `0.2.2`。  
> **Claim ceiling:** 本 lane 未執行 canonical 修改、未 commit/push、未讀取憑證；本檔所有未 fresh 重跑者標 `UNVERIFIED`，設計項目標 `DESIGN_ONLY / UNVERIFIED`。證據標記：`[FACT]` 直接讀取/複算；`[HYPOTHESIS]` 可行推論；`[UNVERIFIED]` 尚未重跑或需 Main 實作後確認。

## 0. 最終裁決（FAIL-CLOSED）

- `[FACT]` **R-A1 成立（P0）**：`AMBP/current/upgrade-cases.tsv` 的 33 個 `U-T01..U-T33` 全被寫成 `PASS_LOCAL_FULL_LANDING`，但唯一 evidence_ref 全為 `evidence/windforge/qa/execution-records.json`；該檔只有 60 個 Q criteria + 15 個 HG，`evidence/windforge/qa/raw/` 也只有 75 個 Q/HG raw，沒有 U-T record（見 §2）。
- `[FACT]` **R-A2 成立（P0）**：`AMBP/r7/acceptance-cases.tsv` 52/83 oracle 與 `sources.json` 的 `acceptance_cases[].expected` 不同（19 legacy AC + 33 U-T）；`AMBP/r7/requirement-coverage.tsv` 的 `r7_case_ids` 只引用 6/83 cases、`task_ids` 只引用 9/56 DAG tasks，R01–R21 與 R22–R44 仍是區間模板（見 §3）。
- `[FACT]` **R-A3 成立（P1）**：83 列中有 64 列 `HISTORICAL_BASELINE_NOT_R7_EXECUTION`（19 legacy AC + 33 U-T + 12 R5）；其餘 19 列雖標 R7 re-verified/new，但 **0/83 列有 case-addressed command raw**：13 列 R6 共用 `execution-records.json`（不含 R6 ID），6 列 R7 指向 rubric/audio/lifecycle summary/requirement coverage/semantic audit 等彙總或自指文件（見 §4）。
- `[FACT]` 現行 verifier 對「案例」只驗檔名存在與狀態字串：`scripts/verify_full_landing.py:240-247` 對 33 U-T 不驗 raw/argv/exit/hash；`:271-281` 對 requirement coverage 只驗至少有一個 ref 存在；`:282-289` 對 83 acceptance 只驗 evidence 路徑存在。因此現行 `CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7` 不能證明 R-A1/A2/A3 關閉。
- `[FACT]` R7 builder 會主動製造此三缺口：`scripts/build_ambp_r7.py:289-313` 從 r6 TSV 複製 oracle 而非用 `sources.json` expected；`:295-297` 把不存在的 evidence 靜默替換成 `lifecycle-summary.json`；`:386-396` 無執行即把 33 U-T 全部改成 PASS 並指向同一 execution-records。
- `[FACT]` `scripts/r7_postrelease_truth_repair.py:31-139` 只 patch sources 並重編 bundle，未重建 `AMBP/r7/acceptance-cases.tsv` 或 `requirement-coverage.tsv`；因此 v0.2.1 post-release sources 修補與 r7 表之間仍有漂移。

**R8A1 要求：** 先由 Main 建立並真跑 83 個 case-addressed execution records（其中 33 U-T 亦同步為 current upgrade receipt），再由 builder 產生 acceptance/upgrade/requirement 三張表；禁止再由 builder 硬寫 PASS 或由 verifier 只驗 summary 檔存在。

---

## 1. 範圍、輸入與不可變前設

### 1.1 本次唯讀檢查輸入

- `AMBP/sources.json`（1,782 行；`acceptance_cases` 從 L2 起、`dag` L672、`requirements` L1201）
- `AMBP/bundle/bundle.json`、`AMBP/bundle/dag.tsv`、`AMBP/bundle/discovery.json`
- `AMBP/r7/acceptance-cases.tsv`（84 行=1 header+83 rows）、`AMBP/r7/requirement-coverage.tsv`（64 行=1 header+63 rows）
- `AMBP/current/upgrade-cases.tsv`（34 行=1 header+33 rows）、`lifecycle.tsv`、`pdqs.tsv`、`hard-gates.tsv`、`current-status.json`
- `evidence/repair-r7-2026-12-22/`、`evidence/windforge/qa/`、`evidence/lifecycle/`、`evidence/browser/`、`evidence/render-capture/`、`evidence/assets-3d/`、`evidence/art-direction/`、`evidence/golden-art/`、`evidence/store-kit/`、`evidence/delivery-fullstack/`、`evidence/supply-chain/`、`evidence/ambp-upgrade-r4/`、`evidence/aes-per-wp/`
- `research/audit-v021-2026-12-22/findings.json`（R-A1/R-A2/R-A3）
- 腳本：`build_ambp_r7.py`、`build_r7_evidence.py`、`r7_postrelease_truth_repair.py`、`qa_execution_runner.py`、`build_full_landing_qa.py`、`verify_full_landing.py`、`ambp_r5_guard.py` 及 `tests/` 下現有測試名稱/行號。

### 1.2 不可變／不變量

- `[FACT]` R7 現行 `AMBP/r7/acceptance-cases.tsv`、`AMBP/r7/requirement-coverage.tsv`、`AMBP/r7` 其他 metadata 屬 r7 historical provenance；R8 不可回寫，應另建 `AMBP/r8/` 並在 `AMBP/archive/` 保存 r7 bundle/sources/current snapshot。
- `[FACT]` 現行 `verify_full_landing.py:36-40` 只驗 r4/r5/r6 archive；R8 verifier 必須新增 r7 archive digest 驗證，且不可用 R8 builder 重跑 `build_ambp_r7.py`（該 builder 會以 r6 archive 為 base，覆蓋掉 post-release `r7_postrelease_truth_repair.py` 的 sources 修補）。
- `[FACT]` 所有 R8 case execution 必須是背景／headless／無前景視窗／無實體鍵鼠：沿用既有 `browser-e2e.mjs:163-191`（`--headless=new`、`windowsHide`）、`run_windforge_journey.py`（`--headless` + AgentKit loopback）、`run_rendered_journey.py`（`SW_HIDE`、`CREATE_NO_WINDOW`、`--display-driver windows --rendering-driver opengl3_angle --audio-driver WASAPI --position 8000,4000`，見其 L5-8、L282、L301-303）。
- `[HYPOTHESIS]` R8 可維持「一份 case record 對應一個 case_id」；33 U-T 是 83 acceptance 的子集，因此同一份 record 可同時餵養 `AMBP/r8/acceptance-cases.tsv` 與 `AMBP/current/upgrade-cases.tsv`，不需重跑兩套。

---

## 2. R-A1 精確盤點：33 U-T 無 case raw

### 2.1 現況 count 與格式

| 檔案 | rows / 關鍵事實 | 行號 locators |
|---|---|---|
| `AMBP/current/upgrade-cases.tsv` | 33 data rows；headers `case_id,test,expected,source_status,execution_status,current_disposition,claim_ceiling,evidence_ref`；33/33 `source_status=NOT_RUN`、`execution_status=current_disposition=PASS_LOCAL_FULL_LANDING`、`evidence_ref=evidence/windforge/qa/execution-records.json` | header L1；U-T01 L2；U-T10 L11；U-T20 L21；U-T33 L34 |
| `evidence/windforge/qa/execution-records.json` | keys：`schema_version, kind, subject_digest, build_digest, claim_scope, criteria[60], hard_gates[15]`；criteria 為 55 PASS + 5 N/A；hard_gates 15 PASS；**無 `U-T` 字串、無 `U-T` list/record** | `scripts/build_full_landing_qa.py:395-402` 只寫 criteria/hard_gates；`:303-320` 只建 60 Q；`:351-394` 只建 15 HG |
| `evidence/windforge/qa/raw/` | 75 files：`Q01.1..Q12.5` 60 + `HG01..HG15` 15；無 U-T | `scripts/build_full_landing_qa.py:283-287`、`:366-370` |
| `AMBP/r7/acceptance-cases.tsv` U-T01..U-T33 | 33 rows 全 `HISTORICAL_BASELINE_NOT_R7_EXECUTION`；status 分佈：`NOT_RUN` 21、`HOLD` 4、`PARTIAL_LOCAL_STRUCTURAL_R4` 4、`PASS_LOCAL_STRUCTURAL_R4` 4 | L21 U-T01；L53 U-T33 |
| `evidence/ambp-upgrade-r4/` | 只有 `baseline-summary.json`、`version-preflight.txt`、`pytest.txt`、`node-r1/r2.txt`、`browser-e2e.txt`、`verification.json` 等情境彙總；非 U-T per-case raw | `evidence/ambp-upgrade-r4/baseline-summary.json` 記載 U-T01 等 membership，但無 33-case record schema |
| `scripts/build_ambp_r7.py` | L386-396 讀取 `AMBP/archive/r6-metadata-2026.12.21/current/upgrade-cases.tsv`，無條件把 33 列改成 `PASS_LOCAL_FULL_LANDING` 並把 evidence 改成 `evidence/windforge/qa/execution-records.json`；無 subprocess、無 case_id 執行、無 raw 寫入 | `scripts/build_ambp_r7.py:386-396` |
| `scripts/verify_full_landing.py` | 對 upgrade cases 只驗 `current_disposition/execution_status` 字串與 `(root / evidence_ref).is_file()` | `scripts/verify_full_landing.py:240-247` |
| `scripts/qa_execution_runner.py` | 只接受 `Q01..Q12` 與 `HG01..HG15`；`--case U-T01` 會落到 unknown/invalid index，不能產生 U-T raw | `scripts/qa_execution_runner.py:99-184`、`:187-203`、`:206-252` |

### 2.2 因果鏈（RCA，皆 `[FACT]`）

1. **直接原因**：`build_ambp_r7.py:386-396` 是「狀態投影器」卻硬寫 PASS，且把全體 33 列統一指向一個不含 U-T 的彙總檔。
2. **驗證失明**：`verify_full_landing.py:240-247` 只檢查 evidence path 存在，不檢查 record 中是否有對應 case ID、command/argv/exit/raw hash、build/subject digest，也不檢查 raw 是否含該 case。
3. **缺 runner**：`qa_execution_runner.py` 沒有 U-T branch；`build_r7_evidence.py` 只建 audio/lifecycle/size-load（L76-289），完全沒有 U-T executor。
4. **歷史遮蔽**：`AMBP/r7/acceptance-cases.tsv:21-53` 對 U-T 仍保留 NOT_RUN/HOLD/PARTIAL；builder 的 current overlay 與 acceptance 表互相矛盾，但兩個檔都未被 verifier cross-check 狀態一致性。

### 2.3 R-A1 關閉判準

- `[FACT]` 關閉必須同時滿足：
  1. 33 個 U-T 各有一份 `record.json`，其 `case_id` 精確匹配，`status=PASS`，且 record 指向的 `raw.json` / stdout/stderr 存在且 SHA-256 一致；
  2. record 的 `subject_digest`、`build_digest`、`oracle_ref/oracle_sha256` 與 R8 oracle registry/current build 一致；
  3. `AMBP/current/upgrade-cases.tsv` 33 列全部由 record 推導；`source_status` 可保留 baseline 標記，但 current `execution_status/current_disposition` 不得早於 record；
  4. `verify_full_landing.py` 新 verifier 必須拒絕任何缺 U-T record 或 raw 的「33/33 PASS」。

---

## 3. R-A2 精確盤點：oracle mismatch 與模板化追溯

### 3.1 52/83 oracle mismatch 的完整分解（`[FACT]`）

- `AMBP/sources.json` 的 `acceptance_cases` 共 83 列（L2 起；CNPGP-AC-01 L5、U-T01 L81、U-T33 L209、R5-AC-01 L213、R6-AC-01 L261、R7-AC-01 L313）。
- `AMBP/r7/acceptance-cases.tsv` 共 83 列，header 為 `id,status,scope,oracle,evidence,r6_disposition,r7_disposition`。
- 以 `TSV.oracle == sources.acceptance_cases[].expected` 逐列比對，**52 列不同、31 列相同**：
  - `CNPGP-AC-01..19`：19/19 不同；
  - `U-T01..U-T33`：33/33 不同；
  - `CNPGP-R5-AC-01..12`：12/12 相同；
  - `CNPGP-R6-AC-01..13`：13/13 相同；
  - `CNPGP-R7-AC-01..06`：6/6 相同。
- 例：`CNPGP-AC-01` sources expected 為「真 PA compiler 產四 PACK、bundle digest 與 HOLD 缺件記錄」，r7 oracle 為「real PA compile + bundle digest」；`U-T01` sources 為長句含 54 Python/12 Node/Edge E2E，r7 為長句縮寫「actual repo baseline...」；R5/R6/R7 因直接 copy `R7_AC`/r6 TSV 而一致。

### 3.2 生成 root cause（`[FACT]`）

- `scripts/build_ambp_r7.py:289-313`：
  - L290 讀 `AMBP/r6/acceptance-cases.tsv` 的 rows；
  - L299 用 `row[idx6["oracle"]]`，**不是** `sources["acceptance_cases"]` 的 `expected`；
  - L295-297 如 `(ROOT / ev).is_file()` 為 False，就把 evidence 換成 `evidence/repair-r7-2026-12-22/lifecycle-summary.json`；
  - L301 對非 R6-AC 列一律給 `HISTORICAL_BASELINE_NOT_R7_EXECUTION`；
  - L311-312 對 R7_AC 六列直接給 `PASS_LOCAL_R7_FULL_LANDING`，未執行。
- `[FACT]` 上述 fallback 實際改寫 **14 列** evidence：
  - `CNPGP-AC-03`、`CNPGP-AC-17`（原為目錄 `evidence/assets`、`evidence/delivery`，`is_file()` false）；
  - `U-T07`、`U-T21`、`U-T22`（原為不存在的 `tests/test_ambp_upgrade.py`、`tests/test_domain_guard.py`）；
  - `CNPGP-R5-AC-01..09`（原為不存在的 `tests/test_ambp_r5_guard.py`）。
  - 這表示「檔案存在」綠燈的一部分其實來自靜默換證據，不是實作修正。

### 3.3 requirement-coverage 模板化（`[FACT]`）

`AMBP/r7/requirement-coverage.tsv` 63 rows（L2-R01 .. L64-R63），header：
`req_id	atom_ids	r7_case_ids	task_ids	contract_surface	evidence_refs	current_status`

| 檢查 | 結果 |
|---|---|
| case_ids 被引用數 | 僅 6 個：`CNPGP-R7-AC-01/02/03/04/05/06`；其餘 **77/83 cases 未被任何 requirement 引用** |
| case_ids 分佈 | `R7-AC-04` 24 次、`R7-AC-06` 22 次、`R7-AC-02` 14 次、`R7-AC-01/03/05` 各 1 次 |
| task_ids 被引用數 | 僅 9/56：`T-R7-01..T-R7-09`；**47/56 DAG tasks 未被引用**（T-R7-00、T01-T12、T-U00-U11、T-R5-00..10、T-R6-00..10） |
| R01–R21（L2-22） | 21 列全部相同：`r7_case_ids=CNPGP-R7-AC-06`、`task_ids=T-R7-04;T-R7-07`、contract_surface/evidence_refs 相同 |
| R22–R44（L23-45） | 23 列全部相同：`r7_case_ids=CNPGP-R7-AC-04`、`task_ids=T-R7-03;T-R7-05`、contract_surface/evidence_refs 相同 |
| R45–R57（L46-58） | 13 列共用同一 contract_surface/evidence refs，task 多為 `T-R7-04` 模板 |
| R58–R63（L59-64） | 6 列才有獨立 R7 case/task 映射（R58→R7-AC-01, R59→R7-AC-02, R60→R7-AC-03, R61→R7-AC-04, R62→R7-AC-05, R63→R7-AC-06） |
| separator | r7 用 `;`（如 L59 `T-R7-02;T-R7-06`），r5/r6 用 `,`（如 `AMBP/r6/requirement-coverage.tsv` task_ids `T-R6-01` 單值，r5 多值為逗號）；schema 不一致 |
| `atom_ids` | 目前與 `OIRP-ATOMS.jsonl` 的 `mapped_requirements` 比對 **0 mismatch**；R01–R21 標 `NO_OIRP_ATOM_PRE_R4_HISTORICAL`（此部分可信，勿重蹈模板化） |
| 其他分佈 | `contract_surface` 僅 4 種、`evidence_refs` 僅 11 種；R01–R21 與 R22–R44 全是模板 |

### 3.4 可用的真映射種子

- `AMBP/upgrade/requirement-coverage.tsv` 有 R22–R32 的真 `case_ids`（例如 R22→`U-T03,U-T04,U-T06,U-T26`；R24→`U-T07,U-T08,U-T28`），但沒有 `task_ids`。
- `AMBP/r5/requirement-coverage.tsv` 有 R33–R44 的真 case+task 映射（逗號分隔）。
- `AMBP/r6/requirement-coverage.tsv` 有 R45–R57 的真 case+task 映射（單值 task，分隔符待正規化）。
- `AMBP/r7/requirement-coverage.tsv:59-64` 有 R58–R63 的真 case+task 映射。
- 因此 R8 不應重新猜 52 組 oracle；oracle 直接由 `sources.json` expected 產生，case 對應由 explicit `trace-links.tsv` 重建。

---

## 4. R-A3 精確盤點：64/83 historical 與「看似通過」的 19 列

`[FACT]` `AMBP/r7/acceptance-cases.tsv` r7_disposition 分佈：

| disposition | 數量 | ID 範圍 |
|---|---:|---|
| `HISTORICAL_BASELINE_NOT_R7_EXECUTION` | 64 | 19 `CNPGP-AC-01..19` + 33 `U-T01..U-T33` + 12 `CNPGP-R5-AC-01..12` |
| `PASS_LOCAL_R7_REVERIFIED` | 13 | `CNPGP-R6-AC-01..13` |
| `PASS_LOCAL_R7_FULL_LANDING` | 6 | `CNPGP-R7-AC-01..06` |

`[FACT]` 即使 19 列被標成 r7 重驗/新驗，仍沒有 case-addressed command raw：

- 13 個 `CNPGP-R6-AC-01..13`（TSV L66-78）的 `evidence` 全部是 `evidence/windforge/qa/execution-records.json`；該檔只有 60 Q + 15 HG，沒有 `CNPGP-R6-AC-*` ID。r7 builder L301 只因 ID 前綴 `CNPGP-R6-AC-` 就寫 `PASS_LOCAL_R7_REVERIFIED`。
- 6 個 `CNPGP-R7-AC-01..06`（TSV L79-84）：
  - AC-01 → `evidence/windforge/pdqs/rubric.json`（設定/文件，不是 command raw）；
  - AC-02 → `evidence/windforge/qa/execution-records.json`（75 Q/HG 彙總，非 83-case raw registry）；
  - AC-03 → `evidence/repair-r7-2026-12-22/audio-cue-sync.json`（兩個 profile 彙總）；
  - AC-04 → `evidence/repair-r7-2026-12-22/lifecycle-summary.json`（100 lifecycle 彙總）；
  - AC-05 → `AMBP/r7/requirement-coverage.tsv`（被驗對象自身）；
  - AC-06 → `AMBP/r7/semantic-audit.json`（self-assertion，非 execution raw）。
- `[FACT]` 83/83 的 evidence 路徑都存在（`verify_full_landing.py:286-289` 會過），但 **0/83** 有符合「case_id + command/argv/cwd/exit/raw hash + 同 build/subject digest」的 per-case record。
- `[FACT]` 現行 `evidence/repair-r7-2026-12-22/final-regression/pytest.txt` 是 `83 passed`，但 post-release 最新證據 `evidence/loops/2026-12-22-aes-fullstack-loop-v021/post-repair/pytest.txt` 是 `90 passed`；`evidence/repair-r7-2026-12-22/verification.json` 的 bundle digest 仍是舊 `141aac46...` 而非當前 `393f3241...`。`[HYPOTHESIS]` 這些是 D2/D10 修補前快照，R8 不可拿它們當 current 來源。

### 4.1 R-A3 判決

- `[FACT]` 「64/83 historical」不是唯一問題；真正的 83/83 分母應是 **83 個 case-addressed raw**，目前為 0/83。
- `[DESIGN_ONLY]` R8 的 `acceptance-cases.tsv` 不得再有 `HISTORICAL_BASELINE_NOT_R7_EXECUTION` / `PASS_LOCAL_R7_REVERIFIED` 這類「無 per-case raw 的 disposition」；若某些 case 真的未跑，只能 `NOT_RUN` 且 verifier fail，不得出現在宣稱 `83/83` 的表。

---

## 5. 現有 raw / evidence 目錄 inventory

| 目錄/檔案 | 實際內容（`[FACT]`） | 可否直接用於 83-case raw？ |
|---|---|---|
| `evidence/windforge/qa/raw/` | 75 JSON：Q01.1-Q12.5 + HG01-HG15；schema 例 `{argv,cwd,exit,id,stderr,stdout}`；stdout 是 `CNPGP_QA_EXECUTION_RESULT` JSON | 否；只覆蓋 PDQS 75 條，不含 U-T / AC / R5 / R6 / R7 cases |
| `evidence/windforge/qa/execution-records.json` | 60 criteria + 15 hard_gates；每條含 `command/argv/cwd/exit/command_raw_ref/command_raw_sha256/evidence_sha256/subject_digest/build_digest` | 只能作為 PDQS/HG producer，不是 83-case registry |
| `evidence/lifecycle/001..100.json` | 100 個 `CNPGP_LIFECYCLE_ITEM_EVIDENCE`；每份有 `item/check/evidence_refs/evidence_sha256` | 不是 83 驗收 case raw；且 R-C1 記錄模板化（本 lane 不展開） |
| `evidence/browser/`、`evidence/browser-r4/` | `browser-report.json` + screenshots；headless Edge CDP；R1 7 shots、R2 8 shots；含 console 錯誤欄位/畫面 sha | 可作 R6/R8 browser cases 的 fresh producer 輸出，但需重跑到 `evidence/r8/browser` 並以報告解析成 case raw |
| `evidence/render-capture/painted-frontier/`、`inked-myth/` | 每 profile 34 檔：report、journey_receipt、windforge_save、24 keyframes、raw stdout/stderr/journey-bridge；`background_only`/window audit/draw_calls/WASAPI 欄位 | 可作 producer 輸出；需以 R8 重跑，且 record 需綁 build digest 與各 case assertion |
| `evidence/repair-r7-2026-12-22/` | `audio-cue-sync.json`、`build-size-load.json`、`lifecycle-summary.json`、final-regression logs、render-capture/performance-budget、remote-readback、secret-scan、verification | 部分可作 producer check 的輸入，但多數是彙總/舊 digest；不是 case records |
| `evidence/assets-3d/` | 35 檔：`report.json`、contact sheet、raw Blender/validator logs（positive/negative） | 可作 U-T09/U-T10/U-T11 producer 輸出；需重跑並綁記錄 |
| `evidence/art-direction/report.json`、`evidence/golden-art/{painted-frontier,inked-myth}/index.json` | dual-art report、golden frames/metrics | 可作 U-T14/R6-AC-01/07 check，不是 case raw |
| `evidence/store-kit/` | metadata、9 screenshots、trailer mp4 | 可作 U-T29/R6-AC-11 check |
| `evidence/delivery-fullstack/`、`evidence/delivery/` | report、install-receipt、local-private-inventory、raw logs | 可作 U-T19/U-T31/AC-17 check；需 fresh build/install/rollback raw |
| `evidence/supply-chain/` | CycloneDX、SPDX、OSV、REUSE 檔案 | 可作 U-T28 check；需 fresh tool runs 與 binary/SBOM 綁定 |
| `evidence/ambp-upgrade-r4/` | baseline-summary 與數個彙總 log | **不是** per-case raw；只歷史證據 |
| `evidence/aes-per-wp/`、`evidence/full-landing-2026-12-21/aes/`、`evidence/sbb-runtime/` | AES 0.9.0/r10 per-WP receipts、state.db、9 SBB decisions | 舊 stack（0.9.0）歷史；R8 需以 AES 0.11.0/r12 新 runner 重跑 |
| `evidence/loops/2026-12-22-aes-fullstack-loop-v021/` | goal/plan/goal-binding/activation/ticket/grant/result、post-repair pytest/verify logs | R7 historical process evidence；不可作為 R8 fresh case raw |

**缺口（`[FACT]`）**：目前沒有 `evidence/r8/`、沒有 83-case registry、沒有 33 U-T runner、沒有 `AMBP/r8/` 或 `AMBP/r8/cases/` raw 目錄、沒有 R8 verifier 對 acceptance/upgrade raw 的逐案檢查。

---

## 6. R8 可執行最小完整方案

### 6.1 新檔／修改邊界（Main 施作；本 lane 僅建議）

| 類別 | 建議路徑 | 目的 |
|---|---|---|
| archive | `AMBP/archive/sources-2026.12.22-r7.json`、`AMBP/archive/bundle-2026.12.22-r7/`、`AMBP/archive/r7-metadata-2026.12.22/` | 先凍結 r7；保持 r7 不可變，才能重編 r8 |
| oracle registry | `AMBP/r8/case-oracles.json`（canonical）+ `contracts/acceptance/r8-case-oracle.schema.json` | 83 case 的 step/command、expected exit、assertion、primary evidence；不得寫死 PASS |
| runner | `scripts/r8_acceptance_runner.py` | 執行單一 case 或 `--all`；背景-only；寫 record/steps/raw；不自行改 status |
| producer builders | `scripts/build_ambp_r8.py`、`scripts/build_r8_acceptance.py`、`scripts/r8_godot_cases.py`、`scripts/r8_aes_control_e2e.py`、`scripts/r8_remote_readback.py`（視需要） | 建 sources/r8 tables/bundle、跑重生成器、GUT/gameplay、AES 0.11.0、remote；既有專用 script 可重用 |
| tables | `AMBP/r8/acceptance-cases.tsv`、`AMBP/r8/requirement-coverage.tsv`、`AMBP/r8/trace-links.tsv`、`AMBP/current/upgrade-cases.tsv`（R8 overlay） | 全部由 record/trace-links pivot 生成，不手寫 PASS |
| verifier | `scripts/verify_acceptance_traceability.py`（或 R8 版 `verify_full_landing.py`） | 驗 83/83 records+raw、33/33 subset、52→0 oracle drift、63 req/56 task closure、negative checks |
| evidence | `evidence/r8/cases/<case_id>/record.json`、`.../step-<nn>.raw.json`、`evidence/r8/producers/...` | case-addressed raw 與 producer 原始輸出 |

### 6.2 資料 schema

#### A. `AMBP/r8/case-oracles.json`（canonical oracle registry）

```json
{
  "schema_version": 1,
  "kind": "CNPGP_R8_CASE_ORACLES",
  "revision": "2026.12.23-r8",
  "cases": {
    "U-T02": {
      "group": "U-T",
      "oracle_kind": "pytest+cli_composite",
      "source_expected_ref": "AMBP/sources.json#/acceptance_cases/U-T02/expected",
      "steps": [
        {
          "step_id": "pytest-preflight",
          "argv": ["python", "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_preflight.py"],
          "cwd": ".",
          "expected_exit": 0,
          "oracle": {"kind": "pytest_exit_zero"}
        },
        {
          "step_id": "strict-deny",
          "argv": ["python", "-B", "-m", "cnpgp", "preflight", "--profile", "profiles/games/spectrum-harbor.json", "--lock", "stack/toolchain.lock.json"],
          "cwd": ".",
          "expected_exit": 2,
          "oracle": {"kind": "exit_in", "allowed_exit": [2], "json": {"formalAdmission": false}}
        }
      ]
    }
  }
}
```

必要欄位：`case_id`/key、`group`、`oracle_kind`、`steps[].step_id`、`steps[].argv`（絕對不使用 shell string 代替 argv）、`steps[].cwd` 固定 `.`、`steps[].expected_exit`、`steps[].oracle`、`primary_evidence`、`claim_scope`、`source_expected_ref`。`steps[].argv` 必須是不可變清單；禁止 `shell=True`。

#### B. `evidence/r8/cases/<case_id>/step-<nn>.raw.json`（每個真實命令一份）

```json
{
  "schema_version": 1,
  "kind": "CNPGP_R8_COMMAND_RAW",
  "case_id": "U-T02",
  "step_id": "pytest-preflight",
  "argv": ["python", "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_preflight.py"],
  "cwd": ".",
  "exit": 0,
  "stdout": "...",
  "stderr": "...",
  "stdout_sha256": "hex64",
  "stderr_sha256": "hex64"
}
```

沿用 `src/cnpgp/full_landing.py:115-155` 的 command-record 精神，但 **raw 檔本身也要有 argv/cwd/exit/stdout/stderr**；verifier 重算檔案 sha、stdout/stderr sha、argv/exit 與 record 一致。

#### C. `evidence/r8/cases/<case_id>/record.json`（case-addressed record）

```json
{
  "schema_version": 1,
  "kind": "CNPGP_R8_CASE_EXECUTION_RECORD",
  "case_id": "U-T02",
  "group": "U-T",
  "revision": "2026.12.23-r8",
  "status": "PASS",
  "verdict": "PASS",
  "claim_scope": "TEST_ENV_ONLY_LOCAL_BACKGROUND_ONLY",
  "formal_qualification": false,
  "host_authenticity_verified": false,
  "background_only": true,
  "visible_window_used": false,
  "physical_input_used": false,
  "subject_digest": "hex64-of-case-oracle+inputs",
  "build_digest": "hex64-project-tree-digest",
  "oracle_ref": "AMBP/r8/case-oracles.json#/cases/U-T02",
  "oracle_sha256": "hex64",
  "primary_evidence": ["evidence/...","..."],
  "steps": [
    {
      "step_id": "pytest-preflight",
      "command": "python -B -m pytest -q -p no:cacheprovider tests/test_preflight.py",
      "argv": ["python", "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_preflight.py"],
      "cwd": ".",
      "exit": 0,
      "raw_ref": "evidence/r8/cases/U-T02/step-01.raw.json",
      "raw_sha256": "hex64",
      "expected_exit": 0,
      "oracle_ok": true
    }
  ],
  "errors": []
}
```

規則：`status` 只能由 runner 在**所有 steps 的 argv/exit/stdout 檢查 + oracle assertions 皆過**時設 `PASS`；未跑為 `NOT_RUN`；任何一 step 不符為 `FAIL`。record 自身的 SHA 由 table/manifest 綁定；不可用舊 `build_digest`/舊 revision。

#### D. 產出表 schema

- `AMBP/r8/acceptance-cases.tsv`（83 base rows，R8 若有新 case 另 append）：
  `id	status	scope	oracle	primary_evidence	record_ref	record_sha256	raw_ref	raw_sha256	claim_scope`
  - `oracle` **byte-for-byte equal** `sources.json#/acceptance_cases[].expected`（不做縮寫、不從舊 TSV 複製）。
  - `status` 僅由 record 的 `verdict` 導出；不允許 `HISTORICAL_*`。
  - `record_ref` 固定 `evidence/r8/cases/<id>/record.json`；`raw_ref` 指主要 step raw。
- `AMBP/current/upgrade-cases.tsv`（33 rows):
  `case_id	test	expected	source_status	execution_status	current_disposition	claim_ceiling	evidence_ref	record_ref	record_sha256	raw_ref	raw_sha256`
  - `test/expected` 可保留 U-T 描述；`execution_status/current_disposition` 只能由同一 U-T record 導出；`evidence_ref=record_ref`。
- `AMBP/r8/trace-links.tsv`（canonical many-to-many；非 generated）:
  `req_id	case_id	task_id	link_kind	rationale	authority_ref`
  - `req_id ∈ {CNPGP-R01..R63}`、`case_id ∈ 83+`、`task_id ∈ 56+`；`link_kind ∈ {VERIFIES, IMPLEMENTS, GOVERNANCE}`；每 tuple 唯一。
  - 建議 canonical 輸入放 `AMBP/r8/trace-links.tsv`；`requirement-coverage.tsv` 由其 pivot。
- `AMBP/r8/requirement-coverage.tsv`（63 rows):
  `req_id	requirement_sha256	atom_ids	acceptance_case_ids	task_ids	contract_surface	evidence_refs	current_status`
  - `requirement_sha256 = sha256(sources.requirements[].text UTF-8)`；
  - `acceptance_case_ids` / `task_ids` 由 trace-links pivot，固定 `;` 分隔並排序；
  - `atom_ids` 由 `OIRP-ATOMS.jsonl` 的 `mapped_requirements` 反查（已驗 0 mismatch），不得手填；
  - `evidence_refs` 由各 case record 的 primary evidence/record 路徑聯集（必要時包含 trace-links/oracle），所有 refs 必須存在且 hash 可驗。

### 6.3 Runner 執行模型（background-only、真 raw、可重跑）

1. **producer 先真跑**（heavy commands，一輪）：
   - baseline：`python -B -m pytest -o addopts= -q -rs -p no:cacheprovider`；R1/R2 Node；`node scripts/browser-e2e.mjs --out evidence/r8/browser --game all`（headless Edge）。
   - Windforge：`python -B scripts/run_windforge_journey.py --out evidence/r8/windforge-headless`；Windforge 40/GUT 由新 `scripts/r8_godot_cases.py` 以 `Godot_v4.8-stable_win64_console.exe --headless --path games/windforge-expedition ...` 真跑（`tests/run_gameplay_cases.gd` + GUT）。
   - 2 art profiles：`python -B scripts/run_rendered_journey.py --profile painted-frontier --out evidence/r8/render-capture/painted-frontier`、`--profile inked-myth ...`（使用 `.toolchain` Godot + AgentKit；`SW_HIDE`/`CREATE_NO_WINDOW`/離屏；WASAPI）。
   - assets：`python -B scripts/build_aaf3d.py --toolchain .toolchain/installed --out games/windforge-expedition/assets/models --evidence evidence/r8/assets-3d`（實際 Blender/validator 正反例）。
   - QA：先依 R8 build 新 subject/build digest 產生兩份 fresh reviewer arms，再真跑 `python -B scripts/build_full_landing_qa.py` 等價 R8 builder（輸出 `evidence/r8/windforge/...`）；不得重用 R7 reviewer JSON。
   - AES control：`python -B scripts/r8_aes_control_e2e.py`（實際 `aes_cli.py` 0.11.0，scratch state.db，不修改外部 AES repo）。
   - 其他 producer：`build_store_kit.py`、`deliver_windforge.py`/`package_windforge_exe.py`、`verify_release.py`、`secret_scan.py`、`run_dogfood_audit.py`，以及 supply-chain 工具（OSV/REUSE/CycloneDX/SPDX/SLSA）的 R8 wrapper。
2. **case runner**：對 83 個 case 逐個 spawn 一個 `r8_acceptance_runner.py --case <id>`（或其 subprocess 等價）。每個 case：
   - 讀 `case-oracles.json`；
   - 以 `subprocess.run(argv, cwd=ROOT, capture_output=True, timeout=...)` 執行（不 `shell=True`）；
   - 對每個 step 寫 `step-<nn>.raw.json`（含 stdout/stderr 全文字）；計算 hash；
   - 解析 oracle assertion（exit code、stdout JSON、artifact JSON、pytest 結果、browser report、render report 等）；
   - 寫 `record.json`；不修改任何 canonical 表。
3. **table builder**：`build_r8_acceptance.py` 讀 83 records + trace-links + sources：
   - 生成 `AMBP/r8/acceptance-cases.tsv`、`AMBP/r8/requirement-coverage.tsv`、`AMBP/current/upgrade-cases.tsv`；
   - 若任何 record 不存在/FAIL/NOT_RUN/stale，builder fail-closed，不產生 PASS 列。
4. **oracle 二次檢查**：verifier 獨立重讀 records/raws 與 tables，不信任 builder。

背景-only 驗證：record 必須保留 `background_only=true`、`visible_window_used=false`、`physical_input_used=false`；producer reports（browser/render/windforge）也必須檢查 `window_audit.background_only_observed=true`、`visible_window_used=false`、`physical_input_used=false`；若引用了 foreground/visible/physical input 證據，verifier fail-closed。

### 6.4 重生成 `sources.json` / AMBP r8 次序

1. **封存 r7**：Main 建 `AMBP/archive/sources-2026.12.22-r7.json`、`AMBP/archive/bundle-2026.12.22-r7/`、`AMBP/archive/r7-metadata-2026.12.22/`（copy `r7/`、`current/`、`machine/` 等）；計算 digest 並由 R8 verifier 驗 immutable。
2. **新的 `scripts/build_ambp_r8.py`**（不可重用 `build_ambp_r7.py`）：
   - base = 當前 `AMBP/sources.json`（已含 post-release truth repair），不是 r6 archive；
   - `revision = "2026.12.23-r8"`、`base_ref = "AMBP/archive/bundle-2026.12.22-r7#<r7-bundle-digest>"`；
   - 更新 `requirements`（含 R42/R5-AC-10 等 stack text：R8 現行 binding 改為 AES 0.11.0/r12、CKRS 0.6.0、Compiler 0.5.0 skill/local 0.1.0 runtime、FDE 0.4.0；舊 0.9.0/0.4.0/0.2.0 僅歷史 provenance；若 R8 case/req 文字中出現舊 stack 而要求 current PASS，必須同步改 expected 或維持明確 historical 標記，不可把舊 oracle 當 R8 PASS）；
   - append R8 closure requirements/cases/DAG（如 R8-A1/A2/A3 closure cases 由 Main 決定）；
   - `trace-links.tsv` 作為 canonical mapping 輸入，不由模板 hardcode；
   - 用實際 Blueprint Compiler 編譯（路徑以 R8 工具鏈 readback 為準；現有 0.4.0 runtime 只是歷史；不要把 `r7_postrelease_truth_repair.py:24` 的硬编码路徑當 current）。
   - 需保留 `sources.json` 舊有 schema fields；不要把 trace-links 混入 compiler unknown fields（目前 compiler 只讀 `requirements/acceptance_cases/dag/...`，見外部 AES-PA-ASES `compiler.py:84-169`；extra fields 目前看未被拒，但以不改 compiler 契約為宜）。
3. **實跑 producer + 83 cases**（§6.3）→ `evidence/r8/`。
4. **重建 traceability**：`build_r8_acceptance.py` 產 `acceptance-cases`、`upgrade-cases`、`requirement-coverage`；不得再修改 `AMBP/r7/*`。
5. **R8 verifier**：新增 `verify_full_landing`/`verify_acceptance_traceability` 的 R8 分支：
   - `sources/bundle` revision/PACK/digest 與 `AMBP/bundle` 對齊；
   - 83 exact-set、每一列有 record+raw+sha+build_digest+subject_digest；
   - 33 U-T subset 全部與 83 中同 ID record 一致；
   - 63 requirements exact、56 DAG tasks exact、trace-links closure（詳 §7/§8）；
   - `AMBP/r7` 與 r4-r6 archive digest 不變；
   - 舊 `AMBP/r7` acceptance/coverage 不可被 current 引用（或只作 historical provenance）。
6. **commit/push/readback**：最後才執行 remote 類 case（`CNPGP-AC-18`, `CNPGP-R6-AC-13`, `CNPGP-R7-AC-06`），push/readback 後把 readback receipt 納入 closeout；不得以舊 `evidence/repair-r7-2026-12-22/remote-readback.json` 當 R8 readback。readback 允許「先推 candidate commit A，再提交 readback binding B」；record 綁 A，最終 closeout 記錄 B 為 A 的後繼，verifier 驗證 remote 讀回與 A/B 關係。

---

## 7. Exact traceability 重建

### 7.1 `trace-links.tsv` 播種策略（canonical；Main 需 author/review）

| req 範圍 | 初始 case 映射來源 | 任務補充 |
|---|---|---|
| R22–R32 | `AMBP/upgrade/requirement-coverage.tsv` 的 `case_ids`（已真映射） | 補 `T-U00..T-U11`（見下） |
| R33–R44 | `AMBP/r5/requirement-coverage.tsv`（逗號改 `;`） | 補 `T-R5-00` 給 R43、`T-R5-04` 給 R42/R43；`U-T33` 補進 R44 |
| R45–R57 | `AMBP/r6/requirement-coverage.tsv` | 補 `T-R6-00` 給 R57 |
| R58–R63 | `AMBP/r7/requirement-coverage.tsv:59-64` | 補 `T-R7-00` 給 R63 |
| R01–R21 | 無既有真映射，需用下方 Appendix A 的 seed links 經 Main 人工 review 後 freeze | 同時帶入 T01–T12/T-U00–U11 的 link rows |

**T-U00..U11 建議落點（seed；供 Main 調整）**：R22 `T-U00,T-U01,T-U02`；R23 `T-U02`；R24 `T-U03,T-U04`；R25 `T-U04,T-U05`；R26 `T-U06`；R27 `T-U07`；R28 `T-U07,T-U08`；R29 `T-U01,T-U03,T-U09`；R30 `T-U05,T-U07`；R31 `T-U10`；R32 `T-U09,T-U11`。
**T01–T12 建議落點**：T01→R17；T02→R03；T03→R01；T04→R04；T05→R07/R08/R09/R10/R11；T06→R12/R20；T07→R13；T08→R14；T09→R02/R16；T10→R15；T11→R17/R18；T12→R19/R20。

### 7.2 Pivot / closure 規則

對每個 `req_id`：

- `acceptance_case_ids` = distinct `case_id` sorted（由 `trace-links.tsv`）；
- `task_ids` = distinct `task_id` sorted（由 trace-links）；
- `atom_ids` = OIRP atoms `mapped_requirements` reverse index；`R23` 等要求可多 atom（對應 `AMBP/r7/requirement-coverage.tsv` 目前 0 mismatch 的 atom 結果）；
- `requirement_sha256` = `sha256(requirements[].text UTF-8)`。

closure 必須全 True：

- `set(req rows) == {R01..R63}`；
- `set(case IDs referenced) == 83 base (+ R8 appended cases)`；每個 case 至少被一個 requirement 引用；
- `set(task IDs referenced) == 56 (+ R8 appended tasks)`；每個 task 至少被一個 requirement 引用；
- 所有 ID 都存在于 sources/DAG；無 duplicate tuple；無 `;`/`,` 混用；所有 evidence refs 存在且 hash 相符；
- 任何 unknown/extra/missing -> fail-closed。

### 7.3 83 case command / runner 對應

> 所有命令以 repo root 為 cwd；`python` 指系統 Python 3.11；`pytest` 一律加 `-q -p no:cacheprovider`，建議 env `PYTHONDONTWRITEBYTECODE=1`。`[EXISTS]` = 現有測試/腳本可直接真跑；`[GAP]` = 現有檔案不足，R8 需新增/擴充測試或 wrapper；`[PRODUCER]` = 以 producer raw + case check 組合。

#### 7.3.1 U-T01..U-T33（33 個）

| case | R8 真命令 / runner | 現況 |
|---|---|---|
| U-T01 | `python -B -m pytest ...` + `node --test games/spectrum-harbor/tests/logic.test.mjs` + `node --test games/neon-tactics/tests/sim.test.mjs` + `node scripts/browser-e2e.mjs --out evidence/r8/browser --game all`；另比對 `AMBP/r8/baseline-counts.json` 的 exact counts | `[EXISTS]`；需更新 baseline count（歷史 54 Python/12 Node 已過時；post-repair pytest 為 90 passed） |
| U-T02 | `pytest tests/test_preflight.py` + strict CLI `preflight --profile profiles/games/spectrum-harbor.json --lock stack/toolchain.lock.json`（expected nonzero/DENY） + local `... --local-candidate`（expected 0, `LOCAL_CANDIDATE_ONLY`, `TEST_ENV_ONLY`） | `[EXISTS]`（以 wrapper 正向驗證 expected exit） |
| U-T03 | `pytest tests/test_preflight.py::test_preflight_rejects_zero_digest_and_directory_schema_digest` + 新 `tests/test_r8_toolchain_binding.py`（same SemVer/diff CKRS tree hash、provider digest zero、wrong AES revision） | `[GAP]`（現有只覆蓋部分） |
| U-T04 | 新 `scripts/r8_aes_control_e2e.py` 以 AES 0.11.0 CLI 在 scratch state.db 跑 import-native/round/effect 與 repeated idempotent import；`tests/test_full_landing_runtime.py::test_per_wp_grant_valid_and_negative_variants` 補 validator | `[GAP]`（舊 `aes_per_wp.py`/`run_fullstack_aes_dogfood.py` 綁 0.9.0/0.6.0） |
| U-T05 | `pytest tests/test_full_landing_runtime.py::test_per_wp_grant_valid_and_negative_variants tests/test_evolution.py::test_admission_scope_expiry_and_stale_checks` + 新 `tests/test_r8_git_worktree_scope.py`（真 `git worktree add` disjoint receipts） | `[GAP/PARTIAL]` |
| U-T06 | 新 `tests/test_r8_ambp_compiler.py` 跑實際 compiler：valid sources→四 PACK/digest；mutations missing source/retired Owner atom/canonical mismatch→reject | `[GAP/PRODUCER]`（目前僅 bundle 存在性） |
| U-T07 | `pytest tests/test_full_landing_runtime.py -k sbb` + 新 `tests/test_r8_sbb_cache.py`（stale license/expired decision/selected-inactive/R0 cache/no duplicate search/install） | `[GAP/PARTIAL]` |
| U-T08 | 新 `tests/test_r8_research_rounds.py`（R2 3 rounds、contradictory sources、internal no match、uncertainty/candidate exclusion/no false Verified） | `[GAP]`（目前無 research 模組/測試） |
| U-T09 | `python -B scripts/build_aaf3d.py --toolchain .toolchain/installed --out games/windforge-expedition/assets/models --evidence evidence/r8/assets-3d` + 新 `tests/test_r8_toolchain_assets.py`（good/malformed GLB、wrong export templates、signed origin 欄位） | `[PRODUCER]` + `[GAP]` |
| U-T10 | `build_aaf3d.py` fresh report + `gltf-validator` 負測（units/pivot/UV/rig/clip/collision/LOD/dependency）；新 `tests/test_r8_glb_contract.py` | `[PARTIAL/GAP]` |
| U-T11 | `pytest tests/test_assets.py` + `build_aaf3d.py` 同 seed rebuild/changed seed/cache invalidation/stale digest | `[EXISTS/PRODUCER]` |
| U-T12 | `python -B scripts/run_windforge_journey.py --out evidence/r8/windforge-headless` + 新 `scripts/r8_godot_cases.py`（`--headless` 跑 `run_gameplay_cases.gd` 40 cases + GUT 10/10） | `[PRODUCER]` + `[GAP]`（缺 gameplay/GUT CLI wrapper） |
| U-T13 | `run_rendered_journey.py --profile painted-frontier` 與 `--profile inked-myth`；`build_art_direction.py`；新 `tests/test_r8_render_contract.py`（camera/depth/VFX/animation/audio sync；foreground/headless draw0/offline fake 拒絕） | `[PRODUCER]` + `[GAP]`（現有 `ambp_r5_guard.py:652-717` 有函式但無對應 test file） |
| U-T14 | R8 QA builder 重新產生 AD-VQA（6 assets × L0–L6），fresh reviewer arms；新 `tests/test_r8_ad_vqa_negative.py`（swapped/ambiguous order hold、hard fail 即使高分） | `[PARTIAL/GAP]` |
| U-T15 | `node scripts/browser-e2e.mjs --out evidence/r8/browser --game all`（headless）檢查 menu/pause/settings/keyboard/resize/無 overflow；Windforge UI 以 render report/main.gd 欄位；controller 僅在 claimed 才需 cover | `[PARTIAL]` |
| U-T16 | 新 `games/windforge-expedition/tests/run_r8_property_cases.gd`（多 seed、economy/難度/softlock/replay）+ `r8_godot_cases.py --headless` | `[GAP]`（現有 GUT 10/10 只含部分 multi-seed） |
| U-T17 | `run_windforge_journey.py`（save/load、corrupt save、death/retry、settings） + GUT `test_save_load_explore_and_combat_roundtrip_strict`；新 `tests/test_r8_save_migration.py`（old schema/migration/reject） | `[EXISTS/PARTIAL]` |
| U-T18 | `run_rendered_journey.py` 兩 profile + 新 `scripts/r8_host_metrics_probe.py`（CPU/GPU/VRAM/frames/loading/audio，WASAPI/target hardware） | `[GAP]`（現有 report 有 adapter/frame/draw_calls/audio/latency，缺 CPU/VRAM raw） |
| U-T19 | `package_windforge_exe.py` + 新 `scripts/r8_exported_journey.py`（單檔 EXE 乾淨目錄、背景/離屏、full journey、stdout/errors/screens/video、graceful exit） | `[GAP/PARTIAL]`；現有 EXE 驗收只有 headless ready smoke（`ACCEPTANCE-v0.2.1-WINFORGE-EXE.md`） |
| U-T20 | `pytest tests/test_full_landing_runtime.py tests/test_full_landing_verifiers.py`（QA exact-set/threshold/HG/NA negatives） + `python -B scripts/cnpgp_domain_guard.py` + fresh QA builder raw | `[EXISTS/PRODUCER]` |
| U-T21 | fresh two local review arms 綁 R8 subject/build digest；`tests/test_full_landing_runtime.py::test_qa_semantic_chain_rejects_pass_vs_not_run_stale_tamper_and_self_review` + `...unbound_review` | `[EXISTS/PRODUCER]`（reviewer files 必須重新產） |
| U-T22 | `pytest tests/test_full_landing_runtime.py -k qa_semantic tests/test_experience_evidence.py tests/test_negative_controls.py tests/test_full_landing_verifiers.py::test_full_landing_safe_rel_rejects_escape` | `[EXISTS]` |
| U-T23 | `tests/test_full_landing_runtime.py::test_rca_game_local_cannot_be_engine_evolution_and_shared_requires_control` + `tests/test_evolution.py::test_rca_requires_reproduction_and_exclusive_causal_result` + `python -B scripts/run_dogfood_audit.py` | `[EXISTS/PRODUCER]` |
| U-T24 | `pytest tests/test_evolution.py::test_rca_requires_reproduction_and_exclusive_causal_result tests/test_full_landing_runtime.py::test_rca_game_local_cannot_be_engine_evolution_and_shared_requires_control` | `[EXISTS]` |
| U-T25 | `pytest tests/test_evolution.py -k 'crash or canary_fail or manual_rollback'` | `[EXISTS]` |
| U-T26 | `pytest tests/test_resume_integrity.py tests/test_resume_integrity_v2.py tests/test_resume_integrity_v3.py tests/test_evolution.py::test_resume_rejects_old_grant_goal_change_counter_reset_or_schema_mismatch` | `[EXISTS]` |
| U-T27 | `pytest tests/test_holdout.py tests/test_negative_controls.py` + `python -B scripts/run_dogfood_audit.py`（含 Frost Lantern holdout） | `[EXISTS/PRODUCER]` |
| U-T28 | `python -B scripts/secret_scan.py --root . --out evidence/r8/secret-scan.json` + 新 `scripts/r8_supply_chain_check.py`（`.toolchain` pinned osv/reuse/cyclonedx/spdx/slsa；binary tamper/SBOM/external provenance） | `[GAP/PRODUCER]` |
| U-T29 | `python -B scripts/build_store_kit.py` + 檢查 no AppID/steam_submission_performed=false、9 screenshots、trailer hash、private-only；新 `tests/test_r8_store_kit.py` | `[PRODUCER/PARTIAL]` |
| U-T30 | 新 `.github/workflows/verify.yml`（若 repo 仍缺）+ `tests/test_r8_ci_workflow.py`（minimum permissions、SHA pinned actions、no secrets、merge_group、required-check job names、readback missing→fail closed、release disabled）；remote ruleset readback 需 Main 執行/或依 Owner 既有 optional 邊界記錄 | `[GAP]`（目前 repo 無 `.github/workflows`；不得以 local 文件冒充 remote protected readback） |
| U-T31 | `python -B scripts/verify_release.py --root . --version <R8 version>` + 新 `scripts/r8_release_install_check.py`（clean wheel/zip install、readback、LKG rollback、old release preserved、no new provider） | `[GAP/PARTIAL]` |
| U-T32 | `pytest tests/test_experience_evidence.py` + 新 `tests/test_r8_experience_rejected_audit.py`（rejected candidate 記錄、foreign/revoked/unauthorized 拒絕） | `[EXISTS/PARTIAL]` |
| U-T33 | 新 `src/cnpgp/cee.py`（無 host token telemetry 回 `null`/`NOT_MEASURED`、`CEE_DESCRIPTIVE_ONLY`、不宣稱 superiority）+ `tests/test_r8_cee.py` | `[GAP]`（目前無 CEE cost/effectiveness 實作） |

#### 7.3.2 Legacy `CNPGP-AC-01..19`（19 個；全部目前 historical）

| case | 真命令 / R8 oracle |
|---|---|
| AC-01 | `python -B scripts/r8_compile_check.py`（實際 compiler 產出四個 PACK、bundle digest 與 sources/base_ref；比對 `AMBP/bundle`） |
| AC-02 | `pytest tests/test_preflight.py`（strict DENY + local candidate 明確 local ceiling） |
| AC-03 | `pytest tests/test_assets.py`（deterministic/tamper/malformed/CN-0 deny） |
| AC-04 | `pytest tests/test_triage_checkpoint.py`（B0-B6/signature dedup） |
| AC-05 | `pytest tests/test_evolution.py::test_rca_requires_reproduction_and_exclusive_causal_result` |
| AC-06 | `pytest tests/test_evolution.py::test_candidate_cannot_mutate_oracle_holdout_or_gate` |
| AC-07 | `pytest tests/test_evolution.py::test_crash_after_prepared_reconciles_not_applied_and_allows_one_retry tests/test_evolution.py::test_crash_after_pointer_reconciles_applied_without_duplicate_write_and_resumes_same_goal` |
| AC-08 | `pytest tests/test_evolution.py::test_canary_fail_rolls_back_old_pointer_and_save_and_holds tests/test_evolution.py::test_manual_rollback_restores_old_bundle_after_activation` |
| AC-09 | `pytest tests/test_evolution.py::test_resume_rejects_old_grant_goal_change_counter_reset_or_schema_mismatch tests/test_resume_integrity.py tests/test_resume_integrity_v2.py tests/test_resume_integrity_v3.py` |
| AC-10 | `pytest tests/test_experience_evidence.py::test_experience_only_authorized_scoped_versions_are_returned` |
| AC-11 | `pytest tests/test_experience_evidence.py::test_exact_set_requires_exact_pass_and_matching_raw tests/test_experience_evidence.py::test_manifest_verify_rejects_tamper_missing_and_unlisted` |
| AC-12 | `node scripts/browser-e2e.mjs --out evidence/r8/browser --game spectrum-harbor`；解析 report R1 完整 journey/5 levels/retry/persistence |
| AC-13 | `node scripts/browser-e2e.mjs --out evidence/r8/browser --game neon-tactics`；解析 report R2 campaign/upgrades/save |
| AC-14 | fresh browser report all games：`console/page errors==0`、每個 screenshot file 存在且 sha256 相符 |
| AC-15 | `python -B scripts/r8_aes_control_e2e.py`（AES 0.11.0 真 CLI goal/plan/round/grant/effect/UNKNOWN reconcile/stale DENY） |
| AC-16 | 新 `python -B scripts/r8_genericity_check.py`（core tree digest 相同、profile/game code 隔離、core 無單一遊戲規則） + R1/R2 Node tests |
| AC-17 | 新 `scripts/r8_release_install_check.py`（temp venv 從 R8 wheel/zip clean install、CLI version readback、LKG rollback） |
| AC-18 | `python -B scripts/secret_scan.py --root . --out evidence/r8/secret-scan.json` + Main `git ls-remote` remote readback（不得使用舊 `evidence/repair-r7.../remote-readback.json`） |
| AC-19 | `python -B scripts/run_dogfood_audit.py`（B3 resume binding、natural RCA、old games regression、holdout） |

#### 7.3.3 `CNPGP-R5-AC-01..12`（12 個；原 `tests/test_ambp_r5_guard.py` 已不存在）

`[FACT]` `AMBP/r5/acceptance-cases.tsv` 的 R5-AC-01..09 原引用 `tests/test_ambp_r5_guard.py`，但此檔不在目前 `tests/`；builder 因而靜默換成 `lifecycle-summary.json`。R8 必須新增 `tests/test_r8_r5_acceptance.py`（或 `tests/test_ambp_r5_guard.py`）逐案真跑 `scripts/ambp_r5_guard.py` 的對應 validator，不能只跑 `lifecycle-summary`。

| case | 真命令（新 `tests/test_r8_r5_acceptance.py` 內 nodeid） | 對齊函式 / 既有腳本 |
|---|---|---|
| CNPGP-R5-AC-01 | `pytest tests/test_r8_r5_acceptance.py::test_r5_ac_01_current_truth_exact` | `ambp_r5_guard.validate_current_truth`；`scripts/ambp_r5_guard.py` |
| CNPGP-R5-AC-02 | `...::test_r5_ac_02_qa_semantics` | `ambp_r5_guard.qa_semantic_errors` / `current_repo_qa_is_hold` |
| CNPGP-R5-AC-03 | `...::test_r5_ac_03_rca_provenance` | `ambp_r5_guard.rca_classification_errors` / `current_rca_audit` |
| CNPGP-R5-AC-04 | `...::test_r5_ac_04_per_wp_control` | `ambp_r5_guard.per_wp_control_errors` |
| CNPGP-R5-AC-05 | `...::test_r5_ac_05_tool_sbb_antidowngrade` | `ambp_r5_guard.tool_coverage_errors` / `sbb_decision_errors` |
| CNPGP-R5-AC-06 | `...::test_r5_ac_06_background_only_render` | `ambp_r5_guard.render_capture_errors` |
| CNPGP-R5-AC-07 | `...::test_r5_ac_07_dual_art_ad_vqa` | `ambp_r5_guard.dual_art_errors` |
| CNPGP-R5-AC-08 | `...::test_r5_ac_08_windforge_loop_contract` | `games/windforge-expedition/contracts/slice.json` + 40-case runner |
| CNPGP-R5-AC-09 | `...::test_r5_ac_09_unattended_bounds` | `ambp_r5_guard.unattended_policy_errors` |
| CNPGP-R5-AC-10 | `...::test_r5_ac_10_stack_binding` | `ambp_r5_guard.stack_binding_errors`；注意 R8 expected 要改為新 stack（不可硬驗舊 0.9.0） |
| CNPGP-R5-AC-11 | `...::test_r5_ac_11_handoff_immutability` | handoff/current index + `git rev-parse`/archive digest checks |
| CNPGP-R5-AC-12 | `...::test_r5_ac_12_governance_budget` | `ambp_r5_guard.governance_budget_errors` + `unattended` |

#### 7.3.4 `CNPGP-R6-AC-01..13`（13 個；目前共用 `execution-records.json`，非 per-case raw）

| case | 真命令 / producer | R8 oracle |
|---|---|---|
| CNPGP-R6-AC-01 | fresh render both profiles + `python -B scripts/build_art_direction.py` | `art-direction/report.json` `ok=true`、兩 profile golden frame 不同/有實質差異、同 build |
| CNPGP-R6-AC-02 | fresh render both profiles（`run_rendered_journey.py` 隱藏離屏） | `report.background_only=true`、window audit、draw_calls>0、24 captures/profile |
| CNPGP-R6-AC-03 | `r8_godot_cases.py` 跑 `run_gameplay_cases.gd` 40 + GUT 10/10；rendered journey 到 END | gameplay 40/40、GUT 10/10、journey final state END |
| CNPGP-R6-AC-04 | fresh QA builder（`build_full_landing_qa.py` R8 版） | 60 criteria + 15 gates + 2 reviewers，無 PASS vs NOT_RUN |
| CNPGP-R6-AC-05 | `scripts/r8_aes_per_wp.py`（AES 0.11.0；9 WP F02–F10，scratch DB） | 9 組 ticket/grant/ALLOW/DENY/result receipts，全部 raw/exit/hash |
| CNPGP-R6-AC-06 | `scripts/full_landing_runtime.py` R8 版 + `tests/test_full_landing_runtime.py -k sbb` | 9 decisions valid；zero digest/latest/state confusion rejected |
| CNPGP-R6-AC-07 | `build_art_direction.py` + `build_full_landing_qa.py` + assets-3d | Golden Library/Reference Pack/6 asset L0-L6 AD-VQA refs/hash |
| CNPGP-R6-AC-08 | `scripts/build_ambp_r8.py` + `verify_full_landing.py` R8 | 100 lifecycle/33 U-T/60 PDQS/15 HG exact-set + r4/r5 history immutable |
| CNPGP-R6-AC-09 | `pytest tests/test_full_landing_runtime.py::test_unattended_policy_caps_no_progress_unknown_and_publish_fail_closed` | no-progress/caps/unknown/publish negative fail closed |
| CNPGP-R6-AC-10 | `pytest tests/test_full_landing_runtime.py::test_rca_game_local_cannot_be_engine_evolution_and_shared_requires_control` + `run_dogfood_audit.py` | game-local cannot B2/B3；natural raw/control |
| CNPGP-R6-AC-11 | `python -B scripts/build_store_kit.py` | 9 real screenshots + trailer；no Steam claim |
| CNPGP-R6-AC-12 | `pytest` + Node R1/R2 + `r8_godot_cases.py`（GUT/gameplay）+ Node/verifiers + secret scan + release verifier | 全 exit 0 且 counts 相符 |
| CNPGP-R6-AC-13 | Main push 後 `git ls-remote origin refs/heads/main refs/tags/...` + tags/archives hash | remote readback main 對齊、v0.1.0/v0.2.0/v0.2.1/v0.2.2 tags/archives 不移動 |

#### 7.3.5 `CNPGP-R7-AC-01..06`（6 個；目前無 per-case command raw）

| case | 真命令 / R8 oracle |
|---|---|
| CNPGP-R7-AC-01 | 新 `tests/test_r8_r7_acceptance.py::test_r7_ac_01_thresholds_and_reviewers`：`rubric.json` thresholds 精確 `85/75/80`；fresh reviewer-A/B 綁 R8 subject/build digest；conservative >= floors |
| CNPGP-R7-AC-02 | R8 QA builder 真跑 75 條（60 Q + 15 HG）；新 verifier 逐條驗 argv/exit/raw sha/command raw；`scripts/qa_execution_runner.py` R8 版 |
| CNPGP-R7-AC-03 | fresh rendered reports 兩 profile + `r8_audio_latency_check`：driver 不打 Dummy/headless、WASAPI、skew<=1、input samples>=20、latency mean/p95；target hardware 宣告 |
| CNPGP-R7-AC-04 | R8 lifecycle builder（取代 R7 模板）真跑 100 receipts；每列 `evidence/r8/lifecycle/<id>.json` item-specific check/refs/hash；不可只讀 summary |
| CNPGP-R7-AC-05 | `python -B scripts/verify_acceptance_traceability.py --strict --revision 2026.12.23-r8`：83 records/33 subset/63 req/56 tasks/0 oracle drift/OIRP unresolved=[]/threshold aligned |
| CNPGP-R7-AC-06 | R8 full regression + 真 compiler bundle + fresh render/verifiers/manifest/push/readback；tags/archives v0.1.0/v0.2.0/v0.2.1/v0.2.2 unchanged；remote readback 綁 A/B commit |

**R8 需特別處理的 stale oracle 文字**：`sources.json` 現行 `R5-AC-10`/`R42`/`R7-AC-03` 等仍含舊 stack（AES 0.9.0/r10、Compiler 0.4.0、FDE 0.2.0）與舊 R7 數字；R8 sources 升級時必須同步更新為當前 R8 stack readback，否則 R8 acceptance 會把 0.9.0 當 current PASS。`[DESIGN_ONLY / UNVERIFIED]` 此更新由 Main 在 `build_ambp_r8.py` 中完成。

---

## 8. Negative tests（fail-closed；最小完整 18 個）

新增 `tests/test_r8_acceptance_traceability.py`（或分入 R8 verifier test），皆需真的執行 verifier/runner 並断言非零/錯誤碼：

| # | Mutation / adversarial input | 期望結果 |
|---:|---|---|
| N01 | 刪除任一 case 的 `record.json`（例如 U-T17） | fail，`CASE_RECORD_MISSING:U-T17` |
| N02 | 刪除 case 的 raw step 檔 | fail，`CASE_RAW_MISSING` |
| N03 | 改 raw `stdout` 但不改 hash | fail，`RAW_STDOUT_SHA_MISMATCH` |
| N04 | 改 raw `exit` 0→2 或 argv 掉一項 | fail，`RAW_EXIT_MISMATCH`/`RAW_ARGV_MISMATCH` |
| N05 | record `verdict=PASS` 但 step `exit` 非預期或 `oracle_ok=false` | fail，`CASE_PASS_WITHOUT_ORACLE` |
| N06 | 用舊 `build_digest`/舊 revision 的 record 冒新 | fail，`CASE_RECORD_STALE_BUILD` |
| N07 | `acceptance-cases.tsv` 任一 oracle 與 `sources.expected` 不同（重現 R-A2 52→1） | fail，`ORACLE_MISMATCH:<id>` |
| N08 | 任一列仍是 `HISTORICAL_BASELINE_NOT_R7_EXECUTION` 或 `PASS_LOCAL_R7_REVERIFIED` | fail，`HISTORICAL_DISPOSITION_FORBIDDEN` |
| N09 | 83 列缺一/多一/重複/排序不同 | fail，`ACCEPTANCE_EXACT_SET_INVALID` |
| N10 | 33 U-T 中任列缺 record 或 record 不是 PASS，但 current 表寫 PASS | fail，`UPGRADE_RECORD_MISMATCH` |
| N11 | 33 U-T 與 83 acceptance 的 same ID record_ref 不一致 | fail，`CASE_RECORD_CROSS_TABLE_MISMATCH` |
| N12 | `trace-links.tsv` 漏任一 requirement/case/task，或引用不存在的 ID | fail，`TRACE_LINKS_ORPHAN/MISSING` |
| N13 | trace-links 有重複 tuple 或 `task_ids` 仍逗號混分號/模板化 | fail，`TRACE_LINKS_DUPLICATE/SEPARATOR_INVALID` |
| N14 | U-T/AC 的 evidence 只指 summary/aggregate（如 lifecycle-summary、execution-records）而無 per-case record | fail，`AGGREGATE_NOT_CASE_RAW` |
| N15 | raw_ref 使用 `../`、絕對路徑、symlink、反斜線或非安全相對路徑 | fail，`UNSAFE_REF` |
| N16 | browser/render producer report `visible_window_used=true` 或 `physical_input_used=true` 或無 background_only | fail，`BACKGROUND_ONLY_VIOLATION` |
| N17 | 同一份 raw 被無關 case 重用、record 的 `oracle_ref/sha` 不符或 primary evidence 缺 hash | fail，`RAW_REUSE_WITHOUT_BINDING`/`ORACLE_SHA_MISMATCH` |
| N18 | 重跑 `build_r8_acceptance.py` 產生不同 table（非 idempotent）或 R7 archive hash 被改寫 | fail，`REBUILD_PARITY_DRIFT`/`ARCHIVE_MUTATED` |

補充必測：`tests/test_r8_r5_acceptance.py` 的 12 個 R5 case 必須各自有「有效 fixture PASS + 至少一個負 mutation FAIL」；`build_full_landing_qa.py`/`verify_full_landing.py` 必須保留舊 `validate_command_record` 的 argv/exit/raw hash 檢查，不能因新增 R8 verifier 而移除。

---

## 9. 回歸、驗收與交付命令（R8 完成判準）

`[DESIGN_ONLY / UNVERIFIED]` R8 完成時 Main 必須真跑並保存 raw/receipts（背景／headless）：

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "$PWD\src"
python -B -m pytest -o addopts= -q -rs -p no:cacheprovider
node --test games\spectrum-harbor\tests\logic.test.mjs
node --test games\neon-tactics\tests\sim.test.mjs
node scripts\browser-e2e.mjs --out evidence\r8\browser --game all
python -B scripts\r8_godot_cases.py --headless --out evidence\r8\windforge
python -B scripts\run_windforge_journey.py --out evidence\r8\windforge-headless
python -B scripts\run_rendered_journey.py --profile painted-frontier --out evidence\r8\render-capture\painted-frontier
python -B scripts\run_rendered_journey.py --profile inked-myth --out evidence\r8\render-capture\inked-myth
python -B scripts\build_aaf3d.py --toolchain .toolchain\installed --out games\windforge-expedition\assets\models --evidence evidence\r8\assets-3d
python -B scripts\build_full_landing_qa.py
python -B scripts\r8_aes_control_e2e.py
python -B scripts\r8_acceptance_runner.py --all --revision 2026.12.23-r8
python -B scripts\build_r8_acceptance.py --revision 2026.12.23-r8
python -B scripts\verify_acceptance_traceability.py --strict --revision 2026.12.23-r8
python -B scripts\verify_full_landing.py
python -B scripts\ambp_full_landing_guard.py
python -B scripts\cnpgp_domain_guard.py
python -B scripts\secret_scan.py --root . --out evidence\r8\secret-scan.json
python -B scripts\verify_release.py
```

R8 驗收應記：`83/83` acceptance records 有 raw、`33/33` U-T 有 record+raw、`63/63` requirements 與 `56/56` DAG tasks trace closure、`52` oracle mismatch 歸零、`0` historical disposition in R8 current、background-only 欄位全 true。任何一項未達即 fail-closed；不得以「summary 檔存在」替代。

---

## 10. 未決事項與標記

- `[UNVERIFIED]` 本 lane 未重跑 pytest/Node/browser/render/AES 0.11.0；文件中的 90 passed、83 passed 等是既有檔案值，R8 fresh 結果須 Main 重跑。
- `[UNVERIFIED]` AES 0.11.0 CLI 的實際 verb 與 scratch DB 行為本 lane 只讀 `--help` 確認，未執行；R8 `r8_aes_control_e2e.py` 需在實作時確認 flag 與 receipt schema。
- `[HYPOTHESIS]` R8 新 requirements/cases 數量可能增加；若如此，前述 83/33 基線仍需完整保留並加總，不可用新 cases 取代舊 83。
- `[UNVERIFIED]` R8 `sources.json` 中舊 stack 文字（AES 0.9.0/r10、Compiler 0.4.0、FDE 0.2.0）如何更新為 AES 0.11.0/r12/Compiler 0.5.0/FDE 0.4.0，需 Main 結合本 session 工具鏈 readback 後決定；本 lane 只標出 stale oracle 風險。
- `[UNVERIFIED]` `.github/workflows` 目前不存在；U-T30 的 protected remote readback 不可在 local 假 PASS；若 Main 不以真 workflow/readback 實作，則 U-T30 必須保持非 PASS，除非 Owner 進一步明列 optional 邊界（本 lane 不自行降級）。

---

## Appendix A — R01–R21 建議 seed trace links（`[HYPOTHESIS]`，Main freeze 前需 review）

| req_id | 建議 cases（對應 §7.3；全部 ID 已涵蓋） | 建議 tasks |
|---|---|---|
| CNPGP-R01 | `CNPGP-AC-02;U-T02` | `T03` |
| CNPGP-R02 | `CNPGP-AC-15;U-T04;U-T30;CNPGP-R5-AC-12` | `T09` |
| CNPGP-R03 | `CNPGP-AC-01;U-T06;CNPGP-R5-AC-05` | `T02` |
| CNPGP-R04 | `CNPGP-AC-12;CNPGP-AC-13;CNPGP-AC-16;CNPGP-R6-AC-01` | `T04;T07;T08` |
| CNPGP-R05 | `CNPGP-AC-03;U-T09;U-T10;U-T11` | `T04` |
| CNPGP-R06 | `CNPGP-AC-04;U-T23;U-T24` | `T04;T05` |
| CNPGP-R07 | `U-T17;U-T25;U-T26` | `T05` |
| CNPGP-R08 | `CNPGP-AC-05;CNPGP-AC-06;CNPGP-AC-07;CNPGP-AC-08;U-T22;U-T27;CNPGP-R5-AC-03` | `T05;T11` |
| CNPGP-R09 | `CNPGP-AC-07;CNPGP-AC-08;U-T25` | `T05` |
| CNPGP-R10 | `CNPGP-AC-09;U-T04;U-T26` | `T05` |
| CNPGP-R11 | `CNPGP-AC-10;U-T32` | `T05` |
| CNPGP-R12 | `CNPGP-AC-11;U-T22` | `T06` |
| CNPGP-R13 | `CNPGP-AC-12;U-T01` | `T07;T10` |
| CNPGP-R14 | `CNPGP-AC-13` | `T08;T10` |
| CNPGP-R15 | `CNPGP-AC-14;U-T01;U-T15` | `T10` |
| CNPGP-R16 | `CNPGP-AC-15;U-T04;U-T05;CNPGP-R6-AC-05` | `T09` |
| CNPGP-R17 | `CNPGP-AC-16;U-T20;U-T21` | `T01;T11` |
| CNPGP-R18 | `CNPGP-AC-19;U-T23;U-T24;U-T27` | `T11` |
| CNPGP-R19 | `CNPGP-AC-18;U-T28` | `T12` |
| CNPGP-R20 | `CNPGP-AC-17;U-T19;U-T31` | `T06;T12` |
| CNPGP-R21 | `CNPGP-AC-09;U-T04;U-T25;U-T26` | `T05` |

> `[HYPOTHESIS]` 以上 R01–R21 的 case 分配為語意 seed；Main 必須在 freeze `trace-links.tsv` 前逐 column review 並以 `link_kind/rationale` 記錄依據。所有 19 legacy AC + 33 U-T + 12 R5 + 13 R6 + 6 R7 都在此次 mapping 的 union 中（可由 builder 的 exact-set check 確認）。

## Appendix B — 主要精確 locator 索引

| 主題 | locator |
|---|---|
| R-A1 33 U-T 全 PASS + 共用 evidence | `AMBP/current/upgrade-cases.tsv:2-34`；`scripts/build_ambp_r7.py:386-396`；`scripts/verify_full_landing.py:240-247` |
| execution-records 無 U-T | `evidence/windforge/qa/execution-records.json` keys `criteria/hard_gates`；`scripts/build_full_landing_qa.py:395-402`；`evidence/windforge/qa/raw/` 75 檔 |
| R-A1 舊 U-T 真狀態 | `AMBP/r7/acceptance-cases.tsv:21-53`（NOT_RUN 21 / HOLD 4 / PARTIAL 4 / PASS 4） |
| R-A2 52 oracle mismatch | `AMBP/sources.json:2-355` vs `AMBP/r7/acceptance-cases.tsv:2-84`；root cause `scripts/build_ambp_r7.py:289-313`（`:299` copy r6 oracle） |
| R-A2 靜默換 evidence 14 列 | `scripts/build_ambp_r7.py:295-297`；`AMBP/r7/acceptance-cases.tsv` AC-03/AC-17、U-T07/21/22、R5-AC-01..09 之 evidence 欄 |
| R-A2 coverage 模板 | `AMBP/r7/requirement-coverage.tsv:2-64`（R01–R21 L2-22；R22–R44 L23-45；R45–R57 L46-58；R58–R63 L59-64） |
| R-A2 真映射種子 | `AMBP/upgrade/requirement-coverage.tsv`；`AMBP/r5/requirement-coverage.tsv`；`AMBP/r6/requirement-coverage.tsv`；`AMBP/r7/requirement-coverage.tsv:59-64` |
| R-A3 64/13/6 dispos | `AMBP/r7/acceptance-cases.tsv:2-84`；`:21-53`、`:54-65`、`:66-78`、`:79-84` |
| 舊 R5 test 缺失 | `AMBP/r5/acceptance-cases.tsv` R5-AC-01..09 指 `tests/test_ambp_r5_guard.py`；目前 `tests/` 無此檔；R8 需新增 `tests/test_r8_r5_acceptance.py` |
| runner 不能跑 U-T | `scripts/qa_execution_runner.py:99-203`（只有 Q/HG）、`:206-252`（CLI case 分派） |
| builder 重跑不可覆蓋 | `scripts/build_ambp_r7.py:87-116`（archive_r6）、`:119-190`（base 取 r6）、`:386-396`；`scripts/r7_postrelease_truth_repair.py:115-139`（只重編 bundle） |
| R7 archive verifier 缺口 | `scripts/verify_full_landing.py:36-40,166-207` 只列 r4/r5/r6；`:452-463` 只驗 v0.1.0/v0.2.0 |
| background-only producer | `scripts/browser-e2e.mjs:163-191`；`scripts/run_windforge_journey.py:1-7,118-146`；`scripts/run_rendered_journey.py:1-8,282-303` |
| stale R7 evidence | `evidence/repair-r7-2026-12-22/verification.json`（bundle digest `141aac46…`）；`evidence/repair-r7-2026-12-22/final-regression/pytest.txt`（83 passed）vs `evidence/loops/2026-12-22-aes-fullstack-loop-v021/post-repair/pytest.txt`（90 passed） |
| R8 register R7 immutable 必要 | `AMBP/bundle/bundle.json` revision `2026.12.22-r7` digest `393f3241…`；`AMBP/archive/bundle-2026.12.21-r6/`、`AMBP/archive/sources-2026.12.21-r6.json`、`AMBP/archive/r6-metadata-2026.12.21/` |

---

**Lane A1 結論**：R-A1/R-A2/R-A3 均是 `OPEN_BLOCKING`；最小完整修補是「case-oracle registry + 真 runner/raw + per-case record + trace-links pivot + strict verifier」；不得用 R7 builder 重跑、不得重用 lifecycle/execution summary、不得已把 83/33 寫成 PASS 而未產生 raw。R8 才可將 83/83（含 33/33 U-T）宣稱為 local raw-backed，並仍維持 `TEST_ENV_ONLY` / `formal_qualification=false` / `host_authenticity_verified=false`。
