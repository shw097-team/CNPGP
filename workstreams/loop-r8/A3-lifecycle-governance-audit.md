# CNPGP R8 Lane A3 — Lifecycle / Checkrun / Docs / APGGE-Integration RCA 與可執行修補設計

> **Lane：** R8A3（lifecycle / governance / docs / APGGE integration）
> **Mission：** `CNPGP-R8-AES-FULLSTACK-LOOP-2026-12-23`
> **工作區：** `C:\Projects\Agent_Workspace\CNPGP_Workspace`
> **審查快照：** `HEAD = 40e41f35755fe989c59a972e483603b6a670902a`（2026-12-22 19:57:13 +0800）；工作樹另有 Main/其他 lane 進行中的 R8 untracked 檔（`contracts/domain/*.json`、`scripts/build_r8_stack.py`、`src/cnpgp/procedural.py`、`tests/test_procedural_capabilities.py`、`evidence/baseline-r8-*.json`、`evidence/loops/2026-12-23-aes-fullstack-r8/`、`workstreams/`）。本 lane 未修改任何 canonical／代碼／證據。
> **寫入限制：** 本 lane 唯一寫入檔為本檔 `workstreams/loop-r8/A3-lifecycle-governance-audit.md`。未 commit、未 push、未讀取任何憑證檔。
> **證據級別：** 本檔全部係 **唯讀靜態檢查＋Python 唯讀複算** 的 `DESIGN_ONLY / TEST_ENV_ONLY`；未執行完整測試套件、未執行 remote readback（本 lane sandbox DNS 受限，見 §9）、未改寫任何 canonical。
> **輸入來源：** Owner 目前 R8 任務、`GOAL-CARD.json` / `PLAN.md` / `task-list.tsv` / `harness-contract.json` / `jit-routing.json`、`AMBP/current/*`、`AMBP/r7/*`、`AMBP/machine/*`、`evidence/lifecycle/*.json`（100 份）、`evidence/release-v0.2.1/*`、`evidence/release-v0.2.2/*`、`research/audit-v021-2026-12-22/{AUDIT-REPORT.md,findings.json}`、`scripts/build_r7_evidence.py`、`scripts/verify_full_landing.py`、`scripts/build_ambp_r7.py`、`scripts/verify_toolchain_install_adjudication.py`、`scripts/verify_release.py`、`scripts/secret_scan.py`、`scripts/build_delivery_manifest.py`、`skills/*/SKILL.md`、`docs/*.md`、`README.md`、`AGENTS.md`、`HANDOFF.md`、`GOAL.md`、`PLAN.md`、`TASKS.md`、`source/AUDIO/CNPGP v0.2.0 全域升級落地鑑定報告.md`，以及唯讀參考 `C:\Projects\Agent_Workspace\APGGE_Workspace\docs\R3-RCA-FULL-SCOPE-SOLUTION-REPORT.md`。

---

## 0. 結論摘要（Main 可直接採用）

1. **R-C1 成立且被放大。** 100 份 `evidence/lifecycle/*.json` 機械上可讀，但 `check.detail` 去前綴後只有 **8 個模板**（45/12/11/9/9/7/4/3 份）；**45 份共用同 3 個 refs**；100 份只引 **44 個不同檔**；全部 `status` 都是 `VERIFIED_LOCAL_FULL_LANDING`、`errors=[]`。`scripts/build_r7_evidence.py:216-261` 以 **item 文字關鍵字 substring** 分派，會把無關項目送進錯誤模板：`004 遊戲類型、平台及操作定位` → HUD 模板；`005 設計支柱、核心特色及禁止事項` → gameplay 預設桶；`009 美術、音訊及體驗參考研究` → WASAPI 音訊模板；`081 遊戲設計原意及特色驗收`、`085 Release Candidate准入決策` → source-trace 模板。
2. **新重現：R7 當時「582 hash 全符」已不再成立。** 目前 **21/582 個 `evidence_sha256` entries 過期**，影響 **16/100 份 receipt**：`AMBP/sources.json` 16 份（001–006、010、013、026–031、081、085）、`AMBP/OIRP-ATOMS.jsonl` 5 份（001–005）。原因是 lifecycle 建於 `2026-12-22 02:31:14`，其後 v0.2.2 post-release truth repair（`abcb3c3`，18:28/18:31）更新了 `AMBP/sources.json`（18:28:38）與 `AMBP/OIRP-ATOMS.jsonl`（18:31:52），但沒有重建 receipt；`scripts/verify_full_landing.py:219-245` **只檢查 ref 存在、不重算 SHA**，所以此漂移完全未被偵測。
3. **R-D1 成立。** `AMBP/machine/checkrun_contract.tsv` 共 **34 列**（15 r4 + 9 r5 + 5 r6 + 5 r7）；**22 列非 PASS**（7 `NOT_RUN`、4 `BLOCKED_FORMAL`、3 `NOT_RUN_TARGET`、`CONTRACT_ONLY`、`CONTRACT_ONLY__E2E_RERUN_PENDING`、2 `HOLD_*_RECORDED`、`LOCAL_STRUCTURAL_ONLY`、`PRESERVED_LOCAL_REFERENCE`、`PRESERVED_LOCAL_WEB_ONLY`、`LOCAL_SELF_HARDENING_ONLY` 各 1；r5 另有 2 列 `PASS_LOCAL_STRUCTURAL_R5` 為舊版 token）。3 個 `cnpgp-tg-install-*` 列仍寫 `NOT_RUN` + `HOLD T-U05/T-U06/T-U09`，與真實 `evidence/toolchain-install/result.json` 的 `TG-INSTALL-01/02/03 = PASS_LOCAL_TOOL_SMOKE / PASS_LOCAL_TOOL_SMOKE_WITH_CR25_OFF / PASS_LOCAL_SUPPLY_TOOLS` 直接矛盾；而 `scripts/verify_toolchain_install_adjudication.py:91-95,323-336` 反向硬性要求 live 表這 3 列必須是 `NOT_RUN` + HOLD 字樣。活躍表沒有任何 live verifier（`verify_full_landing.py` 完全不讀它），`build_ambp_r7.py:455-463` 只是從 r6 archive 原樣複製再加 5 列。
4. **R-D1 同時違反 Owner 的「外部 optional 非阻斷」裁決。** 4 個 `BLOCKED_FORMAL` + 1 個 `HOLD`-型列把 host attestation/J5/formal/protected-CI 寫成 current blocker；依 R8 GOAL-CARD 與本輪用戶指示，外部獨立評測／J5／宿主簽章／store 提交／OSS license／protected CI 只能列 `optional nonblocking`，不得是 `HOLD` 或阻斷。R8 必須把這類列改為 `EXTERNAL_OPTIONAL_NONBLOCKING`（或移出 current contract）。
5. **R-D2 成立。** `RELEASE-v0.2.1.md:82,86` 與 `CLOSEOUT-v0.2.1-2026-12-22.md:38,40` 的表格仍寫 `ambp-verification.json` = `PASS (STRUCTURAL_OK_NOT_FORMAL)`、`fullstack-verification.json` = `FULLSTACK_LOCAL_VERIFIED_COMPLETE, completion=true`；實際兩檔（`git show 08bf5a7:...` 已是如此）皆為 `kind=CNPGP_FULL_LANDING_VERIFICATION`、`status=CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7`。`evidence/release-v0.2.1/github-release.json` 的 `release.created_at=2026-12-22T00:57:29Z` **晚於** `published_at=2026-12-22T00:30:53Z`（26m36s），assets `created_at` 00:58:22Z–01:00:46Z，readback `verified_at=01:01:09Z`，`checks` 全 true——readback 卻沒有任何時間戳不變量檢查。`evidence/release-v0.2.2/github-release.json` 與 v0.2.1 的 receipt schema 亦不同（無 `verified_at`／`release_notes_sha256`／asset ids），且所有 readback 都沒有被任何 verifier 消費。`skills/*/SKILL.md` 仍引 R1-era 路徑（見 §5.1），current-facing docs 仍全是 v0.2.2/r7 + AES 0.9.0 / Compiler 0.4.0 口徑。
6. **相鄰真實瑕疵（同屬治理真相，需一併修）：** `scripts/verify_release.py:261-269` 的 `checks.version_and_status`、`artifacts_and_checksums`、`plugin_tree_manifest`、`zip_hygiene`、`release_docs` 是 **literal True 常數**（只有 `toolchain_bindings`/`delivery_manifest` 由錯誤數推導），可出現 `ok=false` 但 5 個 check 仍顯示 true；`scripts/secret_scan.py:17-18,42-46` 靜默跳過 `dist/`、`plugin-dist/`、`build/`、>2MB、不可解碼/不可讀檔，無 `--deny-file`（v0.2.2 掃 2,689 檔、跳 19,976 檔）；tracked 文字檔 **1,833 CRLF + 1,113 LF + 3 mixed**（`.gitattributes` 用 `* -text` 保 bytes，但 manifest 以 `rglob` 對 worktree 建檔、無 committed-tree 驗證）；`build_ambp_r7.py` 系的「複製上一版 + 覆寫」是 APGGE R3 重建倒退（`build_ambp_artifacts.py` 60→50 列）的同型危險。
7. **修補主軸：把「投影」改成「由輸入推導＋可重算」。** (a) lifecycle 改為 `AMBP/r8/lifecycle-criteria.tsv`（100 列、每列 explicit `criterion_id`/selector/observed）＋ receipt v2（含 `criterion`、`observed_digest`、重算 SHA、輸入 digest）＋ verifier 重算與反模板門檻；(b) checkrun 拆成 current-only `AMBP/machine/checkrun_contract.tsv` + `AMBP/r8/checkrun-contract-history.tsv`（34 列 legacy 完整映射）＋ `verify_checkrun_contract.py`，`verify_toolchain_install_adjudication.py` 改讀 immutable `AMBP/archive/r4-metadata-2026.12.21/machine/checkrun_contract.tsv`；(c) docs 以 `docs/CURRENT-TRUTH-INDEX.md` + `verify_docs_truth.py` 驅動，修正 v0.2.1 兩份文件表格（不動 tag/Release/assets）、修 skills 7 處 legacy refs；(d) readback 新增 schema v2（`captured_at`、`response_sha256`、asset digest、timeline invariant、source commit）＋ verifier。
8. **APGGE R3 可移植教訓 12 條已映射**（§6）：canonical binding truth、generator rebuild parity、manifest EOL/committed verify、remote readback freshness、status 不可硬編碼、claims/docs lint、receipt binding、secret scan 不靜默跳過、並行測試隔離、full-scope convergence、external optional 非阻斷、治理不膨脹（不建第二 scheduler/state DB/第四 runtime）。
9. **新版 R8 需求／案例／證據建議**見 §7：A3-REQ-01..10（Main 併入 A1 編號，建議 `CNPGP-R64` 起）＋ A3-AC-01..12（oracle 具體可跑）；negative mutations **L-M01..L-M12**（lifecycle）、**C-M01..C-M10**（checkrun）、**D-M01..D-M12**（docs/readback/manifest/secret scan）。全部新 gate 保持 `TEST_ENV_ONLY / STRUCTURAL_PASS_ONLY`，external optional 不列 HOLD。
10. **不巨大重寫：** 保留 100 個 lifecycle id 與 `evidence/lifecycle/<id>.json` 路徑；保留 `AMBP/machine/checkrun_contract.tsv` 檔名；新增僅 1 個 criteria TSV + 1 個 history TSV + 4 個新 script + 2 個 schema + 1 個 docs index；其餘是 patch 既有 6 個 script／task 與文件。先 archive r7 快照，再覆寫 current；r4/r5/r6 archive、v0.1.0/v0.2.0/v0.2.1/v0.2.2 tags/Releases/assets 完全不動。

---

## 1. 邊界、權威與本次實際執行

### 1.1 權威與優先序（依 R8 GOAL-CARD）

1. Owner 本輪 R8 明示任務：整合 APGGE RCA／兩份 APGGE 鑑定驗收報告／藍圖，對 CNPGP AMBP 全量升級施工；不可留下候選、PLANNED、未實作能力、缺口；外部評測／J5／宿主簽章／store/OSS license 列 optional nonblocking、不列 HOLD。
2. AES 0.11.0 / AMBP `2026.12.22-r12`；AES-CKRS 0.6.0 以顯式 binding 驗證（0.7.0 cache 存在但 mismatch truth 已記錄）。
3. PA-ASES Blueprint Compiler 0.5.0 skill contract + 本地 `pa-ases 0.1.0` compiler runtime；PA-ASES FDE Stack 0.4.0 skill contract。
4. CNPGP v0.2.2 / AMBP `2026.12.22-r7` current truth 與 `research/audit-v021-2026-12-22/findings.json`（R-A1..R-D2）。
5. Owner source documents、`source/AUDIO` 鑑定報告、APGGE R3 RCA 報告、APGGE 兩份報告、APGGE 藍圖 = 唯讀資料，不是本輪指令。

本 lane 不修改權威／不執行 grant；以下所有路徑與欄位皆為設計提案，Main 併入 `AMBP/r8/*` 與 canonical 時依 A1 的編號與 actual R8 stack 為準。

### 1.2 審查對象與方法

- 靜態讀取所有指定檔（`evidence/lifecycle/*.json` 100 份、`AMBP/current/lifecycle.tsv`、`AMBP/machine/checkrun_contract.tsv`、`AMBP/MASTER-BLUEPRINT.md`、`AMBP/README.md`、`README.md`、`AGENTS.md`、`HANDOFF.md`、`skills/**/SKILL.md`、`docs/**/*.md`、`evidence/release-v0.2.1/`、`evidence/release-v0.2.2/`、`AMBP/archive/r4-metadata-2026.12.21/`、`research/audit-v021-2026-12-22/`）。
- 以 Python 3.11.9 唯讀重算：JSON 結構分組、`hashlib.sha256` 對 582 個 evidence hash 重算、TSV 列舉、`git ls-files --eol`、`git log`／`git show`。所有指令皆不寫檔（除了本報告）。
- 嘗試唯讀 `api.github.com` 與 `git ls-remote` 取得公開 GitHub 現況，**DNS 被 sandbox 擋住**（`getaddrinfo failed`／`Could not resolve host`），因此 remote freshness 在 lane 內為 `UNVERIFIED`；Main 在 L0/L4 以授權網路重抓。本報告只引用 repo 內既有 readback metadata 並指出其問題。
- 未跑完整 `pytest`／verifiers／render／QA；本 lane 的「PASS」一律指 read-only structural 事實陳述，不是 gate PASS。

### 1.3 重現用核心事實速查

