# R8A4 — CNPGP R8 對抗式驗證、破壞性 Mutation、證據／Claim／Secret／Manifest 稽核與 fail-closed 設計

> **Lane：** `R8A4`（adversarial verification / mutations / evidence / claims / secret / manifest）
> **工作區：** `C:\Projects\Agent_Workspace\CNPGP_Workspace`
> **本 lane 唯一寫入檔：** `workstreams/loop-r8/A4-adversarial-verification-audit.md`
> **狀態：** `READ_ONLY_AUDIT + DESIGN_ONLY`（未修改 canonical／代碼／資料；未 commit／push；未讀取任何憑證）
> **量測方式：** 以目前工作樹唯讀檢查，加上 `python -B`／PowerShell 唯讀統計；未執行會寫入 repo 的 build／runtime／install／verifier `--out` 流程。本文所有「已觀測」均為 snapshot 事實；所有「R8 應有行為」均為待 Main 實作的設計，不是已通過的實測。

---

## 0. 摘要裁決

**目前 repo 的既有 verifier 可以證明部分 R7 本地結構，但不能作為 R8「全量完成」或「無缺口」的 fail-closed Gate。** 主要證據如下：

1. `verify_full_landing.py` 目前回 `ok=true`、`CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7`、`errors=[]`，但同一工作樹已有 **7 個 tracked `source/*.md` 被刪除**、`AMBP/current/current-status.json` 的 `remaining_holds=[]` 與仍在 `OPEN_BLOCKING` 的 findings 並存，且 lifecycle receipts 中有 **21 個 `evidence_sha256` 已 stale**。這證明現行 full-landing verifier 沒有把 manifest、receipt 內部 digest map、findings／current truth 交叉綁定。
2. `verify_capability_registry.py` 目前回 `ok=true`、`CAPABILITY_REGISTRY_STRUCTURAL_OK`，但 RFCC gates 只過 **9/10**（`license_coverage=false`，63.64%），且仍有 **3 個 `DEFER`**（`terrain.generate`／`physics.simulate`／`navigation.solve`）。這與 R8「完整實作、不可留 DEFER／未實作能力」直接衝突。
3. `verify_release.py` 目前因 7 個被刪除的 source 檔無法通過 manifest，但同一份輸出中前五個 `checks` 仍硬編碼為 `true`；也就是「有錯誤」與「check summary 說通過」可以同時出現。
4. 以 `jsonschema` 對現行資料實測：**9/9 個 `evidence/sbb-runtime/decisions/*.json` 不符合** `contracts/domain/acquisition-decision.schema.json`；**267/267 個 provider-registry rows** 與 **17/17 個 toolchain.lock rows** 不符合 `contracts/domain/provider.schema.json`。SBB verifier 只做寬鬆欄位檢查，schema 從未被當作 validator。
5. `evidence/acceptance-v0.2.1/secret-scan.json` 自述 `scanned_files=2247`、`skipped_files=18101`、`ok=true`；`secret_scan.py` 會跳過 `dist`、`plugin-dist`、`.toolchain`、`.git`、大於 2MB 的檔案、不可 UTF-8 解碼的檔案，且沒有 `--deny-file`、policy report 或 git history 掃描。這是 fail-open，不可作為「secret scan clean」的全量證據。
6. R8 必須新增一個**單一 canonical R8 gate**（建議 `scripts/verify_r8.py`）加**一個在暫存 clone 上跑的破壞性 mutation runner**，而不是繼續把多個 R6／R7／R4 專用 verifier 的綠燈拼成全量完成。

**R8 目標裁決：** 舊 R7 結果只能作為 `HISTORICAL_BASELINE_IMMUTABLE`；只有在 R8 全量清單、R-A1..R-D2 全部關閉、raw evidence 綁定、manifest LF/CRLF 一致、secret scan fail-closed、optional external 分離，且 clean-room rebuild + remote readback 通過後，才能宣稱新版 CNPGP AMBP R8 完成。外部獨立評測／J5／宿主簽章／Steam／OSS 選擇屬 optional external，**只能是 nonblocking optional TODO，不得列入 HOLD 或阻斷**。

---

## 1. 本次唯讀 snapshot 結果

| 檢查 | 觀察 | 判定 |
|---|---|---|
| `python -B scripts/verify_full_landing.py` | `ok=true`、`CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7`、`errors=[]` | 只能證明現行 R7 檢查器自身通過；不可證明 R8 |
| `python -B scripts/verify_release.py` | `ok=false`、`FAIL_CLOSED`、7 errors；`delivery_manifest=false`，但前五個 check 仍為 `true` | 目前工作樹 manifest 已 stale；check summary 不可信 |
| `python -B scripts/verify_capability_registry.py` | `ok=true`、gates `9/10`、`license_coverage=false`、3 DEFER、missing licenses `aes-pa-ases`/`blender-python`/`git`/`python` | Gate 未全過卻回 `ok=true`；不能稱能力層完成 |
| `jsonschema` 實測 SBB decisions | 9/9 invalid（例如缺 `state`，且 legacy camelCase 不符合 domain schema） | 需要 schema-versioned migration 與真正 validator |
| `jsonschema` 實測 provider registry／lock | 267/267 provider invalid；17/17 lock invalid（如缺 `schema_version`、缺 `capability_ids`） | 需要 canonical data migration，不是只加 verifier 文字 |
| `AMBP/current/upgrade-cases.tsv` | 33 rows，但 `evidence_ref` 只有 1 個：`evidence/windforge/qa/execution-records.json` | R-A1 仍未關閉 |
| `AMBP/r7/requirement-coverage.tsv` | 63 rows；`r7_case_ids` 只有 6 種、`task_ids` 只有 11 種；21 requirements 為 `NO_OIRP_ATOM_PRE_R4_HISTORICAL` | R-A2 模板化仍未關閉 |
| `AMBP/r7/acceptance-cases.tsv` | 83 rows；可見 21 `NOT_RUN`、4 `HOLD`、4 `PARTIAL_LOCAL_STRUCTURAL_R4`、4 `PASS_LOCAL_BROWSER` 等混合狀態；只有 27 個不同 evidence 路徑 | R-A3 歷史 baseline 仍可被 verifier 當成存在即通過 |
| `evidence/lifecycle/*.json` | 100 份；去除前綴後僅 8 種 detail 模板；`raw_ref`=0、`command`=0；53 種 ref sets；目前 21 個 `evidence_sha256` stale | R-C1 及 verifier stale-hash 盲點 |
| `AMBP/machine/checkrun_contract.tsv` | 34 rows；7 `NOT_RUN`；另有多個 `HOLD_*`／`BLOCKED_FORMAL`／`NOT_RUN_TARGET` | R-D1 未關閉；舊 toolchain verifier 反而要求 `NOT_RUN` |
| `AMBP/current/current-status.json` | `verified_at=2026-12-21T18:30:12Z`，但 revision 是 `2026.12.22-r7`；`remaining_holds=[]`，findings 仍有 `OPEN_BLOCKING` | R-D2 時間／truth drift |
| `evidence/acceptance-v0.2.1/secret-scan.json` | `scanned=2247`、`skipped=18101`、`ok=true`、findings=[] | 高 skip 但仍綠；secret gate fail-open |
| `DELIVERY-MANIFEST.json` | 3413 files；`manifest_digest=519b2f82…`；目前 manifest 列有 7 個已刪 source 檔 | 需要 R8 exact-set 重建 |
| `git status` | 7 個 `source/*.md` 刪除；4 個 untracked（R8 baseline／loop evidence／`source/OLD/`） | 工作樹非 clean；final publication 前必須收斂 |
| `.github` | `git ls-files '.github/**'` 為 0 | 目前 repo 沒有可宣稱的 protected CI／workflow；publication gate 不可虛稱 CI 保護 |

**未在本 lane 執行的項目（標為 `UNVERIFIED_NOW`）：** full pytest、Node tests、GUT、實際 render、背景 E2E、AES 控制鏈新一輪執行、dist rebuild、GitHub API readback、任何安裝／修補腳本。原因：本 lane 權限只允許唯讀與單一 Markdown 寫入，且部分腳本會改寫 tracked evidence。

---

## 2. 現有 verifier／script／tests／artifact 深度審計

### 2.1 `scripts/verify_full_landing.py`（R7 專用 main verifier）

**已被它證明的事情（可保留）：**

- `validate_sources_and_bundle`：sources／bundle revision 固定 `2026.12.22-r7`；requirements R01..R63；acceptance 83 序列；bundle member hash、bundle inventory、bundle `bundle_digest`、`scope_state=OPEN`、DAG unknown dependency／cycle（L83-L162）。
- `validate_archives`：r4／r5／r6 bundle digest 與部分 archive member hash（L166-L206）。
- `validate_qa_and_art`：QA receipt + prereg + execution + review refs 經 `validate_qa_semantic_chain`；60 criteria／15 gates、85/75/80 floors、command raw／exit／review arms 有真實檢查（L301-L365）。
- `validate_aes_and_sbb`：9 個 F02..F10 的 started／finished／grant／allow／deny／receipt 基本存在與 digest 對齊；AES state DB table 可讀（L366-L423）。
- `validate_game_and_store`：gameplay 40/40 JSON、GUT log 字串、store 9 張截圖 hash、video 存在（L424-L450）。
- `validate_immutability`：只驗 `v0.1.0`、`v0.2.0` peeled commit（L452-L463）。

**Fail-open／R8 不足：**

