# CNPGP v0.2.1 — AES 全棧 LOOP 稽核與修補報告（2026-12-22）

- **稽核對象：** `CNPGP v0.2.1`（`MAIN_PRIMARY_RELEASED_V0_2_1`；release commit `cf42873…`；tag `v0.2.1`）+ AMBP `2026.12.22-r7`。
- **基準透鏡：** 《CNPGP x AES_全域升級藍圖》為主；整合《CNPGP v0.2.0 全域升級落地鑑定報告》全部問題／建議／缺口與《CNPGP 藍圖外部工具整合_討論》；以用戶現況、原始意圖、設計原意、需求、目標為最高前提。
- **工具鏈：** AES `0.9.0` / AMBP `2026.12.21-r10`（plugin `aes` 0.10.0，`version`/`doctor` 已實跑）、AES-CKRS plugin `0.7.0`（repo 綁定 tree 0.6.0 對應）、PA-ASES Blueprint Compiler `0.4.0`（實跑 `python -m pa_ases compile` 重編 AMBP r7）、FDE Stack `0.2.0`。
- **Claim ceiling：** `TEST_ENV_ONLY_LOCAL_STRUCTURAL` / `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`；`formal_qualification=false`、`host_authenticity_verified=false`。不宣稱 host attestation、J5、Steam/store、人類偏好或 OSS 授權。
- **Orchestration：** Goal + PLAN + TASKS + JIT 動態 DAG；4 個唯讀子代理並行稽核 lane（A 需求覆蓋、B 工具選型防降級、C 破壞性負向驗證、D 漂移/不可變）；Main 唯一 canonical writer。AES M1 控制收據：`evidence/loops/2026-12-22-aes-fullstack-loop-v021/`（`goal-binding`、`plan-revision-1`、`activation`、`ticket`、`grant`、`verify-grant ALLOW`、`wrong-scope DENY`、`result`）。

## 一、最終裁決

`V021_AUDIT_REPAIRED_WITH_RECORDED_RESIDUALS`

- v0.2.1 r7 的核心施工（真編譯、75 條真命令 QA、雙美術真實 render/audio、per-WP AES E2E 9/9、100 lifecycle receipts、40/40 gameplay）經重跑 **全部 verifier / pytest 90 passed / Node 5/5+7/7 PASS**。
- 但本輪跨文件稽核發現 **多項現況真理漂移與能力層缺口**（見下表）。已修補可安全落地者；不能以虛假 PASS 修補者**明列為 OPEN BLOCKING／RECORDED RESIDUAL**，不降級掩蓋。

## 二、Findings 與處置

### 已修補（Main 直接施工，重跑驗證通過）

| ID | 嚴重度 | 發現 | 修補 |
|---|---|---|---|
| D1 | P0 | `AMBP/MASTER-BLUEPRINT.md` 寫 r6 舊 digest `e14fa245…`、降級門檻 75/65/70、只列 R45–R57、重複 addendum ×5、稱 r7 不是 release、引用 r6 授權/handoff | 重寫為 r7 當前真況：新 digest、R01–R63、85/75/80、v0.2.1、單一 addendum、正確授權/回檔 |
| D2 | P1 | `AMBP/sources.json` 仍含 stale 現況字串（SBB「PLANNED runtime」、Windforge「候選只完成契約」、R22 舊 pin 自稱最新、DAG T-U05..09 `(future implementation)`、2 條過時 non_goals、Godot profile 未安裝字樣、hosts 仍 AES 0.6.0/Compiler 0.3.5/CKRS 0.5.1） | 修正 sources 文本，以真 Compiler 0.4.0 重編 `AMBP/bundle/`；digest `141aac46…` → `393f3241…`；同步 README/AGENTS/HANDOFF/GOAL/verification 的現行 digest，並在 RELEASE-v0.2.1.md 加 post-release amendment 註記（tag/Release 資產不變） |
| D3 | P1 | `AMBP/README.md` 仍寫舊狀態 `CNPGP_FULL_LANDING_VERIFIED_LOCAL`、舊 digest、R6 授權/handoff/acceptance | 重寫為 r7 / v0.2.1 唯一入口 |
| D4 | P1 | main 上 `dist/cnpgp-0.2.0-*` 3 個歷史 dist 檔案內容與 `v0.2.0` tag/Release 不一致（被後續 commit 覆寫：full 21,870,000→68,804,174 bytes 等） | 由 `git show v0.2.0:<path>` 還原原始 bytes（full 21,870,000 / plugin 1,023,318 / wheel 45,944），恢復歷史 immutable 主張 |
| D5 | P1 | `AMBP/machine/machine_summary.json` 仍 `open_cr=CR-01..31`、`pa_product_hold=true`、`cnpgp=0.2.0`、Godot profile `SELECTED_NOT_QUALIFIED, lock=null` | 更新為 `open_cr=[]`（原 CR 清單移 `historical_open_cr_provenance`）、`cnpgp=0.2.1`、r7/v0.2.1 授權註記、Godot active local-smoke state |
| D6 | P1 | `AMBP/OIRP-ATOMS.jsonl` 仍有多個 current HOLD/OPEN/CANDIDATE 狀態字串 | 狀態改 `RESOLVED_PROVENANCE_R7`，原值保留 `historical_status` 欄位 |
| D7 | P1 | `AMBP/r7/requirement-coverage.tsv` 的 atom_ids 與 `OIRP-ATOMS.jsonl` 真實映射不一致（R01–R21 被硬派到無關 atom） | 由 OIRP atoms `mapped_requirements` 重建 atom_ids；R01–R21 無 atom 映射者標 `NO_OIRP_ATOM_PRE_R4_HISTORICAL`（現有 42/63 requirements 有真實 OIRP atom 映射） |
| D8 | P2 | `AMBP/r7/semantic-audit.json` `input_latency_ms_mean=0.28` 與 raw 證據 0.178/0.212 不符 | 改為 0.195（兩 profile mean 的平均）並加 basis 欄位引 `evidence/repair-r7-2026-12-22/audio-cue-sync.json` |
| D9 | P2 | `AMBP/r7/unattended-policy.json` kind 仍 `CNPGP_R6_*`、`owner_decision_request` 指 r6；`governance-budget.json`、`tool-coverage.json` kind 仍 R6 | 改為 R7 kind 與 `AMBP/r7/owner-decision-request.json` |
| D10 | P1 | 《外部工具整合討論》GPCR 23 能力目錄 / capability-level registry / coverage / Reuse-Adapt-Build dispositions / 10 gates 全數未落地（Lane B 阻塞） | 新增 `stack/capability-registry.json`（23 capabilities、17-domain 對應、REUSE 4／ADAPT 16／DEFER 3、evidence_refs 全部存在）、`contracts/domain/capability-registry.schema.json`、`scripts/verify_capability_registry.py`、`tests/test_capability_registry.py`（7 tests，含 missing cap／DEFER 無 reactivation／current-scope 降級／假 provider／缺證據／BUILD_DELTA 無理由負測）、`evidence/capability-registry/verification.json`；10 RFCC gates 9/10 PASS（license coverage 63.64% 誠實記為 gap） |
| D11 | P1 | lock provider id 與 provider-registry id 6+ 別名無機械對應（Lane B） | 新增 `stack/provider-identity-crosswalk.json` 建立 canonical crosswalk（7 mappings + 9 exact + 1 internal，覆蓋 17 個 lock providers），capability verifier 據此計算 provider traceability / license coverage |

