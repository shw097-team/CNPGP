# Owner Authorization — CNPGP AMBP r7 Audit-Gap Full Remediation

日期：2026-12-22（Asia/Taipei）
Authority：current user explicit AES-stack LOOP directive in this session.

## 原話摘要（完整意旨）

用戶授權進行「AES全棧」LOOP 任務，掛載 AES、AES-CKRS、PA-ASES Blueprint Compiler、PA-ASES FDE Stack 與對應工具鏈，解決前回合「確認檢查與 RCA 結果」提出的全部主要未完成／被降級缺口，把《CNPGP × AES 全域升級藍圖》、AMBP、《CNPGP v0.2.0 全域升級落地鑑定報告》全部需求、項目與設計原意完整全量落地施工修補完成。

要求：

- 先設置可用 goal、PLAN、任務清單；
- 啟用多子代理並行協作＋AES 全棧＋完整工具鏈；
- 以 JIT orchestration＋HARNESS＋LOOP＋動態 DAG 執行施工／升級／實跑／檢測／研究／RCA／修補／回歸／驗收；
- 授權使用本地 `C:\Projects\Agent_Workspace\API KEY\GITHUB-REPO_SHW097-4.txt` 憑證，將內容、證據、產物與交付推到執行目標 repo；
- 本次必須全量施工、升級、擴充，不得留下「未完成／被降級的缺口」；
- 產物放在 `C:\Projects\Agent_Workspace\CNPGP_Workspace`。

## 生效範圍

- AMBP revision `2026.12.22-r7`；接續 r6，r4/r5/r6 archive、`v0.1.0`/`v0.2.0` tags/Release/assets 保持 immutable。
- 恢復並實際滿足 PDQS 原藍圖門檻 `overall>=85, domain>=75, Q02/Q03/Q04/Q06>=80`；不得以 75/65/70 等降級門檻替代。
- R48 execution-first QA 必須含真實 command/argv/cwd/exit/raw stdout hash；60 criteria + 15 gates 逐條真跑，validator 不得接受缺 command/raw 或 reviewer subject/build 為 None。
- R30 需有真實 WASAPI 音訊、audio cue 同步量測、input latency 量測與宣告的本地目標硬體。
- 100 lifecycle 逐列有 item-specific evidence receipt，不接受通用檔重複填充。
- OIRP coverage、acceptance evidence、R01–R63 requirement coverage、machine summary 與 current truth 對齊。
- 本輪 local 證據仍為 `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`；不宣稱 host attestation、J5、formal qualification、Steam/store 提交、人類偏好或 OSS 授權選擇。
- Main 唯一 canonical writer；子代理只讀審查。憑證只由 repo 外 helper 讀取，不入 repo/log/argv。