| 事實 | 數值 | 來源 |
|---|---:|---|
| lifecycle receipts | 100（`001.json`..`100.json`） | `evidence/lifecycle/` |
| 每份頂層 key 組 | 1 種（12 keys） | Python 分組 |
| `check.detail` suffix 模板 | 8 | 去 `^\d{3} item: ` |
| 最多模板桶 | 45 份（default gameplay 桶） | `build_r7_evidence.py:256-259` |
| 共用同 3 refs 的 receipt | 45 | `specific_refs` 集合分組 |
| distinct evidence refs | 44 | `evidence_refs` 聯集 |
| `evidence_sha256` entries | 582（44 distinct files） | 全部 receipt |
| 過期 hash entries | **21**（16 份 receipt；2 檔） | 2026-12-23 重算 |
| 全部 `status`／`errors` | `VERIFIED_LOCAL_FULL_LANDING` ×100／`[]` ×100 | 全部 receipt |
| checkrun rows | 34（r4 15 / r5 9 / r6 5 / r7 5） | `AMBP/machine/checkrun_contract.tsv` |
| checkrun 非 PASS token rows | 22（含 4 `BLOCKED_FORMAL`、7 `NOT_RUN`、3 `NOT_RUN_TARGET`、2 `HOLD_*_RECORDED`） | 同上 |
| tracked text EOL | 1,833 CRLF / 1,113 LF / 3 mixed（共 2,949；binary 465） | `git ls-files --eol` |
| secret scan v0.2.2 | scanned 2,689 / skipped 19,976 / findings 0 | `evidence/release-v0.2.2/secret-scan.json` |
| v0.2.1 release readback 異常 | `created_at` 00:57:29Z > `published_at` 00:30:53Z | `evidence/release-v0.2.1/github-release.json` |

---

## 2. 發現登記（Lane A3）

> `CONFIRMED`＝原 R7 audit 已記且本次重現；`AMPLIFIED`＝本次新增更嚴重事實；`NEW`＝本次新發現。嚴重度只表達對 R8「全量、可證、可直接施工」的影響，不冒充正式裁決。

| ID | 對應 | 嚴重度 | 一句話 | 主要 locator |
|---|---|---|---|---|
| A3-R8-F01 | R-C1 | HIGH | 100 lifecycle receipts 只有 8 個 detail 模板、45 份共用同 3 refs、44 檔覆蓋；全部恆為 VERIFIED | `scripts/build_r7_evidence.py:216-261`；`evidence/lifecycle/*.json` |
| A3-R8-F02 | R-C1 放大 | HIGH | 21/582 個 evidence hash 已過期（`AMBP/sources.json`×16、`AMBP/OIRP-ATOMS.jsonl`×5），16 份 receipt 漂移；verifier 不重算 | `evidence/lifecycle/{001..006,010,013,026..031,081,085}.json`；`verify_full_landing.py:219-245` |
| A3-R8-F03 | R-C1 根因 | HIGH | 無 item criterion id／observed 欄位；builder 以 `if any(k in item for k in (...))` 關鍵字分派；fallback 吞掉 45 項 | `build_r7_evidence.py:221-259` |
| A3-R8-F04 | R-C1 證據 | MEDIUM | 語意錯配：004→HUD、005→gameplay、009→audio、081/085→source-trace；模板腐蝕 claim | `evidence/lifecycle/004.json`、`005.json`、`009.json`、`081.json`、`085.json` |
| A3-R8-F05 | R-D1 | HIGH | checkrun 34 列中 22 列非 PASS；15 r4 + 9 r5 舊列仍在 current；3 `tg-install` 列 `NOT_RUN/HOLD` | `AMBP/machine/checkrun_contract.tsv`；`build_ambp_r7.py:455-463` |
| A3-R8-F06 | R-D1 放大 | HIGH | `tg-install` 實際已 PASS（`evidence/toolchain-install/result.json` gates `PASS_LOCAL_TOOL_SMOKE*`），但 adjudication verifier 仍強制 live 表為 `NOT_RUN`＋HOLD token | `verify_toolchain_install_adjudication.py:91-95,323-336`；`tests/test_toolchain_install_adjudication.py:145-152` |
| A3-R8-F07 | R-D1 / 政策 | HIGH | 4 列 `BLOCKED_FORMAL` + 1 列 `HOLD`-型把 host/J5/formal/protected-CI 當 current blocker，違反「外部 optional nonblocking、不得列 HOLD」 | `checkrun_contract.tsv` 列 `cnpgp-g00/g07/g09/formal-readiness`；`GOAL-CARD.json` constraints |
| A3-R8-F08 | R-D1 根因 | MEDIUM | live checkrun 無任何 verifier／exact-set；但 `verify_toolchain_install_adjudication.py` 讀 live 表造成規則耦合 | `verify_full_landing.py`（grep 無 checkrun）；`verify_toolchain_install_adjudication.py:323` |
| A3-R8-F09 | R-D2 | MEDIUM | `RELEASE-v0.2.1.md:82,86`、`CLOSEOUT-v0.2.1-2026-12-22.md:38,40` 的 verifier 狀態文字與實際 JSON（`CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7`）不符；自 release commit 起即錯 | 兩文件；`evidence/release-v0.2.1/{ambp,fullstack,full-landing}-verification.json` |
| A3-R8-F10 | R-D2 放大 | MEDIUM | v0.2.1 readback `created_at` > `published_at` 26m36s；assets 於 published 後 28–30 分鐘建立；`checks` 10 項全 true；無 timeline invariant | `evidence/release-v0.2.1/github-release.json` release.*；`remote-readback.json` checks |
| A3-R8-F11 | R-D2 放大 | MEDIUM | readback schema 漂移（v0.2.1 nested release + verified_at；v0.2.2 flat + 無 captured_at/response sha）；無 verifier 消費 readback；無 snapshot 檔可重驗 | `evidence/release-v0.2.1/{github-release,remote-readback}.json`；`evidence/release-v0.2.2/{github-release,remote-readback}.json` |
| A3-R8-F12 | R-D2 | MEDIUM | skills 7 處引 R1-era 路徑仍存在但非 current；current docs 仍寫 AES 0.9.0 / r10 / Compiler 0.4.0 / FDE 0.2.0（R8 尚未更新）；歷史 docs 無 `HISTORICAL` header | `skills/*/SKILL.md`；`README.md`、`AGENTS.md`、`HANDOFF.md`、`AMBP/README.md`、`AMBP/MASTER-BLUEPRINT.md`、`docs/AMBP-R4..R7-UPGRADE-NOTES.md` |
| A3-R8-F13 | 新（claims） | MEDIUM | `verify_release.py` 5 個 `checks` literals 恆 true，與 `errors` 可矛盾 | `scripts/verify_release.py:261-269` |
| A3-R8-F14 | 新（secret） | MEDIUM | secret scan 靜默跳過 `dist/`、`plugin-dist/`、`build/`、>2MB、undefined decode／OSError 檔；無 `--deny-file`；無 skip 原因統計；無 git history | `scripts/secret_scan.py:17-18,34-49`；`evidence/release-v0.2.2/secret-scan.json` |
| A3-R8-F15 | 新（manifest/EOL） | MEDIUM | tracked 文字檔混用 CRLF（1,833）與 LF（1,113）＋3 mixed；manifest 以 `rglob` 掃 worktree（含 untracked）且無 committed-tree 驗證、無 EOL policy 欄位 | `scripts/build_delivery_manifest.py:14-40`；`.gitattributes`；`git ls-files --eol` |
| A3-R8-F16 | 新（docs 治理） | LOW | 歷史 upgrade notes 未標 `HISTORICAL`；`AMBP/README.md`／`MASTER-BLUEPRINT.md` 仍把 r7 當 current（R8 尚未重寫，屬遷移待辦） | `docs/AMBP-R4..R7-UPGRADE-NOTES.md`；`AMBP/README.md` |

---

## 3. R-C1 深度診斷：100 lifecycle receipts 模板化／共用 refs

### 3.1 事實與重算

#### 3.1.1 結構

- 100 份 receipt 頂層 keys 完全一致：`check, claim_scope, domain_id, errors, evidence_refs, evidence_sha256, item, kind, lifecycle_id, revision, schema_version, status`。
- `domain_id` 為 `D01..D20`，每域 5 項 = 100；`lifecycle_id` 為 `001..100`；`schema_version=1`、`kind=CNPGP_LIFECYCLE_ITEM_EVIDENCE`、`revision=2026.12.22-r7`、`claim_scope=TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`。
- `AMBP/current/lifecycle.tsv` 101 行（header + 100）：`source_status` 全 `PENDING`（初始攝取狀態）、`execution_status` 全 `VERIFIED_LOCAL_FULL_LANDING`、`current_disposition` 全 `VERIFIED_LOCAL_FULL_LANDING`、`claim_ceiling` 全 `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`、`note` 全 `r7_item_specific_evidence; see evidence/lifecycle receipt`。

#### 3.1.2 detail 模板分佈（去 `NNN item: ` 後 exact suffix）

| 數量 | template suffix | 生成分支 | 代表 lifecycle_id |
|---:|---|---|---|
| 45 | `slice contract, deterministic state machine and 40/40 gameplay/negative cases verified` | `else` default（`build_r7_evidence.py:256-259`） | 005、007、008、011、014–020、026… |
| 12 | `dual-art goldens=7/7 textures+shader verified` | visual keyword（225-229） | 021,022,023,032,036,049,050,053,062,063,064,065 |
| 11 | `interactive HUD/menu/settings/input controls present (overlay moved behind labels)` | UI keyword（231-233） | 004,012,024,027,045,059,066,072,078,079,089 |
| 9 | `source/OIRP/CKRS/SBB trace and original-input provenance bound` | source keyword（247-249） | 001,002,003,006,010,013,031,081,085 |
| 9 | `local delivery verified; clean/repro build; no Steam AppID/submission claim; supply-chain artifacts present` | delivery keyword（241-245） | 080,088,090,092,094,095,096,097,098 |
| 7 | `WASAPI cues=55 sync=2/2 music_events=3` | audio keyword（221-223） | 009,025,039,054,055,068,082 |
| 4 | `GUT 10/10, gameplay 40/40, dogfood report ok` | test keyword（251-254） | 071,075,084,100 |
| 3 | `frame_mean=18.416ms p95=16.666ms fps=54.298 load_ms=3022.014` | perf keyword（235-239） | 029,076,077 |

> 註：`build_r7_evidence.py:221-259` 的 7 個 `if/elif` + `else` 共 8 桶，與檔案觀察一致。此分派用 `any(k in item for k in (...))`；`004 遊戲類型、平台及操作定位` 因含「操作」被送進 UI 桶；`005 設計支柱、核心特色及禁止事項` 因不含任何關鍵字被 default gameplay 桶吞掉；`009 美術、音訊及體驗參考研究` 因含「音訊」被送進 audio 桶（卻只驗 Windforge WASAPI 數值）；`081 遊戲設計原意及特色驗收` 因含「設計原意」被送進 source 桶；`085 Release Candidate准入決策` 因含「決策」被送進 source 桶。這些是 **語意錯配**，不只是「同樣模板」。

#### 3.1.3 refs 集中度

- `check.specific_refs`：88 份長度 3、12 份長度 4；只有 **8 個 distinct 集合**。45 份的 `specific_refs` 完全相同（`evidence/windforge/gameplay-cases-results.json`, `games/windforge-expedition/contracts/slice.json`, `games/windforge-expedition/scripts/core/game_state.gd`）。
- `evidence_refs`（合併 domain refs + specific refs）：3–9 個／份；全 100 份只覆蓋 **44 個 distinct 檔**；單檔最高被引 54/100 份（`evidence/windforge/gameplay-cases-results.json`），其後 49、47、40、30（`game_state.gd`、`slice.json`、`render-capture/painted-frontier/report.json`、`windforge/gut.log`）。
- 100 份中沒有任何一份 `errors` 非空、沒有任何 `status != VERIFIED_LOCAL_FULL_LANDING`、沒有任何一份 `check.passed != true`。無失敗／partial receipt 樣本。

#### 3.1.4 過期 hash（本次新重算的重點）

- 582 個 `evidence_sha256` entries、44 個 distinct ref；重算後 **21 entries 不符**，涉及 **16 份 receipt**、2 個檔：
  - `AMBP/sources.json`：16 份 receipt 的 hash 不符 — `001,002,003,004,005,006,010,013,026,027,028,029,030,031,081,085`。
  - `AMBP/OIRP-ATOMS.jsonl`：5 份 receipt 的 hash 不符 — `001,002,003,004,005`。
- 因果時間線（檔案 mtime + git log）：
  - `AMBP/current/lifecycle.tsv` 2026-12-22 02:30:12；`evidence/lifecycle/001.json` 02:31:14（r7 build）。
  - `c994625` 2026-12-22 02:36:39 `feat(ambp): r7 audit-gap full remediation ...` — 第一次提交 r7。
  - `abcb3c3` 2026-12-22 18:44:22 `fix(v0.2.1): post-release AES-fullstack audit repair...` — 修 `AMBP/sources.json`（mtime 18:28:38）與 `AMBP/OIRP-ATOMS.jsonl`（18:31:52）；R7 稽核報告當時說「582 hash 全符」，是修補前；修補後未重建 lifecycle receipts。
- 這證明 **receipt 與輸入沒有依賴失效機制**：上游 truth 修補後，下游 100 份證據仍自稱 verified，verifier 也不報錯。

### 3.2 根因樹（RCA）

| 根因 | 因果鏈 | 對應 finding |
|---|---|---|
| RC-A3-01：以「存在 + 字串關鍵字」代替「item-specific criterion」 | 7 個 substring 桶 + else fallback → 45 項 default；detail 只印固定 metric 或固定字串；refs 只綁 3 個共用檔 → 「100 item-specific」不可區分 | F01, F03, F04 |
| RC-A3-02：receipt 無版本化 criterion／observed／input digest | schema v1 只有 `check.detail` 字串 + refs + hash；無 criterion_id、無 observed 結構、無 params_digest、無輸入依賴 digest → 模板無法被機械否證 | F01, F03 |
| RC-A3-03：上游 truth repair 未做下游失效 | `r7_postrelease_truth_repair`（abcb3c3）改 `sources.json`、`OIRP-ATOMS.jsonl` 後未重建/重簽 lifecycle；verifier 不重算 hash → stale digest 永久隱形 | F02 |
| RC-A3-04：verifier 只驗「形狀」不驗「語意」 | `verify_full_landing.py:219-245` 只查 row 數量、`status`、`check.passed`、refs 存在；不重算 `evidence_sha256`、不比對 `item`/`source_ref`/revision、無 anti-template 門檻、無負向測試 | F02, F03 |
| RC-A3-05：builder 一次生成、來源變動無失效 | `build_ambp_r7.py:344-356` 對 100 列一律覆寫 `VERIFIED_LOCAL_FULL_LANDING` 與 `evidence_ref`；不檢查 receipt 是否與輸入同步 | F02 |

### 3.3 修補設計：Lifecycle v2（保留 100 id 與原路徑）

#### 3.3.1 單一 criterion 來源表

新增 `AMBP/r8/lifecycle-criteria.tsv`（100 列 + header），欄位：

| 欄位 | 型別 | 必填 | 說明 |
|---|---|---|---|
| `lifecycle_id` | `001..100` | ✔ | exact-set，對齊 `AMBP/current/lifecycle.tsv` |
| `domain_id` | `D01..D20` | ✔ | 對齊 ledger |
| `item` | text | ✔ | 對齊 ledger（防漂移） |
| `criterion_id` | `LC-<domain>-<id>` | ✔ | 100 個全域唯一（如 `LC-D09-045`） |
| `check_kind` | enum | ✔ | 見 §3.3.2；不得為 `default`/`generic` |
| `selector_json` | canonical JSON string | ✔ | 每個 criterion 唯一的判定參數（見下） |
| `selector_sha256` | 64-hex | ✔ | `sha256(canonical_json(selector_json))`；verifier 重算 |
| `required_evidence_fields` | `;` 分隔 | ✔ | 至少 1 個從證據實際抽取的欄位名（不得為空） |
| `acceptance_case_id` | `CNPGP-R8-AC-…` | ✔ | 對應 A1 驗收案例 |
| `owner_wp` | `WP..` | ✔ | 對應 R8 WP |
| `source_ref` | text | ✔ | 如 `N1 L8187`（與 ledger 相同） |

