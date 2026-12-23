# PLAN — CNPGP R8 AES 全棧 LOOP

## 目標

把 CNPGP AMBP r7 的 9 組 residual findings 全部關閉，整合 APGGE RCA / 藍圖 /
兩份驗收報告的工程教訓，編譯並實作新版 CNPGP AMBP R8；所有 in-scope 能力
都必須有真實程式、真正執行、raw evidence、可重跑 verifier 與 rollback。

## 方法

- **JIT orchestration**：只觸發當前 need 的 AES/CKRS/Compiler/FDE/工具；
  外部評測、J5、宿主簽章、Steam/store、OSS license 列 optional nonblocking，
  不觸發也不阻斷。
- **HARNESS**：Main 唯一 canonical writer；4 個研究 lane 只寫互斥
  `workstreams/loop-r8/`；所有 effect 需要輸入/輸出 digest。
- **LOOP**：baseline → 實作 → 真跑 → 稽核/RCA → 修補 → 同 Oracle 回歸 →
  驗收；保留紅證據，不以降門檻換綠燈。
- **Dynamic DAG**：任務依賴、阻斷與 optional 邊界顯式；cycle/orphan/dangling
  edge 即 fail-closed。

## 階段

| Stage | 工作 | 主要輸出 | Exit gate |
|---|---|---|---|
| R8-L0 | 掛載 AES 全棧、讀技能/現況、基線重跑 | `GOAL-CARD.json`, baseline receipts | toolchain/readback + baseline red/green |
| R8-L1 | 4  lane 並行稽核 R-A1..R-D2 + APGGE RCA 對齊 | `workstreams/loop-r8/A1..A4` | 每個 finding 有 locator、RCA、修補方案 |
| R8-L2 | AMBP r8 需求/cases/DAG/current/source/bundle | `AMBP/r8/**`, `AMBP/sources.json`, `AMBP/bundle/**` | 真 compiler bundle + exact counts/refs |
| R8-L3 | 補實作 33 U-T、83 acceptance、追溯、SBB/provider、3 DEFER capabilities、lifecycle、checkrun、文件 | `src/`, `scripts/`, `stack/`, `contracts/`, `tests/`, `AMBP/r8/` | 所有 case 真跑且有 raw；無 template/historical placeholder |
| R8-L4 | 全量 tests/verifiers/render/QA/GUT/secret/manifest/mutation | `evidence/loops/2026-12-23-aes-fullstack-r8/**`, `evidence/release-v0.3.0/**` | 0 failures、0 unverified core gaps |
| R8-L5 | 升格/pack/交付/遠端讀回/closeout | `dist/`, `DELIVERY-MANIFEST.json`, readback | remote head/assets match；歷史 tags immutable |

## 核心原則

1. 不以 `DEFER`、`CANDIDATE`、`PLANNED`、模板 `PASS` 或文件代稱施工。
2. 外部獨立評測 / J5 / 宿主簽章 / store 提交 / OSS license 只列 optional
   nonblocking，不列 HOLD，也不影響本地全功能驗收。
3. 任何不能在本機真實驗證的外部項目必須明示 optional；core scope 必須全部
   本機實作與驗證。


## Completion (2026-12-23)
All R8-00..R8-11 tasks DONE. See `RESULTS.md`, `FINAL-STATUS.json`, `task-list.tsv`.
