# CNPGP R8 A2 — SBB / Provider / Capability 深度稽核與全量修補設計

- **Lane**：R8A2（SBB / provider / capability）
- **Workspace**：`C:\Projects\Agent_Workspace\CNPGP_Workspace`
- **Baseline**：CY2026-12-23 本輪 R8 起始工作樹；`AMBP/r7`、`stack/*`、`evidence/sbb-runtime/*` 現況
- **本次權限**：唯讀調查；唯一寫入本檔；未修改 canonical、未 commit/push、未讀取憑證
- **Design 狀態**：本檔內所有新 schema、runtime API、migration、oracle 均為 `DESIGN_ONLY / NOT_RUN`；不是已施工收據
- **Claim ceiling**：`TEST_ENV_ONLY_LOCAL_STRUCTURAL`；不得以本設計宣稱正式 provider qualification、host attestation、PA-ASES J5 或外部獨立驗收

---

## 一、總裁決

`R-B1 / R-B2 / R-B3` 三項全數 **CONFIRMED OPEN**，且不是單純「欄位缺席」，而是四個核心模型互相矛盾：

1. `contracts/domain/acquisition-decision.schema.json` 與 `AMBP/r7/contracts/sbb-acquisition-gate.schema.json` 是兩套不同的 SBB decision 契約；現行 9 份 `evidence/sbb-runtime/decisions/*.json` 只符合後者，逐份不符合前者，且 `verify_full_landing.py` 只呼叫 legacy validator。
2. `contracts/domain/provider.schema.json` 是「單一 provider record」schema，但 `stack/provider-registry.json` 是 267 筆 envelope、`stack/toolchain.lock.json` 是 17 筆 camelCase lock；兩個檔案在頂層就 fail schema；registry 逐筆亦全部缺 `schema_version / capability_ids / profile / state`，lock 逐筆缺 snake_case 對應欄位。
3. `provider_state="Qualified"` 在 9/9 decisions 被寫死，但 registry `counts.qualified=0`、全部 267 provider `qualification_status=NOT_QUALIFIED`、lock `formalQualified=false`；這是狀態語意造假，不是證據升級。
4. capability registry 的 3 個 `DEFER`（`terrain.generate`、`physics.simulate`、`navigation.solve`）在程式中沒有 runtime 實作，只有 capability registry、verifier 與 tests 出現其名字；另 license coverage 為 63.64%（7/11），缺 `aes-pa-ases`、`blender-python`、`git`、`python` 四個 referenced provider。

**R8 關閉策略**：不重寫遊戲、不新增第四 runtime；以 v2 契約 + 可重現 migration + 3 個 deterministic native capability module + SBB decision/coverage 重建 + 嚴格 schema/mutation oracle 關閉 R-B1/B2/B3。最終 23/23 capabilities 均為 `CURRENT_LOCAL_SCOPE` 且 `REUSE/ADAPT/BUILD_DELTA`，`DEFER=0`、`NA=0`、required consumption set license coverage 100%。

---

## 二、現況量測（唯讀實際結果）

| 對象 | 實際結果 | 定位 |
|---|---|---|
| capability registry | 23 capabilities：`ADAPT=16`、`REUSE=4`、`DEFER=3`；`CURRENT_LOCAL_SCOPE=20`、`DEFERRED_FUTURE_SCOPE=3` | `stack/capability-registry.json:26-236` |
| capability schema 驗證 | 23/23 通過（0 errors） | `stack/capability-registry.json` vs `contracts/domain/capability-registry.schema.json` |
| capability verifier 現況 | `ok=true`、`status=CAPABILITY_REGISTRY_STRUCTURAL_OK`、RFCC gates `9/10`、`license_coverage=false`、`63.64%` | `scripts/verify_capability_registry.py:157-201`；fresh `validate('.')` |
| provider registry | 267 providers；`minimum_state`：`Named=255`、`Selected=12`；`qualification_status=NOT_QUALIFIED` 267/267；`license` 267/267 為 `null`；`capability_ids` 0/267 | `stack/provider-registry.json:2-7,40-6272` |
| provider schema 對 registry | 頂層 15 個 schema errors；逐 provider record 全數不符（缺 `capability_ids/profile/state` 等，且 `additionalProperties:false` 拒絕既有欄位） | `contracts/domain/provider.schema.json:5-52,81` |
| toolchain lock | 17 providers；欄位為 `id / capabilities / qualificationState / schemaDigest / formalQualified` 等 camelCase；頂層無 `schema_version`；逐筆不符合 provider schema | `stack/toolchain.lock.json:1-42,43-559` |
| lock 缺少的本輪必要 provider | `aes-pa-ases`、`aes-ckrs`、`python`、`git` 均無 lock record；`blender-python` 僅以 alias 指向 lock `blender` | `stack/toolchain.lock.json` provider ids；`stack/provider-identity-crosswalk.json:8-14,20` |
| SBB decisions | 9 份 `F02..F10`；每份對 `acquisition-decision.schema.json` 有 15 個 jsonschema errors；9/9 `provider_state="Qualified"`；6 個 unique provider（只有 `godot`、`godot-agent-kit` 為 registry Selected，其餘 4 個為 Named） | `evidence/sbb-runtime/decisions/F02..F10.json` |
| SBB coverage | `ok=true`、`checked=9/9`、`status=SBB_RUNTIME_VERIFIED_LOCAL`；但只由 legacy validator 產生，未驗 domain schema | `evidence/sbb-runtime/coverage.json:1-9` |
| toolchain adjudication verifier | fresh `validate('.')`：`ok=true`、46 tools、12/12 Selected covered、0 actual install；只證明 Selected 有 install/attempt 對應，不證明 schema/provider/capability/license | `scripts/verify_toolchain_install_adjudication.py:135-392` |
| normalized duplicate | `provider-matrix.tsv` 346 rows；exact tool unique 278；本檔以 verifier 同款 regex 正規化得 267 unique、`346-267=79` duplicate excess。R7 報告曾記 72；現行資料以本量測為準，需凍結公式並重建 canonical map | `AMBP/upgrade/provider-matrix.tsv:1-347`；`scripts/verify_capability_registry.py:118-125` |
| 3 DEFER capability runtime | 程式碼搜尋 `terrain/heightfield/physics/navmesh/pathfind/astar` 僅命中 capability registry、verifier、tests；無 runtime 實作 | `scripts/verify_capability_registry.py:19-26`；`tests/test_capability_registry.py:37-65` |

---

## 三、R-B1 精確診斷：SBB decisions 假合規、狀態與 digest drift

### 3.1 契約衝突（根因）

- Domain schema 要求 17 個必填欄位，`additionalProperties:false`：
  `schema_version / decision_id / state / depth / scope_ref / capability / profile / input_digest / technology_state / sbb_maturity / rights_license / decision_reason / selected_candidate / rejected_candidates / evidence_refs / expires_at / rollback_ref`
  （`contracts/domain/acquisition-decision.schema.json:5-59,80`）。
