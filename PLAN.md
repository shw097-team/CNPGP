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

## AMBP r4 Upgrade DAG（2026-12-21 additive）

真 compiler DAG 投影見 `AMBP/bundle/dag.tsv`；本次只完成 T-U00–T-U04 的 AMBP/契約/profile/guard/驗證工作，T-U05–T-U11 為後續可施工但 NOT_RUN 的遊戲生產節點。

| Task | Depends | 狀態 | 範圍／退出 |
|---|---|---|---|
| T-U00 | — | VERIFIED_LOCAL_STRUCTURAL_R4 | r3 archive 驗證、r4 baseline 77→addendum 87 Python/12 Node/Edge 15 screenshots |
| T-U01 | T-U00 | VERIFIED_LOCAL_STRUCTURAL_R4 | CAC r4 0.6.0/r7 migration、lock 非零實際 digest、provider registry |
| T-U02 | T-U01 | VERIFIED_LOCAL_STRUCTURAL_R4 | R22–R32、OIRP、真 compiler bundle、CKRS strict audit |
| T-U03 | T-U01,T-U02 | VERIFIED_LOCAL_STRUCTURAL_R4 | SBB/acquisition/provider/PDQS/AD-VQA schema 與反例 |
| T-U04A | T-U03 | VERIFIED_LOCAL_STRUCTURAL_R4 | Godot Hybrid `SELECTED_NOT_QUALIFIED` profile（null lock）＋domain guard＋安裝裁定 `TOOLCHAIN-INSTALLATION-ADJUDICATION` |
| T-U04B / TG-INSTALL-01 | T-U04A | NOT_RUN | 實際安裝/嘗試 Godot Editor、匹配 Export Templates、Blender、glTF Validator、GUT、Godot Agent Kit、FFmpeg；smoke/授權/lock/rollback 通過前 **HOLD T-U05** |
| TG-INSTALL-02 | T-U04B | NOT_RUN | T-U06 前安裝 Pillow/Trimesh、嘗試 Godogen、裁決 godogen_assets CR-25；未過 HOLD T-U06 |
| TG-INSTALL-03 | T-U04B | NOT_RUN | T-U09 前確認 AES-shared OSV/REUSE/SPDX/CycloneDX/SLSA 可用性或具名 BLOCKED |
| T-U05–T-U11 | 依 DAG | NOT_RUN / HOLD | Godot adapter/graybox、3D AAF、Windforge、PDQS/GPU/音頻、delivery/store、natural/holdout、protected CI；任何 provider/install/grant 需另案授權 |

每個節點退出前必須跑 `scripts/verify_ambp_upgrade.py`、原生 tests、secret scan（有限範圍）並保存 raw；不得以文件或工具表冒稱實作 PASS。AES M1 控制鏈 observation：T-U00 result 後 next 等待（B5 local seam），T-U01–T-U04 只記 workspace 驗證，不偽造第二張 AES ticket。