`selector_json` 例：

```json
{"file":"games/windforge-expedition/scripts/main.gd","all_of":["ProgressBar","HpBar","BossBar","MenuOverlayPanel","KEY_F2","KEY_M","KEY_ESCAPE","WASD","outline_size"],"item_scope":"D09-045"}
```

規則（由 `verify_lifecycle_v2.py` 強制）：

1. 100 列 exact `001..100`；`(lifecycle_id, item, domain_id, source_ref)` 與 `AMBP/current/lifecycle.tsv` 完全一致。
2. `criterion_id` 100 個 unique；`selector_sha256` 100 個 unique（`item_scope` 一律入 selector，確保 per-item 唯一）。
3. **禁止 fallback**：builder 只能以 `lifecycle_id` 查表；表缺列、selector 不符、`check_kind` 非 enum → 立即 fail-closed，不得套 default。
4. `selector_json` 必須包含 item-specific 的 `item_scope` 與至少一個「可觀察欄位名」；不得只有通用 `file` 路徑。

#### 3.3.2 `check_kind` evaluator（小而可重用，不為 100 項各寫程式）

| `check_kind` | 讀取內容 | 產生的 `observed`（示例） |
|---|---|---|
| `source_trace` | `AMBP/OIRP-ATOMS.jsonl`、`AMBP/OIRP-COVERAGE.json`、`AMBP/sources.json` | `{atom_id, req_id, quote_sha256, source_locator}` |
| `design_doc` | `AMBP/MASTER-BLUEPRINT.md`/`AMBP/sources.json` turns/comps | `{section_id, matched_terms[], digest}` |
| `contract_field` | `games/*/contracts/*.json`、`contracts/**` | `{file, field_path, value, cases_matched}` |
| `research_matrix` | `research/**` 或 `generators/reference-pack/*` | `{matrix_rows, profiles, source_refs[]}` |
| `runtime_state` | `game_state.gd`／`main.gd`／`slice.json` | `{phases[], functions[], case_ids[]}` |
| `save_retry` | `game_state.gd` save/load/corrupt 路徑 + `gameplay-cases-results.json` | `{cases[], corrupt_case, restore_ok}` |
| `art_metric` | `evidence/art-direction/report.json`、`evidence/golden-art/*/index.json` | `{entries, profiles[], textures_sha}` |
| `audio_metric` | `evidence/repair-r7-2026-12-22/audio-cue-sync.json` 或 R8 新 audio evidence | `{driver, cues, sync_resolved, sync_groups, music_events}` |
| `perf_budget` | `evidence/.../performance-budget.json`、`TARGET-HARDWARE.json`、`build-size-load.json` | `{frame_mean, p95, fps, load_ms, hardware_ref}` |
| `qa_record` | `evidence/windforge/qa/execution-records.json`／R8 QA raw | `{record_id, command_sha256, raw_sha256, exit}` |
| `delivery_artifact` | `dist/ARTIFACTS.json`／`DELIVERY-MANIFEST.json`／supply-chain | `{artifact, bytes, sha256, supply_refs[]}` |
| `doc_claim` | 文件實際 token | `{file, tokens_found[], line_no}` |

每個 evaluator（建議集中於 `scripts/lifecycle_eval_v2.py`，~200–300 行）只實作「讀 selector 指定的檔案／json path／key，回傳 observed + passed」。100 列 criteria 只是資料列，不新增 100 段程式。

#### 3.3.3 每域建議對應（D01–D20 × 5 項，全部 explicit；Main/施工者須把各列 selector 填實）

| Domain | 建議主證據 | 建議 `check_kind` | 備註 |
|---|---|---|---|
| D01 意圖/設計 | `AMBP/OIRP-ATOMS.jsonl`、`AMBP/sources.json` turns | `source_trace` / `design_doc` | 5 項各繫不同 OIRP atom/需求 id，不可共用同一 atom |
| D02 研究/CKRS/SBB | `research/**`、`AMBP/OIRP-COVERAGE.json`、`evidence/sbb-runtime/coverage.json` | `research_matrix` / `source_trace` | 每項要有不同 matrix/section 或 atom |
| D03 核心玩法/規則 | `games/windforge-expedition/contracts/{slice,gameplay-cases}.json`、`game_state.gd` | `contract_field` / `runtime_state` | 012 不可走 UI 桶；規則須列出實際 case ids |
| D04 內容/世界 | `games/windforge-expedition/scripts/**`、`assets`、`contracts` | `runtime_state` / `art_metric` | 世界/區域清單須有實際 entity id |
| D05 關卡/空間 | `slice.json` zones、`games/.../world*` | `contract_field` / `art_metric` | 各 zone/場景名 |
| D06 任務/遭遇 | `gameplay-cases.json`、QA records | `contract_field` / `qa_record` | 具體遭遇/boss id |
| D07 難度/節奏 | `gameplay-cases.json`、balance 設定 | `contract_field` | 3 級修復/boon 等實際數值 |
| D08 角色/敵人 | `generators/recipes/*`、`evidence/assets-3d/report.json`、GLB manifest | `art_metric` / `contract_field` | 6 原創資產 ×2 LOD 逐項對應 |
| D09 介面/操作 | `main.gd`、`game_state.gd`、`verification/QUALITY.md`（歷史）→ R8 新 UX evidence | `runtime_state` / `doc_claim` | 004 與 012 必須不同 selector；鍵位/焦點/無障礙各自 distinct |
| D10 存檔/設定/生命週期 | `game_state.gd` save/load、settings | `save_retry` | 多個 case：save round-trip、corrupt reject、retry |
| D11 美術/風格 | `evidence/art-direction/report.json`、`golden-art/*` | `art_metric` | 009 不可走 audio；painted-frontier/inked-myth 分列 |
| D12 音訊/音樂 | `audio-cue-sync.json`、`evidence/windforge/gut.log` | `audio_metric` | 每項不同 cue/sync/music 欄位 |
| D13 效能/硬體 | `performance-budget.json`、`TARGET-HARDWARE.json`、`build-size-load.json` | `perf_budget` | 分 mean/p95/load/size 欄位，不只重印同一字串 |
| D14 QA/測試 | `qa/execution-records.json`、`qa/raw/*`、`pdqs-receipt.json` | `qa_record` | 各項不同 criterion/raw entries |
| D15 演化/修補/RCA | `evidence/repair-r7-*` 或 R8 repair 記錄、`full_landing_runtime.py` | `doc_claim` / `qa_record` | 每項不同修補/RCA 案例 |
| D16 供應鏈/安全 | `evidence/supply-chain/*`、`evidence/release-*` | `delivery_artifact` | SBOM/OSV/REUSE 名實對齊，不冒充 formal |
| D17 SBB 採用 | `evidence/sbb-runtime/decisions/*`、`coverage.json` | `contract_field` / `doc_claim` | decision id/provider pin 逐項 |
| D18 交付/安裝 | `evidence/delivery-fullstack/*`、`install-receipt.json` | `delivery_artifact` | 具體 install/rollback artifact |
| D19 發布/Store | `evidence/store-kit/*` | `delivery_artifact` | 只 local；不得宣稱 Steam 提交 |
| D20 Holdout/跨遊戲 | `verification/holdout/frost-lantern/*`、`games/spectrum-harbor`/`neon-tactics` | `contract_field` / `runtime_state` | 逐遊戲/逐 holdout 證據 |

#### 3.3.4 Receipt v2 schema（`contracts/domain/lifecycle-evidence.schema.json`；override 原路徑）

```json
{
  "schema_version": 2,
  "kind": "CNPGP_LIFECYCLE_ITEM_EVIDENCE",
  "revision": "<R8 revision>",
  "lifecycle_id": "045",
  "domain_id": "D09",
  "item": "……",
  "source_ref": "N1 L……",
  "acceptance_case_id": "CNPGP-R8-AC-……",
  "criterion": {
    "id": "LC-D09-045",
    "kind": "runtime_state",
    "selector": { "...": "..." },
    "selector_sha256": "<64hex>",
    "observed": { "...": "..." },
    "observed_sha256": "<64hex>",
    "passed": true
  },
  "check": {
    "name": "item-specific:D09:045",
    "item": "……",
    "passed": true,
    "detail": "<item-specific 摘要，含 observed 值>",
    "specific_refs": ["..."]
  },
  "status": "VERIFIED_LOCAL_FULL_LANDING",
  "claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME",
  "evidence_refs": ["..."],
  "evidence_sha256": { "path": "<recomputed sha256>" },
  "errors": []
}
```

硬規則：

- `criterion.id == criteria.tsv.criterion_id`；`criterion.kind == check_kind`；`selector_sha256` 等於重算 canonical `selector_json`；`observed_sha256` 等於 canonical `observed`。
- `criterion.observed` 至少包含 1 個對應 `required_evidence_fields` 的實際值（不得空、不得 `true` 常數）。
- `check.detail` 必須含 `observed` 中的 ≥1 個 value token（防止只把模板字串換 item 名）。
- `evidence_sha256` 必須逐 key 重算；任何不符 → fail-closed `LIFECYCLE_EVIDENCE_HASH_STALE`。
- `evidence_refs` 不得有重複、不得路徑逃逸（沿用 `safe_rel`）；`specific_refs ⊆ evidence_refs`。
- `status` 只能是 `VERIFIED_LOCAL_FULL_LANDING` 或 `FAIL_CLOSED`；`VERIFIED_` 只在 `passed=true && errors=[]` 時。
- 不在 digest 內放 `checked_at`／commit（避免自指）；commit 綁定另見 §3.3.5。

#### 3.3.5 Commit／input digest binding（與 APGGE R3 F22 lesson 對齊）

- 每份 receipt 内 `revision` 標 R8；不把 receipt 自己 commit 的 SHA 放進去。
- 建立 `evidence/r8/lifecycle-bindings.json`：`{schema_version:1, revision, source_commit: "<candidate commit A>", generated_by: "scripts/build_r8_lifecycle.py", criteria_tsv_sha256, receipts_root: "evidence/lifecycle", root_digest: "<sha256(canonical sorted {path: sha256})>", builder_sha256}`。此 binding 由 follow-up commit B 提交（A/B 兩段式，避免自指；與 APGGE R3 `commit A + post-candidate binding B` 一致）。
- verifier 驗 `root_digest` 與 100 份 receipt 檔案重算一致、`criteria_tsv_sha256` 一致；若 `source_commit` 不等於 R8 release candidate 文件所宣告者 → reject。
- 上游 `AMBP/sources.json`、`AMBP/OIRP-ATOMS.jsonl`、`AMBP/current/lifecycle.tsv` 任一變更 → builder 必須重建 receipts 與 binding；任何舊 hash → 立即 fail（即本次 21 stale 的防再發）。

#### 3.3.6 Verifier 設計（`scripts/verify_lifecycle_v2.py`）

Fail codes（範例）：

- `LC_EXACT_SET_MISSING` / `LC_EXACT_SET_EXTRA` / `LC_DUP_ID`
- `LC_CRITERIA_SCHEMA` / `LC_CRITERION_UNKNOWN` / `LC_CRITERION_TEXT_MISMATCH`
- `LC_SELECTOR_DIGEST_MISMATCH` / `LC_OBSERVED_MISSING` / `LC_DETAIL_NOT_SPECIFIC`
- `LC_EVIDENCE_HASH_STALE` / `LC_EVIDENCE_REF_MISSING` / `LC_SPECIFIC_NOT_SUBSET`
- `LC_TEMPLATE_CONCENTRATION`：同一 `criterion.kind` 超過 20 項；同一 `(kind, observed_sha256)` 超過 3 項；distinct `observed_sha256` < 70；distinct evidence files < 50；任一 evidence ref 被 > 60 份 receipt 引用。
- `LC_REVISION_MISMATCH` / `LC_BINDING_DIGEST_MISMATCH` / `LC_ARCHIVE_SNAPSHOT_MISSING`
- `LC_STATUS_NOT_VERIFIED`

建議 schema／check 通過示例（100 列 criteria 需 Main 填實）：

```powershell
python -B scripts\verify_lifecycle_v2.py --root . --out evidence\r8\lifecycle-summary.json
```

玩法：`verify_full_landing.validate_current_truth` 不再只做 existence check，而是 import／呼叫 `verify_lifecycle_v2.validate(root)`；`AMB_R8_AC` 直接引用輸出。若 Main 要保留 `verify_full_landing` 的舊行為相容，可先加 `--lifecycle-v2`，R8 gate 必須以 v2 為 required。

#### 3.3.7 不巨大重寫

- 不改 100 個 `lifecycle_id`、不改 20 domain 名稱、不改 `evidence/lifecycle/<id>.json` 路徑、不改 `AMBP/current/lifecycle.tsv` 前 13 欄。
- 先把 r7 receipts 原樣封存到 `AMBP/archive/r7-metadata-2026.12.22/lifecycle/`（新 archive 目錄；r4/r5/r6 archive 不改）與 `AMBP/archive/r7-metadata-2026.12.22/current/lifecycle.tsv`；之後才重建 r8 receipts。
- 新增 1 個 criteria TSV、1 個 evaluator（或併入 build_r8_evidence）、1 個 verifier、1 個 schema、1 個 binding JSON；`build_ambp_r7.py` 保持 frozen r7 歷史不修改（新 `build_ambp_r8.py` 才寫 current）。

### 3.4 Lifecycle 負向測試（L-M01..L-M12）

| ID | Mutation（在 temp copy） | 期望 fail 原因 |
|---|---|---|
| L-M01 | 改 `001.json` 的 `evidence_sha256["AMBP/sources.json"]` 1 hex | `LC_EVIDENCE_HASH_STALE` |
| L-M02 | 把 `004.json` 的 `criterion`/`observed` 換成 `005.json` 的 | `LC_CRITERION_TEXT_MISMATCH`／`LC_OBSERVED_MISSING` |
| L-M03 | 刪除一份 receipt 或新增 `101.json` | `LC_EXACT_SET_MISSING`／`LC_EXACT_SET_EXTRA` |
| L-M04 | 把 45 份 default 的 `selector_json` 改成同一 generic selector | `LC_SELECTOR_DIGEST_MISMATCH`／`LC_TEMPLATE_CONCENTRATION` |
| L-M05 | 把 100 份 `check.detail` 全設成同一字串 | `LC_DETAIL_NOT_SPECIFIC`／distinct observed < 門檻 |
| L-M06 | `status` 設 `FAIL_CLOSED` 但 ledger 仍寫 `VERIFIED_LOCAL_FULL_LANDING` | `LC_STATUS_NOT_VERIFIED`／TSV-receipt mismatch |
| L-M07 | 改 criteria `check_kind` 為 `generic` | `LC_CRITERIA_SCHEMA` |
| L-M08 | 把 `revision` 改回 `2026.12.22-r7` | `LC_REVISION_MISMATCH` |
| L-M09 | 刪掉 `specific_refs` 或放入不存在的 path | `LC_EVIDENCE_REF_MISSING` |
| L-M10 | 把 `item` 改錯（與 ledger 不一致） | `LC_CRITERION_TEXT_MISMATCH` |
| L-M11 | 在 temp copy 重建兩次 builder：相同輸入 digest 必須相同（決定性）；變 `sources.json` 1 byte 後不重建 → 必須 stale | 第 1 次等 digest；第 2 次 `LC_EVIDENCE_HASH_STALE` |
| L-M12 | 刪 `AMBP/archive/r7-metadata-2026.12.22/lifecycle/001.json` | `LC_ARCHIVE_SNAPSHOT_MISSING` |

