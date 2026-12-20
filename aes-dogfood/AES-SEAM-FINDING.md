# AES B5 Finding: `GOAL_KEY_CONFLICT` on plan import + RoundGuard same-state bootstrap

## 事實

1. `aes plan import-native` 在同一 `state.db` 建立 goal binding / PlanRevision / prediction 成功。
2. 同一 mission、同一 `goal_key` 執行 `aes round init --state state.db ...` 回 exit 2：

```text
GOAL_KEY_CONFLICT: goal_key 已屬於 mission CNPGP-AES-DOGFOOD；改名／新 mission_id 不得重置
```

3. `aes effect begin` 在同一 DB 回 `MISSION_NOT_FOUND`，因 RoundGuard 的 missions row 未建立。
4. fresh DB 的 `round init` 成功；fresh DB 的 plan import + orchestrator 流程也成功。兩者交集在共用 `goal_bindings` 的 bootstrap 形狀。

## 分類與邊界

- **B5 AES control seam**；本輪權限不允許改 AES core / src。
- 正式 strict single-DB nested/round mapping CR-16 保持 **HOLD**。
- Workaround：plan/orchestrator state 與 RoundGuard/effect state 分 DB，同 mission_id + goal_key + hashes 綁定；raw 全保存。不得把 workaround 說成原生單一交易。

## 可移交的 AES 修正建議（未施行）

讓 `RoundGuard.init` 在 `goal_bindings` 已有同 mission 的合理 binding 時，接受該 row（或使用明確獨立 table / migration），而不是落入 `other -> GOAL_KEY_CONFLICT`；新增「plan import → round init → effect」同 DB 正向回歸與「不同 mission 同 goal key」負向回歸。

原始證據：

- `C:/Projects/Agent_Workspace/AES_Workspace/cnpgp-dogfood/run/raw/03-round-init-main-conflict.json`
- `run/raw/12-effect-begin` 的首次失敗保存在 `C:/Projects/Agent_Workspace/AES_Workspace/cnpgp-dogfood/raw/12-effect-begin.json`（若存在）與本輪會談 raw；後續成功收據在正式 run 目錄。