- 現行 decisions 使用另一組 legacy 欄位：`decision / research_depth / candidates / selected / rights / provider_state / created_at / decided_by / work_package_id / requirement_refs`。
  因此每份 F02..F10 對 domain schema 都是 **缺 14 個必填欄位 + additionalProperties 拒絕 legacy 欄位 = 15 errors**。
- 同一 repo 還存在另一份寬鬆 schema：`AMBP/r7/contracts/sbb-acquisition-gate.schema.json:3-50`，它把 `additionalProperties` 設為 `true`，只列 4 個 enum 與少數 required，且 required 甚至不含 `expires_at / claim_scope / formal_qualification_claimed`。兩份 schema 同時名為 SBB/acquisition 契約，沒有 canonical/deprecated 標記。
- 實際 gate 只走 legacy：`scripts/verify_full_landing.py:366-377` 讀 9 份 decisions，呼叫 `src/cnpgp/full_landing.py:157-267` 的 `validate_acquisition_decision()`；該函式只認 legacy 欄位，與 domain schema 無關。`evidence/sbb-runtime/coverage.json` 因此可在 9/9 schema fail 下寫 `ok=true`。

### 3.2 `provider_state="Qualified"` 與證據真相矛盾

- 9/9 decisions 的 `provider_state` 都是 `Qualified`（例如 `F02.json:13`、`F07.json:13`）。
- 但 provider registry 全域 `qualified=0`（`stack/provider-registry.json:5`），全部 267 筆 `qualification_status="NOT_QUALIFIED"`；lock 全部 `formalQualified=false`（例如 `stack/toolchain.lock.json:56`）。
- 根因在 legacy validator `src/cnpgp/full_landing.py:250-252`：`Reuse`/`Adapt` 要求 `provider_state in ("Qualified","Active")`，而 builder `scripts/full_landing_runtime.py:153` 直接寫死 `"provider_state": "Qualified"`。這形成「不造假狀態就過不了 legacy gate」的反向誘因。
- 同一問題亦反映在 schema 狀態模型：domain provider schema 的 `state` enum 只有 `Named/Selected/Qualified/Active`（`contracts/domain/provider.schema.json:31`），沒有 `Installed`/`LocalSmokeVerified`；但 `src/cnpgp/full_landing.py:31` 又把 `Installed` 放進 `PROVIDER_STATES`。兩者狀態機不一致。

### 3.3 digest / receipt 的具體漂移

| decision | selected provider | 目前 selected.digest 的實際來源 | 問題 |
|---|---|---|---|
| F02 | `aes-pa-ases` | `9d4d2081…` = 現行 `scripts/build_ambp_r5.py` 的 SHA-256；`scripts/build_ambp_r6.py` 已存在且 SHA-256 不同（`f278b25f…`） | `scripts/full_landing_runtime.py:50-55,68` 的 `_file_digest` 取「第一個存在的 preferred 檔」；digest 非 provider artifact，且已 stale |
| F03/F08/F09 | `python` | `b885b668…`；現行 `src/cnpgp/full_landing.py` SHA-256 為 `fffbc682…` | 決策引用舊版 verifier 檔 digest，且 python 無 lock record/receipt |
| F04/F06 | `godot` | digest 等於 lock `godot-editor` 的 digest `8c772841…` | registry provider_id 是 `godot`、lock id 是 `godot-editor`，靠 crosswalk 才對上；但 decision 未帶 canonical crosswalk 證據 |
| F05 | `godot-agent-kit` | digest 等於 lock `godot-agent-kit` | 這份是少數 digest 對得上 lock 的案例 |
| F07 | `aes-ckrs` | digest `845c87cd…` = `evidence/ambp-upgrade-r5/ckrs-v060-version.json` | 這是 JSON 收據 digest，不是 CKRS provider tree/binary digest；且 CKRS 無 lock record |
| F10 | `git` | digest `484b9452…` = `scripts/aes_per_wp.py` 的 SHA-256 | 用 CNPGP 腳本冒充 Git provider digest；Git 無 lock record、無專屬 smoke receipt |

共同 receipt 參考亦不精確：`scripts/full_landing_runtime.py:59-64` 對所有 WP 把 `rights_ref / smoke_receipt_ref / rollback_ref / qualification_evidence_ref` 全部指到 `evidence/toolchain-install/result.json`。該 receipt 的 `tools` 只有 16 個外部工具，沒有 `aes-pa-ases`、`aes-ckrs`、`python`、`git`；因此「receipt ref 存在」不等於「該 provider 有 smoke receipt」。

### 3.4 R-B1 修補方向（詳見第六節）

- 廢除現行 legacy shape 作為 gate 輸入；domain/acquisition v2 成為唯一 canonical。
- `LocalSmokeVerified` 與 `Qualified` 分離；local structural `Reuse/Adapt` 只要求 `LocalSmokeVerified + formal_qualified=false`，不再強迫寫 `Qualified`。
- decision 的 selected provider version/digest/license 直接由 canonical lock/provider record 複製，不從任意檔案 hash 猜。
- `aes-pa-ases / aes-ckrs / python / git` 各自新增真實 receipt 與 lock record；不能用 `toolchain-install/result.json` 冒充。
- 生成後先 schema validate，再寫 decision/coverage；`verify` 模式不得改寫 coverage。

---

## 四、R-B2 精確診斷：provider schema 不是 envelope、資料模型分裂

### 4.1 `provider.schema.json` 的套用層級錯誤

- `contracts/domain/provider.schema.json:21-52` 的 root 是單一 provider record，不是 registry envelope；required 包含 `schema_version/provider_id/capability_ids/profile/state/qualification_status/...`，且 line 81 `additionalProperties:false`。
- `stack/provider-registry.json` 的 root 是 `{counts, hard_gates, kind, limitations, local_runtime_overlay, providers, qualification_rule, schema_version, source_matrix, state_definition, status}`（`stack/provider-registry.json:1-40`）；直接套 schema 產生 15 errors（缺 required record 欄位並拒絕 envelope 欄位）。
- 即使把 schema 套到 `providers[]` 逐筆：全部 267 筆缺 `schema_version`、`capability_ids`、`profile`、`state`，而實際只有 `minimum_state`、`profile_hint`、`display_name`、`disposition`、`layer` 等；全部 fail。registry 中無一筆有 `capability_ids`。
- `stack/toolchain.lock.json` 是另一套 camelCase envelope：root 有 `schemaVersion`（line 557）、`formalAdmission`（line 34）、`providers`（line 42），逐筆為 `id / capabilities / qualificationState / schemaDigest / formalQualified`，不是 schema 期望的 `provider_id / capability_ids / state / schema_digest / formal_qualified`。`scripts/apply_toolchain_install_result.py:39-94` 只把 `provider.schema.json` 的 SHA-256 塞進 `schemaDigest`，從未用 schema validator 驗證自己寫入的 lock record。

### 4.2 capability taxonomy 未接上 provider