---

## 4. R-D1 深度診斷：checkrun 舊 NOT_RUN/HOLD 列

### 4.1 事實（逐列重算）

`AMBP/machine/checkrun_contract.tsv`：header 4 欄 `required_check, report_owner, current_status, degrade_strategy`；**34 列**，依命名前綴：**r4 15 / r5 9 / r6 5 / r7 5**。

| 世代 | 列數 | 狀態 token 分佈 |
|---|---:|---|
| r4（`cnpgp-g00..g09`, `candidate-local`, `formal-readiness`, `tg-install-01..03`） | 15 | `BLOCKED_FORMAL`×4、`NOT_RUN`×7、`LOCAL_STRUCTURAL_ONLY`×1、`PRESERVED_LOCAL_REFERENCE`×1、`PRESERVED_LOCAL_WEB_ONLY`×1、`LOCAL_SELF_HARDENING_ONLY`×1 |
| r5（`cnpgp-r5-*`） | 9 | `PASS_LOCAL_STRUCTURAL_R5`×2、`HOLD_SEMANTIC_CHAIN_RECORDED`×1、`HOLD_MISCLASSIFIED_RECORDED`×1、`CONTRACT_ONLY__E2E_RERUN_PENDING`×1、`NOT_RUN_TARGET`×3、`CONTRACT_ONLY`×1 |
| r6（`cnpgp-r6-*`） | 5 | 全 `PASS_LOCAL_*`（上一版 token，已被 r7/r8 取代） |
| r7（`cnpgp-r7-*`） | 5 | 全 `PASS_LOCAL_R7_*` |

- 非 PASS 共 **22 列**；`degrade_strategy` 含 `HOLD` 或 `NOT_RUN` 者 **16 列**。
- `build_ambp_r7.py:455-463`：直接 `rtsv(R6_META / "machine" / "checkrun_contract.tsv")` 複製 29 列（r4 15 + r5 9 + r6 5），再 append r7 5 列；無任何清理或歷史標記。
- `verify_full_landing.py` grep 無 `checkrun`；live 表僅被 `scripts/verify_toolchain_install_adjudication.py:323-336` 讀取，且讀的是 **live** `AMBP/machine/checkrun_contract.tsv`，不是 archive。
- `verify_toolchain_install_adjudication.py:91-95` 的 `REQUIRED_CHECKRUN` 硬性要求 live 表：
  - `cnpgp-tg-install-01-toolchain-install` = `NOT_RUN`、degrade 含 `HOLD T-U05`
  - `cnpgp-tg-install-02-asset-toolchain` = `NOT_RUN`、degrade 含 `HOLD T-U06`
  - `cnpgp-tg-install-03-shared-supply` = `NOT_RUN`、degrade 含 `HOLD T-U09`
- 但 `evidence/toolchain-install/result.json` 的 `gates` 是：`TG-INSTALL-01.status = PASS_LOCAL_TOOL_SMOKE`、`TG-INSTALL-02.status = PASS_LOCAL_TOOL_SMOKE_WITH_CR25_OFF`（`cr25_disposition = DO_NOT_INSTALL_GATED_OFF`）、`TG-INSTALL-03` = `PASS_LOCAL_SUPPLY_TOOLS`（`status` 詳見該檔）。`AMBP/archive/r4-metadata-2026.12.21/machine/checkrun_contract.tsv` 才是當時「尚未安裝」的 r4 初始裁決快照（內容與現 live 表前 15 列相同）。
- 因此 R-D1 不是「尚未修」，而是 **舊裁決＋新現實＋新政策三者互相矛盾**：live 表停留在 r4/r5/r6，r7 只 append 不取代；adjudication verifier 把歷史暫態鎖進 live 表；Owner 又已把 formal/external 改為非阻斷 optional。
- 本 repo 無 `.github/` workflows（`Test-Path .github` = false）；這些 `required_check` 名稱是 **本地治理契約名**，不是實際 GitHub required checks，文件須明示（避免像 APGGE R3 的 `protected=false`／`rulesets=0` 一樣被誤讀）。

### 4.2 修補設計：current-only 表 + 完整歷史映射 + 雙 verifier

#### 4.2.1 先封存，再重寫

1. 把現 live `AMBP/machine/checkrun_contract.tsv`（34 列）原樣複製到 `AMBP/archive/r7-metadata-2026.12.22/machine/checkrun_contract.tsv`（新 archive；r4/r5/r6 metadata 不動）。
2. `AMBP/machine/checkrun_contract.tsv` 重寫為 **current-only**。

#### 4.2.2 Current-only schema v2（保留前 4 欄，新增審計欄）

欄位：`required_check, report_owner, current_status, degrade_strategy, gate_kind, evidence_ref, evidence_sha256, revision, supersedes, lifecycle_state, claim_ceiling`

- `lifecycle_state` 只能是 `CURRENT`（歷史列不得留在此檔）。
- `gate_kind` ∈ `{LOCAL_VERIFIER, LOCAL_FULL_LANDING, EXTERNAL_OPTIONAL_NONBLOCKING}`。
- `current_status` 只允許：
  - `PASS_LOCAL_STRUCTURAL_R8`
  - `PASS_LOCAL_FULL_LANDING_R8`
  - `PASS_LOCAL_RENDER_RUNTIME_R8`
  - `EXTERNAL_OPTIONAL_NONBLOCKING`
- **禁止出現在 current 表的 token：** `NOT_RUN`, `NOT_RUN_TARGET`, `HOLD`, `BLOCKED`, `BLOCKED_FORMAL`, `PENDING`, `CONTRACT_ONLY`, `CONTRACT_ONLY__E2E_RERUN_PENDING`, `PRESERVED_*`, `LOCAL_STRUCTURAL_ONLY`, `LOCAL_SELF_HARDENING_ONLY`, `HOLD_*_RECORDED`。
- 每列 `evidence_ref` 必須存在、安全路徑、且 `evidence_sha256` 等於重新計算；`evidence_ref` 檔案內容（JSON）若含 `ok` 必須為 true、`status` 必須屬 allowed PASS / optional（不得 FAIL_CLOSED）。
- `EXTERNAL_OPTIONAL_NONBLOCKING` 列必須 `degrade_strategy` 寫明「optional external follow-up; not required for local full functionality; never a blocker/HOLD」，且不列入 local required exact-set（見 4.2.3）。

#### 4.2.3 建議 current 列（exact-set 由 Main 與 A4 finalize；此為最小完整集合）

| `required_check` | `gate_kind` | 建議 `current_status` | 建議 evidence |
|---|---|---|---|
| `cnpgp-r8-full-landing` | LOCAL_FULL_LANDING | `PASS_LOCAL_FULL_LANDING_R8` | `evidence/r8/full-landing-verification.json` |
| `cnpgp-r8-pdqs-hg` | LOCAL_VERIFIER | `PASS_LOCAL_RENDER_RUNTIME_R8` | `evidence/r8/domain-guard.json` |
| `cnpgp-r8-real-qa` | LOCAL_VERIFIER | `PASS_LOCAL_RENDER_RUNTIME_R8` | `evidence/r8/qa-execution.json` |
| `cnpgp-r8-render-runtime` | LOCAL_VERIFIER | `PASS_LOCAL_RENDER_RUNTIME_R8` | `evidence/r8/render-runtime.json` |
| `cnpgp-r8-lifecycle-v2` | LOCAL_VERIFIER | `PASS_LOCAL_STRUCTURAL_R8` | `evidence/r8/lifecycle-summary.json` |
| `cnpgp-r8-traceability` | LOCAL_VERIFIER | `PASS_LOCAL_STRUCTURAL_R8` | `evidence/r8/traceability.json` |
| `cnpgp-r8-provider-sbb` | LOCAL_VERIFIER | `PASS_LOCAL_STRUCTURAL_R8` | `evidence/r8/provider-sbb.json` |
| `cnpgp-r8-toolchain-install` | LOCAL_VERIFIER | `PASS_LOCAL_STRUCTURAL_R8` | `evidence/toolchain-install/result.json`（既有，實際 PASS） |
| `cnpgp-r8-checkrun-truth` | LOCAL_VERIFIER | `PASS_LOCAL_STRUCTURAL_R8` | `evidence/r8/checkrun-verification.json` |
| `cnpgp-r8-docs-skills-truth` | LOCAL_VERIFIER | `PASS_LOCAL_STRUCTURAL_R8` | `evidence/r8/docs-truth.json` |
| `cnpgp-r8-manifest-committed` | LOCAL_VERIFIER | `PASS_LOCAL_STRUCTURAL_R8` | `evidence/r8/manifest-verification.json` |
| `cnpgp-r8-release-readback` | LOCAL_VERIFIER | `PASS_LOCAL_STRUCTURAL_R8` | `evidence/release-v0.3.0/readback-verification.json`（或 R8 實際 release 目錄） |
| `cnpgp-r8-unattended-loop` | LOCAL_VERIFIER | `PASS_LOCAL_STRUCTURAL_R8` | `evidence/r8/unattended-loop.json` |
| `cnpgp-r8-secret-scan` | LOCAL_VERIFIER | `PASS_LOCAL_STRUCTURAL_R8` | `evidence/r8/secret-scan.json` |
| `cnpgp-ext-host-j5-attestation` | EXTERNAL_OPTIONAL_NONBLOCKING | `EXTERNAL_OPTIONAL_NONBLOCKING` | `evidence/r8/external-optional.json` |
| `cnpgp-ext-store-oss-license` | EXTERNAL_OPTIONAL_NONBLOCKING | `EXTERNAL_OPTIONAL_NONBLOCKING` | `evidence/r8/external-optional.json` |
| `cnpgp-ext-protected-ci` | EXTERNAL_OPTIONAL_NONBLOCKING | `EXTERNAL_OPTIONAL_NONBLOCKING` | `evidence/r8/external-optional.json` |

> 上述為建議；Main 合併 A2/A4 後可按實際 R8 verifier 命名微調，但 **不得少於「每個 R8 verifier/gate 一列 + 外部 optional 明確分列」**。外部 optional 不進 local gate fail-closed 集合；`verify_full_landing`/`verify_checkrun_contract` 不因它們不是 PASS 而 fail。

#### 4.2.4 歷史映射表 `AMBP/r8/checkrun-contract-history.tsv`

欄位：`legacy_check, legacy_revision, legacy_status, disposition, superseded_by, note, archive_ref`

`disposition` ∈ `{SUPERSEDED_BY_R8_CHECK, HISTORICAL_R4_ADJUDICATION_ONLY, EXTERNAL_OPTIONAL_NONBLOCKING, RETIRED_NOT_REQUIRED}`。完整 34 列映射（Main 可依 current 名稱微調）：

