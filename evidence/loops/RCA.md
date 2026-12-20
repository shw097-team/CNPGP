# RCA / Construction Findings

> 本輪沒有觀察到「自然遊戲生產中被 CNPGP B2/B3 能力阻斷」的完整事件；以下為工程建設與整合期間真實發生的失敗與修補，不能冒充完整自然 DOGFOOD。

## RCA-01 Windows 深路徑造成 atomic write FileNotFound

- **版本/範圍**：CNPGP 0.1.0 建置中；pytest 深層 `tmp_path` + 64-hex evidence/bundle 目錄名。
- **Observed**：`tempfile.mkstemp(prefix=f".{target.name}.", ...)` 產生約 76 字 prefix，總路徑 > Windows legacy MAX_PATH，`os.open` 回 `FileNotFoundError`；初版 evolution test fixture 的 bundle target 也超長。
- **重現/證據**：`evidence/loops/iter01-python-tests.log` 的修補後 41 pass；最初失敗命令與 exit 在本次 session 保留為建置紀錄（非 UI 宣稱）。
- **假說/排他**：H1 JSON/權限錯 -> 短路徑正常；H2 basename 過長 -> 以短 `.t-` prefix 後成功；H3 測試只有深路徑 -> `.tmp/evo-*` 短 root 也成功。
- **根因**：`canon.atomic_write_bytes` temp prefix 過長，在深路徑碰上 legacy path limit。
- **修補**：temp prefix 改 `.t-`；evolution/bundle tests 使用 workspace 內短 `.tmp` root（並 cleanup）。
- **回歸**：41 Python tests pass；cache/browser/package 全部路徑正常。
- **分類**：建設期 B3-like 工具缺陷，但由單元測試發現，未阻斷真實遊戲 task，不計自然 DOGFOOD。

## RCA-02 R2 E2E harness 選擇器錯誤（測試 oracle，不是產品 bug）

- **Observed**：第一次 R2 browser run 在 sector 1 debrief timeout；console error 0；DOM snapshot 顯示 overlay 正常，實際 action testid 為 `next-sector` 而非 harness 等待的 `overlay-next`。
- **根因**：R2 胜利 overlay 設計有 upgrade + `next-sector`，R1 才有 `overlay-next`；測試 oracle 套用了 R1 的 selector。
- **修補**：harness 改用 R2 真正可存取的 `next-sector`，保留 disabled→選升級→enabled 的流程；重跑 PASS，15 截圖、console 0。
- **分類**：B0 test harness bug；非 CNPGP 能力缺陷，不改產品 oracle。

## RCA-03 CKRS manifest 與 JIT state 時序漂移

- **Observed**：`aes bind-ckrs-v050` 回 `CKRS_V050_BINDING_INVALID: manifest bytes 不符：jit-state.json`。
- **根因**：先 build CKRS delivery manifest，再 `jit-advance O8`，`jit-state.json` 更新而 manifest 未重建。
- **修補**：JIT COMPLETE 後重新 `ledger-summary → manifest-build → manifest-verify`；AES bind 成功。
- **分類**：研究收據時序 B0；未改研究報告內容。

## RCA-04 AES plan_registry × RoundGuard 共用 goal_bindings seam（B5）

- **Observed**：真 AES CLI `plan import-native` 成功後，同一 `state.db` 執行 `round init` 得 `GOAL_KEY_CONFLICT`，訊息卻指向同一個 mission；`aes effect begin` 亦因同一 DB 無 missions row 回 `MISSION_NOT_FOUND`。
- **重現**：`C:/Projects/Agent_Workspace/AES_Workspace/cnpgp-dogfood/run/raw/03-round-init-main-conflict.json`。
- **排他**：plan/activation/ticket/result 在同一 DB 成功；RoundGuard init 在 fresh DB 成功；差異只在既有共享 `goal_bindings` row 與 RoundGuard bootstrap 順序。
- **結論**：AES v0.5.0 local CLI 的 plan_registry 與 RoundGuard 共用 goal_bindings 的相容問題（B5 AES control seam），不是 CNPGP 可自行修改的範圍。
- **處置**：不修改 `AES_Workspace/AES`；主 plan/orchestrator/effect 與 RoundGuard 分 DB workaround；正式 CR-16 strict single-DB nested mapping 保持 `HOLD`，上報 AES 系列 authority。
- **狀態**：`OBSERVED + REPRODUCED + LOCAL_STRUCTURAL`；Causal RCA 已排他，但 formal promotion 無權。

## RCA-05 AES M1 single-lane lease 限制

- **Observed**：M1 單 lane 在 T01 record-result 後 lease 仍 ACTIVE，第二 ticket grant 回 `LANE_LEASE_CONFLICT`。
- **判讀**：這是 fail-closed lease 行為，非缺陷；M1 不應同時有兩個 active lane ticket。
- **處置**：以單一複合 CNPGP evidence task 記錄；未繞過 lease 或改 state DB。

## Natural DOGFOOD

- Iteration 04 在實際 CNPGP hardening 任務中以新 Oracle 發現真實 B3：resume 接受不屬於 journal 的 checkpoint；詳見 `verification/DOGFOOD-ITER04.md`、`evidence/loops/iter04-rca/`、`evidence/dogfood/iter04/summary.json`。
- 兩個過早候選被 fresh verifier lanes（Popper、McClintock）拒絕；拒絕、rollback、重驗均保留；最終 strategy2-final 以 54 Python tests、5/7 Node tests、15 張 Edge E2E 重驗。
- 此為實際 code-review/hardening 工作發現，不是人工植入故障；仍非 host-attested 或玩家端 incident，且 root attacker 信任邊界保持 HOLD。
