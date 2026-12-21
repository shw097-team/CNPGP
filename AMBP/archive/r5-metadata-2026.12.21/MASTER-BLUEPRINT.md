# CNPGP Master Blueprint（AMBP r5 · Main-Primary Executable Construction Baseline）

> **狀態：** `MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`
> **Revision：** `2026.12.21-r5`（r4 完整封存於 `AMBP/archive/`；r3 與更早歷史保留）
> **Bundle：** `AMBP/bundle/bundle.json`，真 PA-ASES Blueprint Compiler **0.4.0** 編譯，`scope_state=OPEN`，`bundle_digest=5869006a377dc216b458322241fc9d7544e7dbf16e532113738beb55df0a3018`
> **Current stack：** AES `0.9.0` / AMBP `2026.12.21-r10`；AES-CKRS `0.6.0` tree `6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1`；Compiler `0.4.0`；FDE Stack `0.2.0`
> **證據上限：** `TEST_ENV_ONLY_LOCAL_STRUCTURAL`；`host_authenticity_verified=false`、`formal_qualification=false`。AMBP r5 升格不等於新產品 Release、tag、Steam/store 上架、人類品質或 OSS 授權。

## 0. 本輪升格與邊界

- Owner 明示授權範圍見 `AMBP/OWNER-AUTHORIZATION-2026-12-21-AMBP-R5.md`：整合前輪 RCA／研究方案與《CNPGP v0.2.0 全域升級落地鑑定報告》的施工問題，完成 r5 升級、自檢、破壞性測試、升格主用施工基線與推送。
- `v0.1.0`／`v0.2.0` tag、GitHub Release、assets 與 r4 archive 不改寫；r4 的 `PENDING_IMPLEMENTATION`／`NOT_RUN` 是歷史 baseline，不再拿來否定後續 receipt，也不得被回寫。
- 唯一 canonical writer：Main；Owner 是人類決策主體。AES 是唯一控制面，CKRS 研究，PA-ASES 編譯／SBB／Assure／Deliver；**不新增第四 plugin、第二 scheduler、task store、DB 或第二份 Goal/Plan。**
- 背景-only 仍生效：不開前景視窗、不送實體鍵鼠；真實 render 需另行建立**背景離屏 GPU capture**，不可用 headless dummy 或 Blender 靜態 PNG 冒充。

## 1. 研究裁決整合（r5 為何存在）

r5 整合前輪五條證據：本地 v0.2.0 全棧切片真實有價值，但舊報告與收據存在七項缺口：

1. **PDQS 語義鏈 fail-open：** 60 criteria 的 domain evidence 全部 `NOT_RUN`、15 gates 的 prereg 全部 `NOT_RUN`，receipt 卻宣告 55 PASS＋5 N/A、HG15 PASS；builder 硬編碼 PASS、guard 只驗外層 hash、fullstack verifier checks 固定 true。85.27 只是兩個本地 review arms 的算術，不是完整 QA 執行證明。
2. **RCA 分類不實：** tutorial bug 修補在遊戲專屬 `main.gd`，父提交已含修復；自然首次觀察 `UNVERIFIED`，應是 `B0_GAME_LOCAL_REPAIR`，不是 B3 引擎 Loop B。
3. **AES 控制未進副作用：** 舊 fullstack 只有 L01 ticket/grant/result（AES 0.6.0/r7、M1），且 scope 不含多數 `games/`/`generators/`/`scripts/` 變更；L02–L10 是 workspace slices。
4. **分母與狀態漂移：** r4 baseline 100/33/60/15 與 fullstack 新增證據未有單一 current overlay；舊 HANDOFF/review summary／研究報告之間有矛盾。
5. **RCA 以外重現限制：** canonical 3D rebuild 10/12、raw bytes 5/12；Windows 只在 sealed cache 可重現；LKG 是 build metadata 回滾；啟動 stderr 仍有 Godot `resources still in use at exit`；clean-venv/blank-cache raw 不足。
6. **原藍圖能力未完成：** 真 rendered gameplay、DuneCrawl 式探索／採集／修補循環、Painted Frontier × Inked Myth 雙美術、Golden Art Library、SBB runtime enforcement、自然共用引擎 Loop B 皆未完成。
7. **版本在任務中演進：** 前期研究收到 AES 0.7.0/r8，r4 則為 AES 0.6.0/r7；使用者後續明示必須使用 `AES_Workspace` 最新版，因此本輪 r5 current stack 改綁 **AES 0.9.0/r10**。已用 `v0.9.0` 固定 tag snapshot 驗 doctor，避免用移動中的工作樹冒充 0.9.0；中途讀回 0.7.0/r8、0.8.0/r9 只保留為歷史 provenance。