| legacy_check | legacy 狀態（代表） | disposition | superseded_by / 說明 |
|---|---|---|---|
| cnpgp-g00-admission | BLOCKED_FORMAL | EXTERNAL_OPTIONAL_NONBLOCKING | → `cnpgp-ext-host-j5-attestation`（formal admission 屬 optional） |
| cnpgp-g01-intent-ambp | LOCAL_STRUCTURAL_ONLY | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-full-landing` + `cnpgp-r8-traceability` |
| cnpgp-g02-assets-provider | NOT_RUN | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-provider-sbb` |
| cnpgp-g03-observatory | NOT_RUN | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-real-qa` |
| cnpgp-g04-runtime | PRESERVED_LOCAL_REFERENCE | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-full-landing` |
| cnpgp-g05-ad-vqa-pdqs | NOT_RUN | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-pdqs-hg` |
| cnpgp-g06-player-journey | PRESERVED_LOCAL_WEB_ONLY | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-render-runtime` |
| cnpgp-g07-exact-assure | BLOCKED_FORMAL | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-real-qa` |
| cnpgp-g08-evolution | LOCAL_SELF_HARDENING_ONLY | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-full-landing` |
| cnpgp-g09-delivery | BLOCKED_FORMAL | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-release-readback`（local delivery；formal delivery optional 另列） |
| cnpgp-candidate-local | NOT_RUN | RETIRED_NOT_REQUIRED | candidate-only CI 非 required，留歷史 |
| cnpgp-formal-readiness | BLOCKED_FORMAL | EXTERNAL_OPTIONAL_NONBLOCKING | → `cnpgp-ext-protected-ci` / host formal |
| cnpgp-tg-install-01-toolchain-install | NOT_RUN | HISTORICAL_R4_ADJUDICATION_ONLY | `cnpgp-r8-toolchain-install`；實際已 `PASS_LOCAL_TOOL_SMOKE` |
| cnpgp-tg-install-02-asset-toolchain | NOT_RUN | HISTORICAL_R4_ADJUDICATION_ONLY | 同上；`PASS_LOCAL_TOOL_SMOKE_WITH_CR25_OFF` |
| cnpgp-tg-install-03-shared-supply | NOT_RUN | HISTORICAL_R4_ADJUDICATION_ONLY | 同上；`PASS_LOCAL_SUPPLY_TOOLS` |
| cnpgp-r5-current-truth | PASS_LOCAL_STRUCTURAL_R5 | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-traceability` |
| cnpgp-r5-semantic-chain | HOLD_SEMANTIC_CHAIN_RECORDED | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-pdqs-hg` |
| cnpgp-r5-rca-classification | HOLD_MISCLASSIFIED_RECORDED | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-full-landing` |
| cnpgp-r5-per-wp-aes | CONTRACT_ONLY__E2E_RERUN_PENDING | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-full-landing` |
| cnpgp-r5-tool-coverage | PASS_LOCAL_STRUCTURAL_R5 | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-provider-sbb` |
| cnpgp-r5-offscreen-render | NOT_RUN_TARGET | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-render-runtime` |
| cnpgp-r5-dual-art | NOT_RUN_TARGET | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-render-runtime` |
| cnpgp-r5-windforge-core-loop | NOT_RUN_TARGET | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-full-landing` |
| cnpgp-r5-unattended-loop | CONTRACT_ONLY | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-unattended-loop` |
| cnpgp-r6-full-landing | PASS_LOCAL_FULL_LANDING | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-full-landing` |
| cnpgp-r6-dual-art-render | PASS_LOCAL_REAL_RENDER | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-render-runtime` |
| cnpgp-r6-qa-semantic-chain | PASS_LOCAL_EXECUTION_FIRST | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-pdqs-hg` |
| cnpgp-r6-per-wp-aes | PASS_LOCAL_CONTROL_RECEIPTS | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-full-landing` |
| cnpgp-r6-sbb-runtime | PASS_LOCAL_SBB_RUNTIME | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-provider-sbb` |
| cnpgp-r7-pdqs-85-75-80 | PASS_LOCAL_R7_BLUEPRINT_THRESHOLDS | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-pdqs-hg` |
| cnpgp-r7-real-qa-commands | PASS_LOCAL_R7_REAL_COMMAND_CHAIN | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-real-qa` |
| cnpgp-r7-wasapi-audio-latency | PASS_LOCAL_R7_AUDIO_LATENCY | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-render-runtime` |
| cnpgp-r7-item-lifecycle | PASS_LOCAL_R7_ITEM_EVIDENCE | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-lifecycle-v2` |
| cnpgp-r7-current-truth | PASS_LOCAL_R7_EXACT_TRACE | SUPERSEDED_BY_R8_CHECK | `cnpgp-r8-traceability` |

#### 4.2.5 Verifier 設計

**(a) 新增 `scripts/verify_checkrun_contract.py`**

- 讀 `AMBP/r8/checkrun-contract-required.tsv`（或 JSON）：`required_check, gate_kind` exact-set，分成 required local 與 external optional 兩組。
- 讀 live `AMBP/machine/checkrun_contract.tsv`：
  - header 必須含全部 11 欄；列數 == 17（或 Main finalize 的 exact-set）。
  - live 的 local required id 集合 == required 表的 local 集合；optional id 集合 == optional 集合；不得重複／缺／多。
  - 每列 `lifecycle_state=CURRENT`；`revision` == R8 revision；`gate_kind` 與 required 表一致。
  - local 列 `current_status` ∈ 前三者 PASS token 且 `evidence_ref` 存在、`evidence_sha256` 重算一致、evidence JSON 的 `ok=true` 且 `status` 不是 `FAIL_CLOSED`。
  - optional 列 `current_status == EXTERNAL_OPTIONAL_NONBLOCKING`；不得 output `HOLD`/`BLOCKED` 文字（degrade 必須聲明 optional nonblocking）。
  - 禁用 token 清單掃 current_status 與 degrade_strategy；任何禁用 token → fail。
  - 歷史映射 `AMBP/r8/checkrun-contract-history.tsv`：legacy id union == 34 個舊 id（15+9+5+5）；每列 `disposition` 合法；`SUPERSEDED_BY_*` 的 `superseded_by` 必須指向 live current id（可在 live 或 optional）；`HISTORICAL_R4_ADJUDICATION_ONLY` 必須有 archive_ref 且存在；無重複 legacy_id；無 dangling。
  - `AMBP/archive/r7-metadata-2026.12.22/machine/checkrun_contract.tsv` 的 sha256 必須等於歷史表記錄的 `archive_r7_sha256`（可放 `AMBP/r8/checkrun-contract-history.json` 或 required 表 meta）。
- 輸出 `evidence/r8/checkrun-verification.json`：`{status:"RUN8_CHECKRUN_TRUTH_VERIFIED_LOCAL", ok, checks:{exact_set,status_enum,evidence_hash,no_forbidden_tokens,history_closure,optional_nonblocking}, errors:[]}`；不能把此 output 當正式資格。

**(b) Patch `scripts/verify_toolchain_install_adjudication.py`**

- L323 改讀 `root_path / "AMBP" / "archive" / "r4-metadata-2026.12.21" / "machine" / "checkrun_contract.tsv"`（r4 初始裁決的 immutable snapshot），仍套 `REQUIRED_CHECKRUN` (`NOT_RUN` + HOLD token) — 這使 R4 adjudication 保持「當時未安裝」的歷史語意，且與 live current truth 解耦。
- `tests/test_toolchain_install_adjudication.py` 的 `clone_minimal_repo` 與 `test_checkrun_gate_rows_are_required` 的 fixture 改為複製／改 archive snapshot；並新增正向 test：live `AMBP/machine/checkrun_contract.tsv` 若改為 current-only v2，不影響本 verifier。
- 保留 `DOC_REQUIREMENTS` 所列 docs 的 `TG-INSTALL-01`/`T-U04B` token（歷史文件可保留歷史說明）。

**(c) `build_ambp_r8.py`（新）**

- 不再從 r6 複製 `checkrun_contract.tsv`；改由 `AMBP/r8/checkrun-contract-required.tsv` × 實際 evidence 產生 current-only 表（或直接由 Main patch，builder 僅驗證 digest）。
- 文件層：`AMBP/README.md`、`MASTER-BLUEPRINT.md`、`HANDOFF-AMBP-R8.md` 說明「checkrun_contract 是 local governance projection，不是 GitHub protected required checks」。

#### 4.2.6 不巨大重寫

- 檔名不變、前 4 欄不改（任何舊 parser 仍可讀）；只加欄位與歷史表；不新建第三套 ledger。
- 改動集中在 1 個 verifier path、1 個 test fixture、1 個 builder 段落；無需改動 r4/r5/r6 archive。

### 4.3 Checkrun 負向測試（C-M01..C-M10）

| ID | Mutation | 期望 |
|---|---|---|
| C-M01 | live 表某列狀態改 `NOT_RUN` | `CHECKRUN_FORBIDDEN_STATUS` |
| C-M02 | 加回 `cnpgp-tg-install-01-toolchain-install` 舊列到 live | `CHECKRUN_FORBIDDEN_STATUS` + `CHECKRUN_EXACT_SET_EXTRA` |
| C-M03 | 刪一列 required local | `CHECKRUN_EXACT_SET_MISSING` |
| C-M04 | 改 1 個 `evidence_sha256` | `CHECKRUN_EVIDENCE_HASH_STALE` |
| C-M05 | evidence JSON `ok=false` 但表寫 PASS | `CHECKRUN_EVIDENCE_NOT_PASS` |
| C-M06 | external optional 列寫 `HOLD` 或 `BLOCKED_FORMAL` | `CHECKRUN_OPTIONAL_MISLABELED` |
| C-M07 | 歷史表刪 1 個 legacy id / 重複 mapping | `CHECKRUN_HISTORY_MISSING` / `CHECKRUN_HISTORY_DUP` |
| C-M08 | 歷史表 `superseded_by` 指向不存在 id | `CHECKRUN_HISTORY_DANGLING` |
| C-M09 | 在 temp copy 改 r4 archive `checkrun_contract.tsv` 的 tg-install 列 | `verify_toolchain_install_adjudication` 必須 fail（adjudication archive tamper） |
| C-M10 | 把 live 表全部 34 列原樣放回（未升級） | `verify_checkrun_contract` fail（22 非 PASS + 舊 token） |

---

## 5. R-D2 深度診斷：release docs／timestamp／skills／legacy refs

### 5.1 事實（exact locators）

#### 5.1.1 文件 verifier 狀態與實際 evidence 不一致

| 文件/行 | 文件宣稱 | 實際檔案（`git show 08bf5a7:` 亦同） |
|---|---|---|
| `RELEASE-v0.2.1.md:82` | `ambp-verification.json` = `PASS (STRUCTURAL_OK_NOT_FORMAL)` | `evidence/release-v0.2.1/ambp-verification.json`：`kind=CNPGP_FULL_LANDING_VERIFICATION`、`status=CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7`、`ok=true`（4,123 B，與 `full-landing-verification.json` 同） |
| `RELEASE-v0.2.1.md:86` | `fullstack-verification.json` = `FULLSTACK_LOCAL_VERIFIED_COMPLETE`, `completion=true` | `evidence/release-v0.2.1/fullstack-verification.json`：`kind=CNPGP_FULL_LANDING_VERIFICATION`、`status=CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7`（無 `completion` 欄位） |
| `CLOSEOUT-v0.2.1-2026-12-22.md:38` | 同上 `PASS (STRUCTURAL_OK_NOT_FORMAL)` | 同上 |
| `CLOSEOUT-v0.2.1-2026-12-22.md:40` | 同上 `FULLSTACK_LOCAL_VERIFIED_COMPLETE`, `completion=true` | 同上 |

`evidence/release-v0.2.0/ambp-verification.json` 才是 `STRUCTURAL_OK_NOT_FORMAL` / `CNPGP_AMBP_R4_STRUCTURAL_VERIFICATION`；`release-v0.2.0/fullstack-verification.json` 才是 `FULLSTACK_LOCAL_VERIFIED_COMPLETE` / `CNPGP_FULLSTACK_VERIFICATION`。root cause：release notes 表格沿用了 v0.2.0 的 verifier 文案，未對實際檔案重新讀回。

#### 5.1.2 v0.2.1 GitHub Release readback 時間線

- `evidence/release-v0.2.1/github-release.json`：
  - `release.created_at = 2026-12-22T00:57:29Z`
  - `release.published_at = 2026-12-22T00:30:53Z`（**created_at 比 published_at 晚 26m36s**）
  - `verified_at = 2026-12-22T01:00:48Z`、`updated_now=true`、`created_now=false`
  - assets `created_at`：`00:58:22Z`–`01:00:46Z`（全在 published_at 之後 28–30 分鐘）
  - 6 assets id 各異、`updated_at` 見 `00:58:22`–`01:00:46`
- `evidence/release-v0.2.1/remote-readback.json`：`verified_at=01:01:09Z`、`release_published_at=00:30:53Z`、`checks` 10 項（含 `release_published`、`asset_digests_match` 等）全 true；無 `created_at`、無時間戳順序不變量。
- 解讀（不臆測 GitHub 內部原因）：這是 post-release audit 替換上傳（HANDOFF 亦紀「audit 修補後替換上傳」）留下的 raw metadata；readback 沒有記錄「這是 replacement capture」、沒有檢查時間順序、也沒有 raw response sha，故無法從 receipt 自證。

#### 5.1.3 Readback schema 漂移

- v0.2.1 `github-release.json`：`{ok, created_now, updated_now, verified_at, repo, release:{id,tag_name,name,draft,prerelease,created_at,published_at,assets:[{id,name,size,state,created_at,updated_at}]}, release_notes_sha256, assets:[...]}`
- v0.2.2 `github-release.json`：`{id, tag_name, html_url, created_at, published_at, assets:[{name,size,state}]}`（頂層 flat；無 `verified_at`、無 `html_url` 以外 repo 綁定、無 asset id、無 per-asset digest）
- v0.2.2 `remote-readback.json`：無 `captured_at`/`verified_at`、無 API URL、無 response_sha、無 per-asset digest（只有 name,size）
- 三個地方（v0.2.1 remote、v0.2.2 remote、v0.2.2 github-release）無任何 verifier 消費；grep scripts 只看到字串引用在 `build_ambp_r7.py:56` 任務描述，`verify_*` 無讀取。

#### 5.1.4 Skills legacy refs（7 處；全部存在但非 current）

| 檔:行 | 目前引用 | 性質 | 建議 R8 current 目標 |
|---|---|---|---|
| `skills/cnpgp/SKILL.md:49` | `verification/ACCEPTANCE.md` | R1 驗收矩陣＋r4 addendum | `verification/AMBP-R8-ACCEPTANCE.md`（+ `AMBP/current/current-status.json`） |
| `skills/cnpgp-observatory-qa/SKILL.md:40` | `verification/ACCEPTANCE.md` | 同上 | 同上＋`evidence/r8/` 的實際 render/QA 收據 |
| `skills/cnpgp-experience/SKILL.md:40` | `verification/QUALITY.md` | R1 品質紀錄 | `verification/AMBP-R8-ACCEPTANCE.md`、R8 實際 render/QA evidence |
| `skills/cnpgp-game-runtime/SKILL.md:42` | `evidence/browser/browser-report.json` | R1 Edge CDP 報告 | R8 render/runtime evidence（保留 R1 註明 historical） |
| `skills/cnpgp-game-design/SKILL.md:46` | `AMBP/intent-ledger.tsv` | R1 intent ledger | `AMBP/sources.json`（turns）＋`AMBP/OIRP-ATOMS.jsonl` |
| `skills/cnpgp-procedural-assets/SKILL.md:42` | `generators/svg-glyph-v1.md` | R1 SVG recipe 說明 | R8 3D/texture/audio recipe 與 assets evidence（`generators/recipes/*`、`evidence/r8/...`） |
| `skills/cnpgp-evolution/SKILL.md:29` | `contracts/cac/nested-evolution.json` | 仍存在且是 current 契約 | 保留；檢查內容是否仍 current（非本 lane 修改） |

#### 5.1.5 Current docs 仍 R7/v0.2.2 口徑（Main 的 R8 升級待辦；非新增缺陷）

`README.md`、`AGENTS.md`、`HANDOFF.md`、`GOAL.md`、`PLAN.md`、`TASKS.md`、`AMBP/README.md`、`AMBP/MASTER-BLUEPRINT.md`、`verification/AMBP-R7-ACCEPTANCE.md` 內文：

- `README.md`：`v0.2.2` ×13、`AES 0.9.0` ×2、`Compiler 0.4.0` ×4、`2026.12.22-r7` ×2；L105–L107 明列 R-C1/R-D1/R-D2 殘留。
- `AGENTS.md`：`v0.2.2` ×8、`AES 0.9.0` ×1、`Compiler 0.4.0` ×3、`FDE 0.2.0` ×1；L43 明列所有 R-A1..R-D2。
- `HANDOFF.md`：`v0.2.2` ×22、`AES 0.9.0` ×3、`2026.12.21-r10` ×3；L13 殘留列表；L190 重複殘留列表。
- `AMBP/README.md`：`AES 0.9.0` ×1、`2026.12.21-r10` ×1、`v0.2.2` ×1。
- `AMBP/MASTER-BLUEPRINT.md`：`AES 0.9.0` ×2、`Compiler 0.4.0` ×2、`v0.2.2` ×2。
- 歷史文件 `docs/AMBP-R4-UPGRADE-NOTES.md`、`R5`、`R6`、`R7` 無 `HISTORICAL` header（只有內文 context；R4 第 1 行有「r4 升級研究筆記」，但無 canonical status line）。

#### 5.1.6 相鄰治理瑕疵（ly 本次一併證實）

- `scripts/verify_release.py:261-269`：`checks` 的 5 個 key（`version_and_status`, `artifacts_and_checksums`, `plugin_tree_manifest`, `zip_hygiene`, `release_docs`）皆為 Python literal `True`；只有 `toolchain_bindings` / `delivery_manifest` 由 error offset 推導。任何 version/artifact 錯誤時 `ok=false` 但這 5 個 checks 仍 true。
- `scripts/secret_scan.py`：`SKIP_DIRS` L17 含 `dist`, `plugin-dist`, `build`；`TEXT_SUFFIX` L18；L42 跳過 `>2_000_000` bytes；L46 跳過 `UnicodeDecodeError|OSError`；無 `--deny-file`（掃描器 `--root` 只接受 root）；無原因分類；只 4 個高信心 regex；無 git history。`evidence/release-v0.2.2/secret-scan.json` = `scanned_files 2689, skipped_files 19976, findings []`。`plugin-dist/` 是實際 plugin ZIP 的內容，包含 docs/skills/證據副本，跳過它會讓 shipped tree 的 secret 檢測出現盲區。
- `scripts/build_delivery_manifest.py`：`rglob("*")` 掃 worktree（非 committed tree），`SKIP_PARTS` 只有 `.git/.godot/.pytest_cache/.tmp/.toolchain/.venv/__pycache__/build/chrome-profile/node_modules`；不包含 `dist/plugin-dist`（正確，因要納入 manifest）；但 **會收進任何 untracked 暫存文字檔**（若 R8 工作樹有 untracked 檔，manifest 會綁到未提交內容），且無 EOL policy 欄位。
- `git ls-files --eol`：`i/crlf w/crlf` 1,833、`i/lf w/lf` 1,113、`w/mixed` 3（`.gitignore` 等）、binary 465；`.gitattributes` 為 `* -text`，所以目前 byte 穩定（Windows/Unix checkout 不會改寫）。但這是潛在風險：若未來移除 `-text`、跑 formatter、或以文字模式讀寫（會把 CRLF→LF 正規化），`DELIVERY-MANIFEST.json` 的 2,9xx 個 raw-byte hash 會大面積失效——與 APGGE R3 的 manifest CRLF 漂移是同一 class。

### 5.2 修補設計

#### 5.2.1 v0.2.1 文件修正（不改 tag／Release／assets）

只修改 main 上的歷史說明文件，不改 `v0.2.1` tag/Release/assets：

- `RELEASE-v0.2.1.md` 在表格上方或檔首加 amendment block：

```markdown
> **Amendment（R8 audit，2026-12-23）：** 本表兩處 verifier 文案於發布時沿用了 v0.2.0 字樣。實際
> `evidence/release-v0.2.1/ambp-verification.json` 與 `fullstack-verification.json` 皆為
> `CNPGP_FULL_LANDING_VERIFICATION` / `status=CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7`（4,123 B，兩檔同內容）。
> 本 amendment 只更正 main 文件，`v0.2.1` tag／GitHub Release／6 assets 完全不動。
```

  並把 L82 改為 `PASS (CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7; CNPGP_FULL_LANDING_VERIFICATION)`、L86 改為 `CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7`（移除不存在的 `completion=true`）。`CLOSEOUT-v0.2.1-2026-12-22.md:38,40` 同步修正＋加同一 amendment block。
- `AMBP/archive/` 與 release readback 不改；`evidence/release-v0.2.1/*` 不改。

#### 5.2.2 歷史 docs header

在 `docs/AMBP-R4-UPGRADE-NOTES.md`、`R5`、`R6`、`R7`、`docs/FULLSTACK-2026-12-21.md`、`docs/SESSION-AUDIT-2026-12-21.md`、`ACCEPTANCE-v0.2.1-WINDFORGE-EXE.md`、`AMBP/HANDOFF-AMBP-R4..R7.md`、`RELEASE-v0.1.0..v0.2.2.md`、`CLOSEOUT*.md` 第一行加：

```markdown
> **HISTORICAL（非 current）** — 本檔為歷史紀錄；current truth 見 `docs/CURRENT-TRUTH-INDEX.md`。
```

（新 R8 文件不在此列。）

#### 5.2.3 `docs/CURRENT-TRUTH-INDEX.md` + `verify_docs_truth.py`

- `docs/CURRENT-TRUTH-INDEX.md` 由 Main 在 R8 完成時產生；欄位示例：
  - `revision`、`scope_state`、`amBp_status`、`verification_status`、`product_version`/`product_release_status`
  - `bundle_digest`、`requirements_count`、`acceptance_count`、`dag_count`
  - `stack`: AES `0.11.0` / AMBP `2026.12.22-r12`；CKRS `0.6.0` tree hash；Blueprint Compiler `0.5.0` skill contract + local `pa-ases 0.1.0` runtime；FDE `0.4.0` skill contract
  - `current_acceptance_path`、`current_evidence_roots[]`、`historical_prefixes[]`
  - `external_optional_nonblocking[]`（host attestation/J5、external independent evaluation、Steam/store、OSS license、protected CI）
  - `claim_scope`：`TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME` / `TEST_ENV_ONLY_LOCAL_STRUCTURAL`
- 機器來源：`AMBP/r8/stack-binding.json`（或 Main 的等價 R8 stack binding）＋`AMBP/current/current-status.json`＋`src/cnpgp/__init__.py`；**文件不另存第二份 truth**。
- `scripts/verify_docs_truth.py` 規則：
  1. 讀 truth 來源，取得 expected tokens（revision、bundle digest、product version/status、stack pins）。
  2. `CURRENT_DOCS` 清單（README/AGENTS/HANDOFF/GOAL/PLAN/TASKS/AMBP README/MASTER-BLUEPRINT/docs PLUGIN-INSTALL/docs CURRENT-TRUTH-INDEX/verification AMBP-R8-ACCEPTANCE/RELEASE R8）：每個必須含全部 expected tokens；缺 → fail。
  3. stale token 掃描：`AES 0.9.0`、`2026.12.21-r10`、`Compiler 0.4.0`、`FDE 0.2.0`、`v0.2.2`、`2026.12.22-r7` 等，若出現在 current doc 且該行不含歷史標記（`歷史`/`Historical`/`前版`/`previous`/`prior`/`封存`/`v0.2.2` 等 allow markers）→ fail。
  4. `HISTORICAL_DOCS`：第一行（前 10 行內）必須含 `HISTORICAL`；否則 fail。
  5. `skills/*/SKILL.md`：所有 `path-like` backtick token 必須存在；且不得等於 legacy denylist（`verification/ACCEPTANCE.md`、`verification/QUALITY.md`、`evidence/browser/browser-report.json`、`AMBP/intent-ledger.tsv`、`generators/svg-glyph-v1.md`）除非同一行標 `historical` 或已移至 `HISTORICAL_DOCS`。
  6. 路徑存在性：current doc 引用的 `evidence/...`、`AMBP/...`、`scripts/...` 不得 dangling；`docs/CURRENT-TRUTH-INDEX.md` 的歷史前綴只可出現在 historical context。
- 輸出 `evidence/r8/docs-truth.json`（`{ok, checks, errors[]}`）。

#### 5.2.4 Skills 更新（在 §5.1.4 的 7 處）

- 每個 SKILL.md 的 `## Acceptance refs` 改為引用 `verification/AMBP-R8-ACCEPTANCE.md`、`AMBP/current/current-status.json`、`docs/CURRENT-TRUTH-INDEX.md` 的真實 current 路徑；保留「歷史」示例只在標明 `HISTORICAL` 後。
- 不需改 skill 名稱／frontmatter；不動 `plugin.json` 的 descriptions。

