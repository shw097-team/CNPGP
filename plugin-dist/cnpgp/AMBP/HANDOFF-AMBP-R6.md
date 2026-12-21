# HANDOFF — CNPGP AMBP r6 Full-Landing Construction Baseline

## 一眼看懂

- **AMBP：** `2026.12.21-r6`；`MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`；`scope_state=OPEN`；驗證狀態 `CNPGP_FULL_LANDING_VERIFIED_LOCAL`。
- **Bundle：** `AMBP/bundle/bundle.json`，PA-ASES Blueprint Compiler `0.4.0` 真編譯，digest `e14fa2458109a3f455c4ded828c20ac41652cbfe77f382b7c4dac39ba91ef29a`；44→57 requirements、64→77 acceptance cases、35→46 DAG tasks、18→21 OIRP atoms。
- **Current stack：** AES `0.9.0`／AMBP `2026.12.21-r10`、CKRS `0.6.0` tree `6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1`、Compiler `0.4.0`、FDE `0.2.0`。
- **Current Truth：** `AMBP/current/current-status.json`：100 lifecycle、33 upgrade cases、60 PDQS（55 PASS+5 owner-ruling N/A）、15 HG 全部 exact-set；`remaining_holds=[]`。
- **AES per-WP：** F02–F10 各自 single-task M1 mission；ticket/grant/lease、verify-grant ALLOW、wrong-scope DENY、result 收據在 `evidence/full-landing-2026-12-21/aes/`。
- **SBB：** 9 個 local runtime AcquisitionDecision；`evidence/sbb-runtime/coverage.json`。
- **Game/Demo：** Windforge 三區探索→採集→修復→戰鬥→Boss→extraction；40/40 gameplay cases、GUT 10/10（313 asserts）。
- **Real Render：** 背景隱藏/離屏 ANGLE GPU 真 render；每 profile 24 keyframes、OS window audit `background_only_observed=true`、draw_calls 199/208、frame mean ~35ms/p95 ~39–41ms；`evidence/render-capture/`、`verification/PERFORMANCE-BUDGET.json`。
- **Dual Art：** Painted Frontier × Inked Myth 同 build F2 切換；Golden Art Library + Reference Pack + contact sheets；`evidence/golden-art/`、`evidence/art-direction/report.json`。
- **QA：** execution-first PDQS/HG/AD-VQA；`evidence/windforge/pdqs-receipt.json`、`qa/execution-records.json`、`qa-disposition.json`；local rubric thresholds（75/65/70）在 `evidence/windforge/pdqs/rubric.json`；不宣稱專業 demo/正式 qualification。
- **Store kit：** `evidence/store-kit/` 9 張真實 rendered screenshots、metadata、FFmpeg keyframe trailer；本地 readiness，不宣稱 Steam AppID/提交/審核。

## 不成立的宣稱（外部邊界）

- 不是新產品 tag/Release、Steam/store submission、host attestation、PA-ASES J5、formal qualification、人類偏好、OSS license 選擇。
- `stack/provider-registry.json` 267 names 的 0 formal Qualified/0 new Active 保留；SBB local decisions 不偷升 formal。`TG-INSTALL-01/02/03` 歷史 smoke 與 `godogen_assets=DO_NOT_INSTALL_GATED_OFF` 保留。
- 保護 CI/ruleset/required checks 維持 `NOT_ADOPTED_OWNER_SCOPE`。
- `v0.1.0`／`v0.2.0` tags/Release/assets 與 r4/r5 archive 未改寫。

## 新 session 起手（背景）

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "$PWD\src"
python -B -m cnpgp version
python -B scripts\verify_full_landing.py
python -B scripts\ambp_full_landing_guard.py
python -B scripts\cnpgp_domain_guard.py
python -B scripts\capture_window_audit.py
python -B scripts\full_landing_runtime.py verify-sbb
python -B -m pytest -q -rs -p no:cacheprovider
```

## 後續施工入口

1. 任何新 WP 先讀 `AMBP/current/current-status.json` 與 `AMBP/r6/requirement-coverage.tsv`；不要以歷史 r4/r5/舊 fullstack 段落當 current。
2. 每個 WP 先取得 AES 0.9/r10 GoalBinding/PlanRevision/activation/ticket/grant，effect 前 verify-grant ALLOW；再記錄 result。不得重用 umbrella ticket 或自造 ticket。
3. 先 SBB AcquisitionDecision 再 provider 使用；maintain exact pin/digest/rights/smoke/rollback/TTL；缺證 HOLD/fail-closed。
4. 新變更若影響 render/QA，重跑 `scripts\run_rendered_journey.py` 兩 profiles、`build_art_direction.py`、`capture_window_audit.py`、`deliver_windforge.py`、`build_full_landing_qa.py`、`build_ambp_r6.py`、recompile、full verifiers。
5. External platform/rights/host/J5/formal 變更需新 Owner 決策，不在 local full-landing scope 自動執行。

## 回滾

- r5 archive：`AMBP/archive/sources-2026.12.21-r5.json`、`AMBP/archive/bundle-2026.12.21-r5/`、`AMBP/archive/r5-metadata-2026.12.21/`。
- r4 archive：`AMBP/archive/bundle-2026.12.21-r4/`、`sources-2026.12.21-r4.json`、`r4-metadata-2026.12.21/`。
- 產品 immutable：`v0.1.0`／`v0.2.0` tags/Release/assets 不動。
