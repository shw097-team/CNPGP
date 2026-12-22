# AES 全棧 LOOP Tasks

| ID | 狀態 | 證據 |
|---|---|---|
| A00 掛載工具鏈 | DONE | `aes-raw/00-version.json`、`01-doctor.json`、`aes-raw/A00-*`、`result-A00.json` |
| A01 跨 session intake | DONE | HANDOFF/current truth baseline snapshot |
| A02 子代理並行稽核 | DONE | `audit-lanes.json`、`research/audit-v021-2026-12-22/findings.json` |
| A03 RCA/分類 | DONE | `AUDIT-REPORT.md` |
| A04 修補 | DONE | D1–D11 REPAIRED：新 bundle digest `393f3241…`、`stack/capability-registry.json`、`stack/provider-identity-crosswalk.json`、還原 0.2.0 dist |
| A05 回歸 | DONE | `post-repair/pytest.txt`（90 passed）、Node 5/5+7/7、verifiers exit 0、secret scan 0 |
| A06 獨立審查 | DONE | fresh reviewer 回覆（見 `acceptance.json`） |
| A07 上推/readback | DONE | 使用者明確核准後已 push `c549839..12811fd` 至 `origin/main`；`git ls-remote` 讀回 main `12811fd8…`、v0.1.0/v0.2.0/v0.2.1 tag objects 未變；見 `remote-readback.json` |

殘留（不阻擋本 LOOP 收尾、但屬 OPEN_BLOCKING／RECORDED，見 findings.json）：R-A1、R-A2、R-A3、R-B1、R-B2、R-B3、R-C1、R-D1、R-D2。