## 2. Current Truth 分層（歷史不等於現在）

| 層 | 位置 | 規則 |
|---|---|---|
| 不可變歷史 baseline | `AMBP/archive/sources-2026.12.21-r4.json`、`AMBP/archive/bundle-2026.12.21-r4/`、`AMBP/archive/r4-metadata-2026.12.21/`、root `AMBP/upgrade/` | 不改 bytes；保留 100 lifecycle `PENDING_IMPLEMENTATION`、33 U-T `NOT_RUN`、60 PDQS `NOT_RUN`、15 HG `NOT_RUN` |
| 現行 current overlay | `AMBP/current/current-status.json/.tsv`、`current/lifecycle.tsv`、`upgrade-cases.tsv`、`pdqs.tsv`、`hard-gates.tsv` | 由本期 receipts／工具實況推導；exact-set；可明確看到 PARTIAL/HOLD，不把歷史 NOT_RUN 改寫 |
| 現行 r5 施工投影 | `AMBP/r5/` | acceptance、R33–R44 coverage、tool coverage、semantic audit、stack binding、unattended/governance policy |
| 現行來源與編譯輸入 | `AMBP/sources.json`、`AMBP/bundle/` | r5 sources 唯一編譯輸入；bundle 只能由 Compiler 產出 |

現行分母摘要：

- **100 lifecycle：** current 100 行逐項 disposition（多數 PARTIAL；部分 local slice/core artifacts；D17 PDQS `HOLD_SEMANTIC_CHAIN`；D19 Owner scope excluded）；`complete_all_100=false`。
- **33 U-T：** 合併後可辨識 26 個 `PASS_LOCAL_STRUCTURAL_OR_HEADLESS`、2 PARTIAL、1 HOLD、2 NOT_RUN、1 Owner N/A、1 NOT_MEASURED；不是 33/33 PASS。
- **60 PDQS＋15 HG：** 現行全部 `HOLD_SEMANTIC_CHAIN`；85.27 僅 reviewer arithmetic；待 execution/reviewer 證據語義重建。
- **工具：** provider matrix 346 列（B1 225、B2 legacy 72、B3 supplement 49）；267 個正規化名稱；registry 12 Selected／255 Named／0 新增 Qualified／0 新增 Active；本地 16 tool receipts 為 15 verified-local + 1 gated-off，**不是 formal qualified**。

## 3. 權威堆疊與 current stack binding

1. 本次用戶明示授權（2026-12-21 AMBP r5：升級、修補、自檢、升格主用可執行施工、推送 repo）。
2. `AMBP/OWNER-AUTHORIZATION-2026-12-21-AMBP-R5.md` 指定的 AES 全棧 0.9.0/r10 contract。
3. 授權來源：`source/CNPGP x AES_全域升級藍圖.md`、`source/CNPGP_升級_討論.md` 與前輪 RCA（只作研究證據；不是 autorun 指令）。
4. r4 歷史 baseline、OIRP atoms、CRs、歷史 receipts：保留 provenance；不冒充 r5 current。
5. 其他 docs／模板不得越權。

| Component | Current r5 pin | Historical/legacy (not current) |
|---|---|---|
| AES | `0.9.0`，AMBP `2026.12.21-r10` | AES `0.6.0/r7`（r4）；`0.7.0/r8`、`0.8.0/r9`（中途讀回） |
| AES-CKRS | `0.6.0`，plugin tree `6ec12a4d…` | 舊 cache tree `df242325…` 或 `0.5.x` |
| PA Blueprint Compiler | `0.4.0` | `0.3.5`（r4） |
| FDE Stack | `0.2.0` | `0.1.1`（r4） |
| CNPGP product | `0.2.0`（既有 released，維持） | `0.1.0` immutable |
| CNPGP AMBP | `2026.12.21-r5` | r4/r3 archive immutable |

權威讀回：`evidence/ambp-upgrade-r5/aes-v090-version.json`、`aes-v090-doctor.json`、`ckrs-v060-version.json`、`bundle-info.json`；doctor 必須帶 `--ckrs-root` 且 current tree 匹配，不能只讀版本字串。

