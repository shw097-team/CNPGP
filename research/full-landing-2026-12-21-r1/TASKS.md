# CNPGP × AES 全域設計原意全量落地 — 任務清單

> 狀態：`CNPGP_FULL_LANDING_VERIFIED_LOCAL`（F00–F11 全部 PASS_LOCAL；以 receipt 為準，失敗 attempts 與修正歷史均保留，不改成假 PASS）。  
> 正式 DAG 依賴與 write scope 見 `PLAN.md`；子代理唯讀研究不得寫 canonical files。

| ID | 狀態 | 任務 | 對應 acceptance／退出收據 |
|---|---|---|---|
| F00 | PASS_LOCAL | Goal/Plan/TASKS、AES 0.9.0/r10 stack binding、baseline 與保護範圍確認 | `research/full-landing-2026-12-21-r1/PLAN.md`、`TASKS.md`、`evidence/full-landing-2026-12-21/verification.json`、git baseline |
| F01 | PASS_LOCAL | 全量來源抽取：`CNPGP x AES_全域升級藍圖`、`CNPGP_升級_討論`、v0.2.0 鑑定報告、r5 AMBP、前輪 RCA/研究 | `AMBP/sources.json` R01–R57、`AMBP/OIRP-ATOMS.jsonl` 21 atoms、`AMBP/OIRP-COVERAGE.json`、`AMBP/r6/requirement-coverage.tsv`、`evidence/full-landing-2026-12-21/` |
| F02 | PASS_LOCAL | AMBP 完整升級與真 Compiler 0.4.0 重編 | `AMBP/sources.json`（57 req／77 acceptance／46 DAG）、`AMBP/bundle/`（6 members，digest `e14fa245…f29a`）、`AMBP/r6/acceptance-cases.tsv`、`verify_ambp_upgrade.py` |
| F03 | PASS_LOCAL | Core runtime：SBB／provider 准入、per-WP AES grant、自主 loop、QA evidence semantics、RCA gate | `src/cnpgp/full_landing.py`、`src/cnpgp/cli.py`、`tests/test_full_landing_runtime.py`、tamper/stale/replay/deny 負測 |
| F04 | PASS_LOCAL | Windforge 完整核心循環實作與 journey | `games/windforge-expedition/`、`evidence/windforge/gameplay-cases-results.json` 40/40、`evidence/windforge/gut.log` GUT 10/10（313 asserts）、`evidence/render-capture/*/report.json` journey_complete |
| F05 | PASS_LOCAL | 背景-only 真實 rendered capture harness | `evidence/render-capture/painted-frontier/`＋`inked-myth/` 各 24 keyframes、背景 ANGLE GPU、draw_calls 199/208、window audit background-only、`evidence/full-landing-2026-12-21/render-capture/performance-budget.json` |
| F06 | PASS_LOCAL | Painted Frontier × Inked Myth 雙美術、Golden Library、逐層逐 frame AD-VQA | `evidence/art-direction/report.json`、`evidence/golden-art/`、`evidence/windforge/ad-vqa/`、`generators/reference-pack/` |
| F07 | PASS_LOCAL | 工具鏈／SBB runtime／AES 0.9 per-WP E2E | `evidence/full-landing-2026-12-21/aes/` 9/9（含 attempts 保留）、`evidence/sbb-runtime/coverage.json` 9 decisions、`AMBP/r6/per-wp-aes-e2e.json`、`AMBP/r6/stack-binding.json` |
| F08 | PASS_LOCAL | PDQS 60／HG15／AD-VQA／reviewer arms 全量 QA 重建 | `evidence/windforge/qa/execution-records.json`、`evidence/windforge/ad-vqa/summary.json` 6/6、fresh reviewer A/B、weighted 80.49、`AMBP/current` 60／15 無本輪 HOLD |
| F09 | PASS_LOCAL | 破壞性缺漏／來源反向／整合一體回歸／覆蓋／防降級／漂移／治理審查 | `evidence/full-landing-2026-12-21/final-regression/`：pytest 82 passed、Node R1 5/5＋R2 7/7、GUT 10/10、full-landing guard、domain guard、SBB、render audit、toolchain adjudication、secret scan 0 findings |
| F10 | PASS_LOCAL | 交付建置、manifest、release verifier、secret scan、docs/handoff | `dist/` wheel/plugin/full、`DELIVERY-MANIFEST.json`、`evidence/full-landing-2026-12-21/final-regression/release-verification.json`、docs/handoff r6 |
| F11 | PASS_LOCAL | commit、安全 push、remote readback、goal complete | commit `e708d223…`、`evidence/full-landing-2026-12-21/remote-readback.json`（main 指向 r6 commit；v0.1.0/v0.2.0 tags unchanged）；後續文件 commit 見 final report |

## 本輪不做假 PASS 的紅線

- 不手改 `AMBP/archive/`、`v0.1.0`／`v0.2.0` tags／Release／assets 或歷史 bundle。
- 不以文件、fixture、mock 或舊 receipt 冒充本輪 runtime／QA／render／E2E 執行。
- 所有本地結果維持 `TEST_ENV_ONLY_LOCAL_STRUCTURAL`（除非有真實 stronger receipt），不自簽 host attestation、J5、formal qualification 或未授權 release。
- 證據必須同 build digest、同 subject；缺證據即回到 F03–F08 補實作／重跑，不把缺口降級成 HOLD 後宣稱完成。