- `stack/capability-registry.json` 的 23 個 canonical capability IDs 在 provider registry 中沒有反向 `capability_ids`；只有 capability → `provider_refs` 的單向字串引用。
- lock 的 `capabilities` 陣列使用另一套 operation/domain labels，例如：
  `cnpgp-local-engine` 的 `assets.build / triage / checkpoint / evolution / evidence / preflight`（`stack/toolchain.lock.json:44-53`）、
  `godot-editor` 的 `runtime.godot / game.build`、
  `blender` 的 `assets.geometry / assets.glb / assets.rig`。
  這些不等於 23 個 GPCR capability IDs（例如 `design.compile / geometry.generate / terrain.generate / game.validate`），沒有 mapping table，因此「provider coverage / capability coverage」不能由資料機械推出。

### 4.3 alias / normalized duplicates / crosswalk 缺口

- crosswalk（`stack/provider-identity-crosswalk.json:7-20`）宣稱 7 mappings + 9 exact matches + 1 internal-only，帳面上覆蓋 17 個 lock providers；但：
  - mapping 只有 `lock_provider_id -> registry_provider_id` 與可選 `aliases`；
  - verifier `scripts/verify_capability_registry.py:69-74` 只讀 `registry_provider_id` 與 `exact_id_matches`，**完全忽略 `aliases`**。
  - crosswalk 錯誤在 line 143-150 收集後只放進 `warnings`（line 179-180），不加入 `errors`，也不讓 `ok=false`；`scripts/verify_capability_registry.py:189` 只看 `not errors`。
- `blender` mapping 的 `aliases` 是 `["blender-org","blender-python"]`（line 9）；registry 中這三者各自是獨立 Selected 記錄：
  `blender-cli`（`stack/provider-registry.json:490-505`）、
  `blender-org`（530-551）、
  `blender-python`（553-574）。
  capability `geometry.generate` 與 `character.generate` 又同時列 `provider_refs:["blender-cli","blender-python"]`（`stack/capability-registry.json:50,60`），造成同一 canonical `blender` 被當兩個 provider 計數。
- 重複偵測只對 `display_name` 做 `re.sub(r"[^a-z0-9]+","-",...)`（`scripts/verify_capability_registry.py:118-125`）；因 267 個 display_name 全異，回報 `duplicate_tool_identity_count=0`，但 `provider-matrix.tsv` 的 346 rows 經同一正規化只有 267 unique（79 duplicate excess；exact duplicate excess 68），且沒有 `canonical_provider_id / supersedes` 欄。
- registry 的 `local_runtime_overlay` 只列 `cnpgp-local-engine`、`edge-cdp-local`（`stack/provider-registry.json:26-39`），但兩者不在 `providers[]`；`cnpgp-local-engine` 只有 lock record（`toolchain.lock.json:43-57`）且被 crosswalk line 20 標為 `internal_only_lock_providers`。這使 native runtime 無法作為 capability 的 canonical `provider_refs` 被 schema 化引用。

### 4.4 R-B2 修補方向

- 拆成兩個明確 schema：**provider record v2** 與 **provider registry envelope v2**；lock envelope 另立 schema 或共用同一 provider record `$ref`，不再以單一 record schema 當 envelope。
- 明確承認第三種狀態 `LocalSmokeVerified`（以及 `Installed`）；local 與 formal qualification 分離，不靠 `Qualified` 假升級。
- registry v2 每筆要有 `capability_ids` 對回 canonical 23 GPCR IDs；lock 的 operation labels 保留作 `operation_capabilities`，另建 `provider_capability_map` 或直接填 canonical `capability_ids`。
- crosswalk v2 升格為 canonical identity graph：`canonical_provider_id`、`aliases[]`、`lock_id`、`profile_refs[]`、`supersedes[]`；任何 alias / unresolved / duplicate canonical 都是 error；capability registry 的 `provider_refs` 正規化後去重。
- 將 `cnpgp-local-engine` 升為 registry 第一級 provider，或明確把 3 個 native capabilities 綁到一個新 canonical native provider；不再用 `internal_only` 黑洞。

---

## 五、R-B3 精確診斷：license 覆蓋、3 個 DEFER runtime

### 5.1 為什麼是 63.64%

`scripts/verify_capability_registry.py:127-136` 只計 capability registry 中 actionable dispositions 的 `referenced_providers`；結果 11 個 unique refs，只有 7 個能從 lock 或 registry 找到非空 license，7/11 = 63.64%。缺的四個：

| provider | capability 使用點 | registry 現況 | lock 現況 | 已有決策/其他欄位可用的 license | 修補裁定 |
|---|---|---|---|---|---|
| `aes-pa-ases` | `design.compile`、`game.validate`（`capability-registry.json:32,215`） | `license:null`，Named，line 146/150 | 無 lock record | F02 decision `rights.license = LicenseRef-CNPGP-Proprietary-Pending`（`F02.json:20,27`） | 新增 lock record + `license_basis_ref`；欄位值用 `LicenseRef-CNPGP-Proprietary-Pending`，清楚標示 Owner legal pending，不冒充已核准 |
| `blender-python` | `geometry.generate`、`character.generate`（line 50,60） | `license:null`，Selected，line 563/567 | 無同名 lock；crosswalk line 9 指向 lock `blender` | `stack/toolchain.lock.json:167-168`：`blender` license `GPL-3.0-or-later` | 正式裁定為 `blender` 的 alias（不新增第二套 blob/license）；capability `provider_refs` 正規化只留 `blender-cli`；alias 解析後繼承 `GPL-3.0-or-later`，並附 `license_basis_ref` 指到 `evidence/toolchain-install/result.json` 的 CN-TL-BLENDER record |
| `git` | `provider.qualify`（line 233） | `license:null`，Named，line 1709/1713 | 無 lock record | F10 decision `GPL-2.0-or-later`（`F10.json:20,27`），version `2.53.0.windows.1`（line 36） | 新增 lock record（版本、exe SHA-256、origin/basis、smoke、rollback）；license `GPL-2.0-or-later` |
| `python` | `texture.generate`、`audio.generate`、`game.profile`、`game.validate`、`provider.qualify` | `license:null`，Named，line 4726/4730 | 無 lock record | F03/F08/F09 decision `PSF-2.0`（`F03.json:20,27` 等），version `3.11.9` | 新增 lock record（python.exe SHA-256、版本 receipt、smoke）；license `PSF-2.0` |

**重要真相邊界**：`aes-pa-ases` 的 `LicenseRef-...-Pending` 是「已宣告的授權識別」而非法律核准。R8 必須分開回報 `license_declared_coverage=100%` 與 `legal_clearance=OWNER_PENDING`；不得因欄位非空就寫 `formal_qualified=true`。同時不要為 267 個未消費的 Named library 填假 license；100% gate 應針對 `REQUIRED_CONSUMPTION_SET`（lock ∪ capability actionable refs ∪ profile refs ∪ SBB selected providers）並另列 `registry_unreviewed_named` 數量。

### 5.2 3 個 DEFER 的現況（確實不存在 runtime）

1. **`terrain.generate`**（`stack/capability-registry.json:91-99`）
   - `disposition=DEFER`、`scope_class=DEFERRED_FUTURE_SCOPE`、`provider_refs=[]`、`evidence_refs=[]`。
   - repo 沒有 heightfield/terrain 生成器、沒有 terrain schema、沒有 test fixture；`games/windforge-expedition` 只有固定 2D 場地常數（`scripts/core/game_state.gd:9-13`）。
