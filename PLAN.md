# CNPGP Execution Plan（JIT / 動態 DAG）

> **Current AMBP r7（2026-12-22）：** 本檔保留原產品施工歷史投影；AMBP r7 audit-gap remediation 契約見 `AMBP/MASTER-BLUEPRINT.md`、`AMBP/bundle/dag.tsv`、`AMBP/r7/requirement-coverage.tsv`、`AMBP/current/current-status.json`、`research/repair-r7-2026-12-22-r2/PLAN.md`。r7 綁 AES 0.9.0/r10；舊 r4/r5/r6 與 target HOLD 段落不是 current。現行產品發布為 `v0.2.1`；其 DAG 見本檔末段，歷史 `v0.2.0` release DAG 保留作 provenance。

本計畫是 Native Goal/Plan 的可讀投影；施工狀態以 `TASKS.md` 與 AES ledger 為準。只有前置驗收通過且 write scope 不重疊的節點可以被 materialize；任何 requirement/oracle/build 變更都使受影響下游證據 stale。

| ID | Depends on | Lane | Write scope | 目標 | 退出條件 |
|---|---|---|---|---|---|
| T01 | — | main | `research/`, `evidence/loop/` | CKRS brief/JIT/搜尋研究、泛用 scope 與 baseline 准入 | report audit + manifest；AES/CKRS readback |
| T02 | T01 | main | `AMBP/`, `acceptance/` | 編制 CNPGP AMBP、四 PACK、sources、ledger | 真 PA compiler bundle + 正負檢查 |
| T03 | T02 | main | `contracts/`, `profiles/`, `stack/` | CAC、domain schema、game-neutral profile、provider lock | schema / 反例 / fail-closed 檢查 |
| T04 | T03 | main | `src/cnpgp/`, `generators/` | 引擎核心：identity/preflight/asset/triage | 單元/性質/反例全綠 |
| T05 | T04 | main | `src/cnpgp/` | checkpoint、E01–E12、admission/rollback、experience | 故障邊界/狀態機/恢復測試 |
| T06 | T05 | main | `src/cnpgp/`, `scripts/` | evidence exact-set、verify、package、CLI | CLI 真跑、tamper 拒絕、wheel/sdist |
| T07 | T03 | game-r1 | `games/spectrum-harbor/` | 原創 2D puzzle `光譜港` 完整 DEMO | 真瀏覽器完整 journey + save + 視聽 |
| T08 | T03 | game-r2 | `games/neon-tactics/` | 異質原創 2.5D tactical autobattler `霓虹戰術：電路前哨` | 真瀏覽器 journey + 同 core 證據 |
| T09 | T06,T07,T08 | main | `aes-dogfood/`, `evidence/` | AES 真 CLI：goal/plan/round/effect/loop | 實際 receipts、UNKNOWN reconcile、stale 負測 |
| T10 | T07,T08 | verifier | `evidence/browser/` | Edge/CDP 真實點擊、截圖、console/perf | 0 console error；每遊戲完整可重現流程 |
| T11 | T06,T09,T10 | verifier | `verification/`, `evidence/loops/` | F/NL/G 對照、RCA、修補、回歸、審查 | 5 次上限內全綠；optional 非阻斷依 Owner ruling 記錄 |
| T12 | T11 | main | `dist/`, `docs/`, `.github/`, 全 repo | FDE candidate package、manifest、GitHub | repo remote readback + secret scan 0 |

## LOOP 協議

`實作 → 實跑/檢測 → 獨立審查 → CKRS 研究/RCA → 最小修補 → 回歸 → 驗收`

每輪必須保存：命令、cwd、exit、stdout/stderr、輸入/產物 digest、失敗分類、根因狀態、修改範圍、回歸結果。迭代上限 5；不因重開 session、改名稱或新 goal 重置。

## AMBP r4 Upgrade DAG（2026-12-21 additive）

真 compiler DAG 投影見 `AMBP/bundle/dag.tsv`；本次只完成 T-U00–T-U04 的 AMBP/契約/profile/guard/驗證工作，T-U05–T-U11 為後續可施工但 NOT_RUN 的遊戲生產節點。

> 歷史註記：上句保留 r4 施工當下狀態；T-U05–T-U11 已由後續 Full-Stack LOOP 完成本地驗證，見下方 `v0.2.0 Release Promotion DAG` 與 `verification/FULLSTACK-2026-12-21.md`，不要把本節 NOT_RUN 誤讀為現行未完成阻斷。

