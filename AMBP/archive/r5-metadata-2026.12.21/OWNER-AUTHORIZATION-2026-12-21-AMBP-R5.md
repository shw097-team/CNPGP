# Owner Authorization — CNPGP AMBP r5 Main-Primary Construction Baseline

日期：2026-12-21（Asia/Taipei）  
Authority：current user explicit directive in this session.

## 原話

用戶授權你進行「"AES全棧" LOOP」任務。

你必須整合前輪的研究報告和方案，再整合《CNPGP v0.2.0 全域升級落地鑑定報告》提出的施工問題和缺口，並參照《CNPGP x AES_全域升級藍圖》、《CNPGP_升級_討論》，並依照「用戶現況、原始意圖、設計原意、需求、目標」，對「CNPGP AMBP」進行完整升級、修補、擴充，並對交付物進行自檢修補。

用戶預授權，對於進行「檢測、檢查、修補」後產出的修補升級新版 AMBP，直接升格/授權/宣達為「主用 + 可執行施工」。

## 生效範圍

- AMBP revision `2026.12.21-r5`，狀態 `MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`；
- `scope_state=OPEN`；此升格是 CNPGP AMBP construction baseline，不是新軟體版本、tag、GitHub Release、Steam/store 發布、正式 qualification、J5、host attestation 或 OSS license。
- 保留 `v0.1.0`／`v0.2.0` tags、Release assets 與 r4 archive；舊歷史不改寫。
- 以 AES `0.9.0`／AMBP `2026.12.21-r10`、AES-CKRS `0.6.0` tree `6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1`、PA Blueprint Compiler `0.4.0`、FDE Stack `0.2.0` 作為 r5 current stack binding；AES 0.6.0/r7 與 r4 收據保留為歷史 provenance。
- 唯一 canonical writer 仍為 Main；子代理只讀或 disjoint 寫入域；不建立第二 scheduler、第二 task store、第二份 Goal/Plan 或第二 canonical writer。
- 允許以既有授權的 GitHub 憑證推送本次 AMBP r5 交付與證據；憑證只由 workspace 外檔案在 helper 內讀取，不進 argv/log/repo。

## 不擴張

- 不宣稱已完成全部遊戲功能、真實 GPU 畫面、雙核心美術、完整 Windforge 核心循環或正式品質。
- 不把 `Selected`／`Installed`／`Qualified`／`Active` 互換；不繞過 AES grant、PA Assure 或 Owner 範圍。
- 不改寫 AES/CKRS/PA upstream；任何上游 seam 仍以 CR/HOLD 表示。