### 已重跑驗證（未變更、皆 PASS）

- pytest：`90 passed`（原 83 + capability registry 7）；`evidence/loops/2026-12-22-aes-fullstack-loop-v021/post-repair/pytest.txt`。
- Node R1 `5/5`、R2 `7/7`；`verify_full_landing.py`（`CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7`, errors=[]）；`ambp_full_landing_guard.py`（STRUCTURAL_PASS_ONLY）；`verify_ambp_upgrade.py`、`verify_fullstack.py`、`verify_toolchain_install_adjudication.py`、`cnpgp_domain_guard.py`（STRUCTURAL_OK_NOT_FORMAL）、`verify_capability_registry.py`（STRUCTURAL_OK, gates 9/10）、`verify_release.py`（RELEASE_VERIFIED_LOCAL_STRUCTURAL）；secret scan 0 findings。

### 已記錄、未在本輪關閉的殘留（OPEN BLOCKING／RECORDED RESIDUAL；不得對外宣稱已完成）

| ID | 嚴重度 | 殘留 | 為何尚未修補 |
|---|---|---|---|
| R-A1 | P0 | `AMBP/current/upgrade-cases.tsv` 33 個 U-T 全標 `PASS_LOCAL_FULL_LANDING`，但唯一 evidence_ref 為 `evidence/windforge/qa/execution-records.json`（僅 60 Q + 15 HG，無任何 U-T 命令 raw）；`AMBP/r7/acceptance-cases.tsv` 的 33 U-T 為 `HISTORICAL_BASELINE_NOT_R7_EXECUTION`（含 NOT_RUN/HOLD/PARTIAL） | 需為 33 個 U-T 逐條執行並保存真實 raw/exit/hash；不得以模板或 summary 檔冒充。標 OPEN_BLOCKING |
| R-A2 | P0 | 63 列 requirement-coverage 的 r7_case_ids/task_ids 仍高度模板化（R01–R21 仍共用同一 r7 case/task；僅 9/56 DAG task 被引用）；52/83 acceptance oracle 文字與 sources expected 不同 | 本輪已修正 atom_ids 為真實 OIRP 映射；case/task 級追溯與 oracle 對齊需重新生成（會連動 sources/acceptance/verifier），留待下一輪 |
| R-A3 | P1 | `AMBP/r7/acceptance-cases.tsv` 83 列中 64 列仍 `HISTORICAL_BASELINE_NOT_R7_EXECUTION`，只有 19 列為 r7 重驗；對外解讀不得稱 83/83 已在 r7 執行 | 需補跑或明示分母 |
| R-B1 | P1 | 9 個 `evidence/sbb-runtime/decisions/*.json` 只符合寬鬆 AMBP gate schema，**不符合** `contracts/domain/acquisition-decision.schema.json`；`provider_state="Qualified"` 與 registry 0 Qualified 衝突；部分 digest/rights_ref 非 lock provider 對應 | 需重寫 decisions 對齊 domain schema + 誠實 provider state（local verified ≠ Qualified）並重跑 SBB verifier；本輪未動 evidence 避免破壞既有 r7 收據鏈 |
| R-B2 | P1 | `stack/provider-registry.json`（267）與 `stack/toolchain.lock.json`（17）不符合 `contracts/domain/provider.schema.json`（camelCase vs snake_case / 缺 capability_ids），schema 從未被當 validator | 需資料模型遷移或 schema 版本化；本輪以 capability registry + crosswalk 補能力層，未改既有 267 投影 |
| R-B3 | P1 | capability registry 10 gates 中 `license_coverage` = 63.64%（`aes-pa-ases`、`blender-python`、`git`、`python` 在 lock/registry 無明確 license 欄位）；3 capabilities（`terrain.generate`、`physics.simulate`、`navigation.solve`）DEFER（nonblocking，已錄 reactivation_condition）；provider-registry 矩陣 72 個正規化重名未建 canonical supersedes | 需授權/lock 補登與 provider 身分正規化 |
| R-C1 | P2 | 100 lifecycle receipts 機械可驗（582 hash 全符）但內容模板化（check.detail 去前綴後僅 8 種模板、45 份共用同 3 refs、100 份只引 44 檔） | 需逐項更具體證據 |
| R-D1 | P1 | `AMBP/machine/checkrun_contract.tsv` 仍有舊 `NOT_RUN/HOLD` 列（TG-INSTALL/offscreen render/dual art 等）未標歷史 | 需清理或加歷史標記（避與 r7 remaining_holds=[] 衝突） |
| R-D2 | P2 | `RELEASE-v0.2.1.md`/`CLOSEOUT` 對 `ambp-verification.json`/`fullstack-verification.json` 的舊狀態文字與實際檔（皆為 r7 FULL_LANDING JSON）不一致；GitHub Release `created_at` 晚於 `published_at` 約 26 分鐘；skills/* 仍引 legacy acceptance/evidence 路徑；`AMBP/machine/checkrun_contract.tsv` 旧 rows | 文件性殘留，明列於 findings.json，不影響 local 功能但不得引用為正式證據 |

## 三、已驗證通過（非缺陷）

- exact-set：63 requirements / 83 acceptance / 56 DAG / 24 OIRP atoms；current overlay 100 lifecycle / 33 U-T / 60 PDQS / 15 HG 逐列存在；requirement-coverage 139/139 refs、acceptance 83/83 refs 皆存在。
- 75 條 QA execution records 的 command/raw SHA 全部一致（Lane C：75/75）；591 個 evidence_sha256 一致；reviewer-A 86.99、reviewer-B 85.62、conservative 85.20（domain min 82、critical min 84、HG 15/15）且皆綁 subject/build digest `89a6e7d6…` / `012bff9b…`。
- 2 個 art profile 各 24 rendered frames（1280×720，ANGLE GPU draw_calls_max 271，WASAPI audio driver，audio sync skew 0，input latency 0.178/0.212ms）。
- 歷史：`v0.1.0`、`v0.2.0`、`v0.2.1` tag object/peeled commit 與文件一致；`AMBP/archive/` r4/r5/r6 在；`dist/*0.1.0*` 與 tag 相同（D4 已還原 0.2.0）。
- 交付 EXE 實體 105,157,232 bytes / SHA `41776b6b…127aa` 與 `evidence/acceptance-v0.2.1/*` 一致；DELIVERY-MANIFEST 重建後 self-digest 與全 2,9xx 檔一致。

## 四、產物與收據索引

- 本報告 + `findings.json`（機器可讀）。
- `evidence/loops/2026-12-22-aes-fullstack-loop-v021/`：inputs (goal-card / plan / lanes)、AES M1 receipts（`aes-raw/`、`aes-wp/`、`state.db`、`summary.json`）、`baseline/`（修補前）、`post-repair/`（修補後）、`audit-lanes.json`。
- `stack/capability-registry.json`、`stack/provider-identity-crosswalk.json`、`contracts/domain/capability-registry.schema.json`、`scripts/verify_capability_registry.py`、`tests/test_capability_registry.py`、`evidence/capability-registry/verification.json`。
- `scripts/r7_postrelease_truth_repair.py`（sources 修正 + 真編譯 + docs digest 同步）。
- `scripts/aes_loop_audit_v021.py`、`scripts/aes_loop_step.py`、`scripts/aes_loop_wp.py`（AES M1 收據 wrapper）。

## 五、v0.2.1 tag/Release 不可變

`v0.2.1` tag（peeled `cf42873…`）、GitHub Release 6 assets 不重寫。本輪全部為 main 上的 post-release 修補 commit；v0.2.1 發布說明已加 amendment 註記說明 main 現行 AMBP r7 bundle digest 為重編後 `393f3241…`。
