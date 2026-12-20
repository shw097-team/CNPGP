# Holdout Promotion Gate (Local Structural Fixture)

此目錄是 F12/GLOBAL promotion 的本地結構測試夾具，**不是獨立人評或正式資格 holdout**。

- `resume-binding-holdout.json`：以基線 `aedb14c` 的 5 個 resume-integrity holdout cases（v1 2 + v2 3）為分母；舊版 0/5，候選 5/5。
- 其他硬指標（既有遊戲 journey、資產重建、合法 resume control）必須無退化。
- `evaluate_holdout` 若任何 hard metric 退化，回 `HOLDOUT_REGRESSION`，不得 GLOBAL admission；primary 未達 margin 回 `HOLDOUT_PRIMARY_NOT_IMPROVED`；洩漏/污染回 `HOLDOUT_CONTAMINATED`。
- 此分數只證明凍結本地案例的結構通過；不能替代真正 unseen game holdout 或 protected qualification。