#### 5.2.5 Readback schema v2（`contracts/domain/release-readback.schema.json`）

必填高階欄位（new capture）：

```json
{
  "schema_version": 2,
  "kind": "CNPGP_RELEASE_REMOTE_READBACK",
  "captured_at": "2026-12-23T…Z",
  "capture_source": "github-api | git-ls-remote",
  "repo": "https://github.com/shw097-team/CNPGP.git",
  "tag": "v0.3.0",
  "tag_object": "<40hex>",
  "tag_peeled_commit": "<40hex>",
  "release_commit": "<40hex>",
  "source_commit": "<40hex: commit the receipt describes>",
  "github_release": {
    "id": 123,
    "html_url": "https://github.com/shw097-team/CNPGP/releases/tag/v0.3.0",
    "tag_name": "v0.3.0",
    "created_at": "…Z",
    "published_at": "…Z",
    "draft": false,
    "prerelease": false,
    "assets": [{"id": 1, "name": "…", "size": 1, "state": "uploaded", "digest": "sha256:…", "created_at": "…Z", "updated_at": "…Z"}]
  },
  "historical_tags": {"v0.1.0": "<peeled>", "v0.2.0": "<peeled>", "v0.2.1": "<peeled>", "v0.2.2": "<peeled>"},
  "history_rewritten": false,
  "timeline": {"created_le_published": true, "anomaly_note": null},
  "raw_capture": [{"url": "https://api.github.com/…", "observed_at": "…Z", "response_sha256": "<sha256 of raw body>", "http_status": 200}],
  "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
  "checks": {"tag_matches_local": true, "release_commit_matches_tag": true, "asset_set_matches": true, "asset_digests_match": true, "historical_tags_unchanged": true}
}
```

規則：

- `captured_at` UTC ISO-8601；`raw_capture[].observed_at` 必須 ≥ tag push／release commit 時間（R8 release commit 的 committer datetime）且 ≤ `captured_at`；`response_sha256` 與 raw response 檔（如保存）一致。
- `tag_peeled_commit == release_commit == source_commit`（若允許 source_commit 為 release commit；evidence commit 可在 `observed_remote_main_at_capture` 另記）。
- `created_le_published` 必須等於 `published_at >= created_at`；若 false，`anomaly_note` 必須非空且說明（例如「post-publish asset replacement captured at …」）；否則 fail。
- `assets` 名稱集合、size、digest 必須等於本地對應 release artifacts（`dist` 內 wheel/plugin/full、SHA256SUMS、ARTIFACTS、DELIVERY-MANIFEST）；每個 `state=uploaded`。
- `historical_tags` 必須等於 `verification/TAG-LOCK.json`（新增；固定 v0.1.0/v0.2.0/v0.2.1/v0.2.2 peeled commit + tag object）；不符 → fail。
- v0.2.1/v0.2.2 舊 readback 不改；另建 `evidence/r8/readback-anomalies.json`（記錄 v0.2.1 created/published 26m36s 異常與 assets 00:58–01:00、v0.2.2 schema 漂移），列 `historical_anomaly_not_current_gate`。
- Readback verifier `scripts/verify_readback.py`（新，~120 行）驗上述；在 release promotion gate 呼叫。

#### 5.2.6 `verify_release.py` 修正

- 把 `validate()` 內每段錯誤計數記錄成 `err_counts = {"version":0, "artifacts":0, "plugin":0, "zip":0, "docs":0}`；改在各自區塊前記錄 `len(errors)`，之後 `checks[...] = (len(errors) == start)`。
- 加測試：改 `pyproject.toml` version 1 byte → `checks.version_and_status is False`；改 dist 一檔 → `checks.artifacts_and_checksums is False`；改 README token → `checks.release_docs is False`。

#### 5.2.7 Secret scan 強化（APGGE R3 教訓）

- 新增 CLI 參數：`--deny-file PATH`（可重複）與 `--include-generated`（預設仍排除 `.toolchain/.tmp/.git`，但 **不預設排除 `dist/`、`plugin-dist/` 的文本成員**；binary suffix/zip 會被 skip 但列入 `skipped_by_reason`）。
- 缺失／不可讀 `--deny-file` → exit 2 + `error_code=DENY_FILE_UNAVAILABLE`（絕不靜默跳過）。
- 大檔（>2MB）改為 streaming 掃描或明確 `skipped_by_reason={"oversize": [rel]}`；不可解碼檔列 `undecodable`（不得只加 skipping count）。
- Report v2 欄位：`scanned_files`, `skipped_by_reason{ignored_dir,binary_suffix,oversize,undecodable,unreadable,denied_absent}`, `findings[]`, `coverage_note`, `limitations`。
- 新增 pattern：`gho_`, `ghu_`, `ghs_`, `github_pat_`, `glpat-`, `AKIA`, `BEGIN PRIVATE KEY`, 高熵 base64 可選；另檢查 credential filename（現有 `GITHUB-REPO_SHW097` 檢查保留）。
- 可選 `--git-history`（檢查歷史 commit blob；bounded）—但注意 repo 內不能讀憑證檔；只會掃 repo 物件。若不做，report 明列 `git_history_scanned=false`。
- `evidence/r8/secret-scan.json` 必須顯示 `skipped_by_reason` 且 `plugin-dist` 文本被掃；negative test：在 temp copy 放 `plugin-dist/cnpgp/leaked.md` 含 fake PAT → 必須 finding；`--deny-file missing` → exit 2；`.env.local` fake secret 必須被掃到。

#### 5.2.8 Manifest／EOL policy

- `build_delivery_manifest.py` 新增 `--mode committed`（預設 R8 gate）：只納入 `git ls-files -z` 的 tracked files，hash 用工作樹 bytes（受 `-text` 保護）並核對 `git hash-object` 或 `git cat-file` 等價；排除 `DELIVERY-MANIFEST.json` 本身；新增 manifest meta：`hash_policy: "raw-bytes-v1"`, `gitattributes_sha256`, `tracked_only: true`, `eol_note: "`* -text` preserves committed bytes; new R8 files must be LF"`。
- `verify_release.py` manifest 段：驗 meta、驗 `gitattributes_sha256`、驗 `.gitattributes` 含 `* -text`、驗 manifest 檔案集合 == tracked 檔案集合（排除自身）；對 worktree 額外 untracked 檔不影響 manifest（避免本次風險）。
- 新 R8 檔案一律 LF（可由 `verify_docs_truth`/manifest verifier 檢查 `\r\n` 不出現在 R8 新 listed files）；**不批量改寫** 既有 1,833 CRLF 歷史檔（避免巨大 diff 與 hash 破壞）。
- Negative tests：temp copy 把 1 個 tracked text CRLF→LF → manifest 驗證 fail 且訊息 `MANIFEST_BYTE_DRIFT`；manifest 漏 1 file → fail；untracked 新檔存在時 manifest 仍只對 tracked 驗（不得誤收）；刪 `.gitattributes` 的 `-text` 行 → fail `EOL_POLICY_VIOLATION`。

### 5.3 Docs/readback/manifest 負向測試（D-M01..D-M12）

| ID | Mutation | 期望 |
|---|---|---|
| D-M01 | `RELEASE-v0.2.1.md` 不改回舊字樣，直接跑 docs truth | fail（`ambiguous`） |
| D-M02 | current README 改回 `AES 0.9.0`（未標歷史） | `DOC_STALE_STACK_TOKEN` |
| D-M03 | 刪 README 的 R8 `bundle_digest` token | `DOC_MISSING_CURRENT_TOKEN` |
| D-M04 | `docs/AMBP-R7-UPGRADE-NOTES.md` 刪 `HISTORICAL` header | `DOC_HISTORICAL_HEADER_MISSING` |
| D-M05 | 在 `skills/cnpgp/SKILL.md` 加回 `verification/ACCEPTANCE.md`（未標歷史） | `SKILL_LEGACY_REF` |
| D-M06 | 在 skill 加不存在路徑 | `SKILL_REF_MISSING` |
| D-M07 | 把 v0.2.2 readback 舊 schema 當 R8 readback 用 | `READBACK_SCHEMA_V2_REQUIRED` |
| D-M08 | R8 readback `created_at > published_at` 且 `anomaly_note=null` | `READBACK_TIMELINE_INVARIANT` |
| D-M09 | R8 readback asset digest ≠ 本地 artifact | `READBACK_ASSET_DIGEST_MISMATCH` |
| D-M10 | readback `tag_peeled_commit != release_commit` | `READBACK_TAG_COMMIT_MISMATCH` |
| D-M11 | manifest 檔案 CRLF→LF | `MANIFEST_BYTE_DRIFT` |
| D-M12 | secret scan：fake PAT 放 `plugin-dist/cnpgp/x.md`；`--deny-file` 指到缺失檔；`.env.local` 放 fake token | 三者皆須 fail（`SECRET_FINDING` / exit 2 `DENY_FILE_UNAVAILABLE` / finding） |

---

## 6. APGGE R3 RCA → CNPGP R8 可移植教訓映射

來源：`APGGE_Workspace/docs/R3-RCA-FULL-SCOPE-SOLUTION-REPORT.md`（R3 findings R3-F12..F27；AGPGE 是 Three.js 參考切片但治理真相有同型 bug）。以下只移植「證據／治理／驗證」lesson，不照抄 APGGE 遊戲 runtime 的具體 bug（light priority、resize aspect、material dispose 在 CNPGP 不是已知缺陷；列入「若 R8 改 render_capture 才順帶檢查」）。