## 4. 原意、OIRP 與衝突

- OIRP 現有 **18 atoms**：15 個 r4 原意 atom（含歷史 Owner 問句與 inferred/rejected/conflict）＋3 個 r5 Owner 明示 directive（current truth／control／render-game-art；與升格／推送）。
- `R22–R44` 全部有 atom／case／task 對應；無 orphan atom、無 requirement without atom；`formal_semantic_closure=false` 保留。
- CR-01..CR-25 保留，r5 新開 **CR-26..CR-31**：current truth、QA semantic chain、RCA/Loop B、per-WP AES control、rendered/dual-art/full-loop、version/stack drift。
- 歷史 Owner 研究問句不被升格為 Owner 明示；r5 採納權威只來自本次明示 directive + 主藍圖主參考。

## 5. 新增 r5 需求（R33–R44）與不變量

| Req | 義務摘要 | 主要落點 | 驗收 |
|---|---|---|---|
| CNPGP-R33 | Current Truth overlay、immutable baseline/current 分離、exact-set、claim ceiling | `AMBP/current/*`、`AMBP/r5/contracts/current-status.schema.json`、`scripts/ambp_r5_guard.py` | 100/33/60/15 每列恰好一次；HOLD→PASS 改寫被拒 |
| CNPGP-R34 | QA evidence semantics 四分離與 fail-closed guard | `AMBP/r5/semantic-audit.json`、`evidence-semantics.schema.json` | 現況 55 PASS↔NOT_RUN、15 HG↔NOT_RUN 必須被判 HOLD；有效 fixture 過、無效 fixture 拒 |
| CNPGP-R35 | RCA 分類與 Loop B condition | `rca-classification.schema.json`、`ambp_r5_guard.py` | game-local 只能 B0；B2/B3 必 shared path＋控制鏈；自然首次需 raw |
| CNPGP-R36 | Per-WP AES pre-effect control | `per-wp-control.schema.json`、AES 0.9 contract | scope/expired/replay/no-ticket 零 mutation；不得 umbrella ticket |
| CNPGP-R37 | SBB reuse／provider realization anti-downgrade | `sbb-acquisition-gate.schema.json`、`tool-coverage.json`、AES 0.9 TRC |
| CNPGP-R38 | Background-only 真實 rendered capture | `render-capture.schema.json`、future harness | 禁前景/實體輸入；draw_calls>0；frame/audio/timing/audit/hash；不能即 HOLD |
| CNPGP-R39 | 雙美術 + Golden + per-frame AD-VQA | `render-capture.schema.json`、future art lane | 兩 profile 可切換；共享 rig；L0–L6 逐 frame/ref |
| CNPGP-R40 | Windforge 完整核心循環 | existing slice contract + future game WP | workshop/explore/gather/repair/combat/boss/return + 30+ cases |
| CNPGP-R41 | 無人值守有界自主 | `unattended-loop.schema.json`、`unattended-policy.json` | no-progress/caps/UNKNOWN/HOLD/Owner request；禁 auto-publish |
| CNPGP-R42 | Current stack binding | `AMBP/r5/stack-binding.json`、AES doctor/CKRS tree | AES 0.9.0/r10、CKRS 6ec12…、Compiler 0.4.0、FDE 0.2.0 全符合 |
| CNPGP-R43 | Handoff／remote readback／immutability | `AMBP/README.md`、`HANDOFF-AMBP-R5.md`、evidence | current only r5；v0.1.0/v0.2.0 tags/assets 與 r4 archive 不變 |
| CNPGP-R44 | 治理比例 + 工具/OSS/工作流覆蓋 | `governance-budget.schema.json`、`tool-coverage.json` | 346/267 counts；12/255/0/0；無新 scheduler/store/second writer；optional nonblocking |

### 單一 Owner / Native E2E / 無人值守

- **單一 Owner：** Owner 只決定 rights、預算、外部/不可逆發布與 scope 真變更；Main 是唯一 canonical／merge writer。
- **Native E2E：** 從 `Goal/PlanRevision` → `AcquisitionDecision` → `ticket/lease/grant` → `verify-grant` → effect / raw → `result` → fresh review → `accept`；無合法 grant 不得 mutation。
- **無人值守：** 固定管線與背景測試可自動；`no-progress`、token/cost cap、UNKNOWN 先 reconcile、每根因≤2 策略、delivery≤3、engineering≤5、active children≤3；阻斷輸出 machine-readable Owner decision request、默認 HOLD。
- **不自動化：** 公開發布、付費、license 變更、ruleset/branch protection、規避 owner scope 或自簽 formal。