| Task | Depends | 狀態 | 範圍／退出 |
|---|---|---|---|
| T-U00 | — | VERIFIED_LOCAL_STRUCTURAL_R4 | r3 archive 驗證、r4 baseline 77→addendum 87 Python/12 Node/Edge 15 screenshots |
| T-U01 | T-U00 | VERIFIED_LOCAL_STRUCTURAL_R4 | CAC r4 0.6.0/r7 migration、lock 非零實際 digest、provider registry |
| T-U02 | T-U01 | VERIFIED_LOCAL_STRUCTURAL_R4 | R22–R32、OIRP、真 compiler bundle、CKRS strict audit |
| T-U03 | T-U01,T-U02 | VERIFIED_LOCAL_STRUCTURAL_R4 | SBB/acquisition/provider/PDQS/AD-VQA schema 與反例 |
| T-U04A | T-U03 | VERIFIED_LOCAL_STRUCTURAL_R4 | Godot Hybrid `SELECTED_NOT_QUALIFIED` profile（null lock）＋domain guard＋安裝裁定 `TOOLCHAIN-INSTALLATION-ADJUDICATION` |
| T-U04B / TG-INSTALL-01 | T-U04A | VERIFIED_LOCAL_TOOL_SMOKE | Godot 4.8/templates、Blender 5.3.1、glTF Validator、GUT 9.6.1、Agent Kit 0.2.0、FFmpeg 8.1 隔離安裝＋positive/negative/rollback；見 `evidence/toolchain-install/` |
| TG-INSTALL-02 | T-U04B | VERIFIED_LOCAL_CR25_OFF | Pillow/Trimesh/Godogen selected skills smoke；`godogen_assets=DO_NOT_INSTALL_GATED_OFF` |
| TG-INSTALL-03 | T-U04B | VERIFIED_LOCAL_SUPPLY_TOOLS | OSV-Scanner/REUSE/SPDX tools/CycloneDX/SLSA verifier 本地安裝與正負 smoke；SBOM/SCA/授權檢查證據在 `evidence/supply-chain/` |
| T-U05–T-U07 | 依 DAG | VERIFIED_LOCAL_HEADLESS_OR_FROZEN_HASH | Godot headless adapter/graybox、12 GLB 3D AAF（validator/tamper）、Windforge headless Engine Input 旅程；見 `verification/FULLSTACK-2026-12-21.md` |
| T-U08–T-U11 | 依 DAG | VERIFIED_LOCAL_COMPLETE | T-U08 local review arms PDQS/HG/AD-VQA 全過門檻；T-U09 supply+private delivery/rollback/SBOM；T-U10 natural RCA/舊遊戲回歸/Frost Lantern holdout；T-U11 依 Owner ruling 自動測試不改規則 |

每個節點退出前必須跑 `scripts/verify_ambp_upgrade.py`、原生 tests、secret scan（有限範圍）並保存 raw；不得以文件或工具表冒稱實作 PASS。AES M1 控制鏈 observation：T-U00 result 後 next 等待（B5 local seam），T-U01–T-U04 只記 workspace 驗證，不偽造第二張 AES ticket。

## Active Additive JIT DAG — 2026-12-21 Full-Stack Construction

狀態以 `TASKS.md`、`evidence/loops/2026-12-21-fullstack/plan.json` 與最新 receipts 為準。節點只有在依賴已完成且 write scope 不重疊時才可前進；任何來源、契約、build 或 receipt digest 變更都使下游證據 stale。

