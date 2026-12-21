# CNPGP × AES 全域設計原意全量落地 — 任務清單

> 狀態：ACTIVE；以 receipt 為準，任何失敗保留並修正，不得改成假 PASS。  
> 正式 DAG 依賴與 write scope 見 `PLAN.md`；子代理唯讀研究不得寫 canonical files。

| ID | 狀態 | 任務 | 對應 acceptance／退出收據 |
|---|---|---|---|
| F00 | IN_PROGRESS | Goal/Plan/TASKS、AES 0.9.0/r10 stack binding、baseline 與保護範圍確認 | `research/full-landing-2026-12-21-r1/PLAN.md`、`TASKS.md`、AES version/doctor、git baseline |
| F01 | PENDING | 全量來源抽取：`CNPGP x AES_全域升級藍圖`、`CNPGP_升級_討論`、v0.2.0 鑑定報告、r5 AMBP、前輪 RCA/研究 | `analysis/requirement-matrix.tsv`、`analysis/source-coverage.json`、每項 gap/acceptance/task 對應 |
| F02 | PENDING | AMBP 完整升級與真 Compiler 0.4.0 重編 | `AMBP/sources.json`、`AMBP/bundle/*`、OIRP/coverage/acceptance、`verify_ambp_upgrade.py` |
| F03 | PENDING | Core runtime：SBB／provider 准入、per-WP AES grant、自主 loop、QA evidence semantics、RCA gate | runtime code、contracts、tamper／stale／replay／deny 負測與真 CLI receipt |
| F04 | PENDING | Windforge 完整核心循環實作與 journey | full core loop code/assets、30+ prereg cases、save-load/retry raw、same-build evidence |
| F05 | PENDING | 背景-only 真實 rendered capture harness | offscreen GPU frame/audio/timing/process audit、draw_calls>0、負測與 raw |
| F06 | PENDING | Painted Frontier × Inked Myth 雙美術、Golden Library、逐層逐 frame AD-VQA | 兩 profile＋可切換 journey、L0–L6 real-frame receipts、Golden/rights/anti-ref |
| F07 | PENDING | 工具鏈／SBB runtime／AES 0.9 per-WP E2E | stack/profile/registry、goal/plan/lane/ticket/grant/verify-grant/result、無效 grant 零 mutation |
| F08 | PENDING | PDQS 60／HG15／AD-VQA／reviewer arms 全量 QA 重建 | `evidence/windforge/` 真實 execution、review receipts、`AMBP/current` 去除本輪 HOLD |
| F09 | PENDING | 破壞性缺漏／來源反向／整合一體回歸／覆蓋／防降級／漂移／治理審查 | pytest、Node、Godot/GUT、verifiers、negative mutation matrix |
| F10 | PENDING | 交付建置、manifest、release verifier、secret scan、docs/handoff | `dist/`、`plugin-dist/`、`DELIVERY-MANIFEST.json`、verification docs |
| F11 | PENDING | commit、安全 push、remote readback、goal complete | commit SHA、remote main == HEAD、tags unchanged、clean worktree |

## 本輪不做假 PASS 的紅線

- 不手改 `AMBP/archive/`、`v0.1.0`／`v0.2.0` tags／Release／assets 或歷史 bundle。
- 不以文件、fixture、mock 或舊 receipt 冒充本輪 runtime／QA／render／E2E 執行。
- 所有本地結果維持 `TEST_ENV_ONLY_LOCAL_STRUCTURAL`（除非有真實 stronger receipt），不自簽 host attestation、J5、formal qualification 或未授權 release。
- 證據必須同 build digest、同 subject；缺證據即回到 F03–F08 補實作／重跑，不把缺口降級成 HOLD 後宣稱完成。
