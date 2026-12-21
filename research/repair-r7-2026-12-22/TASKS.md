# CNPGP AMBP r7 修補任務清單

> 狀態：ACTIVE；以實際收據更新，失敗保留不改成假 PASS。

| ID | 狀態 | 任務 | 退出收據 |
|---|---|---|---|
| R7-00 | IN_PROGRESS | Goal/PLAN/TASKS、r7 授權、baseline 與 AUDIT-R6-01..05 缺口清單 | 本目錄 `PLAN.md`/`TASKS.md`、`AMBP/OWNER-AUTHORIZATION-2026-12-22-AMBP-R7.md` |
| R7-01 | PENDING | 遊戲/美術/音訊/UX 升級與 R30 latency/audio-sync 量測 | 新 rendered frames/reports、input latency/audio cue sync 欄位、GUT/40 cases |
| R7-02 | PENDING | R48 QA 真執行 runner 與 85/75/80 rubric；reviewer 綁 subject/build | `scripts/qa_execution_runner.py`、75 條 command/exit/raw、reviewer schema |
| R7-03 | PENDING | 100 lifecycle item-specific evidence＋R30 target/audio/hardware receipt | `evidence/lifecycle/*.json`、`verification/TARGET-HARDWARE.json` |
| R7-04 | PENDING | OIRP/acceptance/requirement coverage/current truth drift 修補 | `AMBP/r7/requirement-coverage.tsv`、`AMBP/OIRP-COVERAGE.json`、`AMBP/current/*` |
| R7-05 | PENDING | AMBP r7 sources 更新、真 Compiler 0.4.0 編譯、r6 archive | `AMBP/archive/*r6*`、`AMBP/bundle/bundle.json`、`AMBP/r7/` |
| R7-06 | PENDING | verifier/runtime 強化與負向測試（禁止自定義降門檻、reviewer None） | tests 正負向、verifiers PASS |
| R7-07 | PENDING | 重建 render/GUT/Node/QA、fresh reviewers 達 85/75/80、完整回歸 | 新 reviewer A/B 收據、`evidence/repair-r7-2026-12-22/` |
| R7-08 | PENDING | dist/manifest/docs、commit/push/readback、remote tags immutable | commit SHA、remote main readback、clean worktree |