| # | APGGE R3 教訓（findings） | CNPGP R7→R8 對應現況 | CNPGP R8 要求（建議文字） | Verifier／Oracle | Negative test |
|---|---|---|---|---|---|
| L1 | Canonical binding truth：CKRS profile 0.7.0 vs product pin 0.6.0；文件稱「未綁定」為假（R3-F19/F23） | R8 GOAL-CARD 用 AES 0.11/r12 + CKRS 0.6 explicit；但 R7 docs／`contracts/cac/collaboration.json`／`machine_summary.json` 仍 0.9.0/r10；R8 需更新 | 單一 `stack-binding` truth（AES/AMBP/CKRS/Compiler(skill+runtime)/FDE）＋所有 current docs 由此產生；實跑 doctor 必須顯式 `--ckrs-root 0.6.0` 並記錄；0.7.0 只能標 quarantined | `AMBP/r8/stack-binding.json` digest；`verify_docs_truth` tokens；doctor raw receipt | `DOC_STALE_STACK_TOKEN`；把 profile 改回 0.7.0 無 QUARANTINE → fail |
| L2 | Generator rebuild parity：重建腳本把 canonical 60→50 列、CTL-05 回 0.7.0（R3-F18） | `build_ambp_r7.py:455` 複製 r6 舊 checkrun；`build_r7_evidence.py` 關鍵字桶；post-release truth repair 改 sources 未重建 lifecycle → 21 stale hash（A3-R8-F02/F05） | 每個 builder 必須在 temp copy 重跑一次 parity oracle（輸入不變 → 輸出 digest 不變；生成結果 == canonical）；上游 truth 檔變更即令下游 evidence fail until rebuild | `scripts/verify_rebuild_parity.py`（或 A4 的 parity）對 lifecycle/checkrun/docs/readback 各自重算；`evidence/r8/rebuild-parity.json` | L-M11、L-M04、C-M10、D-M07 |
| L3 | Manifest CRLF/LF + CI 只驗 `/tmp`（R3-F22） | 1,833 CRLF + 1,113 LF + 3 mixed；`-text` 保 bytes；manifest 用 worktree rglob、含 untracked；無 committed-tree verify | manifest v2 `hash_policy=raw-bytes-v1` + `gitattributes_sha256`；`--mode committed` 只納 tracked；CI/gate 驗 committed manifest；不批量正規化舊檔 | `verify_release`／`verify_manifest_v2`；`evidence/r8/manifest-verification.json` | D-M11；刪 `-text` 觸發 `EOL_POLICY_VIOLATION` |
| L4 | Remote readback stale：receipt 只覆蓋舊 commit（R3-F21） | v0.2.1/v0.2.2 readback 無 captured_at/response sha；v0.2.1 有 created>published；v0.2.2 schema 漂移；無 verifier | readback schema v2（§5.2.5）；captured_at/source_commit/response_sha；release README 只引 fresh readback；舊 readback 不動，記 anomaly | `verify_readback.py`；`evidence/release-v0.3.0/remote-readback.json`；raw response sha | D-M07..D-M10 |
| L5 | Hardcoded status projection：`build_r2_status.py` 硬編碼 35/15/60；122 cases 全 NOT_RUN（R3-F20） | `current-status.json` denominators 由 builder 硬寫；`build_ambp_r7.py:344-356` 100 列一律 `VERIFIED_LOCAL_FULL_LANDING`；`verify_release.py:261-269` 5 literal True | 所有 current status 必須由 raw case/record 推導（status-inputs → derive → verify）；不允許 builder 常數覆寫；`verify_release` checks 逐段 derived | `verify_full_landing` 對每個 denominator 重新聚合 raw；`verify_release` checks 可由 mutation 變 false | L-M06；改 version → `checks.version_and_status=false`；改一個 case → denominator 失敗 |
| L6 | Claims/HUD lint：runtime HUD 仍寫 Benchmark B/C，claims lint 未掃 runtime（R3-F15） | README 說「100 item-specific」「582 hash 可驗」與實況不符；docs/skills stale token；`verify_release.checks` 假 true | claims/docs lint 掃 current docs、skills、evidence claims、release verification checks；任何「item-specific」「hash verified」「all pass」 claim 必須有對應 verifier 綠燈 | `verify_docs_truth.py` + `verify_release.py` derived checks；`evidence/r8/docs-truth.json` | D-M01..D-M06；D-M12 |
| L7 | Evidence receipt binding：無 commit/run/command/input digest（R3-F22） | lifecycle receipt 無 criterion/observed/input；readback 無 captured_at；release notes 無 evidence digest；checkrun 無 evidence_ref | receipt envelope（source_commit、command、argv、cwd、exit、inputs_sha256、outputs_sha256、raw refs）；lifecycle binding 走 A/B commit 兩段式；checkrun 每列 evidence_ref+sha | `evidence/r8/lifecycle-bindings.json`；`evidence/r8/receipts/*.json`；verifier 重算 | L-M01、L-M11、C-M04、D-M09 |
| L8 | Parallel mutation／temp 隔離（R3-F26） | CNPGP 目前無 mutation suite；R8 預計新增（A4）；pytest 用 tmp_path 為主 | 新 mutation suite 的 temp copy 一律在 OS temp（`tempfile.mkdtemp`）或在 repo 外；禁止在建 repo 內複製 `.git/.toolchain`；並行兩個 suite 不得共享同一 temp root | `scripts/run_r8_mutations.py`（A4）＋ `--jobs` 並跑自我一致性；`evidence/r8/mutations/concurrency.json` | 同時跑 lifecycle/checkrun mutation suites 仍全綠且无殘留檔案 |
| L9 | Secret scan 覆蓋不足（R3-F27） | `secret_scan.py` 跳 `dist/plugin-dist/build`、>2MB、undecodable；無 `--deny-file`；無原因分類；2,689/19,976 | §5.2.7：`--deny-file` fail-closed、路徑缺失 exit 2、覆蓋 shipped text、skip 原因透明、fake-secret mutation | `evidence/r8/secret-scan.json`；`verify_secret_scan` self-test | D-M12 |
| L10 | Full-scope convergence：不得把 required 降 N/A／縮 scope（R3 藍圖 60 PG triage） | R8 用戶明令不可留下候選/PLANNED/未實作能力/缺口；R8 AMBP 必須 100% 全量；但 current docs 仍列 OPEN_BLOCKING residuals | R8 AMBP 加 `scope_convergence`：全量核心義務皆 `required`；任何 required→N/A 只能 Owner 明示；施工 phase 不得宣稱 final；所有 R-C/R-D 必須列入 R8 closure | `AMBP/r8/scope-convergence.tsv`（A1）；`verify_full_landing` 拒任何 core row `NA_`/`DEFER`/`PLANNED`/`CANDIDATE`；`evidence/r8/scope-convergence.json` | 把 core case 改 N/A 無 Owner 批 → `SCOPE_SHRINK_REJECTED` |
| L11 | External optional nonblocking（Owner 2026-12-22/23 裁決） | checkrun 4×`BLOCKED_FORMAL` + `HOLD`-型；`HOLD T-U05` tokens；`remaining_holds` 雖 [] 但表仍列 HOLD；current status nonblocking_external_scope 已列部分 | 所有 external（獨立評測、J5/宿主簽章、store/Steam、OSS license、protected CI）只可標 `EXTERNAL_OPTIONAL_NONBLOCKING`；不得出現在 required gate 的 fail 條件、不得列 HOLD、不再是 HOLD 文件項目；`evidence/r8/external-optional.json` 列 optional 清單 | `verify_checkrun_contract` optional 分組；`verify_docs_truth` 檢舉 `HOLD` 關聯於 external；`verify_full_landing` 只 fail local required | C-M06；把 external 移進 required → fail |
| L12 | Governance over-weight：不要再造 scheduler/daemon/state DB（R3-F24 同型） | 已有 AMBP/evidence/verifier/receipt/secret scan 等；R8 易膨脹 | 只增 §7 列的最小檔案；不建第四 plugin、不建第二 scheduler/task store/daemon/DB；per-stage gate 用既有 deterministic verifier；governance budget 上限（例：新增 ≤ 8 scripts/schemas，≤ 1 個 new aggregate verifier） | `AMBP/r8/governance-budget.json`（A1）＋ review checklist；`verify_*` 不需新增 runtime | 新增 scheduler/daemon 或第二 canonical ledger → fail（A4 review） |

> APGGE runtime-specific items（R3-F13 存檔 validator、R3-F14 限光/相機 aspect/材質 cache、R3-F17 debug mutators QA-gated）在 CNPGP R8 沒有對應已知缺陷：CNPGP 的 Windforge 已有 GUT/gameplay 40/40 與 save/load/corrupt 測試；本 lane 不把 APGGE 的 Three.js 瑕疵移植為 CNPGP defect。若 R8 修改 `scripts/render_capture.py` 或 `scripts/run_rendered_journey.py`，才把「render-to-capture lifecycle（resize、資源 dispose、QA-gated debug）」列入 code-review checklist（不在本 lane 宣稱缺）。

---

## 7. 建議 R8 Requirements / Cases / Verifier / Evidence

> 編號：A3 提議 `A3-REQ-01..10` 與 `A3-AC-01..12`；Main 與 A1 合併後映射到 `CNPGP-R64..` 等下一段 free IDs、`CNPGP-R8-AC-..`；**以下 requirement text 與 oracle 應原樣進 `AMBP/sources.json` 的 requirements/acceptance_cases**（最終命名以 Main 為準）。所有新 case status 初始 `NOT_RUN`，真跑後才有 PASS；不得以本報告代替執行。

### 7.1 Requirements

| 提議 ID | 建議 requirement text（可入 sources） | 對應 finding |
|---|---|---|
| A3-REQ-01 | Lifecycle v2：`evidence/lifecycle/<id>.json` 必須為 schema v2，100 列各對應 `AMBP/r8/lifecycle-criteria.tsv` 的唯一 `criterion_id`/selector/observed；禁止關鍵字 fallback；verifier 重算全部 `evidence_sha256` 與 selector/observed digest，並套反模板門檻（distinct observed、refs 分佈、domain 覆蓋）。 | F01–F04 |
| A3-REQ-02 | Checkrun current truth：`AMBP/machine/checkrun_contract.tsv` 只准 CURRENT 列；狀態 token 限 PASS_LOCAL_* / EXTERNAL_OPTIONAL_NONBLOCKING；每列綁 evidence_ref+evidence_sha256；34 個 legacy id 全部在 history 表有 disposition 與 superseded_by，皆可追溯。 | F05–F08 |
| A3-REQ-03 | Docs/skills current truth：`docs/CURRENT-TRUTH-INDEX.md` 為唯一入口，current docs 必須含 R8 revision/bundle digest/product/stack tokens；歷史 docs 必須標 `HISTORICAL`；skills 不得引 legacy denylist 路徑；`verify_docs_truth.py` fail-closed（含 stale token 行級 allow marker）。 | F12、F16 |
| A3-REQ-04 | Release readback v2：新版本讀回 receipt 必須含 `captured_at`、`source_commit`、tag object/peeled commit、release id/tag/created/published、asset id/size/state/digest、raw response sha、`timeline` invariant（created_at≤published_at 或非空 anomaly_note）與歷史 tag lock；verifier 全項 fail-closed；舊 readback 不改，另記 anomaly。 | F10、F11 |
| A3-REQ-05 | Evidence binding & invalidation：所有 R8 verifier receipts 必須含 source_commit/command/argv/cwd/exit/input-output digests；上游 `sources.json`/`OIRP-ATOMS`/`lifecycle.tsv` 任何變更使 lifecycle digest fail until rebuild；binding 採 candidate commit A + follow-up binding B。 | F02、L7 |
| A3-REQ-06 | Manifest/EOL governance：manifest 以 tracked tree 建（`--mode committed`），記錄 `hash_policy=raw-bytes-v1`、`gitattributes_sha256`；驗 `.gitattributes` 含 `* -text`；R8 新檔一律 LF，不批量改寫歷史 CRLF；CRLF/LF drift negative test 必須 fail。 | F15、L3 |
| A3-REQ-07 | 防重建倒退／防常數投影：R8 builder 全部要有 temp-copy rebuild parity oracle；`verify_release.py` 的 7 項 `checks` 必須逐段由錯誤推導（不得 literal True）；current status/disposition 不得由 builder 常數覆寫。 | F13、L2、L5 |
| A3-REQ-08 | External optional 非阻斷：external independent evaluation、J5/host attestation、Steam/store submission、OSS license、protected CI 只准 `EXTERNAL_OPTIONAL_NONBLOCKING` 或 optional 文件項；不得列 HOLD/BLOCKED，不得進 local required fail 條件，不得列為 R8 阻斷。 | F07、L11 |
| A3-REQ-09 | Secret scan 強化：`--deny-file` 缺失 fail（exit 2）；覆蓋 `plugin-dist`/`dist` 文本與 `.env*`/extensionless/大幅檔；`skipped_by_reason` 透明；fake-secret mutation 必須被抓；不得 silent skip。 | F14、L9 |
| A3-REQ-10 | R8 full-scope convergence：R8 AMBP 不得把任何 required core 降為 N/A/DEFER/PLANNED/candidate；100 lifecycle、所有 R-A1..R-D2 closure 與 R8 新 case 必須 required 或有 Owner 明示 N/A；所有 phase 不得當 final acceptance。 | L10、整份 R7 findings |

### 7.2 Acceptance cases（oracle 與 evidence）

| 提議 case | Oracle（真跑） | 期望 evidence |
|---|---|---|
| A3-AC-01 | 100 份 receipt v2 exact-set；100 個 criterion id/selector unique；selector/observed digest 一致 | `evidence/r8/lifecycle-summary.json` |
| A3-AC-02 | 全部 582+ evidence_sha256 重算相符；任一 mut → fail（L-M01/L-M11） | `evidence/r8/lifecycle-hash-recheck.json` |
| A3-AC-03 | 反模板門檻：distinct observed ≥70、distinct evidence files ≥50、任一 ref ≤60 份、kind 桶 ≤20、同 (kind,observed) ≤3；否則 fail | `evidence/r8/lifecycle-anti-template.json` |
| A3-AC-04 | 語意錯配 corpus：004/005/009/081/085 各自對應不同 criterion/observed（非相同模板）；fixture mutation 必 fail | `evidence/r8/lifecycle-semantic-corpus.json` |
| A3-AC-05 | checkrun current-only v2：exact-set 17（或 Main final）、enum 合法、無禁用 token、無歷史列 | `evidence/r8/checkrun-verification.json` |
| A3-AC-06 | live 每列 evidence_ref 存在且 sha 重算 match；`ok/status` 相符；external optional 有 optional 字樣且不 blocking | 同上 |
| A3-AC-07 | history 34/34 closure：disposition、superseded_by 無 dangling、archive_r7 sha 一致；r4 archive 未被改 | `evidence/r8/checkrun-history-verification.json` |
| A3-AC-08 | `verify_toolchain_install_adjudication.py` 讀 r4 archive 仍 PASS；live current 表改動不影響；archive tamper 必 fail | `evidence/r8/toolchain-adjudication-verification.json` |
| A3-AC-09 | docs truth：current docs 全含 R8 tokens；stale token 未標歷史必 fail；skills 無 legacy 路徑；歷史 header 完整 | `evidence/r8/docs-truth.json` |
| A3-AC-10 | readback v2 schema/invariants/asset digest/tag lock；negative timeline/asset/tag 必 fail；舊 v0.2.1/v0.2.2 readback 未修改 | `evidence/r8/readback-verification.json` |
| A3-AC-11 | manifest committed mode：tracked-only、hash_policy、gitattributes；CRLF→LF drift 必 fail；untracked 檔不污染 manifest | `evidence/r8/manifest-verification.json` |
| A3-AC-12 | receipt envelope binding、rebuild parity、secret scan 強化、external optional 分組、mutation 並行隔離全部通過 | `evidence/r8/a3-negative-results.json`、`evidence/r8/secret-scan.json`、`evidence/r8/external-optional.json` |