2. **`physics.simulate`**（`:137-145`）
   - `disposition=DEFER`、`scope_class=DEFERRED_FUTURE_SCOPE`、`provider_refs=["godot"]`、`evidence_refs=[]`。
   - 只有 Godot 專案設定 `common/physics_ticks_per_second=60`（`games/windforge-expedition/project.godot:32-34`），不是 physics body simulation 的實作或測試。
   - 現行 gameplay 是 GDScript 內明確的距離/邊界檢查（`game_state.gd:11-13,271,437-439`），不是 `physics.simulate` provider；因此不能把該 capability 算成已消費。
3. **`navigation.solve`**（`:147-155`）
   - `disposition=DEFER`、`scope_class=DEFERRED_FUTURE_SCOPE`、`provider_refs=[]`、`evidence_refs=[]`。
   - repo 無 pathfinding/NavMesh/A* 實作、無 navigation test；capability registry/verifier/tests 之外全 repo 搜尋零命中。

### 5.3 可否實作：可行，採 native deterministic runtime，不新增 runtime

三個 capability 都可以在不新增外掛/第四 runtime 的前提下，以 `src/cnpgp` 現有 Python native runtime 實作。選擇 `BUILD_DELTA` + canonical provider `cnpgp-local-engine`（使用既有 lock record 的 `LicenseRef-CNPGP-Proprietary-Pending`，補 registry 記錄）：

- 不依賴 Godot headless physics 的引擎版本差異；可用整數定點運算跨主機重現；
- 與現有 CNPGP「Python structural/control runtime + Godot game slice」架構一致；
- 能在 CI 無 GPU、無 Godot 迴圈的環境中重跑，並產出 raw witness/digest；
- 若未來 game profile 真的需要 Godot 引擎內 physics/navigation，可再加 `ADAPT` adapter，不影響本次 native capability 的歷史收據。

---

## 六、完整可執行修補設計

### 6.1 版本化與 canonical 契約

**原則**：R7 檔案不可被覆寫成無 provenance 的新形狀；先封存再遷移。所有 v2 檔案都帶 `schema_version:2`、`kind`、`revision:"2026.12.23-r8"`、`claim_scope:"TEST_ENV_ONLY_LOCAL_STRUCTURAL"`、`formal_qualification:false`、`host_authenticity_verified:false`。

1. 封存：`stack/archive/r7/{provider-registry.json,toolchain.lock.json,provider-identity-crosswalk.json,capability-registry.json}` 與 `evidence/sbb-runtime/archive/r7/`（保留原 bytes 與 manifest hash；不作為 current gate）。
2. `contracts/domain/provider.schema.json` 升 v2 為 **ProviderRecordV2**（覆寫前先保留 v1 在 `contracts/domain/archive/provider.v1.schema.json`）：
   - 必填：`schema_version=2`、`kind="CNPGP_PROVIDER_RECORD"`、`provider_id`、`canonical_provider_id`、`aliases`（array[string]）、`display_name`、`capability_ids`（minItems 1，canonical 23 IDs）、`profiles`（array enum，minItems 1）、`state`、`qualification_status`、`formal_qualified`、`active_allowed`、`version`、`digest`、`schema_digest`、`origin`、`license`、`license_basis_ref`、`rights_ref`、`smoke_receipt_ref`、`negative_smoke_ref`、`rollback_ref`、`expires_at`、`source_refs`。
   - `state` enum：`Named | Selected | Installed | LocalSmokeVerified | Qualified | Active`。
   - `qualification_status` enum：`NOT_QUALIFIED | PENDING | LOCAL_SMOKE_ONLY | QUALIFIED | REVOKED | EXPIRED`。
   - 條件：
     - `state ∈ {LocalSmokeVerified}` ⇒ `qualification_status="LOCAL_SMOKE_ONLY"`、`formal_qualified=false`、`active_allowed=false`，且 version/digest/schema_digest/license/smoke/rollback/expires 非空；
     - `state ∈ {Qualified,Active}` ⇒ `qualification_status="QUALIFIED"`、`formal_qualified=true`，且 `qualified_receipt_ref / activation_receipt_ref` 存在；`Active` 另需 grant；
     - `Named` 可為 null，但不能被 capability actionable ref、profile 或 SBB selected 引用。
   - `additionalProperties:false`；`capability_ids` items 必須匹配 canonical 23 IDs。
3. 新增 `contracts/domain/provider-registry.schema.json`（envelope）：
   - required：`schema_version=2`、`kind="CNPGP_PROVIDER_REGISTRY"`、`revision`、`claim_scope`、`counts`、`providers`（array of ProviderRecordV2）、`identity_graph_ref`、`source_refs`；`additionalProperties:false`。
4. `contracts/domain/acquisition-decision.schema.json` 升 v2 **唯一** SBB 決策 schema（不保留第二份 active 定義）：
   - required：`schema_version=2`、`kind="CNPGP_ACQUISITION_DECISION"`、`decision_id`、`scope_kind`（`WORK_PACKAGE|CAPABILITY`）、`scope_ref`、`capability_ids`（minItems 1）、`requirement_refs`（minItems 1）、`state`（`Reuse|Adapt|Build Delta|Defer|Reject`）、`depth`（`R0..R3`）、`profile`、`input_digest`（64hex）、`technology_state`（ProviderRecord state enum）、`qualification_status`（ProviderRecord enum）、`sbb_maturity`、`rights_license`、`rights_ref`、`decision_reason`、`selected_provider`（object/null）、`rejected_candidates`（array of `{provider_id, reason}`）、`evidence_refs`、`rollback_ref`、`created_at`、`expires_at`、`claim_scope`、`formal_qualification_claimed`（const false for local）、`decided_by="main"`。
   - `Reuse/Adapt/Build Delta` ⇒ `selected_provider` 必填，且 object 含 `provider_id / canonical_provider_id / version / digest / schema_digest / license / license_basis_ref / qualification_status / smoke_receipt_ref / rollback_ref / input_digest`；`Build Delta` 另需 `build_justification`（minLength 12）。
   - `Defer/Reject` ⇒ `selected_provider=null`；但 R8 current-scope validator 對 `scope_kind=CAPABILITY` 的 23 個 IDs 明確禁止 `Defer/Reject`（schema 保留通用 enum，gate 禁止 current scope defer）。
   - `AMBP/r8/contracts/sbb-acquisition-gate.schema.json` 只可為 `$ref` 至上述 canonical schema（或刪除），且 CI 加檢查禁止兩份 active schema 對同一 domain 有分歧定義。
5. `contracts/domain/capability-registry.schema.json` 升 v2：
   - 保持 exact 23 IDs；`capabilities` 每筆 required 增加 `runtime_witness_ref`、`runtime_witness_digest`；`disposition` enum 保留但 current gate 不接受 `DEFER/NA`；`scope_class` 只接受 `CURRENT_LOCAL_SCOPE`（若保留 enum，gate 必須拒絕 `DEFERRED_FUTURE_SCOPE`）。
   - 新增 `contracts/domain/provider-identity-crosswalk.schema.json` 與 `contracts/domain/capability-runtime.schema.json`（terrain/physics/navigation output 聯集 schema）。