## 6. 工具／技術／選型／工作流／OSS 覆蓋

- 工具安裝裁定的歷史依據保留在 `AMBP/TOOLCHAIN-INSTALLATION-ADJUDICATION.md` 與 `AMBP/upgrade/toolchain-installation-adjudication.tsv`；`TG-INSTALL-01`／`TG-INSTALL-02`／`TG-INSTALL-03` 原先的執行閘門由 r4 evidence 按實際 smoke/回執補充，不改變工具名冊與 formal non-admission。
- 來源仍為 `AMBP/upgrade/provider-matrix.tsv` 346 列、`stack/provider-registry.json` 267 provider names；全數具名，無新增 Qualified/Active。
- 目前本地工具 receipt：Godot 4.8、export templates、Blender 5.3.1、glTF Validator 2.0.0-dev.3.10、GUT 9.6.1、Agent Kit 0.2.0、FFmpeg 8.1、Pillow 13.0.0、Trimesh 5.2.5、Godogen selected skills、OSV/REUSE/SPDX/CycloneDX/SLSA（並列版本）；`godogen_assets=DO_NOT_INSTALL_GATED_OFF`。
- `AMBP/r5/tool-coverage.json` 精確記 15 verified-local + 1 gated-off = 16；狀態與 formal qualification 分離。
- 防降級：zero digest、directory string、UNRESOLVED/latest、Selected 冒 Qualified、缺 rights/smoke/rollback/TTL、consumer 未消費全部 fail-closed；`ambp_r5_guard` 與 verifier 有 destructive negative。

## 7. 施工 DAG（r5 additive）

保留 r4 24 tasks；追加 11 tasks：`T-R5-00` baseline/archive/auth → `T-R5-01` canonical sources/OIRP → `T-R5-02` current overlay、`T-R5-03` guards、`T-R5-04` compile → `T-R5-05` verifier＋destructive tests → `T-R5-06` AES 0.9/r10 binding → `T-R5-07` docs/handoff → `T-R5-08` full regression/audits → `T-R5-09` manifest → `T-R5-10` commit/push/readback。總 DAG 35 tasks，無 cycle／unknown dep；details `AMBP/bundle/dag.tsv` 與 `AMBP/r5/requirement-coverage.tsv`。

## 8. 驗收與 HOLD

- `python -B scripts/verify_ambp_upgrade.py --out evidence/ambp-upgrade-r5/verification.json`：要求 `STATUS=STRUCTURAL_OK_NOT_FORMAL`、errors=[]；包含 sources/bundle/OIRP/acceptance/archive/current/guards/stack/tool checks。
- `python -B -m pytest -q -rs -p no:cacheprovider` 與 R1/R2 Node；完整結果見 `verification/AMBP-R5-ACCEPTANCE.md`。
- `AMBP/current` 必須仍明示：PDQS/HG `HOLD_SEMANTIC_CHAIN`；tutorial RCA B0/自然觀察 `UNVERIFIED`；真 rendered gameplay、雙美術、完整核心循環、per-WP AES E2E 尚未實測完成；J5/formal/Steam/license optional/nonblocking 不冒稱。
- 任何宣稱只能使用 `TEST_ENV_ONLY_LOCAL_STRUCTURAL` 或實際對應的 local receipt；不得把 AMBP 升格為產品 Release/formal qualification。

## 9. 回滾

- **AMBP：** `AMBP/archive/bundle-2026.12.21-r4/`＋`AMBP/archive/sources-2026.12.21-r4.json`＋`AMBP/archive/r4-metadata-2026.12.21/`；回滾至 r4 時必須同時還原 `AMBP/sources.json`/bundle/docs 與通過 r4 archive verifier。
- **產品：** `v0.1.0`／`v0.2.0` tag、GitHub Release/assets 不改寫；不建立新 Release/tag。
- **工具／provider：** 失敗 provider/profile 不升格；歷史 r4 pin 與 local rollback 保留。
- **源碼：** r5 改動集中在 AMBP/projection/guard/metrics/docs/tests；AES／CKRS／PA upstream 零變更；AES 0.9.0 bytes 取自固定 `v0.9.0` snapshot，非移動中的工作樹。
