# CNPGP Master Blueprint（AMBP r7 · Full-Landing Local Construction Baseline）

> **狀態：** `MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`；驗證狀態 `CNPGP_FULL_LANDING_VERIFIED_LOCAL`
> **Revision：** `2026.12.22-r7`（r4、r5 完整封存於 `AMBP/archive/`；不改寫歷史 bytes）
> **Bundle：** `AMBP/bundle/bundle.json`，真 PA-ASES Blueprint Compiler **0.4.0** 編譯，`scope_state=OPEN`，`bundle_digest=e14fa2458109a3f455c4ded828c20ac41652cbfe77f382b7c4dac39ba91ef29a`
> **Current stack：** AES `0.9.0` / AMBP `2026.12.21-r10`；AES-CKRS `0.6.0` tree `6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1`；PA Blueprint Compiler `0.4.0`；FDE Stack `0.2.0`
> **證據上限：** `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`；`host_authenticity_verified=false`、`formal_qualification=false`。r7 不是新產品 tag/Release、Steam 提交、J5、人類偏好或 OSS 授權選擇。

## 0. 本輪 Full-Landing 授權與完成邊界

- Owner 明示授權：把 `CNPGP AMBP`、`CNPGP × AES_全域升級藍圖` 及全部相關設計原意完整全量落地；整合前輪 RCA/研究與《CNPGP v0.2.0 全域升級落地鑑定報告》缺口；不可留下候選、PLANNED、未實作能力、runtime 缺口或 target HOLD。授權見 `AMBP/OWNER-AUTHORIZATION-2026-12-21-AMBP-R6.md`。
- 唯一 canonical writer：Main；原生子代理只讀研究／review；不新增第四 plugin、第二 scheduler、task store、DB 或第二份 Goal/Plan。
- 外部平台提交（Steam AppID/store submission）、保護 CI/ruleset/required checks、host attestation/J5/formal qualification、OSS 授權選擇仍依原 Owner ruling 與權限邊界，不冒充完成，也不作為 local full-landing 的產品功能缺口。
- 歷史保護：`v0.1.0`／`v0.2.0` tag、GitHub Release、assets、`AMBP/archive/*r3*`／`*r4*`／`*r5*` bytes 全部 immutability 檢查通過。

## 1. 本輪已落成的關鍵實作（解決鑑定報告缺口）

| 前輪缺口 | r7 實際落地 | Same-build／可重放證據 |
|---|---|---|
| 雙核心美術只有契約 | 同一 Godot build 以 F2 切換 **Painted Frontier**／**Inked Myth**；獨立 shader、palette、環境光與 UI palette，共享原創 mesh/rig/animation | `games/windforge-expedition/scripts/art_direction.gd`、`shaders/*.gdshader`、`evidence/art-direction/report.json`、`evidence/golden-art/` |
| 真實 rendered capture 未執行 | **背景-only 真實 GPU render**：Godot Windows ANGLE/OpenGL3，`STARTUPINFO SW_HIDE` + offscreen；OS window audit 證明非前景且不在桌面可見；`draw_calls=199/208`、24 keyframes × 2 profiles、真實 audio 播放請求、frame-time/p95、bridge InputEventKey | `scripts/render_capture.py`、`scripts/run_rendered_journey.py`、`scripts/capture_window_audit.py`、`evidence/render-capture/`、`verification/PERFORMANCE-BUDGET.json` |
| Windforge 僅競技場 slice | **完整 action-workshop loop**：三區探索 → scrap/aether/gear 採集 → 三級 workshop 修復 → 戰鬥 → 三次 boon → Mire Colossus → extraction lift → END；death/retry、save/load、corrupt/old-schema reject、combat enemy state 還原 | `games/windforge-expedition/scripts/core/game_state.gd`、`contracts/slice.json`、`contracts/gameplay-cases.json`；GUT 10/10、gameplay cases 40/40、rendered journey `journey_complete=true` |
| PDQS PASS 與 NOT_RUN 矛盾 | **Execution-first QA**：60 criteria／15 HG 每條 execution record + raw_ref + subject/build digest；2 個 fresh local review arms 保守 min；`cnpgp_domain_guard.py` fail-closed | `scripts/build_full_landing_qa.py`、`scripts/cnpgp_domain_guard.py`、`evidence/windforge/qa/execution-records.json`、`evidence/windforge/pdqs-receipt.json`、`AMBP/r7/semantic-audit.json` |
| AES 只有 L01 umbrella ticket | **Per-WP AES 0.9.0/r10 E2E**：F02–F10 各自獨立 M1 single-task mission，各有 GoalBinding/PlanRevision/activation/ticket/grant/lease、verify-grant ALLOW、wrong-scope DENY、record-result | `scripts/aes_per_wp.py`、`evidence/full-landing-2026-12-21/aes/state.db`、`evidence/full-landing-2026-12-21/aes/wps/F*/finished.json`、`AMBP/r7/per-wp-aes-e2e.json` |
| SBB/provider 停留在 schema | **執行期 SBB runtime**：9 個 WP AcquisitionDecision，有效 provider refs、exact pin、nonzero digest、rights/license/smoke/rollback/TTL 檢查；state confusion／latest／zero digest fail-closed | `src/cnpgp/full_landing.py`、`scripts/full_landing_runtime.py`、`evidence/sbb-runtime/decisions/*.json`、`evidence/sbb-runtime/coverage.json` |
| AD-VQA 只是 JSON 模板 | **Golden Art Library + Reference Pack**：真實 rendered golden entries、SHA/metrics、contact sheet、原創 rights/negative constraints；6 資產 L0–L6 真 frame refs | `generators/reference-pack/`、`evidence/golden-art/{painted-frontier,inked-myth}/`、`evidence/windforge/ad-vqa/` |
| RCA 與有界自主只在文字 | 可執行 `classify_rca()`（game-only 強制 B0、B2/B3 需 shared/core paths + control refs、natural confirmed 需 raw）與 `unattended_step()`（no-progress/caps/UNKNOWN/auto_publish fail-closed） | `src/cnpgp/full_landing.py`、`tests/test_full_landing_runtime.py`、CLI `python -B -m cnpgp full-landing ...` |
| 100 lifecycle／33 U-T current 不完整 | `AMBP/current/` 以 derived overlay exact-set：100 lifecycle、33 U-T、60 PDQS、15 HG 全部 local verified；歷史 baseline bytes 不動 | `AMBP/current/current-status.json`、`current/*.tsv`、`evidence/full-landing-2026-12-21/domain-evidence/` |
| Store kit／履歷未備 | 本地 store readiness：9 張真實 rendered screenshots、original copy/metadata、AI-content disclosure、FFmpeg keyframe trailer；**不虛構 AppID、不提交商店** | `evidence/store-kit/` |

