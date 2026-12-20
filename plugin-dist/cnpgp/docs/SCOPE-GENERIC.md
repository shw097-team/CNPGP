# CNPGP 泛用性 Scope

CNPGP 是**泛用版 AI Agent 全自動化遊戲製作引擎**，不以任何單一遊戲或題材為前提。

1. 四份來源研究中的單一遊戲段落只作歷史資料；本輪不讀取、不需求、不驗收任何特定遊戲的 GDD。
2. `src/cnpgp` 為 game-neutral core：不含特定遊戲的規則、角色、關卡、品牌或世界觀。
3. 每款遊戲的內容、規則、存檔與品質目標住在 `games/<game>/` 與 `profiles/games/<game>.json`；新增遊戲不需修改 core。
4. 兩款原創參考遊戲（2D 燈謎、2.5D 戰術自動戰鬥）只證明 core 可跨 genre 共用；不把它們當作引擎的預設題材。
5. 「泛用」不代表已覆蓋所有遊戲類型或已取得 formal qualification；provider 准入、人評與 holdout 仍明列限制。

本文件對應 Owner 2026-12-21 的追加要求；取代 AMBP r1 的單一遊戲 scope 措辭，r2 `scope_state=OPEN`。