| Node | Depends on | Lane / write scope | 目標 | 退出條件 |
|---|---|---|---|---|
| L00 | — | main / `evidence/loops/2026-12-21-fullstack/`, `GOAL.md`, `PLAN.md`, `TASKS.md` | 跨 session intake、native Goal、JIT DAG、AES M1 輸入 | plan JSON 可讀、DAG 無環、goal/plan/tasks 對齊 |
| L01 / T-U04B | L00 | main / `.toolchain/`(ignored), `evidence/toolchain-install/`, `stack/`, `profiles/` | TG-INSTALL-01：實際安裝/嘗試 7 工具、checksum/license/smoke/negative/rollback | 7/7 有 local receipt 或具名 blocked fallback；gate verifier PASS_LOCAL |
| L02 / TG-INSTALL-02 | L01 | main / `.toolchain/`(ignored), `evidence/toolchain-install/`, `stack/` | Pillow/Trimesh/Godogen attempt、CR-25 明示裁決 | 4/4 disposition；godogen_assets 不 silent pending |
| L03 / T-U05 | L01 | main / `src/cnpgp/`, `contracts/`, `tests/`, `scripts/`, `games/windforge-expedition/` | Godot adapter、灰盒 runtime、真輸入事件/replay/export 接縫 | adapter tests + Godot headless graybox + 舊 games 回歸 |
| L04 / T-U06 | L01,L02,L03 | main / `generators/`, `games/windforge-expedition/`, `evidence/assets-3d/` | AAF-CN 3D recipe、GLB/UV/rig/animation/collision/LOD/provenance | Blender 生成＋glTF Validator accept、malformed reject、determinism |
| L05 / T-U07 | L03,L04 | main / `games/windforge-expedition/`, `evidence/windforge/` | 原創 Windforge Expedition vertical slice | 1 玩家/2 敵人/1 boss/2–3 升級/start-tutorial-death-retry-save-end 可実行 |
| L06 / T-U08 | L05 | main / `evidence/windforge/`, `verification/` | PDQS/HG/AD-VQA/local review | 60 criteria exact、HG15 PASS、AD-VQA 6/6 PASS、review scores floors 通過、guard ok |
| L07 / T-U09 | L02,L06 | main / `evidence/delivery-fullstack/`, `stack/` | TG-INSTALL-03 supply tools、Windows export、private install/LKG/SBOM | 5/5 tool smokes、CycloneDX/SPDX/OSV/REUSE/SLSA receipts、export/install/rollback/readback 通過 |
| L08 / T-U10 | L07 | main / `evidence/dogfood/`, `evidence/holdout/`, `games/frost-lantern/` | 自然 defect RCA、舊 games regression、第三款 Frost Lantern sealed holdout | RCA discrimination 通過、舊遊戲 Node tests pass、5/5 holdout + manifest exact verify |
| L09 / T-U11 | L07,L08 | main / `verification/`, `docs/` | 自動測試與 Owner ruling 落實 | 所有自動測試通過；規則未改、published v0.1.0 未動；optional non-blocking 記錄在 owner-ruling |
| L10 | L01–L09 | main / 全 repo evidence/docs/hygiene | 獨立審查、CKRS audit、secret scan、manifest、commit/push/readback | fresh reviewer 收據、回歸、無 secrets、remote SHA 讀回 |

LOOP 上限：本 additive 迴圈最多 5 次工程迭代；同一根因最多 2 策略。UNKNOWN effect 先 reconcile；任何 gate 未過不得越級宣稱下游 PASS。

## Historical v0.2.0 Release Promotion DAG（2026-12-21；immutable；非 current）

Goal：將已本地驗證的全棧版本升格為 CNPGP `0.2.0`、併入 main、發布 `v0.2.0` 與上傳證據，並完成 README/AGENTS 重構；`v0.1.0` 歷史 immutable。詳細 JSON：`evidence/release-v0.2.0/plan.json`。

| Node | Depends | Lane / scope | 退出條件 |
|---|---|---|---|
| R00 | — | main / `evidence/release-v0.2.0/`、`AMBP/OWNER-AUTHORIZATION...` | Owner 授權、goal、plan、DAG 建立 |
| R01 | R00 | main / `src/cnpgp/`、`pyproject.toml`、manifests、`stack/`、`profiles/` | 版本／release status bump；lock/profile/receipt 一致；history 不改寫 |
| R02 | R01 | main / `scripts/build_dist.py`、`dist/`、`plugin-dist/` | `build_dist.py` 通過；wheel/plugin/full zip 與 hashes 產生；zip 無 ignored binaries |
| R03 | R02 | main / `.tmp/`（ignored）、`evidence/release-v0.2.0/` | clean venv wheel readback、plugin CLI readback、v0.1.0→v0.2.0→v0.1.0 private LKG rollback |
| R04 | R02 | main / `evidence/release-v0.2.0/` | pytest、R1/R2 Node、holdout、fullstack/AMBP/adjudication verifiers 全 PASS |
| R05 | R01 | main / `README.md`、`AGENTS.md`、`RELEASE-v0.2.0.md`、docs | 首頁與 agent entry 完整重構；v0.2.0 狀態、全棧、權威、邊界、命令一致 |
| R06 | R03,R04,R05 | main / `DELIVERY-MANIFEST.json`、`evidence/release-v0.2.0/` | delivery manifest、release verifier、secret scan PASS |
| R07 | R06 | main / git、GitHub | commit、push main、tag `v0.2.0`、GitHub Release＋assets 上傳 |
| R08 | R07 | main / `evidence/release-v0.2.0/remote-readback.json` | main/tag/Release/assets 遠端讀回並上推證據 |