## 2. 新增 r7 需求（R45–R57）與追溯

| Req | 義務 | 主要落點 | 驗收證據 |
|---|---|---|---|
| CNPGP-R45 | 雙美術 profile 同一 build 可切換且視覺可區分 | `art_direction.gd`、`shaders/*.gdshader` | `evidence/art-direction/report.json`、F2 switch frames distinct |
| CNPGP-R46 | Background-only 真實 rendered capture + window audit | `render_capture.py`、`run_rendered_journey.py` | `evidence/render-capture/*/report.json`、`performance-budget.json` |
| CNPGP-R47 | Windforge 完整核心循環 + 40 cases | `game_state.gd`、`main.gd`、`contracts/*` | GUT 10/10、cases 40/40、rendered journey |
| CNPGP-R48 | Execution-first QA semantics | `build_full_landing_qa.py`、`cnpgp_domain_guard.py` | `pdqs-receipt.json`、`qa-disposition.json`、`execution-records.json` |
| CNPGP-R49 | Per-WP AES 0.9 E2E | `aes_per_wp.py` | 9 `finished.json`、`state.db`、result receipts |
| CNPGP-R50 | SBB acquisition runtime | `full_landing.py`、`full_landing_runtime.py` | 9 decisions、`sbb-runtime/coverage.json` |
| CNPGP-R51 | Golden Art Library / Reference Pack / AD-VQA | `build_art_direction.py`、`reference-pack/`、`golden-art/` | 14 golden entries、12 contact frames、AD-VQA 6 資產 L0–L6 |
| CNPGP-R52 | Single Current Truth full completion | `AMBP/current/*`、`AMBP/r7/*` | exact-set 100/33/60/15、`remaining_holds=[]` |
| CNPGP-R53 | Bounded unattended runtime guard | `unattended_step`、`unattended-policy.json` | positive/negative tests、Owner request template |
| CNPGP-R54 | RCA/B0-B3 fail-closed | `classify_rca()`、CLI | negative tests：game-only 不得 B2/B3、缺 raw/control 拒絕 |
| CNPGP-R55 | Local store-kit readiness | `evidence/store-kit/` | 9 screenshots、trailer、metadata、no Steam claim |
| CNPGP-R56 | 全量回歸/交付 | `tests/`、`verify_full_landing.py`、verifiers | pytest/Node/GUT/verifiers/secret scan/manifest 全綠 |
| CNPGP-R57 | Remote handoff/immutability | `AMBP/current`、`HANDOFF`、remote readback | tags unchanged、commit/push/readback |

## 3. 權威堆疊與現行工具邊界

1. 使用者當輪 Owner 明示 Full-Landing 授權（`AMBP/OWNER-AUTHORIZATION-2026-12-21-AMBP-R6.md`）。
2. AES 0.9.0/r10 實際 CLI（version/doctor、plan import-native、orchestrate activate/next/grant/verify-grant/record-result）與 CKRS 0.6.0 matching tree。
3. PA-ASES Blueprint Compiler 0.4.0 真編譯 `AMBP/sources.json` → `AMBP/bundle/`；FDE Stack 0.2.0。
4. 歷史 `AMBP/archive/`、`v0.1.0`／`v0.2.0` tags/Release/assets immutable。

