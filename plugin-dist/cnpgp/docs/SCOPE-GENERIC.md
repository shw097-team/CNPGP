# CNPGP 泛用性 Scope（Owner 2026-12-21 追加要求）

## 裁決

CNPGP 是**泛用版 AI Agent 全自動化遊戲製作工具／引擎**。它必須能承接不同類型、題材、平台與資產需求的遊戲製作；不以「口牙爭霸」或其他單一遊戲為前提、權威或交付邊界。

## 工程含義

1. 四份研究文件中的口牙爭霸段落只保留為歷史來源；本輪不讀取、不需求、不驗收其 GDD 或特定玩法。
2. `src/cnpgp` 為 game-neutral core：只含身分／前綴、AMBP、契約、procedural assets、blocker/checkpoint/evolution、experience、evidence、packaging；不得含特定遊戲的規則、角色、關卡或品牌。
3. 遊戲規格住在 `games/<game>/` 與 `profiles/games/<game>.json`；新增一款遊戲不需修改 core。
4. 兩個原創 reference games（2D puzzle `光譜港`、2.5D tactical autobattler `霓虹戰術：電路前哨`）只作異質泛用性候選證據：共享同一 `core_digest`，各自有獨立 profile、內容、存檔與玩家旅程。
5. 引擎的自動化閉環仍受 AES 授權、Oracle、holdout、rollback 與 `TEST_ENV_ONLY` 限制；不把「泛用」宣成 formal qualification 或已覆蓋所有遊戲類型。

## 追溯

- 此要求取代 AMBP r1 中所有「口牙爭霸為 scoped missing authority」之字句（AMBP r2 已修正）。
- 原 CKRS 研究報告仍保留，作為來源閱讀之歷史證據；其關於口牙附件的「MISSING」只描述歷史文件完整性，不再是 CNPGP 工程的 blocking scope。
