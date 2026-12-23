# CNPGP Master Blueprint（AMBP r7 · Audit-Gap Full Remediation · v0.2.1）

> **狀態：** `MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`；驗證狀態 `CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7`
> **Revision：** `2026.12.22-r7`（r4、r5、r6 完整封存於 `AMBP/archive/`；不改寫歷史 bytes）
> **Bundle：** `AMBP/bundle/bundle.json`，真 PA-ASES Blueprint Compiler **0.4.0** 編譯，`scope_state=OPEN`，`bundle_digest=393f3241096759ae797e721c9e51bdd13114408d2cd526632aef7d3344bd5b50`
> **Current stack：** AES `0.9.0` / AMBP `2026.12.21-r10`；AES-CKRS `0.6.0` tree `6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1`；PA Blueprint Compiler `0.4.0`；FDE Stack `0.2.0`
> **Product release：** v0.2.2 `MAIN_PRIMARY_RELEASED_V0_2_2`（tag/GitHub Release `v0.2.2`；歷史 `v0.2.1`、`v0.1.0`／`v0.2.0` immutable）
> **證據上限：** `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`；`host_authenticity_verified=false`、`formal_qualification=false`。

## 0. 授權與邊界

- Owner 明示授權（`AMBP/OWNER-AUTHORIZATION-2026-12-22-AMBP-R7.md`）：把《CNPGP x AES_全域升級藍圖》、《CNPGP v0.2.0 全域升級落地鑑定報告》缺口與外部工具整合規劃完整全量落地；不留本 local scope 的候選、PLANNED、未實作能力、runtime 缺口或 target HOLD。
- Owner 另於 `AMBP/OWNER-AUTHORIZATION-2026-12-22-RELEASE-v0.2.1.md` 授權升格並發布 `v0.2.1`（tag/Release/6 assets）。
- 唯一 canonical writer：Main；原生子代理只讀研究／review；不新增第四 plugin、第二 scheduler、task store、DB 或第二份 Goal/Plan。
- 外部平台提交（Steam AppID/store submission）、保護 CI/ruleset/required checks、host attestation/J5/formal qualification、OSS 授權選擇仍屬外部 Owner 權限範圍，不冒充完成，也不作為 local full-landing 的產品功能缺口。
- 歷史保護：`v0.1.0`／`v0.2.0` tag、GitHub Release、assets、`AMBP/archive/*` r4/r5/r6 bytes 全部 immutability 檢查通過；`dist/cnpgp-0.2.0-*` 已由 `v0.2.0` tag 還原為原始 bytes。

## 1. r7 已落成的關鍵實作（對應 v0.2.0 鑑定報告缺口）

| 前輪缺口 | r7 實際落地 | Same-build／可重放證據 |
|---|---|---|
| 雙核心美術只有契約 | 同一 Godot build 以 F2 切換 **Painted Frontier**／**Inked Myth**；獨立 shader、palette、環境光與 UI palette，共享原創 mesh/rig/animation | `games/windforge-expedition/scripts/art_direction.gd`、`shaders/*.gdshader`、`evidence/art-direction/report.json`、`evidence/golden-art/` |
| 真實 rendered capture 未執行 | **背景-only 真實 GPU render**：Godot Windows ANGLE/OpenGL3，隱藏／離屏；OS window audit 證明非前景；`draw_calls_max=271`、24 keyframes × 2 profiles、真實 audio、frame-time/p95、bridge `InputEventKey` | `scripts/render_capture.py`、`scripts/run_rendered_journey.py`、`scripts/capture_window_audit.py`、`evidence/render-capture/`、`verification/PERFORMANCE-BUDGET.json` |
| Windforge 僅競技場 slice | **完整 action-workshop loop**：三區探索 → scrap/aether/gear 採集 → 三級 workshop 修復 → 戰鬥 → 三次 boon → Mire Colossus → extraction lift → END；death/retry、save/load、corrupt 拒絕 | `games/windforge-expedition/scripts/core/game_state.gd`、`contracts/slice.json`、`contracts/gameplay-cases.json`；GUT 10/10、gameplay 40/40、rendered journey `journey_complete=true` |
| PDQS PASS 與 NOT_RUN 矛盾 | **Execution-first QA**：60 criteria／15 HG 每條 execution record + raw_ref + subject/build digest；2 個 fresh local review arms 保守 min；`cnpgp_domain_guard.py` fail-closed；門檻強制 85/75/80 | `scripts/build_full_landing_qa.py`、`scripts/cnpgp_domain_guard.py`、`evidence/windforge/qa/execution-records.json`、`evidence/windforge/pdqs-receipt.json`、`AMBP/r7/semantic-audit.json` |
| AES 只有 L01 umbrella ticket | **Per-WP AES 0.9.0/r10 E2E**：F02–F10 各自獨立 M1 單任務 mission，各有 GoalBinding/PlanRevision/activation/ticket/grant/lease、verify-grant ALLOW、wrong-scope DENY、record-result | `scripts/aes_per_wp.py`、`evidence/full-landing-2026-12-21/aes/state.db`、`AMBP/r7/per-wp-aes-e2e.json` |
| SBB/provider 停留在 schema | **執行期 SBB runtime**：9 個 WP AcquisitionDecision，provider refs、exact pin、nonzero digest、rights/license/smoke/rollback/TTL 檢查；缺件 fail-closed | `src/cnpgp/full_landing.py`、`scripts/full_landing_runtime.py`、`evidence/sbb-runtime/decisions/*.json`、`evidence/sbb-runtime/coverage.json` |
| AD-VQA 只是 JSON 模板 | **Golden Art Library + Reference Pack**：真實 rendered golden entries、SHA/metrics、contact sheet、原創 rights/negative constraints；6 資產 L0–L6 真 frame refs | `generators/reference-pack/`、`evidence/golden-art/`、`evidence/windforge/ad-vqa/` |
| RCA 與有界自主只在文字 | 可執行 `classify_rca()`（game-only 強制 B0、B2/B3 需 shared/core paths + control refs）與 `unattended_step()`（no-progress/caps/UNKNOWN/auto_publish fail-closed） | `src/cnpgp/full_landing.py`、`tests/test_full_landing_runtime.py`、CLI `python -B -m cnpgp full-landing ...` |
| 100 lifecycle／33 U-T current 不完整 | `AMBP/current/` derived overlay exact-set：100 lifecycle、33 U-T、60 PDQS、15 HG；`evidence/lifecycle/<id>.json` item-specific receipts | `AMBP/current/current-status.json`、`AMBP/current/*.tsv`、`evidence/lifecycle/` |
| Store kit／履歷未備 | 本地 store readiness：9 張真實 rendered screenshots、原創文案、AI-content disclosure、FFmpeg trailer；不虛構 AppID | `evidence/store-kit/` |