## v0.2.1 Release Promotion DAG（2026-12-22）

Goal：將 AMBP r7 audit-gap 全量修補版本升格為 CNPGP `0.2.1`、併入 main、發布 `v0.2.1` 與上傳證據，並完成 README/AGENTS release docs 對齊；`v0.1.0`、`v0.2.0` 歷史 tags／Releases／assets 與 AMBP archive immutable。詳細 JSON：`evidence/release-v0.2.1/plan.json`。

| Node | Depends | Lane / scope | 退出條件 |
|---|---|---|---|
| R00 | — | main / `evidence/release-v0.2.1/`、`AMBP/OWNER-AUTHORIZATION...` | Owner 明確授權、goal、plan、DAG 建立 |
| R01 | R00 | main / `src/cnpgp/`、`pyproject.toml`、manifests、`stack/`、`profiles/`、contracts | 版本／release status bump 為 `0.2.1`；lock/profile/receipt 一致；歷史不改寫 |
| R02 | R01 | main / `scripts/build_dist.py`、`dist/`、`plugin-dist/` | `build_dist.py` 通過；wheel/plugin/full zip 與 hashes 產生；保留 0.1.0／0.2.0 歷史 dist；zip 無 ignored binaries |
| R03 | R02 | main / `.tmp/`（ignored）、`evidence/release-v0.2.1/` | clean venv wheel readback、plugin CLI readback、v0.1.0→v0.2.1→v0.1.0 private LKG rollback |
| R04 | R02 | main / `evidence/release-v0.2.1/` | pytest、R1/R2 Node、full-landing/AMBP/fullstack/adjudication verifiers 全 PASS |
| R05 | R01 | main / `README.md`、`AGENTS.md`、`RELEASE-v0.2.1.md`、docs | 首頁與 agent entry 完整對齊 v0.2.1 狀態、全棧、權威、邊界、命令 |
| R06 | R03,R04,R05 | main / `DELIVERY-MANIFEST.json`、`evidence/release-v0.2.1/` | delivery manifest、release verifier、secret scan PASS |
| R07 | R06 | main / git、GitHub | commit、push main、tag `v0.2.1`、GitHub Release＋6 assets 上傳 |
| R08 | R07 | main / `evidence/release-v0.2.1/remote-readback.json` | main/tag/Release/assets 遠端讀回並上推證據 |
| R09 | R08 | main / `HANDOFF.md`、`TASKS.md`、hygiene |  session closeout、憑證 helper 清理、工作樹乾淨、goal complete |
| R10 | R06 | main / `stack/`、`profiles/`、`evidence/toolchain-install/`、`scripts/verify_release.py`、repo hygiene | post-release audit：同步 lock/profile/update 雜湊與 engine digest basis；release verifier 強制 toolchain bindings；清理 `.tmp`/`__pycache__`；記錄 `audit-remediation.json` |

## Active Additive LOOP — 2026-12-22 AES 全棧 v0.2.1 稽核與修補

- Mission：`CNPGP-V021-AES-FULLSTACK-LOOP-2026-12-22`（AES 0.9.0/r10 M1 local receipts、4 個唯讀子代理並行、JIT 動態 DAG）。
- 結果：`V021_AUDIT_REPAIRED_WITH_RECORDED_RESIDUALS`；報告 `research/audit-v021-2026-12-22/AUDIT-REPORT.md`、`findings.json`；收據 `evidence/loops/2026-12-22-aes-fullstack-loop-v021/`。
- 修補：D1–D11（MASTER-BLUEPRINT/README/sources 漂移、真 Compiler 0.4.0 重編 AMBP r7 bundle digest `393f3241096759ae797e721c9e51bdd13114408d2cd526632aef7d3344bd5b50`、還原 main 上被改寫的 `dist/cnpgp-0.2.0-*` 歷史 bytes、machine_summary/OIRP/coverage atoms/semantic-audit 修正、GPCR 23-capability registry + crosswalk + verifier + 7 tests）。
- 回歸：pytest 90 passed；Node R1 5/5、R2 7/7；full-landing/guard/release/ambp/fullstack/adjudication/domain/capability verifiers PASS；secret scan 0。
- 未關閉殘留（OPEN_BLOCKING／RECORDED，見 findings.json）：R-A1 33 U-T 無獨立 raw 證據、R-A2 case/task 級追溯模板化、R-A3 64/83 acceptance 為歷史 baseline、R-B1 SBB decisions 不合 domain schema／provider_state 衝突、R-B2 provider schema 未被驗證、R-B3 license coverage 63.64% + 3 DEFER、R-C1 lifecycle 模板、R-D1 checkrun_contract 舊 HOLD、R-D2 文件/時間戳/skills 殘留。
- 邊界：v0.2.1 tag/Release/assets 不改寫；本輪為 main 上 post-release 修補；`TEST_ENV_ONLY_LOCAL_STRUCTURAL`，不宣稱 formal qualification/J5/host/Steam/OSS。

