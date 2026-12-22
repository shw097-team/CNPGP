# AES 全棧 LOOP Goal — CNPGP v0.2.1 審查與修補（2026-12-22）

- Goal ID：`goal-cnpgp-v021-aes-fullstack-audit-2026-12-22`
- Mission：`CNPGP-V021-AES-FULLSTACK-LOOP-2026-12-22`
- Objective：跨 session 讀取 v0.2.1 HANDOFF，以《CNPGP x AES_全域升級藍圖》為主角度，整合 v0.2.0 鑑定報告與外部工具整合討論，對 v0.2.1 做完整稽核（需求覆蓋、工具覆蓋/防降級、破壞性負向、漂移/不可變），修補可行缺口，重跑回歸與驗收，上推 repo。
- 約束：Main 唯一 writer；子代理唯讀；AES/CKRS/PA upstream 唯讀；background-only；不改寫 v0.1.0/v0.2.0 tags/Releases/assets 與 AMBP r4/r5/r6 archive；secret 不入 repo/log/argv；`TEST_ENV_ONLY`。
- 停止條件：最多 5 次工程迭代；同根因最多 2 策略；UNKNOWN effect 先 reconcile；Owner ruling optional 類不列阻斷。
- 完成判定：goal/plan/tasks 可讀；稽核 findings 有處置；可安全修補者已修補；重跑 pytest/Node/verifiers/secret scan 綠；上推並讀回；未關閉者明列 OPEN_BLOCKING/RECORDED。
- 結果：`V021_AUDIT_REPAIRED_WITH_RECORDED_RESIDUALS`（見 `research/audit-v021-2026-12-22/AUDIT-REPORT.md`）。