### 6.2 Stack 資料遷移

制定 `scripts/migrate_provider_stack_r8.py`（`--write` / `--check`，idempotent，先 validate 再原子寫入）：

1. **Provider registry v2**（`stack/provider-registry.json`）
   - 由 `provider-matrix.tsv` 346 rows 建立 `canonical_provider_id`：保留 exact tool 名稱與 row layer provenance，同 normalized 名歸併到 canonical；新增 `matrix_row_refs`/`supersedes` 作追溯。
   - 267 unique registry records 中：
     - `blender-cli` = canonical；`blender-org`、`blender-python` 變 alias（或保留 alias records 但 `canonical_provider_id="blender-cli"` 且不列入 actionable provider set）；
     - `godot` 對應 lock `godot-editor`；crosswalk 記錄 `lock_id=godot-editor`；
     - 新增 `cnpgp-local-engine` record（由 lock 轉入，不再只在 `local_runtime_overlay` / `internal_only`）；
     - `aes-pa-ases`、`aes-ckrs`、`python`、`git` 補 `capability_ids`、`profiles`、lock 對應、license 與 evidence refs。
   - `counts` 不手寫：由 builder 遞增計算（`total / named / selected / local_smoke_verified / qualified=0 / active=0 / aliases`）。
   - 每筆 actionable provider 的 `capability_ids` 必須是 canonical 23 IDs 子集；`stack/capability-registry.json` 的每個 `provider_refs` 都必須解析到一個 canonical provider，且正規化去重（不得同時列 `blender-cli` + `blender-python`）。
2. **Toolchain lock v2**（`stack/toolchain.lock.json`）
   - 保持 lock 歷史相容欄位在 `x-legacy-projection` 或封存；canonical 欄位改 snake_case 並逐筆符合 ProviderRecordV2（或共用 `$ref`）：
     `provider_id, canonical_provider_id, capability_ids, profiles, state, qualification_status, version, digest, schema_digest, origin, license, license_basis_ref, rights_ref, smoke_receipt_ref, negative_smoke_ref, rollback_ref, expires_at, formal_qualified`。
   - 新增 4 筆必要 provider：`aes-pa-ases`、`aes-ckrs`、`python`、`git`。連同既有 17 筆共 21 筆；不新增 `blender-python` lock（alias 至 `blender`）。
   - 每筆 `digest` 必須有 `digest_basis` 並對到真實 executable/tree/收據；`python`、`git` 取 exe 或 runtime content hash，不得拿 `scripts/aes_per_wp.py` 或舊 `full_landing.py` hash。
   - `schema_digest` 必須等於 canonical ProviderRecordV2 schema file 的 SHA-256；`smoke_receipt_ref` 必須指向含該 provider entry 的 receipt；不再是全域 `toolchain-install/result.json`。
   - 建立專屬 receipts：
     - `evidence/sbb-runtime/receipts/python.json`（`python --version`、executable SHA-256、license `PSF-2.0`、exit、raw digest、rollback）
     - `evidence/sbb-runtime/receipts/git.json`（`git --version`、executable SHA-256、license `GPL-2.0-or-later`、exit、raw digest、rollback）
     - `evidence/sbb-runtime/receipts/aes-pa-ases.json`（實際 compiler version/command/bundle digest、license `LicenseRef-CNPGP-Proprietary-Pending`）
     - `evidence/sbb-runtime/receipts/aes-ckrs.json`（plugin tree digest、version、license `LicenseRef-CKRS-Proprietary-Pending`）
     - `blender-python` 不另簽 blob；沿用 `evidence/toolchain-install/result.json` 的 `CN-TL-BLENDER` 證據並在 alias record 標明 canonical source。
3. **Crosswalk v2**（`stack/provider-identity-crosswalk.json`）
   - canonical mapping：`canonical_id -> {registry_ids[], lock_id, aliases[], profiles[], license_source}`；
   - 強制規則：
     - 每個 capability `provider_refs` 正規化後恰好 1 個 canonical provider（或明確 `supporting_provider_ids`）；
     - 每個 profile `provider_refs` 解析到 canonical provider（profile 另可留 `lock_refs`）；
     - 每個 lock provider 恰對到一個 canonical registry provider（`cnpgp-local-engine` 已升為 registry provider）；
     - alias 不可同時出現在 actionable `provider_refs` 造成重複計數；
     - crosswalk errors 必須是 **errors**，不可只放 `warnings`。
   - 將 migration 納入 `verify_toolchain_install_adjudication.py`：v2 後改用 `state` 與 `canonical_provider_id`；native provider 免外部 install gate，但外部 Selected 仍要 12/12 對應 install/attempt。

### 6.3 三個 capability 的 deterministic runtime（可直接施工）

新增 `src/cnpgp/capability_runtime/`，不引入新第三方依賴；所有運算使用整數/受控 rounding，JSON 輸出 canonical digest。新增 `scripts/run_capability_witnesses.py` 產生 `evidence/capability-runtime/*.json` 並由 verifier 重跑比對 digest。

#### A. `terrain.generate`

- 檔案：`src/cnpgp/capability_runtime/terrain.py`
- API：
  ```python
  def generate_terrain(config: dict) -> dict
  ```
- 輸入（strict int，拒絕 bool/float 混入）：
  `seed`（0..2^64-1）、`width`（2..256）、`height`（2..256）、`cell_size_mm`（100..100000）、`octaves`（1..8）、`lacunarity_x1000`（1500..3000）、`gain_per_mille`（100..900）、`sea_level_mm`、`max_passable_slope_mm`。
- 演算法：splitmix64 lattice hash + integer bilinear interpolation 的 fBm value-noise；每層 amplitude 用 `gain_per_mille` 衰減；依 `sea_level_mm` 與相鄰格斜率切 `passable[y][x]`。無隨機、無時間、無檔案系統依賴。
- 輸出：
  ```json
  {
    "capability_id": "terrain.generate", "schema_version": 1,
    "width": 32, "height": 32, "cell_size_mm": 1000,
    "heights_mm": [/* width*height ints */],
    "passable": [/* bool grid flattened row-major */],
    "min_height_mm": 0, "max_height_mm": 0,
    "content_digest": "<sha256(canonical_json(without content_digest))>"
  }
  ```
- 邊界／負測：invalid seed/width/height/octaves/cell_size → `CapabilityError` 代碼（如 `TERRAIN_INVALID_WIDTH`）；輸出必須全有限整數；至少 1 個 passable cell（否則 `TERRAIN_NO_PASSABLE_CELL`）；同輸入同 digest、換 seed digest 改變；passability 尺寸與 width×height 一致。
- 真的消費：`navigation.solve` 可直接吃此 `passable` grid；witness 用 `generate_terrain(seed=71041, width=32,height=32,...)` 產出後送 navigation。

#### B. `physics.simulate`