## 2. 需求全量追溯（R01–R63）

- r4 基線：`CNPGP-R01`–`R21`（核心契約、兩款原創遊戲、AES／CKRS／供應鏈／交付）。
- r5 additive：`CNPGP-R22`–`R32`（historical pin compatibility、OIRP、SBB reuse-first、Godot Hybrid profile、AD-VQA/PDQS、provider lock、原創 E2E、LOOP B）。
- r6 additive：`CNPGP-R33`–`R44`（Current Truth、QA 語義、RCA 分類、per-WP AES、SBB runtime、background render、雙核心美術、Windforge 完整循環、有界自主、stack binding、治理覆蓋）。
- r6 full-landing：`CNPGP-R45`–`R57`（雙美術、背景-only capture、Windforge 完整循環、execution-first QA、per-WP E2E、SBB runtime、Golden Art、current truth、bounded autonomy、RCA fail-closed、store-kit、全量回歸、remote handoff）。
- r7 audit-gap remediation：`CNPGP-R58`–`R63`（PDQS 85/75/80 不得降級、真實命令 QA evidence、WASAPI 音訊/延遲/目標硬體、lifecycle item-specific evidence、traceability/current truth 修復、全量回歸/交付/不可變）。

逐列追溯：`AMBP/r7/requirement-coverage.tsv`、`AMBP/r7/acceptance-cases.tsv`（63 requirements／83 acceptance cases／56 DAG tasks／24 OIRP atoms）、`AMBP/r7/semantic-audit.json`。

## 3. 權威堆疊與工具邊界

1. Owner 當輪明示授權（`AMBP/OWNER-AUTHORIZATION-2026-12-22-AMBP-R7.md`、`AMBP/OWNER-AUTHORIZATION-2026-12-22-RELEASE-v0.2.1.md`）。
2. AES 0.9.0/r10 實際 CLI（version/doctor、plan import-native、orchestrate activate/next/grant/verify-grant/record-result）與 CKRS 0.6.0 matching tree。
3. PA-ASES Blueprint Compiler 0.4.0 真編譯 `AMBP/sources.json` → `AMBP/bundle/`；FDE Stack 0.2.0。
4. 歷史 `AMBP/archive/`、`v0.1.0`／`v0.2.0` tags/Release/assets immutable。

工具鏈治理：保留 `TG-INSTALL-01/02/03` 本地 smoke 收據與 `AMBP/TOOLCHAIN-INSTALLATION-ADJUDICATION.md`；`stack/provider-registry.json` 維持 267 provider 名冊（12 Selected／255 Named／0 新增 Qualified／0 新增 Active），`godogen_assets=DO_NOT_INSTALL_GATED_OFF`。能力層 catalog／coverage 與 provider identity crosswalk 見 post-release audit-loop 修補（`stack/capability-registry.json`、`research/audit-v021-2026-12-22/AUDIT-REPORT.md`）；不把 Selected/Installed 升格 formal Qualified。