1. **R-A1**：`AMBP/current/upgrade-cases.tsv` 只檢查 `execution_status==PASS_LOCAL_FULL_LANDING` 且 `(root/evidence_ref).is_file()`（L240-L247）。33 rows 共用 `evidence/windforge/qa/execution-records.json` 也會通過；它不檢查 case_id 是否真的出現在 raw，也不要求 per-case command/exit/stdout/stderr/hash。
2. **R-A2**：`requirement-coverage.tsv` 只檢查每個 ref 存在（L276-L281），不解析 `r7_case_ids`／`task_ids`／`atom_ids`，不驗 mapping closure、不驗 oracle、不驗「同一個 case 是否被 20+ 需求當模板」。`r7_case_ids` 只有 6 種、`task_ids` 只有 11 種的現況可以通過。
3. **R-A3**：`acceptance-cases.tsv` 只驗 83 rows、最後 6 個 ID、evidence 路徑存在（L283-L289），不驗 exact 83 ID（例如中段替換）、不驗 status、不驗 r7_disposition、不驗 raw。歷史 baseline 的 `PASS_LOCAL`／`HOLD`／`NOT_RUN` 只要 evidence 檔存在就能留在 current projection。
4. **R-C1**：lifecycle 只驗 001..100、receipt status、`check.passed`、`evidence_refs` 存在（L225-L239）；不驗 receipt 的 `evidence_sha256` map、不驗 `raw_ref`／command／exit、不驗 item-specific 多樣性。目前 21 個 stale hash（`AMBP/sources.json`、`AMBP/OIRP-ATOMS.jsonl`）完全不影響 full-landing 綠燈。
5. **R-B1／R-B2**：SBB 只跑 `validate_sbb_coverage`（L366-L390），而該函式檢查寬鬆 subset，不呼叫 `jsonschema`，不驗 `contracts/domain/acquisition-decision.schema.json` 的 required／additionalProperties；因此 9/9 真 invalid decisions 仍能通過。provider registry／lock 沒有被 provider schema 驗證；`validate_sbb_coverage` 只取 `provider_id` 集合。
6. **R-B3**：SBB coverage 的 `now` 固定為 `2026-12-21T12:00:00Z`（L375）；不檢查目前時間、不檢查 expired 的 build-time 相對性；selected provider 與 lock／registry 的狀態衝突只做最低限度檢查。
7. **AES receipt 深度不足**：per-WP 只檢查 ticket task_id、grant ticket/mission、allow=`ALLOW`、deny=`DENY`、finished digest／flags、receipt ok（約 L394-L420）；不檢查 raw stdout/stderr、exit、grant scope 是否符 WP、denied request 是否真為 wrong scope、DB 行數是否和 JSON 一致、nonce／時間／過期。
8. **Render／store 只看 summary**：render 只讀 `report.json` 的 flags、counters、`audio_driver=="WASAPI"`；不驗 PNG 存在數／hash、window audit raw、報表 subject/project digest 是否等於目前 worktree、是否為固定字串偽造。store 只驗 9 張 screenshot hash 與 video 存在，不驗 video size/hash、metadata subject、是否重複圖。
9. **QA chain 有強檢查但 binding 不完整**：`validate_qa_semantic_chain` 對 command raw／exit／argv／digests／reviews 很強，但 `validate_qa_and_art` 直接信 receipt 內部的 `preregistered_case_set_ref`／`execution_records_ref`，沒有把它們釘死在 canonical path；也不驗 receipt 自身檔案的 SHA 釘選在 R8 truth。`evidence/windforge/pdqs-receipt.json` 確實有 `execution_records_sha256`／`preregistered_case_set_digest`，但 domain guard 只在欄位存在時才驗，full-landing 則完全不驗這兩個 receipt-level digest。
10. **缺代際／manifest／remote**：不檢查 `DELIVERY-MANIFEST.json`、不呼叫 secret scan、不檢查 version `0.2.2`／`0.3.0`、不檢查 `v0.2.1`／`v0.2.2` tag、不檢查歷史 dist bytes、不檢查 GitHub release／asset／remote main。
11. **假 flag**：`validate(..., require_local_artifacts=True)`（L466）函式內沒有任何使用；`verify_fullstack.py --allow-missing-local-artifacts` 因此沒有作用，屬於死參數。
12. **R7 綁死**：`EXPECTED_R7_REV`／`EXPECTED_R7_STATUS` 寫死（L39-L40、L88、L213、L217、L478-L493）。R8 若只改資料不改 gate，會出現「舊 verifier 測不到新 truth」或「新資料無法被驗」的斷層。

### 2.2 `scripts/ambp_full_landing_guard.py`、`verify_ambp_upgrade.py`、`verify_fullstack.py`

- `ambp_full_landing_guard.py` 仍是 **R6** 包裝：`kind=CNPGP_AMBP_R6_FULL_LANDING_GUARD`（L40），只把 `verify_full_landing()` 與 `validate_receipt()` 的 errors 串接；沒有 R8 版本、commit、run id、raw digest、claim registry，也沒有阻止 stale finding／current-status 矛盾。
- `verify_ambp_upgrade.py` 與 `verify_fullstack.py` 只是 `verify_full_landing.validate()` 的薄 wrapper（`verify_fullstack.py` 甚至有未使用的 `require_local_artifacts` 傳遞）。它們會讓舊文件／腳本誤以為 R8 已驗。
- **必要處置：** R8 期間把它們改成 forwarding wrapper 到 `verify_r8` 並回傳 R8 status，或明確凍結為 `HISTORICAL_R7_ONLY` 且不出現在 R8 publication gate；不能同時保留一個「舊 pass」與一個「新 fail」供選擇性引用。

### 2.3 `scripts/cnpgp_domain_guard.py`

- 好處：直接呼叫 `validate_qa_semantic_chain`，檢查 rubric thresholds（讀檔但要求非空），有 `execution_records_sha256`／`preregistered_case_set_digest` 時做 hash；這是現有 verifier 裡最接近 fail-closed 的一塊。
- 缺口：
  - 兩個 digest 欄位是 **optional**（`if ... in receipt`，L48-L54）；R7 receipt 剛好有，但若偽造 receipt 刪掉欄位，仍然可用「自洽檔案」通過語意鏈。
  - `execution_records_ref`／`preregistered_case_set_ref` 由 receipt 決定，沒有 canonical path pin；可指向 worktree 內另一個自洽鏈。
  - `criteria_exact_60`／`hard_gates_exact_15` 在 checks 只檢查 list 長度（`len(...)`），雖然 semantic chain 會抓 ID，但單獨讀 checks 的人會被誤導。
  - 沒有 commit SHA／input digest／runner／claim registry；不能證明是哪一版 product tree 的 QA。

### 2.4 `scripts/verify_capability_registry.py`

- **優點：** 對 23 個 capability IDs 做 exact sequence、field／rationale／BUILD_DELTA justification／DEFER reactivation、provider refs 在 registry、evidence refs 存在等檢查，已有 7 個負向 tests。
- **Fail-open 點：**
  1. `ok = not errors`（L189）與 `rfcc_gates` 完全脫鉤；目前 `license_coverage=false`、RFCC 9/10，仍回 `ok=true`、`CAPABILITY_REGISTRY_STRUCTURAL_OK`。
  2. 3 個 `DEFER` 只要 scope_class=`DEFERRED_FUTURE_SCOPE` + 有 condition 就合法（L92-L99）；R8 要求**全部實作**，DEFER 必須為 0。
  3. `provider_traceability` gate 使用 `not errors or all(...)`（L164-L166），只要 errors 裡沒有特定字串就可能為 true；不檢查所有 lock providers、all capabilities、crosswalk one-to-one、alias collision。
  4. `duplicate_tool_identity` 只做 `display_name` 正規化重複計數（L132-L153），不檢查 `provider_id` 重複、alias 指向同一 provider、同 lock 多 capability 的真實 identity；目前 267 providers 中 72 個 normalized duplicate 的歷史說法也未由 current gate 失敗阻止。
  5. `license_coverage` 只要求 reference providers 有非空 license（L143-L150）；目前 63.64%，4 個 missing（`aes-pa-ases`／`blender-python`／`git`／`python`）；不驗 license 與 lock 一致、不驗 rights evidence 或 external legal optional 邊界。
  6. `provider_qualification` 只抓 `qualification_status=="QUALIFIED" and not digest`（L154-L162），不驗 `provider.schema.json`、不驗 registry 中 0 Qualified 與 SBB `provider_state=Qualified` 的衝突。
  7. `invocation_evidence` 只檢查 evidence 檔存在（L170-L174），不驗 raw、exit、hash、command；`integration_regression` 只檢查兩個檔存在（L175-L179），不執行。
  8. 沒有 required／APPROVED_NA triage、沒有 per-tool TRC／rollback receipt、沒有 optional external 邊界；R8 不可沿用現行 `ok=true` 宣告能力層完成。

### 2.5 `scripts/verify_release.py`

- **優點：** 檢查現行 version/status、dist 3 個 artifacts（wheel／plugin zip／full zip）bytes+sha、`SHA256SUMS.txt` 對應、plugin zip root、full zip required entries、plugin tree manifest self digest、toolchain lock/profile/lock-update digest、DELIVERY-MANIFEST 自 digest 與逐檔 hash。
- **缺口：**
  1. version/status 寫死 `0.2.2`／`MAIN_PRIMARY_RELEASED_V0_2_2`（L23-L25）；R8 版本需由 truth 讀取，不能複製多份常數。
  2. `checks` 的 `version_and_status`、`artifacts_and_checksums`、`plugin_tree_manifest`、`zip_hygiene`、`release_docs` 永遠是 `True`（L262-L266），即使 errors 非空；實測目前 7 errors 但前五個 check 仍 true。必須改成每個 section 的 `len(errors)==start` 或等價 boolean。
  3. manifest 只驗「manifest 列出的檔存在且 hash 相符」（L234-L248）；不驗 manifest 是否缺檔、是否多列 ignored／untracked、是否與 tracked tree exact set、duplicate path、case collision、symlink。刪除 tracked 檔但 manifest 也刪列即可通過；漏掉檔案也可通過。
  4. zip boundary 只掃 forbidden directory parts（L70-L86）；不驗 `../` traversal、absolute path、duplicate names、symlink entry、CRC/testzip、壓縮炸彈、內嵌 manifest、wheel METADATA 版本與 RECORD。
  5. `plugin_names` 只檢查 prefix `cnpgp/`（L150-L151）；未要求 plugin zip 必有 `PLUGIN-MANIFEST.json`，也未比對 plugin-dist 檔案樹與 zip 內容。
  6. `source_tree_digest` 用 `path.stat().st_size` + `sha256_file` 的 **raw bytes**（L36-L51）；沒有 LF 正規化。Windows／Linux checkout、CRLF 轉換、zip 重建都可能造成 digest drift（正好是 APGGE RCA 的 91 檔 manifest byte drift 教訓）。
  7. `SHA256SUMS.txt` parser 用 `if "  " in line` + dict 覆寫（L118-L126）；重複行、多餘行、缺行不會被精確檢查；CRC/leading `*` 格式也不處理。
  8. 不驗 `dist/` 歷史版本（0.1.0／0.2.0／0.2.1／0.2.2）是否仍等於對應 tag tree 的 blob；不驗舊 tag/release/assets。`validate_immutability` 只存在 full-landing 且只兩 tag，release verifier 完全不管。
  9. 沒有 commit SHA、run id、verifier raw receipt、secret scan 結果、remote main/tag/Release/assets readback、CI/checkrun 狀態；local release PASS 不能替代遠端 publication。

### 2.6 `scripts/secret_scan.py`

- 目前 regex 只有 4 個：`ghp_...`、`github_pat_...`、`AKIA...`、private-key block；另有 credential filename 字串偵測（含 `GITHUB-REPO_SHW097`）。
- `SKIP_DIRS` 跳過 `.git`、`.toolchain`、`.tmp`、`.pytest_cache`、`chrome-profile`、`build`、`plugin-dist`、`dist`（L17）。等於不掃 shipped dist ZIP／plugin ZIP 與歷史。
- 只掃 `TEXT_SUFFIX` 清單（L18）；沒有 `.env`、dotfile wildcard（雖然 `""` 支援 extensionless，但大小與解碼限制仍會 silent skip）、`.jsonl`、`.lock`、`.cs`、`.java`、`.xml`、`.sql` 等。
- `len(raw) > 2_000_000` 直接 `skipped += 1`（L42-L44）；不可 UTF-8 decode 也直接 skip（L45-L47）；**任何 skip 都不使 `ok=false`**。
- 無 `--deny-file`、無 `--policy`、無 archive scan、無 git history scan、無 `skipped_paths`／reason、無 exit code 2 config error；目前 `evidence/acceptance-v0.2.1/secret-scan.json` 就是「2247 scanned / 18101 skipped / ok=true」。
- 無 raw stdout/stderr hash、無 run id / commit SHA；無法綁定掃的是哪個 tree。

### 2.7 `scripts/build_delivery_manifest.py`

