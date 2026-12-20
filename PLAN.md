# CNPGP Execution Plan（JIT / 動態 DAG）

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
| T11 | T06,T09,T10 | verifier | `verification/`, `evidence/loops/` | F/NL/G 對照、RCA、修補、回歸、審查 | 5 次上限內全綠；未達者明列 HOLD |
| T12 | T11 | main | `dist/`, `docs/`, `.github/`, 全 repo | FDE candidate package、manifest、GitHub | repo remote readback + secret scan 0 |

## LOOP 協議

`實作 → 實跑/檢測 → 獨立審查 → CKRS 研究/RCA → 最小修補 → 回歸 → 驗收`

每輪必須保存：命令、cwd、exit、stdout/stderr、輸入/產物 digest、失敗分類、根因狀態、修改範圍、回歸結果。迭代上限 5；不因重開 session、改名稱或新 goal 重置。