## 4. 現行 QA／效能／證據口徑

- PDQS 門檻強制 `overall>=85`、每適用域 `>=75`、Q02/Q03/Q04/Q06 `>=80`；A7/B7 兩個 fresh review arms 保守最小值 weighted **85.20**、domain min **82**、critical min **84**、Hard Gates **15/15 PASS**；Q11.1–11.5 為 preregistered Owner N/A。
- 75 條真實命令紀錄（60 criteria + 15 gates），`command / argv / cwd / exit / raw stdout SHA-256` 完整；`evidence/windforge/qa/execution-records.json`、`evidence/windforge/qa/raw/`。
- Render/audio：背景-only hidden/offscreen Godot 4.8 ANGLE（GTX 1080）、WASAPI、24 frames × 2 art profiles、audio sync skew 0、input latency mean 0.178/0.212ms、mean frame 18.2–18.4ms、p95 16.666ms、約 54fps、draw_calls_max 271。
- AD-VQA：6 原創資產 × L0–L6，真實 rendered goldens、rights、reference packs；非人類主觀喜好證明。
- 效能／輸出日誌屬 `TEST_ENV_ONLY`；external host attestation/J5/Steam/OSS license 屬未宣稱外部範圍，不是 local HOLD。

## 5. 主要驗證命令

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "$PWD\src"
python -B scripts\verify_full_landing.py --out evidence\full-landing-2026-12-21\verification.json
python -B scripts\ambp_full_landing_guard.py
python -B scripts\cnpgp_domain_guard.py --out evidence\windforge\pdqs\guard-result.json
python -B scripts\verify_release.py
python -B scripts\secret_scan.py --root .
python -B -m pytest -q -rs -p no:cacheprovider
node --test games\spectrum-harbor\tests\logic.test.mjs
node --test games\neon-tactics\tests\sim.test.mjs
```

## 6. 歷史／回滾

- r6 archive：`AMBP/archive/sources-2026.12.21-r6.json`、`AMBP/archive/bundle-2026.12.21-r6/`、`AMBP/archive/r6-metadata-2026.12.21/`（immutable）。
- r5 archive：`AMBP/archive/sources-2026.12.21-r5.json`、`AMBP/archive/bundle-2026.12.21-r5/`、`AMBP/archive/r5-metadata-2026.12.21/`。
- r4 archive：`AMBP/archive/sources-2026.12.21-r4.json`、`AMBP/archive/bundle-2026.12.21-r4/`、`AMBP/archive/r4-metadata-2026.12.21/`。
- 產品回滾：歷史 tag／Release `v0.2.0`、`v0.1.0`（immutable）；private delivery 回滾見 `evidence/release-v0.2.1/lkg-rollback.json`。

## r7 Audit-Gap Remediation Addendum（單次）

- PDQS thresholds frozen at 85/75/80; no downgrade accepted.
- QA execution records include actual command/argv/cwd/exit/raw stdout SHA; reviewers bind subject/build.
- WASAPI audio, audio cue sync, input latency and declared local target hardware evidence are in `evidence/repair-r7-2026-12-22/`.
- All 100 lifecycle entries point to `evidence/lifecycle/<id>.json`.
- Post-release audit-loop amendment (2026-12-22): fixed stale glossary/hosts/non-goals text in `AMBP/sources.json` and recompiled with the real Compiler 0.4.0; current bundle digest is the value in the header above.


## R8 AES Full-Stack Full Remediation Addendum

- Revision `2026.12.23-r8` binds the actual mounted toolchain: AES 0.11.0 / AMBP 2026.12.22-r12, AES-CKRS 0.6.0 explicit, Blueprint Compiler 0.5.0 skill contract + local pa-ases 0.1.0 runtime, FDE Stack 0.4.0 skill contract.
- Requirements extended to CNPGP-R01..R75; acceptance cases extended to 95 (`CNPGP-R8-AC-01..12`); DAG extended to 65 tasks with `T-R8-00..08`.
- Closed audit residuals R-A1..R-D2: per-case real execution receipts for 33 U-T and all acceptance cases; real requirement-case-task traceability with oracle equality; canonical SBB acquisition schema; versioned provider/lock schemas and canonical records; code-native `terrain.generate`, `physics.simulate`, `navigation.solve`; license coverage 100%; 10/10 RFCC gates; 100 unique lifecycle receipts; checkrun contract history marking; docs/skills truth cleanup.
- Current compiled bundle digest: `04ea206f25d89f4da8fda26b1fc6f93a47d1964edbe6b66e7452ca7ec03db5f6`.
- `remaining_holds=[]`, `blocking_holds=[]`; external independent evaluation/J5/host signature/Steam/OSS license/protected CI are OPTIONAL_NONBLOCKING and are not claimed passed.
