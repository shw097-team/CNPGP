# PACK04 · 施工、驗收與交付（CNPGP-E2E-DOGFOOD）

## 切片 DAG（投影原生 tasks.md，不另立清單）

| 任務 | 依賴 | 退出 |
|---|---|---|
| T01 |  | CKRS JIT COMPLETE + baseline receipts |
| T02 | T01 | real PA bundle + HOLD trace |
| T03 | T02 | CAC/domain schemas + fail-closed profile |
| T04 | T03 | engine core + asset tests green |
| T05 | T04 | evolution/checkpoint/recovery tests green |
| T06 | T05 | evidence/CLI/package tests green |
| T07 | T03 | R1 complete browser journey |
| T08 | T03 | R2 original dissimilar browser journey |
| T09 | T06,T07,T08 | real AES controls + reconcile |
| T10 | T07,T08 | real input/screenshot/console raw |
| T11 | T06,T09,T10 | F/NL/G dispositions + regression |
| T12 | T11 | generic manifest + GitHub remote readback |

## 驗收

- `CNPGP-AC-01`：真 PA compiler 產四 PACK、bundle digest 與 HOLD 缺件記錄
- `CNPGP-AC-02`：formal preflight fail-closed；local candidate 明確標示
- `CNPGP-AC-03`：asset 同 seed 重建 deterministic；畸形/tamper/unsafe 拒絕
- `CNPGP-AC-04`：B0-B6 路由；相同 failure 改 label/goal 仍去重
- `CNPGP-AC-05`：RCA 無排他因果回 UNVERIFIED；不得盲升格
- `CNPGP-AC-06`：Oracle/holdout/gate mutation 候選被拒
- `CNPGP-AC-07`：crash 邊界不混合 bundle；UNKNOWN reconcile 不重送
- `CNPGP-AC-08`：canary fail rollback 舊 pointer/game 且 HOLD
- `CNPGP-AC-09`：resume 同 goal key、counters 單調、fresh grant
- `CNPGP-AC-10`：experience 僅已核准、scope/version 適用可查
- `CNPGP-AC-11`：evidence 拒缺案/重複/skip/stale/foreign/tamper
- `CNPGP-AC-12`：R1 光譜港真瀏覽器完成入口→教學→五關/失敗重試→存檔
- `CNPGP-AC-13`：R2 牙衛前哨真瀏覽器完成選隊→決策→自動戰→結算→保存
- `CNPGP-AC-14`：兩遊戲 console/page error 0、截圖 SHA 寫入 manifest
- `CNPGP-AC-15`：AES 真 CLI receipts、UNKNOWN reconcile、stale grant DENY
- `CNPGP-AC-16`：兩異質遊戲共用同一 core digest；profile/game code 隔離，core 無單一遊戲規則
- `CNPGP-AC-17`：installable wheel/zip + clean install/readback + rollback
- `CNPGP-AC-18`：secret scan 0、GitHub remote readback、不是 public release
- `CNPGP-AC-19`：B3 resume 綁定 DOGFOOD：old fail/new pass、第一策略被 verifier 拒絕並回滾、第二策略 applied/resumed、holdout regression 拒 GLOBAL