- 檔案：`src/cnpgp/capability_runtime/physics.py`
- API：
  ```python
  def simulate_physics_2d(scene: dict) -> dict
  ```
- 輸入（全部 integer 單位，時間 `dt_ms`、位置 mm、速度 mm/s、質量 g）：
  `bounds_mm`、`dt_ms`、`steps`（1..600）、`gravity_mm_s2`、`bodies[]`（id, pos_mm, vel_mm_s, radius_mm, mass_g, restitution_per_mille, dynamic）、`obstacles[]`（id, min_mm, max_mm, restitution_per_mille）。
- 演算法：固定步長；半隱式 Euler 套整數 rounding；依最大速度/最小半徑計 `substeps = ceil(max_displacement_mm / (min_radius_mm/2))`，上限 32，超限 fail `PHYSICS_SUBSTEP_LIMIT`（不可靜默穿透）；每 sub-step 先處理 dynamic body 對 static AABB 的 circle-AABB 解撞，再依 body id 排序處理 circle-circle；碰撞正規化、restitution 反射、位置推出；輸出每步精簡事件與最終狀態，canonical digest。
- 輸出：`{capability_id, schema_version, steps, final_bodies, collision_events, content_digest}`；`collision_events` 以 `tick, body_id, target_id` 排序，避免 dict iteration drift。
- 負測／不變量：同輸入重跑 digest 相同；高速 body 不會穿牆（final center 在 bounds 內且不在 obstacle 內部）；0 步/0 速度保持原狀；不同 body input order 若 id 相同 canonical digest 一致（先 sort id）；NaN/負 radius/空 id/超出 bounds 拒絕；mutation 關掉 collision pass 或把 substeps 固定 1，必須被 high-speed oracle 抓到。
- 消費：witness 固定場景（含高速撞 AABB、兩球互撞、邊界）寫 `evidence/capability-runtime/physics.json`，verifier 重算 digest。

#### C. `navigation.solve`

- 檔案：`src/cnpgp/capability_runtime/navigation.py`
- API：
  ```python
  def solve_navigation(mask: list[list[bool]], start: tuple[int,int],
                       goal: tuple[int,int], *, allow_diagonal: bool = True) -> dict
  ```
- 規則：`mask[y][x]`；4 鄰 cardinal cost 1000；若 `allow_diagonal` 8 鄰 diagonal cost 1414，且禁止 corner cutting（若 (x+dx,y) 或 (x,y+dy) blocked 即不可走 diagonal）；A* 以 `(f, g, y, x)` deterministic heap tie-break；回傳 `{reachable, path:[[x,y]], cost, expanded_count, content_digest}`。
- 錯誤：非矩形/空/非 bool mask、start/goal 越界或 blocked 拒絕（`NAV_*`）；合法但無路徑回 `reachable=false, path=[], cost=null`，不得偽造 partial path；start==goal 回 `[start]` cost 0。
- 負測：對 500 個隨機小網格與 Dijkstra 最短路比較 cost；blocked diagonal corner 不可切；unreachable 回 false；mask 尺寸錯拒絕；同一輸入 digest 一致；mutation 打開 corner cutting 或移除 tie-break 必須 fail 至少一個 oracle。
- 消費：witness 由 `terrain.generate` 的 `passable` 取 first/last passable cell 解路徑；若不可達選下一個 deterministic goal；evidence 記錄 terrain digest + nav digest，形成 capability chain。

#### Capability registry 更新（3 個 DEFER 全部轉正）

`stack/capability-registry.json` v2：

| capability | 新 disposition | scope_class | provider_refs | evidence_refs |
|---|---|---|---|---|
| `terrain.generate` | `BUILD_DELTA` | `CURRENT_LOCAL_SCOPE` | `["cnpgp-local-engine"]` | `["evidence/capability-runtime/terrain.json"]` |
| `physics.simulate` | `BUILD_DELTA` | `CURRENT_LOCAL_SCOPE` | `["cnpgp-local-engine"]` | `["evidence/capability-runtime/physics.json"]` |
| `navigation.solve` | `BUILD_DELTA` | `CURRENT_LOCAL_SCOPE` | `["cnpgp-local-engine"]` | `["evidence/capability-runtime/navigation.json"]` |

- 每筆補 `build_justification`（>=12 chars）、`runtime_witness_ref`、`runtime_witness_digest`；`reactivation_condition` 刪除/null。
- `geometry.generate`、`character.generate` 的 `provider_refs` 正規化為 `["blender-cli"]`（`blender-python` 只留在 crosswalk alias，不再作為第二 provider）。
- `scripts/verify_capability_registry.py` 寫死 `CAPABILITY_IDS` 可保留作防漂移 exact-set，但必須新增／改為讀 `capability-registry.schema.json` 驗證 schema，再驗：
  - 23 IDs 精確、無 DEFER/NA、scope 全 CURRENT；
  - 每個 provider_ref 經 crosswalk canonicalize 後存在且唯一；
  - `runtime_witness_ref` 存在、digest 與重算輸出一致；
  - required consumption set 每個 provider 的 license 非空且 `license_basis_ref` 存在；
  - crosswalk/alias/duplicate errors 全部進 `errors`；
  - `integration_regression` 改成執行指定 test/node/command 收據或呼叫 pytest subset，不再只檢查檔案存在；
  - 回傳 `license_coverage_percent=100.0`、`defers=[]`、RFCC `10/10`、`errors=[]`。

### 6.4 新版 SBB decisions / coverage 重建

改寫／新增 `scripts/build_sbb_decisions_r8.py`（或讓 `scripts/full_landing_runtime.py` 成為薄 wrapper 呼叫它）：

1. 輸入：
   - `stack/provider-registry.json`、`stack/toolchain.lock.json`、`stack/provider-identity-crosswalk.json`、`stack/capability-registry.json`
   - `AMBP/r8/sbb/requirements-map.tsv`：明確列 `decision_id / scope_kind / scope_ref / requirement_refs / capability_ids / disposition / preferred_provider_id / supporting_provider_ids / evidence_refs`。不再在 Python 內用 if/elif 猜 provider。
2. 產生兩組 decisions（共 32 份）：
   - 9 份 WP decisions：`F02..F10`，`scope_kind=WORK_PACKAGE`，`scope_ref=work-package:F02...`；保留現有 work-package coverage。
   - 23 份 capability decisions：`CAP-<capability_id>`，`scope_kind=CAPABILITY`，`scope_ref=capability:<id>`，覆蓋全部 23 個 canonical capabilities（包含新 3 個）；equipment mapping 使用 capability registry 的 provider_refs 正規化結果。
   - `evidence/sbb-runtime/decisions/` 中舊 F02..F10 原地替換為 v2；新增 `CAP-*.json`。