- 直接 `root.rglob("*")` 收集**檔案系統上所有非 SKIP_PARTS 檔案**（L36-L56），不是 `git ls-files`；會把 untracked、未 commit、並行 lane 正在寫的檔案納入，或排除不應排除的檔（`.codex-plugin` 不排除，這可能 correct；但沒有 explicit policy）。
- `sha256_file(path)` 是 raw bytes（L52）；`bytes` 是 raw size；無 LF 正規化、無 hash policy、無 text/binary 分類。
- `created_at = now` 若未指定（L58-L59），每次重建 digest 都不同；manifest digest 含 `created_at`（L63-L65），不可重現。
- 沒有 `--verify`、沒有 exact-set、沒有 commit binding、沒有 `manifest_digest` 以外的 subject digest；不檢查對稱差集、duplicate path、case-insensitive collision、symlink／reparse point、ignored path。
- SKIP_PARTS 含 `.toolchain`／`.tmp`／`.git`／`.godot`／`.venv` 等合理目錄，但不含 `.github`、`node_modules` 有含、`build` 有含、`dist` 不跳過（dist 必須進 manifest，這點正確）；但 `.pytest_cache` 等只在部分地方列。
- 現行 manifest（3413 files、`manifest_digest=519b2f82…`）因 tracked source 檔被刪而與工作樹不一致；full-landing 不檢查它，release verifier 檢查時才失敗。這證明需要把 manifest 併入 canonical gate。

### 2.8 `scripts/full_landing_runtime.py`

- `build_one` 直接硬編 `provider_state="Qualified"`、`formal_qualification_claimed=False`、`created_at="2026-12-21T00:00:00Z"`、`expires_at="2027-01-20T00:00:00Z"`、`decided_by="main"`（約 L130-L160），且每次 `build-sbb` 覆寫 `evidence/sbb-runtime/decisions/*.json`。
- 只覆蓋 `F02..F10` 9 個 WP；與 R8 33 U-T 或多 requirement mapping 不相容。
- `provider_state="Qualified"` 直接與 `stack/provider-registry.json` 全部 `qualification_status=NOT_QUALIFIED`（0 Qualified）衝突；且 decisions 不符合 `acquisition-decision.schema.json`（缺 `state` 等）。
- 這不是 raw evidence 生成器，只是 deterministic fixture writer；R8 不可把它當作 provider qualification 或 SBB 真實執行證據，除非重新設計成 schema-conformant、綁定 receipt/commit 且不含 canned Qualified。

### 2.9 `scripts/verify_toolchain_install_adjudication.py`（舊 R4 基線）

- 它的 contract 是「R4 尚未安裝」：要求 `status=INITIAL_RULING_ACTIVE_FOR_T-U04B`、`installed_in_r4=false`、`installed_verified=false`、gates `status=NOT_RUN`（L163、L207-L210、L243-L244、L275-L278）；只驗 adjudication JSON/TSV/docs 與 provider registry selected 12 覆蓋，不讀安裝 receipt。
- 它與 R8 的「全部工具／能力已落地」相反：如果 R8 真安裝與驗證，這個 verifier 會因 `NOT_RUN` 條件失敗；如果它通過，則 R8 不能同時宣稱已完成安裝。因此只能當 `HISTORICAL_R4_ADJUDICATION_ONLY`，不可列入 R8 current gate。
- 缺 raw install／checksum／license／smoke／rollback receipt、缺現行 toolchain install 真況；它的 `limitations` 自己也寫「no external tool was installed」。

### 2.10 `tests/`、`dist/`、`DELIVERY-MANIFEST.json`、`evidence/acceptance-v0.2.1/`、`verify_*` docs

**tests 現況**

- 有：`test_full_landing_verifiers.py`（只有 repo 正例、wrapper 存在、empty root、missing receipt、safe_rel 等少量負例）、`test_full_landing_runtime.py`（SBB/grant/unattended/RCA/QA chain 單元負例，品質較好）、`test_capability_registry.py`（7 tests，但其中 `test_registry_valid_and_23_capabilities` 明確 assert `license_coverage is False` 與 3 DEFER，即把舊缺口當測試期待）、`test_toolchain_install_adjudication.py`（10 tests，全部綁 R4 未安裝狀態）。
- 缺：`test_secret_scan.py`、`test_delivery_manifest.py`、`test_release_verifier.py`、`test_r8_mutations.py`、`test_r8_claims.py`、`test_r8_remote_readback.py`、`test_r8_receipt_envelope.py`；沒有針對 `ambp_full_landing_guard` / `verify_ambp_upgrade` / `verify_fullstack` exit code 的 test。
- 現有 negative tests 多數直接測 `src/cnpgp/full_landing.py` 函式，不是對一份 repo clone 做端到端 mutation；因此即使函式有負例，verifier top-level 仍可能漏抓資料層（例如 21 stale hash、7 deleted source files）。

**dist 現況**

- `dist/` 有 0.1.0、0.2.0、0.2.1、0.2.2 的 full/plugin/wheel 與 `SHA256SUMS.txt`、`ARTIFACTS.json`；`verify_release.py` 只驗 current `0.2.2` artifacts，不驗舊版本 dist 是否與 tag/blob 相同。
- R8 發布新版時必須保留 0.1.0..0.2.2 原 bytes，並新增 0.3.0（或 truth 指定版本）產物；不可用 rebuild 覆寫舊版本。

