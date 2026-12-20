# AES DOGFOOD Evidence Export

完整原始收據與 state DB 位於授權工作區：

`C:\Projects\Agent_Workspace\AES_Workspace\cnpgp-dogfood\`

本目錄是 CNPGP repo 的可移交摘要與關鍵收據副本，便於外部 AI/工程團隊參照；不替代原始 receipt。

## 實跑內容

- AES v0.5.0 / AMBP 2026.12.20-r6；`doctor --ckrs-root` 實際 tree 與 profile 相符。
- M1 single-lane plan `plan-cnpgp-generic-dogfood-r1`、mission `CNPGP-AES-DOGFOOD`。
- CKRS v0.5.0 binding：JIT COMPLETE + manifest verified。
- Activation `act2-0a04133b320c923c`；ticket/grant allow 與 out-of-scope deny；record-result T01（54 Python tests、12 Node tests、Edge 15 screenshots）。
- Effect fixture：begin → UNKNOWN → retry denied (`UNKNOWN_BLOCKS_RECONCILE`) → reconcile APPLIED。
- RoundGuard：main local structural ACCEPTED；round drill 3×FAILED→EXHAUSTED；unknown drill→BLOCKED_UNKNOWN。
- Raw manifest：112 files verified，`C:/Projects/Agent_Workspace/AES_Workspace/cnpgp-dogfood-manifest.json`；repo 副本 `aes-dogfood/manifest.json`。
- 額外負向收據：`aes lanes validate` 重疊 scope -> `LANE_SCOPE_OVERLAP`；M3 無 HostCapabilityReceipt -> `ACTIVATION_REQUIRED`。

## 不可避免的 HOLD

- `host_authenticity_verified=false`、不是正式 acceptance/J5。
- **AES B5 seam finding**：`plan import-native` 與 `round init` 同一 state DB 的 `goal_bindings` bootstrap 不相容（`GOAL_KEY_CONFLICT`）；未改 AES，分 DB workaround；CR-16 strict mapping HOLD。見 `AES-SEAM-FINDING.md` 與 `raw-key/03-round-init-main-conflict.json`。

## 檔案

- `summary.json`：AES run summary。
- `manifest.json`：AES 產生的 delivery manifest 副本。
- `raw-key/`：baseline、conflict、activation、result、effect、round status、manifest verify 等關鍵 raw 副本。
- `ISSUES.md`：B5 finding + blocked boundaries。