3. 每個 decision 由 canonical record 派生：
   - `technology_state` 取自 selected provider `state`（本輪皆 `LocalSmokeVerified`，不寫 `Qualified`）；
   - `qualification_status` 取自 provider record（`LOCAL_SMOKE_ONLY`）；
   - `rights_license`/`selected_provider.license` 取自 provider record `license`；
   - version/digest/schema_digest 取自 lock/provider record，不能 hash 任意腳本；
   - `input_digest = sha256(canonical_json({scope_ref, capability_ids, provider_id, version, digest, schema_digest, license, evidence_refs}))`；
   - `evidence_refs` 必須全部存在；`rollback_ref` 使用 lock record 實際 rollback；
   - `formal_qualification_claimed=false`、`claim_scope="TEST_ENV_ONLY_LOCAL_STRUCTURAL"`。
   - `expires_at` 由 build 當下 UTC + 固定 TTL（例如 30 天），`created_at` 使用 build 當下；verifier 用 `--now` 或系統時間，不再寫死 `2026-12-21T12:00:00Z`（現行 `scripts/full_landing_runtime.py:172,184`）。
4. `src/cnpgp/full_landing.py` 的 `validate_acquisition_decision` / `validate_sbb_coverage` 改為 v2 規則（或拆 `validate_sbb_v2.py` 並移除 legacy 作為 gate）：
   - 使用 `Draft202012Validator` 對 `contracts/domain/acquisition-decision.schema.json`（或 CPU 無外部套件時內建等價 validator；repo 已有 jsonschema 可用）；
   - provider 必須在 canonical registry 且 crosswalk 解析唯一；
   - Reuse/Adapt 只接受 `LocalSmokeVerified`（local profile）或 `Qualified/Active`（formal profile），依 `claim_scope` 分級；
   - 過期、digest 不等、ref 不存在、狀態不匹配、duplicate、missing、extra 皆回錯誤碼，不可靜默。
   - `scripts/verify_full_landing.py:366-377` 的硬編 `len(decisions)==9` 改為驗 9 WP + 23 CAP exact-set。
5. `evidence/sbb-runtime/coverage.json` v2 必須包含：
   ```json
   {
     "schema_version": 2, "kind": "CNPGP_SBB_RUNTIME_COVERAGE",
     "ok": true, "status": "SBB_RUNTIME_VERIFIED_LOCAL_V2",
     "revision": "2026.12.23-r8",
     "checked_work_packages": 9, "required_work_packages": 9,
     "checked_capabilities": 23, "required_capabilities": 23,
     "decisions_total": 32, "schema_errors": [],
     "defer_count": 0, "rejected_count": 0,
     "unknown_provider_refs": [], "dangling_evidence_refs": [],
     "license_covered": 100, "license_required": 100,
     "license_coverage_percent": 100.0,
     "formal_qualification": false, "host_authenticity_verified": false,
     "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL"
   }
   ```
6. `build` 流程：先讀入並驗證 canonical 輸入 → 計算 decisions/coverage in memory → schema + invariant pass → 才 atomic 寫入。`verify` action 唯讀，不得像現行 `scripts/full_landing_runtime.py:179-188` 在 verify 時重寫 `coverage.json`。

### 6.5 License 100% 實作與防漂移

- 對 required consumption set 的每個 provider：
  - `license` 必須非空 string（SPDX expression 或 `LicenseRef-...`）；
  - `license_basis_ref` 必須存在且為可讀檔（最好含 provider 識別與授權來源）；
  - `rights_ref` 必須存在；
  - `formal_qualified=false` 時不得 `formal_qualified_claim=true`。
- 具體資料：
  - `aes-pa-ases` → `LicenseRef-CNPGP-Proprietary-Pending`（basis：F02 既有 decision + owner authorization 檔；移入 lock 與專屬 receipt）
  - `blender-python` → alias 到 `blender-cli` / lock `blender`，授權 `GPL-3.0-or-later`，basis：`evidence/toolchain-install/result.json` CN-TL-BLENDER；capability refs 去重
  - `git` → `GPL-2.0-or-later`（basis：git receipt）
  - `python` → `PSF-2.0`（basis：python receipt）
- 報表需分列：
  - `required_consumption_license_coverage = 100%`
  - `registry_wide_license_declared`: e.g. 已宣告/267（或其他量測）
  - `owner_legal_pending`: 列出 `LicenseRef-...-Pending`
  - 不得把 `required=100%` 寫成 `267/267` 或 `formal legally cleared`。

### 6.6 必須同步更新的 tests / verifiers（防止舊測試鎖住錯誤）

- `tests/test_capability_registry.py:37-41` 現行斷言 `deferred_nonblocking_capabilities == [3 個]` 與 `license_coverage=false/63.64`，R8 必須改成斷言 `[]`、`100.0`、`10/10`；舊負測（DEFER 無 reactivation、current scope 降級等）保留作 schema mutation test，但需在 schema v2 fixture 上重寫。
- `tests/test_full_landing_runtime.py:27-57` 的 `_decision()` legacy fixture 必須改 v2；`test_sbb_...` 移到 v2 validator 並加 schema strict/alias/license/state 負測。
- `tests/test_toolchain_install_adjudication.py:73-84` 必須更新 v2 selected 計數（12 external selected 或依 migration 後實際 `state=Selected` set），新增 native provider 不被誤列外部 install gate 的測試。
- `scripts/verify_toolchain_install_adjudication.py:218-232` 現行只認 `minimum_state`；v2 後改認 `state` 與 canonical identity，且保留 12 Selected covered 不降級。
- `scripts/verify_capability_registry.py:70-74` 要解析 crosswalk `aliases`；`line 143-150` crosswalk error 升 `errors`；`line 157-178` gates 不可只靠檔案存在或 `not errors` 短路；`line 189` `ok` 需同時要求 schema valid 與所有 gate true（或明確 `ok` 只代表 structural，另 `release_eligible=false`，但 R8 要求 no gaps 所以 current gate 應全 true）。
- 新增 `tests/test_provider_schema_r8.py`、`tests/test_sbb_decisions_r8.py`、`tests/test_capability_runtime.py`。

---

## 七、破壞性／回歸 Oracle（最低 18 項）

