# AES 全棧 LOOP Plan（動態 DAG）

| Node | Depends | 內容 | 退出條件 |
|---|---|---|---|
| A00 | — | 掛載 AES 0.9.0/r10、CKRS plugin、Compiler 0.4.0，version/doctor receipts | `aes-raw/00-version.json`、`01-doctor.json` |
| A01 | A00 | 讀 v0.2.1 HANDOFF + current truth snapshot | baseline evidence |
| A02 | A01 | 4 個唯讀子代理並行稽核（需求覆蓋／工具防降級／破壞性負向／漂移不可變） | `audit-lanes.json` |
| A03 | A02 | RCA 與 gap 分類 | `research/audit-v021-2026-12-22/AUDIT-REPORT.md` |
| A04 | A03 | 修補（MASTER-BLUEPRINT/README/sources+重編 bundle/還原 0.2.0 dist/machine summary/OIRP/coverage atoms/capability registry+crosswalk） | 新 bundle digest、capability verifier OK |
| A05 | A04 | 回歸：pytest 90、Node 5/5+7/7、全部 verifiers、secret scan、manifest rebuild | `post-repair/*` |
| A06 | A05 | 獨立審查與 acceptance（fresh reviewer 子代理） | review receipt |
| A07 | A06 | commit、憑證安全 push、remote readback、HANDOFF 更新 | remote readback |

Claim ceiling：`TEST_ENV_ONLY_LOCAL_STRUCTURAL`；AES M1 收據（goal-binding/plan-revision/activation/ticket/grant/ALLOW/wrong-scope DENY/result）在 `aes-raw/`、`aes-wp/`、`aes-state.db`、`summary.json`。