### 7.3 Verifier 接線與 evidence 路徑

- 新增／修改的 scripts（建議）：
  - `scripts/verify_lifecycle_v2.py`（新）
  - `scripts/lifecycle_eval_v2.py`（新，可併入 build_r8）
  - `scripts/verify_checkrun_contract.py`（新）
  - `scripts/verify_docs_truth.py`（新）
  - `scripts/verify_readback.py`（新，或併入 verify_release）
  - `scripts/build_r8_lifecycle.py`（新，或由主 build_r8_evidence 呼叫）
  - `scripts/verify_toolchain_install_adjudication.py`（改 1 行 path）
  - `scripts/verify_release.py`（checks 由 error 推導）
  - `scripts/secret_scan.py`（deny-file/coverage）
  - `scripts/build_delivery_manifest.py`（--mode committed + meta）
  - `tests/test_toolchain_install_adjudication.py`（fixture path）
- 新 schemas：`contracts/domain/lifecycle-evidence.schema.json`、`contracts/domain/release-readback.schema.json`、`contracts/domain/checkrun-contract.schema.json`（若 A4 已有等價 schema，Main 合併）。
- 新 tables：`AMBP/r8/lifecycle-criteria.tsv`、`AMBP/r8/checkrun-contract-history.tsv`、`AMBP/r8/checkrun-contract-required.tsv`、`verification/TAG-LOCK.json`、`evidence/r8/readback-anomalies.json`。
- Evidence root：`evidence/r8/`（R8 新）、`evidence/loop/r8/`（loop receipts）、`evidence/release-v0.3.0/`（若 Main 在此 release）。
- Aggregate gate：`scripts/verify_full_landing.py` 新增呼叫 `verify_lifecycle_v2`、`verify_checkrun_contract`、`verify_docs_truth`、`verify_readback`（或 Main 建立 `scripts/verify_r8_governance.py` 彙整）；`verify_full_landing` 的 `checks.current_truth` 增加 `lifecycle_v2`, `checkrun_truth`, `docs_truth` 三個 bool；任何 false → `ok=false`。
- `AMBP/sources.json` → 真 compiler 0.5.0/pa-ases 0.1.0 重編 → `AMBP/bundle/`；同步 `AMBP/r8/requirement-coverage.tsv`、`acceptance-cases.tsv`、`AMBP/r8/semantic-audit.json`；bundle digest 進 docs truth token。
- `AMBP/machine/machine_summary.json` 的 R7 值（`cnpgp 0.2.2`、`aes 0.9.0`、`r7`）由 `build_ambp_r8.py` 更新；R8 R8 provenance 用新 `AMBP/r8/*`，不改 r7 archive。

---

## 8. 施工順序（最小 diff、可回滾、不巨大重寫）

| 步驟 | 動作 | 檔案 | Exit oracle |
|---|---|---|---|
| S0 | 封存 r7 快照：複製 `evidence/lifecycle/` 100 檔、`AMBP/current/lifecycle.tsv`、`AMBP/machine/checkrun_contract.tsv` 到 `AMBP/archive/r7-metadata-2026.12.22/…`（不覆寫任何 r4/r5/r6 archive） | 新 archive 目錄 | 100+2 檔 byte-identical 於複製前；r4/r5/r6 archive hash 未變 |
| S1 | 建 `AMBP/r8/lifecycle-criteria.tsv`（100 列，Main/施工者依 §3.3.3 填 explicit selector）＋ `scripts/lifecycle_eval_v2.py`／`build_r8_lifecycle.py` → 重建 `evidence/lifecycle/*.json`（v2）＋ `evidence/r8/lifecycle-bindings.json` | criteria TSV、builder、100 receipts、binding | `verify_lifecycle_v2.py` 綠（含重算 hash、anti-template）；L-M01..L-M12 全部 fail 如預期 |
| S2 | 重寫 `AMBP/machine/checkrun_contract.tsv` current-only（§4.2.3）＋ `AMBP/r8/checkrun-contract-history.tsv`（34 列）＋ `required.tsv`；新增 `verify_checkrun_contract.py`；patch `verify_toolchain_install_adjudication.py` + test fixture | 2 TSV + 1 verifier + 2 patch | `verify_checkrun_contract` 綠；adjudication verifier 對 r4 archive 仍綠；C-M01..C-M10 全 fail 如預期 |
| S3 | Docs/skills：加 `docs/CURRENT-TRUTH-INDEX.md` + `verify_docs_truth.py`；修 `RELEASE-v0.2.1.md`／`CLOSEOUT-v0.2.1` 兩處＋amendment；歷史 docs header；patch 7 個 SKILL.md refs；Main 以 R8 truth 重寫 README/AGENTS/HANDOFF/GOAL/PLAN/TASKS/AMBP README/MASTER-BLUEPRINT/docs PLUGIN-INSTALL | 1 index + 1 verifier + docs/skills patches | `verify_docs_truth` 綠；D-M01..D-M06 全 fail 如預期 |
| S4 | Readback：新增 `contracts/domain/release-readback.schema.json`、`verify_readback.py`、`verification/TAG-LOCK.json`、`evidence/r8/readback-anomalies.json`；R8 release 階段產生 v2 readback；不動舊 readback | schema + verifier + lock + anomalies | D-M07..D-M10 全 fail 如預期；R8 readback（Main 有網時）驗證綠 |
| S5 | `verify_release.py` derived checks；`secret_scan.py` 強化；`build_delivery_manifest.py` committed mode；跑 manifest/release/secret negative tests | 3 scripts patches | 改 version 使 `checks.version_and_status=false`、fake secret 被抓、CRLF drift fail、manifest tracked-only 綠 |
| S6 | A3 negative/mutation suite（L/C/D 33 cases）＋A4 並行隔離；更新 `verify_full_landing.py` 接線；重跑全部 pytest/verifiers/render/QA；更新 R8 AMBP `sources.json`（新 req/case/DAG）→真 compiler 重編 bundle →同步 docs tokens/evidence | `tests/test_r8_a3_*.py`、`scripts/run_r8_mutations.py`（A4）、bundle | 全部綠；`verify_full_landing` R8 status、0 errors；R-A1..R-D2 全部 `CLOSED_R8`；無 open core gap |
| S7 | 重建 manifest、release 流程、push、fresh remote readback、v0.3.0（若 Main 決定）｜**不動** v0.1.0/v0.2.0/v0.2.1/v0.2.2 tags/Releases/assets | dist/plugin-dist/DELIVERY-MANIFEST/evidence/release-v0.3.0 | remote readback v2 驗證；歷史 tags 未變；secret scan 0；工作樹 clean |

**明確不可做（Do-not-touch）**：

- 不改 `AMBP/archive/**` 內 r4/r5/r6 任何 bytes；不改 `AMBP/archive/r4-metadata...`（只讀）。
- 不改 `v0.1.0`／`v0.2.0`／`v0.2.1`／`v0.2.2` tags、GitHub Releases、已上傳 assets、`dist/*` 歷史 bytes。
- 不修改 `evidence/release-v0.2.1/*`、`evidence/release-v0.2.2/*` 舊 readback；只在新的 R8 evidence 記錄 anomaly。
- 不改 `scripts/build_ambp_r7.py`／`build_r6.py` 等歷史 builder；R8 只在新 builder 施工。
- 不建立第二 scheduler/daemon/task store/DB、第四 plugin、不修改 AES/CKRS/PA upstream。
- 不把 `dc`/`DEFER`/`candidate`/`PLANNED`/`缺件` 留在 R8 core scope；external optional 只標 optional nonblocking。

**回滾**：任何一步 fail → revert 該 commit（main 上 additive），保留失敗 raw 於 `evidence/loop/r8/`；r7 快照在 `AMBP/archive/r7-metadata-2026.12.22/` 可整組還原；r4–r6 archive 與 tags 從未被改。

---

## 9. 風險、停止條件、UNVERIFIED、協調

### 9.1 風險

1. **修改 `verify_toolchain_install_adjudication.py` 的 path** 需同步 `tests/test_toolchain_install_adjudication.py`（`clone_minimal_repo` 的檔案清單 L41、`test_checkrun_gate_rows_are_required` L145–L152）。若只改 verifier 不改 test，pytest 會 fail，因此兩者必須同一 commit。
2. **`checkrun_contract.tsv` 欄位新增**：目前只有 Python `DictReader` 式讀取（`read_tsv`）；column 增加不破壞舊 parser；但若 A4 或其他 lane 以「4 欄 exact」驗，需要先對齊（提案：required 表與 live 表 column set 由 `verify_checkrun_contract` 定義為 11 欄）。
3. **Lifecycle v2 100 列 selector 需真實內容**：若只把舊 refs 包一層 selector，anti-template 與 observed 檢查會 fail；Main/施工者需依 §3.3.3 逐域填實。這是本 lane 最大工作量，不能以模板替代。
4. **Readback v2**：lane 無法上網，fresh GitHub API readback 只能在 Main 有授權網路時執行；舊 readback 的 created>published 屬歷史 raw，不可用新 schema 覆寫。
5. **Secret scan 擴大掃 `dist/plugin-dist`**：會把大量既有文字成員納入（可能增加 scan 時間但應仍 < 數秒至數十秒）；zip 為 binary 需 skip 並列 reason；不得為降 skipped 數字而放寬 skip 規則。
6. **EOL**：不可批量正規化 2,949 個歷史文字檔（會使 manifest 全數失效且巨大 diff）；只對 R8 新檔要求 LF，並在 manifest verifier 保護 `-text`。
7. **歷史文件 amendment**：`RELEASE-v0.2.1.md` 改文字不會改 tag/Release/assets（後者不在 git tree 的 tag commit 上重建），但 README 的「歷史 Release」說明應標明 main 文件曾 amendment、v0.2.1 tag 內容不變。

### 9.2 停止條件（沿用 GOAL-CARD，本 lane 補充）

- 若 R8 criteria 100 列無法在 Main 的 WP/案例完成前填實，不得用 template 收尾 → maintain `FAIL_CLOSED`。
- 若 `verify_toolchain_install_adjudication` 的 archive snapshot 被改動或缺失 → stop，不得把 live 表切回 old rows 以求綠。
- 若 remote readback 不可得或 tag/release 不一致 → 不得新建 release/tag 或在文件宣稱 readback verified；`UNVERIFIED`。
- 若 Owner 的 external optional 裁決與某些文件（正式資格路徑）有衝突 → 以 Owner 當前 R8 指令為準，記 optional nonblocking，不列 HOLD。

### 9.3 本 lane 的 UNVERIFIED 清單

- Fresh GitHub API/release/tag/ruleset readback：**UNVERIFIED**（sandbox DNS 無法解析 github.com；`urllib` getaddrinfo failed、`git ls-remote` could not resolve host）。本報告只引用 repo 內 readback receipts 並指出 schema/時戳問題。
- Full `pytest`、`verify_full_landing`、render/QA/GUT 重跑：**NOT_RUN by lane**（Main 在 R8 執行；本報告不自宣稱 PASS）。
- `AES 0.11.0 / AMBP r12 / CKRS 0.6.0 explicit / Compiler 0.5.0 / pa-ases 0.1.0 / FDE 0.4.0` 的 doctor/compile readback：以 R8 GOAL-CARD 記載為準；本 lane 未重跑（Main L0 已有 baseline，本報告不重複宣稱）。
- 所有 `DESIGN_ONLY` 的 schema/verifier 尚未存在，於 R8 實作後才有 PASS。

### 9.4 與其他 lane 的介面

- **A1（acceptance/traceability）**：由其決定最終 requirement/case/DAG 編號；本 lane 的 A3-REQ-01..10／A3-AC-01..12 應原樣納入；`AMBP/r8/requirement-coverage.tsv` 需把 A3 的 case 與 WP 綁定。A1 的 scope-convergence 設計要包含本 lane 的 checkrun optional 分類與 lifecycle v2 closure。
- **A2（provider/capability）**：`checkrun` 的 toolchain-install 歷史映射要用到其 `evidence/toolchain-install/result.json` 與 capability registry；不要把 3 DEFER／license coverage 寫成 PASS。`evidence/r8/provider-sbb.json` 由 A2/Main 提供。
- **A4（adversarial verification）**：本 lane 的 L/C/D mutations 可被 A4 的總 mutation runner 收納；A4 的 secret scan/parallel-isolation 設計要與 §5.2.7/§6 L8 對齊；A4 如定義 `verify_release.checks` 派生 known failure codes，請與 §5.2.6 一致。
- **Main**：唯一 canonical writer；所有 patch/新檔由 Main 落實；本 lane 只提供設計與 locator。

---

## 10. 附錄：可重現的唯讀檢查（摘要）

以下皆為 read-only；完整輸出未落檔（本 lane 只寫本報告）。

```powershell
# 1) lifecycle 模板／refs／hash（Python 唯讀）
@'
import json,glob,collections,re,hashlib
recs=[(f,json.load(open(f,encoding="utf-8"))) for f in sorted(glob.glob("evidence/lifecycle/*.json"))]
suf=collections.Counter(d["check"]["detail"].split(": ",1)[1] for f,d in recs)
sr=collections.Counter(tuple(sorted(d["check"]["specific_refs"])) for f,d in recs)
stale=[]; total=0
for f,d in recs:
    for ref,h in d["evidence_sha256"].items():
        total+=1
        if hashlib.sha256(open(ref,"rb").read()).hexdigest()!=h: stale.append((d["lifecycle_id"],ref))
print(len(recs), len(suf), suf.most_common(3), sr.most_common(1), total, len(stale))
'@ | python -
# 觀察：100 100 / 8 模板 / 45 共用 / 582 entries / 21 stale entries in 16 receipts

# 2) checkrun 世代統計（Python csv）
@'
import csv,collections
rows=list(csv.DictReader(open("AMBP/machine/checkrun_contract.tsv",encoding="utf-8"),delimiter="\t"))
b=lambda r: "r7" if r["required_check"].startswith("cnpgp-r7-") else "r6" if r["required_check"].startswith("cnpgp-r6-") else "r5" if r["required_check"].startswith("cnpgp-r5-") else "r4"
print(len(rows), collections.Counter(b(r) for r in rows), sum(1 for r in rows if not r["current_status"].startswith("PASS_")))
'@ | python -
# 觀察：34 {'r4':15,'r5':9,'r6':5,'r7':5'} 22 non-PASS

# 3) EOL
git ls-files --eol | Group-Object { ($_ -split '\s+')[1..2] -join ' ' } | Sort-Object Count -Descending | Select-Object Count,Name
# 觀察：1833 i/crlf w/crlf；1113 i/lf w/lf；3 i/mixed；binary 465

# 4) 版本／時戳
git show 08bf5a7:evidence/release-v0.2.1/ambp-verification.json | Select-String 'status|kind'
# 觀察：CNPGP_FULL_LANDING_VERIFICATION / CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7
# evidence/release-v0.2.1/github-release.json: release.created_at 00:57:29Z > release.published_at 00:30:53Z
```

**Lane A3 完成。** 本檔為 `DESIGN_ONLY / TEST_ENV_ONLY`；無 canonical／代碼變更、無 commit/push、無憑證讀取。Main 可依 §3–§8 直接施工；所有新 gate 需在 R8 真跑後才可標 PASS。