| # | Mutation / 測項 | 期望結果 |
|---|---|---|
| 1 | 對 `stack/provider-registry.json` 跑 `provider-registry.schema.json` + 每筆 ProviderRecordV2 | 0 errors；counts 與實際一致；無 duplicate canonical id |
| 2 | 對 `stack/toolchain.lock.json` 跑 lock/provider record schema | 21/21 pass；不存在 camelCase `schemaVersion/formalAdmission/qualificationState` 等 legacy canonical 欄 |
| 3 | 刪除任一 decision 必填欄（如 `input_digest`） | `verify_sbb_decisions_r8` exit 1，報 schema error，不得被 legacy schema 放行 |
| 4 | 將任一 local decision 的 `technology_state` 改 `Qualified` | fail `SBB_STATE_OVERCLAIM`（除非有真實 formal receipt + qualified ref） |
| 5 | 刪除 `python/git/aes-pa-ases/blender-python` 的 license 或 basis_ref | license coverage <100%，gate fail 且點名 provider |
| 6 | 刪除 `blender-python` crosswalk alias | fail `PROVIDER_ALIAS_MISSING`；capability refs 正規化不可靜默忽略 |
| 7 | 在 capability `provider_refs` 同時放 `blender-cli` + `blender-python` | fail `DUPLICATE_CANONICAL_PROVIDER_REF`，不可因 display_name 不同放行 |
| 8 | 移除 `provider-matrix.tsv` 某 row 的 canonical mapping | fail `MATRIX_ROW_UNMAPPED`；預期 346 rows 全有對應 |
| 9 | 任一 capability 改回 `DEFER`/`DEFERRED_FUTURE_SCOPE`/`NA` | fail `CAPABILITY_DEFER_FORBIDDEN` |
| 10 | 刪除任一 capability 的 `runtime_witness_ref` 或證據檔 | fail `CAPABILITY_WITNESS_MISSING` |
| 11 | 改 `terrain.generate` 的 seed 或 width 但期望 digest 不變 | oracle fail；同輸入重跑 byte/digest 相同；invalid input 報 `TERRAIN_*` |
| 12 | physics 關掉 AABB collision 或把 substeps 固定 1，跑高速撞牆 case | 穿透/越界被抓，oracle fail；正常實作 final center 不出界、不嵌 obstacle |
| 13 | navigation 允許 corner cutting，或改 tie-break | blocked diagonal 測試 fail；同網格重跑 digest 不一致（tie-break）被 golden/determinism oracle 抓 |
| 14 | navigation 對不可達網格回假 path | fail `NAV_UNREACHABLE_FAKE_PATH`；合法不可達回 `reachable=false,path=[]` |
| 15 | terrain→navigation witness 篡改中間 digest | fail `CAPABILITY_CHAIN_DIGEST_MISMATCH` |
| 16 | 任一 decision `scope_ref` 重複、少 1 個 CAP/WP、多 1 個 | fail `SBB_DUPLICATE_SCOPE` / `SBB_MISSING_SCOPE` / `SBB_EXTRA_SCOPE` |
| 17 | build 後改 canonical provider digest 或 version，不重建 decision | fail `SBB_PROVIDER_DIGEST_MISMATCH` / `SBB_DECISION_STALE` |
| 18 | 在 `--now` 之後執行已過期 decision；或 `verify` 後檢查 coverage 未被改寫 | 過期 fail；verify action 對 coverage stat/hash 零變動 |
| 19 | 以舊 legacy `AMBP/r7/contracts/sbb-acquisition-gate.schema.json` 取代 canonical | fail `LEGACY_SBB_SCHEMA_ACTIVE` |
| 20 | `verify_capability_registry` 遭遇 crosswalk error、missing test、tampered evidence | `ok=false`、errors 非空；不得只進 warnings 或 status 仍 OK |

驗證指令（Main 實作後）最低要求：

```text
python -B scripts/migrate_provider_stack_r8.py --check
python -B scripts/verify_provider_stack_r8.py
python -B scripts/run_capability_witnesses.py --verify
python -B scripts/verify_capability_registry.py
python -B scripts/build_sbb_decisions_r8.py --verify
python -B scripts/verify_full_landing.py
python -B -m pytest -p no:cacheprovider tests/test_provider_schema_r8.py tests/test_sbb_decisions_r8.py tests/test_capability_runtime.py tests/test_capability_registry.py tests/test_full_landing_runtime.py tests/test_toolchain_install_adjudication.py
```

所有 verifier 必須保留 `TEST_ENV_ONLY_LOCAL_STRUCTURAL`、`formal_qualification=false`、`host_authenticity_verified=false`；外部獨立評測/J5/宿主簽章依 Owner 裁決列可選待辦，不列 HOLD 或阻斷。

---

## 八、建議施工順序（供 Main 合併）

1. **L0**：封存 r7 stack/SBB 現況；建立 v2 schema 檔與 `provider-identity-crosswalk.schema.json`、`capability-runtime.schema.json`。
2. **L1**：跑 `migrate_provider_stack_r8.py --write` 產生 provider-registry v2、toolchain lock v2、crosswalk v2、capability-registry v2；建立 4 個缺失 provider 的 receipt 與 lock record。
3. **L2**：實作 `src/cnpgp/capability_runtime/{terrain,physics,navigation}.py` + `run_capability_witnesses.py`；先跑自身 unit/property/negative tests 與 witness digest。
4. **L3**：更新 capability registry 3 個 DEFER→BUILD_DELTA、provider_refs/evidence_refs；修 `verify_capability_registry.py` 與 tests 至 10/10、100% required coverage、DEFER=0。
5. **L4**：建立 `requirements-map.tsv` 與 `build_sbb_decisions_r8.py`；生成 9 WP + 23 CAP = 32 decisions 與 coverage v2；改 `full_landing.py`、`verify_full_landing.py`、`verify_toolchain_install_adjudication.py`。
6. **L5**：跑第七節全部 oracle/mutation；做 destructive 欠測/反向來源/漂移/覆蓋/防降級/治理過重檢查；更新 AMBP r8 文件與 evidence manifest。
7. **L6**：由 Main 做 final fresh run、manifest/push/readback；未通過項不得以「歷史基線」「非阻塞」名義留白。

---

## 九、需 Main 特別注意的衝突與風險

- **不可直接當作新 canonical 的舊檔**：`AMBP/r7/contracts/sbb-acquisition-gate.schema.json`、現行 `evidence/sbb-runtime/decisions/*.json`、現行 `coverage.json`、`tests/test_capability_registry.py:37-41` 的 3 DEFER/63.64 斷言。
- **不可把 `license_coverage 100%` 寫成全 registry 267 筆已審查**：required consumption set 100% 是 gate；其餘 267 名單中未消費 Named 候選保持 `license=null + NOT_REVIEWED_NAMED` 並另行統計，否則就是資料造假。
- **不可用 `python`/`godot` 當作「已安裝/已 qualified」的藉口**：本機工具的 `LOCAL_SMOKE_ONLY` 是事實；formal qualification 不存在時只能維持 local claim ceiling。
- **不可讓 `verify` 改寫 evidence**：`scripts/full_landing_runtime.py:179-188` 現行 verify 會重寫 `coverage.json`，R8 必須拆成純 verify 與 explicit `--write` build。
- **crosswalk 必須是 hard gate**：現行 warnings-only 使 alias/unresolved 可靜默通過；R8 必須 errors 且 fail-closed。
- **三個 capability 的 witness 必須真的被 verifier 重跑**：只寫 JSON 或只存在檔案不算 consumed；`run_capability_witnesses.py --verify` 要 recompute 並比對 digest。

---

## 十、結論

R8 可以不改寫既有遊戲主體而完整關閉 R-B1/B2/B3：先以 v2 schema 把 provider record / registry envelope / decision / capability registry 的層級與狀態講清楚，再做 canonical data migration 與 4 個缺失 provider receipt，接著以 3 個 deterministic native capability 實作消滅 DEFER，最後用單一 canonical SBB builder 產生 32 份 schema-valid decisions 與嚴格 coverage。只要第七節 oracle 全部通過，R-B1/B2/B3 即可由 OPEN 轉 `CLOSED_LOCAL_STRUCTURAL`；在無 formal 證據前仍維持 `formal_qualification=false`，不越權宣稱正式驗收。