## v0.2.2 Release Promotion（2026-12-22；Main 唯一 writer）

- Owner 明確授權：將 2026-12-22 AES 全棧 LOOP 審查修補後的升級內容升格為主用 `CNPGP 0.2.2`（`MAIN_PRIMARY_RELEASED_V0_2_2`），併入 main、建立 annotated tag / GitHub Release `v0.2.2` 並上傳 6 assets；`v0.1.0`、`v0.2.0`、`v0.2.1` tags/Releases/assets 保持 immutable。
- 內容：AMBP r7 truth repair（bundle digest `393f3241096759ae797e721c9e51bdd13114408d2cd526632aef7d3344bd5b50`）、D1–D11 修補（MASTER-BLUEPRINT/README/sources/machine_summary/OIRP/coverage atoms/semantic-audit）、還原 `dist/cnpgp-0.2.0-*` 歷史 bytes、GPCR 23-capability registry + provider identity crosswalk + verifier（7 tests）、`verify_release.py` manifest check 修正、README/AGENTS 完整重構。
- 驗證：pytest 90 passed、Node R1 5/5 R2 7/7、full-landing/guard/capability/adjudication/release verifiers PASS、secret scan 0。
- 授權：`AMBP/OWNER-AUTHORIZATION-2026-12-22-RELEASE-v0.2.2.md`；Release notes：`RELEASE-v0.2.2.md`；證據：`evidence/release-v0.2.2/`。
- 遠端發布（2026-12-22）：release commit `556dec3a5c22a6a988dc3b4b75423ff95ae80a9a`；annotated tag `v0.2.2` object `7b5bfff7503a46999a6fd022cb178517529efece`；GitHub Release id `492747830` <https://github.com/shw097-team/CNPGP/releases/tag/v0.2.2>；wheel/plugin ZIP/full ZIP/SHA256SUMS/ARTIFACTS/DELIVERY-MANIFEST 共 6 assets 已上傳；`git ls-remote` 讀回 main `556dec3…`、歷史 v0.1.0/v0.2.0/v0.2.1 tags 未變；見 `evidence/release-v0.2.2/remote-readback.json`。
- 殘留：`research/audit-v021-2026-12-22/findings.json` 的 OPEN_BLOCKING/RECORDED 項維持明列，不冒充全域完成或 formal qualification。
<!-- R8-CURRENT-TRUTH -->
## R8 CURRENT TRUTH (2026-12-23)

- AMBP revision: `2026.12.23-r8` · verification `CNPGP_FULL_LANDING_VERIFIED_LOCAL_R8` · bundle digest `04ea206f25d89f4da8fda26b1fc6f93a47d1964edbe6b66e7452ca7ec03db5f6`.
- Current truth: `AMBP/current/current-status.json`, `AMBP/r8/requirement-coverage.tsv`, `AMBP/r8/acceptance-cases.tsv`, `docs/CURRENT-TRUTH-INDEX.md`.
- Toolchain: AES 0.11.0/r12 · AES-CKRS 0.6.0 explicit (0.7.0 cache drift recorded, not consumed) · Blueprint Compiler 0.5.0 skill + pa-ases 0.1.0 runtime · FDE Stack 0.4.0 skill contract.
- Product release remains `v0.2.2` / `MAIN_PRIMARY_RELEASED_V0_2_2`; tags and release assets `v0.1.0`..`v0.2.2` immutable.
- All R-A1..R-D2 audit residuals closed with local evidence under `evidence/r8/`; no core gap/DEFER/candidate remains. External independent evaluation/J5/host signature/Steam/OSS license/protected CI are optional nonblocking and are not claimed passed.