**evidence/acceptance-v0.2.1/**

- 有 `clean-room-recheck.json`、`exe-package.json`、`exit`／stdout／stderr 文字、`secret-scan.json`；`exe-package.json` 的交付 EXE 路徑指向 ignored `.toolchain/delivery/acceptance-v0.2.1/...`，且 clean-room 記錄只有摘要（stdout 字串、exit 0），沒有將 EXE bytes 或其摘要放進 tracked manifest，外部 clone 沒有 EXE 可重驗。
- `secret-scan.json` 的 18101 skip 見上；它不能證明 shipped archive／full ZIP 無 secret。
- `evidence/acceptance-v0.2.2/` 不存在；R8 若宣稱 v0.3.0 acceptance，必須有新的 tracked acceptance 目錄／manifest 與 same-digest raw，不可沿用 v0.2.1 摘要。

**verify_* docs／現行 claims**

- `verification/AMBP-R7-ACCEPTANCE.md`、`verification/AMBP-R4..R6-ACCEPTANCE.md`、`evidence/release-v0.2.1|v0.2.2/*`、`AMBP/current/current-status.json`、`research/audit-v021-2026-12-22/findings.json` 目前並存；R7 acceptance／release 文件仍引用 R7 status／digest，部分文件引用 `ambp-verification.json`／`fullstack-verification.json` 的舊狀態字串，與實際檔（r7 FULL_LANDING JSON）不一致（R-D2）。
- `AMBP/current/current-status.json` 有 `verified_at` 早於 revision 日期、`remaining_holds=[]` 與 findings `OPEN_BLOCKING` 並存；因此「current truth」目前不可被下游當作唯一真相。

---

## 3. Findings（R-A1..R-D2 與 APGGE RCA 教訓）

| ID | 嚴重度 | 事實（snapshot） | RCA／影響 | R8 退出條件 |
|---|---|---|---|---|
| F-01 | P0 | `verify_capability_registry.py` `ok=true` 但 RFCC 9/10、license 63.64%、3 DEFER | `ok` 只看 errors，不看 gate；DEFER 被當合法 future scope；無「全量完成」判準 | 所有 10 RFCC gates=true、license 100%、DEFER=0、provider schema 全 valid；`ok` 綁 gates |
| F-02 | P0 | R-A1：33 個 U-T 共用 `evidence/windforge/qa/execution-records.json`；verifier 只驗存在 | 沒有 per-case raw；相同 summary 可被 33 次引用；無法排除 copy/paste／未執行 | 每個 case 有 case-specific raw receipt（argv/exit/stdout/stderr/subject/build/input digest）；不可用單一 summary 取代 |
| F-03 | P0 | R-A2：63 req 僅 6 種 `r7_case_ids`、11 種 `task_ids`；21 req 無 OIRP atom | traceability 是文字模板不是 closure；verifier 不 parse mapping | inequality／template collapse 檢查、requirement↔case↔task↔oracle↔atom many-to-many closure；無 orphan／unbound |
| F-04 | P0 | R-A3：83 acceptance 混 21 NOT_RUN、4 HOLD、4 PARTIAL、4 historical baseline；verifier 只驗 evidence 路徑 | current ledger 可留歷史未執行；verifier 無 status gate／raw gate | R8 active cases exact-set 且全部有 current raw；`HISTORICAL` 只可存在 archive／history column |
| F-05 | P0 | R-B1：9/9 SBB decisions fail domain schema；`provider_state=Qualified` 與 registry 0 Qualified 衝突 | 寬鬆 subset validator 取代 JSON schema；canned Qualified 造成假合格 | SBB decisions 全部經 versioned JSON Schema 驗證；provider_state 與 registry 一致；不但 selected≠qualified；raw 綁定 |
| F-06 | P0 | R-B2：267/267 provider rows、17/17 lock rows fail `provider.schema.json` | 資料模型 camelCase／缺 required／`capability_ids` 不存在；schema 從未被當 validator | 遷移 provider／lock 到 schema-conformant 格式，或新增 versioned adapter，但 gate 必須以真正 schema validation 為準 |
| F-07 | P1 | R-B3：license coverage 63.64%（缺 aes-pa-ases、blender-python、git、python）；3 DEFER；duplicate display-name 歷史 72 | license metadata／identity／capability 完整度未閉合；DEFER 被保留下來 | 100% license metadata、0 DEFER（terrain/physics/navigation 真 provider+code+evidence）、identity canonical map 無 collision |
| F-08 | P1 | R-C1：100 lifecycle 收據只有 8 種 detail 模板、0 raw_ref/command、53 ref sets、21 hash stale | 模板化「item-specific」receipt；full-landing 不驗內部 hash map；R8 工作樹變更後已 stale | 每項 item-specific detail、raw/command/exit/digest、唯一或合理 selector；verifier 重算所有 evidence_sha256 並綁 R8 truth |
| F-09 | P1 | R-D1：checkrun_contract 34 rows 仍有 7 NOT_RUN + HOLD/BLOCKED 舊 rows；舊 toolchain verifier 要求 NOT_RUN | 舊基線被當 current 或缺證據；與 R8 完成狀態衝突 | current checkrun 無 NOT_RUN/HOLD/BLOCKED；舊 rows 只可放 `AMBP/archive` 並註明 historical |
| F-10 | P1 | R-D2：current-status `verified_at=2026-12-21T18:30:12Z` 早於 r7 日期；`remaining_holds=[]` vs findings OPEN_BLOCKING；release docs／skills 舊路徑狀態 | truth drift、時間戳不可信、文件引用過時；沒有單一 derived current view | `truth.json` 由 checks 計算 derived status；時間由執行 receipt 產生；所有 current docs/skills 指向 R8；時間順序檢查 |
| F-11 | P1 | QA raw chain 存在但 receipt-level digest optional、refs 可由 receipt 改路徑；render/store/AES 多數只看 summary | 強函式只覆蓋 QA；其他證據仍可摘要偽造；`require_local_artifacts` 死參數 | 所有 receipt 用同一 envelope schema、canonical paths、subject/input/commit/run id、raw hash；render／AES／store 具體 raw 驗證 |
| F-12 | P1 | release verifier 的五個 check 恆 true；manifest 只逐列存在不 exact-set；source tree digest raw bytes；不驗舊 tag/dist/remote | 綠燈可與錯誤並存；manifest 可漏檔；跨 OS 換行漂移；remote claim 無依據 | segment-level checks、tracked exact-set manifest v2（LF policy）、historical dist/tag immutability、remote readback schema |
| F-13 | P0 | secret scanner 跳過 dist/plugin-dist/.toolchain/.git、大檔、decode 失敗；evidence 顯示 18101 skipped 仍 ok；無 deny-file/history | Secret 可藏於 archive／大檔／非 UTF-8／history；skip 不影響綠燈 | fail-closed policy、explicit deny-file exit 2、archive+history 掃描、0 unexplained skip、無 secret 值輸出 |
| F-14 | P1 | DELIVERY-MANIFEST 3413 rows；目前 7 個 deleted source 檔令 release fail；full-landing 仍 pass；created_at rolling、無 scope／commit | manifest 不是 canonical gate；worktree dirty 可被忽略；不可重現 digest | manifest v2 由 tracked tree 生成、exact-set verify、deterministic created_at、commit binding；full-landing 必檢 manifest |
| F-15 | P1 | 多數 R7 receipts 無 commit SHA／run id／input digest／stdout/stderr raw ref；只有 QA 有 command raw；`full_landing_runtime` 寫 canned Qualified | 證據不可追溯到實作 commit；stale receipt 難偵測；兩階段 commit 自指未解 | 統一 receipt envelope（commit/run/input/raw/exit/claim）；候選 commit A + evidence commit B + readback commit C 兩階段 |
| F-16 | P1 | optional external 與 blocking HOLD 無 machine schema；current-status 有非阻斷清單但 findings 仍 OPEN_BLOCKING；remaining_holds 空 | 可把外部 optional 當 HOLD 阻塞，或把 core 降級成 optional；claims 不一致 | `optional_external_todos` 與 `blocking_holds` 分離 schema；core 不可在 optional；optional 不可在 holds/gates |
| F-17 | P1 | 多個 legacy R4/R6/R7 verifier 仍可 pass／被引用；無 `.github` workflow；無 secret/manifest/release mutation tests；full_landing_runtime writes Qualified | 舊綠燈假象；publication 無真正 CI；資料層 mutation 未被測；scheduler/治理重複風險 | 單一 R8 gate；legacy 標 historical／forwarding；mutation suite ≥ 42；governance budget 與 single-writer 檢查 |
| F-18 | P2 | source docs 有刪除、R8 untracked evidence；目前 manifest 與 worktree 不同步 | R8 並行 lane／未提交證據易污染 manifest；clean-room 會失敗 | final 前 clean worktree（除 ignored）／tracked R8 artifacts commit；clean-room exact commit；manifest 重建 |

### 3.1 R-A1..R-D2 → 新檢查／mutation 對應

| 原 finding | 主要 R8 checks | 必要 negative mutations |
|---|---|---|
| R-A1（33 U-T 無獨立 raw） | R8V-17、R8V-18、R8V-23..25 | R8-M01、M02、M23、M24 |
| R-A2（case/task 追溯模板化） | R8V-11..16、R8V-21 | R8-M03、M04、M06、M08 |
| R-A3（64/83 歷史 baseline） | R8V-12、R8V-16、R8V-17、R8V-20 | R8-M05、M20 |
| R-B1（SBB schema／Qualified 衝突） | R8V-39..42、R8V-45（provider/SBB schema） | R8-M09、M10 |
| R-B2（provider/lock schema） | R8V-41、R8V-46 | R8-M11、M12 |
| R-B3（license/3 DEFER/identity） | R8V-40..46 | R8-M12、M13、M14、M25（optional core） |
| R-C1（lifecycle 模板） | R8V-26、R8V-27 | R8-M15、M16、M17 |
| R-D1（checkrun 舊 NOT_RUN/HOLD） | R8V-43 | R8-M18 |
| R-D2（文件／時間戳／skills／legacy） | R8V-44、R8V-48（docs）、R8V-58 | R8-M19、M40、M42 |
| APGGE RCA：CRLF/manifest、stale readback、secret fail-open、optional HOLD、治理過重、單一 writer | R8V-06、R8V-28..36、R8V-48..58 | R8-M28..M32、M34..M39、M41 |

---

## 4. R8 canonical truth、envelope 與狀態設計

### 4.1 `AMBP/r8/truth.json`（建議新檔；由 Main 產生）

最小必要欄位：

```json
{
  "schema_version": 1,
  "kind": "CNPGP_AMBP_R8_TRUTH",
  "revision": "2026.12.23-r8",
  "product_version": "0.3.0",
  "canonical_writer": "Main",
  "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
  "formal_qualification": false,
  "host_authenticity_verified": false,
  "scope_state": "OPEN",
  "sources_digest": "<sha256>",
  "bundle_digest": "<sha256>",
  "exact_sets": {
    "requirements": ["..."],
    "acceptance_cases": ["..."],
    "dag_tasks": ["..."],
    "lifecycle": ["001", "..."],
    "pdqs": ["Q01.1", "..."],
    "hard_gates": ["HG01", "..."],
    "tools": ["..."]
  },
  "allowed_active_statuses": ["IMPLEMENTED_VERIFIED_LOCAL"],
  "optional_external": ["external independent evaluation", "J5/host attestation", "Steam/store", "OSS legal review"],
  "historical_immutable": {
    "tags": {"v0.1.0": "<peeled_commit>", "v0.2.0": "<peeled_commit>", "v0.2.1": "<peeled_commit>", "v0.2.2": "<peeled_commit>"},
    "archives": ["AMBP/archive/r4...", "AMBP/archive/r5...", "AMBP/archive/r6...", "AMBP/archive/r7..."]
  }
}
```

**R8 硬規則：**

- 只能有一份 `AMBP/r8/truth.json`；`AMBP/current/current-status.json` 必須是它的 derived projection，不可再手改一份互相矛盾的數字。
- 舊 R7 的 `AMBP/archive/r7-*`（或等價 archive）保存原 bytes；R8 current 不再引用 R7 status 作為 current。
- `required` 與 `APPROVED_NA` 要先 triage：只有 Owner 批準且不屬於 R8 core 的條目可 N/A；不得用 N/A 降低核心覆蓋率。

### 4.2 狀態與 claim enum

**Active core（只允許）：** `IMPLEMENTED_VERIFIED_LOCAL`（可搭配 `verification_level` 如 `LOCAL_STRUCTURAL`／`LOCAL_RUNTIME`／`LOCAL_RENDER`，但不得改寫 claim ceiling）。

**Active core 禁止值：** `CANDIDATE`、`PLANNED`、`DEFER`、`DEFERRED`、`TEMPLATE`、`TEMPLATED`、`HISTORICAL`、`HISTORICAL_BASELINE_NOT_R7_EXECUTION`、`HISTORICAL_BASELINE_NOT_R8_EXECUTION`、`NOT_RUN`、`HOLD`、`BLOCKED`、`PARTIAL`、`SELECTED`（作為完成狀態）、`QUALIFIED`（除非 provider schema 真的有 qualification evidence，且仍不得取代 runtime implementation）。

**History（只允許）：** 只在 `AMBP/archive/**` 或欄位名稱以 `historical_`／`previous_` 開頭時可出現 `HISTORICAL_*`、`NOT_RUN`、`HOLD`、`PARTIAL`；current table 的 `current_status`／`execution_status`／`disposition`／`status` 欄位不得含這些 token。

**Optional external（非阻斷）：** 只能放 `optional_external_todos`，每列須有 `blocking: false`、`gate_ref: null`、`owner_note`，不得放進 `remaining_holds`、`blocking_gaps`、required checks。項目可包含：外部獨立評測、J5／宿主簽章、Steam/store 提交、OSS license legal review、未要求的外部服務。**R8 local 功能完成不得因它們未執行而 fail。**

**不可入 optional 的項目：** 33 U-T、SBB/provider schema、license metadata coverage、3 個 capability、lifecycle、checkrun、QA／render／AES 本地證據、manifest、secret scan、remote publication readback、R-A1..R-D2 closure；這些若未完成必須是 blocking failure，不能降格成 optional TODO。

### 4.3 統一 receipt envelope（`contracts/evidence/receipt-envelope.schema.json`，建議新檔）

每個 R8 receipt（U-T、acceptance、lifecycle、QA、render、AES、install、release、readback）必須含：

| 欄位 | 要求 |
|---|---|
| `schema_version`、`kind`、`receipt_id` | 固定 enum；`receipt_id` 不可重複 |
| `subject_commit` | 受測產品候選 commit（A）或 `WORKTREE:<digest>`（僅 pre-commit 草稿，publication 不接受） |
| `run_id` | 該次真實執行 ID；不可重用 |
| `command`、`argv`、`cwd` | 真實執行命令；cwd 必須相對或 canonical；argv 不可是空殼 |
| `exit_code` | int；成功必須 0；非 0 不可標 PASS |
| `started_at`、`finished_at` | ISO-8601 UTC；`finished_at >= started_at`；可與 commit 時間分開 |
| `input_digest`、`subject_digest`、`build_digest` | sha256 64 hex；與 truth／candidate 對應；stale 即 fail |
| `raw_ref`、`raw_sha256` | raw JSON/log 路徑 + SHA；raw 必須存在且可解析 |
| `stdout_ref`／`stdout_sha256`、`stderr_ref`／`stderr_sha256` | 真實 stdout/stderr；空檔也要存在並有 hash |
| `claim_scope` | 必須含 `TEST_ENV_ONLY`；不可含 `FORMAL` |
| `formal_qualification`、`host_authenticity_verified` | 必須是 `false`（R8 本地 claim） |
| `status`、`errors` | status 僅 active 合法值；errors 空才可 PASS |
| `rollback_ref` | 若為 install／mutation／deployment receipt，必填且存在 |

**Two-phase commit binding（避免 commit SHA 自指）：**

- **A**：實作 commit（src／AMBP／contracts／scripts／tests／仍不含新 evidence）；
- **B**：evidence／manifest commit（receipts 綁 `subject_commit=A`、`input_digest`、`subject_digest`；B 僅加 evidence／manifest，不應改產品輸入）；
- **C**：remote readback evidence commit（記錄 `release_commit=B`、tag／asset／remote main；C 不改 release tag）。

Verifier 必須證明 `subject_digest(inputs at A) == subject_digest(inputs at B)`（B 只加 evidence）且 B 的 evidence 有正確 A binding。遠端 tag 指向 B，remote main 可指向 C；readback 記錄此關係，不強求三者同一 SHA。

### 4.4 `DELIVERY-MANIFEST` v2 規格（建議新 schema）

```json
{
  "schema_version": 2,
  "kind": "CNPGP_DELIVERY_MANIFEST",
  "scope": "tracked_files_at_subject_commit",
  "subject_commit": "<A-or-B>",
  "hash_policy": "cnpgp-text-lf-v1",
  "created_at": "<deterministic UTC or SOURCE_DATE_EPOCH>",
  "files": [
    {
      "path": "src/cnpgp/full_landing.py",
      "kind": "text",
      "bytes_raw": 12345,
      "sha256_raw": "<optional diagnostic>",
      "bytes_lf": 12300,
      "sha256_lf": "<mandatory gate hash>"
    }
  ],
  "excluded": [{"pattern": ".git/**", "reason": "vcs"}],
  "manifest_digest": "<sha256 canonical JSON excluding manifest_digest and created_at>"
}
```

**規則：**

- `scope=tracked_files_at_subject_commit`：以 `git ls-files -z` 聯集 tracked working tree 為 exact-set；不從 `rglob` 任意收 untracked；dist 若為 tracked release artifact 則納入，ignored `.toolchain`／`.tmp` 不納入（另由 install receipt 綁定）。
- Text 判定：有效 UTF-8 且不含 NUL；將 CRLF／CR 正規化為 LF 後算 `sha256_lf`；二進位用 raw bytes `sha256_raw`。`hash_policy=cnpgp-text-lf-v1` 必須寫入 manifest 且 verifier 強制。
- `manifest_digest` 不含 `manifest_digest` 本身與 `created_at`，讓 deterministic rebuild 可比；`created_at` 用 `SOURCE_DATE_EPOCH` 或 commit 時間，禁止 `now()`；若保留 `generated_at` 只作 metadata、不進 canonical digest。
- Exact-set verify：`manifest paths == tracked paths`（排除 manifest itself 的定義固定）；missing／extra／duplicate／case-collision／path traversal／symlink 全部 fail；ignored 目錄不可被列入。
- CRLF/LF 測試：clean checkout 的 LF 與模擬 CRLF checkout 的文字檔都必須驗 `sha256_lf` 相同；raw byte 差不得使 manifest gate fail；binary 則仍 raw bytes 相同。
- 與 `DELIVERY-MANIFEST.json` 相容性：可保留舊欄位作 legacy view，或新檔名 `DELIVERY-MANIFEST-v2.json`；不可讓 R8 gate 只讀舊 raw-byte manifest。

### 4.5 Secret scan v2 規格（建議 `scripts/secret_scan.py` 升級或新 `secret_scan_r8.py`）

**介面：**

- `--root <path>`、`--mode tracked|tree|history|all`、`--deny-file <path>`（可重複）、`--out <report>`、`--policy-version <v>`。
- Exit codes：`0` clean；`1` findings；`2` policy/config/deny-file/unreadable error。**`2` 絕不可被 wrapper 當成 pass。**

**掃描範圍：**

- `tracked`：全部 `git ls-files -z`，不靠 suffix allowlist；dotfiles／`.env*`／extensionless／`.jsonl`／lock／大型文字檔都要掃。
- `tree`：非 ignored 工作樹檔；ignored 內若為 release artifact（dist／plugin-dist）也要掃 archive 內容。
- `history`：掃 main 與 release tags 可達 commit 的 blob（至少 HEAD、v0.1.0..v0.2.2、v0.3.0 候選），避免只在當前樹乾淨。
- Archive 掃描：ZIP／wheel／whl／tar 內文字與檔案名掃；壓縮炸彈上限與 skip policy 明列；不可因 archive 大就 silent skip。
- Binary／不可解碼：用 NUL 偵測並以 UTF-16／raw bytes regex fallback；讀取失敗或超過 policy 上限必須列 `unreadable` 並使 gate fail（除非 explicit review allowlist 且有 digest／reason）。
- `skipped` 必須有 path+reason；**任何非 allowlisted skip 都不得 `ok=true`**；report 必須列 `policy_version`、`mode`、`scanned_files`、`scanned_bytes`、`archives_scanned`、`commits_scanned`、`unreadable`、`deny_file_results`、`findings`（只列 path/pattern/line，不列 secret value）、`raw_sha256`。
- Patterns 至少：原有 4 類 + `gh[pousr]_`／fine-grained PAT、AWS secret key、GCP service-account private key、generic private-key header、Slack/Teams webhook token、`.env`/credential filename、dedicated repo credential filename；避免只靠高熵（可另加 entropy heuristic 作 warning）。
- 禁止在 stdout／log／report 輸出秘密原文；`--deny-file` 若不存在、不可讀、或內容有 secret pattern → exit 2，不可靜默跳過（APGGE RCA 教訓）。

---

## 5. 新 verifier checks（`scripts/verify_r8.py`）

下列為 R8 新增／必須存在的機器檢查。實作可拆 module，但 canonical gate 必須一次輸出完整 JSON，且 `ok = (errors == []) and all(required_checks)`。

### A. Canonical truth、版本與不可變歷史（R8V-01..10）

- **R8V-01** `AMBP/r8/truth.json` 存在、schema valid、revision/status/product_version 與 `AMBP/sources.json`／bundle／current-status 一致；所有 expected sets 來自 truth 而非散落常數。
- **R8V-02** `current-status.json` 的 counts 與 truth 精確相等；`remaining_holds=[]` 且所有 blocking findings 已關閉；`verified_at` 不早於受測 revision 日期且與 receipt 時間一致。
- **R8V-03** `AMBP/sources.json` 可被 pinned compiler 重編，`sources_digest`／`bundle_digest` 與 truth／bundle.json 一致；不靠手改 bundle。
- **R8V-04** bundle 檔案 inventory exact、roles（pack01..04／dag／discovery）存在、member hash 正確、`scope_state=OPEN`、無 extra bundle file。
- **R8V-05** `AMBP/archive` 的 r4/r5/r6/r7（或 truth 列出的歷史 archive）hash 固定；archive 不可被當 current 引用。
- **R8V-06** immutable tags `v0.1.0`、`v0.2.0`、`v0.2.1`、`v0.2.2` 的 annotated tag object 與 peeled commit 等於 truth baseline；不接受輕量 tag 取代 annotated tag（若既有格式不同，baseline 需保存原格式與 object id）。
- **R8V-07** 歷史 `dist/*0.1.0*`、`*0.2.0*`、`*0.2.1*`、`*0.2.2*` 的 bytes/hash 等於 pinned tag tree／baseline；R8 新 dist 只新增，不覆寫。
- **R8V-08** 單一 canonical current pointer：只有一組 `AMBP/current`／`AMBP/r8`／bundle；不得有第二份互相矛盾的 `current-status`／`truth`／release status。
- **R8V-09** 禁止第二 scheduler／daemon／task store／state DB；掃路徑／檔名／程式入口，只能有既有 AES control surface／list-driven runner；沒有新常駐程序或第二 DB。
- **R8V-10** current docs（`AMBP/README.md`、`AMBP/MASTER-BLUEPRINT.md`、`AMBP/current/current-status.json`、`verification/AMBP-R8-ACCEPTANCE.md`、release notes）引用 R8 revision／digest／status；不把 R4/R6/R7 狀態當 current（R-D2）。

### B. Requirements／cases／tasks／trace closure（R8V-11..22）

- **R8V-11** requirements exact-set 等於 truth（無缺、無 extra、無 duplicate、順序 canonical）；每列 active status 合法。
- **R8V-12** acceptance cases exact-set 等於 truth；禁止 `NOT_RUN`／`HOLD`／`BLOCKED`／`PARTIAL`／`HISTORICAL_*` 出現在 current `status`／`execution_status`／`disposition`。
- **R8V-13** DAG tasks exact-set；unknown dependency、self-loop、cycle、orphan unreachable、dangling edge、duplicate task id、非法 stage 全部 fail。
- **R8V-14** every requirement → ≥1 case、≥1 task、≥1 oracle；每個 case → 所屬 requirement/task；每個 task → requirement/case；反向 closure 無 orphan（many-to-many 但雙向可解）。
- **R8V-15** traceability exact closure：mapping 表不能有未在 truth 的 ID；`requirement` 的 case/task/atom set 必須等於由 case/task/atom tables 反向推導的集合。
- **R8V-16** oracle exact-match（normalized）canonical sources expected；每個 case 的 oracle／input 不可空泛模板；若共用 harness，raw 內必須有 case-specific selector／result。
- **R8V-17** 33 U-T（及 R8 新增 U-T）全部逐 case 有 case-specific raw envelope；單一 `evidence_ref` 被多列共用且 raw 內無 per-case record 即 fail。
- **R8V-18** 每個 case 的 raw：command/argv/cwd/exit=0、stdout/stderr ref 存在、raw_sha256 相符、subject/build/input digest 與 candidate 相符、receipt 中 case_id 與 raw 相符。
- **R8V-19** N/A 只允許 preregistered owner-scoped reason + authority ref（例如 Q11）；core domain N/A、無 owner authority、或 N/A 同時 verdict PASS 全 fail。
- **R8V-20** 歷史 baseline cases 只可在 archive；current case table 不可引用 `AMBP/upgrade` 或 `AMBP/archive` 的舊 row 來滿足 R8 closure。
- **R8V-21** R-A1..R-D2 與本輪 R8 findings 的 closure ledger exact-set：每個 finding ID 都有 status／root-cause／fix／raw evidence／verifier check／mutation id；任何 `OPEN_BLOCKING` 存在即 fail。
- **R8V-22** residual unknown／pending／candidate 分佈為 0（core scope）；required／N/A triage 有 owner-approved ledger，N/A 不得涵蓋 core requirement。

### C. Evidence／receipts／raw binding（R8V-23..32）

- **R8V-23** 所有 R8 receipt 符合 envelope schema：必填欄位、status/claim ceiling、exit/command、rollback_ref（適用時）；未知欄位 policy 明列。
- **R8V-24** raw 檔案存在且 hash 相符；raw JSON/LOG 內 argv/exit/stdout/stderr 與 receipt 相同；hash 不符／空 raw／只有摘要檔即 fail。
- **R8V-25** receipt 的 `subject_commit`／`input_digest`／`subject_digest`／`build_digest` 對應 A/B 兩階段 canonical candidate；stale／別 commit／別 build 即 fail。
- **R8V-26** lifecycle exact set（100 或 truth 數量）全部 active；item-specific detail 不可只是少數模板反覆；ref set 多樣性／item selector／raw 存在；不得有 45 列共用同一 detail。
- **R8V-27** verifier 重算每個 receipt 的 `evidence_sha256` map 與 `evidence_refs` 存在性；目前 stale 的 21 個會被擋下；任何內部 hash map 欄位缺失即 fail。
- **R8V-28** QA semantic chain：60 criteria／15 HG exact；thresholds ≥ 85/75/80 不得 downgrade；每個 criterion/gate 有真命令 raw、exit=0、subject/build/input digest；兩個 independent fresh review arms 分數／gate verdict 綁 digest；self-review、same reviewer、stale review、未通過 floor 全 fail。
- **R8V-29** QA canonical refs 固定（不得由 receipt 指向任意 alt chain）；receipt 自己的 file sha／execution_records_sha256／preregistered_case_set_digest 全必填且由 R8 gate 比對；rubric thresholds 檔案 hash 綁定。
- **R8V-30** render／art／store：每個 profile 的 PNG 檔案數、hash、resolution、report 的 project/subject digest、background-only flags、window audit raw、audio driver/audio sync raw 均驗；summary-only 或 stale project digest 即 fail；store 每張圖 hash 不重複且 video hash 存在。
- **R8V-31** AES per-WP：ticket/grant/mission/scope/nonce/expiry；allow=`ALLOW` 與 correctly-scoped request；deny=`DENY` 與 wrong-scope request；finished/result digest 對齊；raw stdout/stderr/exit、DB row count 與 receipts 一致；缺任一即 fail。
- **R8V-32** delivery／EXE／package evidence：artifact bytes/hash/size 與 manifest/release 一致；ignored `.toolchain` 路徑不可作為唯一 evidence；standalone smoke raw stdout/stderr/exit 存在；不把 deferred/optional 外部 verdict 寫成 required PASS。

### D. 狀態／claims／optional boundary／治理（R8V-33..42）

- **R8V-33** active status whitelist 全掃：`CANDIDATE`、`PLANNED`、`DEFER`、`TEMPLATE`、`HISTORICAL`、`NOT_RUN`、`HOLD`、`PARTIAL` 不可出現於 active tables 的 status/disposition/oracle 欄位；只可在 explicit `historical_*` 或 archive。
- **R8V-34** optional external schema：僅 external 類型、`blocking=false`、`gate_ref=null`、不得進 `remaining_holds`／`blocking_gaps`；任何 optional item 被列入 HOLD／gate dependency 即 fail。
- **R8V-35** core 不可 optional／DEFER：33 U-T、SBB/provider、3 capability、lifecycle、QA、manifest、secret scan 等 core 不可出現在 optional 清單或降級成非阻斷 TODO。
- **R8V-36** claim ceiling：所有 R8 輸出（receipt／report／truth／release notes）`claim_scope` 含 `TEST_ENV_ONLY`、`formal_qualification=false`、`host_authenticity_verified=false`；不得出現 formal/J5/host signed/Steam submitted/OSS legal pass 的肯定 claim。
- **R8V-37** single Owner／Main：canonical writer 必須 `Main`；只有 disjoint lane workstreams 可為非 Main 寫入；不允許第二 writable canonical tree／scheduler／task store；所有 current canonical 寫入 owner 欄位一致。
- **R8V-38** toolchain provenance：AES／CKRS／Blueprint Compiler／FDE 與本 repo lock/profile 的 pin、tree digest、doctor/compile readback 存在且互相一致；版本／pin 不符即 fail，不以 skill contract 當 executable qualified。
- **R8V-39** 工具／技術／選型／工作流／開源具名 coverage exact-set：truth 中所有 tools/providers/workflows/tech/open-source IDs 都有版本、digest、license、provider 角色、status、evidence、rollback；不允許 generic「external provider」合併列或未具名 column；缺漏即 fail。
- **R8V-40** license/rights metadata coverage 100%：每個 referenced provider 有非空 license、origin、pin；`LicenseRef-*` 必須有 owner 文字；OSV／REUSE／SBOM／legal 分開欄位，不可用 local structural pass 冒稱 OSV/legal 通過；external legal review 只能 optional。
- **R8V-41** provider-registry 與 toolchain.lock 全部 rows 經 `provider.schema.json`（或明確 versioned adapter）驗證；required 欄位／additionalProperties／state ↔ qualification_status ↔ active_allowed 條件全檢查。
- **R8V-42** capability registry：exact 23 IDs；所有 10 RFCC gates 都必須 true（含 license 100%、0 DEFER、0 duplicate identity、provider traceability full、invocation evidence raw、integration regression 真執行）；`ok` 不得在 gate false 時為 true；3 個 terrain/physics/navigation 必須是真正 implemented provider+consumer+evidence，位移成 BUILD_DELTA/REUSE/ADAPT 而非 DEFER。

### E. Governance／checkrun／docs／automation（R8V-43..47）

- **R8V-43** checkrun_contract current rows 無 `NOT_RUN`／`HOLD`／`BLOCKED`／`NOT_RUN_TARGET`；舊 rows 只可在 archive 且有 historical marker；每個 required check 對應 R8 PASS evidence。
- **R8V-44** 文件／時間戳／skills 現況：current docs、release notes、skills 只引用 R8 paths／digests／status；`verified_at`／`created_at`／`finished_at` 先後順序合理；R4/R6/R7 stage 文字只可在 history section 或 archive；legacy skill refs 全數更新或有 historical 標記。
- **R8V-45** 治理預算：verifier／truth／manifest 不重複膨脹；新 gate 的檔案數、行數、執行時間、輸出大小有上限；同一 check 不可在 3+ 個地方產生互相矛盾結果；禁止為每個 lane 再加 scheduler／DB／獨立 state。
- **R8V-46** unattended 自動化契約：iterations/strategy caps、no-progress detector、UNKNOWN effect 先 reconcile、rollback、owner escalation request、background-only policy 存在且 machine-check 通過；不得 auto-publish／foreground／physical input。
- **R8V-47** mutation suite meta：所有 mutation ID 唯一、對應 expected token／check；在 temp clone 執行；clean baseline 必須 green；mutation 必須 exit nonzero 且 token 命中；timeout/crash/既有錯誤 token 不得算 caught。

### F. Manifest／secret／release／remote／clean-room（R8V-48..58）

- **R8V-48** manifest v2 schema：tracked exact-set、hash_policy=LF-v1、subject_commit、deterministic digest、無 missing/extra/duplicate/ignored/path traversal；R8 gate 本身讀此 manifest，不能只靠 release verifier 偶爾讀。
- **R8V-49** LF/CRLF invariant：LF clean checkout 與 simulated CRLF text checkout 同一 logical content 得同一 `sha256_lf`；manifest 驗證兩者皆 pass；binary 仍用 raw hash；classification 不一致即 fail。
- **R8V-50** manifest rebuild determinism：同一 commit／`SOURCE_DATE_EPOCH` 下重建兩次 digest 相同；`created_at` 不進 self-digest；rebuild diff 必須為空。
- **R8V-51** secret scan v2 結果：mode=all 或 tracked+history；findings=0、unexplained skips=0、deny-file 有效時 scanned 且無 secret、invalid deny-file 會 exit 2；report 不含 secret value，且 report raw hash 保存。
- **R8V-52** release artifacts：version/status 讀 truth；wheel/plugin/full ZIP exact 3 件、size/sha 對 `ARTIFACTS.json`＋`SHA256SUMS.txt` exact lines；ZIP 禁 `.git/.toolchain/.tmp/__pycache__`、traversal、duplicate、symlink、encryption、缺 required entries；plugin tree manifest self-check；wheel metadata version 正確。
- **R8V-53** toolchain bindings：`toolchain.lock` engine version/digest 與 LF-normalized source tree 一致；active profile lock_digest、lock-profile-update lock_sha/profile_sha/version_rebind 一致；R8 `src/cnpgp/` 變更後必須重綁。
- **R8V-54** release verifier check map segment-level：每個 `checks.*` 必須是該 section errors 的函式，不可硬編碼 true；任何 error 時整體 `ok=false`，且 fail section 可定位。
- **R8V-55** remote readback：對實際遠端記錄 repo、remote main SHA、release commit、tag object type、tag peeled commit、Release id/url/name、assets（name/size/sha256/url），以及歷史 tags v0.1.0..v0.2.2 不變；缺少 sha256／stale main／錯 commit → fail；不以 `protected=false` 或未讀 property 冒稱 protected/immutable。
- **R8V-56** publication gate：以下全部為 true 才 `ALLOW`：clean-room verify、bundle compile parity、all verifiers、unit/Node/GUT/E2E、mutation 42/42 caught、secret clean、manifest exact-set、historical tags/dist immutable、release artifacts match、remote readback match；`blocking_holds=[]`；`optional_external` 不列入 gate；任何 false → `DENY` 且輸出未過清單。
- **R8V-57** clean-room 可重現：fresh clone 的 exact commit 無 dirty／untracked；不依賴原始 workspace 的 ignored 檔案；pinned toolchain readback；compile/tests/verifiers/build 從 clean tree 可重跑；artifact hash 與 committed dist 一致或內容正規化 hash 一致。
- **R8V-58** historical immutable／release immutability claim：v0.1.0..v0.2.2 tags、GitHub Releases、assets 的實際 readback 與本地 baseline 一致；不移動／不覆寫／不刪除；若 provider release API 未回 immutable flag，只記錄事實，不宣稱 immutable=true。

---

## 6. 破壞性／負向 mutation suite（新 `scripts/mutation_r8.py` + `tests/test_r8_mutations.py`）

### 6.1 Harness 規則

- **只操作暫存 clone**：在 workspace `/.tmp/r8-mut-<uuid>/repo` 做 local clone 或 copy；mutation 不寫原 workspace，不改 `.git` 原 repo；finally 清理。
- 每個 mutation 一個 fresh copy；先跑 clean baseline 必須 `ok=true`；再套單一 mutation；expect exit code != 0（通常 1）且 stderr/JSON 含 expected token；若 baseline 先 fail、mutation 誤 pass、timeout、或錯誤 token 不同 → test fail。
- 不捕捉／列印任何憑證；mutation 中放入的 fake secret 只能是明顯測試 token（如 `ghp_TEST_...` 或 `AKIA` 假值），且驗證 report 不回傳值。
- Mutation runner 需 `--list` 輸出 IDs、`--only <id>` 可重跑，`--json-out` 寫 evidence（僅 final run 由 Main 執行；本 lane 不執行）。
- 執行順序可並行，但每個使用互斥 temp root；previous APGGE RCA race（mutation suites 共用 workspace-local temp）必須由 per-run temp cleanup 杜絕。

### 6.2 42 個 R8 negative mutations（最低要求）

| ID | 破壞／攻擊 | 對應 check | 預期 fail token／原因 |
|---|---|---|---|
| R8-M01 | 刪除 U-T01 的 case-specific raw，只保留共用 `execution-records.json` | R8V-17/18/24 | `R8_UPGRADE_RAW_MISSING` |
| R8-M02 | raw JSON `exit=1`，但 receipt 仍標 `IMPLEMENTED_VERIFIED_LOCAL` | R8V-18/24 | `R8_RAW_EXIT_MISMATCH` |
| R8-M03 | 把 10 個 requirements 的 case/task ids 改成同一個模板值，維持總數 | R8V-14/15/16 | `R8_TRACE_TEMPLATE_COLLAPSE` |
| R8-M04 | 刪除一個 requirement 的 task/platform mapping | R8V-14 | `R8_TRACE_ORPHAN_REQ` |
| R8-M05 | 把 `HISTORICAL_BASELINE` acceptance row 改成 `IMPLEMENTED_VERIFIED_LOCAL`，evidence 只指舊 TSV | R8V-12/20 | `R8_CASE_HISTORICAL_AS_ACTIVE` |
| R8-M06 | 修改 case oracle 文字，使之與 sources expected 不同 | R8V-16 | `R8_ORACLE_MISMATCH` |
| R8-M07 | 在 DAG 新增 `A→B→A` cycle 或未知 dependency | R8V-13 | `R8_DAG_CYCLE`／`R8_DAG_UNKNOWN_DEP` |
| R8-M08 | 新增一條不在 truth exact-set 的 orphan case/task | R8V-11/14 | `R8_TRACE_EXTRA_UNBOUND` |
| R8-M09 | 將一份 SBB decision 改回 camelCase／刪 `state`，保持 selector fields 存在 | R8V-39/41 | `R8_SBB_SCHEMA_INVALID` |
| R8-M10 | SBB decision 設 `provider_state=Qualified`，registry provider `NOT_QUALIFIED` | R8V-41/39 | `R8_SBB_PROVIDER_STATE_CONFLICT` |
| R8-M11 | 刪除 provider-registry 一列的 `capability_ids`／改錯 type | R8V-41 | `R8_PROVIDER_SCHEMA_INVALID` |
| R8-M12 | toolchain.lock 某 provider license 改空，或 crosswalk 映射成重複 provider | R8V-40/41/39 | `R8_PROVIDER_LICENSE_MISSING`／`R8_IDENTITY_DUPLICATE` |
| R8-M13 | capability registry 保留 3 個 DEFER，或 license coverage 降到 63.64% | R8V-42 | `R8_DEFER_REMAINS`／`R8_LICENSE_COVERAGE_GAP` |
| R8-M14 | capability registry 刪一個 cap（22）或加未知 cap（24）／BUILD_DELTA 無 justification | R8V-42 | `R8_CAPABILITY_EXACT_SET`／`R8_BUILD_JUSTIFICATION_MISSING` |
| R8-M15 | 將 lifecycle 001 的 detail 及 refs 複製成 002（template） | R8V-26 | `R8_LIFECYCLE_TEMPLATE` |
| R8-M16 | 修改 lifecycle 引用的 `AMBP/sources.json` 但不更新 receipt hash map | R8V-27 | `R8_LIFECYCLE_HASH_STALE` |
| R8-M17 | 刪除 lifecycle receipt 的 raw_ref／command／exit 欄位 | R8V-23/26 | `R8_RECEIPT_ENVELOPE_MISSING` |
| R8-M18 | 在 current `checkrun_contract.tsv` 加回一列 `cnpgp-tg-install-01` `NOT_RUN` | R8V-43 | `R8_CHECKRUN_STALE_BLOCK` |
| R8-M19 | 在 R8 README／release notes／skill 重新引入 R7 status／R7 digest／舊 `ambp-verification.json` 字串 | R8V-10/44 | `R8_DOC_STALE_TRUTH` |
| R8-M20 | 將某 active case 狀態設為 `CANDIDATE`／`PLANNED`／`DEFER`／`TEMPLATE`／`HISTORICAL` | R8V-33 | `R8_STATUS_FORBIDDEN` |
| R8-M21 | 把 core item（如 terrain.generate 或 U-T raw）搬進 `optional_external_todos` | R8V-35 | `R8_CORE_OPTIONALIZED` |
| R8-M22 | 把 external J5／host attestation／Steam／OSS 放進 `remaining_holds` 或 blocking gate | R8V-34/56 | `R8_OPTIONAL_BLOCKING` |
| R8-M23 | 改 raw 檔一個 byte，receipt 的 raw_sha256 不更新 | R8V-24 | `R8_RAW_HASH_MISMATCH` |
| R8-M24 | raw 記錄 argv/exit 與 receipt/execution records 不同 | R8V-18/24 | `R8_RAW_RECORD_MISMATCH` |
| R8-M25 | 刪除 receipt 的 `subject_commit`／`run_id`／`input_digest` | R8V-23/25 | `R8_ENVELOPE_BINDING_MISSING` |
| R8-M26 | 把 receipt `input_digest` 指向上一版 R7 sources，但 status 仍 current | R8V-25 | `R8_RECEIPT_STALE_DIGEST` |
| R8-M27 | 設任一 R8 report `formal_qualification=true` 或 `host_authenticity_verified=true` | R8V-36 | `R8_CLAIM_OVERCEILING` |
| R8-M28 | 修改一個 tracked text 檔的內容（同 byte 長度）而不更新 manifest | R8V-48 | `R8_MANIFEST_HASH_MISMATCH` |
| R8-M29 | 把 manifest 的 `sha256_lf` 改成 raw CRLF bytes hash（或不含 LF 欄位） | R8V-48/49 | `R8_MANIFEST_LF_HASH_MISMATCH` |
| R8-M30 | 新增一個 tracked/untracked 未列檔，或從 manifest 刪一列但檔案仍在 | R8V-48 | `R8_MANIFEST_EXACT_SET` |
| R8-M31 | 在 manifest 加 `../escape` 或大小寫碰撞／重複 path | R8V-48 | `R8_MANIFEST_PATH_INVALID` |
| R8-M32 | 在 `.env`／extensionless 大檔／ZIP／git history 放入 fake secret；另測 `--deny-file` 指向不存在檔 | R8V-51 | `R8_SECRET_FOUND`／`R8_DENY_FILE_UNAVAILABLE`（exit 2） |
| R8-M33 | 移動 `v0.2.1` tag，或改寫歷史 `dist/cnpgp-0.2.1-full.zip` bytes | R8V-06/07/58 | `R8_IMMUTABLE_TAG_MOVED`／`R8_HISTORY_DIST_MUTATED` |
| R8-M34 | remote readback 記舊 main SHA，或 asset name 對但 sha256 不同、缺 asset | R8V-55 | `R8_REMOTE_READBACK_STALE`／`R8_ASSET_SHA_MISMATCH` |
| R8-M35 | 改 dist plugin ZIP 一個 member、插入 `.git/`／`../` member、或刪 required entry | R8V-52 | `R8_RELEASE_ARTIFACT_MISMATCH`／`R8_ZIP_HYGIENE` |
| R8-M36 | 用舊 `build_ambp_r7` 產生 sources/bundle 倒退版本或 digest 不一致 | R8V-03/04 | `R8_COMPILE_PARITY_FAILED` |
| R8-M37 | QA thresholds 降到 75/65/70，或 reviewer 設 `independent_from_maker=false`，或 receipt subject 改 stale | R8V-28/29 | `R8_QA_SEMANTIC_CHAIN` |
| R8-M38 | AES receipt 刪 raw，或 allow 對 wrong scope、deny 對 correctly-scoped，或 DB row 數不符 | R8V-31 | `R8_AES_RECEIPT_UNBOUND` |
| R8-M39 | render report `ok=true` 但刪一張 PNG／改 report project digest／無 window audit raw | R8V-30 | `R8_RENDER_RAW_MISSING` |
| R8-M40 | 新增第二份 canonical status／scheduler daemon／task DB，或讓 lane 寫 canonical path | R8V-08/09/37 | `R8_SECOND_CANONICAL_STATE` |
| R8-M41 | 把舊 `verify_toolchain_install_adjudication` 的 `NOT_RUN` 舊判定當 R8 gate PASS，或重新清除 R-A1..D2 closure row | R8V-21/43 | `R8_LEGACY_GATE_AS_CURRENT`／`R8_FINDING_CLOSURE_MISSING` |
| R8-M42 | 移除 unattended 的 rollback／unknown-effect reconcile／no-progress cap／owner escalation，或觸發 auto-publish | R8V-46 | `R8_UNATTENDED_INVARIANT`／`R8_AUTO_PUBLISH_FORBIDDEN` |

**Positive controls（同一 harness 必跑）：**

- P-01 clean baseline：所有 gates PASS、`ok=true`、0 errors。
- P-02 LF→CRLF text checkout（內容不變）：manifest 仍 PASS，且 raw-byte diagnostic 可不同但不影響 gate。
- P-03 manifest 重建兩次（同 `SOURCE_DATE_EPOCH`）：`manifest_digest` 相同。
- P-04 optional external TODO 存在但 `remaining_holds=[]`：publication gate PASS，不被 optional 阻塞。
- P-05 `--deny-file` 存在且無 secret：scanner PASS 且 report 顯示已掃描；不存在時 exit 2（非 pass）。

---

## 7. 需補的 tests 與檔案清單

現有 tests 不可 naive 改成期待綠；應保留舊 R7 正向測試為歷史 fixture，新增 R8 tests：

1. `tests/test_r8_truth_and_closure.py` — R8V-01..22：exact sets、DAG cycle、trace closure、R-A1/A2/A3 closure、historical-as-active 拒絕。
2. `tests/test_r8_receipt_envelope.py` — R8V-23..27、R8V-29：schema 必填、raw hash/argv/exit、A/B two-phase commit binding、stale input digest、lifecycle hash recompute。
3. `tests/test_r8_capability_provider.py` — R8V-39..42：provider/lock JSON Schema 真驗（含 267/17 rows 或 fixture）、10/10 RFCC、0 DEFER、license 100%、duplicate identity。
4. `tests/test_r8_manifest.py` — R8V-48..50：tracked exact-set、LF/CRLF invariance、deterministic rebuild、path traversal/case collision、historical dist immutability baseline。
5. `tests/test_r8_secret_scan.py` — R8V-51：`.env`、extensionless、>2MB、ZIP/wheel、git history、deny-file 缺失 exit 2、unreadable 不 pass、report 不含 secret 原文。
6. `tests/test_r8_release_remote.py` — R8V-52..58：version/status truth binding、artifact/SHA256SUMS exact、ZIP traversal/duplicate/required entries、checks per-section false、remote readback stale/asset digest/tag move、clean-room exact commit。
7. `tests/test_r8_claims_optional_governance.py` — R8V-33..38、R8V-43..47：forbidden status tokens、core optional 化、optional blocking、formal overclaim、single writer、legacy gate as current、checkrun stale rows、doc/skills stale truth、governance budget、unattended caps。
8. `tests/test_r8_mutations.py` — 跑 `scripts/mutation_r8.py` 的 42 個 negative + 5 個 positive controls；assert expected token、exit code、temp cleanup；禁止污染 workspace。
9. `tests/test_r8_domain_guard.py` — 把 `cnpgp_domain_guard.validate_receipt` 的 canonical refs／必填 digest／exact count 檢查升為 R8 規則；保留 `test_full_landing_runtime.py` 單元 negative 作 library-level regression。
10. 更新既有測試的邊界：`tests/test_capability_registry.py` 目前把 `license_coverage=False` 與 3 DEFER 寫成正例期待；R8 必須改成新 fixture（10/10 gates、0 DEFER、100% license），舊期待移到 `tests/legacy/test_r7_capability_gap.py`／archive，不可是 `xfail` 而蒙混過關。
11. 更新既有的 `tests/test_full_landing_verifiers.py` R7 status 期望到 R8（或改名 test_r8_verifier）；`tests/test_toolchain_install_adjudication.py` 保留為 R4 historical regression，不列入 R8 publication gate。
12. 所有新 pytest 必須使用 `tmp_path` 或 `.tmp/r8-*`；不寫原 repo tracked 檔；不依賴 GPU／前景視窗／實體輸入；所有 subprocess 使用 `-B`／`PYTHONDONTWRITEBYTECODE=1`。

---

## 8. Clean-room rebuild 步驟

以下步驟給 Main 在 final 驗證使用；每個 step 的 stdout/stderr/exit/hash 寫 `evidence/loop/r8/clean-room/`，並由 receipt envelope 綁 `subject_commit=A`／`subject_digest`。

1. **Freeze inputs。** 確認 A 已 commit（或先建立候選 A）；確認 truth、exact sets、immutable baseline、R8 closure ledger、R-A1..D2 closure 已寫入；工作樹乾淨（除了 ignored）。
2. **獨立 clone。** 在 `CNPGP_Workspace\.tmp\r8-clean\<run>\repo` 執行 `git clone --no-hardlinks <workspace> repo`，checkout A；確認 `git rev-parse HEAD == A`、`git status --porcelain` 空、無 untracked；不可從原 workspace 複製未 commit 檔。Windows 上第一段先用 `core.autocrlf=false`。
3. **不可變先驗。** 在 clean clone 執行：`git rev-parse 'v0.1.0^{commit}'`..`v0.2.2` 與 truth baseline 相同；`git ls-tree -r <old-tag> -- dist/...` blob hashes 與目前 dist 相同；`git fsck` 無 dangling ref 影響 tag。
4. **工具鏈 readback。** 依 `profiles/`／`stack/toolchain.lock.json`／install receipts 重建或掛載 isolated `.toolchain`（ignored）；執行實際 `doctor`、compiler version、Godot/Blender/gltf/GUT/FFmpeg/OSV/REUSE/SPDX/CycloneDX/SLSA smoke；每個工具寫 receipt＋raw（不得只抄 summary）。外部未要求服務不啟動。
5. **Compile parity。** 從 `AMBP/sources.json` 用 pinned Blueprint Compiler 在暫存目錄重建 bundle；逐檔 hash 與 `AMBP/bundle/bundle.json` 相同、bundle digest 相同；不得寫回 clean repo（若要重寫需 diff 為空）。
6. **單元／行為回歸。** 在 clean clone：`PYTHONDONTWRITEBYTECODE=1`、`PYTHONPATH=src`、fixed `SOURCE_DATE_EPOCH`；跑 pytest 全部（含 R8 tests）、Node R1/R2 tests、GUT、gameplay 40/40、background E2E（若 core gate 要求）、QA 60/15 raw runner、render/audio/dual-art capture、AES per-WP 控制鏈。每項寫 raw receipt；若 clean clone 無 GPU/音訊，記錄實際限制，不以 summary 假 PASS。
7. **R8 verifier + mutation。** 跑 `python -B scripts/verify_r8.py --root . --profile release --out evidence/...`；跑 `scripts/mutation_r8.py --root . --all`（mutation runner 的操作仍只在自己的 temp clones，不污染 clean root）；檢查 42/42 caught、positive controls 全 PASS、legacy gate 不被引用。
8. **Secret scan。** 跑 `secret_scan_r8 --mode all --root . --deny-file <known-nonexistent-for-negative-test>`（負向控制須 exit 2）；正式 run 使用有效 policy，結果 0 findings、0 unexplained skip、report 不含值；掃 tracked、dist archives、history commits/tags。
9. **Build artifacts。** 在 clean clone 跑 `python -B scripts/build_dist.py`（或 truth 的 build entry）於獨立 output；比對 wheel/plugin zip/full zip 與 committed B 的 bytes/sha（若 zip timestamp 導致非決定性，需固定 `SOURCE_DATE_EPOCH` 或改比對 normalized content hash，但不能 silent accept）。保留舊版本 dist bytes 不變。
10. **Manifest cross-check。** 對 clean tree 產生 v2 manifest（固定 created_at/SOURCE_DATE_EPOCH），與 committed manifest 比對 digest & exact-set；再建立一個模擬 CRLF text checkout（只改文字檔 EOL，不改內容），確認 LF hash policy 仍 PASS、binary raw hash 不變。確認 manifest 無 missing/extra/duplicate/ignored/path invalid。
11. **Release verifier。** 跑 generalized `verify_release --version <truth.version>`；要求每個 section check 都真反映該 section errors；artifact、plugin tree、zip hygiene、toolchain bindings、manifest 全 PASS；output raw／receipt 綁 A。
12. **Publication & remote readback。** 只有以上全綠且 `blocking_holds=[]` 才建立 release tag on B、push main/tag、建 GitHub Release＋上傳 assets（從 B build）；remote readback 記錄 main SHA、tag object／peeled commit、Release id/url、每個 asset name/size/sha256、歷史 tags。將 readback 證據 commit C 推上去，再讀一次 main=C；release tag 仍 B。不得把可選外部服務／J5／宿主簽章列為 blocked。

**Clean-room 失敗處置：** 任何 step fail ＝ `PUBLICATION_GATE=DENY`；不得降 threshold、不得用舊 R7 evidence、不得把 failing required 改 optional、不得刪 mutation 或縮 exact-set。修補後重新從 A 建立新的 candidate commit／run；舊失敗 receipt 保留為 red evidence。

---

## 9. Publication gate（硬性）

`evidence/release-v0.3.0/publication-gate.json`（版本由 truth）建議 schema：

```json
{
  "schema_version": 1,
  "kind": "CNPGP_R8_PUBLICATION_GATE",
  "decision": "ALLOW | DENY",
  "candidate_commit": "<A>",
  "release_commit": "<B>",
  "readback_evidence_commit": "<C>",
  "release_tag": "v0.3.0",
  "truth_digest": "<sha256>",
  "manifest_digest": "<sha256>",
  "required_gates": {
    "clean_room": true,
    "compile_parity": true,
    "unit_node_gut_e2e": true,
    "qa_60_15": true,
    "render_art_store": true,
    "aes_per_wp": true,
    "lifecycle_100": true,
    "capability_23_10of10": true,
    "provider_schema": true,
    "license_coverage_100": true,
    "manifest_exact_lf": true,
    "secret_scan_fail_closed": true,
    "mutation_42of42": true,
    "historical_immutable": true,
    "release_artifacts": true,
    "remote_readback": true
  },
  "blocking_holds": [],
  "optional_external_todos": [
    {"id": "external-independent-evaluation", "blocking": false},
    {"id": "j5-host-attestation", "blocking": false},
    {"id": "steam-store-submission", "blocking": false},
    {"id": "oss-license-legal-review", "blocking": false}
  ],
  "claims": {"claim_scope": "TEST_ENV_ONLY", "formal_qualification": false, "host_authenticity_verified": false},
  "errors": []
}
```

**ALLOW 必要條件（全部）：**

- 所有 `required_gates=true`、`errors=[]`、`blocking_holds=[]`。
- `optional_external_todos` 全部 `blocking=false`，且沒有任何 core item（R8V-34/35）。
- Clean-room（步驟 8）與 remote readback（步驟 12）有 raw hash 與 run receipt；remote main／tag／assets exact。
- `v0.1.0`..`v0.2.2` tags／release assets／歷史 dist bytes 未變；`v0.2.1`/`v0.2.2` 未被覆寫。
- R-A1..R-D2 全部 `CLOSED_VERIFIED_LOCAL`（不是 `HOLD`／`DEFER`／`PARTIAL`／`HISTORICAL`）。
- 不宣稱 protected CI／ruleset／formal qualification／host attestation／J5／Steam／OSS，除非外部可驗證 readback 存在；不存在就不寫。

**DENY 行為：** 印出未過 gate 清單與錯誤 token、保留失敗 raw、不建立 tag／不 push／不上傳；若 push 後才發現 readback 不一致，立即停止後續 propagation 並開 RCA，不覆寫舊 tag。

---

## 10. 最小可落地實作路徑（給 Main）

本 lane 不要求修改現有檔；以下是最小、可漸進且不膨脹治理的路徑：

### Phase P0 — Truth 與 closure（資料層，先做）

1. 新增 `AMBP/r8/truth.json`、`AMBP/r8/immutable-baseline.json`、`AMBP/r8/closure.tsv`、`AMBP/r8/claims.tsv`。
2. 以真 compiler 產生 R8 sources/bundle；把 R-A1..R-D2 / R8 findings 每列填 closure evidence ref、check id、mutation id、status（只允許 `CLOSED_VERIFIED_LOCAL`）。
3. 進行 required／APPROVED_NA triage；owner 只批 external optional N/A，core 不用 N/A。
4. 修正 current truth 產生器：`verified_at`、counts、`remaining_holds` 由 closure 計算，不再手填空陣列。

### Phase P1 — Envelope／Manifest／Secret／Verifier（最小新檔）

5. 新增 `contracts/evidence/receipt-envelope.schema.json`、`contracts/evidence/manifest-v2.schema.json`、`scripts/verify_r8.py`。
6. 新增 `scripts/r8_manifest.py`（或 upgrade `build_delivery_manifest.py` 的 v2 mode）：tracked exact-set、LF policy、deterministic digest；舊 manifest 可由 wrapper 讀取但 R8 gate 只認 v2。
7. 新增 `scripts/secret_scan_r8.py`（或擴充 `secret_scan.py` 並保留舊 CLI）：fail-closed flags、archive/history、deny-file exit 2、完整 skip report。
8. 更新 `verify_release.py` 為 truth-driven version/status、segment-level checks；或新增 `verify_release_r8.py`，舊檔凍結為 legacy。
9. 舊 wrapper（`verify_ambp_upgrade.py`／`verify_fullstack.py`／`ambp_full_landing_guard.py`）改成 forwarding 到 `verify_r8.py` 並輸出 R8 status；`verify_toolchain_install_adjudication.py` 標 `HISTORICAL_R4_ONLY` 並從 current docs 移除。

### Phase P2 — Tests／Mutation（必要，不能省）

10. 新增第 7 節 8 個 test 檔；`tests/test_r8_mutations.py` 跑 42 negative + 5 positive controls，於 isolated temp root；把舊 `test_capability_registry` 的 DEFER 正例搬到 legacy archive，R8 新測要求 10/10、0 DEFER。
11. Mutation runner `scripts/mutation_r8.py` 只做資料 mutation，不新增 scheduler／daemon／state DB；mutation 結果存 `evidence/loop/r8/mutation/`。
12. 對 R8 版本跑 full pytest／Node／GUT／render／E2E／QA／AES，raw 存入 `evidence/loop/r8/`；未跑的外部項目列 optional。

### Phase P3 — Clean-room／Publication

13. 依第 8 節 clean-room 流程，從 candidate commit A 重跑；通過後建 evidence commit B、manifest、release artifacts；再建 readback commit C。
14. 執行第 9 節 publication gate；寫 `publication-gate.json`；remote readback 綁 assets SHA；push main + tag；最後 readback C；不得更動 v0.1.0..v0.2.2。
15. 文件收尾：`HANDOFF`、`CLOSEOUT`、`README`、`AGENTS`、verification docs 只引用 R8 truth／digest；R7 文件移入 history 說明，不再列 current。

**不做（避免治理過重）：**

- 不新增第二 scheduler／daemon／state DB／獨立 task store；不新增第四 runtime。
- 不為每個 finding 各自複製一套 verifier；所有 checks 集中到 `verify_r8.py` 的單一 JSON report。
- 不把可選外部項目（獨立評測、J5、宿主簽章、Steam、OSS）列 HOLD／blocking gate。
- 不靠 summary JSON、README 文字、test count 或人工簽名替代 raw evidence／mutation／clean-room。
- 不以降低 threshold、刪除 mutation、忽略 skip、或把 required 改 optional 換取綠燈。

---

## 11. 未驗證邊界與交付聲明

- **本 lane 未修改：** 任何 `src/`、`scripts/`、`AMBP/`、`stack/`、`evidence/`、`dist/`、tests、canonical truth；未 commit、未 push；未讀取 `C:\Projects\Agent_Workspace\API KEY\...` 或任何憑證。
- **本 lane 曾執行：** 唯讀內容檢查、現有 verifier 無 `--out` 的 stdout 檢查、`jsonschema` 唯讀驗證、PowerShell／Python 唯讀統計；所有結果為 snapshot，不替代 Main 的 fresh run。
- **R8 gate 尚未實作：** 上述 R8V-01..58、42 mutations、schemas、clean-room、publication gate 都是設計交付；需 Main 實作後以 fresh execution 產生 `IMPLEMENTED` 證據。
- **不可誤讀：** 舊 `verify_full_landing.py` 的 `CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7` 與 `verify_capability_registry.py` 的 `CAPABILITY_REGISTRY_STRUCTURAL_OK` 不能當 R8 完成；目前 version/status 仍為 `0.2.2/r7`，R8 尚未有 truth／bundle／mutation／publication evidence。
- **Claim ceiling：** 本文件一切 R8 實作設計屬 `TEST_ENV_ONLY_LOCAL_STRUCTURAL`／`DESIGN_ONLY`；`formal_qualification=false`、`host_authenticity_verified=false`；外部獨立評測、J5／宿主簽章、Steam、OSS 法律意見維持 optional external nonblocking，不列 HOLD。
