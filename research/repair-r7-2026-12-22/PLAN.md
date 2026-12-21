# CNPGP AMBP r7 — 稽核缺口全量修補 LOOP Plan

> 狀態：ACTIVE（JIT / HARNESS / LOOP / 動態 DAG）
> Goal：修補 r6 稽核 AUDIT-R6-01..05 全部缺口，將藍圖、AMBP、v0.2.0 鑑定報告與全部設計原意落為同一 build 的可執行實作與收據。
> Authorized stack：AES 0.9.0 / AMBP r10、CKRS 0.6.0、PA Blueprint Compiler 0.4.0、FDE Stack 0.2.0。
> Single writer：Main；子代理只讀研究/審查/評分。歷史 r4/r5/r6 archive、v0.1.0/v0.2.0 tags 不改寫。
> Claim ceiling：`TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`；不宣稱 host attestation/J5/formal/Steam/OSS 授權。

## 1. 完成定義

1. **R28 真正達標**：PDQS 必須以原門檻 `overall>=85, domain>=75, Q02/Q03/Q04/Q06>=80` 通過；不再使用 75/65/70 替代。至少兩份 fresh reviewer 收據，且每份都綁 `subject_digest`、`build_digest`，保守取最小值仍達標。
2. **R48 真正 execution-first**：60 criteria + 15 hard gates 每條都由可重現命令實際執行，收據含 `command/argv/cwd/exit/raw_ref/raw_sha256/subject_digest/build_digest`；不得在 builder 硬寫 PASS/exit 0。reviewer 綁定 subject/build，validator 不允許 None。
3. **R30 / lifecycle**：真實 GPU rendered journey 加入 input latency、audio cue sync、audio 事件/資產驗證；100 個 lifecycle 每列有 item-specific 證據（receipt JSON/確定 artifact），不再以 15 個通用檔重複映射。
4. **Current truth 一致**：OIRP coverage、acceptance cases、requirement coverage R01–R57、machine summary、current status、sources non_goals 與 r7 bundle 全對齊；歷史證據 ref 若已刪除須更新為現存收據。
5. **AMBP r7 真編譯**：以真 PA-ASES Compiler 0.4.0 編譯新 r7 bundle；r6 archive 保存 immutable；current 全部指向 r7。
6. **回歸**：pytest、GUT、Node、render/window audit、domain guard、full-landing guard、verifier、secret scan、release verifier 全綠；兩獨立 fresh reviewer arms 達 85/75/80。
7. **交付**：dist/plugin-dist/manifest/docs 重建；commit、安全 push、remote readback；worktree clean。

## 2. 動態 DAG

| ID | 依賴 | 工作包 | 主要輸出 |
|---|---|---|---|
| R7-00 | — | Goal/Plan/TASKS、r7 授權、baseline 與 audit findings 導入 | `research/repair-r7-2026-12-22/`、`AMBP/OWNER-AUTHORIZATION-2026-12-22-AMBP-R7.md` |
| R7-01 | R7-00 | 遊戲/美術/音訊/UX 實質升級＋input latency/audio sync 量測 | `games/windforge-expedition/`, `scripts/render_capture.py`, `scripts/run_rendered_journey.py`, `evidence/render-capture/` |
| R7-02 | R7-01 | R48 execution-first QA runner（75 條真命令）＋ rubric 85/75/80＋reviewer schema | `scripts/qa_execution_runner.py`, `scripts/build_full_landing_qa.py`, `evidence/windforge/qa/` |
| R7-03 | R7-01 | R30 音訊/硬體/延遲證據＋100 lifecycle item-specific receipts | `scripts/build_lifecycle_evidence.py`, `evidence/lifecycle/`, `verification/TARGET-HARDWARE.json` |
| R7-04 | R7-00,R7-02,R7-03 | OIRP/acceptance/requirement coverage drift 修補 | `AMBP/OIRP-COVERAGE.json`, `AMBP/r7/*`, `AMBP/current/*` |
| R7-05 | R7-02,R7-04 | AMBP r7 sources/bundle 真編譯、r6 archive | `AMBP/sources.json`, `AMBP/bundle/`, `AMBP/archive/*r6*`, `AMBP/r7/` |
| R7-06 | R7-05 | verifier/runtime 強化與負向測試 | `scripts/verify_full_landing.py`, `scripts/cnpgp_domain_guard.py`, `src/cnpgp/full_landing.py`, `tests/` |
| R7-07 | R7-06 | 完整回歸、GUT、Node、重渲染、獨立 fresh reviewers | `evidence/repair-r7-2026-12-22/`, `evidence/windforge/pdqs/` |
| R7-08 | R7-07 | dist/manifest/docs、commit/push/readback | `dist/`, `plugin-dist/`, `DELIVERY-MANIFEST.json`, remote main |

## 3. Gate 與停止條件

- 任一條 reviewer 分數低於 85/75/80 → 回 R7-01 修補內容/證據，重新渲染與重新審查；不得手改分數。
- 任一 QA record 無 command/raw 或 exit≠0 → 回 R7-02。
- 任一 lifecycle 無 item-specific 證據或字段不存在 → 回 R7-03。
- 最終 current truth 不得保留 `HOLD/PLANNED/NOT_RUN/PENDING` 於本 local scope（外部平台提交除外，明列）。