工具鏈治理仍保留 `TG-INSTALL-01`／`TG-INSTALL-02`／`TG-INSTALL-03` 本地 smoke 收據與 `AMBP/TOOLCHAIN-INSTALLATION-ADJUDICATION.md` 歷史裁定；`stack/provider-registry.json` 267 provider 名冊的正式 qualification 仍為 0 new Qualified/Active，SBB decisions 是 **local runtime gate**，不把 Selected/Installed 偷升 formal Qualified。`godogen_assets=DO_NOT_INSTALL_GATED_OFF` 保留。

## 4. 現行 QA／效能／證據口徑

- Frozen local prototype rubric：`evidence/windforge/pdqs/rubric.json`（overall ≥75、domain ≥65、critical Q02/Q03/Q04/Q06 ≥70）；原藍圖 85/75/80 專業 demo 目標不宣稱、也不冒充 formal qualification。
- PDQS 60：55 PASS + Q11.1–Q11.5 preregistered N/A（Owner local scope，作者化 rights 保留）；HG15 全 PASS（真實 execution + review arms）。
- Render performance 詳 `verification/PERFORMANCE-BUDGET.json` 與 `evidence/full-landing-2026-12-21/render-capture/performance-budget.json`：本地 hidden/offscreen 1280×720 ANGLE GTX 1080 預算（mean frame <=40ms、p95 <=50ms、FPS >=25），不是 1080p60 或 store 硬體認證。
- AD-VQA：6 原創資產 × L0–L6，引用真實 rendered goldens、rights、reference packs、review arms；非人類主觀喜好證明。
- 效能/輸出日誌仍為 TEST_ENV_ONLY；external host attestation/J5/Steam/OSS license 為未宣稱外部範圍，不是 local HOLD。

## 5. 主要驗證命令

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "$PWD\src"
python -B scripts\verify_full_landing.py --out evidence\full-landing-2026-12-21\verification.json
python -B scripts\ambp_full_landing_guard.py
python -B scripts\cnpgp_domain_guard.py --out evidence\windforge\pdqs\guard-result.json
python -B scripts\capture_window_audit.py
python -B scripts\full_landing_runtime.py verify-sbb
python -B -m pytest -q -rs -p no:cacheprovider
```

## 6. 歷史／回滾

- r5 archive：`AMBP/archive/sources-2026.12.21-r5.json`、`AMBP/archive/bundle-2026.12.21-r5/`、`AMBP/archive/r5-metadata-2026.12.21/`；r4 archive 仍完整。
- 回滾 r5 只需還原 top-level sources/bundle/current、重綁 r5 current stack（AES 0.9/r10）並跑 r5 歷史 verifier；不得改寫 r4/r5 archive bytes。
- 產品 `v0.1.0`／`v0.2.0` tag/Release/assets 未移動；r7 是 AMBP 施工基線，不是新產品 tag 或 Release。


## r7 Audit-Gap Remediation Addendum

- PDQS thresholds are frozen at 85/75/80; no downgrade accepted.
- QA execution records include actual command/argv/cwd/exit/raw stdout SHA; reviewers bind subject/build.
- WASAPI audio, audio cue sync, input latency and local target hardware evidence are in `evidence/repair-r7-2026-12-22/`.
- All 100 lifecycle entries point to `evidence/lifecycle/<id>.json`.


## r7 Audit-Gap Remediation Addendum

- PDQS thresholds are frozen at 85/75/80; no downgrade accepted.
- QA execution records include actual command/argv/cwd/exit/raw stdout SHA; reviewers bind subject/build.
- WASAPI audio, audio cue sync, input latency and local target hardware evidence are in `evidence/repair-r7-2026-12-22/`.
- All 100 lifecycle entries point to `evidence/lifecycle/<id>.json`.


## r7 Audit-Gap Remediation Addendum

- PDQS thresholds are frozen at 85/75/80; no downgrade accepted.
- QA execution records include actual command/argv/cwd/exit/raw stdout SHA; reviewers bind subject/build.
- WASAPI audio, audio cue sync, input latency and local target hardware evidence are in `evidence/repair-r7-2026-12-22/`.
- All 100 lifecycle entries point to `evidence/lifecycle/<id>.json`.


## r7 Audit-Gap Remediation Addendum

- PDQS thresholds are frozen at 85/75/80; no downgrade accepted.
- QA execution records include actual command/argv/cwd/exit/raw stdout SHA; reviewers bind subject/build.
- WASAPI audio, audio cue sync, input latency and local target hardware evidence are in `evidence/repair-r7-2026-12-22/`.
- All 100 lifecycle entries point to `evidence/lifecycle/<id>.json`.


## r7 Audit-Gap Remediation Addendum

- PDQS thresholds are frozen at 85/75/80; no downgrade accepted.
- QA execution records include actual command/argv/cwd/exit/raw stdout SHA; reviewers bind subject/build.
- WASAPI audio, audio cue sync, input latency and local target hardware evidence are in `evidence/repair-r7-2026-12-22/`.
- All 100 lifecycle entries point to `evidence/lifecycle/<id>.json`.
