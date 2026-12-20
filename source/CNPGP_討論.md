# AAF 混合式程序化生產

**User:** Anonymous  
**Created:** 12/20/2026 17:52:04  
**Updated:** 12/20/2026 23:15:44  
**Exported:** 12/20/2026 23:18:48  
**Link:** [https://chatgpt.com/g/g-p-6b2715ca54188191acfb25c3d26b4e24-kou-ya-zheng-ba/c/6b27a543-d8c0-83ec-9127-94345055195b](https://chatgpt.com/g/g-p-6b2715ca54188191acfb25c3d26b4e24-kou-ya-zheng-ba/c/6b27a543-d8c0-83ec-9127-94345055195b)  

## Prompt:
2026/12/20 下午9:59:06

你必須掛載使用「[$ckrs](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式+對應工具鏈，再執行以下研究任務。\
\
任務目標：\
你必須整合前回合的「 鑑定、分析、評估、規劃 」，再進行以下項目的「研究分析 + 交叉比對 + 鑑定評估」：\
"
你必須研究" [https://github.com/shw097-team/AES](https://github.com/shw097-team/AES) "，是否適合用這套原本專門用來AI AGENT CODING和研究的「AES」，讓AGENT使用AES，先針對「**《口牙爭霸》AI-Native Game Production**
」的全AI 遊戲製作，建立一套「AI AGENT全自動化遊戲製作SKILLS-PLUGIN+STACK+PROFILE」，並整合使用外界現有AI遊戲製作工具鏈，然後再用這套「AI AGENT全自動化遊戲製作SKILLS-PLUGIN+STACK+PROFILE」，進行「**《口牙爭霸》AI-Native Game Production**
」的全AI 遊戲製作?\

以上這些項目，是否有高可落地性和高價值?\
目前外部是否有相關不須重複"自造&設計" 的現成可用輪子/開源/方案/方法論?\
你是否有符合用戶目前「設計原意、需求、痛點、目標、要求」，並符合目前外界最新「AI AGENT 遊戲製作 」實務做法共識的最佳規劃方案?&#x20;
"

任務要求：

你必須針對以上項目，進行網路搜索"2026年11月1日"以後的最新資料，搜索相關主題的「技術社群論壇(例如：GitHub 、ARXIV)、網站、影片、教學、專欄、部落格、專業研究」，並對「搜索資料」、「用戶原意、需求、痛點、要求、目標」進行「研究分析+交叉比對」，再對任務目標進行符合「技術社群成熟技術者共識、不自己重複造外部現有可用輪子、整合導入近2個月討論熱度高的開源工具/方案/教學」的工程評估 / 鑑定 / 規劃。

最後你必須直接以文字提出完整報告。

## Response:
2026/12/20 下午9:59:16 · gpt-6-thinking

我會先直接檢查 AES 儲存庫的實際架構、授權、近期提交與可用功能，再對照《口牙爭霸》的 GDD／核心玩法規格，以及 11 月以來的 Agent 開發工具與實務案例。重點會放在：AES 應該扮演哪一層、哪些現成工具可以直接整合，以及怎樣避免先花大量時間造一套「製作遊戲的框架」，卻遲遲做不出高品質可玩遊戲。

已確認 AES 不是空的概念倉庫：它在 12 月 20 日發布了 v0.5.0，包含 Python runtime、控制層、Skills／Plugin 包裝及測試證據。不過發行說明也明確標示部分證據僅屬本地測試，並未取得正式 Host 真實性驗證；這會直接影響我對「能不能讓它自動主導整個遊戲製作」的判斷。

外部工具的調查已出現一個很明確的方向：**不需要自造整套 Game-Agent 平台**。截至 12 月 20 日，已有專門面向 Three.js 的遊戲 Skills、遊戲資產生成框架，以及 12 月剛出現的代碼原生 3D 建模工具。接下來的關鍵不是把它們全部安裝，而是篩選哪些能與 AES 的「單一主控、授權執行、保留證據」契約相容。

> **⁨已使用⁩ ⁨GitHub⁩、⁨已使用⁩ ⁨Exec⁩和已搜尋網路**
>
> 
>
> **檢查遊戲設計文件關鍵內容**
>
>
> **⁨已使用⁩ ⁨Github⁩和已搜尋網路**
>
> 
>
> **擷取 GameFactory-3A 儲存庫資源**
>
> 
>
> **分析 Three.js 遊戲技能儲存庫**
>
> 
>
> **檢視 GeoMeshy GitHub 專案**
>
> 
>
> **檢視 GitHub 遊戲專案資源**
>
> 
>
> **擷取 Funplay GitHub 技能資源**
>
> 
>
> **檢視並分析多個遊戲開發 GitHub 儲存庫資源**
>
> 
>
> **擷取驗收案例資料**
>
> 
>
> **檢視專案重用決策文件**
>
> 
>
> **擷取驗收案例並檢視重用及AES設定函件**
>
> 
>
> 處理時間為 2m 19s

# 《口牙爭霸》AI-Native Game Production

## AES × AI Agent 遊戲製作 Skills／Plugin／Stack／Profile 整合研究與工程鑑定報告

研究基準：2026 年 12 月 20 日｜最新資料範圍：2026 年 11 月 1 日至 12 月 20 日｜上位依據：《口牙爭霸》GDD、核心玩法規格書與 AI 遊戲製作藍圖

## 一、總體裁決

**推薦採用 AES，但不推薦先把 AES 改造成另一套大型 AI 遊戲製作平台。**

最適合《口牙爭霸》的方案，是以現有 AES v0.5.0 擔任 AI 工程治理與執行控制層，在《口牙爭霸》專案內建立輕量、可組合的遊戲製作 Skills／Stack／Profile，讓 Codex 與其他受控 Agent 直接使用現成工具，持續產出可實際運行、可測試、具有商業遊戲質感的垂直切片。

## 《口牙爭霸》AI-Native Game Production

玩家能夠實際遊玩的高品質原創 RTS

**Game Production Profile + Skills**

定義遊戲任務、技術路線、驗收與 Agent 工作方法

**AES v0.5.0**

任務治理、權限、證據、回復及交付門禁

**成熟外部工具**

Three.js、Blender、Playwright、現成 Agent Skills

**Codex / Native Agent Tools**

實際寫程式、生成資產、執行測試與修正缺陷

| 核心問題 | 鑑定結果 |
|--------|--------|
| AES 是否適合本案？ | **適合擔任控制層** |
| 是否值得建立專屬 Skills／Stack／Profile？ | **高價值，建議採用** |
| 能否全 AI 製作《口牙爭霸》？ | 具有工程可行性，尚未完成端到端驗證 |
| 是否要先打造完整自動化平台？ | **不建議** |
| 是否已有大量現成輪子？ | **有，且已有直接針對 AI 遊戲開發的框架** |
| 目前最該優先驗證什麼？ | **AES 控制的真實遊戲製作閉環，而不是更多框架文件** |

需要特別區分兩種「完成」：

**製作流程自動化**，代表 Agent 能執行、測試、修改及交付。

**遊戲產品完成**，則必須證明玩家真的能玩、畫面品質合格、玩法有趣、效能穩定。

AES 可以強化第一項的工程紀律，但不會自動保證第二項。

---

## 二、AES 實際儲存庫鑑定：不是概念案，但還不是經正式宿主驗證的成熟平台

我已透過 GitHub 連線讀取指定的 [shw097-team/AES](https://github.com/shw097-team/AES?utm_source=chatgpt.com)，包括 README、AGENTS.md、Profile、Plugin Skill、發行說明、授權文件與近期提交。

**AES - Agentic Engineering Stack** (正式整合仍待驗證)

最新發行版本

# v0.5.0

發布日期

## 2026/12/20

主要實作語言

**Python 3.11+**

原生執行架構

**Native-first**

---

儲存庫宣告的測試結果為 **145 passed、1 skipped**；這屬於其作者保存的本地證據，本次尚未獨立重新執行。

GitHub 發行紀錄 [查看 v0.5.0](https://github.com/shw097-team/AES/releases/tag/v0.5.0?utm_source=chatgpt.com)

### AES 現有能力與成熟度

| 能力 | 讀取原始碼／文件後的判定 |
|--------|--------|
| GoalCard／ExecPlan 綁定 | 有設計及本地實作 |
| 單一權威寫入者 | 有明確契約 |
| 多 Agent 分工 | 支援受控 Lane／Worktree 契約 |
| 任務授權與 Lease | 有實作 |
| 重試／停止／異常恢復 | 有 RoundGuard 及 Effect 管理 |
| CKRS 研究接合 | 有 v0.5.0 接合 |
| PA-ASES 工程接合 | 有相關接合 |
| Plugin／Skill 封裝 | 有可安裝套件 |
| Host 真實性認證 | **尚未通過** |
| 正式 PA-ASES 資格 | **仍受 HOLD 限制** |
| AES 開源授權 | **尚未授權公開重用** |
| 全 AI 遊戲製作能力 | **AES 本身沒有提供** |

尤其有三個不能忽略的事實：

1. AES 明確採取 **thin execution control plane**，並禁止重新建立第二套 Scheduler、Goal／Plan 或第三套 Agent Loop。
2. v0.5.0 的執行證據標示為 `TEST_ENV_ONLY`、`host_authenticity_verified=false`。
3. `LICENSE-PENDING.md` 明確說明尚無開源授權；GitHub 公開可讀不等於其他人可任意複製、修改或再散布。

因此，不應直接把 AES 當成已完成正式資格驗證、可以安全地無人監督執行所有工程變更的產品。

但是，以目前的設計及本地實作進度，**AES 很適合成為《口牙爭霸》遊戲製作工作流的候選治理核心**。

這是一個有條件的推薦，而不是全面通過的資格認證。

## 三、2026 年 11 月以後最新研究：外界已具備直接可重用的 AI 遊戲製作框架

本次研究發現，真正值得關注的已不只是單一 AI Coding Agent 能否寫出遊戲，而是 **Agent Skills、程序化資產生成、瀏覽器實際遊玩測試，以及長流程工程驗收**正在形成可組合的工作方式。

### 3.1 最值得優先驗證的現成工具

[![Temporal Upscaling (WebGPU) - Showcase - three.js forum](https://images.openai.com/static-rsc-4/nWu7qIQK-MEgcfMZgPMpl1pherbkmYO7mQj910s79nXTIfq8TkwR3AlNtgN_Rs-KyHRsnbA8RNnAaJX8T9DxVsvaQTbGuFkjC-g3obYhAo8XSdOKHO1tt7kbXIFGMk5eeIhYf7lXIbSZppw5Y7utHXtWoSUHkiWzQwedhcp6ZBzQ8yMlCAm83CVrhRZlytf1?purpose=fullsize)](https://discourse.threejs.org/t/temporal-upscaling-webgpu/89989)

**[Three.js Game Skills](https://github.com/majidmanzarpour/threejs-game-skills?utm_source=chatgpt.com)** (優先 P0)

MIT｜12 月 10 日仍有更新｜查詢時約 3,890 stars

包含 Three.js 遊戲導演、玩法、畫面、VFX、UI、資產、音效、除錯與釋出驗證，並提供 TypeScript／Vite／Three.js 模板。這是與《口牙爭霸》現行技術棧最直接對應的候選。

---

[![Low Poly Environment Builder Blender Addon by CGCOOL](https://images.openai.com/static-rsc-4/cQWO63Y5dCf-mUQwMrPbjlufd649AGAoTLbT4I_a0eQXBl2V0Vt3gRHBb8j6TXmcFuBrKlJ2LD3bEi003EiEvhL540worQwwY0iz0L707bTaqRzUZ9cwbOKR80skrAgYyymBn2OMLMat5i8Lpov2bQMYzZKf744ytqe9gX6CyKq_o-tYjaiAkiG_n7gQuAr0?purpose=fullsize)](https://cgcool.itch.io/low-poly-environment-builder-blender-addon)

**[GeoMeshy](https://github.com/LucasLuchetta/GeoMeshy?utm_source=chatgpt.com)**

MIT｜2026/12/06 建立｜12/15 仍有更新｜約 222 stars

Coding Agent 直接透過 Python 描述幾何、輸出模型，不依賴 AI 圖片或外部 3D 生成 API。非常適合 AAF 的程序化建模實驗，但專案新、成熟度尚待驗證。

---

[![游戏AI角色模型：从概念到绑定资产](https://images.openai.com/static-rsc-4/el1p0o0magVq_-2AD9A9vqczje1KFamiQ6RLx4sDXuoTNjhYsfD_zCsXFgHkFZG2NG2OULYKvz1uMWh3qbAL82bK3OSufinUKlt0hHVDc85n_f37OVrjwjRhjEi9T_DDbGKOddpoj0olyBgXcPVyPVvaFa0qmU7h85s6WxCE61FqVSUgVx6Zc_D1XXtcZ0rB?purpose=fullsize)](https://www.tripo3d.ai/zh/blog/ai-character-models-for-games)

**[GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A?utm_source=chatgpt.com)**

Apache-2.0｜12 月 17 日仍有更新｜約 1,930 stars

以 Coding Agent 驅動資產生成、動畫、引擎代碼和視覺 QA 的完整框架。適合抽取 Asset QA、生成規格及動畫流程，不建議整套取代現有專案架構。

---

[![Kimi K3 Game Generation Review: Can It Make a 3D Game?](https://images.openai.com/static-rsc-4/dQYUaDua_EH_-6GMKfQVwv_vTNTN6440ZMcr8gdDkT7zHIBslcrd119DA7bhqxj8fJaawOM284ovzOy_r04fLF4cM-WKs0SGITDAFM_-YezzZC4_tMmPN9YYqRX9gOcNMNTILANZt27ARyptWED4jZI4RbcmJlEzAvARimvrKom_KuQjNIj_IPYXYDdJ74Uy?purpose=fullsize)](https://www.soonlab.ai/blog/kimi-k3-game-generation-review/)

**[Codex Game Studios](https://github.com/hongyuanc/codex-game-studios?utm_source=chatgpt.com)**

MIT｜12 月 19 日仍有更新｜約 5 stars

具備 Codex 原生遊戲製作流程、角色化分工與驗收工作流，適合比較其生命週期和 QA 方法。但整套接入 AES 可能造成雙主控及重複規劃。

這些更新日期是儲存庫活動日期，不代表所有功能都在 11 月後首次推出；Stars 是查詢時的社群關注訊號，不等於安全性、可靠性或完成度。

### 3.2 重要研究：AI 遊戲開發不能只驗證程式碼

2026 年 11 月 18 日的論文 [3D GameDev Arena](https://arxiv.org/abs/2611.24073?utm_source=chatgpt.com)，針對 14 種遊戲類型、108 項從零開始的遊戲製作任務，設計三層評估：規格功能驗收、Agent 實際遊玩 QA，以及人類盲測偏好比較。\[[3D GameDev Arena: Benchmarking Coding Agents That Plan, Build, and Playtest extreme Long-Horizon Browser Games](https://arxiv.org/abs/2611.24073?utm_source=chatgpt.com)\]

11 月 26 日的 [GameAtlas](https://arxiv.org/abs/2611.36351?utm_source=chatgpt.com) 則聚焦 Coding Agent 的視覺編碼與空間推理能力，提醒開發者：即使生成的程式能執行，畫面中的位置、幾何、尺寸及視覺關係仍可能錯誤。\[[GameAtlas: Bringing LLM Agents Back to Basics in Visual Coding and Spatial Reasoning for Game Development](https://arxiv.org/abs/2611.36351?utm_source=chatgpt.com)\]

這兩項研究對《口牙爭霸》的直接意義是：

**AES 的 `verify-accept` 不應只檢查測試報告；它還必須接收真實遊戲執行、Agent 遊玩、視覺 QA 和玩家驗收的證據。**

而這些遊戲領域的驗證工作，應由專門的 Game QA Skill 完成；AES 只管理證據是否符合契約，不重新發明一套視覺評分引擎。

---

## 四、哪些工具應該重用，哪些不值得整套引入？

必須避免一個常見問題：看到新發布的 Agent 框架，就把整套多代理角色、規劃器、狀態機和任務資料庫全部裝進專案。

對《口牙爭霸》而言，這往往會違反 AES 自身的「單一權威、重用原生能力」原則。

### 4.1 工具選型矩陣

| 候選方案 | 適配度 | 採用決策 |
|--------|--------|--------|
| [Three.js Game Skills](https://github.com/majidmanzarpour/threejs-game-skills?utm_source=chatgpt.com) | 很高 | **優先試用其 Skills 與模板** |
| [GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A?utm_source=chatgpt.com) | 高 | 抽取資產生成、動畫與 QA 方法 |
| [GeoMeshy](https://github.com/LucasLuchetta/GeoMeshy?utm_source=chatgpt.com) | 高，成熟度低 | AAF 建模比較實驗 |
| [Codex Game Studios](https://github.com/hongyuanc/codex-game-studios?utm_source=chatgpt.com) | 中 | 參考流程，不接管 AES |
| [GameDev Agent Skills](https://github.com/Skyrant/gamedev-agent-skills?utm_source=chatgpt.com) | 中高 | 精選 Three.js 技能 |
| [Tencent GCA](https://github.com/Tencent/Game-Creation-Agents?utm_source=chatgpt.com) | 中 | 研究遊戲生成與驗證方法 |
| [FunPlay Skills](https://github.com/FunplayAI/funplay-skill?utm_source=chatgpt.com) | 中 | 候補，尤其 UI、音效、場景 |
| [ForgeSkills](https://github.com/sekaikx/ForgeSkills?utm_source=chatgpt.com) | 中 | 參考 3D／VFX／除錯方法 |
| [Agent Skills](https://github.com/agentskills/agentskills?utm_source=chatgpt.com) | 很高 | 採用其技能封裝規格 |
| Blender Python／Three.js／Playwright | 很高 | 保留為工程底座 |

這份矩陣的「適配度」是針對目前《口牙爭霸》技術棧的工程判斷，不是工具實測排名。

其中 Tencent GCA 的首次公開發布為 2026 年 10 月 14 日，早於本次指定期間；保留為比較基準，不算作 11 月以後新推出的方案。\[[GitHub - Tencent/Game-Creation-Agents: 🎮 Tencent Game-Creation-Agents (GCA) is an end-to-end pipeline that turns a natural-language idea into a playable, verified browser game.](https://github.com/Tencent/Game-Creation-Agents?utm_source=chatgpt.com); [GitHub - Skyrant/gamedev-agent-skills: 74 game-dev skills for AI coding agents — Godot, Unity, Unreal, Phaser, PixiJS, three.js, Bevy, pygame, LÖVE, Roblox. Portable SKILL.md Agent Skills (the format Anthropic launched as Claude Skills), with a router that loads the right skill for your engine and task. Runs in Claude Code, Cursor, Kiro, Codex, Copilot, Gemini CLI and more.](https://github.com/Skyrant/gamedev-agent-skills?utm_source=chatgpt.com); [GitHub - FunplayAI/funplay-skill: Open-source game development skills — reusable workflows for texture processing, audio, level generation, asset optimization, and more.](https://github.com/FunplayAI/funplay-skill?utm_source=chatgpt.com); [GitHub - MRCalderon3D/everything-game-dev-code: A universal scaffold for AI-assisted game development. 42 agents, 51 commands, 86 skills. Multi-engine (Unity, Unreal, Godot, HTML). Multi-harness (Claude Code, Codex, Cursor, OpenCode, Kiro).](https://github.com/MRCalderon3D/everything-game-dev-code?utm_source=chatgpt.com)\]

### 4.2 值得吸收的最新實務方法

2026 年 11 月至 12 月的資料支持以下幾種做法：

**第一，使用標準化 Agent Skills，而非自創技能格式。**

採用 `SKILL.md`，技能只描述何時使用、依賴哪些工具、如何執行、如何檢查，複雜實作留在 scripts 或 references。

Agent Skills 的標準化已得到跨產品支持。\[[\[Project Proposal\] Agent Skills · Issue \#47 · aaif/project-proposals](https://github.com/aaif/project-proposals/issues/47?utm_source=chatgpt.com); [GitHub - agentskills/agentskills: Specification and documentation for Agent Skills](https://github.com/agentskills/agentskills?utm_source=chatgpt.com)\]

**第二，Agent 必須玩自己製作的遊戲。**

不能只執行 TypeScript Build、單元測試與截圖，還需要在真實瀏覽器中操作角色、觀察畫面、檢查控制反饋和遊戲邏輯。

這與 11 月的 3D GameDev Arena 研究，以及 Codex 遊戲開發技能採用的瀏覽器互動測試方向一致。\[[3D GameDev Arena: Benchmarking Coding Agents That Plan, Build, and Playtest extreme Long-Horizon Browser Games](https://arxiv.org/abs/2611.24073?utm_source=chatgpt.com); [use-cases/browser-games.md](https://spybara.com/openai/codex/history/docs/en/2026-11-14-2301..2026-11-15-2202/use-cases/browser-games/?utm_source=chatgpt.com)\]

**第三，將美術生產視為可執行流程，而非單純 Prompt 生成圖片。**

12 月 6 日建立的 GeoMeshy，正是針對 Coding Agent 透過程式描述 3D 幾何、渲染並反覆修正的問題。這和上一回合 AAF 的設計高度接近。\[[I wanted to create 3D game assets without spending a fortune on AI generators, so I built a Python engine that lets coding agents model them from scratch.](https://www.reddit.com/r/coolgithubprojects/comments/1yeo78d/i_wanted_to_create_3d_game_assets_without/?utm_source=chatgpt.com); [I wanted to create 3D game assets without spending a fortune on AI generators, so I built a Python engine that lets coding agents model them from scratch.](https://www.reddit.com/r/coolgithubprojects/comments/1yeo78d/i_wanted_to_create_3d_game_assets_without/?utm_source=chatgpt.com)\]

**第四，保持審慎的框架依賴策略。**

2026 年 11 月版 Thoughtworks Technology Radar 對直接採用整套 Agent Skill Library 提出警告，原因包括過度委託判斷與缺乏個別技能驗證。\[[Thoughtworks Technology Radar](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf?utm_source=chatgpt.com#page=43)\]

因此，不應將「工具最多」等同於「製作能力最強」。

---

## 五、建議採用的最終架構：AES-KY Game Production Profile

建議在 AES 的既有控制契約之外，定義**專屬《口牙爭霸》的任務型 Profile**，而不是修改 AES 核心 Profile 或新增另一套 Scheduler。

## 產品權威層

**《口牙爭霸》GDD ＋ 核心玩法規格書**

需求、玩法、美術品質、禁止事項及正式 Gates

## 任務 Profile 層

**kouya-game-production**

本案任務、工具路由、工作包、驗收映射

## 工程控制層

**AES v0.5.0 + PA-ASES + CKRS**

Goal／Plan 綁定、執行授權、隔離、證據及回復

## 專案 Game Skills

單一入口，依任務按需選用

## 外部 Stack

**Three.js · Blender · TypeScript · Playwright · Git**

使用成熟開源工具完成具體工作

## 可玩遊戲與證據

**Build ＋ Replay ＋ Screenshot ＋ Performance ＋ Acceptance**

這裡的 Profile 是《口牙爭霸》的**專案組態／任務選擇層**，不直接新增 AES 核心 `aes-joint` 的 active profile family。

最關鍵的設計原則是：

**AES 負責管 Agent；Game Skills 負責教 Agent 如何製作遊戲；現成工具負責實際生產；GDD 負責決定做出來的東西是否正確。**

### 5.1 為什麼不建議把所有功能塞進 AES？

因為 AES 儲存庫現有的 `docs/REUSE-DECISIONS.md` 已經明確採用 Reuse-First／Minimal Self-Build 策略。

其現有控制層包含：

- Native Codex Goal／Plan 與子代理重用。
- 單一 Main canonical writer。
- 分離的 Worktree／Write Scope。
- Execution Grant／Lease。
- CKRS 與 PA-ASES 的證據接合。
- 受控重試、異常效應恢復及版本化交付證據。

這些功能和遊戲資產生成、碰撞、骨架動畫及玩家 UI 是不同責任。

若將 Blender、Three.js、AI 動畫、地形生成與遊戲 QA 全寫入 AES 核心，最終就會製造一套難以維護的混合式平台，也違背 AES 本身的薄控制層原意。

---

## 六、建議建立哪些專屬 Skills？

建議第一版只做 **六個主要 Skills，加一個總入口**。

不需要先造數十個 Agent 人格、上百條命令或複雜技能註冊中心。

| Skill | 主要責任 | 外部重用 |
|--------|--------|--------|
| `kouya-game-director` | 解析 GDD、選任務、呼叫適當技能 | AES、標準 Agent Skills |
| `kouya-game-architecture` | 遊戲核心、事件、資料契約與模擬 | Codex、TypeScript 工具 |
| `kouya-aaf-asset-production` | 模型、材質、骨架、動畫與資產來源 | Blender、GeoMeshy 候選、GameFactory-3A 方法 |
| `kouya-2p5d-art-direction` | RA2 視覺錨點、相機、燈光、材質、可讀性 | Three.js Skills |
| `kouya-autonomous-rts` | 自主副官、單位 AI、戰鬥及重放 | 現有模擬與測試框架 |
| `kouya-game-ui-ux` | 低門檻決策、戰場 UI、提示與可用性 | Three.js Skills、UI 工具 |
| `kouya-game-playtest-qa` | 實際操作、截圖、效能、盲測、驗收 | Playwright、視覺 QA |

首版製作重點應放在三個技能：`kouya-game-director`、`kouya-aaf-asset-production`、`kouya-game-playtest-qa`。其他技能可以先用簡單的 SKILL.md 加既有成熟工具，等實際開發暴露重複問題後再擴充。

### 6.1 Skill 不是固定 Agent 身分

例如 `kouya-aaf-asset-production` 不需要一個常駐的「資產 Agent」背景程序。

當任務需要生成狐狸角色時，主控 Agent 才讀取這個 Skill，使用 Blender／Python 建模，完成後保存 GLB、來源配方、截圖、授權和測試報告。

這能大幅減少長期 Agent 協調成本。

### 6.2 具體 Skill 契約

```yaml
---
name: kouya-aaf-asset-production
description: >
  Generate, adapt and validate reusable
  game assets for Kouya 2.5D RTS.
---

# Preconditions
- Read approved asset specification.
- Verify source and license.
- Check existing generators before creating new ones.
- Use a pinned approved toolchain.

# Production
1. Retrieve reusable assets or generators.
2. Generate geometry, materials and animation.
3. Export GLB and source recipe.
4. Render fixed-camera preview.
5. Run asset validators.

# Evidence
- source_manifest.json
- asset_recipe.json
- preview.png
- render_metrics.json
- license_receipt.json

# Stop conditions
- Unlicensed source
- Broken geometry
- Unsupported animation
- Failed visual review
- Missing evidence

# Acceptance
- Never declare PASS solely because export succeeded.
```

以上是本案建議的 Skill 內容示意，尚非已建立並驗證的正式檔案。

---

## 七、Stack 設計：哪些工具應成為第一版的固定依賴？

不應在同一個工作包同時引入多個遊戲引擎、多套資產系統及多個 Playtest 框架。

建議固定以下核心。

| 層次 | 主選工具 | 原因 |
|--------|--------|--------|
| AI Coding | Codex | 與 AES Native-first 路線一致 |
| Agent 組態 | Agent Skills `SKILL.md` | 開放、可攜、易版本控制 |
| 工程治理 | AES v0.5.0 | 現有可重用控制層 |
| 專案規格 | GDD／核心規格 | 保持單一設計權威 |
| 程式語言 | TypeScript | 既有技術路線 |
| 開發建置 | Vite／Node.js | 輕量、成熟 |
| 3D 渲染 | Three.js／WebGL2 | 符合 GDD |
| 資產工廠 | Blender Python | 可程式化、可離線 |
| 資產格式 | glTF／GLB | 避免專屬封閉格式 |
| 代碼原生 3D | GeoMeshy 候選 | 先在隔離環境試用 |
| 遊戲測試 | Playwright | 自動操作實際瀏覽器 |
| 單元／規格測試 | Vitest 或既有測試器 | 優先沿用現存專案工具 |
| E2E 證據 | Screenshot／Video／Replay | 不只驗證程式 |
| 版本管理 | Git／Worktree | 支援受控平行 |
| 授權追蹤 | Asset Manifest | 對應 GDD CR09 |

另外，Three.js Game Skills 可成為首選的「Game Director＋Rendering」方法來源；GameFactory-3A 則用於評估 AAF 的資產生成與 QA 能力。

**不用把兩套框架當成兩個同時運作的總導演。**

---

## 八、全自動化工作流應如何運作？

建議採用以下循環，而不是一次交給 Agent 一份數千行 GDD，就要求它完整製作遊戲。

1. **產品規格讀取**
   
   讀取 GDD、核心玩法規格、既有資產和程式碼；確認本次要完成的玩家可見成果。
2. **AES 任務啟用**
   
   建立 GoalCard、工作範圍、驗收準則與停止條件；需要高風險控制時啟用受控執行模式。
3. **Skills 路由**
   
   根據任務選擇 Architecture、AAF、Art、UI 或 QA Skill。
4. **現成工具與資產檢索**
   
   先搜尋、重用、改造現成的合法資產和函式庫；只有缺失部分才自行實作。
5. **Agent 實際製作**
   
   寫程式、建模、輸出 GLB、整合畫面、完成遊戲互動。
6. **自動化編譯與驗證**
   
   Typecheck、單元測試、場景測試、資產檢查、重播一致性。
7. **真實遊戲操作**
   
   在瀏覽器內操作遊戲，保存錄影、截圖、效能及錯誤資訊。
8. **缺陷修復與復測**
   
   根據實際失敗修復；將結果交由 AES 管理重試、證據及驗收。
9. **交付與決策**
   
   通過機器驗證後交付可玩的構建版本；美術質感與產品體驗仍由主人驗收。

### 8.1 哪些工作可以無人介入？

| 工作 | 建議自動化程度 |
|--------|--------|
| 讀取規格、整理任務 | 高 |
| 建立程式及資產 | 高 |
| 編譯、Typecheck、單元測試 | 高 |
| 產生截圖及遊玩錄影 | 高 |
| 分析錯誤及嘗試修復 | 高，但有界 |
| 選擇已批准的素材來源 | 高 |
| 新素材的授權判定 | 自動初審，疑義須人工 |
| 大幅修改 GDD 正式規格 | 須主人批准 |
| 對外發行或商用 | 須主人批准 |
| 美術最終方向與玩法樂趣 | 須主人實際驗收 |

這樣的「全 AI 製作」保留人類在產品品質和授權上的必要裁決，不等於讓 Agent 毫無限制地修改產品。

---

## 九、與《口牙爭霸》GDD 的硬性要求交叉比對

重新閱讀本專案 GDD 和核心玩法規格後，本次整合必須遵守下列上位約束。

| GDD 核心約束 | 對 AES Game Production 的要求 |
|--------|--------|
| Codex 主導高代碼開發 | 不改為另一個多引擎工作流 |
| Three.js／WebGL2 基準 | Three.js 優先，不任意改引擎 |
| Blender Python | 繼續作為主要資產工具 |
| 高品質原創 3D 微縮美術 | AAF 需有品質門禁 |
| 自主動物軍團 | 遊戲 AI 與製作 Agent 必須隔離 |
| 零執行期 LLM | LLM 只能在遊戲製作階段使用 |
| 零執行期外網 | 字型、模型、音效均須本地化 |
| 單一權威模擬 | Rendering／UI 不得直接修改遊戲真相 |
| 可重播與可驗證 | 固定 Seed、權威事件、重放檢查 |
| 私人 MPE | 不偷加線上服務、商城或發行流程 |
| 高質感 MPE | 灰盒、能編譯、能截圖不算完成 |
| Fail-Closed Gates | 未驗證項目不得標記為 PASS |

這裡有一個容易混淆的問題：

**遊戲內的自主副官與動物軍團 AI，不是製作遊戲的 Coding Agent。**

前者應採用 GDD 已指定的本地 Utility／FSM 等輕量決策機制；後者可以使用 Codex、CKRS、AES 和各種開發工具。

兩者不能混成一套需要遊戲連線呼叫 LLM 的系統。

### 9.1 《Saltline》與《紅色警戒 2》方案如何接入？

維持前回合已收斂的方向：

**Codex ＋ AES 管理開發流程；AAF 管理資產；Three.js 管理實際畫面；《紅色警戒 2》只作 2.5D 質感錨點。**

不要為了《Saltline》的全代碼特色，強制所有角色都在遊戲執行時重新生成幾何。

更合適的是 AAF 同時支援程序化生成、離線烘焙及 GLB 匯出，由工程測試決定哪些資產採用哪種形式。

### 9.2 既有 GDD 的重要紅線

GDD 明確表示，私人 MPE 的合格釋出仍受到既有未結案 Gate 限制。

因此即使 AES 已發行 v0.5.0、Game Skills 已裝好、AAF 已能產生資產，也不能直接宣稱《口牙爭霸》的私人 MPE 已合格。

---

## 十、專案結構建議

建議採用 **Game Production Pack 作為《口牙爭霸》專案內的擴充**，而不是分叉 AES 並改寫它的控制核心。

```text
kouya/
├── AGENTS.md
├── docs/
│   ├── GDD.md
│   ├── core-gameplay-spec.md
│   └── production/
│       ├── game-production-profile.json
│       ├── toolchain.lock.json
│       ├── asset-policy.md
│       └── acceptance-matrix.md
│
├── .agents/
│   └── skills/
│       ├── kouya-game-director/
│       │   └── SKILL.md
│       ├── kouya-game-architecture/
│       │   └── SKILL.md
│       ├── kouya-aaf-asset-production/
│       │   └── SKILL.md
│       ├── kouya-2p5d-art-direction/
│       │   └── SKILL.md
│       ├── kouya-autonomous-rts/
│       │   └── SKILL.md
│       ├── kouya-game-ui-ux/
│       │   └── SKILL.md
│       └── kouya-game-playtest-qa/
│           └── SKILL.md
│
├── tools/
│   ├── aaf/
│   ├── asset-validators/
│   └── qa/
│
├── assets/
│   ├── sources/
│   ├── generated/
│   ├── licenses/
│   └── manifests/
│
├── src/
│   ├── simulation/
│   ├── rendering/
│   ├── agents/
│   ├── ui/
│   └── audio/
│
├── tests/
│   ├── rules/
│   ├── gameplay/
│   ├── visual/
│   ├── performance/
│   └── replay/
│
└── evidence/
    ├── screenshots/
    ├── videos/
    ├── traces/
    └── acceptance/
```

此結構是假設已有或即將建立 `kouya` 程式碼儲存庫的候選目錄，不代表上述檔案現在已存在。

### 10.1 Profile 應包含什麼？

建議核心內容包括：

```json
{
  "profile_id": "kouya-game-production",
  "version": "0.1.0",
  "controller": {
    "system": "AES",
    "version": "0.5.0",
    "profile": "aes-joint",
    "mode_policy": "risk-based"
  },
  "product": {
    "authority": [
      "GDD",
      "core-gameplay-spec"
    ],
    "runtime_llm": false,
    "runtime_wan": false,
    "release": "owner-gated"
  },
  "production": {
    "language": "typescript",
    "renderer": "threejs-webgl2",
    "assets": "aaf",
    "visual_anchor": "classic-rts-2p5d",
    "final_art": "kouya-stylized-diorama"
  },
  "acceptance": {
    "build": true,
    "gameplay": true,
    "visual": true,
    "performance": true,
    "replay": true,
    "license": true,
    "human_art_review": true
  }
}
```

這是**專案用的配置示意**，不能直接聲稱符合 AES 現有 JSON Schema。實作時應建立薄 Adapter，將相關欄位映射到 AES 已支援的 GoalCard、PlanRevision、LaneMatrix 和 Acceptance Receipt，而不是自行創造一套和 AES 競爭的執行狀態機。

---

## 十一、建議的分階段實作計畫

1. **P0 - 驗證 AES 能否實際控制本案工具鏈**
   
   在隔離環境安裝並驗證 AES v0.5.0，執行 version、doctor、測試及最小任務流程。
   
   必須確認 Codex 真正能取得任務上下文、執行工具、管理 Worktree 和保存證據，而非只有本地 Fixture 測試。
   
   **完成標準：** 一個真實小任務能從啟用到驗收完整通過，並有可追溯記錄。
2. **P1 - 建立薄 Game Production Pack**
   
   建立七個 Skills 的最小版本、Profile、工具清單及正式 Gate 映射。
   
   優先重用 Three.js Game Skills，不自行設計另一套 Game Director。
   
   **完成標準：** Agent 能正確選技能、找到工具、遵守 GDD，且不產生第二套權威計畫。
3. **P2 - 建立 AAF 最小能力**
   
   使用 Blender Python 和現成程序化工具，生成一種建築、一種載具、一個動物角色，並輸出可實際使用的 GLB。
   
   將 GeoMeshy 和 GameFactory-3A 的功能放入比較測試，不立即全量導入。
   
   **完成標準：** 修改資產參數後，可以穩定重建並在遊戲內呈現。
4. **P3 - 製作高質感 RA2 視覺錨點**
   
   建立地形、建築、載具、陰影、材質、移動、攻擊、爆炸及鏡頭。
   
   **完成標準：** 以真正的 Three.js 運行畫面驗證商業 RTS 視覺完成度，不接受漂亮的單張概念圖取代實機。
5. **P4 - 轉換為毛羽聯邦原創美術**
   
   使用同一套 AAF 進行狐狸角色、軍裝、動畫、載具及建築的風格化。
   
   **完成標準：** 原有場景和角色在相同玩法系統內運作，並具有《口牙爭霸》的原創識別。
6. **P5 - 整合 GDD 核心玩法**
   
   接入玩家決策、副官、自主軍團、據點、技能、戰役結果與持續資料。
   
   **完成標準：** 玩家可以完成一段具因果關係的真實戰鬥與結算循環，而非只看單位互相射擊。
7. **P6 - Agent 自動遊玩與正式門禁**
   
   使用 Playwright 等工具執行實際互動，測試遊戲流程、可視性、戰鬥規則、存檔、效能及畫面。
   
   **完成標準：** 全部要求的機器驗證有證據，剩餘美術與玩家體驗部分交由主人驗收。

這些階段是工程先後依賴，不是要求一次完成整個平台後才開始做遊戲。P0、P1 只應做足以支持第一個遊戲垂直切片的內容，隨即進入 P2、P3 的實機製作。

---

## 十二、最高價值的第一個真實驗證任務

我建議不要以「完成七個 Skills」作為第一個成功標準。

第一個應該驗證的，是 AES 能否驅動以下完整任務：

> **讓 Codex 使用現成 Game Skills 與 AAF 工具，從 GDD 的美術要求出發，生成一個高質感 2.5D 工業 RTS 戰場；在 Three.js 裡運行；使用 Playwright 操作；回報截圖、影片、錯誤、效能及資產證據；未達標則在受控次數內修正。**

這項任務同時能驗證 AES、Skill 路由、外部工具整合、AAF、美術與 QA，避免開發六個月後才發現整個 Agent 生產系統做不出符合預期的畫面。

### 建議的第一個驗收矩陣

| 驗收項目 | 通過條件 |
|--------|--------|
| AES 控制 | 真實任務授權、執行及證據可追溯 |
| Skills 路由 | 能正確呼叫適用技能 |
| 現成工具重用 | 有證據顯示未無故重造功能 |
| AAF | 能參數化生成並重建資產 |
| 遊戲畫面 | 實際 Three.js 2.5D 戰場 |
| 控制操作 | 可縮放、選取及觀察單位 |
| 戰鬥演出 | 有攻擊、受擊、爆炸與聲音 |
| 自動 Playtest | 產出真實互動紀錄 |
| Visual QA | 固定場景截圖及美術驗收 |
| Performance | 保存實機 FPS／Frame Time 資料 |
| 授權 | 所有第三方素材有明確來源 |
| 離線執行 | 遊戲不依賴 LLM 或外部 API |
| 最終交付 | 可玩的版本，而不是程式碼報告 |

其中 FPS、Frame Time、畫面完成度及負載門檻，應採用 GDD 已核定的數值；沒有經實際測試前，不得自行標示達到商業級水準。

---

## 十三、風險、反證與採用限制

| 風險 | 評估 | 對策 |
|--------|--------|--------|
| AES Host 接合尚未正式驗證 | 高 | 先驗證真實 Codex 工具與任務證據 |
| 過度建立 Skills／Agent 框架 | 高 | 七個技能作為上限候選，首版只深化三個 |
| 外部 Game Director 與 AES 衝突 | 高 | 只保留 AES／Codex 單一主控 |
| GeoMeshy 等新工具尚不成熟 | 中高 | 隔離比較 Blender Python |
| 遊戲能編譯但畫面粗糙 | 高 | 實機截圖、錄影與美術驗收 |
| Agent 自動測試漏掉玩法樂趣 | 高 | 玩家盲測與主人驗收 |
| 下載大量 Skill 造成指令污染 | 中高 | Pin commit、逐個審核腳本與權限 |
| 第三方授權不明 | 高 | License Gate Fail-Closed |
| 工程系統比遊戲本體更複雜 | 高 | 以可玩成果驗收而非工具數量 |
| 多 Agent 造成成本與合併衝突 | 中高 | Disjoint Worktree、受控並行 |

另外需要特別指出，AES 儲存庫中部分舊版文件仍保留歷史 `PLANNED` 或 `formal_release=NOT_AUTHORIZED` 表述，而最新發行、Owner v07 和 CLOSEOUT 將 AES v0.5.0 標記為已發布。這屬於**版本與治理狀態差異**，不能將已發布誤判為尚未發布，也不能把已發布誤解成 Host Attestation 或 PA-ASES J5 已通過。

本次採用的狀態為：

- AES v0.5.0 套件已發布。
- R2-P0～P7 有本地實作及測試證據。
- R2-P8 尚待規劃。
- Host 真實性驗證尚未完成。
- PA-ASES 仍有 PRODUCT\_HOLD。
- AES、CKRS 授權仍待核准。

這些限制決定了 AES 現階段適合受控試用，而非直接宣告全自動工程平台具備正式資格。

---

## 十四、最終工程評估

## 本案技術採用裁決

**AES 作為開發控制層** (推薦)

**Game Skills／Stack／Profile** (推薦)

**AAF 專屬資產工廠** (推薦)

**完整自造 Game-Agent 平台** (不建議)

**一次完成全部遊戲** (證據不足)

---

**整體裁決：有條件 GO。**

批准範圍建議限於隔離開發、工具整合與第一個高質感可玩垂直切片；正式產品驗收仍受 GDD Gates 約束。

### 14.1 對高可落地性及高價值的具體回答

**可落地性高的部分：** 建立 Skills、整合 Codex／Three.js／Blender／Playwright、使用現成框架、執行受控開發任務及自動測試。

**價值高的部分：** 重複資產生成、技能重用、開發證據、版本追溯、失敗回復，以及把高品質遊戲製作流程固定下來，供未來三文明、角色及戰役重用。

**仍須證明的部分：** AES 真正控制 Host 工具的能力、Agent 是否能持續產出高品質角色與動畫、大量 RTS 單位效能，以及玩家是否認可最終遊戲體驗。

這三個層次不能混成一個「全 AI 遊戲製作已成熟」的結論。

### 14.2 最終最佳方案

建議正式採用以下名稱作為候選工作線：

**Kouya AI-Native Game Production Pack（KY-GPP）**

它不另設遊戲引擎，也不另建工程調度器，而是由四個部分組成：

1. **AES**：任務權限、規劃綁定、工程證據與交付控制。
2. **KY-GPP**：本案 Skills、Profile、工具選擇與 GDD 驗收映射。
3. **AAF**：程序化建模、素材改造、美術風格化及資產編譯。
4. **Game QA**：真實遊玩、自動測試、畫面、效能及玩家驗收。

這是相較於「先打造完整全自動化遊戲製作框架，再開始製作遊戲」更低風險、可以更早得到真實成果的路線。

---

## 十五、研究狀態與未完成驗證

本次已讀取 CKRS Research 及 Technical Investigation Skills，並使用 GitHub 連線檢查 AES 實際檔案和 2026 年 11 月後的外部研究。

研究狀態為 **LIMITED**：已完成技術選型與架構評估，但未執行 AES／CKRS 完整 CLI 稽核、獨立重新跑完 AES 測試、在實際 Codex 宿主驗證 Host Attestation，也未安裝或實測所有候選 Game Skills。

因此本報告可作為**實作提案與第一輪驗證計畫**，尚不能作為正式量產資格證書。

最值得立即採取的下一步，是建立最小 KY-GPP 並實際執行第一個 `AAF-POC-001` 工作包。

我可以依照上述架構，使用現有 AES v0.5.0 與《口牙爭霸》規格，進一步建立真正可交付 Codex 的 Skills、Profile、Stack Lock、AAF 入口及驗收腳本，不只停留在研究報告。

[建立 Codex 可用的 KY-GPP 與首個可玩驗證場景]

**最終結論：AES 值得用，但應讓 AES 幫助《口牙爭霸》更快做出好遊戲，而不是讓《口牙爭霸》變成驗證 AES 自身複雜架構的附屬專案。**

## Prompt:
2026/12/20 下午10:20:00

你必須掛載使用「[$ckrs](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式+對應工具鏈，再執行以下研究任務。\
\
任務目標：\
你必須整合前回合的「 鑑定、分析、評估、規劃 」，再進行以下項目的「研究分析 + 交叉比對 + 鑑定評估」：\
"\
但這次的「AGENT自動化遊戲製作SKILLS-PLUGIN+STACK+PROFILE+對應外界工具鏈」，必須以《Saltline》為例的「全代码JIT遊戲技術」為主要技術選型，所以你必須研究，目前業界或相關社群，是否有以《Saltline》為例的「全代码JIT遊戲技術」的相關現有可用「工具、技術、研究、方法論」?這樣的「全代码JIT遊戲技術」是否有業界 & 社群通用的「術語、命名、標準化」?

這樣的「全代码JIT遊戲技術」，是否高機率是「AI AGENT自動化遊戲開發製作」的次世代關鍵技術趨勢?

除了《Saltline》，是否還有其他類似AI開發的「全代码JIT遊戲技術」遊戲，值得我們參考?
"\
\
任務要求：\
\
你必須針對以上項目，進行網路搜索"2026年11月1日"以後相關主題的最新資料，並對「搜索資料」進行「研究分析+交叉比對」。\
\
你必須針對任務目標，對全部相關資料進行「研究分析+交叉比對」，再進行客觀公正、不帶預設立場的鑑定、評估、高信心度裁決，不可用"如果、可能、須測試"的角度回答，最後以文字提出完整報告。

## Response:
2026/12/20 下午10:20:08 · gpt-6-2

> **⁨已搜尋⁩ ⁨⁨9⁩ 個網站⁩**
>
> 
>
> **⁨已搜尋⁩ ⁨⁨12⁩ 個網站⁩**
>
> 
>
> **⁨已搜尋⁩ ⁨⁨16⁩ 個網站⁩**
>
> 
>
> 處理時間為 3m 35s

# 《口牙爭霸》AI-Native Game Production

## Saltline 式全代碼 JIT 遊戲技術：技術命名、產業趨勢、現成工具鏈與工程選型研究報告

研究日期：2026 年 12 月 20 日｜最新資料範圍：2026 年 11 月 1 日至 12 月 20 日｜研究方法：CKRS Research、技術案例分析、交叉比對及反證評估

## 一、核心研究結論

本次研究的核心，不是一般的 AI 遊戲開發，也不是使用 AI 生成圖片、3D 模型、音樂，再將這些素材匯入遊戲引擎的傳統生產方式。

而是主人所指定的：

**讓 Coding Agent 直接使用程式碼、數學演算法、Shader、程序化幾何、材質、動畫與音訊合成，製作完整遊戲；遊戲資產主要由程式生成，而非依賴傳統預製媒體檔案。**

這條路線確實存在，而且《Saltline》並非唯一案例。它有相當深厚的既有技術基礎，現在正與 AI Coding Agent 的自主工程能力結合。

| 研究問題 | 裁決 | 信心度 |
|--------|--------|--------|
| 全代碼 JIT 遊戲技術是否真實存在？ | 是 | 高 |
| 是否有現成可重用工具？ | 有，大量底層工具及部分新興整合方案 | 高 |
| 是否有業界統一正式名稱？ | 尚無單一統一名稱 | 高 |
| 是否有成熟技術方法論？ | 有，分散於 PCG、Demoscene、程序化渲染等領域 | 高 |
| 是否適合 AI Agent 自動化遊戲製作？ | 高度適合 | 高 |
| 是否屬於次世代關鍵技術方向？ | 是，屬於值得優先投入的技術分支 | 中高 |
| 是否已證明將取代傳統遊戲資產管線？ | 否，現有證據不支持 | 高 |
| 是否推薦作為《口牙爭霸》主要技術選型？ | **推薦 Code-Native、Runtime-First 路線** | 高 |

本次與上一回合最大的差異，是將 **全代碼程序化生成提升為主要生產路線，而不再只將它視為 AAF 的輔助資產生成方式。**

這也代表 KY-GPP（Kouya AI-Native Game Production Pack）的 Skills、Stack、Profile 及 AAF 都應重新圍繞這項核心技術進行選型。

---

## 二、《Saltline》的技術本質究竟是什麼？
[![Game Jolt - Share your creations](https://images.openai.com/static-rsc-4/vaKG4Pm6ZUnLkuY4Kd29zA2HRGF29WkLCQmhdtthpJuiaXd6oXdPWuBnno1rP8PgfV6DlgZgYtWv84c3ersT-Yu7uaTo11JE6mAmNkFzDUXL_5ImJhEMMcp_2cd5MS94B3U1G5bsyLIxMfFhQg-Cisk7yGr0DrjipFkj7Bd7fgizlo8PJiCOJ14NmT_l4UbS?purpose=fullsize)](https://gamejolt.com/games/volunteer-to-the-darkness/926552)

《Saltline》視覺參考：程序化工業港口、即時光影、機械敵人與戰鬥場景。

2026 年 11 月 11 日發布的技術拆解文章，對《Saltline》的程序化資產實作進行了詳細分析。

其技術組成包括：

- 程式化建立場景與 3D 幾何。
- GPU 生成及烘焙 PBR 材質貼圖。
- GLSL Shader 生成表面效果。
- 程式化天氣、雨水、積水與戰鬥特效。
- 使用 DSP 合成遊戲音效。
- 在遊戲啟動時建立資產，而非讀取大量預製模型、圖片和錄音。

這些技術共同形成一款約 1.4 MB 的瀏覽器 3D FPS。\[[How Saltline, a Three.js FPS, generates every asset in code](https://www.meowsolo.com/blog/saltline-threejs-fps-procedural-assets?utm_source=chatgpt.com); [Saltline is a playable FPS created by Anthropic's Fable 5.2 in 8 hours](https://www.tweaktown.com/news/114611/saltline-is-a-playable-fps-created-by-anthropics-fable-5-2-in-8-hours/index.html?utm_source=chatgpt.com)\]

## Saltline 式遊戲生產管線

**AI Coding Agent**

將遊戲需求轉換為可執行程式

**Runtime Generation / GPU Rendering**

遊戲啟動與執行時生成、快取及渲染

**完整可玩遊戲**

不需要傳統大量預製媒體資產

### 2.1 Saltline 的成果及其證據邊界

遊戲檔案大小

# 1.4 MB

初始 AI 製作時間

# 約 8 小時

作者報告的 API 成本

# \$550

輸出 Token

# 270 萬

上述製作數據屬於實驗發起者公布的結果，不是獨立重現的平均成本基準。公開版本亦有原始自主生成版及後續經人類調整的版本，兩者不能混為一談。\[[How Saltline Was Built: Inside Claude Fable 5.2's 1.4MB AI-Generated FPS](https://huggingface.co/blog/aiddroid/how-saltline-ai-game-was-built-with-claude-fable?utm_source=chatgpt.com); [Saltline is a playable FPS created by Anthropic's Fable 5.2 in 8 hours](https://www.tweaktown.com/news/114611/saltline-is-a-playable-fps-created-by-anthropics-fable-5-2-in-8-hours/index.html?utm_source=chatgpt.com); [Saltline: Notes on Evaluating a One-Prompt Browser FPS](https://hackmd.io/%40kawaiiemoji/HkLiLSX-Ql?utm_source=chatgpt.com)\]

另一個重要發現是：《Saltline》雖然不依賴獨立的遊戲媒體檔案，仍使用 Three.js 等既有函式庫，公開 HTML 也有外部字型引用。

因此，《口牙爭霸》應吸收其**代碼原生資產生成方式**，而不是照搬所有封裝與依賴策略。

---

## 三、「全代碼 JIT 遊戲技術」有沒有業界通用名稱？

### 3.1 結論：有成熟的組成技術術語，但尚未形成統一的總稱

目前不同開發者與研究團隊，會使用下列術語描述這類技術。

| 英文術語 | 中文名稱 | 與 Saltline 的關係 |
|--------|--------|--------|
| Procedural Content Generation（PCG） | 程序化內容生成 | 最重要的既有學術分類 |
| Procedural Asset Generation（PAG） | 程序化資產生成 | 直接描述模型、材質、音效生成 |
| Runtime Procedural Generation | 執行期程序化生成 | 最接近主人所說的 JIT |
| Code-Only Game Development | 純代碼遊戲開發 | 社群使用的描述性名稱 |
| Code-Native Asset Generation | 代碼原生資產生成 | 強調程式碼是資產來源 |
| Assets as Code | 資產即代碼 | 強調可版本化、參數化及重建 |
| Procedural Modeling | 程序化建模 | 3D 幾何生成 |
| Procedural Texturing | 程序化貼圖 | 材質與紋理生成 |
| Procedural Animation | 程序化動畫 | 骨架、IK、步態及動作生成 |
| Procedural Audio | 程序化音訊 | 不依賴預錄音效 |
| Shader-Based Rendering | Shader 驅動渲染 | GPU 數學演算與視覺效果 |
| Demoscene / Sizecoding | 電腦藝術展示／極小容量編碼 | 技術思想的歷史來源之一 |
| Agentic Game Development | Agent 驅動遊戲開發 | AI 自主製作方法 |

其中，PCG 是最成熟的學術與工程術語，但其範圍比主人要求的技術更廣。

例如，一款使用大量預製模型、只在執行時隨機生成地圖的遊戲，也屬於 PCG 遊戲，但它並不是《Saltline》式的全代碼遊戲。

所以，單純將《口牙爭霸》的技術路線命名為 PCG，並不夠精確。

### 3.2 JIT 這個名稱需要進行技術上的區分

傳統電腦科學中的 JIT，主要指 Just-in-Time Compilation，即時編譯。

《Saltline》在啟動時透過程式建立模型與材質，屬於 Runtime Procedural Generation；其 JavaScript 引擎與 GPU Shader 也涉及編譯，但兩者不是同一概念。

因此，主人使用「全代碼 JIT 遊戲技術」作為內部概念是合理的，但對外研究及工程規格應採用更精確的組合名稱。

### 3.3 建議《口牙爭霸》正式採用的技術名稱

建議專案技術名稱

# Code-Native Procedural Game Production

## CNPGP

**代碼原生程序化遊戲製作技術**

---

完整技術描述

AI-Agent-Driven, Code-Native, Runtime-First Procedural Game Production

AI Agent 驅動、代碼原生、執行期優先的程序化遊戲製作。

CNPGP 是本報告建議的專案命名，**不是已存在的國際標準或業界公認縮寫**。

對外搜尋現成輪子時，仍應使用上述成熟技術關鍵詞。

### 3.4 有沒有相關標準化？

截至本次研究，未發現專門規範 Saltline 式全代碼遊戲生產的統一 ISO、W3C 或 Khronos 標準。

但是，它的各個組成部分已具有成熟規格。

| 技術規格 | 標準化對象 |
|--------|--------|
| WebGL 2.0 | 瀏覽器 GPU 渲染 |
| WebGPU | 新一代瀏覽器 GPU 介面 |
| GLSL ES | WebGL Shader |
| WGSL | WebGPU Shader |
| Web Audio API | 瀏覽器音訊處理與合成 |
| glTF 2.0 | 3D 資產交換與封裝 |
| JSON Schema | 程序化生成參數契約 |
| Agent Skills | Agent 可重用技能封裝 |
| MCP | Agent 與外部工具連接 |

因此，本案不需要自創底層技術標準。只需要制定《口牙爭霸》自己的生成器契約、資產品質契約和 Agent 工作方法。

---

## 四、重要發現：Saltline 式技術並非突然出現，而是數十年技術累積與 AI 的匯合

1. **1980～1990 年代：程序化圖形與 Demoscene**
   
   以數學函數、少量程式碼和合成音樂，在極小容量下生成複雜視聽內容。
2. **2000 年代：程序化 3D 遊戲**
   
   透過執行期生成貼圖、模型、音樂等資產，大幅降低遊戲封裝容量。
3. **2010 年代：PCG、Shader、GPU 程序化內容**
   
   形成成熟的程序化地形、建築、材質、植被、動畫及音訊工具。
4. **2020～2025 年代：Code-Native 與瀏覽器 3D**
   
   Three.js、WebGL、WebGPU 等降低直接用程式碼建立完整 3D 場景的門檻。
5. **2026 年：AI Agent 與程序化遊戲生產匯合**
   
   Coding Agent 開始直接生成幾何、Shader、音訊演算法、遊戲規則及測試流程。

真正的新技術突破，不是人類首次發現如何用程式生成模型，而是：

**過去需要具備圖學、數學、Shader、DSP 等專業能力的工程師，現在可以由 Coding Agent 承擔相當大比例的實作工作。**

這是 Saltline 對 AI-Native Game Production 最重要的啟示。

---

## 五、2026 年最新現成輪子：已經出現專門針對 Code-Only Game 的 AI 工具

這是本次研究最具實際價值的發現。

外部社群已經不只是在展示 AI 生成的遊戲，而是開始建立專門讓 Coding Agent 使用的純代碼世界引擎、程序化模型工具、生成器及實機驗證工具。

### 5.1 第一優先：Mirage Engine

[![Low-Poly Neon Village](https://images.openai.com/static-rsc-4/Ds5EJY33y1GnsOTMjAxgw-bWm8r2ZdyuXagh_UHubQ3_2Z-uaZjoOBpq-n3Pj_gZxlbnCrojC7CGv7M_ixdTAb3D9Jh7nRUx9kz5-jvmsqwebkXP2zqm5Bkc3ebGqBkDRNgyT6SQEQIjPKt8-QBCikQsoD21cE_zAsRXflQF-Low36zUqFBeoWGrjpIYp9rr?purpose=fullsize)](https://codepen.io/VoXelo/pen/GgNawEE)

**[Mirage Engine](https://github.com/paraldaMeta/mirage-engine)**

MIT｜Three.js｜Code-Only World Engine

專門面向 AI Agent 的全代碼世界生成工具，包含程序化場景、材質、光影、音效、模組化建造及瀏覽器遊玩驗證。

Mirage 的核心設計與主人要求的技術方向高度一致：

- 不需要 Blender 或傳統模型編輯器作為必要生產工具。
- 建築、地形、水體、植被與場景可透過程式建立。
- 多個 Agent 可以各自負責獨立場景模組。
- 共用場景配置作為位置與尺度的權威來源。
- 使用真實 Chrome 執行自動化場景測試。
- 支援離線、單一 HTML 封裝。
- 提供可重用的材質及場景生成方法。

其範例包括花園、雪地小屋、河流、碼頭、燈塔及霓虹都市戰鬥場景。\[[GitHub - paraldaMeta/mirage-engine: A code-only world engine for AI agents: build whole towns and landscapes in three.js as code (pre-alpha)](https://github.com/paraldaMeta/mirage-engine?utm_source=chatgpt.com); [GitHub - paraldaMeta/mirage-engine: A code-only world engine for AI agents: build whole towns and landscapes in three.js as code (pre-alpha)](https://github.com/paraldaMeta/mirage-engine?utm_source=chatgpt.com)\]

**工程裁決：高度相關，優先吸收其程序化世界模組、材質庫與 Playtest 方法。**

不建議直接使用它取代《口牙爭霸》的遊戲核心，原因是 Mirage 的公開成熟度資訊仍有限，README 亦存在 pre-alpha 與 1.0.0 並存的描述。

### 5.2 第二優先：GeoMeshy

[![Publications | Xiangyu Yue](https://images.openai.com/static-rsc-4/vW87vUynhPNYMH1A3vm3aqz2YlRtC1-wtTbo-SE4k2ZObal3i0XTb_jbJeXKsKYDYG1_Bh8k_Zfp-QyF2eUS_H4XerdzsQV8_2vWMTF80jzOWiR3wrzBz0_EOoGckLiW-xtfq6hvyNOsbiDtPg49bOVoGa7doL6bxOSsM_7FE0mgGgk-GOf3eGM4kK3QlS_v?purpose=fullsize)](https://xyue.io/publications.html)

**[GeoMeshy](https://github.com/LucasLuchetta/GeoMeshy)**

MIT｜Rust Geometry Engine｜Models as Code

專門讓 AI Agent 使用程式描述 3D 模型、進行幾何驗證、渲染預覽與反覆修改的工具。

GeoMeshy 目前公開的功能包括：

| 功能 | 對《口牙爭霸》的價值 |
|--------|--------|
| `.geo` 宣告式模型 | 建築、裝備、載具 |
| Rhai 程序化腳本 | 角色與變體生成 |
| SDF 幾何 | 圓潤動物造型 |
| 固定 Seed | 可重現資產 |
| 固定視角渲染 | RA2 視角與美術 QA |
| 幾何及拓撲檢查 | 自動資產品質門禁 |
| MCP 工具 | Coding Agent 直接使用 |
| GLB／OBJ／STL 匯出 | 跨工具整合 |

其公開範例已涵蓋狐狸、貓頭鷹、烏龜、青蛙、機械螃蟹、裝甲角色、建築與地形。\[[GitHub - LucasLuchetta/GeoMeshy: Game-ready 3D models written as code by AI agents. No image or 3D generators, no Blender, no GPU.](https://github.com/LucasLuchetta/GeoMeshy?utm_source=chatgpt.com)\]

這對《口牙爭霸》尤其有價值，因為這些幾何類型直接對應毛羽聯邦與甲潮共和國的角色設計。

**工程裁決：納入 AAF 的代碼原生建模候選工具，但不將它的 GLB 匯出流程誤認為純瀏覽器 JIT。**

GeoMeshy 的主要價值是 Models as Code，而非直接取代 Three.js 的執行期生成器。

### 5.3 第三優先：AssetMaking

[![Andrea Tagliasacchi 🇨🇦 (@taiyasaki) on X](https://images.openai.com/static-rsc-4/hwoceMpMGRODb0avkz2f2NuzCI5tDtTsb85cqKrZiUwNWjwgmh4k40lQ7V5vBX6lrFFpGxzCa6MTufrD5z8tq4TjpBmxGkdOZZfc9UDoxTa_y2MmAJ61KFPSctioW7xTkb6XhENpFGn4wNW-I8HTSvhkoesWWBb-sFgHxt6Vz4_T7sf9gU7uemTeCcGX-nr7?purpose=fullsize)](https://twitter.com/taiyasaki/status/1501288630697877504)

**[AssetMaking](https://github.com/Be1l-ai/asset-maker)**

Pure Python｜Deterministic Seeded Asset Generation

以 Python 演算法生成 2D Sprite、無縫地形、3D Mesh、VFX Flipbook 與音效。

使用的底層函式庫包括 NumPy、SciPy、Pillow、aggdraw、trimesh、manifold3d。

其核心價值在於：不需要 Blender、外部渲染服務或雲端生成 API，即可透過可重現的 Python 程式生成資產。\[[GitHub - Be1l-ai/asset-maker: Procedural game asset generation in pure Python (numpy, scipy, Pillow, aggdraw, trimesh, manifold3d). Every 2D sprite, seamless tile, watertight 3D mesh, VFX flipbook, and SFX audio file in this repository is built from a deterministic, seeded Python script—no Blender, DAW, external renderer, or hosted API.](https://github.com/Be1l-ai/asset-maker?utm_source=chatgpt.com)\]

**工程裁決：適合研究生成器配方、資產驗證與知識庫方法。** 儲存庫的首次發布日期及完整授權未在本次結果中得到確認，因此不將它算作已確認的 11 月後新發布工具，也不直接批准程式碼重用。

### 5.4 第四優先：Threedog.js

**[Threedog.js Game Engine](https://github.com/penstic123-code/Threedog.js-Game-Engine)**

這是一個專門面向 AI Coding Agent 的 Three.js 遊戲引擎層，提供時間、輸入、物理、存檔、世界管理、CLI、MCP 與 Playwright 驗證工具。

其設計原意，是避免 Agent 每次開發新遊戲時都重新實作基礎功能。\[[GitHub - penstic123-code/Threedog.js-Game-Engine: A 3D game engine for the web, built on three.js and made to be used by AI coding agents.](https://github.com/penstic123-code/Threedog.js-Game-Engine?utm_source=chatgpt.com)\]

它和 Mirage 的差異是：

- Mirage 更接近純代碼世界及資產生成。
- Threedog.js 更接近 AI-Friendly Game Runtime。

**工程裁決：優先研究其工具介面、診斷與實機測試方式，不直接導入完整 Runtime。**

其 WebGPU 優先架構與《口牙爭霸》先前確立的 WebGL2 基準存在差異，因此不宜在沒有正式規格變更的情況下取代現行技術底座。

### 5.5 第五優先：PICG

**[PICG / PCG-AI](https://github.com/DJ-Huang/PCG-AI)**

採用可編輯 `.pcg` 圖形作為資產生成來源，提供 Agent MCP、程序化幾何、地形、材質、子圖及資產匯出能力。

這代表外界也開始朝向「資產不是固定檔案，而是一份可以重複執行的生成描述」發展。

不過，其目前主要支援 Web 編輯與 Unity 整合，獨立 Three.js Runtime 仍屬規劃項目。\[[GitHub - DJ-Huang/PCG-AI: Graph-based procedural content generation across Web and game engines — powered by a C\+\+17 runtime, React editor, MCP/agent workflows, and Unity integration.](https://github.com/DJ-Huang/PCG-AI?utm_source=chatgpt.com)\]

**工程裁決：參考其程序化資產契約，不列入首版必要依賴。**

### 5.6 最新工具整體排序

| 工具 | Code-Native | Runtime-First | Agent-Friendly | 本案決策 |
|--------|--------|--------|--------|--------|
| Mirage | 高 | 高 | 高 | 優先研究重用 |
| GeoMeshy | 高 | 低 | 高 | AAF 候選 |
| AssetMaking | 高 | 低 | 中高 | 生成器參考 |
| Threedog.js | 高 | 高 | 高 | 遊戲工具參考 |
| PICG | 高 | 部分 | 高 | 契約參考 |
| GameFactory-3A | 混合 | 低 | 高 | 選擇性重用 |
| Three.js | 高 | 高 | 高 | 核心底座 |

其中「高、低」為架構適配度的定性判斷，不是效能或品質的實測評分。

---

## 六、不需要重複自造的成熟底層工具

除了 2026 年新興工具之外，CNPGP 的大部分底層技術早已有成熟輪子。

下列工具屬於既有技術基礎，不冒充為 2026 年 11 月以後才發布的新技術。

| 技術需求 | 建議重用工具 | 用途 |
|--------|--------|--------|
| 3D 渲染 | [github.com](https://github.com/mrdoob/three.js?utm_source=chatgpt.com) | 遊戲場景、相機、燈光 |
| 程序化幾何 | Three.js BufferGeometry | 直接生成模型 |
| 曲線與造型 | ExtrudeGeometry、LatheGeometry | 建築、裝甲、動物部件 |
| CSG 布林運算 | [github.com](https://github.com/gkjohnson/three-bvh-csg?utm_source=chatgpt.com) | 切割、組合幾何 |
| 幾何布林核心 | [github.com](https://github.com/elalish/manifold?utm_source=chatgpt.com) | 穩健實體幾何 |
| 噪聲演算法 | [github.com](https://github.com/Auburn/FastNoiseLite?utm_source=chatgpt.com) | 地形、材質、自然變化 |
| 空間加速 | [github.com](https://github.com/gkjohnson/three-mesh-bvh?utm_source=chatgpt.com) | 碰撞、射線及空間查詢 |
| Shader 生成 | GLSL／Three.js ShaderMaterial | 材質、VFX |
| 2D 紋理生成 | Canvas API | UI、貼圖、標記 |
| 骨架與動畫 | Three.js Skeleton／AnimationMixer | 角色動畫 |
| 程序化音效 | Web Audio API／[github.com](https://github.com/KilledByAPixel/ZzFX?utm_source=chatgpt.com) | 武器、爆炸、機械聲 |
| 音樂合成 | [github.com](https://github.com/Tonejs/Tone.js?utm_source=chatgpt.com) | 音樂及音訊排程 |
| 背景生成 | Web Workers | 降低主執行緒阻塞 |
| 大量單位渲染 | Three.js InstancedMesh | RTS 大量重複物件 |
| 實機遊玩測試 | [github.com](https://github.com/microsoft/playwright?utm_source=chatgpt.com) | Agent 操作與驗證 |

**這些才是《口牙爭霸》最應該最大化重用的底層輪子。**

AAF 不應自行重寫 Noise Engine、CSG Engine、Audio Engine、Shader Compiler 或 3D Renderer。

AAF 的價值應是將這些現成工具組合成可供 Agent 重用的《口牙爭霸》專屬生成器。

---

## 七、除了《Saltline》，還有哪些類似 AI 遊戲值得參考？

本次交叉比對發現，部分媒體將「沒有外部素材」和「所有資產執行期生成」混為一談。

為避免錯誤選型，應先建立分類。

| 分類 | 技術定義 |
|--------|--------|
| A 級：Runtime Code-Only | 遊戲媒體主要在執行期由程式生成 |
| B 級：Code-Native Hybrid | 由程式生成資產，但部分於建置期烘焙或封裝 |
| C 級：AI Asset Pipeline | AI 使用圖片、模型、音樂生成工具製作素材 |
| D 級：AI Coding | AI 負責遊戲程式，素材仍採傳統來源 |

主人要求的主要路線是 **A 級**，B 級是保持代碼原生前提下的工程優化方案。

### 7.1 《HOLLOW WAKE 2.0》
[![Image](https://images.openai.com/static-rsc-4/98uoYR1Za2OjQ0qxs1n6fER4ObnH8L3ZzSoqfL_kyeOLbaiRmrtC0bu9NpyzBBnLUv7HIT_1Mn_xucFYXFSG19xFHFyYMPyVEXL-iM7t2isVDKD42jMXmqJ163WLdmn5_mQpQl_WrB-P9iX0M1kSdPCJLUSOp1WnQNhOA67zhCN5x1yYMj75qHAdl_Ko8LoS?purpose=fullsize)](https://store.steampowered.com/news/posts/?appids=347800&enddate=1564410557&feed=steam_community_announcements)

2026 年 12 月｜Code-Native Hybrid｜第三人稱科幻生存恐怖

封裝大小

# 28.26 MB

作者報告製作時間

# 45 分鐘

主角骨架

# 60 關節

怪物種類

# 25

與 Saltline 最大的差異是，《HOLLOW WAKE 2.0》使用 AI 撰寫 Python 腳本，生成兩個 Blender 專案，包含複雜角色模型及骨架，之後整合到 Three.js 遊戲。

音效則在瀏覽器中合成。\[[Hollow Wake Sci-Fi Horror Game Generated in Browser via AI](https://menews.org/news/new-sci-fi-horror-game-hollow-wake-generated-entirely-in-browser/?utm_source=chatgpt.com); [HOLLOW WAKE: how this browser game was built](https://browsergaming.com/games/hollow-wake/?utm_source=chatgpt.com)\]

因此，它不屬於已確認的純 Runtime Code-Only 遊戲，而是 **Code-Native Hybrid 的重要案例**。

對《口牙爭霸》的參考價值非常高，尤其是：

- 程式化複雜角色建模。
- 骨架及動畫生成。
- 生物與怪物造型。
- 程式化科幻材質。
- 遊戲畫面完成度。

[hollow-wake.tokengremlin.chatgpt.site](https://hollow-wake.tokengremlin.chatgpt.site/?utm_source=chatgpt.com)

### 7.2 《MAAD MAXXING》

[![Bluesky](https://images.openai.com/static-rsc-4/_n1refBSbuPbUB8D6s2e01YWFjGAhxjRdqeqx_oXMSg1-79SCOJkYP987EUtHl2Eqyw7Ly59SvEzvW6yfN3BtP0ecpYLySipX7JQsQ4WKxklNIosiN5Zf-HmrHy1gLbi-BXlUCew3JiME-Tq9uHTopf-dU_RqBKmtM6cQJO8_m-BKFAgDk8SxpVyGSuAmb33?purpose=fullsize)](https://bsky.app/profile/did%3Aplc%3A2mkgbhbhqvappkkorf2bzyrp/post/3mhvx2lohzs2j)

**MAAD MAXXING**

2026/11/11｜Three.js＋WebGPU

程式化沙漠、車輛、追逐、戰鬥與電影式鏡頭演出，沒有預製 3D 模型或貼圖；音訊使用 ElevenLabs。

[maad-maxxing.vercel.app](https://maad-maxxing.vercel.app/?utm_source=chatgpt.com)

這是非常適合《口牙爭霸》研究載具、戰場特效、地形及戰鬥鏡頭的案例，但由於使用外部音訊生成工具，不能列為全媒體純代碼案例。\[[MAAD MAXXING by Andrew Blumson](https://ai8games.com/games/maad-maxxing/?utm_source=chatgpt.com)\]

### 7.3 《Neon District》

[![Cyber City Orion: A Blade Runner-Inspired 3D City in Your Browser | WebGL / WebGPU Community — Showcase, Tutorials, Examples & More](https://images.openai.com/static-rsc-4/4fOhniNA_A8hMZgZD-Nwb8j4aQUjy6Eocg3F5bvL1pHu_2DtZXoQpAYoqArTyiJe24OJSVnhe5I1l3Y7BRMEyFHYgoZOTHGTMukfijMvsnGiANvf3OWFqoSPztGJLijt5IHuCghcOrNraiOaoDjkL_ytHMKoiGogIlkJVR72_zcXCkGr2VmA07VYyv4LCAUq?purpose=fullsize)](https://www.webgpu.com/showcase/cyber-city-orion-blade-runner-3d-city-browser/)

**Neon District**

Mirage Engine 範例｜Code-Only World

霓虹都市、反射、GPU 粒子、敵人 AI、近戰及可破壞物件，儲存庫描述為約 2 MB 的離線遊戲。

[查看範例與原始專案](https://github.com/paraldaMeta/mirage-engine)

它的重要性不只在於畫面，而在於背後具有可重用的純代碼世界生成框架。

這比單一遊戲 Demo 更符合主人希望建立 Skills／Stack／Profile 的需求。\[[GitHub - paraldaMeta/mirage-engine: A code-only world engine for AI agents: build whole towns and landscapes in three.js as code (pre-alpha)](https://github.com/paraldaMeta/mirage-engine?utm_source=chatgpt.com)\]

### 7.4 《Grumbulus》

2026 年 11 月的 AI Agent 遊戲案例彙整文章，將 Grumbulus 和 Saltline 並列為不依賴傳統資產檔案的製作方式。\[[Claude and Codex Built 11 Games This Year](https://nativefirst.ai/blog/agent-built-games-2026/?utm_source=chatgpt.com)\]

這是值得繼續追蹤的候選案例。不過，本次取得的來源不足以獨立確認它的全部生成機制、完整原始碼及授權。

因此，列入案例清單，但不作為核心工程採用證據。

### 7.5 《Lumenvale》

2026 年 11 月的瀏覽器 AI 遊戲彙整，將 Lumenvale 列為程式化幾何及材質生成案例。\[[Claude Fable 5.2 3D Games: 18 You Can Play in Your Browser](https://vibegamer.io/blog/claude-fable-5-2-3d-games?utm_source=chatgpt.com)\]

它對程序化自然場景及非工業美術具有參考價值，但目前缺少足以證明完整技術路線的第一手資料，證據等級低於 Saltline。

### 7.6 《雾锁山门》（Mist-Locked Gate）

[![Buy The Matchless Kungfu Steam PC Key - HRKGame.com](https://images.openai.com/static-rsc-4/ihPomeDqQNGJDLKxxEShcWDVbDGgtXxhYlI5j1lggA2dgdavzck263qeI45stPA65JLp1KDzglKfZgLKvsjRPfikVYB90A1UiMZhWuPeSV2aTG4c92paw0uTZMvZQGJYHOEuZUMF9hhnr3FXpkaLKl_0AiIe06vS4WEknePeNJ02BFK6Jy8MShyqSBtmk1Ur?purpose=fullsize)](https://www.hrkgame.com/en/product/the-matchless-kungfu)

**雾锁山门**

2026/11/12｜Three.js｜俯視角動作遊戲

具有高品質俯視角戰鬥、程序化動畫、Shader 特效，以及開源的 Agent Game Skill。

[github.com](https://github.com/op7418/guizang-game-skill?utm_source=chatgpt.com)

這個案例存在一項值得注意的來源衝突。

部分遊戲彙整網站將它描述為全代碼資產生成，但更詳細的作者工作流資料顯示，它實際使用即夢生成概念圖片、Tripo 生成 3D 模型，再以程式計算部分動畫與特效。\[[Mist-Locked Gate](https://www.aigamer.gg/games/mist-locked-gate?utm_source=chatgpt.com); [Guizang Game Skill: 3D Browser Action Games](https://quickmatch.si/skills/guizang-game-skill/?utm_source=chatgpt.com)\]

因此，不能將它列為 Saltline 式全代碼遊戲。

不過，它的俯視角戰鬥設計、動作手感檢查清單、逐幀測試、診斷面板及 Agent Skills 方法，仍具有極高參考價值。

### 7.7 補充歷史比較案例

以下案例早於指定的 11 月 1 日，因此只作為技術沿革及反證比較。

[![Spaceship Exploration Interstellar Portfolio - Showcase - three.js forum](https://images.openai.com/static-rsc-4/n_kDjQOyeK5bbhrfvEs7Ic7MI0PeKebfg60uQg4YjALVwmz7B4PMFJ9cjg7wsIDspmwhGjQdM5bOUBe92J9Y8AODF8kHRnJSKZ9gYjtr9pZ5OKoH2qSGJgh_d4ViesIaQVhKXfchsPjyR0nrx6pEyjYcnR8hsC9eBCvK6Bp-8boeNuPhjALU3QiWCgbeYs4z?purpose=fullsize)](https://discourse.threejs.org/t/spaceship-exploration-interstellar-portfolio/92550)

**Void Explorer**

2026/09/04｜Codex＋TypeScript＋Three.js

超過一萬個程序化星球、Web Workers 地形生成、TSL 材質及 Playwright 遊戲測試。

[developers.openai.com](https://developers.openai.com/blog/how-to-build-games-with-astra?utm_source=chatgpt.com)

[![The list of games developed by Jasio Games - updated in 2026](https://images.openai.com/static-rsc-4/gd9Up5h4jDVSReAL1ThJUEoCEWYv5gUZT76Czc-88QB4-nMv-XOmgxo8cef2KyjIKlqGI7y08SHuR96CT-nRG_tJC-ORaf98yrFli-COD_30uOfdSM8exouiVN2sMqGWbE1jO-_cwg0Vsu7JxGNNJgSt373C5Nvsf8TS_2_3rpIh5jghsxI6Bp_KJ4unXc5K?purpose=fullsize)](https://gg.deals/games/developed-by-jasio-games/)

**The Librarian 2**

2026/08/12｜Claude Code＋Codex

約 10,400 行程式、33 個模組、無獨立資產檔案的程序化 3D Roguelite。

[youtube.com](https://www.youtube.com/watch?v=qK4nV_LnXxQ&utm_source=chatgpt.com)

Void Explorer 的技術路線與《口牙爭霸》尤其接近：TypeScript、Vite、Three.js、程序化幾何、Web Workers、Vitest、Playwright，以及將模擬與渲染分離。\[[Building games with Astra](https://developers.openai.com/blog/how-to-build-games-with-astra?utm_source=chatgpt.com); [Anyone Can Make Amazing Games Now (Easy)](https://www.youtube.com/watch?v=qK4nV_LnXxQ&utm_source=chatgpt.com)\]

### 7.8 遊戲案例總體比較

| 遊戲 | 主要技術分類 | 最值得本案參考的內容 |
|--------|--------|--------|
| Saltline | A：Runtime Code-Only | 全代碼材質、幾何、音訊 |
| HOLLOW WAKE 2.0 | B：Code-Native Hybrid | 複雜生物、骨架、角色 |
| Neon District | A 類候選 | 可重用世界生成器 |
| MAAD MAXXING | A/C 混合 | 載具、沙漠、演出 |
| Grumbulus | A 類候選 | 無傳統資產管線 |
| Lumenvale | A 類候選 | 程序化自然場景 |
| 雾锁山门 | C：AI Asset Pipeline | 俯視角、戰鬥、Skills |
| Void Explorer | 程序化主導 | 大規模世界、效能架構 |
| The Librarian 2 | Code-Native | 長期維護及多模組開發 |

**最值得組合研究的不是某一款遊戲，而是 Saltline＋HOLLOW WAKE＋Mirage＋Void Explorer 的技術集合。**

---

## 八、這是否是 AI Agent 自動化遊戲製作的次世代關鍵技術趨勢？

### 裁決：是，尤其對 Code-First、獨立遊戲、瀏覽器遊戲及程序化內容密集型遊戲具有很高的戰略價值。

其原因不是 Saltline 的檔案只有 1.4 MB，也不是 AI 能在數小時內做出一款遊戲。

而是這種技術在根本上改變了 **Coding Agent 能夠控制的遊戲生產範圍**。

### 8.1 傳統遊戲製作與代碼原生製作的根本差異

**傳統 Asset-First**

**Code-Native**

傳統流程的問題不在於無法自動化，而是包含大量不同格式、不同軟體、不同編輯狀態及不同專業工作流。

Code-Native 則將大部分生產過程轉換為 Coding Agent 最擅長操作的形式：**可讀取、可修改、可執行、可測試的程式與結構化資料。**

### 8.2 為什麼它特別適合 AI Agent？

| Agent 能力 | Code-Native 帶來的優勢 |
|--------|--------|
| 讀取程式碼 | 可直接理解資產生成邏輯 |
| 修改程式碼 | 可精確修改角色部件 |
| 搜尋與替換 | 可批次修改整個文明的風格 |
| 版本控制 | 可追蹤每次生成規則的變更 |
| 自動測試 | 可檢查生成器輸出 |
| 缺陷修復 | 可定位幾何、材質或動畫問題 |
| 多 Agent 分工 | 可按生成器模組隔離 |
| 重用既有成果 | 可複用生成器而非複製模型 |
| 可重現性 | 固定版本及 Seed 後可重新生成 |
| 離線執行 | 遊戲不必依賴外部生成服務 |

這些特性與 AES 的 Goal、Plan、Worktree、Evidence、Rollback 具有天然的工程相容性。

### 8.3 最重要的經濟價值：生成器可以持續累積

傳統方式製作 100 個角色，通常會得到 100 個角色資產。

Code-Native 方式製作 100 個角色，除了得到角色，還能累積：

- 可重用的身體生成器。
- 頭部、耳朵、尾巴及裝備生成器。
- 骨架與步態生成器。
- 毛髮、鱗片、甲殼材質生成器。
- 文明配色及裝備規則。
- 角色變體生成規則。

當這些生成器成熟後，新增角色就不再完全等於從零開始建模。

這是《口牙爭霸》專屬 AAF 最有價值的長期資產。

### 8.4 反證：為什麼不能直接宣稱它將取代所有傳統遊戲製作？

目前仍有明確的技術代價。

| 問題 | 工程現實 |
|--------|--------|
| 複雜有機角色 | 高品質造型、拓撲、變形需要更複雜生成規則 |
| 程序化材質 | 計算成本不一定低於讀取貼圖 |
| 啟動生成 | 大量生成會增加啟動時間 |
| GPU Shader | 過度複雜會降低效能 |
| 跨裝置一致性 | GPU 與浮點差異會影響渲染結果 |
| 美術風格 | 生成器不足會產生重複、機械化外觀 |
| 動畫 | 程序化步態不自動等於自然動作 |
| 大型遊戲 | 模組整合、內容設計、平衡仍然困難 |

2026 年的 OpenGame、VibeGame、Code2Games 等研究也指出，AI 遊戲製作的主要挑戰之一仍是跨模組整合、場景一致性、互動驗證及完整遊戲品質。這些研究早於本次指定期間，但可作為技術反證基礎。\[[VibeGame: Prompt-to-Game Development with AI-Native Engine and Self-Evolving Adversarial Agent Team](https://arxiv.org/abs/2610.33106?utm_source=chatgpt.com); [OpenGame: Open Agentic Coding for Games](https://arxiv.org/abs/2604.18394?utm_source=chatgpt.com); [Code2Games: Enabling Coding Agents for Gaming World Generation](https://arxiv.org/abs/2610.05033?utm_source=chatgpt.com)\]

**因此，高信心度的裁決是：Code-Native 將成為 AI Agent 遊戲製作的重要技術分支，而不是已證明會淘汰所有傳統資產管線的唯一技術。**

對《口牙爭霸》而言，其適配度遠高於一般需要電影級寫實人物、專業動作捕捉及大量手工雕刻的遊戲。

---

## 九、《口牙爭霸》是否特別適合這條路線？

結合前回合已確立的專案方向，我認為《口牙爭霸》是相當適合採用 CNPGP 的遊戲類型。

主要原因是其視覺設計為 RTS 戰場中的風格化動物軍團、建築、載具及地形，而不是以超近距離呈現寫實人類皮膚、面部表情和電影級演出為主。

### 9.1 三大文明的程序化生成適配度

[![Bunny No'1 70mm – LimboDivision209](https://images.openai.com/static-rsc-4/aF_-stK6Wx789w2_bAf6ydc19UtKzP616vWJ5DWv0nQ2b4FPnWiHO-zhWLRftKD50nK5vOXZMQn4S0p0S3R2KNU3WibR_XtJdUaZGj-p7ql8lqUpFWiPa3QaCr1AvYcKYkaIAIgzN2d7EunsXEJmCDXvAJYILtbpEpKrplRpa0ZlvOKVHQd-k-kWBoIdA-4V?purpose=fullsize)](https://limbodivision209.com/products/bunny-no1-70mm-pre-order)

**毛羽聯邦**

適配度：高

圓潤動物體型、軍服、頭盔、背包、槍械、工業載具、金屬建築，適合模組化幾何與裝備生成。

---

[![The Saurian Empire - Black Blade A (Modular) from BlueWyvern (bwn-mmf320174) | Miniset.net - Miniatures Collectors Guide](https://images.openai.com/static-rsc-4/BWkSWqXtmz1Qrh6mszI3nnAseRIZOqoq3h_HYSX1mku1GSzkyW_0zsLEM0yMEGcb8EgcQlQiaSAbZ_SQdG8hYsOPyd58yiq_Pccjim70FIEQJMZyLXglOhQT5781-t1wria2y6KdFn-sUNvl2XO-qhnVINm4qmToKKcMF0hccZytnoAQzORv2OGkDhd5bV3r?purpose=fullsize)](https://miniset.net/sets/bwn-mmf320174)

**龍王帝國**

適配度：高

恐龍體型、角、鱗片、尾巴、晶體裝甲與能量特效，適合曲線、SDF、晶體幾何及 Shader 生成。

---

[![CALAMITY'S ASHES 3 KICKSTARTER LATE PLEDGE: ALL IN — Crimson Steel Mechworks](https://images.openai.com/static-rsc-4/oCQsWIbdtNXZ8CTeR5k_xjcG4MJWHfUzBcYQtPOHZFLygqg3NzAgt73Welye_1VFb_dVpvbj2ygknw2DxWwVvxaXB8jUzpVjCq_poBRXq6C7Duy7TVal6wMkU7kW-OBkdZFQgKIoTrRdQg1dBzbNGfZYxhzWtocQpo-mP6OERaDw7tjzOwh5EidRx5AisqjX?purpose=fullsize)](https://crimsonsteelmechworks.co.uk/calamitys-ashes3/p/calamitys-ashes-kickstarter-late-pledge-all-in-cfccj)

**甲潮共和國**

適配度：高

甲殼、節肢、觸鬚、有機建築及生物材質，適合參數化外骨骼、對稱幾何、噪聲材質及程序化動畫。

以上圖片為風格參考，並非《口牙爭霸》已生成或驗收的正式資產。

### 9.2 各類遊戲資產的技術適配評估

定性工程評估，非實測成功率

### 9.3 紅色警戒 2 的 2.5D 美術錨點，仍然成立嗎？

**成立，而且更加適合程序化製作。**

固定或受控的斜俯視相機，能讓 AAF 針對實際遊戲觀看距離進行優化：

- 強調角色與建築的輪廓。
- 強調文明配色及單位辨識。
- 透過程序化材質呈現細節。
- 使用陰影、AO、光影及邊緣高光建立微縮模型質感。
- 避免將大量運算浪費在玩家無法辨識的細小幾何。

這意味著《口牙爭霸》不需要以 Saltline 的第一人稱近距離模型精度作為全部單位的製作標準，而應以 RTS 實際相機下的視覺效果作為品質依據。

---

## 十、重新設計 AAF：從 AI Asset Factory 升級為 Code-Native Asset Factory

上一回合的 AAF 是以程序化生成、素材改造、離線 GLB 及資產匯出為主要工作流程。

本次建議進一步調整為：

**AAF-CN（AI Asset Factory - Code-Native Edition）**

它不是另一個遊戲引擎，而是《口牙爭霸》專屬的程序化資產生成器集合。

### 10.1 核心架構

## AAF-CN

Assets as Code · Runtime First · Seeded Generation

**Style Compiler**

統一相機、比例、文明配色、材質及視覺規格

**Runtime Generator**

遊戲啟動／按需生成

**Generated Cache**

避免重複生成與運算

**Three.js Game Runtime**

單一遊戲渲染及互動環境

### 10.2 資產生成器才是正式來源

傳統方式：

```text
fox_soldier_01.glb
fox_soldier_02.glb
fox_soldier_03.glb
```

Code-Native 方式：

```text
FoxCharacterGenerator.ts
FoxBodyParameters.ts
FoxEquipmentGenerator.ts
FoxMaterialGenerator.ts
FoxAnimationGenerator.ts
```

角色資料則只需要描述生成條件：

```json
{
  "generator": "fox-infantry",
  "generatorVersion": "1.0.0",
  "seed": 20261220,
  "faction": "fur-feather-federation",
  "bodyType": "compact",
  "equipment": "rifle-infantry",
  "armor": "light",
  "palette": "federation-standard",
  "style": "kouya-diorama"
}
```

這是 AAF-CN 候選契約示意，並非目前已實作的正式格式。

其價值在於：Agent 不需要重新生成整個角色檔案，只需修改指定的生成器或參數。

### 10.3 參數化生成器示意

以下以毛羽聯邦的裝甲載具為例，展示同一生成器如何透過不同參數產生多種變體。

## AAF-CN 參數化資產概念展示

- 戰車
- 運兵車
- 火砲車
目前的選取項目無法使用。

車身尺寸

×

> **滑桿**
>
> 目前的值無法使用。
>
> **範圍：** 42 至 85
>
> **調整幅度：** 1

裝甲模組

> **滑桿**
>
> 目前的值無法使用。
>
> **範圍：** 1 至 4
>
> **調整幅度：** 1

文明材質配色

- 軍綠
- 沙漠
- 鋼藍
目前的選取項目無法使用。

[複製生成參數]

這是可互動的 2D 生成器原理示意，不是正式 Three.js 3D 資產，也不代表實際遊戲畫質。

正式 AAF-CN 將採取相同的參數化思想，但輸出的是實際 3D 幾何、材質、動畫及碰撞描述。

---

## 十一、JIT 不等於每一幀重新生成所有東西

這是本次技術選型中必須明確確立的工程原則。

全代碼不代表所有模型、地形、貼圖都應在每一幀重新計算。

正確的 Runtime-First 架構，應區分不同生成時機。

| 生成階段 | 主要工作 |
|--------|--------|
| Build-Time | 編譯程式、必要的生成器預處理 |
| Boot-Time | 基礎材質、共用模型、地形及音訊初始化 |
| Load-Time | 戰役、文明、地圖及角色變體生成 |
| On-Demand | 新資產首次出現時生成 |
| Frame-Time | 動畫、Shader、粒子、光影及動態效果 |
| Cache-Reuse | 重用已生成幾何、材質與資源 |

例如，100 個狐狸士兵不需要生成 100 套完全相同的身體 Mesh。

可以共用一套基礎幾何及材質，再透過實例、骨架、裝備參數與外觀變體形成不同單位。

共用生成資源，再建立不同的單位實例與外觀變體。

需要注意，具有獨立骨架動畫的角色不能直接套用一般 InstancedMesh 就完成全部最佳化；角色仍需要適合的動畫批次、LOD 與骨架更新策略。

**Runtime-First ＋ Cache-First，而非 Recompute-Everything。**

這才是適合 RTS 大量單位的 Saltline 式技術路線。

---

## 十二、重新規劃 AI Agent 全自動化遊戲製作 Skills／Plugin／Stack／Profile

本次不建議推翻上一回合的 AES＋KY-GPP 架構，而是調整其主要技術策略。

從：

> AI Agent Game Development + AI Asset Production

改為：

> AI Agent Game Development + Code-Native Procedural Production

### 12.1 新版總體架構

**Owner / GDD / 核心玩法規格**

產品意圖與正式驗收權威

## AES v0.5.0

Agentic Engineering Control Plane

Codex Native ＋ PA-ASES ＋ CKRS

## KY-GPP / CNPGP Profile

代碼原生遊戲製作方法及技能路由

**AAF-CN**

Geometry、Material、Character、Animation、World、Audio、VFX

**Game Production**

RTS Simulation、Unit AI、UI、戰役、存檔與遊戲規則

**Three.js ＋ WebGL2 ＋ Web Audio**

Runtime Generation ＋ Cache ＋ Rendering

**Agent Playtest / Visual QA**

實際遊玩、截圖、錄影、效能、重播及驗收

## 《口牙爭霸》可玩版本

原創、高質感、離線、可重建

### 12.2 Skills 重新選型

| Skill | 新版主要責任 |
|--------|--------|
| `kouya-game-director` | GDD、任務路由、AES 接合 |
| `kouya-code-native-production` | Code-Native 技術策略與生成契約 |
| `kouya-procedural-geometry` | Mesh、CSG、SDF、建築及載具 |
| `kouya-procedural-material` | GLSL、PBR、Noise、Shader |
| `kouya-procedural-character` | 動物、裝備、骨架及動畫 |
| `kouya-procedural-world` | 地形、道路、建築與場景 |
| `kouya-procedural-audio-vfx` | DSP、音效、爆炸與特效 |
| `kouya-2p5d-art-direction` | RA2 美術錨點與原創風格 |
| `kouya-autonomous-rts` | 遊戲內副官、軍團、戰鬥 |
| `kouya-game-ui-ux` | 玩家決策及戰場介面 |
| `kouya-runtime-optimization` | 快取、LOD、批次及效能 |
| `kouya-game-playtest-qa` | Agent 實機遊玩及驗收 |

這十二項是完整能力分類，不代表首版需要自行撰寫十二套大型 Skill。

優先重用 Mirage、GeoMeshy、Three.js Game Skills、Agent Skills 標準，以及成熟函式庫的既有文件和範例。只有《口牙爭霸》特有的生成規則及驗收要求才自行建立。

### 12.3 新版 Stack

| 層次 | 主要技術 |
|--------|--------|
| Agent Runtime | Codex Native |
| Engineering Control | AES |
| Research | CKRS |
| Engineering Assurance | PA-ASES |
| Game Production Profile | KY-GPP / CNPGP |
| Game Language | TypeScript |
| Build System | Vite／Node.js |
| Renderer | Three.js |
| Baseline GPU | WebGL2 |
| Geometry | BufferGeometry／CSG／SDF |
| Materials | GLSL／PBR／Procedural Noise |
| Animation | Skeleton／IK／Procedural Motion |
| Audio | Web Audio／DSP |
| World Generation | Seeded PCG |
| Asset Factory | AAF-CN |
| Optimization | Cache／Workers／LOD／Instancing |
| Game QA | Playwright／Vitest |
| Optional Code-Native Tools | GeoMeshy／Blender Python |

最重要的變更是：

**Blender Python 從必要的主要資產製作路線，調整為複雜模型、骨架及離線生成的補充工具。**

Meshy、Tripo、圖片生成模型、Suno 等外部媒體生成工具不列為主要技術棧的必要依賴。

### 12.4 Profile 的核心政策

```json
{
  "profile": "kouya-c code-native",
  "productionParadigm": "CNPGP",
  "assetSourceOfTruth": "generator-code",
  "generationPolicy": {
    "runtimeFirst": true,
    "deterministicSeed": true,
    "cacheReuse": true,
    "proceduralGeometry": true,
    "proceduralMaterials": true,
    "proceduralAnimation": true,
    "proceduralAudio": true
  },
  "externalMedia": {
    "default": "deny",
    "approvedExceptions": "owner-gated"
  },
  "runtime": {
    "renderer": "threejs",
    "baseline": "webgl2",
    "llm": false,
    "externalNetwork": false
  },
  "offlineCodeGeneratedAssets": {
    "allowed": true,
    "requireSourceRecipe": true,
    "requireOptimizationReason": true
  },
  "qualityGate": {
    "realGameplay": true,
    "visualAcceptance": true,
    "performanceEvidence": true,
    "reproducibleGeneration": true
  }
}
```

此 JSON 為概念配置，正式 Profile 需使用正確的識別名稱及映射 AES 契約，不是現有 AES Schema 的直接可執行檔案。

---

## 十三、如何定義「全代碼」的工程合格標準？

建議不要以「遊戲檔案中完全沒有 PNG 或 GLB」作為唯一標準。

因為程式生成的貼圖即使被快取為 PNG，其本質仍是代碼原生資產；相反地，將外部下載的模型轉成 Base64 放入 JavaScript，並不會因此變成全代碼生成。

建議以**資產來源與可重建性**為主要裁決依據。

| 等級 | 定義 | 本案政策 |
|--------|--------|--------|
| CN-0 | 外部固定資產，無生成來源 | 預設不採用 |
| CN-1 | 外部資產＋程式化改造 | 特殊批准 |
| CN-2 | 完全由程式在建置期生成 | 允許 |
| CN-3 | 啟動或載入時由程式生成 | **主要目標** |
| CN-4 | 執行期間按需程序化生成 | **主要目標** |
| CN-5 | 每幀即時數學／Shader／DSP 演算 | 適用動態效果 |

以上 CN-0～CN-5 是本報告提出的內部工程分類，不是業界既有認證標準。

它可以解決一個關鍵問題：避免 Agent 為了追求「沒有資產檔案」這個表面指標，犧牲遊戲品質及效能。

正式方向應為：

**所有主要遊戲美術資產均有可追溯的代碼生成來源；優先執行期生成，允許由同一生成器產生的離線快取作為效能優化。**

---

## 十四、最適合《口牙爭霸》的實作路線

建議將原先的 AAF-POC-001 升級為 **CNPGP-POC-001**，直接驗證整條 Saltline 式遊戲製作技術，而不是先製作一套龐大的資產工廠。

1. **P0 - 外部現成輪子整合**
   
   AES、Codex、Three.js、Mirage 方法、GeoMeshy、程序化幾何、Shader、音訊及 Playwright。
   
   交付成果：固定版本工具清單、授權紀錄、最小 Game Production Profile。
2. **P1 - Saltline 式程序化場景**
   
   以 TypeScript 生成工業建築、道路、地面、貨櫃、載具、植被、材質及光影。
   
   交付成果：完全可運行的原創工業 RTS 戰場。
3. **P2 - RA2 2.5D 美術錨點**
   
   將程序化場景轉換為斜俯視 RTS 畫面，建立固定相機、微縮模型質感、陰影、輪廓及單位辨識。
   
   交付成果：達到主人要求的商業 RTS 視覺參考場景。
4. **P3 - 毛羽聯邦角色生成器**
   
   程序化狐狸身體、頭部、耳朵、尾巴、軍裝、武器、骨架、步態及戰鬥動畫。
   
   交付成果：首個可重建、可變體生成的原創動物士兵。
5. **P4 - 程序化戰鬥與音效**
   
   加入槍口火光、彈道、受擊、爆炸、煙霧、武器聲、載具聲及環境音。
   
   交付成果：具有完整視聽反饋的戰鬥場景。
6. **P5 - 接入核心玩法**
   
   玩家下達決策、副官理解指令、自主動物軍團執行、戰場結果與結算。
   
   交付成果：真正可玩的《口牙爭霸》垂直切片。
7. **P6 - 生成器累積與文明擴展**
   
   將已完成的生成器、材質、動畫、測試及修復方法沉澱到 AAF-CN，逐步擴展三大文明。
   
   交付成果：能持續生產新內容的代碼原生遊戲資產工廠。

### 14.1 第一個高質感驗證場景
[![Một vài hình render 3d remake từ tựa game Red Alert 2. Ngày xưa khoái game này lắm luôn | Viết bởi nobertflitz](https://images.openai.com/static-rsc-4/VH6ZtpgyNqFzlMuRIGT6npLcXvZVqWB8JOqXdAoDhNA0FLRrC-EmEw6AL1llI2x8dVZhu5oAykR4luYAfaWCZdt07UlkLu2Ph2kPTdXJ-U8hXmOYDzhVFmeJF4BV-yfSMMrt8mF_PrDEA6tb8Uw5t-PVNCi7LJd-zBBHuEPdaecL5dJF-ELnIV9XtAttHFoo?purpose=fullsize)](https://tinhte.vn/thread/mot-vai-hinh-render-3d-remake-tu-tua-game-red-alert-2-ngay-xua-khoai-game-nay-lam-luon.3583263/)

[![Defining Real-Time Strategy with Petroglyph Games | by Bryan Finck | SUPERJUMP | Medium](https://images.openai.com/static-rsc-4/ukMwX_nQq8LA4xzRICLTRIJMCvV_RO_ofajlQGMmkn_OMoyf2doN122A052rL_e-ilqCvRftUI2QdMO7AEStldYYwSlCwdpuCz43WERYekfsRyB6aMyOeiNf5Tyvm-aeywZ630zTW-UJ5E7EVkLbsNOcsj2TPGLZ9fbz-D1fkFIM9co3Ob1wA9yjZ0-3kdDc?purpose=fullsize)](https://medium.com/super-jump/designing-real-time-strategy-with-petroglyph-games-117c14fa7a8d)

[![Iron Harvest | PC | Steam Digital Download](https://images.openai.com/static-rsc-4/svPuE1izvmXmdFjvPb-pDEkFvyIDePfEbiGuob0ffZqlJ2-IvJEAu-2DQfoDNzurdeWi-MGZ12fzodKch473JCG56x8A9SmBy_2BwVdm9pEOD2qxRMvjFEjtmEnhsHCQTR9ZugxxYhkY3Usv8BbgqgmqKmBWKEjWe9xHpHk0t_-2w3tliF2daiNaw4pu4dHg?purpose=fullsize)](https://www.pjsgames.com/products/iron-harvest-pc-steam-digital-download)

[![Isometric Army Base and Training Camps | Unity | Blender | Unreal | Post apocalittico](https://images.openai.com/static-rsc-4/LixSVlPieHrXelmlqNQ0nZ9LhP34eMpwAgbyv3sX9T2HlIrIU8D1c3sCr5ixqWqLnBiIZtxUN5tJ0RijH1_ornCtkwT2Q3uRUM_3uA3lF0bGbODHFhxnHVTi60IbD00ZK0ZdP9ZwniDWfk2lvQNKfkc5-UvxBFqKQuA88DNv7lUozCoFnl80w9SGQ3t49S34?purpose=fullsize)](https://tr.pinterest.com/pin/isometric-army-base-and-training-camps--3166662232226501/)

[![Machine Mind brings action RTS survival to PC — GNL Magazine](https://images.openai.com/static-rsc-4/U-djwrxK8LP32vrZIF7pWigttO-J8FRZ5j8jk6ZxUCxdbkQKf9AvbuO6oxbi11-eCkNg0SsCTUIf2hPzxJT2C56oQWXG4TOhPFvn_paGprvuqg6tjJBwEs7Xn3gi6744Q8CzuAi3xVWGvtnb3FPSuBCt8Q3QNLQDOhJoEmC7JyrZx-f_b-5NajCpVXstanAe?purpose=fullsize)](https://genelmag.com/article/machine-mind-brings-action-rts-survival-to-pc)

[![Mobile Strike Mobile Game :: Behance](https://images.openai.com/static-rsc-4/AE4RBayn0r6cvYVZGFP56w0DARKzY--bUjBQn1ZeQWUTYGAkQ234UXLw_8p2cmY0-jt6yspi2kOUlEYJdC0Sl3GVzE_HO28Zg19aOtz08mJjycQrFu9ioNyhE7HVBzPX8NEExYFKS0PBTLF5jzedfgsPKRBS99GF_id3uPpPA56lQjpBpjc-ELjx7KGp0L_X?purpose=fullsize)](https://www.behance.net/gallery/77286279/Mobile-Strike-Mobile-Game)

[![Review - Grit and Valor - 1949](https://images.openai.com/static-rsc-4/-4pz_dumVgxSgz827JGS2SFHjuMeIhNT0M30upHlAtu0AG7zXbTCQ1YUEZ1IpcW4El2xn7nB7pfPpekjdwefZ9zWeZWiHGZE_Fg4JduKkChvK0ixHRv02uVHQHk-qchFQK3RTAOErOncwBk45XJFRbu6kQr9jQLh4AuNraGcBZN-uAPiNin0MtZtVxaDZmFq?purpose=fullsize)](https://www.stackup.org/post/review-grit-and-valor-1949)

[![Gameloft Official: We create gaming experiences](https://images.openai.com/static-rsc-4/xpjLRn3dZl1UeOiVeZ5QxLD-Zf6OpQRJiZHszDQVSfhrMPg0OJQTOX28DVok7M7RFZVe617dTvjtWiCMoQBQ-zI8M_rdNbO85t7kWsF1OjwmLsX-_2-TDXAbfPq283aZwpXwOQ4Bbgerct1cr9S-645iblJ7GKrUKalyLQUQizwBEUp8oX3OPtzA8yAGz5av?purpose=fullsize)](https://www.gameloft.com/blog/players/war-with-the-world-over-land-sea-and-air)

[![Soviet Mission 1 image - Red Alert 2: Flipped Missions mod for C&C: Yuri's Revenge - ModDB](https://images.openai.com/static-rsc-4/pDnsQwbU_1v_76zgVfWpiSMZ_tzzlANPjJ3Bd39yg-dGAAkRtd0BBDvkt49_GC1rbNoLYC29ii4ezmJlvbJwTTAljKZaxG-DIPQsufwdwyWwBql1Xb2pouh73jMVR3LRFouNRNqCV03ofQJZ5BrP19sRlR7cTDAlX4aQo_ByKXLfQCNYXCIZ2cceZq9qFazz?purpose=fullsize)](https://www.moddb.com/mods/ra2fm/images/soviet-mission-12)

[![Grit and Valor - 1949 - Megabit](https://images.openai.com/static-rsc-4/aUtevODGk-nXuz27hO054M2GsO4IdYhfRqn1NlCxjJLun4cVCSsCWU9t807LnktWbCQ39HpwOHyAv962YR_LDshGu6BZr9ySpjx817PjoESJ5otQc1s3yiO1ou7SRaN4TXZ3oXq5JJgxrB4LOwYnhCCAbNczX479KP0ijzKbNvAvik9-OU67tYWbonGO10iP?purpose=fullsize)](https://megabit-publishing.com/games/grit-and-valor-1949)

[![Một vài hình render 3d remake từ tựa game Red Alert 2. Ngày xưa khoái game này lắm luôn | Viết bởi nobertflitz](https://images.openai.com/static-rsc-4/5pleF0Ks7QScHcQmBHZJEkK67yS7D_AcT94oljGcMkjX5Cxiudh3ORh1Z2ZZXFdbFCGTUOTtJD8HmBVVoSmNV3p1aLqfFONb5_uFK2Uufna0E-5UpWZkf8k9GfhEj8yiO08rdaW84zEwZtE-44PHTGGLHDRdcAFfOgffJda1tYXQv0EyK_dhJkbgeK05TahW?purpose=fullsize)](https://tinhte.vn/thread/mot-vai-hinh-render-3d-remake-tu-tua-game-red-alert-2-ngay-xua-khoai-game-nay-lam-luon.3583263/)

[![Save 15% on Powerplay on Steam](https://images.openai.com/static-rsc-4/nOd5PjeOn8qk5pA9cQnSOtyydrIPWVyqv3XqMvJn2i97b32Q_tZKHpnuNiCgbPPQmYWqWpSKLhecQehRW10NXDkquDyxjaSITw12ZpAE3xiIsjNQkLGH7hF8isRodJKUHFI14fYPLQgjwen-MhmI6pwrnJEzb4YZ8RQQiKX39mj5AoQe1u7lQsWC0X_wTPvf?purpose=fullsize)](https://store.steampowered.com/app/3010280/Powerplay/)

[![Sudden Strike 5 : le jeu de stratégie en temps réel retrouvera la Seconde Guerre mondiale - Actu - Gamekult](https://images.openai.com/static-rsc-4/whrYAh_nIh9_WXlZr7ch2d_84SkNfZvZZ9RFWSYkLaEfQZKdyfl9W1EHPWaguPZUg0MZqXcgkKCr2IEZpky7TjxIRu4qwJosYrHCUyPUP2Lmz4n4_3WdBjVG07cox2fw3Ux1VloiIJrv0KuHgfsbfrRPeZQVAoeETXNoje6DvH_LZgdauiojxQSXNqMTbDM_?purpose=fullsize)](https://www.gamekult.com/actualite/sudden-strike-5-le-jeu-de-strategie-en-temps-reel-retrouvera-la-seconde-guerre-mondiale-3050864802.html)

[![荒廃した世界で基地建設や防衛、自動化を進めるRTS×サバイバルACT『Machine Mind』3月6日リリース！ | Game*Spark - 国内・海外ゲーム情報サイト](https://images.openai.com/static-rsc-4/DqRIzL2wtSoRq10WZ9joXRVmu57HquQnE5rZTENJmRFy6E9MtBS9OMf3F29QdjFDZ9TEjbmTq2BOJ9Lsef0rkwTFx4_6R3e01hFogjXh9dWwCkJEQA5CcB854OlpZmp6ZwkEgxPynU_iwDodBBIs37R2Tkpv3jMxljbvoSRIUbh3LHraWGC_MQLFvJDf_dgs?purpose=fullsize)](https://www.gamespark.jp/article/2026/02/16/162849.html)

[![Command & Conquer: Red Alert 2 official promotional image - MobyGames](https://images.openai.com/static-rsc-4/HR8Bj79xOhvuhpCky50aZr8qNheltiHBS8SguMq9eYdMaPwCZA0bg9OLJxVmx-uOwjok-YClwfqrdiLmqHtu764EcQsuVWDG_4Q97jNO2qWLoY6ALYvrF1TwdwP2wmaZhgJ82jfVKobsbGY4rq60iA2xTFbfsgXpgB5lcBdRRlnvrR1kKXGzKz3oygjAPjtQ?purpose=fullsize)](https://www.mobygames.com/game/2544/command-conquer-red-alert-2/promo/group-26799/image-258684/)

第一階段的視覺品質錨點示意，不使用紅色警戒 2 原始資產，也不代表已完成的遊戲畫面。

第一個場景應包含完整的程序化地面、道路、建築、裝甲載具、光影、戰鬥特效與音效。

所有主要資產必須具有可追溯的生成器來源。

成功後再以同一套生成器架構建立毛羽聯邦的原創角色及文明風格，而不是先複製一套《紅色警戒 2》，再另行開發《口牙爭霸》。

---

## 十五、最終技術選型裁決

### 三種 AI 遊戲生產路線比較

| 評估維度 | 傳統 AI 素材管線 | 純 Runtime Code-Only | Code-Native Runtime-First |
|--------|--------|--------|--------|
| Agent 自主操作 | 中高 | 很高 | 很高 |
| 資產可追溯 | 中 | 高 | 高 |
| 可重複生成 | 中 | 高 | 高 |
| 對外部生成服務依賴 | 高 | 低 | 低 |
| 複雜角色表現彈性 | 高 | 中 | 高 |
| 運行效能調整彈性 | 高 | 中 | 高 |
| 長期生成器重用 | 中 | 高 | 高 |
| RTS 大量單位適配 | 高 | 中高 | 高 |
| AES 工程相容性 | 高 | 很高 | 很高 |
| 《口牙爭霸》整體適配度 | 中高 | 高 | **很高** |

這是基於架構特性的定性選型矩陣，不是三種技術經相同遊戲工作負載實測後的性能排名。

## 建議正式採用的技術組合

**AI Agent 工程治理** AES

---

**AI Coding** Codex

---

**遊戲製作方法** CNPGP

---

**程序化資產工廠** AAF-CN

---

**遊戲製作技能組** KY-GPP

---

**主要技術案例** Saltline

---

**現成框架參考** Mirage／GeoMeshy

---

**遊戲渲染** Three.js／WebGL2

---

**初始美術錨點** 紅色警戒 2

---

**實機驗證** Playwright

## 十六、重要研究資源索引

| 資源 | 研究用途 |
|--------|--------|
| [meowsolo.com](https://www.meowsolo.com/blog/saltline-threejs-fps-procedural-assets?utm_source=chatgpt.com) | 核心程序化技術 |
| [Mirage Engine](https://github.com/paraldaMeta/mirage-engine) | 全代碼世界生成及 Agent QA |
| [GeoMeshy](https://github.com/LucasLuchetta/GeoMeshy) | Models as Code |
| [AssetMaking](https://github.com/Be1l-ai/asset-maker) | Python 程序化資產 |
| [Threedog.js](https://github.com/penstic123-code/Threedog.js-Game-Engine) | AI-Friendly Game Runtime |
| [PICG](https://github.com/DJ-Huang/PCG-AI) | 程序化資產契約 |
| [browsergaming.com](https://browsergaming.com/games/hollow-wake/?utm_source=chatgpt.com) | 複雜角色與骨架 |
| [ai8games.com](https://ai8games.com/games/maad-maxxing/?utm_source=chatgpt.com) | 程序化載具與場景 |
| [nativefirst.ai](https://nativefirst.ai/blog/agent-built-games-2026/?utm_source=chatgpt.com) | 產業案例及工作流 |
| [github.com](https://github.com/op7418/guizang-game-skill?utm_source=chatgpt.com) | 俯視角遊戲 QA |
| [developers.openai.com](https://developers.openai.com/blog/how-to-build-games-with-astra?utm_source=chatgpt.com) | Codex 程序化遊戲架構，歷史比較 |
| [github.com](https://github.com/shw097-team/AES?utm_source=chatgpt.com) | Agent 工程控制層 |

---

## 十七、研究限制與證據狀態

本次已使用 CKRS Research Skill，進行多輪網路搜尋、技術來源交叉比對、案例分類及工程選型。

研究狀態為 **LIMITED**，主要限制如下：

- CKRS 完整 CLI、動態 DAG、Evidence Verify 及 Manifest Audit 未執行。
- 未獨立運行全部遊戲、逐一審計原始碼或重現作者公布的製作成本。
- 部分新興儲存庫的首次發布日期、最新版本與完整授權仍未確認。
- 未取得足以量化整個遊戲產業採用率的統計研究，因此不提供虛構的市場成功率或趨勢百分比。
- CNPGP、AAF-CN、CN-0～CN-5 為本次提出的候選命名與工程分類，並非既有國際標準。
- 本報告建議調整 Blender 的技術定位，但沒有修改《口牙爭霸》正式 GDD，也沒有替主人批准架構變更。

這些限制不影響「採用 Code-Native 作為主要研發方向」的工程裁決，但會影響對正式產品成熟度及量產效能的判定。

---

## 十八、最終結論

主人這次提出的方向，並不是單純追求 AI 更快製作遊戲，而是在尋找一種**從底層生產方式就適合 AI Agent 的遊戲開發技術**。

這與一般 AI 生成素材再匯入遊戲引擎，有本質上的差異。

我建議《口牙爭霸》正式將以下三項列為核心技術原則：

**Code-Native - 代碼原生**

主要遊戲資產以可修改、可重建、可版本化的生成器程式為權威來源。

**Runtime-First - 執行期優先**

優先採用遊戲啟動、載入及執行時程序化生成，配合快取及必要的代碼生成烘焙。

**Agent-First - Agent 優先**

所有工具、生成器、資產契約、測試與修復流程，都以 Coding Agent 能直接理解、操作及驗證為設計目標。

最終形成：

**AES ＋ Codex ＋ KY-GPP ＋ CNPGP ＋ AAF-CN ＋ Three.js**

這套組合兼顧《Saltline》的全代碼技術思想、《HOLLOW WAKE》的複雜角色製作能力、Mirage 的可重用程序化世界方法，以及《紅色警戒 2》的 2.5D RTS 美術錨點。

其長期價值不只是製作完成《口牙爭霸》一款遊戲，而是逐步累積一套真正屬於《口牙爭霸》、能由 AI Agent 持續使用及擴充的遊戲生產能力。

## Prompt:
2026/12/20 下午10:36:49

你必須掛載使用「[$ckrs](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式+對應工具鏈，再執行以下研究任務。\
\
任務目標：\
你必須整合前回合的「 鑑定、分析、評估、規劃 」，再進行以下項目的「研究分析 + 交叉比對 + 鑑定評估」：\
"\
那是否用混血架構比較好?譬如極大量依然是代碼，但如&#x540C;**《Saltline》**  的後台有材質、材料、物件模型生成的代碼/算法可視化展出命令一樣，讓設計者和具多模態的模名/AGENT以可視化確認無誤之後，再確認此代碼/算法OK可行?

那是否現在這時機點，適合建立一套專屬執行「**CNPGP**  」的AI AGENT遊戲引擎「SKILLS-PLUGIN、STACK、PROFILE」，此AI AGENT遊戲引擎有別以往，是屬於「契約整合型」的遊戲引擎，最主要的技術還是來自於整合現有可用的外界AI AGENT遊戲製作「工具鏈、插件、技術、研究、方法論」，只是預先以契約把整個開發方向和技術選型最大化靠攏「**CNPGP**  」，達成整個AI AGENT全自動化遊戲開發Native E2E 自主執行閉環 & 效率最大化?甚至進一步解決目前AI AGENT全自動化遊戲開發Native E2E 自主執行閉環的技術難題?
任務要求：

你必須針對以上項目，進行網路搜索"2026年11月1日"以後的最新資料，搜索相關主題的「技術社群論壇(例如：GitHub 、ARXIV)、網站、影片、教學、專欄、部落格、專業研究」，並對「搜索資料」、「用戶原意、需求、痛點、要求、目標」進行「研究分析+交叉比對」，再對任務目標進行符合「技術社群成熟技術者共識」的工程評估 / 鑑定 / 規劃。
\
你必須針對任務目標，對全部相關資料進行「研究分析+交叉比對」，再進行客觀公正、不帶預設立場的鑑定、評估、高信心度裁決，不可用"如果、可能、須測試"的角度回答，最後以文字提出完整報告。

## Response:
2026/12/20 下午10:36:56 · gpt-6-2

> **⁨已搜尋⁩ ⁨⁨10⁩ 個網站⁩**
>
> 
>
> **⁨已搜尋⁩ ⁨⁨12⁩ 個網站⁩**
>
> 
>
> **檢查專案檔案與相關工具列管**
>
> 
>
> **檢查專案檔案與相關工具列管**
>
>
> **已執行工作**
>
> 
>
> 處理時間為 1m 50s

# CNPGP 契約整合型 AI Agent 遊戲引擎

## 混血架構、可視化驗證、Native E2E 自主執行閉環與次世代遊戲生產技術研究報告

研究基準：2026 年 12 月 20 日
最新資料搜尋範圍：2026 年 11 月 1 日以後
研究方法：CKRS Research ＋ Technical Investigation

## 一、核心架構裁決

**推薦採用混血架構，而且這比追求極端的純代碼 JIT 架構，更符合《口牙爭霸》全 AI 自動化、高質感、可持續開發的最終目標。**

不過，主人提出的混血架構，實際上包含兩個不同層面的技術創新：

- \*\*生產層混血：\*\*以程序化代碼為主要資產來源，允許執行期生成、建置期生成、烘焙、快取及必要的外部工具。
- \*\*驗證層混血：\*\*Coding Agent 使用代碼製作遊戲，多模態 Agent 及設計者透過真實渲染畫面、動畫、音訊及遊戲互動，確認程式產出的實際結果。

第二項尤其重要。

因為讓 AI 能夠撰寫生成模型的程式碼，與讓 AI 能夠確認該模型是否美觀、正確、符合遊戲風格，是兩種完全不同的能力。

主人現在提出的構想，正是要將兩者整合成同一個工程閉環。

### 1.1 這次真正要建立的不是另一套 Three.js 或 Unity

而是一套位於現有遊戲引擎、AI Coding Agent、程序化生成工具及多模態驗證工具之上的：

**Contract-Integrated Agentic Game Production Engine**

中文建議命名為：

**契約整合型 AI Agent 遊戲生產引擎。**

其核心價值不是自行研發所有底層技術，而是預先建立技術契約、工具選型、工作流、生成器、品質門禁及自主修復機制，使 Agent 不必每次從零開始探索如何製作遊戲。

這是與傳統遊戲引擎最重要的定位差異。

## 二、最新研究證據：AI 遊戲開發的瓶頸正在從 Coding 轉向 Verification

本次搜尋中，最值得注意的發現，是外部研究團隊正在處理與主人所提出的構想高度一致的問題。

這些問題不只是 AI 能不能製作遊戲，而是：

- AI 如何知道自己製作的遊戲符合設計規格？
- AI 如何確認程序化生成的模型、材質及動畫品質？
- AI 如何透過實際遊玩發現問題？
- AI 如何在持續修改遊戲時，避免破壞先前已經完成的功能？
- AI 如何將驗證結果轉換為可執行的修復任務？

這些正是契約整合型遊戲生產引擎應當解決的核心問題。

### 2.1 GameEvoBench：2026 年 12 月 17 日最新研究

**GameEvoBench: Evaluating Multimodal Coding Agents under Evolving Game Requirements**

2026/12/17｜arXiv:2612.28293

[arxiv.org](https://arxiv.org/abs/2612.28293?utm_source=chatgpt.com) · [zhouthic13.github.io](https://zhouthic13.github.io/GameEvoBench-website/?utm_source=chatgpt.com)

多輪遊戲開發任務

# 360

每項任務演進階段

# 3-9

這項研究不再只評估 AI 能否一次性完成遊戲，而是評估遊戲需求持續演進時，Agent 能否維持整個遊戲的正確性。

其方法包含：

- 可執行的遊戲行為驗證器。
- Vision-Language Model 遊戲畫面判讀。
- 每個版本重新驗證所有仍然有效的需求。
- 確認先前功能沒有遭到破壞。
- 確認已撤銷的遊戲功能不再生效。

研究提出 **Active Specification Memory（有效規格記憶）**，將當前仍有效的需求明確提供給 Agent，改善持續開發的表現。\[[GameEvoBench: Evaluating Multimodal Coding Agents under Evolving Game Requirements](https://arcxiv.org/abs/2612.28293?utm_source=chatgpt.com)\]

**對 CNPGP 的價值：極高。**

它直接支持主人提出的契約整合方向：遊戲開發不能只依賴 Agent 記得之前做過什麼，而應有一份可持續更新、可機器驗證的有效契約。

### 2.2 GameDevBench：多模態回饋能實際改善遊戲工程能力

[github.com](https://github.com/waynchi/gamedevbench?utm_source=chatgpt.com)

GameDevBench 是 ICML 2026 的遊戲工程 Agent 評估研究，包含 333 項 Godot 遊戲開發任務。

其研究結果顯示，多模態複雜度越高，Agent 的任務完成難度通常也越高。

## 視覺回饋對 GPT-5.4 遊戲工程表現的影響

---

絕對改善

# \+10.9 pp

相對改善

# \+26.5%

來源：GameDevBench 公開研究結果；並非《口牙爭霸》的實測數據。

目前公開儲存庫亦列出較新模型的結果，最高約 70.6%，但即使如此，仍未達到全部任務可靠完成的程度。\[[GitHub](https://github.com/waynchi/gamedevbench?utm_source=chatgpt.com)\]

這項研究本身早於指定日期，最新排行榜則作為當前補充資料，不能將原始論文冒充為 11 月後的新研究。

**工程裁決：多模態視覺回饋應列為 CNPGP 的核心能力，而非選用功能。**

### 2.3 GameCrafter：外界已經出現契約整合型遊戲生產框架

[github.com](https://github.com/TeaWhiteBro/GameCrafter?utm_source=chatgpt.com)

由騰訊及新加坡國立大學相關研究人員提出的 GameCrafter，與主人目前構想的架構非常接近。

其公開架構包含四個核心部分：

| GameCrafter 技術 | 對應 CNPGP 的概念 |
|--------|--------|
| Specification-Guided Orchestration | 契約驅動的 Agent 協作 |
| Structure-Aware Asset Synthesis | 具結構契約的資產生成 |
| Multi-Gameplay World Realization | 完整可玩的遊戲 Runtime |
| Closed-Loop Quality Control | 視覺檢查、遊玩、修復閉環 |

尤其值得研究的是，它能從同一個遊戲模擬狀態及相機，輸出多種對齊的觀測資料：

- RGB 實際遊戲畫面。
- Depth 深度圖。
- Semantic ID 語義識別圖。
- Skeleton 骨架圖。
- Whitebox 結構圖。

這讓 Agent 不只是看到遊戲畫面，還能取得與畫面對應的結構化資訊，協助判斷角色、場景、碰撞及骨架問題。\[[GitHub - TeaWhiteBro/GameCrafter: GameCrafter: An Agentic Framework for Multi-Gameplay Game World Generation. Research showcase with interactive worlds and recorded results.](https://github.com/TeaWhiteBro/GameCrafter?utm_source=chatgpt.com)\]

GameCrafter 使用 Blender、Unreal Engine 及外部生成服務，並不是 CNPGP 的純代碼 Runtime 路線。

但是其**契約整合、結構化觀測、多模態驗證及自主修復方法**，與 CNPGP 高度相容。

### 2.4 Game-QA：專門解決 AI Agent 宣稱完成、實際遊戲卻未完成的問題

[github.com](https://github.com/Bulugulu/game-qa?utm_source=chatgpt.com)

這個外部 Plugin 的開發者直接指出，瀏覽器遊戲對 AI 自主開發具有優勢，但驗證是主要瓶頸。

其方法包括角色分離、玩家旅程測試、實際畫面判讀、缺陷回報及修復流程，並保留每次 QA 的截圖及結構化結果。\[[GitHub - Bulugulu/game-qa: Turn your Claude Code agent into a Game QA lead.](https://github.com/Bulugulu/game-qa?utm_source=chatgpt.com)\]

這正好對應主人要求的 Native E2E 自主執行閉環。

其公開資料目前屬於工具作者的設計說明，並非已證明能完全消除遊戲缺陷的獨立研究。

### 2.5 A2Z GameSpec-Bench：契約驅動比單純反覆提示更有價值

[arxiv.org](https://arxiv.org/abs/2609.39564?utm_source=chatgpt.com)

這項 2026 年 9 月 30 日的研究早於指定期間，但與本次核心問題直接相關，因此納入歷史對照。

研究將長篇 GDD 轉換為包含規則、限制及依賴關係的契約，再結合原始碼檢查、遊戲重播及適應性 Playtest。

其結果顯示，針對特定需求提供回饋，比單純讓 Agent 自行反覆修改，更能改善遊戲對 GDD 的遵循程度。\[[A2Z GameSpec-Bench: How Faithfully Can Coding Agents Generate Games from Game Design Specifications?](https://arxiv.org/abs/2609.39564?utm_source=chatgpt.com)\]

這進一步支持：

**不要讓 Agent 自由地生成、自由地判斷、自由地修改，而應讓它在明確的產品契約內自主執行。**

---

### 2.6 Play2Evolve：2026 年 11 月 24 日的關鍵研究

[arxiv.org](https://arxiv.org/abs/2611.33457?utm_source=chatgpt.com) · [github.com](https://github.com/showlab/Play2Evolve?utm_source=chatgpt.com)

這是本次研究中，最直接處理「遊戲能運行，不代表遊戲好玩」問題的近期研究之一。

Play2Evolve 將遊戲生產分為三個階段：

1. Initialization：建立初始可玩遊戲。
2. Refinement：透過實際遊玩，診斷並修復功能及視覺問題。
3. Evolution：進一步改善遊戲深度、內容及美術表現。

其 Agent 協作方法包含 Player、Judge、Designer、Builder 等不同職責。

## GameCraft-Bench 評估分數

Play2Evolve 論文報告結果

---

### 人類整體品質評分

初始遊戲

# 2.38

Play2Code

# 2.43

Play2Evolve

# 3.67

研究結果支持將 Playtest、診斷及持續改良整合至遊戲開發過程，而不是只在開發結束時進行 QA。\[[Playfulness as Feedback for Agentic Game Development](https://arxiv.org/abs/2611.33457?utm_source=chatgpt.com)\]

不過，Play2Evolve 使用影片生成模型與程式碼協同製作部分資產，因此 CNPGP 應吸收它的閉環方法，而不是完整照搬其媒體生成路線。

### 2.7 最新研究交叉比對

| 研究或工具 | 主要解決問題 | CNPGP 應吸收的能力 |
|--------|--------|--------|
| Saltline | 代碼生成完整遊戲資產 | 程序化生成 |
| GameEvoBench | 持續開發造成規格漂移 | Active Specification Memory |
| GameDevBench | Agent 多模態能力不足 | 圖像及影片回饋 |
| GameCrafter | 複雜工具與資產整合 | 契約、結構化觀測 |
| Game-QA | 虛假完成與遊戲驗證不足 | 玩家旅程及獨立 QA |
| Play2Evolve | 遊戲品質與可玩性不足 | 遊玩、診斷、改良 |
| A2Z GameSpec-Bench | GDD 與成品不一致 | 需求依賴與證據契約 |

這些來源來自不同研究團隊與開發者，卻共同指向相近的工程方向：

**規格驅動＋真實執行＋多模態觀測＋獨立驗證＋反饋修復。**

這是具有跨來源支持的技術方向，但還不能稱為已經形成全產業一致共識的正式標準。

---

## 三、重新理解主人所提出的「混血架構」

我建議不要只使用 Hybrid Game Engine 來命名，因為這個名稱過於廣泛。

更精確的技術定位是：

**Code-Native, Visual-Grounded, Contract-Driven Game Production**

即：

**代碼原生、可視化實證、契約驅動的遊戲製作。**

這套架構有三個互補的核心。

```svg
<svg viewBox="0 0 340 260" width="100%" xmlns="http://www.w3.org/2000/svg"><circle cx="117" cy="92" r="79" fill="#527fb5" fill-opacity=".13" stroke="#527fb5" stroke-width="1.5" /><circle cx="223" cy="92" r="79" fill="#429987" fill-opacity=".13" stroke="#429987" stroke-width="1.5" /><circle cx="170" cy="177" r="79" fill="#b49a60" fill-opacity=".13" stroke="#b49a60" stroke-width="1.5" /><g fill="currentColor" text-anchor="middle"><text x="91" y="68" font-size="12" font-weight="600">Code-Native</text><text x="91" y="85" font-size="10">代碼原生</text><text x="249" y="68" font-size="12" font-weight="600">Visual-Grounded</text><text x="249" y="85" font-size="10">可視化實證</text><text x="170" y="211" font-size="12" font-weight="600">Contract-Driven</text><text x="170" y="228" font-size="10">契約驅動</text><text x="170" y="127" font-size="16" font-weight="700">CNPGP</text><text x="170" y="143" font-size="10">Native E2E</text></g></svg>
```

---

Code-Native：解決 Agent 如何生產。

Visual-Grounded：解決 Agent 如何觀察及確認。

Contract-Driven：解決 Agent 如何判斷完成、修復及交付。

### 3.1 可視化驗證不會破壞全代碼架構

這點必須特別釐清。

即使所有模型、材質及動畫均由代碼生成，也完全可以建立可視化工具。

例如：

```text
FoxCharacterGenerator.ts
        ↓
執行角色生成器
        ↓
Three.js 渲染
        ↓
角色預覽畫面
        ↓
人類／多模態 Agent 判讀
        ↓
修改生成器程式
        ↓
重新渲染與驗證
```

圖片、影片、深度圖、骨架圖在這裡是**驗證證據**，而不是遊戲美術的權威來源。

這意味著 CNPGP 可以同時具備：

- 全代碼的資產可重建性。
- 傳統可視化遊戲引擎的觀察便利性。
- 多模態 AI 的自主視覺檢查能力。
- 傳統軟體工程的版本控制及自動化測試。

這四項能力並不衝突。

---

## 四、Saltline 式後台可視化展出命令，應提升為核心基礎設施

主人提到《Saltline》後台可以展示材質、材料、物件模型生成結果的命令。

本次查閱的公開技術拆解，能確認 Saltline 的程序化幾何、材質、音訊生成機制，以及部分後續開發中的視覺回饋方法；但未取得足以核實主人所指全部後台命令名稱、實作方式及功能範圍的原始紀錄。\[[How Saltline, a Three.js FPS, generates every asset in code](https://www.meowsolo.com/blog/saltline-threejs-fps-procedural-assets?utm_source=chatgpt.com); [How Saltline Was Built: Inside Claude Fable 5.2's 1.4MB AI-Generated FPS](https://huggingface.co/blog/aiddroid/how-saltline-ai-game-was-built-with-claude-fable?utm_source=chatgpt.com)\]

因此，我不會直接將未確認的 Saltline 命令當成已驗證功能。

然而，主人提出的功能本身具有很高的工程價值，值得在 CNPGP 中正式建立。

建議名稱：

**Asset Observatory - 資產可視化觀測與驗證工作台。**

它不是讓人類使用滑鼠逐一建立模型的 Blender 替代品，而是讓人類及 Agent 能夠共同觀察代碼生成結果的工具。

### 4.1 Asset Observatory 介面設計概念

CNPGP · Asset Observatory

---

Characters

Materials Geometry Animation Audio

[![Cute fox soldier illustration | Free Photo Illustration - rawpixel](https://images.openai.com/static-rsc-4/5TTts02n-H0dLjPeuCRaW7-oM7VBGez28TbEOj1A6SMJqxXiqwh8jjZh7w9IumoKuv_Sa0qSeNrevayu5a4Js-w1cS6oksAE5rNO5D1AGYkmn_X68BgIc7RWVrpQUjl9rZ3PgZDYERu2BLBu55cO1ONFwg5iSP8INK1RKXJ8QnGP5jb-RtHpBMx4yDjv4lI3?purpose=fullsize)](https://www.rawpixel.com/image/18374239/cute-fox-soldier-illustration)

Federation / Fox Infantry Seed 20261220

[![FoxBox](https://images.openai.com/static-rsc-4/43VVzCAEFFwr6-unuFzFPFUMzSmKg3PpXwflEcs14PT_MW7ZDwE5jjyEiP2mstYN1O7f7mmUT2XizpvVfkT9Bx_e2R9UbrkuvFz_pZXYtzS9jR42xiCKB9uw_QLWZ4YypRr64gSA1F4hfPOx071RoIS3bCtrvo7d_vOp5NaEBgHF_-IaNTDiW2qp8btb3pGq?purpose=fullsize)](https://weaselgear.gumroad.com/l/xhlon)

Topology

[![How to Optimize Rig Performance for Real-Time Rendering?](https://images.openai.com/static-rsc-4/Eg7boj75sXXgqkeV3yGLR3SMm11kJgD-sMPOFh6GVHm3r6vZ4TcmoTXQCVZ_HNSt3CwNwqEgahpill3e2FkH6k5iPzh0GYOor5XrJwI5a9dzaxnbZ58WteyAl2AFZCIwxpcrsmGFbEqV8Yos072WBJ46hsfjaAAHABcS-DtoyUAG_Zclvmak9_TtE9y2I-hW?purpose=fullsize)](https://www.linkedin.com/pulse/how-optimize-rig-performance-real-time-rendering-whizzystudios-kn7kf)

Skeleton

[![Stylized 3D Characters Midjourney Prompt | PromptBase](https://images.openai.com/static-rsc-4/f0yawcXCgr-bKQf6i27WKVHklX5DGY9SQflfXuxPVVO5HulP7M2Ud2wkwSiU-ngQeFbShTWSagCIE92kiLqhAYLfuzKdaO9XDPPwScC8nhaxQ0LCUfLu59VQ8OcDzrr3_0gMWGOc9DHHh1pme3HUOrn8zmBdPgadQuAGHSCT1hHVLlY5GwpaZVvFgczCDemW?purpose=fullsize)](https://promptbase.com/prompt/stylized-3d-characters)

RTS View

---

Generator

fox-infantry.ts

Review status

Pending evaluation

Geometry checks

Not executed

Visual acceptance

Not reviewed

介面概念示意。圖片為獨立視覺參考，不是同一個已生成模型的實際同步觀測結果；正式工具必須從同一份生成器輸出取得所有視圖。

### 4.2 Asset Observatory 應具備的功能

| 觀測模組 | 人類／Agent 能確認的內容 |
|--------|--------|
| Geometry Gallery | 3D 模型、輪廓、尺寸、比例 |
| Material Gallery | 顏色、金屬度、粗糙度、材質風格 |
| Texture Gallery | 程序化貼圖、Normal、AO、Noise |
| Character Viewer | 動物角色、裝備、文明辨識 |
| Skeleton Viewer | 骨架、關節、IK、權重 |
| Animation Viewer | 待機、行走、奔跑、戰鬥 |
| VFX Viewer | 爆炸、煙霧、火焰、能量 |
| Audio Inspector | 音效播放、波形、頻譜、音量 |
| World Viewer | 地形、道路、建築、植被 |
| RTS Camera Viewer | 實際遊戲觀看距離下的辨識度 |
| Performance Inspector | 三角面、Draw Calls、GPU 資源 |
| Regression Viewer | 新舊版本的差異 |

### 4.3 同時提供 CLI、API 與可視化介面

不應只建立一套給人類使用的 GUI。

Agent 必須能透過程式化介面直接執行同一套功能。

以下為候選命令契約：

```bash
cnpgp asset list

cnpgp asset inspect fox-infantry

cnpgp asset render fox-infantry \
  --seed 20261220 \
  --view front,side,back,rts

cnpgp material render federation-steel

cnpgp animation capture fox-infantry \
  --clip walk,run,attack

cnpgp asset validate fox-infantry

cnpgp asset compare fox-infantry \
  --baseline approved

cnpgp game playtest --scenario first-battle
```

這些是建議設計的命令，不是已存在的 CNPGP 工具。

實作時應優先使用既有工具 API、npm scripts 或薄型 Adapter，避免為了統一命令名稱而重寫底層功能。

---

## 五、最重要的創新：讓代碼與可視化結果形成雙向閉環

傳統可視化遊戲引擎，主要工作方式是讓設計者直接操作場景、物件、材質及動畫。

CNPGP 則應採取不同方式。

**代碼負責建立內容，可視化負責提供觀測，契約負責判斷是否合格。**

**01｜Contract**

產品規格、資產規格、風格及驗收要求

**02｜Coding Agent**

撰寫或修改生成器及遊戲程式

**03｜Native Execution**

真實生成、渲染、播放及遊戲運行

**04A｜Machine Oracle**

幾何、狀態、規則、效能

**04B｜Multimodal Review**

畫面、動畫、音訊、手感

**05｜Contract Adjudication**

根據獨立證據裁決

PASS

版本鎖定、接受成果

FAIL

診斷、回到 Coding Agent

這種架構的優勢在於，Agent 不需要等到整款遊戲完成才知道自己做錯了。

它可以在資產生成、動畫、材質、場景、遊戲功能及完整玩家旅程等不同層級，持續取得驗證回饋。

### 5.1 多模態 Agent 不應成為唯一裁決者

例如，Agent 看到狐狸士兵的截圖，認為角色外觀正常，但實際上仍然存在：

- 骨架權重錯誤。
- 行走動畫腳部滑動。
- 碰撞體尺寸不正確。
- 裝備穿模。
- 戰鬥時動畫與遊戲狀態不同步。
- 大量角色出現時效能不足。

因此，正式架構應採取 **Multi-Oracle Verification（多驗證器協同驗證）**。

| 驗證器 | 裁決範圍 |
|--------|--------|
| Static Oracle | 程式碼、型別、依賴、資產契約 |
| Geometry Oracle | 網格、尺寸、法線、拓撲 |
| Simulation Oracle | 遊戲狀態、規則、事件因果 |
| Visual Oracle | 外觀、比例、配色、辨識度 |
| Temporal Oracle | 動畫、時間同步、視覺連續性 |
| Audio Oracle | 音量、削波、聲音時序 |
| Interaction Oracle | 操作、玩家旅程、實際遊玩 |
| Performance Oracle | 啟動時間、FPS、記憶體 |
| Provenance Oracle | 來源、版本、授權、可重建性 |
| Human Acceptance | 美術方向、產品價值及主觀體驗 |

每個驗證器只對自己有能力驗證的範圍負責。

不能因為多模態 Agent 認為畫面漂亮，就批准遊戲規則；也不能因為單元測試通過，就批准遊戲美術。

---

## 六、現在是否適合建立專屬 CNPGP AI Agent 遊戲引擎？

### 裁決：GO，現在適合開始建立，但應採取薄型契約整合架構。

不是從零開始開發一個大型遊戲引擎，而是建立一套讓 AI Agent 能直接使用現成技術的生產環境。

理由是底層輪子已經相當充足，而上層整合問題仍然沒有被單一工具完整解決。

| 技術能力 | 現有成熟度 | CNPGP 的工作 |
|--------|--------|--------|
| 3D 渲染 | 成熟 | 重用 |
| 程序化幾何 | 成熟 | 重用及建立配方 |
| Shader／材質 | 成熟 | 重用及風格契約 |
| 程序化音訊 | 成熟 | 重用 |
| 瀏覽器自動化 | 成熟 | 重用 |
| Coding Agent | 可用且持續演進 | 使用 Native 能力 |
| 多模態視覺判讀 | 可用但不完全可靠 | 建立獨立驗證 |
| Agent 遊戲 QA | 新興 | 選擇性重用 |
| 遊戲規格契約 | 新興研究 | 整合 |
| 完整遊戲自主修復 | 尚未普遍解決 | 核心研發項目 |
| 高品質遊戲 E2E 驗收 | 尚未普遍解決 | 核心研發項目 |

這是建立契約整合層的合理時機。

因為太早建立，底層工具能力不足，必須自行研發大量技術；而目前已有足夠的生成、渲染、觀測及自動化工具，可以將研發重心放在整合與閉環。

但本次資料沒有證明市場已經存在一套能保證任意高品質遊戲全自動完成的成熟通用引擎。

因此，建議批准的是**有明確產品範圍的工程建設**，不是宣告通用全自動遊戲製作問題已被解決。

### 6.1 三種架構選型比較

| 評估維度 | 自研傳統引擎 | 外部工具直接拼接 | CNPGP 契約整合型 |
|--------|--------|--------|--------|
| 底層重複研發 | 高 | 低 | 低 |
| Agent 自主操作 | 需另行建立 | 不一致 | 核心設計 |
| 工具替換能力 | 低至中 | 高 | 高 |
| 品質契約 | 自行建立 | 分散 | 統一 |
| 視覺驗證 | 通常面向人類 | 各自獨立 | Agent 與人類共用 |
| 跨工具修復 | 複雜 | 缺少統一機制 | 契約化 |
| 初期開發成本 | 高 | 低 | 中低 |
| 長期維護 | 高 | 易產生碎片化 | 有機會集中治理 |
| 本案適配度 | 低 | 中 | 高 |

上述為工程架構定性比較，不是實際工時、成本或效能基準。

---

## 七、CNPGP Engine 應該如何定位？

建議正式名稱：

**CNPGP Engine - Contract-Integrated Agentic Game Production Engine**

它應與 AES 形成上下層關係，而不是成為另一套與 AES 競爭的 Agent 控制系統。

**Owner / GDD / Product Contract**

遊戲產品權威

## AES

通用 Agentic Engineering Control Plane

Codex Native · PA-ASES · CKRS

## CNPGP Engine

遊戲領域專用契約整合層

**Native Game Artifact**

可實際執行、遊玩、觀測及驗收的遊戲

### 7.1 AES 與 CNPGP 的責任邊界

| 責任 | AES | CNPGP |
|--------|--------|--------|
| Agent 任務控制 | 負責 | 使用 |
| Goal／Plan | 負責 | 提供遊戲需求 |
| 多 Agent 分工 | 負責 | 定義領域能力 |
| 工程權限及安全 | 負責 | 遵守 |
| 通用證據治理 | 負責 | 提供遊戲證據 |
| 遊戲生成器 | 不負責 | 負責 |
| 美術與玩法契約 | 不負責 | 負責 |
| 資產可視化 | 不負責 | 負責 |
| 遊戲 Playtest | 不負責 | 負責 |
| 遊戲缺陷診斷方法 | 通用治理 | 領域專用 |

因此，不應在 CNPGP 中重新建立：

- 第二套 Agent Scheduler。
- 第二套 Goal／Plan。
- 第二套全域任務狀態。
- 第二套 Agent 權限控制。
- 第二套通用 Research Engine。
- 第二套全域工程修復循環。

CNPGP 應是 AES 的遊戲領域擴充能力。

上一回合的 KY-GPP 則保留為《口牙爭霸》的專屬 Game Production Pack，不需要與通用 CNPGP Engine 重複建設。

---

## 八、CNPGP Engine 的真正核心：Contract Registry

契約整合型引擎不能只是將十幾個 GitHub 專案、MCP Server 及 SKILL.md 放在同一個資料夾。

這樣只是工具集合，不是整合型引擎。

真正的整合需要每項工具的輸入、輸出、權限、責任、驗證及失敗行為，都有一致的契約。

### 8.1 建議建立十二類核心契約

| 契約 | 責任 |
|--------|--------|
| Product Contract | GDD、玩法、產品目標 |
| Production Contract | 代碼原生、執行期優先 |
| Tool Contract | 工具能力、版本、輸入輸出 |
| Asset Contract | 模型、材質、角色及資產規格 |
| Style Contract | 美術、相機、比例、文明辨識 |
| Runtime Contract | 遊戲引擎及模擬責任邊界 |
| Observation Contract | 截圖、影片、狀態及觀測資料 |
| Interaction Contract | 玩家操作及 Agent 遊玩方式 |
| Verification Contract | 驗證器、驗收條件及證據 |
| Repair Contract | 缺陷分類、修復範圍及回歸 |
| Provenance Contract | 生成來源、版本、授權 |
| Release Contract | 正式交付、驗收及批准 |

這十二類是能力分類，不代表需要十二套獨立框架。首版應優先使用 JSON Schema、TypeScript 型別及現有 AES 契約，僅補充遊戲領域缺少的部分。

### 8.2 Asset Contract 範例

```json
{
  "assetId": "federation.fox.infantry",
  "kind": "character",
  "source": {
    "type": "procedural-code",
    "generator": "fox-infantry.ts",
    "seed": 20261220
  },
  "generation": {
    "preferredStage": "load-time",
    "cacheAllowed": true
  },
  "requiredObservations": [
    "front",
    "side",
    "back",
    "rts-camera",
    "wireframe",
    "skeleton",
    "walk-animation"
  ],
  "requiredChecks": [
    "geometry",
    "animation",
    "visual-style",
    "performance",
    "provenance"
  ],
  "acceptance": {
    "status": "PENDING",
    "evidenceRequired": true
  }
}
```

這是候選資料契約，尚未正式實作。

其關鍵是：生成器產生角色後，不是由 Coding Agent 自己寫一句「角色製作完成」就結束，而是由契約明確要求所有必要觀測及驗證證據。

### 8.3 Evidence Contract：讓可視化結果真正具有工程證明能力

每一份截圖、影片及驗證結果都應綁定：

| 欄位 | 目的 |
|--------|--------|
| `requirementId` | 對應哪項需求 |
| `assetId` | 對應哪項資產 |
| `sourceRevision` | 哪一版生成器程式 |
| `artifactHash` | 哪一份實際生成結果 |
| `seed` | 哪組生成參數 |
| `runtimeVersion` | 使用哪一版 Runtime |
| `cameraProfile` | 使用哪個觀測視角 |
| `simulationTick` | 對應哪個遊戲狀態 |
| `oracleId` | 哪個驗證器執行 |
| `evidenceRef` | 截圖、影片或報告位置 |
| `verdict` | PASS／FAIL／MISSING |
| `reviewer` | Agent 或人類審查者 |

這能避免 Agent 拿舊版本截圖、錯誤場景或不同生成參數的成果，作為當前版本已經完成的證據。

---

## 九、Game Observatory：不只觀察資產，也觀察整個遊戲

Asset Observatory 解決單一資產品質問題。

Game Observatory 則負責整個遊戲的真實運行、遊玩及因果驗證。

對《口牙爭霸》尤其重要，因為它不是單純的 3D 場景展示，而是包含自主副官、動物軍團、局部情報、技能、戰鬥及撤離的複雜遊戲系統。

### 9.1 同步多模態觀測

## Game Observatory 觀測模式

[![Save 15% on Powerplay on Steam](https://images.openai.com/static-rsc-4/vTTvCQqTz8POd-FQAIdvT9vmWFYtaz3F7XL9jaU2HAjD7rdS_gAC5F9-zTyqxTRYDrZbdeGB-3k1dF82xNjJ08uAV6QaRo8noyT0kIEFh_x0nTlUwzKLdPuki9E_ueauCNS9PnRrv-f3xVTAE9Rd2G2bT8N8V43xw7MlBxrU0zUNQpOWsKdeTIKZO036d_Up?purpose=fullsize)](https://store.steampowered.com/app/3010280/Powerplay/)

**RGB 玩家畫面**

美術、UI、戰場辨識

[![Blockout | The Level Design Book](https://images.openai.com/static-rsc-4/pc_C-KyEMw4kbVFDpvV6OZNjoAuR7aiva9QJ4aXcmvds0oQGwwx62KF8ZiayD-J8xeHmlqhbRizDNizd7rMsE7BTKFDcz1LkV4vqlv1HoQEmGZ1TMn7RwRYfhCleV2AmhEMD4Jkt6oiPBvDfx25wJ4BUWsWvOF6lmkIRApLWObGwpKU1_J92sEs2SeHaRQ8P?purpose=fullsize)](https://book.leveldesignbook.com/process/blockout)

**Whitebox**

空間、結構、路徑

[![Save 50% on Operation: Harsh Doorstop "Closed Beta" on Steam](https://images.openai.com/static-rsc-4/8a56qHTVXvZ7IO4qNHvcsQfRetZj0-Oez4nx9OwOIRIn2ohAeGXGcRNrsKaxWmXb2nT955Qxn4zXmgN27W_nbNkdkTFLQFFW10goZZirfRSI1lRwI68KRheaovDYbT13qeRcaAMdhT9thGU16ey6IMaHRP_TveANz7NT0bpyBBiUUBILgigJFVwQV1VZQ84_?purpose=fullsize)](https://store.steampowered.com/app/1307180/Operation_Harsh_Doorstop_Closed_Beta/)

**Navigation**

尋路、碰撞、可通行區域

[![HUCGLab - Hacettepe University Computer Graphics and Game Studies Lab](https://images.openai.com/static-rsc-4/G0U3JiOw2lq8L-MRe-gm3uc_g3Kb05GHtNTGnNyvbE1fHhHM_6jmOXh2ndKSWll5uD6XOmpj6iTZ91v2qPjrn_80mH-rP8MVhiCWtoUqjSQo94YFk4ZKewu5zJ9zrLZXUalrQr9F8z5ODdxTz8_L4m_X31e30-sx0UIN49XGmNerrHx9XsNasMdQ1M3gQnGU?purpose=fullsize)](https://graphics.cs.hacettepe.edu.tr/research.html)

**Semantic ID**

單位、物件、場景識別

獨立參考圖示意各種觀測模式。正式實作應從同一場景、同一狀態及相機取得對齊資料。

建議 Game Observatory 同時提供：

- 玩家實際看到的畫面。
- 遊戲世界權威狀態。
- 副官及單位局部觀察。
- 事件時間軸及決策原因。
- 碰撞及尋路資訊。
- 角色動畫及戰鬥狀態。
- 遊戲音訊事件。
- 玩家輸入及可重播紀錄。

### 9.2 以《口牙爭霸》的副官自主決策為例

假設玩家下達撤離指令，但部分動物士兵沒有成功撤離。

傳統的 AI Coding Agent 只看到玩家回報：

> 士兵卡住了，撤離失敗。

CNPGP 則應能取得結構化診斷證據：

模擬診斷紀錄示意，非實際遊戲測試

**Scenario：Squad Extraction**

(FAIL)

---

**玩家撤離指令**

合法指令已提交

**副官決策**

已選擇撤離策略

**小隊任務分配**

所有存活單位已取得撤離任務

**尋路與障礙物**

部分單位無法通過撤離路徑

**畫面與動畫**

移動動畫持續播放，但位置沒有更新

---

**候選修復範圍**

Navigation／Collision／Movement Animation

不直接修改副官 AI 或整個戰鬥系統。

這樣可以將問題從「遊戲不正常」縮小至具體的工程範圍。

它對減少 Agent 無效搜尋、無效修改、Token 消耗及回歸缺陷，具有直接的架構價值。

不過，診斷工具必須遵守《口牙爭霸》的迷霧及局部認知契約。開發者專用的完整世界觀測，不得流入正式玩家介面或遊戲內副官的資訊來源。

---

## 十、現成外界工具鏈應如何最大化重用？

本次建議將外部資源分為三類，而不是全部安裝進 CNPGP。

### 10.1 第一類：核心執行工具

這些工具直接構成遊戲製作與執行底座。

| 工具 | 用途 | 採用決策 |
|--------|--------|--------|
| Codex Native | Coding Agent | 核心 |
| AES | 工程治理 | 核心候選 |
| CKRS | 技術研究 | 重用 |
| [github.com](https://github.com/mrdoob/three.js?utm_source=chatgpt.com) | 3D 遊戲 Runtime | 核心 |
| TypeScript／Vite | 程式與建置 | 核心 |
| WebGL2 | GPU 渲染基準 | 核心 |
| Web Audio API | 程序化音訊 | 核心 |
| [github.com](https://github.com/microsoft/playwright?utm_source=chatgpt.com) | 瀏覽器操作及截圖 | 核心 |
| [github.com](https://github.com/vitest-dev/vitest?utm_source=chatgpt.com) | 程式與遊戲規則驗證 | 核心 |

### 10.2 第二類：程序化生成與遊戲專用能力

| 外部工具 | 最值得重用的部分 |
|--------|--------|
| [github.com](https://github.com/LucasLuchetta/GeoMeshy?utm_source=chatgpt.com) | Models as Code、模型預覽、幾何驗證 |
| [github.com](https://github.com/paraldaMeta/mirage-engine?utm_source=chatgpt.com) | Code-Only 世界生成及材質配方 |
| [github.com](https://github.com/gkjohnson/three-bvh-csg?utm_source=chatgpt.com) | 程序化幾何布林運算 |
| [github.com](https://github.com/elalish/manifold?utm_source=chatgpt.com) | 穩健實體幾何 |
| [github.com](https://github.com/Auburn/FastNoiseLite?utm_source=chatgpt.com) | 地形及程序化噪聲 |
| [github.com](https://github.com/gkjohnson/three-mesh-bvh?utm_source=chatgpt.com) | 空間查詢 |
| Blender Python | 複雜角色、骨架及離線生成 |
| [github.com](https://github.com/KilledByAPixel/ZzFX?utm_source=chatgpt.com) | 程序化遊戲音效 |
| [github.com](https://github.com/majidmanzarpour/threejs-game-skills?utm_source=chatgpt.com) | Agent 遊戲製作知識 |
| [github.com](https://github.com/OpenDCAI/GameFactory-3A?utm_source=chatgpt.com) | 遊戲生產技能及工具整合 |

其中部分候選沿用上一回合的研究，本次未重新審計每個儲存庫的最新版本、授權及完整功能。

### 10.3 第三類：最新研究方法及驗證框架

| 外部研究／工具 | CNPGP 應吸收的內容 |
|--------|--------|
| GameCrafter | 契約、觀測通道、依賴分析、局部重跑 |
| GameEvoBench | 有效規格記憶、持續驗證 |
| GameDevBench | 多模態遊戲工程評估 |
| Play2Evolve | 玩家、評審、設計者的回饋閉環 |
| Game-QA | 玩家旅程、缺陷證據、獨立 QA |
| A2Z GameSpec-Bench | GDD 契約化、需求依賴 |
| GameCraft-Bench | 真實遊戲互動及完整成品驗證 |
| Saltline | 程序化資產與 Runtime-First 方法 |

這一類最重要的價值是**重用方法論，而非整套 Runtime**。

例如，GameCrafter 已有自己的 SQLite 狀態、階段執行及依賴圖。CNPGP 應吸收其觀測契約及影響分析方法，但不應將其完整工作流直接疊加到 AES 之上。

---

## 十一、CNPGP Skills-Plugin、Stack、Profile 的最佳規劃

### 11.1 Skills-Plugin：應採用薄型、能力導向架構

建議將上一回合的十二項能力分類，進一步收斂為六個首要 Skills。

| Skill | 核心責任 |
|--------|--------|
| `cnpgp-production` | 遊戲製作契約、工具路由、AES 接合 |
| `cnpgp-procedural-assets` | 幾何、材質、角色、動畫、音訊生成 |
| `cnpgp-observatory` | 資產與遊戲可視化觀測 |
| `cnpgp-game-runtime` | 遊戲規則、模擬、渲染及整合 |
| `cnpgp-playtest-oracle` | 實際遊玩、多模態及機器驗證 |
| `cnpgp-diagnose-repair` | 缺陷定位、影響分析及回歸驗證 |

不建議初期建立數十個 Agent 角色及 Skills。

大量角色並不等於更強的自主能力，反而會增加上下文傳遞、任務協調及 Token 成本。

應由 AES 使用現有的 Native Agent 能力，按任務複雜度選擇必要的 Skills。

### 11.2 Stack：工具能力註冊，而非固定綁死工具

CNPGP 的工具契約應描述「能力」，而不只是指定工具名稱。

例如：

```json
{
  "capability": "geometry.generate",
  "provider": "threejs-procedural",
  "inputSchema": "geometry-request",
  "outputSchema": "geometry-artifact",
  "requiredEvidence": [
    "source-revision",
    "geometry-validation",
    "render-preview"
  ],
  "fallbackProvider": "blender-python"
}
```

如此一來，未來出現更成熟的程序化模型工具，不需要重新設計整個引擎。

只需要新增符合契約的 Provider Adapter。

這種方法通常稱為：

- Capability-Based Architecture。
- Ports and Adapters。
- Provider Abstraction。
- Contract-First Integration。

CNPGP 不需要自創這些既有架構思想，只需要將其應用到 AI Agent 遊戲生產領域。

### 11.3 Profile：預先確立技術方向，減少 Agent 每次重新選型

建議建立三個不同層級的配置，而不是三套互相競爭的 Agent Profile。

| 層級 | 配置內容 |
|--------|--------|
| AES Profile | 通用工程治理及 Native Agent 執行政策 |
| CNPGP Production Configuration | 代碼原生、工具選型、觀測、驗證政策 |
| Kouya Game Profile | 《口牙爭霸》特有的 GDD、玩法、美術及效能契約 |

CNPGP 及 Kouya 的 Profile 應是遊戲領域配置，不應另行建立第二個 AES 執行控制 Profile。

以下是建議的 CNPGP 配置概念：

```json
{
  "production": {
    "paradigm": "code-native",
    "generation": "runtime-first",
    "offlineGeneratedAssets": "allowed",
    "externalMedia": "owner-gated"
  },
  "observation": {
    "assetGallery": true,
    "gameCapture": true,
    "multimodalReview": true,
    "structuredState": true
  },
  "verification": {
    "independentOracle": true,
    "interactivePlaytest": true,
    "regression": true,
    "failClosed": true
  },
  "execution": {
    "controller": "AES",
    "agentRuntime": "native",
    "duplicateScheduler": false
  },
  "runtime": {
    "renderer": "threejs",
    "baseline": "webgl2",
    "runtimeLLM": false,
    "externalNetwork": false
  }
}
```

這是候選配置，不是已通過 AES Schema 驗證的正式 Profile。

---

## 十二、CNPGP 如何實現 Native E2E 自主執行閉環？

這裡的 Native E2E，不應只代表 Agent 可以從 Prompt 開始，最後輸出一份遊戲程式碼。

應該代表 Agent 能夠在既有權限及契約範圍內，自主完成以下整條流程。

---

驗證失敗時，回到最小必要修復階段，而不是重新執行整個遊戲生產流程。

### 12.1 最重要的效率優化：Impact-Driven JIT Execution

主人希望達到 Native E2E 自主執行閉環及效率最大化，不能只依靠增加 Agent 數量。

真正有價值的做法是依據變更影響範圍，動態執行必要工作。

例如，修改狐狸士兵的材質，不應重新生成整張地圖、重新執行全部遊戲規則測試或重新製作所有音訊。

## 局部修改的影響分析示意

重新執行

重用既有證據

此方法與 GameCrafter 的局部修復及影響分析設計相近。其公開工具已包含 `diagnose`、`impact`、`run` 等操作。\[[GitHub - YeyingLab/GameCrafter: \[Preprint 2026\] GameCrafter: An Agentic Framework for Multi-Gameplay Game World Generation](https://github.com/YeyingLab/GameCrafter?utm_source=chatgpt.com)\]

CNPGP 應將這類方法整合進 AES 既有的任務治理，而不是自行建立另一套完整的 DAG 執行引擎。

### 12.2 自主閉環不代表無限重試

Agent 反覆修復相同問題，可能產生更多錯誤，也可能耗盡預算。

因此需要：

| 政策 | 工程行為 |
|--------|--------|
| Bounded Retry | 限制同類問題的重試 |
| Root-Cause Fingerprint | 識別是否重複遇到同一問題 |
| Strategy Change | 同一方法失敗後更換修復策略 |
| Evidence Reuse | 重用仍然有效的驗證成果 |
| Rollback | 修復造成回歸時恢復版本 |
| Escalation | 超出能力或權限時阻斷 |
| Owner Gate | 涉及產品意圖變更時由人類決策 |

應沿用 AES 已有的預算、重試及權限治理，CNPGP 只補充遊戲領域的缺陷分類及驗證規則。

---

## 十三、這套引擎能否解決目前 AI Agent 自動化遊戲製作的技術難題？

### 13.1 可以直接改善的問題

| 現有痛點 | CNPGP 對應機制 |
|--------|--------|
| Agent 每次重新研究工具 | Stack＋Capability Registry |
| Agent 任意選擇不同技術 | Production Profile |
| GDD 與實作不一致 | Product Contract |
| 生成模型後不知道外觀 | Asset Observatory |
| 遊戲畫面漂亮但不能玩 | Interaction Oracle |
| 遊戲能玩但品質粗糙 | Visual／Temporal Oracle |
| Agent 宣稱完成但無證據 | Evidence Contract |
| 修改功能破壞其他功能 | Active Specification＋Regression |
| 不知道缺陷在哪一層 | 結構化觀測及缺陷診斷 |
| 重複生成大量相同資產 | Generator Registry＋Cache |
| 修復小問題卻重做整款遊戲 | Impact-Driven JIT |
| 多 Agent 互相覆寫 | AES 權限與工作區治理 |
| 外部工具停止維護 | Provider Adapter |
| 無法重現遊戲資產 | Seed、版本、生成器契約 |

### 13.2 仍然沒有被完整解決的問題

| 技術難題 | 本次裁決 |
|--------|--------|
| AI 能否完全取代人類美術品味 | 未被證明 |
| AI 能否可靠評估所有遊戲是否好玩 | 未被證明 |
| AI 能否自主修復任意複雜缺陷 | 未被證明 |
| 任意遊戲 GDD 自動轉成完整正確契約 | 尚不成熟 |
| 多模態模型是否永遠能正確理解畫面 | 否 |
| 是否能保證商業遊戲品質 | 無此證據 |
| 是否能保證最低開發成本 | 無此證據 |

因此，CNPGP 的真正價值，是將目前開放式、難以控制的 AI 遊戲開發問題，轉換為**範圍明確、可觀測、可驗證、可局部修復的工程問題**。

這是實質的技術進步，但不應將架構設計本身誤認為已經解決全部自主開發難題。

---

## 十四、《口牙爭霸》應成為 CNPGP Engine 的首個 Reference Implementation

不建議先花數個月建立一套通用 AI 遊戲引擎，再開始製作《口牙爭霸》。

這會產生過度工程化的風險。

更好的方式是：

**以《口牙爭霸》作為 CNPGP Engine 的首個真實生產專案，在遊戲開發過程中同步累積及抽取可重用的引擎能力。**

這種方式符合 Product-Driven Platform Engineering 的思想。

```svg
<svg viewBox="0 0 340 180" width="100%" xmlns="http://www.w3.org/2000/svg"><rect x="8" y="10" width="152" height="49" rx="8" fill="#527fb5" fill-opacity=".12" stroke="#527fb5" /><rect x="180" y="10" width="152" height="49" rx="8" fill="#429987" fill-opacity=".12" stroke="#429987" /><g text-anchor="middle" fill="currentColor"><text x="84" y="30" font-size="12" font-weight="600">CNPGP Engine</text><text x="84" y="45" font-size="10">通用生產能力</text><text x="256" y="30" font-size="12" font-weight="600">《口牙爭霸》</text><text x="256" y="45" font-size="10">真實產品需求</text></g><path d="M84 59V78H256V59" fill="none" stroke="#527fb5" stroke-width="1.5" /><path d="M250 65L256 59L262 65" fill="none" stroke="#527fb5" stroke-width="1.5" /><text x="170" y="91" fill="currentColor" font-size="10" text-anchor="middle">提供生產能力</text><path d="M256 101V116H84V101" fill="none" stroke="#429987" stroke-width="1.5" /><path d="M78 107L84 101L90 107" fill="none" stroke="#429987" stroke-width="1.5" /><text x="170" y="132" fill="currentColor" font-size="10" text-anchor="middle">回饋真實需求與工程證據</text><rect x="40" y="145" width="260" height="29" rx="6" fill="none" stroke="currentColor" stroke-opacity=".25" /><text x="170" y="163" font-size="11" fill="currentColor" text-anchor="middle">遊戲產品與生產引擎同步演進</text></svg>
```

### 14.1 最佳開發階段

1. **P0 - CNPGP Foundation**
   
   建立最小 Skills-Plugin、Stack、Profile、工具契約及 AES 接合方式。
   
   不自研 Renderer，不建立第二套 Agent Runtime。
2. **P1 - Asset Observatory**
   
   建立程序化模型、材質、動畫、音訊的生成及可視化驗證工作台。
   
   人類與多模態 Agent 使用同一份實際生成結果。
3. **P2 - Saltline／RA2 技術驗證場景**
   
   建立高質感原創工業 RTS 戰場，驗證程序化幾何、材質、光影、音效及執行期生成。
4. **P3 - 毛羽聯邦角色生產**
   
   建立狐狸士兵、裝備、骨架、動畫、文明風格及角色變體。
   
   將生成、觀測、驗證、修復形成第一條完整閉環。
5. **P4 - Game Observatory**
   
   建立遊戲畫面、權威狀態、尋路、事件、動畫及玩家操作的同步觀測。
6. **P5 - Native E2E Vertical Slice**
   
   讓 Agent 自主完成《口牙爭霸》的第一個完整可玩流程，並交付遊玩及驗證證據。
7. **P6 - Production Engine Extraction**
   
   從真實遊戲生產過程中抽取已經證明有用的通用 Skills、生成器、契約及修復方法。

### 14.2 第一個完整閉環的驗收目標

第一個 POC 不應只是生成一隻狐狸，也不應只是展示漂亮的工業場景。

應要求 Agent 自主完成：

> 讀取角色契約 → 生成狐狸士兵 → 渲染多視角 → 檢查幾何及骨架 → 多模態美術審查 → 發現缺陷 → 修改生成器 → 重新生成 → 回歸驗證 → 接入 RTS 場景 → 實際遊玩 → 交付證據。

這才是真正驗證 CNPGP 的技術價值。

### 14.3 效率最大化的正式衡量方式

不應以生成程式碼行數、Agent 數量或自動化工具數量作為成功指標。

建議建立以下量化指標，與沒有 CNPGP 的原生 Coding Agent 開發流程進行比較。

| 指標 | 衡量目的 |
|--------|--------|
| Accepted Requirements / Token | 每單位 Token 的有效交付 |
| Time to Accepted Artifact | 從需求到驗收完成的時間 |
| First-Pass Acceptance | 首次生成即合格的比例 |
| False-Pass Rate | 宣稱完成但實際不合格的比例 |
| Human Intervention Count | 必須人工介入的次數 |
| Regression Rate | 修改造成既有功能失效的比例 |
| Generator Reuse Rate | 已有生成器的重用程度 |
| Repair Success Rate | 自主修復成功程度 |
| Evidence Coverage | 需求具備有效驗證證據的比例 |

其中最重要的不是 Agent 執行速度，而是**每單位成本能交付多少真正符合契約的遊戲成果**。

---

## 十五、專案檔案結構建議

建議 CNPGP 與《口牙爭霸》採取清楚的邏輯分層，初期可以同一儲存庫實作，不必立即拆分多個專案。

```text
CNPGP/
├── AGENTS.md
├── .agents/
│   └── skills/
│       ├── cnpgp-production/
│       ├── cnpgp-procedural-assets/
│       ├── cnpgp-observatory/
│       ├── cnpgp-game-runtime/
│       ├── cnpgp-playtest-oracle/
│       └── cnpgp-diagnose-repair/
│
├── contracts/
│   ├── schemas/
│   ├── production/
│   ├── asset/
│   ├── observation/
│   └── verification/
│
├── profiles/
│   └── cnpgp-production.json
│
├── stack/
│   ├── toolchain.lock.json
│   ├── capabilities.json
│   └── providers/
│
├── observatory/
│   ├── asset-viewer/
│   ├── material-viewer/
│   ├── animation-viewer/
│   ├── audio-inspector/
│   └── game-inspector/
│
├── generators/
│   ├── geometry/
│   ├── materials/
│   ├── characters/
│   ├── animation/
│   ├── world/
│   ├── audio/
│   └── vfx/
│
├── verification/
│   ├── adapters/
│   ├── scenarios/
│   └── regression/
│
└── reference-projects/
    └── kouya/
        ├── GDD/
        ├── profile/
        ├── style-contract/
        ├── src/
        └── tests/
```

這是建議的責任分層，不代表必須預先建立所有空資料夾及模組。

尤其不應在 CNPGP 中建立新的通用 Agent 控制平面，或將 AES、PA-ASES、CKRS 原始碼全部複製進來。

---

## 十六、工程風險與反證評估

為了客觀評估主人提出的構想，也必須考慮這套架構本身帶來的風險。

| 風險 | 嚴重程度 | 建議處理方式 |
|--------|--------|--------|
| 過度契約化 | 高 | 只契約化會影響整合與驗收的介面 |
| 重複建設 AES 能力 | 高 | 保留單一工程控制平面 |
| 大量外部工具互相衝突 | 高 | Provider Adapter、版本鎖定 |
| 多模態 Agent 誤判 | 高 | 多驗證器及獨立證據 |
| 自動修復無限循環 | 高 | 沿用 AES 預算及停止政策 |
| 為了通用性拖延遊戲 | 高 | 以《口牙爭霸》真實需求驅動 |
| 過度追求純代碼 | 中高 | 允許代碼生成烘焙及快取 |
| 視覺驗證成本過高 | 中高 | 按風險觸發、證據重用 |
| 工具授權不明 | 高 | 未獲批准不得重用程式碼 |
| Debug 資訊洩漏 | 高 | 開發觀測與正式遊戲隔離 |

最大的風險不是技術選型錯誤，而是將 CNPGP 建設成另一個龐大、複雜、需要大量維護的 Agent Framework。

**契約整合型引擎應減少複雜度，而不是把所有外部工具的複雜度集中到自己身上。**

---

## 十七、最終鑑定評估

以下為本次基於技術架構、外部研究及專案需求的定性工程評估。

表示建議採用優先度及當前工程適配度，不代表實測成功率。

| 研究目標 | 最終裁決 |
|--------|--------|
| 是否採用混血架構？ | **GO** |
| 是否保留全代碼為主要生產方向？ | **GO** |
| 是否建立 Asset Observatory？ | **GO，核心能力** |
| 是否建立 Game Observatory？ | **GO，核心能力** |
| 是否整合多模態 Agent？ | **GO，核心能力** |
| 是否建立 CNPGP Engine？ | **GO** |
| 是否採用契約整合型架構？ | **GO** |
| 是否最大化重用外部工具？ | **GO** |
| 是否與 AES 結合？ | **GO，依既有授權及宿主治理** |
| 是否自研傳統遊戲引擎？ | **NO-GO** |
| 是否建立第二套 Agent Runtime？ | **NO-GO** |
| 是否先完成通用引擎才製作遊戲？ | **NO-GO** |
| 是否宣稱已解決全部 AI 遊戲自主開發難題？ | **NO-GO** |

---

## 十八、研究來源、時間範圍與限制

本次主要近期研究來源：

| 來源 | 時間 | 證據用途 |
|--------|--------|--------|
| [meowsolo.com](https://www.meowsolo.com/blog/saltline-threejs-fps-procedural-assets?utm_source=chatgpt.com) | 2026/11 | 程序化資產生成 |
| [dliangthinks.me](https://www.dliangthinks.me/technology/saltline/?utm_source=chatgpt.com) | 2026/12 | 代碼重用及關卡擴展 |
| [arxiv.org](https://arxiv.org/abs/2611.33457?utm_source=chatgpt.com) | 2026/11/24 | 遊玩回饋及品質演進 |
| [arxiv.org](https://arxiv.org/abs/2612.28293?utm_source=chatgpt.com) | 2026/12/17 | 持續需求及多模態驗證 |
| [github.com](https://github.com/YeyingLab/GameCrafter?utm_source=chatgpt.com) | 當前公開版本 | 契約整合及觀測 |
| [github.com](https://github.com/Bulugulu/game-qa?utm_source=chatgpt.com) | 當前公開版本 | 自主遊戲 QA |
| [github.com](https://github.com/waynchi/gamedevbench?utm_source=chatgpt.com) | 2026 研究及更新結果 | 多模態工程評估 |
| [arxiv.org](https://arxiv.org/abs/2609.39564?utm_source=chatgpt.com) | 2026/09，歷史對照 | GDD 契約化 |
| [arxiv.org](https://arxiv.org/abs/2606.17861?utm_source=chatgpt.com) | 2026/06，歷史對照 | E2E 遊戲生成評估 |

**CKRS 研究狀態：LIMITED。**

本次已實際讀取 CKRS Research 與 Technical Investigation Skills，使用網路搜尋工具檢索近期研究及 GitHub 公開技術資料，並重新查閱《口牙爭霸》GDD 的相關技術規格。

但仍有以下限制：

- 當前環境未找到可執行的 CKRS CLI，未完成其正式 DAG、Evidence Verify、Challenge 及 Manifest Audit。
- 未獨立重現所有外部研究的實驗結果，也未安裝或執行所有外部工具。
- 部分 GitHub 專案未取得精確首次發布日期，因此未將其冒充為 11 月後首次發布的新工具。
- Saltline 後台的完整可視化命令尚未獨立確認。
- 影片來源主要來自研究專案展示及 Saltline 公開遊玩紀錄，未逐一觀看及審計完整開發過程。
- 本報告提出的 CNPGP Engine、Asset Observatory、Game Observatory 及契約分類，屬於候選工程設計，尚未實作。
- 《口牙爭霸》現行 GDD 仍明列 Blender Python、GLB、Three.js、WebGL2、離線及零執行期 LLM 等技術方向。本報告沒有修改正式規格，也沒有替主人批准技術變更。

以上限制不妨礙提出架構選型的 GO 裁決，但不支持將候選引擎標示為已完成、已驗證或已達量產成熟度。

---

## 十九、最終戰略建議

主人目前的構想，實際上已經超越上一回合的 AI Asset Factory。

原先的 AAF 主要解決：

**AI Agent 如何製作遊戲資產。**

CNPGP Engine 則進一步解決：

**AI Agent 如何在契約約束下，自主製作、觀測、理解、驗證、修復及交付完整遊戲。**

我建議將整體技術體系正式區分為五個層級。

## AES

通用 AI Agent 工程治理

## CNPGP Engine

契約整合型 AI 遊戲生產引擎

**AAF-CN**

代碼原生資產生產

**Observatory**

多模態觀測及驗證

## KY-GPP

《口牙爭霸》專屬生產 Skills、風格及契約

# 《口牙爭霸》

首個真實產品與 Reference Implementation

這套架構最有價值的地方，在於它不要求 AI 模仿人類使用傳統遊戲引擎的工作方式，而是直接針對 AI Agent 的能力、限制及工程痛點，重新組織整個遊戲生產環境。

**以代碼作為生產媒介，以可視化作為觀測媒介，以契約作為裁決依據，以 Native E2E 作為執行方式。**

這是我認為 CNPGP 最值得正式確立的四大技術原則，也是目前最值得《口牙爭霸》優先投入的研發方向。

## Prompt:
2026/12/20 下午10:47:04

你必須掛載使用「[$ckrs](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式+對應工具鏈，再執行以下研究任務。\
\
任務目標：\
你必須整合前回合的「 鑑定、分析、評估、規劃 」，再進行以下項目的「研究分析 + 交叉比對 + 鑑定評估」：\
"
「如此一來，未來出現更成熟的程序化模型工具，不需要重新設計整個引擎。」→是否能夠讓**CNPGP Engine**  每次執行都留下紀錄跡證，並讓AES能夠整合這些跡證作為DOGFOOD，對**CNPGP Engine**持續進行升級修補，最終讓**CNPGP Engine**成為不只是薄契約的成熟「AI AGENT **CNPGP**技術遊戲製作引擎」?

以上這些項目，是否有高可落地性和高價值?\
目前外部是否有相關不須重複"自造&設計" 的現成可用輪子/開源/方案/方法論?\
你是否有符合用戶目前「設計原意、需求、痛點、目標、要求」，並符合目前外界最新「AI AGENT全自動化遊戲製作NATIVE E2E 」實務做法共識的最佳規劃方案? 
"\
\
任務要求：\
\
任務要求：

你必須針對以上項目，進行網路搜索"2026年11月1日"以後的最新資料，搜索相關主題的「技術社群論壇(例如：GitHub 、ARXIV)、網站、影片、教學、專欄、部落格、專業研究」，並對「搜索資料」、「用戶原意、需求、痛點、要求、目標」、「本篇對話上傳的全部相關資料」進行「研究分析+交叉比對」，再對任務目標進行符合「技術社群成熟技術者共識、不自己重複造外部現有可用輪子」的評估 / 鑑定 / 規劃。

最後你必須直接以文字提出完整報告。\
\
你必須針對任務目標，對全部相關資料進行「研究分析+交叉比對」，再進行客觀公正、不帶預設立場的鑑定、評估、高信心度裁決，不可用"如果、可能、須測試"的角度回答，最後以文字提出完整報告。

## Response:
2026/12/20 下午10:47:11 · gpt-6-2

> **⁨已搜尋⁩ ⁨⁨8⁩ 個網站⁩**
>
> 
>
> **搜尋文件關鍵字與 ckrs.py**
>
> 
>
> **搜尋文件關鍵字與 ckrs.py**
>
>
> **已執行工作**
>
> 
>
> **⁨已搜尋⁩ ⁨⁨5⁩ 個網站⁩**
>
> 
>
> 處理時間為 49s

# CNPGP Engine 持續自我演進與 DOGFOOD 工程體系研究報告

**研究主題：Evidence-Driven Self-Evolving Agentic Game Production Engine（證據驅動、自我演進型 AI Agent 遊戲生產引擎）**

研究基準：2026 年 12 月 20 日
最新資料搜尋範圍：2026 年 11 月 1 日以後
研究方法：CKRS Research ＋ Technical Investigation
承接架構：AES、CNPGP Engine、AAF-CN、Observatory、KY-GPP、《口牙爭霸》

## 一、核心裁決

**GO。建議將 DOGFOOD 證據驅動持續演進機制，正式納入 CNPGP Engine 的核心架構，而非等到遊戲引擎成熟後才追加。**

主人提出的方向，已經不只是讓 AI Agent 使用一套固定的遊戲生產工具，而是讓 AI Agent 在實際製作遊戲的過程中，持續改善自己所使用的遊戲生產工具。

這代表整個技術體系將具備兩條不同的閉環：

| 閉環 | 核心任務 | 改善對象 |
|--------|--------|--------|
| Game Production Loop | 自主製作、驗證、修復遊戲 | 《口牙爭霸》等遊戲產品 |
| Engine Evolution Loop | 分析生產跡證、改善工具及技能 | CNPGP Engine 本身 |

第一條閉環負責生產遊戲，第二條閉環負責改善生產能力。

這是從 AI 自動化工具集合，走向成熟 AI-Native 遊戲生產平台的重要架構轉變。

但有一項原則必須確立：

**CNPGP Engine 可以持續自主提出、實作及驗證升級方案，但不能無約束地修改自己的驗收標準、權限及正式發布版本。**

否則，自我演進很容易退化為自我修改、自我評分、自我批准，反而破壞整個工程體系的可信度。

## 二、2026 年 11 月以後的最新研究：Agent 正在從一次性執行走向經驗累積

本次研究發現，主人提出的構想，與近期 AI Agent 研究中的幾個重要方向高度一致。

這些研究不再只追求模型本身的能力提升，而是讓模型在不重新訓練權重的情況下，透過真實任務的執行經驗，改善 Skills、工具、程式碼、Harness 及工作方法。

### 2.1 Verified Experience and Shared Skills - 2026 年 12 月 4 日

**研究：Verified Experience and Shared Skills for Safe, Speedy, Self-Evolving Coding Agents**

[arxiv.org](https://arxiv.org/abs/2612.07455?utm_source=chatgpt.com)

這項研究提出開源 Coding Harness「S-Code」的自我演進層。

其核心方法包括：

- 從真實失敗及成功修復中提取可重用經驗。
- 以修復前失敗、修復後通過的證據作為經驗來源。
- 經過批准才將經驗提供給後續任務。
- Skills 由其他評估者驗證後才進行共享。

其重點是讓 Agent 累積經過驗證的程序性知識，而不是無限制地累積對話記憶。\[[Verified Experience and Shared Skills for Safe, Speedy, Self-Evolving Coding Agents](https://arxiv.cnoctave.top/pdf/2612.07455?utm_source=chatgpt.com#page=1)\]

**對 CNPGP 的工程價值：極高。**

例如，Agent 曾經成功修復程序化狐狸士兵的骨架穿模問題，後續製作兔子士兵時，就可以重用經過驗證的修復方法，而不必重新研究相同問題。

---

### 2.2 Learning by Doing - 2026 年 11 月 1 日

**研究：Learning by Doing: Autonomously Compiling and Curating Agent Skills from Verified Traces**

[arxiv.org](https://arxiv.org/abs/2611.01386?utm_source=chatgpt.com)

Zep AI 提出的研究，與主人要求的「每次執行留下跡證，再將跡證轉換為 Skills 升級」尤其接近。

其方法包含：

| 研究機制 | 對應 CNPGP |
|--------|--------|
| Verified Traces | 真實執行跡證 |
| Ordered Events | 有順序的工具與操作事件 |
| Verification Strength | 證據可信度 |
| Reflector | 跡證分析及經驗提取 |
| Curator | 經驗審核及整合 |
| Versioned Skills | 可版本化的 Skills |
| Admission Control | 新經驗正式採用門禁 |

這項研究特別強調，每項 Skill 的知識都應有可追溯的支持事件，而不是讓 Agent 自行編造經驗。\[[Learning by Doing: Autonomously Compiling and Curating Agent Skills from Verified Traces](https://arxiv.cnoctave.top/pdf/2611.01386?utm_source=chatgpt.com#page=1)\]

這直接支持 CNPGP 的 DOGFOOD 架構。

---

### 2.3 When Agent Skills Go Stale - 2026 年 11 月 17 日

**研究：When Agent Skills Go Stale: Runtime Behavior and Selective Maintenance in Evolving Environments**

[arxiv.org](https://arxiv.org/abs/2611.22525?utm_source=chatgpt.com)

這項由 USC 與 AWS Agentic AI 相關研究人員提出的研究，是本次最重要的反證之一。

它指出：過去有效的 Skills，會隨著工具、環境及任務變化而失效。

過時 Skill 造成的任務表現下降

# 超過 10 pp

部分情境的執行成本增加

# 接近 40%

這些是該研究特定實驗環境的結果，不是 CNPGP 的實測數據。\[[When Agent Skills Go Stale: Runtime Behavior and Selective Maintenance in Evolving Environments](https://borowiecki.dev/pdf/2611.22525?utm_source=chatgpt.com#page=1)\]

它證明了另一個重要方向：

**CNPGP 不只需要 Skill Growth（技能成長），還需要 Skill Maintenance（技能維護）、Skill Invalidation（技能失效判定）及 Skill Retirement（技能淘汰）。**

成熟的引擎不是 Skills 越來越多，而是有效能力越來越強、過時能力越來越少。

---

### 2.4 ELITE：Evaluation-Free Recursive Self-Improvement - 2026 年 11 月 16 日

[arxiv.org](https://arxiv.org/abs/2611.21056?utm_source=chatgpt.com)

這項研究探索 Coding Agent 自我改善時，如何減少大量候選方案反覆評估的成本。

其方法不是單純讓多個 Agent 各自修改，然後只挑出分數最高的一個，而是分析不同候選方案的互補性、重複性及衝突，再整合為新的版本。

## SWE-bench Pro 研究結果

論文報告 ELITE 的演進階段不使用下游任務評估，並在其實驗設定中降低演進耗時；最終成果仍有 benchmark 評估。

\[[Evaluation-Free Recursive Self-Improvement for Coding Agents](https://arxiv.org/abs/2611.21056?utm_source=chatgpt.com)\]

對 CNPGP 的啟示是：

可以先用低成本的結構驗證及相容性檢查淘汰不合格的升級方案，再將有價值的候選送入完整遊戲驗收。

但不應照搬「免下游評估」作為正式遊戲引擎發布政策，因為遊戲的美術、手感及效能不能僅靠程式結構確認。

---

### 2.5 GameEvoBench 與 Play2Evolve：遊戲領域的直接支持證據

| 研究 | 發布日期 | 對 CNPGP 的價值 |
|--------|--------|--------|
| [arxiv.org](https://arxiv.org/abs/2612.28293?utm_source=chatgpt.com) | 2026/12/17 | 持續需求演進、有效規格、遊戲回歸 |
| [arxiv.org](https://arxiv.org/abs/2611.33457?utm_source=chatgpt.com) | 2026/11/24 | 實際遊玩、診斷、修復及品質演進 |

GameEvoBench 針對 360 項多階段遊戲工程任務，驗證每個版本是否仍然符合全部有效需求。

Play2Evolve 則將實際遊玩及品質回饋用於遊戲的持續改良。\[[GameEvoBench: Evaluating Multimodal Coding Agents under Evolving Game Requirements](https://arcxiv.org/abs/2612.28293?utm_source=chatgpt.com); [Playfulness as Feedback for Agentic Game Development](https://scixplorer.org/abs/2026arXiv261133457M/abstract?ads_compat=1&fromADS=true&utm_source=chatgpt.com)\]

兩者支持 CNPGP 的遊戲生產閉環，但並沒有直接證明 CNPGP 的引擎自我演進閉環已經成立。

後者需要結合前述 Verified Experience、Skill Maintenance、Coding Harness Evolution 等技術。

---

## 三、重要反證：自我演進不等於自動變強

本次另外納入一項早於指定期間、但與本案高度相關的反證研究。

**How Do Coding-Agent Harnesses Self-Evolve? An Empirical Study of Retrospective Adaptation**

[arxiv.org](https://arxiv.org/abs/2610.34938?utm_source=chatgpt.com)｜2026/10/26

研究人員讓 Coding Agent 回顧自己的工作過程，提出 Harness 改善方案。

改善提案

# 125

實際實作

# 24

後續任務評估

# 12

在七項實際遇到目標問題的評估中，只有兩項完全消除目標問題、一項減少發生次數，其餘四項沒有改善；部分修改甚至增加了其他工作。\[[How Do Coding-Agent Harnesses Self-Evolve? An Empirical Study of Retrospective Adaptation](https://arxiv.org/abs/2610.34938?utm_source=chatgpt.com)\]

這是非常重要的工程警告。

不能設計成：

```text
每次執行 → Agent 反思 → 修改 Skill → 自動發布
```

而應設計成：

```text
每次執行 → 保留跡證
        → 分析真實問題
        → 提出候選改善
        → 獨立驗證改善效果
        → 通過門禁才正式採用
        → 持續監控後續成效
```

**不是每次執行都必須升級，但每次執行都應有能力為未來升級提供證據。**

這是本次最重要的設計裁決之一。

## 四、與《口牙爭霸》現有全部專案文件的交叉比對

本次重新檢索了專案資料夾內五份文件的相關工程規格及歷史討論。

| 專案文件 | 與本次研究相關的既有要求 | 對 CNPGP DOGFOOD 的影響 |
|--------|--------|--------|
| 《口牙爭霸\_GDD》 | FAIL-CLOSED、版本一致、證據驗收、代碼優先 | 自我演進不得繞過正式門禁 |
| 《口牙爭霸\_核心玩法規格書》 | 權威遊戲狀態、可重播、雙來源證據、合法資產 | 保留獨立遊戲規則驗證器 |
| 《口牙爭霸\_AI遊戲製作\_藍圖》 | Codex、程序化資產、垂直切片、禁止虛構驗收 | 直接接入真實生產跡證 |
| 《口牙爭霸\_討論》 | 高品質、低重複造輪子、持續設計收斂 | 從真實需求累積生產能力 |
| 《口牙爭霸\_GCS討論》 | 真實遊玩、回歸驗證、可觀測戰場 | 將玩家旅程納入 DOGFOOD |

### 4.1 重要規格定位

| 原始文件位置 | 既有規範 |
|--------|--------|
| GDD L21 | 版本、測試、責任人及證據一致才可 PASS |
| GDD L163 | 防止版本失真及重複造輪子 |
| GDD L523-533 | 表現層與權威狀態分離，Three.js／WebGL2 |
| AI 遊戲製作藍圖 L16-18 | Agent 不得自行編寫驗收成功事實，從垂直切片開始 |
| AI 遊戲製作藍圖 L118-121 | 不並行建立多套引擎，不以人氣或作者自述代替實測 |
| 核心玩法規格書 L8-17 | FAIL-CLOSED，區分規範、佐證及未驗證證據 |
| GCS 討論 L2400 | Vitest＋fast-check 規則回歸 |
| GCS 討論 L4033 | 以實際可玩原型取代持續增加設計概念 |

### 4.2 最重要的相容性裁決

CNPGP 的自我演進發生在**遊戲開發環境**，不是在正式遊戲執行環境。

這兩者必須明確區隔。

| 能力 | 開發環境 | 正式遊戲 |
|--------|--------|--------|
| Coding Agent | 使用 | 不存在 |
| 多模態 LLM | 使用 | 不存在 |
| CKRS 網路研究 | 使用 | 不存在 |
| DOGFOOD 跡證分析 | 使用 | 不存在 |
| Skills 自我演進 | 使用 | 不存在 |
| 程序化生成器 | 使用 | 使用 |
| 遊戲內自主副官 | 測試 | 非 LLM 運行 |
| 遊戲世界重播 | 使用 | 依產品規格使用 |
| 外部遙測服務 | 預設不使用 | 禁止 |

因此，這套自我演進機制並不要求修改《口牙爭霸》現行的零 Runtime LLM、零 WAN、本地遊戲及權威模擬規範。

---

## 五、這套技術在業界有哪些通用術語？

主人所描述的機制，其實是多個成熟工程方法與新興 Agent 技術的交集。

| 術語 | 中文概念 | 對應本案 |
|--------|--------|--------|
| Dogfooding | 自用自驗 | 使用 CNPGP 製作自己的遊戲 |
| Continuous Improvement | 持續改善 | 每輪生產後分析改善機會 |
| Agent Observability | Agent 可觀測性 | 記錄工具、事件、成果 |
| Trace-Driven Optimization | 跡證驅動優化 | 從真實執行紀錄找出瓶頸 |
| Self-Evolving Agent Harness | 自我演進 Agent 執行環境 | 改善 Skills、工具及配置 |
| Continual Skill Learning | 持續技能學習 | 累積可重用程序性知識 |
| Verified Experience | 已驗證經驗 | 只採用有成功證據的經驗 |
| Regression-Gated Evolution | 回歸門禁式演進 | 防止新版本破壞既有能力 |
| Reflective Optimization | 反思式優化 | 利用錯誤及評估結果改善 |
| Continuous Evaluation | 持續評估 | 每次重要版本變更重新驗收 |

建議 CNPGP 將這些方法整合為一個領域能力：

**Evidence-Driven Engine Evolution（EDEE）-- 證據驅動引擎演進。**

EDEE 是本報告提出的候選名稱，不是業界既有標準，也不建議將它另行開發成獨立的 Agent Framework。

---

## 六、CNPGP Engine 最終應具備雙閉環架構

## AES

單一 Agent 工程治理、權限、任務及發布控制平面

**Game Production Loop**

持續改善遊戲產品。

**Engine Evolution Loop**

持續改善遊戲生產能力。

---

兩條領域閉環共用 AES 的原生執行控制、預算及發布治理，不建立第二個 Scheduler。

### 6.1 第一條：遊戲生產閉環

```text
GDD / Product Contract
  → Agent Plan
  → Code-Native Production
  → Native Execution
  → Observatory
  → Multi-Oracle Verification
  → Diagnose / Repair
  → Accepted Game Artifact
```

### 6.2 第二條：引擎演進閉環

```text
Production Evidence
  → Failure / Efficiency Analysis
  → Improvement Proposal
  → CKRS External Research
  → Candidate Engine Patch
  → Independent Evaluation
  → Regression / Security Gate
  → Approved Engine Release
  → Next Game Production
```

第二條閉環應由 AES 既有的工程治理能力執行，而不是由 CNPGP 自行管理另一套 Agent 執行系統。

這也代表上一回合的「薄契約整合層」不是 CNPGP 永久的能力上限。

**應該保持薄的是控制層及外部工具接合層；應該持續變厚的是經過驗證的遊戲生產能力。**

---

## 七、DOGFOOD 跡證體系：每次執行究竟要留下什麼？

不建議只是保存完整對話、Terminal Log 或 Agent 的自我反思。

這些原始資料雖然有用，但不足以直接成為可信的工程知識。

建議建立四個不同層級的資料。

**L0 - Raw Execution Evidence**

工具執行、錯誤、截圖、影片、測試及效能原始資料

**L1 - Verified Execution Record**

綁定版本、任務、輸入、輸出及驗證結果的執行紀錄

**L2 - Verified Experience**

有證據支持的問題、根因、解決方法及適用條件

**L3 - Promoted Capability**

正式採用的 Skill、生成器、Adapter、測試或工具能力

原始跡證不等於經驗，經驗不等於正式能力。

這四層必須經過明確的晉升流程。

### 7.1 每次執行的必要紀錄

| 紀錄類別 | 必要內容 |
|--------|--------|
| Identity | Run ID、Task ID、AES Goal ID |
| Environment | OS、GPU、Runtime、模型及工具版本 |
| Input | GDD 版本、契約、生成參數、Seed |
| Skill | 使用的 Skill 名稱及版本 |
| Tool | Provider、命令、輸入輸出 |
| Source | Git Commit、生成器版本、依賴鎖檔 |
| Execution | 開始、結束、退出狀態、重試 |
| Artifact | 模型、材質、程式碼及生成結果 |
| Observation | 截圖、影片、音訊、結構化狀態 |
| Verification | Oracle、測試及驗收結果 |
| Cost | Token、時間、CPU、GPU、記憶體 |
| Repair | 缺陷、修復差異及回歸結果 |
| Outcome | PASS、FAIL、BLOCKED、MISSING |

無法從宿主取得的 Token、模型內部資訊或工具事件，必須標記為 `null` 或 `UNAVAILABLE`，不得由 Agent 推測填入。

### 7.2 不應每次都保存全部大型資料

每次執行留下跡證，不代表每次都錄製數十分鐘影片、保存全部 GPU 資源及完整模型上下文。

建議採用分級保留政策：

| 跡證類型 | 保留政策 |
|--------|--------|
| 執行摘要及版本 | 每次保留 |
| 工具輸入輸出摘要 | 每次保留 |
| 測試結果 | 每次保留 |
| 關鍵驗收截圖 | 每次重要驗收保留 |
| 完整瀏覽器 Trace | 失敗、重試及重要驗收 |
| 完整遊戲影片 | 玩家旅程、動畫及品質驗收 |
| GPU Profile | 效能問題或版本比較 |
| 原始大型生成資產 | 依內容雜湊去重 |
| 已晉升經驗及回歸案例 | 長期保留 |

Playwright 官方文件也明確指出，對所有測試完整開啟 Trace 會增加效能成本，因此提供首次重試、失敗保留等不同策略。\[[Trace viewer](https://playwright.dev/docs/trace-viewer?utm_source=chatgpt.com)\]

這與主人要求的效率最大化一致。

---

## 八、現有可用輪子：哪些不應自行研發？

本次建議將外界現成工具分為八個能力領域。

### 8.1 Agent 跡證及可觀測性

| 現成輪子 | 能力 | 建議 |
|--------|--------|--------|
| [opentelemetry.io](https://opentelemetry.io/?utm_source=chatgpt.com) | 標準化 Trace、Span、Metric | 重用資料語義 |
| [github.com](https://github.com/open-telemetry/weaver?utm_source=chatgpt.com) | 遙測語義規格及驗證 | 重用驗證方法 |
| Codex Native | 原生執行事件及工作紀錄 | 優先使用 |
| AES | 既有任務、權限及執行跡證 | 作為主要工程來源 |
| [github.com](https://github.com/langfuse/langfuse?utm_source=chatgpt.com) | Agent Trace、評估及觀測 | 後期選用 |
| [github.com](https://github.com/Arize-ai/phoenix?utm_source=chatgpt.com) | LLM Trace、分析及評估 | 後期選用 |

OpenTelemetry 的 GenAI 語義規格已提供模型呼叫、Agent 操作、工具執行及 Token 等標準化欄位。

近期官方技術文章也展示了利用 Agent Harness 及 Weaver 改善遙測整合的方法，同時指出：模型審查不能代替機械式規格驗證，封閉宿主沒有暴露的資料也不能靠研究補回。\[[Inside the LLM Call: GenAI Observability with OpenTelemetry](https://opentelemetry.io/blog/2026/genai-observability/?trk=article-ssr-frontend-pulse_x-social-details_comments-action_comment-text&utm_source=chatgpt.com); [Building an Agent Harness for OTel Instrumentation with GenAI Semantic Conventions and Weaver](https://opentelemetry.io/blog/2026/agent-harness-genai-instrumentation/?utm_source=chatgpt.com)\]

**裁決：不自研通用 Agent Observability Framework。**

CNPGP 首版只需要重用宿主紀錄，補充遊戲領域的事件及證據關聯。

不必立即部署 Langfuse、Phoenix、OpenTelemetry Collector 等完整服務。

### 8.2 遊戲實際執行跡證

| 現成輪子 | 能力 |
|--------|--------|
| [playwright.dev](https://playwright.dev/docs/trace-viewer?utm_source=chatgpt.com) | 操作時間軸、畫面、錯誤及網路紀錄 |
| [playwright.dev](https://playwright.dev/agent-cli/commands/tracing?utm_source=chatgpt.com) | Coding Agent 可直接執行的 Trace 命令 |
| [playwright.dev](https://playwright.dev/mcp/tools/tracing?utm_source=chatgpt.com) | Agent 瀏覽器觀測能力 |
| [github.com](https://github.com/vitest-dev/vitest?utm_source=chatgpt.com) | 程式及規則測試 |
| [github.com](https://github.com/dubzzz/fast-check?utm_source=chatgpt.com) | 性質測試及反例縮減 |
| [github.com](https://github.com/BabylonJS/Spector.js?utm_source=chatgpt.com) | WebGL Frame 及渲染診斷 |
| [chromedevtools.github.io](https://chromedevtools.github.io/devtools-protocol/?utm_source=chatgpt.com) | 瀏覽器效能及執行資訊 |

Playwright 已經能夠記錄操作前後的畫面、DOM、Console、Network、程式碼位置及執行時間，並提供現成可視化介面。\[[Trace viewer](https://playwright.dev/docs/trace-viewer?utm_source=chatgpt.com); [Tracing](https://playwright.dev/mcp/tools/tracing?utm_source=chatgpt.com); [Tracing](https://playwright.dev/agent-cli/commands/tracing?utm_source=chatgpt.com)\]

因此，不需要重新開發一套通用瀏覽器 Trace Viewer。

CNPGP 真正需要新增的是 Three.js Canvas、遊戲模擬狀態、程序化資產及玩家旅程之間的同步關聯。

### 8.3 Skills 經驗提取及持續演進

| 現有研究／工具 | 建議重用內容 |
|--------|--------|
| S-Code | Verified Experience、獨立 Skills 審查 |
| Zep Agent Skills | Trace-to-Skill、Reflector／Curator |
| ELITE | 候選改善的互補性及衝突分析 |
| SkillCompiler | 將穩定程序轉成可執行程式 |
| AgentEvolver | 可版本化的能力生命週期 |
| Agent Skills Standard | Skills 封裝及載入格式 |

其中 SkillCompiler 與 AgentEvolver 屬於 2026 年 10 月的歷史補充研究，不列入 11 月後的新研究成果。

SkillCompiler 尤其值得吸收：將已經明確、穩定、可驗證的程序，從反覆依賴 LLM 解讀的文字，轉成可直接執行的程式。\[[Compile Away Uncertainty: Self-Evolving Agent Skills via Programmatic Compilation](https://arxiv.org/abs/2610.39508?utm_source=chatgpt.com); [AgentEvolver: System-Wide Self-Evolution Through Task Execution](https://arxiv.org/abs/2610.11613?utm_source=chatgpt.com)\]

這與 CNPGP 的 Code-Native 原則高度一致。

### 8.4 自動化反思及候選優化

最值得研究的現成輪子之一是：

**GEPA - Genetic-Pareto Reflective Optimization**

[github.com](https://github.com/gepa-ai/gepa?utm_source=chatgpt.com)

GEPA 已經提供：

- 從執行跡證及錯誤資訊提取改善方向。
- 產生候選修改。
- 使用不同任務進行評估。
- 保留在不同目標上有優勢的候選。
- 透過 Adapter 接入既有系統。

其 `optimize_anything` 介面可應用於文字、程式碼及其他可評估的組件。\[[GitHub - gepa-ai/gepa: Optimize prompts, code, and more with AI-powered Reflective Optimization](https://github.com/gepa-ai/gepa?utm_source=chatgpt.com); [gepa/docs/docs/guides/index.md at main · gepa-ai/gepa](https://github.com/gepa-ai/gepa/blob/main/docs/docs/guides/index.md?utm_source=chatgpt.com)\]

但我不建議直接將 GEPA 設定為 CNPGP 的第二個全域 Agent 控制器。

最適合的定位是：由 AES 在限定預算及明確驗收契約下，選擇性調用 GEPA 優化特定 Skill、Prompt、生成器參數或工具配置。

### 8.5 外部工具更新及依賴治理

| 現成輪子 | 用途 |
|--------|--------|
| [github.com](https://github.com/renovatebot/renovate?utm_source=chatgpt.com) | 自動發現依賴更新及建立候選 PR |
| [github.com](https://github.com/dependabot?utm_source=chatgpt.com) | 依賴及安全更新 |
| [github.com](https://github.com/google/osv-scanner?utm_source=chatgpt.com) | 已知依賴漏洞檢查 |
| [cyclonedx.org](https://cyclonedx.org/?utm_source=chatgpt.com) | SBOM 軟體物料清單 |
| [slsa.dev](https://slsa.dev/?utm_source=chatgpt.com) | 軟體供應鏈及建置來源證明 |
| Git／Git Worktree | 候選分支、版本差異及回滾 |

Renovate 已提供 Dependency Dashboard 及更新批准工作流。\[[Dependency Dashboard](https://docs.renovatebot.com/key-concepts/dashboard/?utm_source=chatgpt.com)\]

因此，CNPGP 不需要自行研發通用套件更新機器人。

需要自建的是**遊戲領域 Provider 替換契約及比較驗收規則**。

### 8.6 遊戲領域生產與演進

| 外部資源 | 重用方向 |
|--------|--------|
| Saltline | 代碼原生程序化生產 |
| GameEvoBench | 有效需求與版本回歸 |
| Play2Evolve | 遊玩驅動的品質改善 |
| GameCrafter | 結構化觀測及影響分析 |
| GameDevBench | 多模態遊戲工程評估 |
| GeoMeshy | Models as Code |
| Three.js Game Skills | 既有遊戲製作知識 |
| GameFactory-3A | 遊戲生產技能及工具整合 |

其中部分為前回合已研究的候選，並非本次全部重新安裝及審計過的工具。

### 8.7 工具採用優先度

P0

**立即納入基礎設計**

AES Native Evidence、Git、Playwright Trace、Vitest、fast-check、JSON Schema、依賴鎖檔。

---

P1

**優先吸收方法及接合**

Verified Experience、Trace-to-Skill、OpenTelemetry 語義、Renovate、OSV-Scanner。

---

P2

**特定問題觸發使用**

GEPA、Weaver、Spector.js、候選 Provider 比較。

---

P3

**規模擴大後才引入**

Langfuse、Phoenix、集中式觀測服務、大規模經驗檢索及優化平台。

這是候選採用順序，而非已完成授權、安全及相容性驗證的依賴清單。

---

## 九、CNPGP 如何將 DOGFOOD 轉化為真正成熟的引擎能力？

這是本次研究最重要的部分。

主人希望 CNPGP 最終不只是薄契約，而是一套真正成熟的 AI Agent 遊戲生產引擎。

我認為最佳方法是建立 **Capability Promotion Pipeline（能力晉升流程）**。

1. **Observed - 已觀察**
   
   真實生產中出現某項成功經驗、失敗或效率瓶頸。
2. **Verified - 已驗證**
   
   確認問題、修復結果及適用環境，排除虛構經驗。
3. **Documented - 已知識化**
   
   將經驗整理成有證據定位、適用條件及限制的知識。
4. **Skillized - 技能化**
   
   將可重用的操作方法整合到既有 Skill。
5. **Compiled - 程式化**
   
   將穩定且可機械執行的部分轉成 CLI、Generator、Validator 或 Adapter。
6. **Qualified - 能力驗收**
   
   通過獨立回歸、跨任務及相容性驗證。
7. **Promoted - 正式晉升**
   
   成為 CNPGP 正式版本的一部分。
8. **Maintained - 持續維護**
   
   後續執行監控效果，必要時修訂、停用或淘汰。

### 9.1 從 Skill 逐步成長為真正的程式化引擎

以程序化動物士兵的骨架為例：

| 成長階段 | CNPGP 累積的能力 |
|--------|--------|
| 第一次製作 | Agent 自行研究如何建立骨架 |
| 經驗累積 | 保存骨架生成及修復經驗 |
| Skill 化 | 建立動物骨架生成指引 |
| 程式化 | 建立通用骨架生成函式 |
| 驗證化 | 建立骨架、關節及權重 Validator |
| 模組化 | 建立可重用的動物角色生成模組 |
| 產品化 | 支援多種文明、動物及裝備變體 |

最後 Agent 不必每次重新撰寫完整骨架生成程式，只需要調用成熟的引擎能力。

這才是真正的能力累積，而不是單純增加 SKILL.md 的文字長度。

### 9.2 成熟 CNPGP 的能力結構

候選架構的演進方向，非實際完成比例

### 初期 CNPGP

Skills

契約

程式

### 成熟 CNPGP

Skills

契約

已驗證的可執行能力

---

演進原則：將反覆需要 Agent 推理的穩定工作，逐步轉化為可直接執行、可測試、可重用的程式能力。

這就是 CNPGP 從薄契約成長為成熟遊戲生產引擎的主要技術路線。

---

## 十、如何自主發現及替換更成熟的外部工具？

主人最初提出的問題是：未來出現更成熟的程序化模型工具時，能否不重新設計整個引擎？

答案是：**可以透過 Provider 契約、候選比較及受控晉升機制達成。**

但不能讓 Agent 看到 GitHub 上出現新工具，就立即替換正式依賴。

### 10.1 Provider Evolution Lifecycle

### 10.2 候選工具比較應以實際遊戲需求為基準

例如，未來出現一個更成熟的程序化模型生成工具。

CNPGP 不應只比較 GitHub Stars、作者展示圖或生成速度，而應使用固定工作負載：

| 比較工作負載 | 驗收內容 |
|--------|--------|
| 工業建築 | 幾何、材質、視覺及生成時間 |
| 裝甲載具 | 複雜幾何、活動部件、LOD |
| 狐狸士兵 | 角色比例、骨架、裝備及動畫 |
| RTS 大量單位 | FPS、記憶體、Draw Calls |
| 生成器重播 | 相同參數的可重建性 |
| 遊戲接合 | 不破壞碰撞、尋路及玩法 |
| 工具治理 | 授權、安全、離線及版本鎖定 |

只有符合硬性契約，且相較現行工具具有可證明的整體價值，才晉升為新的正式 Provider。

---

## 十一、AES 應如何治理 CNPGP 的自我演進？

根據前回合對 AES v0.5.0 的研究，AES 已有 Native Agent 工程控制、任務規劃、權限、證據、驗收及有限修復循環等設計。

因此，CNPGP 不應重複建立這些通用能力。

| 工作 | 責任歸屬 |
|--------|--------|
| 收集遊戲生成跡證 | CNPGP |
| 收集遊戲實機驗證跡證 | CNPGP Observatory |
| 任務及工具執行治理 | AES |
| 分析工程問題 | AES＋CNPGP 領域 Skill |
| 研究外界新技術 | CKRS |
| 產生改善提案 | AES Native Agent |
| 實作候選修補 | AES 管理的 Coding Agent |
| 驗證遊戲領域能力 | CNPGP Oracle |
| 工程驗收及發布門禁 | AES／PA-ASES |
| 正式產品及權限批准 | Owner |

### 11.1 不應修改 AES 核心來容納所有遊戲能力

建議維持以下關係：

```text
AES
├── 通用工程治理
├── Native Agent 執行
├── 通用 DOGFOOD / 改善治理
│
└── CNPGP Domain Integration
    ├── 遊戲生產 Skills
    ├── 遊戲生成器
    ├── 遊戲 Provider Stack
    ├── 遊戲 Production Profile
    ├── 遊戲 Observatory
    └── 遊戲領域 DOGFOOD Evidence
```

CNPGP 的跡證透過既有 AES 任務及證據契約進行關聯。

本次未重新取得 AES 最新原始碼及 DOGFOOD Schema，因此以上是建議的責任分配，不是宣稱 AES 已有完全相符的現成 API。

---

## 十二、最佳 Skills-Plugin、Stack、Profile 升級規劃

### 12.1 Skills-Plugin

上一回合提出的六個核心 Skills，建議增加一個領域演進 Skill。

| Skill | 核心能力 |
|--------|--------|
| `cnpgp-production` | 生產契約及 AES 接合 |
| `cnpgp-procedural-assets` | 程序化資產生產 |
| `cnpgp-observatory` | 多模態及結構化觀測 |
| `cnpgp-game-runtime` | 遊戲 Runtime 及玩法整合 |
| `cnpgp-playtest-oracle` | 遊玩及獨立驗證 |
| `cnpgp-diagnose-repair` | 缺陷定位及修復 |
| `cnpgp-capability-evolution` | 經驗提取、能力晉升及淘汰 |

第七個 Skill 不負責建立第二套 Agent 控制流程。

它只提供遊戲領域的演進方法、證據要求、能力分類及驗收規則。

### 12.2 Stack

| 技術層 | 建議選型 |
|--------|--------|
| Agent Control | AES／Codex Native |
| Research | CKRS |
| Engineering Assurance | PA-ASES |
| Game Production | CNPGP |
| Game Runtime | TypeScript／Three.js／WebGL2 |
| Asset Production | AAF-CN |
| Visual Observation | Asset／Game Observatory |
| Execution Trace | Native Events／Playwright |
| Telemetry Schema | OpenTelemetry-compatible |
| Evidence Storage | Local JSONL＋內容雜湊檔案 |
| Experience Index | Git＋本地索引 |
| Evaluation | Vitest／fast-check／Playwright |
| Reflective Optimization | GEPA，按需 |
| Dependency Evolution | Renovate／OSV |
| Version Control | Git／Worktree |

首版不需要向量資料庫、雲端遙測平台或常駐自我演進服務。

### 12.3 Profile

以下是建議新增的領域演進配置：

```json
{
  "evolution": {
    "enabled": true,
    "controller": "AES",
    "executionMode": "native",
    "captureEveryRun": true,
    "autoPromote": false,
    "proposalPolicy": "evidence-driven",
    "experienceAdmission": "verified-only",
    "candidateIsolation": "git-worktree",
    "regressionRequired": true,
    "rollbackRequired": true,
    "oracleModification": "owner-gated"
  },
  "capabilityLifecycle": {
    "versioned": true,
    "sourceEvidenceRequired": true,
    "compatibilityRequired": true,
    "stalenessDetection": true,
    "retirementSupported": true
  },
  "providerEvolution": {
    "research": "CKRS",
    "dependencyDiscovery": "renovate",
    "licenseGate": true,
    "securityGate": true,
    "comparisonRequired": true
  }
}
```

這是 CNPGP 領域配置的候選設計，不是已通過 AES Schema 驗證的正式 Profile。

---

## 十三、DOGFOOD 實際運作情境模擬

以下使用《口牙爭霸》毛羽聯邦的狐狸士兵作為工程情境示例。

### 第一次遊戲生產

Agent 使用程序化幾何建立狐狸士兵，成功生成身體、軍裝、裝備及骨架，但在奔跑動畫中出現裝備穿模。

假想工程案例，非實際執行結果

**RUN-001：Fox Infantry**

(FAIL)

---

Geometry

PASS

Skeleton

PASS

Material

PASS

Animation Clearance

FAIL

RTS Visual Acceptance

PENDING

---

**DOGFOOD 跡證**

生成器版本、Seed、奔跑動畫影格、碰撞資料、骨架姿態及修復前畫面。

### 第二次：修復遊戲產品

Agent 分析跡證，確認問題位於裝備掛載與動畫姿態之間的相容性，修改生成器並重新驗證。

這個修復先解決《口牙爭霸》的產品問題。

### 第三次：分析引擎改善機會

AES 進一步判斷：這類問題不只是狐狸士兵特有問題，而是所有程序化動物角色都需要處理的裝備掛載驗證問題。

於是提出候選引擎改善：

```text
Improvement Proposal

問題：
程序化角色的裝備掛載缺少動態穿模檢查。

候選改善：
新增 Animation Clearance Validator。

適用範圍：
狐狸、兔子、熊及共用骨架角色。

證據：
RUN-001 的失敗及後續修復紀錄。

驗收：
原始失敗案例、正常角色、
其他體型角色及不同動畫回歸。
```

### 第四次：正式能力晉升

候選 Validator 通過獨立驗證後，成為 CNPGP 的正式能力。

下一次 Agent 製作兔子士兵時，就不必重新研究整個問題，而是直接使用已驗證的 Validator。

## 能力累積結果

**遊戲產品得到修復**

狐狸士兵動畫品質改善。

**引擎新增可重用能力**

動態裝備穿模驗證器。

**後續生產得到預防能力**

新角色可在早期發現同類缺陷。

示例中的成功結果為目標流程說明，不代表已完成上述實作。

這才是 DOGFOOD 最有價值的地方：不只修復當前缺陷，還將修復成果轉換為預防未來缺陷的引擎能力。

---

## 十四、如何防止 CNPGP 自我演進失控？

自我演進型 Agent 系統最危險的問題之一，是評估標準被自身修改。

例如 Agent 無法達到角色品質要求，於是自行降低品質門檻，再宣稱新版本效率提升。

這不是改善，而是破壞驗收契約。

### 14.1 必須建立不可自行放寬的工程不變量

| 不變量 | 強制政策 |
|--------|--------|
| GDD 產品意圖 | 不得自行變更 |
| 驗收 Oracle | 不得為通過測試而放寬 |
| 權限 | 不得自行擴張 |
| 正式發布 | 遵守既有批准政策 |
| 原始跡證 | 不得為美化成果而覆寫 |
| 失敗案例 | 不得任意刪除 |
| 依賴授權 | 不得繞過 |
| 遊戲 Runtime | 保持零 LLM、零 WAN |
| 資訊隔離 | 不得洩漏開發者全知狀態 |
| 演進預算 | 遵守 AES 限制 |

### 14.2 自主權分級

| 等級 | Agent 可自主進行的工作 |
|--------|--------|
| E0 | 跡證收集、統計及分析 |
| E1 | 提出改善建議 |
| E2 | 在隔離分支實作候選改善 |
| E3 | 自主執行獨立測試及回歸 |
| E4 | 在既有批准政策內晉升低風險能力 |
| E5 | 修改權威契約、權限或正式發布政策 |

建議初期採用 E0-E3，逐步將成熟、低風險、具機械式驗收的能力開放至 E4。

E5 不開放給 CNPGP 自行執行。

這些等級是本報告提出的治理分類，不是現成 AES 權限級別。

---

## 十五、CNPGP 自我演進是否具有高可落地性及高價值？

以下為基於現有工具、研究及架構相容性的定性工程評估。

技術項目

落地性

價值

工程適配度及建議優先度，非量化成功機率或實測評分。

整體裁決如下：

| 目標 | 裁決 |
|--------|--------|
| CNPGP 每次執行留下跡證 | **GO** |
| AES 使用跡證作為 DOGFOOD | **GO** |
| 自主提出及實作升級候選 | **GO** |
| 自動累積已驗證遊戲能力 | **GO** |
| 持續更新外部工具鏈 | **GO，受控晉升** |
| 將 Skills 逐步轉成可執行模組 | **GO，核心策略** |
| 成長為成熟遊戲生產引擎 | **GO，長期研發方向** |
| 每次執行都強制修改引擎 | **NO-GO** |
| 自行降低驗收標準 | **NO-GO** |
| 建立第二套 Agent Framework | **NO-GO** |
| 宣稱完全無人自我演進已解決 | **NO-GO** |

---

## 十六、最佳實作路線：從 DOGFOOD 開始，而非事後補建

建議將 CNPGP 的建設分成六個成熟階段。

1. **M0 - Instrumented Foundation**
   
   建立最小 Skills、Stack、Profile、契約及每次執行的跡證紀錄。
   
   \*\*完成標準：\*\*每次重要生產任務皆有可定位、可關聯的執行證據。
2. **M1 - Verified Production**
   
   完成 Asset Observatory、Game Observatory、Playtest 及多驗證器接合。
   
   \*\*完成標準：\*\*Agent 不只生成內容，也能證明內容符合契約。
3. **M2 - Evidence-Driven Repair**
   
   讓 AES 使用實際缺陷跡證完成候選修復及回歸。
   
   \*\*完成標準：\*\*真實失敗案例能形成可重現的修復證據。
4. **M3 - Verified Experience Accumulation**
   
   建立經驗提取、審查、Skill 更新及失效淘汰。
   
   \*\*完成標準：\*\*已驗證經驗能在其他相關任務中有效重用。
5. **M4 - Capability Compilation**
   
   將穩定的生成方法、診斷及驗證程序轉為可執行引擎模組。
   
   \*\*完成標準：\*\*減少重複 Agent 推理及重複程式生成。
6. **M5 - Governed Engine Evolution**
   
   完成 Provider 升級、跨任務評估、能力晉升及持續維護。
   
   \*\*完成標準：\*\*新版本具有可證明的改善，且不破壞既有合格能力。

不建議一開始就建立 M5 所需的全部基礎設施。

但 M0 的跡證契約必須從第一個真實遊戲生產任務就開始使用，否則早期最有價值的失敗及修復經驗會流失。

---

## 十七、如何衡量 CNPGP 是否真的越來越成熟？

應該建立一套固定的 CNPGP Benchmark Suite。

至少包含：

| Benchmark | 測量目標 |
|--------|--------|
| Procedural Geometry | 幾何生成及品質 |
| Procedural Material | 材質及風格一致性 |
| Character Production | 角色、骨架及動畫 |
| RTS World | 地形、建築及場景 |
| Autonomous RTS | 副官、軍團及戰鬥 |
| UI／UX | 玩家旅程及資訊呈現 |
| Performance | 大量單位、FPS、記憶體 |
| Repair | 缺陷診斷及修復 |
| Provider Migration | 工具替換及相容性 |
| E2E Production | 完整可玩垂直切片 |

### 17.1 比較基準

至少保留三個不同的對照組：

| 對照組 | 執行方式 |
|--------|--------|
| A | Native Codex |
| B | Native Codex＋AES |
| C | Native Codex＋AES＋CNPGP |

這樣才能分辨 AES 通用工程治理與 CNPGP 遊戲領域能力各自帶來的價值。

比較時使用相同模型、任務、硬體、預算及驗收標準，並保留未參與改善過程的獨立任務，避免引擎只針對既有 Benchmark 過度優化。

### 17.2 最重要的經濟性指標

$$
\text{有效生產效率}=
\frac{\text{通過獨立驗收的需求價值}}
{\text{Agent、工具、運算及人工成本}}
$$

除了單次遊戲製作效率，也應計算引擎演進本身的成本。

## CNPGP 能力累積投資回收試算

以下為可調整的假設模型，不是實際開發成本預測。單位採相同成本單位。

原本每次生產成本

[無法取得輸入值]

改善後每次生產成本

[無法取得輸入值]

引擎改善一次性成本

[無法取得輸入值]

後續重用次數

> **滑桿**
>
> 目前的值無法使用。
>
> **範圍：** 1 至 100
>
> **調整幅度：** 1

---

累積淨節省

損益平衡重用次數

原始流程

改善後流程＋演進成本

這也說明了為什麼不應將每個一次性問題都提升成通用引擎模組。

高頻、可重用、高成本、容易重複出錯的能力，才是最優先的演進目標。

---

## 十八、研究來源與證據限制

### 18.1 符合指定時間範圍的主要研究

| 日期 | 研究 |
|--------|--------|
| 2026/11/01 | [arxiv.org](https://arxiv.org/abs/2611.01386?utm_source=chatgpt.com) |
| 2026/11/16 | [arxiv.org](https://arxiv.org/abs/2611.21056?utm_source=chatgpt.com) |
| 2026/11/17 | [arxiv.org](https://arxiv.org/abs/2611.22525?utm_source=chatgpt.com) |
| 2026/11/24 | [arxiv.org](https://arxiv.org/abs/2611.33457?utm_source=chatgpt.com) |
| 2026/12/04 | [arxiv.org](https://arxiv.org/abs/2612.07455?utm_source=chatgpt.com) |
| 2026/12/17 | [arxiv.org](https://arxiv.org/abs/2612.28293?utm_source=chatgpt.com) |

### 18.2 重要歷史反證及補充資料

| 資料 | 用途 |
|--------|--------|
| [arxiv.org](https://arxiv.org/abs/2610.34938?utm_source=chatgpt.com) | 自我改善不保證有效 |
| [arxiv.org](https://arxiv.org/abs/2610.39508?utm_source=chatgpt.com) | Skills 程式化 |
| [arxiv.org](https://arxiv.org/abs/2610.11613?utm_source=chatgpt.com) | 能力生命週期 |
| [github.com](https://github.com/gepa-ai/gepa?utm_source=chatgpt.com) | 反思式候選優化 |
| [opentelemetry.io](https://opentelemetry.io/blog/2026/agent-harness-genai-instrumentation/?utm_source=chatgpt.com) | Agent 跡證及規格驗證 |
| [playwright.dev](https://playwright.dev/docs/trace-viewer?utm_source=chatgpt.com) | 真實執行跡證 |
| [docs.renovatebot.com](https://docs.renovatebot.com/key-concepts/dashboard/?utm_source=chatgpt.com) | 依賴更新及批准 |

### 18.3 CKRS 執行狀態

**研究狀態：LIMITED。**

本次已實際載入 CKRS Research 與 Technical Investigation Skills，使用網路搜尋進行近期研究、GitHub 工具、官方文件及技術資料檢索，並重新檢索五份專案文件的相關內容。

仍存在以下證據限制：

- 未找到可執行的 CKRS CLI，因此未完成正式 DAG、Evidence Verify、Challenge、Report Audit 及 Manifest Verify。
- 未獨立重現近期論文的實驗數據；部分論文資料透過公開索引或鏡像取得。
- 未重新審計 AES 最新 DOGFOOD 契約及原始碼。
- 五份專案文件已進行相關內容檢索，但未完成逐行全量覆蓋稽核。
- 影片及教學搜尋未取得足以作為 11 月後主要證據的直接相關影片，因此未將較早影片冒充為近期研究。
- 未安裝及實測全部候選外部工具，也未完成全部授權及供應鏈審查。
- EDEE、能力晉升分類、演進 Profile、成熟度分級均為本報告提出的候選設計。
- 尚無充分證據證明這套完整整合架構已成為 AI 遊戲產業的普遍共識。可確認的是其主要組成方法具有成熟工程基礎，並受到近期研究支持。

因此，本報告給出的是高信心度的架構採用建議，而不是已經完成產品實測的成熟度認證。

本次沒有修改 AES、CNPGP 或《口牙爭霸》的任何正式規格及原始碼。

---

## 十九、最終總體架構裁決

我建議將 CNPGP 正式定位為：

**Evidence-Driven Self-Evolving Contract-Integrated Agentic Game Production Engine**

**證據驅動、自我演進、契約整合型 AI Agent 遊戲生產引擎。**

**Owner / Product Authority**

產品意圖、正式契約及權限

# AES

Native Agent Engineering Control Plane

Codex · PA-ASES · CKRS

# CNPGP Engine

Code-Native · Visual-Grounded · Contract-Driven

**Game Production**

生成、遊玩、驗證、修復

**DOGFOOD Evolution**

跡證、經驗、能力、升級

## 《口牙爭霸》

首個真實產品、Reference Implementation 及 DOGFOOD 工作負載

## 二十、最終結論

主人提出的方向具有很高的長期工程價值。

CNPGP 不應被設計成一套建立完成後就固定不變的 Skills-Plugin，也不應永久停留在薄契約工具集合。

它應該遵循六項持續演進原則：

- \*\*Code-Native：\*\*以代碼作為主要遊戲生產媒介。
- \*\*Visual-Grounded：\*\*以真實可視化結果作為觀測依據。
- \*\*Contract-Driven：\*\*以契約作為整合及驗收依據。
- \*\*Evidence-Driven：\*\*以真實執行跡證作為改善依據。
- \*\*Self-Evolving：\*\*持續累積、編譯、修補及淘汰引擎能力。
- \*\*Native E2E：\*\*由 AES 與原生 Coding Agent 完成受控自主閉環。

最終形成的不是一套永遠要求 AI 從零開始寫遊戲的工具，而是一套能夠逐步累積成熟遊戲製作能力的引擎。

**控制層保持薄，生產能力持續增厚，驗證能力持續增強，重複推理持續減少。**

這才是 CNPGP Engine 最值得追求的演進方向。

下一步最有價值的工作，是將上述架構收斂成 CNPGP v0.1.0 的正式工程藍圖、契約及驗收矩陣，並以《口牙爭霸》的首個程序化角色與 RTS 場景作為真實 DOGFOOD 起點，而不是繼續無限擴張概念架構。

## Prompt:
2026/12/20 下午10:58:46

你必須掛載使用「[$ckrs](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式+對應工具鏈，再執行以下研究任務。\
\
任務目標：\
你必須整合前回合的「 鑑定、分析、評估、規劃 」，再進行以下項目的「研究分析 + 交叉比對 + 鑑定評估」：\
"\
如何讓「**Evidence-Driven Self-Evolving Contract-Integrated Agentic Game Production Engine**  」，真正成為「承接用戶設計原意」，就能進一步產出遊戲的完整無缺口的GDD→CNPGP-AMBP (Agent-Ready Master Blueprint Package)，並讓CNPGP依照AMBP，以「JIT orchestration +HARNESS + LOOP+動態DAG」，進行高自動化自主性「 施工 → 實跑/試玩/審查 / 檢查 /測試→ 研究 → RCA → 修補 → 回歸 → 驗收」，直到完成任務目標、任務清單?

如何讓CNPGP-AMBP ，可以100%完整「承接用戶設計原意」，並自動以專業遊戲設計師的角度補足設計缺口，然後完整編制出一款遊戲所需要具備的各環節設計規劃細節的AMBP，並完整產出「符合用戶設計原意」的可發布DEMO試玩級品質的首版遊戲?(非驗證版的低品質)
"

任務要求：

你必須針對以上項目，進行網路搜索"2026年11月1日"以後的最新資料，搜索相關主題的「技術社群論壇(例如：GitHub 、ARXIV)、網站、影片、教學、專欄、部落格、專業研究」，並對「搜索資料」、「用戶原意、需求、痛點、要求、目標」、「本篇對話上傳的全部相關資料」進行「研究分析+交叉比對」，再對任務目標進行符合「技術社群成熟技術者共識、不自己重複造外部現有可用輪子」的評估 / 鑑定 / 規劃。

最後你必須直接以文字提出完整報告。

## Response:
2026/12/20 下午10:58:54 · gpt-6-2

> **⁨已搜尋⁩ ⁨⁨8⁩ 個網站⁩**
>
> 
>
> **檢查 Markdown 檔案與腳本**
>
> 
>
> **檢查 Markdown 檔案與腳本**
>
>
> **已執行工作**
>
> 
>
> **⁨已搜尋⁩ ⁨⁨13⁩ 個網站⁩**
>
> 
>
> **檢閱《口牙爭霸》遊戲設計文件**
>
> 
>
> **檢閱《口牙爭霸》遊戲設計文件**
>
>
> **已執行工作**
>
> 
>
> **⁨已搜尋⁩ ⁨⁨10⁩ 個網站⁩**
>
> 
>
> 處理時間為 52s

# CNPGP-AMBP：從用戶設計原意到可發布級遊戲的 Native E2E 自主生產體系研究報告

研究基準：2026 年 12 月 20 日
最新資料研究範圍：2026 年 11 月 1 日以後
研究方法：CKRS Research ＋ Technical Investigation
上位架構：AES、CNPGP Engine、AAF-CN、Observatory、DOGFOOD Engine Evolution
首個參考實作：《口牙爭霸》

---

## 一、核心鑑定與總體裁決

**建議將 CNPGP-AMBP 正式定位為 CNPGP Engine 的核心遊戲生產契約，而不是單純的 GDD 文件生成工具。**

主人現在提出的要求，實際上是要解決 AI-Native 遊戲製作中更上游的工程問題：

如何讓 AI Agent 不只是具備製作遊戲的技術能力，更具備完整理解用戶設計意圖、專業補足設計、編制工程藍圖、自主施工、實際遊玩、品質審查、修復及交付的能力。

整個架構應該具備以下三條閉環。

| 閉環 | 責任 | 最終成果 |
|--------|--------|--------|
| Design Intelligence Loop | 理解原意、補足設計、消除規格缺口 | 完整 GDD 與 CNPGP-AMBP |
| Game Production Loop | 施工、實跑、試玩、研究、RCA、修補、回歸 | 可發布級遊戲 DEMO |
| Engine Evolution Loop | 從真實生產跡證改善 Skills、Stack、Profile、生成器 | 持續成熟的 CNPGP Engine |

這三條是領域工作閉環，不是三套獨立的 Agent Scheduler。應共用 AES 的工程治理、原生 Agent 執行能力及任務權威來源。

### 1.1 必須重新定義「100% 承接用戶設計原意」

100% 的設計原意承接，應當成為**可追溯、可驗收的工程契約目標**，而不是 Agent 宣稱自己已經完全理解用戶的思想。

兩者有本質差異。

| 要求 | 工程裁決 |
|--------|--------|
| 100% 已知用戶原意納入設計 | 可以建立強制覆蓋門禁 |
| 100% 已知原意可追溯至來源 | 可以機械式檢查 |
| 自動發現設計缺口 | 可以建立系統化審查 |
| 自動補足專業遊戲設計細節 | 可以在授權範圍內執行 |
| 自動編制 Agent-Ready 工程藍圖 | 具備高度工程可行性 |
| 100% 推知用戶從未表達的主觀偏好 | 無法保證 |
| 完全自主判定遊戲一定好玩 | 無法保證 |
| 以可發布 DEMO 級品質作為首版目標 | 應正式納入硬性產品契約 |

最重要的設計原則是：

**讓 Agent 自主補足「實現用戶原意所必需的設計」，而不是自行改寫「用戶想要什麼遊戲」。**

這是 CNPGP-AMBP 能否真正承接設計原意的核心。

## 二、2026 年 11 月以後的最新研究與重要反證

本次找到四項直接影響 CNPGP-AMBP 架構選型的近期研究，以及一項與 GDD 忠實度高度相關的歷史研究。

### 2.1 3AGameFactory-GameBench：完整遊戲生產不能只驗收單項成果

**發布日期：2026 年 12 月 1 日**

[arxiv.org](https://arxiv.org/abs/2612.01413?utm_source=chatgpt.com)

這項研究將完整遊戲生產分為三個階段：

| 階段 | 研究內容 | CNPGP 對應能力 |
|--------|--------|--------|
| White-box Construction | 遊戲基礎結構與玩法 | Game Runtime |
| Standalone Asset Generation | 各類遊戲資產生成 | AAF-CN |
| Playtesting with Refinement | 整合、試玩及改善 | Observatory＋Game Oracle |

研究結果指出，目前的 AI 系統仍無法可靠地完成複雜遊戲的完整生產流程。即使單獨生成的遊戲資產品質很高，也不代表能夠成功整合為高品質可玩遊戲。\[[3AGameFactory-GameBench: A Benchmark for Evaluating LLMs' Real-World Game Development Capabilities](https://arxiv.org/abs/2612.01413?utm_source=chatgpt.com)\]

**對 CNPGP 的裁決：必須以整合後的真實玩家體驗作為最終驗收對象。**

不能因為角色模型、場景、戰鬥系統、UI 分別通過測試，就宣稱遊戲已經完成。

### 2.2 GameEvoBench：持續演進的遊戲必須保留全部有效需求

**發布日期：2026 年 12 月 17 日**

[arxiv.org](https://arxiv.org/abs/2612.28293?utm_source=chatgpt.com)

多輪遊戲開發任務

# 360

每項任務的演進階段

# 3-9

這項研究不只檢查最新需求有沒有實作，還同時檢查：

- 先前仍然有效的需求是否被保留。
- 已經撤銷的玩法是否確實失效。
- 遊戲程式狀態是否與玩家看到的畫面一致。
- 新增功能是否破壞既有玩法。

研究提出 Active Specification Memory（有效規格記憶），讓 Agent 在每個階段直接取得目前全部有效需求，而不必反覆從冗長對話推斷。研究亦結合可執行驗證器與多模態畫面審查。\[[GameEvoBench: Evaluating Multimodal Coding Agents under Evolving Game Requirements](https://arxiv.org/abs/2612.28293?utm_source=chatgpt.com)\]

這與《口牙爭霸》目前歷經多輪 ARTS、GCS、GDD 設計演進的情況高度相符。

**CNPGP-AMBP 必須保存的是當前有效設計，而不是將所有歷史對話一律累加為現行規範。**

### 2.3 Play2Evolve：遊戲能執行，不等於遊戲好玩

**發布日期：2026 年 11 月 24 日**

[arxiv.org](https://arxiv.org/abs/2611.33457?utm_source=chatgpt.com)

研究提出透過 Agent 實際試玩，對功能、視覺、遊戲性進行診斷與持續改善。

### GameCraft-Bench 研究結果

論文報告的特定 Benchmark 分數，並非遊戲商業品質百分比。

研究支持透過實際遊玩回饋改善遊戲品質，而不是只要求 Coding Agent 閱讀程式碼並自行反思。\[[Playfulness as Feedback for Agentic Game Development](https://arxiv.org/abs/2611.33457?utm_source=chatgpt.com)\]

CNPGP 應吸收其試玩、診斷、改善方法，但不必照搬研究所採用的影片生成模型資產流程，因為 CNPGP 已選定 Code-Native Procedural Game Production 為主要方向。

### 2.4 Freehand：過度設計 HARNESS 反而會限制 Agent

**發布日期：2026 年 12 月**

[microsoft.github.io](https://microsoft.github.io/FreeHand/?utm_source=chatgpt.com)

這項研究是本次重要的架構反證。

研究指出，固定工作流程、固定工具使用方式、固定記憶策略及過多預設決策，對能力較弱的模型有幫助，但也會限制能力較強的前沿模型。

其實驗顯示，將更多執行決策交還模型，在特定測試環境中可以同時改善成本、速度及任務表現；但較弱模型仍受益於原生 Harness 的既有輔助。\[[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://microsoft.github.io/FreeHand/?via=openspace&utm_source=chatgpt.com)\]

因此，CNPGP 不應設計成數百個固定步驟、數十個強制角色及每次都必須執行的龐大流水線。

正確方向是：

**嚴格約束目標、權限、品質及驗收結果；盡量不限制 Agent 達成目標的具體方法。**

這正是 JIT Orchestration 與動態 DAG 應該解決的問題。

### 2.5 A2Z GameSpec-Bench：GDD 可以轉化為具依賴關係的驗收契約

**發布日期：2026 年 9 月 30 日，屬指定期間以前的重要補充研究。**

[arxiv.org](https://arxiv.org/abs/2609.39564?utm_source=chatgpt.com)

這項研究以 100 份長篇 GDD 評估 Coding Agent 對遊戲設計的忠實度。

研究將 GDD 轉化為具備規則、限制及前置依賴的契約，結合程式碼審查、情境重播及自適應試玩。相較於 Agent 自行反覆修訂，需求專屬回饋在兩輪修訂後帶來 10.9% 的相對 GDD Fidelity 改善。\[[A2Z GameSpec-Bench: How Faithfully Can Coding Agents Generate Games from Game Design Specifications?](https://arxiv.org/abs/2609.39564?utm_source=chatgpt.com)\]

這是目前找到與 CNPGP-AMBP 核心構想最直接相關的研究之一。

但研究同時指出，現有 Agent 對互相依賴的遊戲需求仍存在實作困難。

### 2.6 綜合研究裁決

| 外部研究 | CNPGP 應吸收的能力 |
|--------|--------|
| A2Z GameSpec-Bench | GDD → Dependency-Aware Contract |
| GameEvoBench | Active Specification Memory |
| 3AGameFactory-GameBench | 全生產流程及最終整合驗收 |
| Play2Evolve | 真實試玩驅動的品質改善 |
| Freehand | 最小必要 Harness、Agent 自主決策 |

這些研究相互補足，也共同揭示一項現實：**完整規格、強大 Coding Agent、精美資產及自動化測試，任何一項單獨存在，都不足以保證高品質遊戲交付。**

CNPGP 的價值就在於將這些能力整合為同一套受控的工程閉環。

---

## 三、與《口牙爭霸》全部專案文件交叉比對

《口牙爭霸》現有文件其實已經具備 CNPGP-AMBP 的大量雛形，不需要重新從零設計。

### 3.1 五份文件的責任與價值

| 專案文件 | 現有價值 | CNPGP-AMBP 對應 |
|--------|--------|--------|
| 《口牙爭霸\_討論》 | 原始用戶意圖、歷史需求、設計演進 | Intent Corpus |
| 《口牙爭霸\_GCS討論》 | 玩家旅程、模擬試玩、玩法修訂、風險 | Experience Specification |
| 《口牙爭霸\_核心玩法規格書》 | 遊戲規則、狀態機、系統依賴、驗收 | Gameplay Contracts |
| 《口牙爭霸\_AI遊戲製作\_藍圖》 | 技術、美術、工程治理、施工及測試 | Production Blueprint |
| 《口牙爭霸\_GDD》 | 全域整合、版本裁決、產品設計、正式門禁候選 | Product Authority |

### 3.2 現有文件已經具備的工程機制

重新檢視文件後，可以確認以下能力已經有設計基礎。

| 原始定位 | 已有設計 |
|--------|--------|
| GDD L10-21 | NORMATIVE、HIST、DERIVED、SUPPORT、FAIL-CLOSED 分類 |
| GDD L122-145 | 權威優先序與跨文件衝突裁決 |
| GDD L200-228 | 核心玩法與玩家狀態機 |
| GDD L488-511 | 美術品質、HUD、教學、玩家體驗 |
| GDD L1110-1135 | 效能品質、工程權限、供應鏈治理 |
| 核心玩法規格書 L787-822 | Milestone 與 G00-G11 驗收 |
| AI 遊戲製作藍圖 L13-20 | 證據分類、垂直切片、禁止虛構驗收 |
| AI 遊戲製作藍圖 L57-77 | Authority Stack、版本裁決 |
| GCS 討論 L690-735 | 玩家主導權、決策密度、十大設計風險 |
| 討論 L9-35 | 原始自主士兵、低操作門檻及戰略指揮意圖 |

現有設計不是缺少規格，而是缺少一套能將規格**自動編譯、持續執行、動態驗收及更新狀態**的遊戲領域生產機制。

### 3.3 最重要的跨文件反例

以首次進入遊戲為例：

| 歷史階段 | 設計內容 |
|--------|--------|
| 早期設計 | 選文明、進基地、選副官、配置軍團 |
| GCS 中期設計 | 選文明後直接進戰場 |
| 最新 GDD | 固定初始軍團及軍師，直接進入首戰教學 |

最新 GDD 明確排除首次強制選文明、建基地及組隊。

假如 CNPGP-AMBP 只是將所有文件摘要整合，Agent 很容易將已被取消的玩法重新加入。

同樣地，早期五類宏觀指令已經演進為副官內部的行動類型；最新 GDD 只允許玩家透過決策選擇及技能落點改變局內權威狀態。

這證明 CNPGP-AMBP 必須具備：

- 原始需求來源追溯。
- 歷史版本及修訂關係。
- 有效需求投影。
- 已撤銷需求的負向驗收。
- 跨文件衝突裁決。

### 3.4 一項必須保留的產品權威差異

現有 GDD 的產品路線是：

**高質感 VS → 私人 MPE → 完整單人產品 → 另行批准的公開服務與發行。**

主人本回合要求的「可發布 DEMO 試玩級品質」，可以正式提高首版的完成度要求，但不等於已授權公開上架或對外發布。

因此，建議將首版目標定義為 **Release-Quality Demo Candidate**：品質達到可供玩家試玩的完整 DEMO，公開發行仍依 Owner 的既有權限契約執行。

---

## 四、CNPGP-AMBP 的正式定位

建議完整名稱維持：

**CNPGP-AMBP - Agent-Ready Master Blueprint Package**

中文：**AI Agent 可直接施工的遊戲總體藍圖套件。**

它應該是 GDD 與真實遊戲產品之間的工程橋樑。

### 4.1 GDD 與 AMBP 的差異

| 項目 | GDD | CNPGP-AMBP |
|--------|--------|--------|
| 主要閱讀者 | 人類設計者 | Agent＋人類 |
| 核心問題 | 遊戲應該是什麼 | 如何實現並證明遊戲符合設計 |
| 規則表達 | 自然語言、圖表 | 結構化契約、狀態、公式 |
| UI／UX | 設計描述 | 場景契約、操作、狀態、驗收 |
| 任務 | 製作方向 | 可執行工作義務及依賴 |
| 品質 | 美術、手感、體驗目標 | 可觀測驗收條件 |
| 變更 | 設計修訂 | 影響分析及回歸失效 |
| 完成判定 | 設計審查 | 實際產品證據 |

不應將 GDD 與 AMBP 建成兩套可以獨立修改遊戲規則的權威文件。

GDD 是產品設計權威，AMBP 是其工程化投影；所有補缺及規則變更必須能回溯至 GDD 或獲授權的設計決策。

---

## 五、現成可用輪子：哪些能力不需要重新設計？

### 5.1 Tencent Game-Creation-Agents（GCA）

[github.com](https://github.com/Tencent/Game-Creation-Agents?utm_source=chatgpt.com)

這是本次找到最值得 CNPGP-AMBP 深入吸收的現有遊戲生產方案之一。初次公開發布於 2026 年 10 月 14 日，屬歷史補充資料。

GCA 已經具備從自然語言遊戲需求，進入遊戲設計、資產製作、程式施工、瀏覽器試玩及驗證的 E2E 生產流程。

其原始碼及文件中，可以看到以下實際設計：

| GCA 現有機制 | CNPGP 重用方向 |
|--------|--------|
| `PROMPT.md` | 原始用戶意圖保存 |
| `GAME_DESIGN.md` | GDD 權威來源 |
| `interaction-contract.json` | 遊戲互動契約 |
| `objectives.json` | 可執行試玩目標 |
| `layout-contract.json` | UI 場景及布局契約 |
| `rubric.json` | 遊戲品質評分規則 |
| `asset-manifest.json` | 資產來源及 Runtime 對應 |
| `tests/manifest.json` | 確定性測試清單 |
| `resume.json` | 中斷恢復 |
| Quality Profile | 遊戲美術及呈現品質 |
| Single Writer | 共用權威文件寫入治理 |

GCA 甚至明確限制 Scaffold Agent 不得自行新增 GDD 未定義的重力、速度、冷卻時間、按鍵及戰鬥數值，並要求將 GDD 投影為可執行目標與測試契約。\[[GitHub - Tencent/Game-Creation-Agents: 🎮 Tencent Game-Creation-Agents (GCA) is an end-to-end pipeline that turns a natural-language idea into a playable, verified browser game.](https://github.com/Tencent/Game-Creation-Agents?utm_source=chatgpt.com); [Game-Creation-Agents/.claude/agents/scaffold-agent.md at main · Tencent/Game-Creation-Agents](https://github.com/Tencent/Game-Creation-Agents/blob/main/.claude/agents/scaffold-agent.md?utm_source=chatgpt.com); [Game-Creation-Agents/CLAUDE.md at main · Tencent/Game-Creation-Agents](https://github.com/Tencent/Game-Creation-Agents/blob/main/CLAUDE.md?utm_source=chatgpt.com)\]

這對 CNPGP-AMBP 具有非常高的參考價值。

但 GCA 採用 Phaser、Claude Code、特定外部圖像及影片生成服務，部分驗證還依賴指定 VLM Provider。因此，不建議直接將完整 GCA 作為 CNPGP 的第二套生產控制器。

**最佳重用方式：吸收其 GDD Template、Interaction Contract、Layout Contract、Quality Profile、Playtest Objective DSL 及驗收設計，接合至 AES＋CNPGP。**

其 Apache-2.0 主體授權具備重用基礎，但第三方組件及模型仍須分別審查。

### 5.2 Automated GDD

[github.com](https://github.com/AG-albino/automated-gdd?utm_source=chatgpt.com)

這套工具採用 Agent Skills 格式，支援 Codex 等 Coding Agent，提供：

- 結構化 JSON GDD。
- 人類可讀 Markdown GDD。
- 遊戲數值與程式設定關聯。
- 局部玩法實驗及一致性檢查。

它的價值在於避免 GDD 寫著一個數值，而遊戲程式實際執行另一個數值。

不過，作者也明確說明，工具只能檢查已登記的數值及關聯，不能證明所有需求均已發現，也不能代替遊戲試玩及手感判定。\[[GitHub - AG-albino/automated-gdd: Game development skill for AI coding agents: an automated game design document (GDD), linked JSON gameplay values, and scoped mechanic experiments. For Codex, Claude Code and other agents.](https://github.com/AG-albino/automated-gdd?utm_source=chatgpt.com)\]

建議優先研究其 JSON 資料契約及驗證器，而不是直接重建一套相同工具。

### 5.3 GameStudio 與 Agent Harness Game Studios

| 外部專案 | 建議吸收內容 |
|--------|--------|
| [github.com](https://github.com/bullish0x/GameStudio?utm_source=chatgpt.com) | GDD 完整性審查、數值平衡、內容稽核、範圍檢查、QA |
| [github.com](https://github.com/ronail/Agent-Harness-Game-Studios?utm_source=chatgpt.com) | 遊戲設計模板、專業職能分類、Skills 自身測試 |
| [github.com](https://github.com/nikbearbrown/walker?utm_source=chatgpt.com) | Brief→GDD→Build→Playtest→Revise→Export |
| [github.com](https://github.com/oimiragieo/BMAD-SPEC-KIT/tree/main/src/modules/bmgd?utm_source=chatgpt.com) | 遊戲概念、設計、敘事、技術架構及製作規劃 |

這些專案已經整理了大量遊戲開發專業知識與文件模板。\[[GitHub - bullish0x/GameStudio: Turn any supported coding-agent harness into a full game-dev studio - 55 specialized AI agents and 182 skills for Godot, Unity, Unreal, Three.js, PixiJS, Phaser, and R3F.](https://github.com/bullish0x/GameStudio?utm_source=chatgpt.com); [GitHub - ronail/Agent-Harness-Game-Studios: Turn your AI Agent Harness into a full game dev studio — 49 AI agents, 72 workflow skills, and a complete coordination system mirroring real studio hierarchy.](https://github.com/ronail/Agent-Harness-Game-Studios?utm_source=chatgpt.com); [GitHub](https://github.com/nikbearbrown/walker?utm_source=chatgpt.com); [BMAD-SPEC-KIT/src/modules/bmgd/README.md at main · oimiragieo/BMAD-SPEC-KIT](https://github.com/oimiragieo/BMAD-SPEC-KIT/blob/main/src/modules/bmgd/README.md?utm_source=chatgpt.com)\]

但其專案描述不等於已驗證的全自動遊戲生產能力，部分工具仍有未實作的流程。

不建議將數十個 Agent、數百個 Skills 全部複製到 CNPGP。

CNPGP 應將其視為**遊戲專業知識與可重用工程能力來源**，由 JIT 按實際任務載入。

### 5.4 Spec-Driven Development（SDD）

2026 年 12 月的技術社群比較文章，將 BMAD、Spec Kit 與 OpenSpec 列為主要 SDD 方案，並討論了需求追溯、規格、任務及變更治理。\[[BMAD, Spec Kit and OpenSpec, the three main spec-driven development tools](https://emersonbarros.com.br/en/blog/bmad-spec-kit-openspec-spec-driven-development-comparison/?utm_source=chatgpt.com); [Spec-Driven Development with Claude Code, Step by Step](https://specroot.io/notes/spec-driven-development-claude-code/?utm_source=chatgpt.com)\]

| 方案 | 適合吸收的能力 | CNPGP 採用方式 |
|--------|--------|--------|
| [github.com](https://github.com/Fission-AI/OpenSpec?utm_source=chatgpt.com) | 現行規格、變更提案、施工任務 | 優先延續 AES 既有方向 |
| [github.com](https://github.com/github/spec-kit?utm_source=chatgpt.com) | Constitution、Specify、Plan、Tasks | 方法參考 |
| [github.com](https://github.com/bmad-code-org/BMAD-METHOD?utm_source=chatgpt.com) | 專業需求分析、產品設計及架構 | 設計補缺方法 |
| EARS | 結構化、可測試需求 | 需求契約格式 |
| Gherkin／BDD | Given／When／Then 驗收 | 玩家情境及互動驗收 |
| JSON Schema | 機器可讀資料約束 | AMBP Schema |
| ADR | 架構及設計決策追溯 | Decision Ledger |

其中最重要的裁決是：**不應同時建立 OpenSpec、Spec Kit、BMAD 與 CNPGP 各自獨立的任務管理及規格權威。**

應沿用 AES 已選定的 AMBP／OpenSpec 工程權威，CNPGP 只擴充遊戲領域所需要的契約。

### 5.5 近期影片、教學及實務案例

| 日期 | 資料 | 可吸收的方法 |
|--------|--------|--------|
| 2026/11/24 | [youtube.com](https://www.youtube.com/watch?v=SXZEgftuY90&utm_source=chatgpt.com) | GDD、視覺參考、Codex、實際試玩、逐步改善 |
| 2026/12/02 | [gamedevacademy.org](https://gamedevacademy.org/ai-game-development-in-godot-tutorial/?utm_source=chatgpt.com) | 從設計 Brief 到實際遊戲，再依手感改善 |
| 2026/12 | [emersonbarros.com.br](https://emersonbarros.com.br/en/blog/bmad-spec-kit-openspec-spec-driven-development-comparison/?utm_source=chatgpt.com) | 規格驅動、需求追溯及工程分工 |

上述遊戲教學仍以人類作為 Game Director，負責設計方向及實際體驗判定。\[[Learn AI-Assisted Game Dev with Godot (COMPLETE COURSE)](https://www.youtube.com/watch?v=SXZEgftuY90&utm_source=chatgpt.com); [AI Game Development In Godot: Build And Improve A 3D Arcade Racer](https://gamedevacademy.org/ai-game-development-in-godot-tutorial/?utm_source=chatgpt.com); [BMAD, Spec Kit and OpenSpec, the three main spec-driven development tools](https://emersonbarros.com.br/en/blog/bmad-spec-kit-openspec-spec-driven-development-comparison/?utm_source=chatgpt.com)\]

這進一步說明，成熟實務方向不是完全移除產品權威，而是最大化 Agent 自主施工能力，減少人類必須介入的次數。

---

# 六、如何真正完整承接用戶設計原意？

建議建立 CNPGP 的第一個核心領域能力：

**Intent-to-Blueprint Compiler（設計意圖至工程藍圖編譯器）。**

這裡的 Compiler 並非宣稱能以確定性程式理解所有自然語言，而是指 Agent 語義分析、專業設計及機械式契約驗證的混合流程。

## 6.1 Intent Corpus：完整原始意圖資料集

首先將用戶提供的所有資料登記為設計來源。

| 來源類型 | 處理方式 |
|--------|--------|
| 用戶原始對話 | 保留原文、輪次及時間 |
| GDD | 登記產品設計權威 |
| 歷史設計文件 | 保留版本及有效性 |
| 參考遊戲 | 提取用戶希望借鑑的特定特徵 |
| 參考圖片 | 提取風格、布局及可視化要求 |
| 反對事項 | 轉化為禁止契約 |
| 最新修訂 | 更新現行有效需求 |
| Agent 建議 | 標記候選，不冒充用戶原意 |

尤其需要注意，當用戶說「像《Saltline》一樣」，並不代表要求複製其全部遊戲玩法。

可能真正指定的是程序化資產、光影品質、Code-Native 技術或可視化生成方式。這些不同維度必須分別登記。

## 6.2 Intent Ledger：設計原意帳本

每項原意建立穩定 ID。

例如：

```yaml
intent_id: INT-KY-001

source:
  document: 口牙爭霸_GDD.md
  section: "1.2 核心玩家幻想"

intent:
  player_role: 軍團總指揮官
  accessibility: 不需要高APM或射擊技巧
  experience: 指揮、觀察、培育及保存軍團

authority: USER_INTENT
status: ACTIVE

prohibitions:
  - 玩家淪為純觀眾
  - 強制高頻士兵微操
  - 自主AI取代玩家策略價值

derived_requirements:
  - REQ-PLAYER-AGENCY
  - REQ-AUTONOMOUS-SQUAD
  - REQ-DECISION-FLOW
  - REQ-PERSISTENT-ORGANIZATION
```

這是候選資料格式，實際 ID 及 Schema 應優先重用 AES 和現有 GDD 的 R01-R22 等既有識別方式，避免建立重複權威。

## 6.3 Intent Classification：區分不同類型的用戶原意

| 類型 | 範例 | Agent 自主權 |
|--------|--------|--------|
| 核心產品原意 | 指揮動物軍團，而非微操士兵 | 不得改變 |
| 硬性限制 | 零 Runtime LLM、零 WAN | 不得違反 |
| 品質要求 | 高質感原創 3D 戰場 | 必須實現 |
| 美術偏好 | 可愛、黑色幽默、微縮戰場 | 可在範圍內創作 |
| 技術偏好 | Code-Native、程序化生成 | 可依契約選工具 |
| 設計空白 | 未指定的動畫過渡、音效細節 | 自主補足 |
| 重大未決設計 | 改變核心玩法或永久損失政策 | 需要裁決 |
| 歷史已撤銷需求 | 首次先進基地 | 禁止復活 |

這種分類可以大幅減少 Agent 每遇到一個小細節就向用戶提問。

---

## 七、如何讓 Agent 自動以專業遊戲設計師角度補足設計缺口？

最重要的是建立 **Design Gap Closure（設計缺口閉合）** 能力。

不能只依靠一句「你是世界頂級遊戲設計師」的 Prompt。

必須將遊戲專業知識轉化為可按需載入的設計義務、審查清單及驗收方法。

### 7.1 建議的專業設計領域

| 領域 | 必須負責補足的內容 |
|--------|--------|
| Game Direction | 核心幻想、設計支柱、產品定位 |
| Game Systems | 規則、狀態機、資源、數值、依賴 |
| Gameplay Design | 核心循環、操作、戰鬥、風險回報 |
| AI Design | 自主角色、決策、感知、行為 |
| Level Design | 地圖、遭遇、關卡節奏、目標 |
| Economy Design | 資源來源、消耗、平衡及防刷 |
| Progression Design | 養成、解鎖、持續性、重玩 |
| Narrative Design | 世界觀、角色、敘事及情緒 |
| Art Direction | 角色、材質、場景、動畫、光影 |
| Audio Direction | 音效、音樂、空間聲音、回饋 |
| UI／UX Design | 玩家旅程、畫面、互動、資訊架構 |
| Accessibility | 操作門檻、字幕、色覺、可讀性 |
| Technical Design | 架構、資料、效能、相容性 |
| QA Design | 驗收、反例、試玩、回歸 |
| Release Design | 封裝、授權、安裝、存檔、發布 |

這十五個是專業能力領域，不代表需要十五個常駐 Agent。

對於某項遊戲任務，AES 只需要按 JIT 原則調用真正相關的領域能力。

### 7.2 設計缺口應分為七類

| 缺口 | 範例 |
|--------|--------|
| Coverage Gap | 沒有設計遊戲暫停及恢復 |
| Rule Gap | 兩個副官技能同時觸發時缺少仲裁 |
| State Gap | 戰役撤離途中退出遊戲如何恢復 |
| Interaction Gap | 玩家按下失效技能時沒有回饋 |
| Experience Gap | 功能存在，但玩家無法理解其用途 |
| Technical Gap | 大量動物角色的動畫效能未規劃 |
| Acceptance Gap | 要求高質感，但沒有實際驗收方法 |

Agent 必須對每項缺口產生明確處置：

`RESOLVED`、`NOT_APPLICABLE`、`DEFERRED`、`OWNER_DECISION_REQUIRED` 或 `BLOCKED`。

其中 `DEFERRED` 必須有合法的版本範圍依據，不能用來隱藏本版必需功能。

### 7.3 自主補缺權限

| 等級 | 設計決策 | 處理方式 |
|--------|--------|--------|
| D0 | 不改變產品語義的工程細節 | 自主決定 |
| D1 | 低風險、可回滾的呈現細節 | 自主設計及驗證 |
| D2 | 玩法數值、平衡及節奏 | 在授權區間內自主改善 |
| D3 | 影響核心玩家體驗的設計 | 提案及比較，依授權裁決 |
| D4 | 改變核心原意、產品範圍、權限 | Owner 批准 |

例如，《口牙爭霸》的狐狸士兵走路動畫速度、卡片 Hover 動畫及普通 UI 音效，沒有必要每項都向主人詢問。

但將遊戲改為傳統 RTS 直接操控士兵，或取消持續性軍團的死亡後果，就不是普通設計補缺。

### 7.4 專業補缺的正確工作流程

```text
識別缺口
  → 判斷是否已有有效規格
  → 判斷設計授權範圍
  → CKRS 按需研究成熟方案
  → 提出符合原意的設計
  → 檢查跨系統影響
  → 定義可觀測驗收
  → 記錄設計決策
  → 更新 GDD 及 AMBP 投影
```

如此，Agent 的自主性不再來自無限制創作，而是來自**明確授權下的專業設計能力**。

---

# 八、如何編制真正完整的 CNPGP-AMBP？

建議將 AMBP 定義為十六個邏輯領域。

這些領域不一定各自需要一份大型文件，可以由既有 AES-AMBP 結構、Markdown、JSON、TSV、Schema 及程式化契約共同承載。

| ID | AMBP 領域 | 必要內容 |
|--------|--------|--------|
| A00 | Authority &amp; Manifest | 版本、來源、權威、雜湊、授權 |
| A01 | Intent &amp; Constitution | 原意、禁止事項、設計支柱 |
| A02 | Product &amp; Scope | 受眾、平台、首版範圍、非目標 |
| A03 | Canonical GDD | 完整遊戲設計 |
| A04 | Gameplay Contract | 規則、公式、狀態機、不變量 |
| A05 | World &amp; Content | 世界、關卡、任務、角色、內容清單 |
| A06 | AI &amp; Simulation | 自主角色、感知、行為及權威狀態 |
| A07 | Player Experience | 玩家旅程、教學、UI／UX |
| A08 | Art &amp; Audio Bible | 視覺、角色、材質、動畫、音效 |
| A09 | Asset Production | 生成器、Seed、Provider、資產清單 |
| A10 | Technical Architecture | Runtime、模組、資料、接口 |
| A11 | Quality Profile | 畫面、操作、音訊、效能品質 |
| A12 | Verification Contract | Oracle、情境、測試、反例 |
| A13 | Implementation Obligations | 工作義務、依賴、施工限制 |
| A14 | Release Contract | 封裝、授權、存檔、發布門禁 |
| A15 | Evidence &amp; Evolution | 跡證、DOGFOOD、能力改善 |

### 8.1 建議的邏輯目錄結構

```text
CNPGP-AMBP/
├── manifest.json
├── authority/
│   ├── constitution.md
│   ├── intent-ledger.json
│   ├── decisions.md
│   └── active-requirements.json
├── design/
│   ├── GDD.md
│   ├── gameplay/
│   ├── world-content/
│   ├── ai-simulation/
│   ├── player-experience/
│   └── art-audio/
├── contracts/
│   ├── gameplay/
│   ├── interaction/
│   ├── scenes/
│   ├── assets/
│   ├── quality/
│   └── release/
├── architecture/
│   ├── runtime.md
│   ├── interfaces/
│   └── toolchain.lock.json
├── verification/
│   ├── acceptance-matrix.tsv
│   ├── scenarios/
│   ├── visual-rubrics/
│   └── regression/
├── implementation/
│   ├── obligations.json
│   └── dependency-map.json
└── evidence/
    ├── run-index.jsonl
    └── delivery-manifest.json
```

這是邏輯架構提案，不建議未經比對就直接建立這套完整目錄。

特別是 AES 已有 AMBP、Goal、Plan、OpenSpec Task 及 Evidence 等機制，CNPGP 應擴充既有結構，而不是另外複製一套。

### 8.2 AMBP 必須具備雙向追溯

這代表：

從用戶原意，可以一路追查到實際遊戲證據；從遊戲中的任何重要功能，也能反向追查它為什麼存在。

不能出現沒有需求來源的核心功能，也不能出現沒有驗收方式的必需需求。

---

## 九、如何工程化驗證「100% 完整」？

建議建立 **Blueprint Completeness Gate（藍圖完整性門禁）**。

它不以文件頁數、字數或 Agent 自評作為完成依據，而是以覆蓋及閉合狀態判定。

### 9.1 必須具備的完整性指標

| 指標 | 建議硬門檻 |
|--------|--------|
| 已識別有效原意追溯率 | 100% |
| 已知必需需求設計覆蓋率 | 100% |
| 本版必需需求施工義務覆蓋率 | 100% |
| 本版必需需求驗收覆蓋率 | 100% |
| 已知關鍵規格矛盾 | 0 |
| 未處置關鍵設計缺口 | 0 |
| 未授權重大設計變更 | 0 |
| 無法追溯的核心功能 | 0 |
| 已撤銷需求意外復活 | 0 |
| 發布時缺失的必需驗收證據 | 0 |

### 9.2 必須避免虛假的 100%

例如，Agent 只從用戶的長篇對話中提取十項需求，然後宣稱十項全部覆蓋，並不能證明完整承接用戶原意。

因此還需要獨立的來源覆蓋審查：

- 每份來源是否完成登記。
- 每個用戶原始需求區段是否完成語義處置。
- 未轉成現行需求的內容是否有排除理由。
- 不同審查者是否發現遺漏。
- 已知反例是否真正進入驗收。

**100% 應是對已識別、經審查、當前有效且屬於本版範圍的需求進行可稽核覆蓋，而非宣稱自然語言理解已達絕對完美。**

---

# 十、JIT Orchestration＋HARNESS＋LOOP＋動態 DAG 如何整合？

這四項能力不應被開發成四套互相競爭的框架。

| 機制 | 核心責任 |
|--------|--------|
| AMBP | 定義必須達成什麼 |
| JIT Orchestration | 決定當下需要執行什麼 |
| Harness | 提供工具、環境、權限、上下文及跡證 |
| Dynamic DAG | 管理工作依賴及動態新增義務 |
| Loop | 根據結果反覆驗證、診斷及修補 |
| Oracle | 判斷是否真正符合契約 |
| AES | 統一執行治理及工程權威 |
| CNPGP | 提供遊戲領域生產能力 |

## 10.1 核心設計：固定義務、動態施工

AMBP 必須完整定義本版遊戲的設計及驗收義務。

但不必在開始施工前，就精確寫死未來所有工具命令、研究任務及修復步驟。

例如，AMBP 可以要求：

> 狐狸士兵必須具有完整奔跑動畫、裝備掛載、可辨識的受傷姿態，並在 RTS 相機下維持可讀性。

但不需要提前假定會發生哪一個骨架 Bug。

當實際生成結果出現問題，動態 DAG 再新增診斷、研究、修復及回歸工作。

這就是 **Outcome-Driven JIT Orchestration** 的價值。

## 10.2 Native E2E 自主執行流程

研究、RCA 及修補只在實際需要時觸發。失敗、阻斷及預算耗盡不得被轉換為 PASS。

## 10.3 JIT 觸發規則

| 當前狀態 | 自主行動 |
|--------|--------|
| 規格完整、技術已知 | 直接施工 |
| 技術選型不明 | CKRS 研究 |
| 發現規格矛盾 | Design Gap Closure |
| 編譯失敗 | 工程診斷 |
| 遊戲規則錯誤 | RCA＋規則回歸 |
| 畫面不合格 | 多模態審查＋生成器修補 |
| 遊戲不好理解 | 玩家旅程及 UI／UX 改善 |
| 效能不足 | Profiling＋局部優化 |
| 發現既有工具缺陷 | Provider 評估或 Adapter 修補 |
| 任務完成 | 更新證據及依賴 |
| 超出授權或預算 | 保存狀態並升級處置 |

不是每個任務都需要完整研究、RCA、多 Agent 審查。

已知且低風險的工作應由原生 Coding Agent 直接完成；高風險或出現真實缺陷時，才動態擴大工程流程。

## 10.4 動態 DAG 不等於循環圖

這是一項重要工程細節。

DAG 必須保持有向無環，因此不應將「測試失敗→修補→回到原測試」直接建立成圖中的循環依賴。

正確方式是為每次嘗試建立新的版本化節點。

```text
Build.v1
  → Test.v1 [FAIL]
    → RCA.v1
      → Repair.v2
        → Build.v2
          → Test.v2 [PASS]
            → Acceptance.v2
```

Loop 負責觸發下一次嘗試；DAG 負責記錄每次嘗試的因果依賴。

這樣才能完整保留失敗跡證、版本、修補歷史及 DOGFOOD 資料。

---

## 十一、如何避免 Agent 只完成任務清單，卻沒有完成遊戲？

必須建立兩種不同的完成狀態。

| 完成類型 | 判定 |
|--------|--------|
| Task Completion | 指定工作已施工及局部驗證 |
| Product Completion | 全部有效產品需求已在整合遊戲中通過驗收 |

例如：

Agent 已完成 100 項施工任務中的 100 項，但首局教學仍然無法正常結算，則產品仍然是 FAIL。

不能以任務完成率替代產品完成率。

### 11.1 建議的任務狀態機

```text
PENDING
  → READY
    → IN_PROGRESS
      → IMPLEMENTED
        → VERIFYING
          → ACCEPTED
```

另外保留 `FAILED`、`BLOCKED`、`STALE`、`SUPERSEDED` 等狀態。

其中 `IMPLEMENTED` 不等於 `ACCEPTED`。

### 11.2 證據失效傳播

當 Agent 修改某個共用骨架生成器時，先前使用該生成器的狐狸、兔子、熊及相關動畫驗收證據，可能需要重新驗證。

動態 DAG 應根據依賴關係將相關驗收標記為 `STALE`。

不相關的音訊、存檔及遊戲規則證據則不必全部重跑。

這就是前回合提出的 **Impact-Driven JIT Execution（影響驅動執行）**。

### 11.3 自主 Loop 的停止條件

| 條件 | 結果 |
|--------|--------|
| 所有本版硬性需求驗收通過 | COMPLETE |
| 有未解決關鍵缺陷 | BLOCKED |
| 缺少必要工具、授權或證據 | MISSING |
| 重複相同失敗且沒有新策略 | STOP／ESCALATE |
| 執行預算耗盡 | 保存狀態，等待續行 |
| 需要重大產品決策 | OWNER\_DECISION\_REQUIRED |

「直到完成任務」應理解為可持續恢復的目標導向執行，而不是無限消耗 Token、時間及工具資源。

---

# 十二、如何確保首版是可發布 DEMO，而非低品質驗證版？

這需要從 AMBP 編制階段就建立正式的 **Release-Quality Demo Profile**。

## 12.1 必須區分四種產品成熟度

| 產品階段 | 用途 | 能否作為主人要求的首版 |
|--------|--------|--------|
| Technical POC | 驗證單一技術 | 否 |
| Graybox Prototype | 驗證規則及流程 | 否 |
| Polished Vertical Slice | 高品質完整代表性體驗 | 可以作為首版範圍基礎 |
| Release-Quality Demo | 可交付玩家的完整試玩產品 | 是 |

內部施工可以使用 Whitebox、測試場景、暫時性資產及 Debug UI。

但它們只能作為工程中間成果，不能成為正式交付。

**減少首版內容量可以，降低首版核心體驗品質不可以。**

## 12.2 DEMO 品質必須涵蓋所有領域

| 品質領域 | 首版交付要求 |
|--------|--------|
| 視覺 | 統一且完整的原創美術 |
| 動畫 | 自然移動、轉身、攻擊、受傷及過渡 |
| 場景 | 有完整布局、材質、光影及環境細節 |
| UI | 所有必要畫面完成，不留開發者占位 |
| UX | 新手能理解遊戲並完成核心流程 |
| 音訊 | 完整環境、戰鬥、介面及重要事件回饋 |
| 玩法 | 真實有效的策略、規則及風險回報 |
| AI | 自主角色具可信行為，不只是演出 |
| 進程 | 完整開局、戰役、結算及後續入口 |
| 穩定性 | 無阻斷核心遊玩的重大缺陷 |
| 效能 | 符合已批准的目標平台預算 |
| 封裝 | 可正常啟動、退出、重啟及恢復 |
| 授權 | 所有程式及資產權利明確 |

## 12.3 建立 Visual Quality Contract

以《口牙爭霸》為例，首版畫面必須符合以下既有設計方向。

[![Warpaws — Brandon Casteel](https://images.openai.com/static-rsc-4/dTmOznAL_9hdk8HB-5HiVIfHuaj9oZuo5Ot1IaXEG10B2HEb7hQLuYDaxXaoxWaGIthyiaMGXJ70xhypafY5fGGLw-S9IUJJ115ccST7Eq74neFXmP7_Qg_LWYlHbE93AzVRpnLYFjenwkPS3CEmDa4vfiwb-CFup-6rHnYVKhxvK_DLiWYHE4o0Y7C7pSoU?purpose=fullsize)](https://bcasteel.design/warpaws)

**角色與戰場完成感**

原創動物比例、裝備、地形、光影及動畫一致性參考。

[![Nuke Them All on Steam](https://images.openai.com/static-rsc-4/8hIjrN7gBKIsTOd8eGGR_7JHdJHN39PzYtawcCdX5Xj0eF0Gdo7tohKn6VSg3ZO2RNwZM1z5NCtCu7gWpq0wmJPM9KSUjSBoii11Tgpqr83lkX6V2YIQWJUvl5v63pUgdIXTGQ1zH8e95UpfdRcUZ9-344Ny9RhVDPmL6kiBf6BwLsBHanyTxwIbDCHwuHQZ?purpose=fullsize)](https://store.steampowered.com/app/2432940/Nuke_Them_All/)

**RTS 戰場可讀性**

群隊輪廓、地形層次、單位辨識及視覺密度參考。

以上僅為風格方向參考，不是 CNPGP 已生成的成果，也不構成《口牙爭霸》的正式 Art Bible。

真正的 Visual Quality Contract 應由用戶原意、原創美術規格、核准的參考圖及實際生成畫面共同形成。

每個重要遊戲畫面應至少具備：

- Scene ID 與玩家目的。
- 相機及構圖規格。
- UI 元件與資訊優先順序。
- 互動前後的畫面狀態。
- 動畫、聲音及回饋要求。
- 原創美術風格及禁止事項。
- 實際 Runtime 截圖及影片驗收。

---

## 十三、如何讓 AI Agent 真正「試玩」遊戲？

CNPGP 不能只建立一個能呼叫遊戲內部函式的測試 Agent。

建議建立三種不同的遊戲驗證視角。

| 驗證角色 | 能取得的資訊 | 目的 |
|--------|--------|--------|
| Player Agent | 正常玩家畫面及操作 | 真實玩家旅程 |
| QA Agent | 合法測試接口、狀態、重播 | 規則及邊界測試 |
| Diagnostic Agent | 授權 Debug、Trace、程式碼 | 根因診斷 |

三者不必是三個常駐 Agent，而是三種不同的觀測及權限模式。

### 13.1 Player Agent 不得作弊

例如，試玩《口牙爭霸》時，Player Agent 不應直接讀取：

- 敵方隱藏兵力。
- 未探索據點。
- 未來隨機事件。
- 完整內部權威狀態。
- 能直接修改遊戲進度的 Debug API。

否則測試只能證明 Agent 知道如何操縱遊戲內部資料，不能證明普通玩家能夠正常遊玩。

### 13.2 Multi-Oracle 驗收

| Oracle | 驗證能力 |
|--------|--------|
| Static Oracle | 程式、Schema、依賴及安全 |
| Simulation Oracle | 規則、資源、狀態、不變量 |
| Interaction Oracle | 玩家操作、UI、事件及流程 |
| Visual Oracle | 畫面、布局、風格、可讀性 |
| Temporal Oracle | 動畫、時間、戰鬥節奏 |
| Audio Oracle | 音訊存在、觸發及品質 |
| Playability Oracle | 完整玩家旅程 |
| Performance Oracle | FPS、記憶體、CPU、GPU |
| Experience Oracle | 理解度、主導權、策略深度 |
| Human Oracle | 真實主觀品質及產品意圖 |

多模態 Agent 可以負責大量畫面、動畫、UI 及遊戲體驗審查，但不應成為唯一驗收來源。

---

# 十四、《口牙爭霸》CNPGP-AMBP 首版完整施工示例

以下以現有 GDD 的首局流程為基礎，示範 CNPGP 如何建立遊戲場景契約。

不是重新設計《口牙爭霸》的正式玩法，也不是實際已完成的試玩結果。

## 14.1 首版玩家旅程

每一個場景都應有設計、程式、資產、互動、轉移條件及驗收契約。

## 14.2 單一玩法的 AMBP 契約示例

以副官三選決策窗口為例。

```yaml
requirement_id: KY-DECISION-WINDOW

source:
  document: 口牙爭霸_GDD.md
  section: "5.6"
  acceptance_gate: G03

intent:
  - 降低玩家操作門檻
  - 保留玩家戰略決策價值
  - 不因玩家暫時無輸入而阻斷遊戲

runtime_contract:
  legal_options: 3
  default_deadline_seconds: 5
  chain_hard_limit_seconds: 15
  authoritative_window_count: 1

prohibitions:
  - 無效選項
  - 重複提交
  - 過期選項改變世界
  - 無限重置倒數
  - 直接操控士兵

verification:
  - normal_choice
  - timeout_choice
  - stale_choice_rejection
  - chain_deadline
  - duplicate_submission
  - visual_countdown_consistency
  - player_comprehension
```

上述欄位是將既有 GDD 及 G03 門禁轉為結構化契約的示意，不代表完整 G03 已被編譯。

## 14.3 動態施工任務示例

| 工作義務 | 依賴 | 驗收 |
|--------|--------|--------|
| 決策資料 Schema | GDD | Schema 驗證 |
| 合法選項生成 | 權威世界狀態 | 性質測試 |
| 副官推薦 | 感知及策略規則 | 情境測試 |
| 倒數仲裁 | 模擬時鐘 | 邊界測試 |
| 決策 HUD | 合法選項投影 | UI 實跑 |
| Hover 連動 | 卡牌及副官資料 | 畫面及互動 |
| 逾時代行 | 合法推薦 | 重播 |
| 連攜決策 | 事件仲裁 | 15 秒硬上限 |
| 新手教學 | 決策 HUD | Player Agent |
| 完整戰場接合 | 上述能力 | 真實首局試玩 |

假設測試發現 UI 倒數已歸零，但權威世界狀態仍接受舊選項。

動態 DAG 才需要新增：

```text
Reproduce
→ Trace Capture
→ RCA
→ Candidate Repair
→ Boundary Regression
→ Integrated Playtest
→ G03 Acceptance
```

不需要在原始 AMBP 中提前虛構這個 Bug。

---

## 十五、以現有 GDD 的品質門禁作為首版硬性標準

《口牙爭霸》已有非常具體的品質契約，不應由 CNPGP 重新任意降低。

依 GDD §5.19.4 及核心玩法規格書 §6.2，目前包含以下候選門檻：

畫面 Frame Time 目標

# 16.7 ms

約 60 FPS 的影格時間

私人釋出 p95 硬上限

# 25 ms

自主角色壓力驗證

# 120

連續 5 分鐘測試

重大缺陷 P0／P1

# 0

內容包體硬上限

# 100 MB

畫面、音訊、操作

# ≥ 4/5

各項平均，無任何評分 ≤2

上述是現有文件中的設計及驗收標準，並非已達成的效能或品質數據。

其中 G08 還要求五名新手的真實試玩，至少四名完成首局及下局入口，並能解釋核心博弈。

這個門禁不能由五個 AI Agent 冒充五名真人通過。

CNPGP 可以自主完成大量前置 QA，將遊戲改善到接近正式品質，再交給少量真人進行最後體驗驗收。

---

# 十六、最佳 Skills-Plugin、Stack、Profile 整合規劃

## 16.1 Skills-Plugin

建議將前回合的 CNPGP Skills 擴充為十項邏輯能力。

| Skill | 核心責任 |
|--------|--------|
| `cnpgp-intent-compiler` | 原始意圖、有效需求、版本裁決 |
| `cnpgp-game-design` | 專業遊戲設計及缺口補足 |
| `cnpgp-ambp` | 遊戲領域藍圖投影及完整性 |
| `cnpgp-production` | AES 接合及施工契約 |
| `cnpgp-procedural-assets` | AAF-CN 程序化資產 |
| `cnpgp-game-runtime` | 遊戲玩法及 Runtime |
| `cnpgp-observatory` | 實際畫面及結構化觀測 |
| `cnpgp-playtest-oracle` | 試玩、測試及品質驗收 |
| `cnpgp-diagnose-repair` | 研究、RCA、修補及回歸 |
| `cnpgp-capability-evolution` | DOGFOOD 及能力演進 |

十項是候選能力邊界，不必立即建立十份龐大的 SKILL.md。

優先重用 AES、CKRS、PA-ASES 已有通用能力，只新增真正缺少的遊戲領域知識。

## 16.2 Stack

| 層級 | 建議採用 |
|--------|--------|
| Native Agent | Codex |
| Engineering Control | AES |
| Blueprint Engineering | AES-AMBP／OpenSpec |
| Research／RCA | CKRS |
| Engineering Assurance | PA-ASES |
| Game Design Knowledge | GCA、Automated GDD、BMAD 等選擇性吸收 |
| Contract Validation | JSON Schema、TypeScript |
| Game Runtime | Three.js、WebGL2、TypeScript、Vite |
| Procedural Production | AAF-CN |
| Visual Observation | Asset／Game Observatory |
| Browser Playtest | Playwright |
| Rule Verification | Vitest、fast-check |
| Performance | CDP、Spector.js 等 |
| Evidence | AES Native Evidence＋遊戲領域跡證 |
| Evolution | Verified Experience、GEPA 按需、Git Worktree |

## 16.3 Production Profile

建議新增遊戲設計及首版品質的領域配置：

```json
{
  "design": {
    "authority": "canonical-gdd",
    "intentTraceability": "required",
    "activeSpecification": true,
    "gapClosure": "delegated",
    "coreIntentChanges": "owner-gated"
  },
  "blueprint": {
    "type": "CNPGP-AMBP",
    "base": "AES-AMBP",
    "completenessGate": true,
    "acceptanceCoverageRequired": true,
    "duplicateTaskAuthority": false
  },
  "execution": {
    "controller": "AES",
    "native": true,
    "orchestration": "outcome-driven-jit",
    "dynamicDAG": true,
    "impactDrivenRegression": true,
    "boundedRepair": true
  },
  "production": {
    "mode": "code-native-procedural",
    "runtimeLLM": false,
    "runtimeWAN": false,
    "visualGrounding": true
  },
  "delivery": {
    "target": "release-quality-demo",
    "grayboxDeliveryAllowed": false,
    "integratedPlaytestRequired": true,
    "humanQualityGate": true,
    "publicRelease": "owner-gated"
  },
  "evolution": {
    "captureEveryRun": true,
    "verifiedExperienceOnly": true,
    "candidateIsolation": true,
    "regressionRequired": true
  }
}
```

這是 CNPGP 領域配置候選，並非已經符合 AES 正式 Schema 的配置檔。

---

# 十七、DOGFOOD 如何進一步改善 AMBP 編制能力？

前回合的 DOGFOOD 不能只用於改善資產生成器及 Coding Skills。

更重要的是改善 **Intent-to-Blueprint Compiler 本身**。

例如，CNPGP 在第一次製作遊戲時發現：

| 真實生產問題 | 應累積的引擎能力 |
|--------|--------|
| GDD 忘記設計暫停 | 通用狀態完整性檢查 |
| UI 沒有錯誤回饋 | 互動契約補缺規則 |
| 動畫與戰鬥狀態不一致 | 動畫語義驗證器 |
| 玩家不知道下一步 | 玩家旅程審查方法 |
| 首局可以完成但無法重開 | Session Lifecycle 驗收 |
| 資產精美但戰場看不清 | RTS 可讀性 Oracle |
| 需求被新版覆蓋後重新出現 | Revoked Requirement Regression |
| 遊戲規則正確但缺乏決策價值 | Player Agency 評估方法 |

經過真實證據驗證及能力晉升後，下一款遊戲在編制 AMBP 時就能提前發現同類缺口。

這將形成三條互相增強的閉環。

## Design Intelligence Loop

原意 → 專業設計 → 缺口閉合 → GDD → AMBP

## Game Production Loop

施工 → 實跑 → 試玩 → 研究 → RCA → 修補 → 驗收

## Engine Evolution Loop

DOGFOOD → 經驗 → 能力編譯 → 回歸 → 正式晉升

---

**演進成果回饋至設計編譯器及遊戲生產引擎。**

下一款遊戲不必重新發現已經解決的設計與工程問題。

這才是真正具有累積效益的 AI-Native 遊戲生產引擎。

---

# 十八、建議建立 CNPGP-AMBP 專屬 Benchmark

要證明 CNPGP 不只是產出更長的 GDD，而是真的提升遊戲生產能力，必須建立對照實驗。

### 18.1 對照組

| 組別 | 生產方式 |
|--------|--------|
| A | Native Codex＋原始用戶需求 |
| B | Native Codex＋GDD |
| C | Native Codex＋AES-AMBP |
| D | Native Codex＋AES＋CNPGP-AMBP |

保持模型、硬體、任務、預算及產品驗收標準一致。

### 18.2 評估指標

| 指標 | 目的 |
|--------|--------|
| Intent Fidelity | 是否忠實承接用戶原意 |
| Requirement Coverage | 是否完整實現有效需求 |
| Design Gap Escape Rate | 有多少缺口逃過藍圖審查 |
| Integration Success | 各子系統是否真正整合 |
| Playability | 是否能完整遊玩 |
| Visual Quality | 是否達到原創美術品質 |
| Player Agency | 玩家是否具備真正決策價值 |
| Regression Rate | 修補是否破壞既有功能 |
| Human Intervention | 人類介入次數及時間 |
| Time to Accepted Demo | 產出合格 DEMO 所需時間 |
| Cost per Accepted Requirement | 每項合格需求的生產成本 |
| Capability Reuse | 已成熟能力的重用程度 |

其中最重要的不是 Agent 完成多少行程式碼，而是：

$$
\text{有效生產效率}
=
\frac{\text{通過獨立驗收的產品需求價值}}
{\text{設計、施工、修復及驗收總成本}}
$$

CNPGP-AMBP 必須證明它降低的是整體生產成本，而不是只將 Coding 成本轉移到文件編制及 Agent 審查成本。

---

# 十九、最佳工程落地順序

建議採用 Product-Driven Platform Engineering。

也就是讓《口牙爭霸》成為 CNPGP-AMBP 的第一個真實產品工作負載，而不是先花大量時間建立一套抽象、龐大、尚未製作過遊戲的通用引擎。

1. **P0｜AES Integration Qualification**
   
   確認 AES、PA-ASES、CKRS、AMBP、OpenSpec 的實際版本、授權、Schema、Native Host 及執行能力。
   
   不建立第二套工程控制器。
2. **P1｜Intent Compiler**
   
   使用《口牙爭霸》五份文件建立有效原意、需求追溯、歷史撤銷及衝突裁決。
3. **P2｜CNPGP-AMBP Compiler**
   
   將現有 GDD 及核心玩法規格投影為遊戲領域契約、驗收義務、依賴及品質標準。
4. **P3｜Production Harness**
   
   接合 Three.js、AAF-CN、Observatory、Playwright、Vitest、fast-check 及跡證。
5. **P4｜Native E2E Vertical Slice**
   
   完成原創高質感角色、場景、戰場、決策、戰鬥、撤離、結算及再次出征。
6. **P5｜Release-Quality Demo**
   
   執行全部本版驗收、真實試玩、視覺品質、效能、授權及封裝門禁。
7. **P6｜DOGFOOD Evolution**
   
   將真實生產問題轉化為可重用的設計能力、Skills、生成器及驗證器。
8. **P7｜Cross-Game Qualification**
   
   使用不同遊戲類型驗證哪些能力真正具有通用性，再正式晉升為 CNPGP Engine 共用能力。

這樣可以避免在第一款遊戲尚未完成前，就過度抽象化引擎。

---

## 二十、哪些部分應重用，哪些部分值得自主開發？

| 能力 | 裁決 |
|--------|--------|
| Agent Scheduler | 重用 AES／Native |
| 工程 AMBP 基礎 | 重用 AES |
| 通用研究 | 重用 CKRS |
| 通用工程 RCA | 重用既有工程能力 |
| 規格變更治理 | 重用 OpenSpec |
| 通用遊戲設計模板 | 吸收 GCA、BMAD、GameStudio |
| GDD 數值同步 | 吸收 Automated GDD |
| 瀏覽器操作及 Trace | 重用 Playwright |
| 程式及性質測試 | 重用 Vitest、fast-check |
| 遊戲渲染引擎 | 重用 Three.js |
| 用戶原意至遊戲契約投影 | **CNPGP 核心研發** |
| 遊戲領域設計缺口閉合 | **CNPGP 核心研發** |
| 程序化遊戲生成能力 | **CNPGP 核心研發及外部重用** |
| 玩家旅程與多 Oracle 驗收 | **CNPGP 核心整合能力** |
| 遊戲生產 DOGFOOD | **CNPGP 核心領域能力** |

CNPGP 真正值得投入研發的，不是外界已經成熟的通用 Agent 基礎設施，而是將這些基礎設施轉化為能夠忠實理解、製作、試玩及驗收遊戲的領域能力。

---

# 二十一、客觀可落地性與價值鑑定

技術目標

落地性

價值

定性工程適配度評估，不是實測成功機率。

### 最終 GO／NO-GO 裁決

| 設計方向 | 裁決 |
|--------|--------|
| 建立 CNPGP-AMBP | **GO** |
| 建立 Intent-to-Blueprint Compiler | **GO** |
| 自動專業設計補缺 | **GO，授權分級** |
| 100% 已知有效需求追溯 | **GO** |
| 完整遊戲領域契約 | **GO** |
| AES Native JIT Orchestration | **GO** |
| 動態 DAG 與受控修復 Loop | **GO** |
| 首版可發布級 DEMO 品質 | **GO，正式產品目標** |
| DOGFOOD 改善 AMBP 編制 | **GO** |
| 重複建立通用 Agent Framework | **NO-GO** |
| 固定大量 Agent 及強制流水線 | **NO-GO** |
| 灰盒原型冒充正式 DEMO | **NO-GO** |
| 宣稱可保證絕對理解用戶思想 | **NO-GO** |
| 未經真人驗收宣稱主觀品質已通過 | **NO-GO** |

---

## 二十二、CKRS 研究執行與證據限制

**本次研究狀態：LIMITED。**

本次已實際載入 CKRS Research 與 Technical Investigation Skills，重新檢視五份《口牙爭霸》專案文件的相關原始內容，並進行網路搜尋、近期 arXiv 研究、GitHub 專案、技術文章、影片及教學的交叉比對。

仍有以下限制：

- 本次環境未找到可執行的 CKRS CLI，因此沒有完成正式 CKRS 動態 DAG、Evidence Verify、Challenge、Report Audit 及 Manifest Verify。
- 五份專案文件已進行原始內容及重點規格檢索，但尚未完成逐句全量語義覆蓋稽核。
- 近期研究的結果來自公開論文摘要及研究頁面，未獨立重現其實驗。
- 外部 GitHub 工具已檢視公開文件及部分契約內容，尚未全部安裝、執行、審計及比較。
- 本次沒有重新取得 AES 最新完整原始碼及正式 AMBP Schema，故 CNPGP-AMBP 接合方案仍屬候選工程設計。
- 近期影片依公開說明及教學內容分析，未逐影格完成影片審查。
- Intent Compiler、十六個 AMBP 領域、D0-D4 授權分類及新增 Skills，都是本報告提出的候選設計，尚未獲主人正式批准。
- 本次沒有修改任何正式 GDD、AES 或 CNPGP 原始碼，也沒有實際生成遊戲。

因此，本次研究足以支持架構方向及優先順序的工程裁決，但不足以認證 CNPGP 已具備全自主、可發布級遊戲生產能力。

---

# 二十三、最終 CNPGP Engine 完整架構

## User Intent

原始設計意圖、需求、偏好、禁止事項

**CNPGP Design Intelligence**

Intent Compiler · Professional Design · Gap Closure

# GDD → CNPGP-AMBP

產品權威、遊戲契約、品質、驗收、施工義務

# AES Native Control Plane

# CNPGP Engine

Code-Native · Visual-Grounded · Contract-Integrated

**Product Delivery**

整合驗收、可發布 DEMO

**DOGFOOD Evolution**

跡證、經驗、能力升級

## Release-Quality Game Demo

符合用戶設計原意的完整首版遊戲

---

# 二十四、最終結論

主人真正需要的，並不是一套能夠將 Prompt 轉成遊戲程式碼的 AI 工具。

而是一套能夠承接完整產品意圖，具備專業遊戲設計能力、工程編譯能力、真實生產能力、獨立品質驗收能力，以及持續自我演進能力的 AI-Native Game Production Engine。

建議將 CNPGP 的最終核心原則收斂為八項：

| 原則 | 意義 |
|--------|--------|
| Intent-Faithful | 忠實承接用戶設計原意 |
| Design-Complete | 專業補足已知設計缺口 |
| Agent-Ready | 藍圖可直接交付 Agent 施工 |
| Code-Native | 以代碼及程序化生成為核心 |
| Visual-Grounded | 以真實遊戲畫面及體驗為依據 |
| Contract-Integrated | 最大化重用現有成熟工具 |
| Evidence-Driven | 以獨立跡證判定工程結果 |
| Self-Evolving | 持續累積成熟遊戲生產能力 |

最終形成的完整技術路線是：

**用戶設計原意 → 專業設計補缺 → 完整 GDD → CNPGP-AMBP → AES Native E2E → 可發布級 DEMO → DOGFOOD 引擎演進。**

其中最重要的三項核心研發能力是：

1. **Intent-to-Blueprint Compiler**：解決用戶原意到完整遊戲設計的問題。
2. **CNPGP-AMBP**：解決完整遊戲設計到可自主施工、可驗收工程藍圖的問題。
3. **Evidence-Driven Production &amp; Evolution**：解決遊戲施工、品質改善、交付及引擎能力持續累積的問題。

這三項能力加上 AES 既有通用工程治理，才構成 CNPGP 相對於一般 AI 遊戲生成工具的真正差異化價值。

下一階段應將前面所有研究成果正式收斂成一份 **《CNPGP Engine v0.1.0 - Master Architecture &amp; Agent-Ready Master Blueprint Package》**，並直接使用《口牙爭霸》作為首個參考實作，而不是繼續無限制增加新的抽象框架。

## Prompt:
2026/12/20 下午11:11:01

你必須掛載使用「」外掛程式+對應工具鏈，再執行以下研究任務。

任務目標：
你必須整合前回合的「 鑑定、分析、評估、規劃 」，再進行以下項目的「研究分析 + 交叉比對 + 鑑定評估」：
"
「特別是 AES 已有 AMBP、Goal、Plan、OpenSpec Task 及 Evidence 等機制，CNPGP 應擴充既有結構，而不是另外複製一套。」→所以CNPGP該如何和AES達成良好協作?以CNPGP的角度制定雙方對AI遊戲製作的專屬協作契約，並內嵌CNPGP，只要每次使用CNPGP，AGNENT都會依照契約自動使用AES嗎?

CNPGP如何以協作契約，最大化善用AES 的CKRS、PA-ASES、SBB、AIKD....等等全功能套件+對應工具鏈，對應在AI AGENT 全自動遊戲製作的各方面/各環節?

CNPGP需要啥另外安裝的外界現有可用AI遊戲製作工具鏈?
"

任務要求：

你必須針對以上項目，進行網路搜索"2026年11月1日"以後相關主題的最新資料，並對「搜索資料」進行「研究分析+交叉比對」。

你必須針對任務目標，對全部相關資料進行「研究分析+交叉比對」，再進行客觀公正、不帶預設立場的鑑定、評估、高信心度裁決，不可用"如果、可能、須測試"的角度回答，最後以文字提出完整報告。

## Response:
2026/12/20 下午11:11:16 · gpt-6-2

> **整理 AES 專案內容**
>
> 
>
> **整理並檢視 AES 專案及結案文件內容**
>
> 
>
> **檢視 AES 鎖定檔案內容**
>
> 
>
> **⁨已搜尋⁩ ⁨⁨7⁩ 個網站⁩**
>
> 
>
> **搜尋資料檔案中的技術關鍵字**
>
> 
>
> **搜尋資料檔案中的技術關鍵字**
>
>
> **已執行工作**
>
> 
>
> **正在讀取 AES 專案目標文件**
>
> 
>
> **擷取並檢視 AES 藍圖、目標、流程與授權文件**
>
> 
>
> **擷取 AES 主藍圖內容**
>
> 
>
> **檢視 AES 工作流程技能文件**
>
> 
>
> **⁨已搜尋⁩ ⁨⁨4⁩ 個網站⁩**
>
> 
>
> 處理時間為 1m 1s

# CNPGP × AES 專屬協作契約、全功能工具鏈整合與 AI-Native 遊戲生產架構研究報告

## 一、核心架構裁決

**CNPGP 應內嵌一份正式、可執行、具備版本治理的 AES 協作契約，使 AES 成為 CNPGP 預設且必要的工程執行控制層，而 CNPGP 則成為 AES 的專業遊戲生產領域擴充。**

但這不應只是寫在 `SKILL.md` 裡的一段「請 Agent 使用 AES」的提示詞，而應同時具備機器可讀契約、能力發現、版本相容性檢查、任務接合、權限治理及執行跡證。

雙方應形成以下分工：

| 系統 | 核心定位 |
|--------|--------|
| AES | 通用 AI Agent 工程執行與治理控制層 |
| CNPGP | 專業 AI-Native 遊戲設計、生產及演進引擎 |
| CNPGP-AMBP | 遊戲領域的 Agent-Ready 總體工程藍圖 |
| AAF-CN | Code-Native 程序化遊戲資產生產 |
| Observatory | 遊戲資產及 Runtime 多模態觀測 |
| Game Oracle | 遊戲規則、體驗及品質驗收 |
| DOGFOOD | 以真實生產跡證驅動雙方能力演進 |

最重要的原則是：**AES 已經具備的通用工程能力，CNPGP 不再重複開發；AES 尚未具備的遊戲領域能力，才由 CNPGP 建立或整合外部工具。**

## 二、AES 最新版本的實際能力與重要限制

本回合已重新透過 GitHub 讀取 AES 原始專案的 README、Integration Lock、Joint Profile、Reuse Decisions 及 CLOSEOUT，而不是單純沿用前回合對 AES 的描述。

這次讀取發現一項非常重要的架構事實：**AES 已於今天（2026 年 12 月 20 日）完成 v0.5.0 的主用版本升格及發布。**

### 2.1 AES 正式研究基線

| 項目 | 實際狀態 |
|--------|--------|
| AES | v0.5.0 |
| AMBP Revision | 2026.12.20-r6 |
| PA-ASES Blueprint Compiler | 0.3.4 |
| PA-ASES FDE Stack | 0.1.0 |
| CKRS | 0.5.0 |
| Active Profile | `aes-joint` |
| Native Runtime | Codex |
| R2-P0～R2-P7 | 已實作、本機測試 |
| R2-P7-PG | Owner 已批准升格 |
| R2-P8 | PLANNED |
| 本機測試紀錄 | 145 passed、1 skipped |
| Host Attestation | 尚未取得 |
| PA-ASES J5 | Pending |
| CKRS／AES 授權 | Pending |

原始證據：

- [github.com](https://github.com/shw097-team/AES/releases/tag/v0.5.0?utm_source=chatgpt.com)
- [github.com](https://github.com/shw097-team/AES/blob/v0.5.0/CLOSEOUT.md?utm_source=chatgpt.com)
- [github.com](https://github.com/shw097-team/AES/blob/v0.5.0/core/AES.lock.json?utm_source=chatgpt.com)
- [github.com](https://github.com/shw097-team/AES/blob/v0.5.0/core/profiles/aes-joint.json?utm_source=chatgpt.com)
- [github.com](https://github.com/shw097-team/AES/blob/v0.5.0/docs/REUSE-DECISIONS.md?utm_source=chatgpt.com)

以上測試數字為 AES 專案自身交付紀錄，並非本回合獨立重跑的測試結果。

### 2.2 最重要的新發現：SBB、AIKD 等能力的狀態

AES 的 `docs/REUSE-DECISIONS.md` 明確記載：

> R2-P8：OIRP/AIKD/SBB/RCA/CEE/CI 各自 CR、可選、不阻塞核心。

這代表必須區分兩件事：

第一，相關能力在 PA-ASES、CKRS 或歷史設計中存在。

第二，相關能力已經完成 AES v0.5.0 的正式統一接合。

兩者不能畫上等號。

因此，CNPGP 協作契約應具備**能力級別的發現與接合機制**，而不是假定只要安裝 AES，所有歷史模組及擴充能力就已經具備可直接呼叫的正式接口。

### 2.3 AES 現行工程治理紅線

CNPGP 必須繼承以下限制：

| AES 現行規範 | CNPGP 必須遵守 |
|--------|--------|
| 單一 Active Profile Family | 不建立第二套 AES 執行 Profile |
| AMBP／OpenSpec 為任務權威 | 不另建可獨立修改的任務系統 |
| Native Plan 為執行視圖 | 不將 CNPGP DAG 變成第二份權威計畫 |
| Main 為唯一 Canonical Writer | 不允許多 Agent 任意修改共用規格 |
| 最大同時活動子代理數 3 | 遊戲專業分工按需調度 |
| 最大交付輪次 3 | 不建立無限自我修復循環 |
| 同一根因最多 2 種策略 | 避免重複無效修補 |
| CKRS 0.5.0 唯一基線 | 不自行升級至已知反例版本 |
| Native Direct 屬合作式約束 | 不冒充機器強制執行 |
| Release Separate | 遊戲完成不等於授權發布 |

這些限制直接決定 CNPGP 的協作契約應該如何設計。

---

## 三、2026 年 11 月以後的外部工具鏈研究

本回合搜尋結果中，有幾項與 CNPGP 的技術方向直接吻合，也有一些看似適合、實際上會造成架構衝突的工具。

### 3.1 AI Game Developer：Code-First＋Live Playtest

2026 年 11 月 15 日發布的技術文章：

[ai-game.dev](https://ai-game.dev/blog/threejs-game-development-with-ai?utm_source=chatgpt.com)

該產品已將 Three.js、TypeScript、Vite、即時遊戲畫面、Agent 操作、截圖及試玩整合至同一個開發環境。Agent 可以直接觀察運行中的遊戲，而不只是閱讀程式碼。\[[Three.js Game Development with AI — Build and Play Web Games Next to the Chat](https://ai-game.dev/blog/threejs-game-development-with-ai?utm_source=chatgpt.com); [Web Game Engines: Three.js vs Babylon.js vs Phaser vs PlayCanvas](https://ai-game.dev/blog/web-game-engines-comparison?utm_source=chatgpt.com)\]

**對 CNPGP 的價值：高。**

這個案例支持前回合的 Game Observatory 架構。不過，CNPGP 已選擇 AES＋Codex 作為執行控制層，因此沒有必要再安裝整套帶有內建 Agent 的桌面開發環境。

應吸收的是：

- 自動啟動遊戲 Runtime。
- Agent 操作遊戲的能力。
- 真實畫面與結構化狀態觀測。
- 自動化試玩及失敗回饋。

### 3.2 Three.js Game Skills：優先整合的外部遊戲專業套件

[github.com](https://github.com/majidmanzarpour/threejs-game-skills?utm_source=chatgpt.com)

目前公開版本提供十項 Skills，涵蓋遊戲施工、視覺、VFX、UI、資產、音訊、除錯及發布驗證，並提供 TypeScript VFX Toolkit、種子隨機數、Playwright 測試模板及可重現試玩接口。

它也支援 Codex，不要求特定模型或付費 API Key。\[[GitHub - majidmanzarpour/threejs-game-skills: Agent skills for building playable, polished Three.js browser games with gameplay, AAA-style graphics, UI, QA, and optional AI-generated 3D, image, and audio assets.](https://github.com/majidmanzarpour/threejs-game-skills?utm_source=chatgpt.com); [threejs-game-skills/AGENTS.md at main · majidmanzarpour/threejs-game-skills](https://github.com/majidmanzarpour/threejs-game-skills/blob/main/AGENTS.md?utm_source=chatgpt.com)\]

2026 年 12 月發布的外部工具彙整亦列出其程序化材質、閃電、拖尾、碎片、Shader、後處理、確定性動畫時間軸及 GPU 診斷能力。\[[GitHub - arenagroove/awesome-creative-dev-tools: A curated archive of agent skills, MCP servers, developer tools, creative coding resources, and technical references.](https://github.com/arenagroove/awesome-creative-dev-tools?utm_source=chatgpt.com)\]

**裁決：優先選擇性整合，而非完整接管 CNPGP。**

| 外部 Skill | CNPGP 重用方式 |
|--------|--------|
| `threejs-gameplay-systems` | 遊戲系統及 Runtime 知識 |
| `threejs-aaa-graphics-builder` | 程序化視覺、材質、光影 |
| `threejs-game-ui-designer` | UI／UX 生產 |
| `threejs-debug-profiler` | Observatory 診斷 |
| `threejs-qa-release` | 遊戲品質及發布檢查 |
| AAA VFX Toolkit | AAF-CN 視覺特效生成 |
| `threejs-game-director` | 參考其專業路由方法，不啟用第二控制器 |
| 外部 3D／Image／Audio Generator | 依 CNPGP 資產政策選擇性授權 |

尤其值得重用的是其可執行 VFX 程式、測試模板及遊戲工程腳手架，而不只是 Prompt。

### 3.3 wolffe/three.js-skills：高度符合 CNPGP，但存在技術衝突

[github.com](https://github.com/wolffe/three.js-skills?utm_source=chatgpt.com)

2026 年 12 月 16 日左右發布的工具介紹顯示，這套 Skills 包含約 30 項專業能力，涵蓋程序化幾何、材質、角色、地形、天候、植被、水體及物理。

最值得注意的是，該專案明確採用 **Everything is generated by code** 的方向，不載入外部模型檔案。\[[GitHub - wolffe/three.js-skills: Specialist Three.js skills for Cursor, Claude Code, Codex. Geometry, shaders, materials, particles, fluids, and more.](https://github.com/wolffe/three.js-skills?utm_source=chatgpt.com); [Three.js-Skills](https://directedgames.com/tools/threejs-skills/?utm_source=chatgpt.com)\]

這與前回合的 CNPGP 技術選型高度吻合。

但它採用 Three.js r187、WebGPU、TSL，沒有 WebGL2 fallback。

而《口牙爭霸》GDD L533、L1027 明確要求 WebGL2 為基線。

因此：

| 項目 | 裁決 |
|--------|--------|
| 程序化生成算法 | 優先研究重用 |
| 角色及場景生成方法 | 優先研究重用 |
| 專業 Skills 結構 | 值得吸收 |
| WebGPU-only Runtime | 不納入《口牙爭霸》首版基線 |
| Jolt Physics | 不與現有 Rapier 路線無條件並行 |
| 完整套件直接安裝 | 不推薦 |

這正是 AES＋CKRS＋CNPGP 協作契約應發揮作用的地方：不是看到優秀工具就安裝，而是先判定其能力、依賴及產品相容性，再吸收真正需要的部分。

### 3.4 ThreeNative：值得借鑑的工具分層

[threenative.com](https://threenative.com/?utm_source=chatgpt.com)

該方案提供六類 MCP 工具能力：

| 工具類別 | 對應 CNPGP |
|--------|--------|
| Assets | AAF-CN |
| Terrain | World Generator |
| Sculpt | Visual Quality Oracle |
| Engine | Runtime Capability Discovery |
| Animation | Animation Observatory |
| DevTools | Game Observatory |

它已公開展示將資產、動畫、地形、視覺品質、試玩及效能分析包裝成 Agent 可調用工具的架構。\[[ThreeNative · AI 3D game engine: Three.js, WebGPU and native](https://threenative.com/?utm_source=chatgpt.com)\]

但它同時引入 WebGPU 及自己的引擎技術，因此不適合直接替代《口牙爭霸》已確立的 Runtime。

**裁決：借鑑工具能力分層，不引入第二遊戲引擎。**

### 3.5 最新研究的整體意義

本回合可直接確認的近期資料支持三項方向：

第一，Code-First Three.js 遊戲開發與 Agent 實際試玩整合，已經有公開實務方案。

第二，專業遊戲 Skills 已開始提供可執行程式、測試工具及生成器，不再只是文字知識。

第三，程序化資產、遊戲觀測及品質驗收可以分別封裝為 Agent 工具。

但這些資料沒有證明任何現成套件已經完整解決 CNPGP 所追求的「原意→完整 AMBP→自主生產→發布級 DEMO→持續演進」。

CNPGP 仍具有明確的整合研發價值。

---

## 四、CNPGP 與 AES 的最佳協作架構

建議正式建立：

**CAC - CNPGP-AES Collaboration Contract**

中文：CNPGP 與 AES 專屬工程協作契約。

這是本報告提出的候選名稱，並非現有 AES 官方契約名稱。

### 4.1 協作架構

```text
User Intent
    │
    ▼
CNPGP Skills-Plugin
    │
    ├── Intent-to-Blueprint
    ├── Professional Game Design
    ├── CNPGP-AMBP Domain Extension
    └── CAC 協作契約
           │
           ▼
    AES Native Control Plane
           │
           ├── Native Goal / Plan / Worktree
           ├── PA-ASES Blueprint Compiler
           ├── PA-ASES FDE Stack
           ├── CKRS Research / Investigation
           ├── Execution Grant / Evidence
           └── 已獲准的擴充能力
                  │
                  ▼
    CNPGP Game Production Stack
           │
           ├── AAF-CN
           ├── Game Runtime
           ├── Asset Observatory
           ├── Game Observatory
           ├── Game Oracle
           └── External Tool Providers
                  │
                  ▼
    Release-Quality Game Demo
                  │
                  ▼
    Evidence / DOGFOOD / Evolution
```

CNPGP 與 AES 應當是兩個獨立產品，但在 CNPGP 遊戲生產模式下形成明確的依賴關係。

| 關係 | 裁決 |
|--------|--------|
| CNPGP 依賴 AES | 是 |
| AES 依賴 CNPGP | 否 |
| CNPGP 複製 AES 原始碼 | 否 |
| CNPGP 內嵌 AES 協作契約 | 是 |
| CNPGP 自動啟用 AES | 是，作為設計義務 |
| CNPGP 修改 AES 核心規範 | 否 |
| AES 管理 CNPGP 工程執行 | 是 |
| CNPGP 定義遊戲專業驗收 | 是 |
| 雙方各自維護獨立任務權威 | 否 |

如此可以讓 AES 繼續服務其他通用 Coding、研究及工程任務，而 CNPGP 專注於遊戲領域。

### 4.2 不應將 CNPGP 建成 AES 的第四個內部 Plugin

AES 現行設計明確限定三個既有 Plugin、一個 Active Profile Family 及一個 CLI。

因此，建議採用：

**AES External Domain Consumer（AES 外部領域使用者）模式。**

CNPGP 是外部獨立 Skills-Plugin，透過協作契約調用 AES，而不是將自身直接加入 AES 核心 Plugin Registry。

這樣不需要破壞 AES 的現行三 Plugin 架構，也能讓 CNPGP 獨立版本化、獨立演進及重用。

---

# 五、如何讓每次使用 CNPGP，Agent 都自動使用 AES？

答案是：**建立三層強制接合，而不是只依靠 Prompt。**

## 5.1 第一層：Skill Activation Contract

CNPGP 主入口 Skill 必須明確宣告 AES 是正式工程模式的必要依賴。

候選規範：

```markdown
# CNPGP Activation Contract

When CNPGP is invoked:

1. Discover the installed AES runtime.
2. Read the CNPGP-AES collaboration contract.
3. Verify the admitted AES version and profile.
4. Load aes-workflow.
5. Bind the user's objective to the existing AES goal.
6. Select the appropriate AES execution mode.
7. Route all managed game-production tasks through AES.
8. Record execution and verification evidence.
9. Do not silently bypass missing mandatory capabilities.
```

這一層負責讓 Agent 知道如何協作。

但單靠 Skill 指令，無法保證 Agent 不會漏掉某個步驟。

## 5.2 第二層：Executable Dependency Gate

CNPGP 必須具備薄型啟用檢查器，重用 AES 已有的：

```text
aes version
aes doctor
aes profile show
aes host-probe
```

檢查以下內容：

| 檢查項目 | 不合格處置 |
|--------|--------|
| AES 是否存在 | BLOCKED\_DEPENDENCY |
| AES 版本是否獲准 | BLOCKED\_VERSION |
| Active Profile 是否正確 | BLOCKED\_PROFILE |
| CKRS 版本是否正確 | BLOCKED\_RESEARCH\_PROVIDER |
| PA-ASES 必需能力是否存在 | BLOCKED\_ASSURANCE |
| Native Host 能力是否符合 | BLOCKED\_HOST\_CAPABILITY |
| 必需授權是否存在 | BLOCKED\_AUTHORIZATION |
| 必需工具是否可用 | BLOCKED\_TOOLCHAIN |

上述 `BLOCKED_*` 是建議的 CNPGP 領域狀態，應映射至 AES 正式狀態，而不是擅自擴充 AES Schema。

## 5.3 第三層：Execution Grant 與 Evidence Gate

正式施工必須重用 AES 已有的執行授權能力。

AES v0.5.0 已提供以下接口：

```text
aes plan bind-goal
aes plan import-native
aes orchestrate activate
aes orchestrate next
aes orchestrate grant
aes orchestrate verify-grant
aes orchestrate record-result
aes orchestrate verify-accept
```

CNPGP 的資產生成器、測試工具、程式施工 Adapter 等受管制操作，可以在執行前檢查 AES Grant。

這樣，即使 Agent 忘記執行協作步驟，受管制的工具也能拒絕施工。

但必須注意：AES 自己的原始規範已明確指出，Native Direct Tool Calls 仍屬合作式約束。

因此，**CNPGP 可以做到受管制工具路徑的機器強制接合，不能宣稱所有 Agent 原生工具呼叫都已被攔截。**

正式驗收必須保留這項邊界。

## 5.4 自動使用 AES，不代表每次都使用 AES 的全部功能

這是效率最大化的關鍵。

| 用戶任務 | 建議 AES 模式 |
|--------|--------|
| 修改一個 UI 文字 | M0 |
| 修正單一低風險視覺問題 | M0／M1 |
| 製作狐狸士兵生成器 | M1／M2 |
| 建立完整 RTS 戰場 | M2 |
| 編制完整 CNPGP-AMBP | M2／M3 |
| 修改核心戰鬥及存檔規則 | M3 |
| 完整 DEMO 交付驗收 | M3 |
| 評估 CNPGP 工程效率 | M4 |

以上是 CNPGP 的候選模式選擇策略，最終仍由 AES 現行 Activation Contract 及風險規則決定。

正確做法是：

**每次啟用 CNPGP 都遵循 AES 協作契約，但只按需啟用當前任務真正需要的 AES 能力。**

---

## 六、CNPGP-AMBP 如何與 AES-AMBP 共存？

這裡需要對前回合提出的 Intent-to-Blueprint Compiler 作一項重要修正。

AES 已經重用 PA-ASES Blueprint Compiler 0.3.4，且明確禁止自行建立第二個 AMBP Compiler、Bundle 格式及 Digest 規則。

因此，CNPGP 不應自行開發另一套完整的通用 Blueprint Compiler。

### 6.1 正確分工

| 能力 | 權責 |
|--------|--------|
| 理解遊戲原始設計意圖 | CNPGP |
| 專業遊戲設計補缺 | CNPGP |
| GDD 編制 | CNPGP |
| 遊戲領域契約生成 | CNPGP |
| AMBP 通用編譯 | PA-ASES Blueprint Compiler |
| AMBP Bundle／Digest | PA-ASES |
| 工程任務與依賴接合 | AES |
| 遊戲品質驗收定義 | CNPGP |
| 工程驗收及交付治理 | AES＋PA-ASES |

### 6.2 CNPGP-AMBP 應成為 Domain Extension

AES 已有四個 PACK 的 AMBP 結構。

CNPGP 可以將前回合提出的十六個遊戲領域，投影至既有四 PACK。

| 既有 PACK | CNPGP 領域內容 |
|--------|--------|
| PACK 01：Intent &amp; Outcomes | 用戶原意、遊戲定位、核心幻想、產品範圍 |
| PACK 02 | 遊戲設計、玩法、系統、UI／UX、美術及音訊契約 |
| PACK 03 | 技術架構、Runtime、AAF-CN、工具鏈、資產生產 |
| PACK 04：Implementation &amp; Verification | 施工義務、試玩、Oracle、品質、交付、證據 |

PACK 02、03 的實際欄位及名稱應以 PA-ASES Compiler 正式 Schema 為準，上表為邏輯映射提案。

### 6.3 最重要的差異

CNPGP 所謂的 Intent-to-Blueprint Compiler，應收斂為：

**Game Design Semantic Frontend＋AMBP Domain Adapter。**

它負責遊戲設計語義、專業補缺及契約投影；真正的通用 AMBP 編譯仍交給 PA-ASES。

這能保留前回合的核心價值，又避免重新造輪子。

---

# 七、如何最大化善用 AES 全功能套件？

CNPGP 不應只把 AES 當成 Coding Agent 的任務管理器，而應將其各項工程能力映射至遊戲生產的完整生命週期。

## 7.1 AES 能力與 CNPGP 遊戲生產映射

| AES 能力 | CNPGP 對應應用 | 整合優先級 |
|--------|--------|--------|
| CKRS Research | 遊戲設計、技術、美術、工具鏈研究 | P0 |
| CKRS Technical Investigation | 遊戲 Bug、效能、資產缺陷、RCA | P0 |
| PA-ASES Blueprint Compiler | CNPGP-AMBP 編譯 | P0 |
| PA-ASES FDE Execute | 遊戲工程施工 | P0 |
| PA-ASES FDE Assure | 工程驗收及證據治理 | P0 |
| PA-ASES FDE Deliver | DEMO 封裝及交付 | P0 |
| Native Goal／Plan | 遊戲生產目標與施工計畫 | P0 |
| Native Subagent／Worktree | 遊戲專業並行施工 | P0 |
| Execution Grant／Lane Lease | 施工權限與範圍治理 | P0 |
| Evidence／Manifest | 遊戲生產及驗收跡證 | P0 |
| RoundGuard／Effect | 修補循環、操作冪等性 | P0 |
| SBB | 候選：遊戲專業 Skills 生產及改善 | P1 |
| AIKD | 候選：遊戲知識及已驗證經驗沉澱 | P1 |
| OIRP | 候選：依正式契約映射意圖及結果治理 | P1 |
| RCA 擴充 | 候選：深化根因及修復知識 | P1 |
| CEE | 生產效率及引擎能力描述性比較 | P2 |

P0 代表 CNPGP 基礎接合；P1 代表擴充接合；P2 代表後續能力成熟度評估。

SBB、AIKD、OIRP 的具體映射是候選設計。目前取得的 AES v0.5.0 原始資料只足以確認它們屬於 R2-P8 規劃範圍，不足以認定其完整 CLI、資料 Schema、正式能力及接合方式。

不應為了讓架構看起來完整而虛構這些模組的功能。

---

## 八、CKRS × CNPGP：遊戲領域研究及技術調查

CKRS 不應只是偶爾使用的網路搜尋工具。

它應成為 CNPGP 在遇到知識缺口、技術缺口及實際工程缺陷時的統一研究入口。

### 8.1 遊戲製作各階段的 CKRS 應用

| 遊戲生產環節 | CKRS 研究內容 |
|--------|--------|
| 原始意圖分析 | 類似遊戲、玩家需求、產品定位 |
| GDD 編制 | 遊戲設計方法、機制、規則 |
| 設計補缺 | 成熟遊戲的相關設計解法 |
| UI／UX | 玩家認知、資訊架構、操作回饋 |
| 美術設計 | 風格、構圖、色彩、角色辨識 |
| 程序化資產 | Geometry、SDF、CSG、Shader、動畫 |
| 遊戲 AI | Utility AI、FSM、BT、導航、群體行為 |
| Runtime | Three.js、WebGL2、瀏覽器技術 |
| 效能 | Instancing、LOD、Worker、GPU Profiling |
| QA | 性質測試、模型測試、試玩方法 |
| RCA | 實際錯誤、版本、重現、反例 |
| 引擎演進 | 新工具、新研究、新 Provider |

### 8.2 建立 Game Research Contract

CNPGP 不需要另建遊戲研究引擎，而是提供 CKRS 專用的領域研究模板。

例如：

```yaml
research_type: procedural-character-generation

product:
  project: kouya
  authority: canonical-gdd

objective:
  - 生成原創擬人化動物角色
  - 支援骨架及動畫
  - 符合RTS相機可讀性
  - 保持WebGL2相容性

constraints:
  code_native: required
  runtime_llm: forbidden
  runtime_wan: forbidden
  external_media: owner_gated

comparison_axes:
  - visual_quality
  - reproducibility
  - geometry_quality
  - animation_support
  - runtime_performance
  - license
  - agent_operability

expected_output:
  - candidate_inventory
  - source_evidence
  - counterevidence
  - integration_recommendation
```

這是 CNPGP 傳給研究層的領域需求示意，不是 CKRS 已驗證的正式輸入 Schema。

### 8.3 CKRS 應按需觸發

不需要每次產生一棵樹、一個按鈕或一個音效，都重新進行網路研究。

建議採用以下策略：

| 狀況 | 行動 |
|--------|--------|
| 已有經驗證的生成器 | 直接重用 |
| 已有合格 Provider | 直接調用 |
| 首次遇到新技術 | CKRS Research |
| 現有方法無法滿足品質 | CKRS 比較替代方案 |
| 出現真實工程錯誤 | CKRS Technical Investigation |
| 外部工具出現新版本 | CKRS 版本及相容性調查 |
| 同類缺陷反覆發生 | DOGFOOD 能力改善 |

如此才能真正達成 JIT Research，而不是讓研究成本拖慢整個遊戲生產流程。

---

# 九、PA-ASES × CNPGP：從藍圖到正式遊戲交付

PA-ASES 是 CNPGP 最重要的工程重用對象之一。

## 9.1 Blueprint Compiler

CNPGP 應負責將遊戲專業設計轉換為 PA-ASES 可以接收的資料。

例如《口牙爭霸》的：

- 遊戲規則及狀態機。
- 副官三選決策。
- 自主士兵行為。
- 戰場、撤離及軍團持續性。
- UI／UX 場景契約。
- 角色、材質、動畫及音訊品質。
- 實際遊戲驗收門禁。

由 CNPGP 產出遊戲領域語義，再交給既有 PA-ASES Blueprint Compiler 編譯，而不是自行建立通用編譯器。

## 9.2 FDE Execute

PA-ASES FDE Execute 應承接 CNPGP 的工程施工義務。

| CNPGP 工作類型 | 施工內容 |
|--------|--------|
| Gameplay | 遊戲規則、事件、狀態機 |
| Simulation | 自主軍團、戰鬥及權威狀態 |
| Rendering | 相機、地形、角色、光影 |
| Procedural Assets | 生成器、模型、材質、骨架 |
| UI／UX | HUD、選單、教學、互動 |
| Audio | 程序化音訊及事件回饋 |
| Storage | 存檔、版本、恢復 |
| QA | 測試、重播、反例 |
| Optimization | 效能及資源使用 |

CNPGP 提供專業施工能力，AES／PA-ASES 管理施工授權、範圍、狀態及驗收。

## 9.3 FDE Assure

CNPGP 的 Game Oracle 不應取代 PA-ASES Assure。

兩者的責任不同。

| CNPGP Game Oracle | PA-ASES Assure |
|--------|--------|
| 遊戲是否符合玩法 | 工程驗收流程是否合規 |
| 畫面是否符合美術規格 | 證據是否完整有效 |
| 動畫是否正確 | 測試是否對應需求 |
| 玩家能否完成遊戲 | 施工義務是否全部閉合 |
| 效能是否達標 | 是否具備交付條件 |

CNPGP 產生遊戲領域驗收結果，PA-ASES 接收並治理相關證據。

## 9.4 FDE Deliver

最終交付應包括：

| 交付物 | 責任 |
|--------|--------|
| 可執行遊戲 DEMO | CNPGP |
| 完整原始碼 | CNPGP |
| 程序化生成器 | CNPGP |
| GDD／CNPGP-AMBP | CNPGP＋PA-ASES |
| 測試及試玩證據 | CNPGP Game Oracle |
| 工程驗收紀錄 | AES＋PA-ASES |
| 交付 Manifest | AES／PA-ASES |
| 已知限制及回滾資訊 | AES＋CNPGP |

不應由 CNPGP 再建立一套與 FDE Deliver 平行的通用交付框架。

---

# 十、SBB、AIKD、OIRP 如何成為 CNPGP 的演進能力？

這是主人本回合提出的另一個高價值方向。

但根據 AES 最新版本的 R2-P8 狀態，現階段必須採取**先定義協作需求，再接合已獲准能力**的方式。

## 10.1 SBB 的候選接合方向

CNPGP 在遊戲生產過程中，會累積大量可重用專業工作流程。

例如：

| 真實生產經驗 | 可沉澱能力 |
|--------|--------|
| 程序化狐狸角色生成 | 動物角色生成 Skill |
| RTS 視覺辨識改善 | RTS Art Direction Skill |
| 材質光影反覆修補 | Procedural Material Skill |
| 副官決策窗口測試 | Decision UI QA Skill |
| 群體角色動畫優化 | Crowd Animation Skill |
| 新手教學理解度改善 | Onboarding Design Skill |

CNPGP 應將這些真實跡證及改善需求提交給 AES 已獲准的 Skill 生產或治理能力。

SBB 是值得優先研究的接合對象，但在正式接口尚未確認前，不應自行假定它具備上述所有功能。

## 10.2 AIKD 的候選接合方向

CNPGP 長期生產將累積四種重要知識。

| 知識類別 | 內容 |
|--------|--------|
| Game Design Knowledge | 遊戲設計原則及已驗證方法 |
| Production Knowledge | 程序化生成及施工經驗 |
| Failure Knowledge | 失敗、根因、反例、修補 |
| Tool Knowledge | Provider 能力、限制、版本及相容性 |

例如，當 CNPGP 發現某種角色骨架配置會造成裝備穿模，不能只將它保留在一個聊天紀錄中。

應將其整理為具有適用範圍、重現方式、修補方法及證據的工程知識。

建議由 AIKD 已獲准的知識治理能力承接通用部分，CNPGP 只提供遊戲領域分類及資料。

不建議提前另建一套大型向量資料庫或第二知識管理平台。

## 10.3 OIRP 的候選接合方向

CNPGP 已提出 Intent Ledger、Active Specification、Design Gap Closure 及 Outcome Contract。

這些能力與 AES 的意圖、結果及工程治理存在潛在重疊。

因此，OIRP 的正確接合順序是先取得其正式規範，再將 CNPGP 的領域需求映射至既有契約。

在取得完整定義前，不另行擴寫 OIRP 的名稱或宣稱其具備特定能力。

## 10.4 CEE 的正式適用範圍

CEE 已存在於 AES v0.5.0，但其輸出被明確限制為 `DESCRIPTIVE_ONLY`。

CNPGP 可以利用 CEE 的配對實驗及 Holdout 方法，評估：

| 比較對象 | 評估目的 |
|--------|--------|
| Native Codex vs AES＋CNPGP | 工程生產效率 |
| 不同程序化生成器 | 資產品質及成本 |
| 不同 Game Skills | 任務完成及回歸 |
| 不同 Provider | 相容性及可維護性 |
| 不同 Oracle | 缺陷發現及誤判 |
| CNPGP 舊版 vs 新版 | 引擎演進效果 |

但不能直接將 CEE 的描述性結果轉化為正式產品優勢承諾。

---

# 十一、如何形成真正的 AES × CNPGP DOGFOOD 演進閉環？

建議採用雙向改善，但保持各自產品權威。

```text
CNPGP 真實遊戲生產
        ↓
AES Evidence / Run Records
        ↓
已驗證的缺陷、根因、成本及改善經驗
        ↓
CKRS 研究 / Technical Investigation
        ↓
Improvement Proposal
        ↓
能力歸屬裁決
   ┌────┴────┐
   ↓         ↓
CNPGP改善    AES改善提案
   ↓         ↓
隔離候選版本 / Worktree
        ↓
獨立回歸及驗收
        ↓
依各自產品權限正式晉升
```

### 11.1 改善能力歸屬

| 發現的問題 | 改善對象 |
|--------|--------|
| 狐狸角色模型生成品質不足 | CNPGP／AAF-CN |
| RTS HUD 資訊過度擁擠 | CNPGP |
| 遊戲試玩 Oracle 漏掉錯誤 | CNPGP |
| 通用研究證據追溯不足 | AES-CKRS 改善提案 |
| AMBP 通用編譯缺陷 | AES-PA-ASES 改善提案 |
| Execution Grant 仲裁缺陷 | AES 改善提案 |
| 通用 Skill 治理缺陷 | 對應已獲准能力 |
| 原始遊戲設計存在矛盾 | GDD／CNPGP-AMBP |

這項區分非常重要。

CNPGP 不應因為發現 AES 的缺陷，就自行修改 AES Main Branch。

AES 也不應因為發現《口牙爭霸》的遊戲品質問題，就自行改寫遊戲設計原意。

### 11.2 每次執行留下哪些跡證？

| 類型 | 內容 |
|--------|--------|
| Identity | AES Run、Goal、Task、CNPGP Version |
| Design | GDD Revision、Requirement、Contract |
| Execution | Skill、Provider、命令、輸入、輸出 |
| Asset | Generator、Seed、Hash、資產版本 |
| Runtime | 遊戲狀態、事件、Replay |
| Visual | 截圖、動畫、場景、UI |
| Audio | 音訊樣本、觸發紀錄 |
| Verification | Oracle、測試結果、反例 |
| Repair | RCA、修補、Diff、回歸 |
| Efficiency | 時間、成本、重試、可取得的 Token 數 |
| Evolution | Improvement Proposal、候選版本、晉升結果 |

AES 已有通用 Evidence 及 Manifest，CNPGP 應只增加遊戲領域的證據類型與必要欄位。

---

# 十二、CNPGP 需要額外安裝哪些外部 AI 遊戲製作工具鏈？

這部分必須區分：

**Agent 工具、開發工具、遊戲 Runtime 依賴、研究候選工具。**

不是所有工具都需要安裝成 Plugin 或 MCP Server。

## 12.1 P0：核心必要工具鏈

這是以《口牙爭霸》首版為目標的建議基礎安裝清單。

| 工具 | 用途 | 安裝位置 |
|--------|--------|--------|
| Codex | Native Agent 執行 | 宿主 |
| AES v0.5.0 | 工程控制層 | Agent Plugin |
| AES-PA-ASES | AMBP、FDE | AES 依賴 |
| AES-CKRS 0.5.0 | 研究及技術調查 | AES 依賴 |
| Python 3.11+ | AES CLI | 宿主 |
| Git | 版本、Worktree、回滾 | 宿主 |
| Node.js | TS 工程及工具執行 | 宿主 |
| TypeScript | 遊戲程式 | 專案 |
| Vite | 開發及建置 | 專案 |
| Three.js | 3D 遊戲渲染 | 專案 |
| Vitest | 規則及程式測試 | 開發依賴 |
| fast-check | 性質及模型測試 | 開發依賴 |
| Playwright | 瀏覽器試玩及 QA | 開發依賴 |
| Chromium | 真實遊戲 Runtime 驗證 | 開發環境 |
| JSON Schema Validator | 遊戲契約驗證 | 開發依賴 |

這些工具構成 CNPGP 最小可運作生產基線。

AES、PA-ASES、CKRS 應依正式版本及授權取得，不應無條件從不同歷史 Repo 分別安裝最新版。

---

## 十三、P0：優先重用的外部 AI Game Skills

### 13.1 Three.js Game Skills

[github.com](https://github.com/majidmanzarpour/threejs-game-skills?utm_source=chatgpt.com)

建議優先納入 CNPGP 外部能力庫。

主要價值是：

| 能力 | 價值 |
|--------|--------|
| Gameplay Systems | 減少遊戲工程知識重建 |
| AAA Graphics | 改善原創遊戲畫面 |
| AAA VFX | 重用特效程式及生成方法 |
| Game UI | HUD、選單、布局及互動 |
| Debug Profiler | 遊戲 Runtime 診斷 |
| QA Release | 瀏覽器及交付驗證 |

採用方式應是固定版本、選擇性載入、審查其腳本與依賴。

不建議直接讓其 Game Director 接管 AES 的工程控制權。

### 13.2 Playwright CLI＋Skills

[playwright.dev](https://playwright.dev/docs/getting-started-cli?utm_source=chatgpt.com)

Playwright 官方文件已提供針對 Coding Agent 的 CLI 及 Skills，並明確區分 CLI 與 MCP 的使用情境。

Playwright 1.59 及以上版本已包含 CLI，因此專案具備對應版本的 Playwright 時，不需要再重複安裝一套全域 CLI。\[[Coding agents](https://playwright.dev/docs/getting-started-cli?utm_source=chatgpt.com); [Installation](https://playwright.dev/agent-cli/installation?utm_source=chatgpt.com)\]

對 CNPGP 而言，這是極具價值的現成輪子。

| 能力 | CNPGP 用途 |
|--------|--------|
| Screenshot | 真實遊戲畫面審查 |
| Mouse／Keyboard | 玩家實際操作 |
| Browser Session | 隔離試玩 |
| Trace | 操作及錯誤追溯 |
| Video | 動畫及完整玩家旅程 |
| Console | Runtime 錯誤 |
| Network Rules | 零 WAN 驗收 |
| Browser Profiles | 相容性及裝置測試 |

**裁決：優先使用 Playwright Test＋CLI＋Skills，MCP 按需補充。**

對於大量 Coding Agent 自主施工，CLI 通常比將所有 MCP Tool Schema 長期載入上下文更精簡。

但 Playwright 的 DOM／Accessibility Snapshot 無法單獨理解 WebGL Canvas 中的遊戲內容，仍需要 CNPGP Observatory 提供真實截圖、玩家可見狀態及多模態觀測。

---

# 十四、P1：CNPGP Code-Native 程序化資產工具鏈

這部分是 AES 通用工程能力無法直接取代的，也是 CNPGP 最重要的領域擴充。

## 14.1 GeoMeshy

[github.com](https://github.com/LucasLuchetta/GeoMeshy?utm_source=chatgpt.com)

2026 年 12 月 6 日，作者在技術社群介紹了這套針對 Coding Agent 的程序化 3D 建模工具。

目前公開原始專案顯示，其技術已演進至 Rust Geometry Engine、`.geo` 宣告式模型、Rhai 程序化腳本、CPU Render、Geometry Validation 及 GLB／OBJ／STL Export。

它不依賴 Blender、GPU 或外部圖像生成服務。\[[I wanted to create 3D game assets without spending a fortune on AI generators, so I built a Python engine that lets coding agents model them from scratch.](https://www.reddit.com/r/coolgithubprojects/comments/1yeo78d/i_wanted_to_create_3d_game_assets_without/?utm_source=chatgpt.com); [GitHub - LucasLuchetta/GeoMeshy: Game-ready 3D models written as code by AI agents. No image or 3D generators, no Blender, no GPU.](https://github.com/LucasLuchetta/GeoMeshy?utm_source=chatgpt.com)\]

這與 CNPGP 的技術方向高度一致。

尤其是其現成命令：

```text
geomeshy build
geomeshy render
geomeshy beauty
geomeshy eval
geomeshy compare
geomeshy critic
geomeshy mcp
```

這些能力與前回合提出的 Asset Observatory 有明顯重疊。

### GeoMeshy 的最佳整合方式

| 能力 | 裁決 |
|--------|--------|
| Code-Native Geometry | 優先接合候選 |
| 種子及參數生成 | 優先接合候選 |
| 固定角度 Render | 重用 |
| 幾何及拓樸檢查 | 重用 |
| GLB Export | 重用 |
| Visual Compare | 重用 |
| 完整骨架及動畫生產 | 尚未取得足夠能力證據 |
| 取代所有 Three.js 生成器 | 不採用 |
| 取代 Blender 全部能力 | 不採用 |

GeoMeshy 是目前非常值得納入 CNPGP 第一批程序化資產 Provider 的新工具。

但它主要是開發／建置階段的 Code-Native 生成工具，不等於 Three.js 瀏覽器 Runtime JIT 生成器。

## 14.2 程序化資產函式庫

| 工具 | 用途 | 建議 |
|--------|--------|--------|
| [threejs.org](https://threejs.org/?utm_source=chatgpt.com) | 基礎幾何、曲面、模型組合 | 核心 |
| [github.com](https://github.com/gkjohnson/three-bvh-csg?utm_source=chatgpt.com) | CSG 幾何布林 | 按需 |
| [github.com](https://github.com/elalish/manifold?utm_source=chatgpt.com) | Solid Geometry、網格布林 | 候選 |
| [github.com](https://github.com/Auburn/FastNoiseLite?utm_source=chatgpt.com) | 地形、材質、程序化噪聲 | 按需 |
| [github.com](https://github.com/gkjohnson/three-mesh-bvh?utm_source=chatgpt.com) | 空間查詢、射線及碰撞加速 | 按需 |
| [docs.blender.org](https://docs.blender.org/api/current/?utm_source=chatgpt.com) | 複雜角色、骨架、動畫 | 補充 Provider |
| [gltf-transform.dev](https://gltf-transform.dev/?utm_source=chatgpt.com) | GLB 資產處理及優化 | 按需 |
| [github.com](https://github.com/zeux/meshoptimizer?utm_source=chatgpt.com) | 網格優化及壓縮 | 按需 |

這些是成熟或既有的工具候選，並非全部於 2026 年 11 月以後才出現。本回合沒有完成每個函式庫最新版本及近期變更的逐一查證。

### 14.3 AAF-CN 不應自行重建所有底層算法

CNPGP 應該自主開發的是：

- 資產契約。
- 遊戲美術語義。
- 生成器組合。
- Provider Adapter。
- 遊戲資產驗收。
- 生成結果與 Runtime 接合。
- DOGFOOD 驅動的生成器演進。

至於 CSG、SDF、Noise、Mesh Optimization、骨架、動畫插值等已有成熟工具的基礎能力，應優先重用。

---

# 十五、P1：遊戲玩法、物理及自主 AI 工具鏈

《口牙爭霸》現有 AI 遊戲製作藍圖 L616 已列出 Rapier、Recast Navigation JS、Yuka 等候選。

因此，不需要重新選擇另一套完全不同的遊戲 AI 技術。

| 工具 | 用途 | CNPGP 定位 |
|--------|--------|--------|
| [github.com](https://github.com/Mugen87/yuka?utm_source=chatgpt.com) | Steering、感知、狀態機、遊戲 AI | AI Provider |
| [github.com](https://github.com/isaac-mason/recast-navigation-js?utm_source=chatgpt.com) | NavMesh、尋路、群體導航 | Navigation Provider |
| [rapier.rs](https://rapier.rs/?utm_source=chatgpt.com) | 碰撞及物理 | Physics Provider |
| [stately.ai](https://stately.ai/docs?utm_source=chatgpt.com) | 複雜狀態機 | 選擇性使用 |
| [github.com](https://github.com/google-deepmind/open_spiel?utm_source=chatgpt.com) | 策略及博弈研究 | 離線研究候選 |
| Web Workers | CPU 工作隔離 | 原生瀏覽器能力 |
| IndexedDB | 本地存檔及資料 | 原生瀏覽器能力 |

### 特別注意《口牙爭霸》的權威世界

不能因為使用 Rapier、Yuka 或 Recast，就讓這些函式庫各自成為獨立的遊戲權威狀態。

GDD L1013 已要求：

- 單一 TypeScript 權威世界。
- 遊戲命令及 Reducer 不依賴 Three.js。
- AI 只取得合法局部觀察。
- Rendering、Audio、UI 只讀取權限過濾後的狀態。

所以所有外部 Runtime 函式庫都應接合在現有遊戲架構之下。

---

# 十六、P1：程序化音訊、VFX 及 Observatory 工具

| 工具 | 用途 | 建議 |
|--------|--------|--------|
| Web Audio API | 程序化音效及音訊混合 | 核心 |
| [github.com](https://github.com/KilledByAPixel/ZzFX?utm_source=chatgpt.com) | 輕量程序化音效 | 優先候選 |
| [tonejs.github.io](https://tonejs.github.io/?utm_source=chatgpt.com) | 音樂、合成器及音訊控制 | 按需 |
| Three.js ShaderMaterial | 程序化材質及效果 | 核心 |
| [github.com](https://github.com/Alchemist0823/three.quarks?utm_source=chatgpt.com) | 粒子及特效 | 相容性接合候選 |
| [github.com](https://github.com/BabylonJS/Spector.js?utm_source=chatgpt.com) | WebGL Frame Capture | 效能診斷 |
| Chrome DevTools Protocol | Runtime、CPU、記憶體診斷 | 重用 |
| FFmpeg | 試玩影片及音訊證據處理 | 開發工具 |

CNPGP 不需要為這些工具各自建立 MCP Server。

應優先使用原生 API、CLI 或既有 npm Package，再由 CNPGP 提供統一的領域契約。

---

# 十七、P2：外部專業遊戲生產框架的選擇性重用

| 外部方案 | 建議吸收內容 | 不採用內容 |
|--------|--------|--------|
| [github.com](https://github.com/majidmanzarpour/threejs-game-skills?utm_source=chatgpt.com) | 遊戲專業 Skills、VFX、QA | 第二控制器 |
| [github.com](https://github.com/OpenDCAI/GameFactory-3A?utm_source=chatgpt.com) | 資產及完整生產方法 | 整套平行工作流 |
| [github.com](https://github.com/Tencent/Game-Creation-Agents?utm_source=chatgpt.com) | GDD、互動、品質契約 | 第二 Runtime／Agent Framework |
| [github.com](https://github.com/LucasLuchetta/GeoMeshy?utm_source=chatgpt.com) | 程序化模型及觀測 | 第二工程控制層 |
| [github.com](https://github.com/wolffe/three.js-skills?utm_source=chatgpt.com) | Code-Only 生成技術 | WebGPU-only 基線 |
| [threenative.com](https://threenative.com/?utm_source=chatgpt.com) | Agent Tool 分層及觀測 | 第二遊戲引擎 |
| [github.com](https://github.com/AG-albino/automated-gdd?utm_source=chatgpt.com) | GDD 數值同步方法 | 第二規格權威 |
| [github.com](https://github.com/bmad-code-org/BMAD-METHOD?utm_source=chatgpt.com) | 專業設計知識 | 第二 AMBP 工作流 |

其中部分是前回合研究候選，本回合未重新完成其原始碼、授權及版本稽核，因此只列為候選重用來源，不列為正式准入工具。

---

# 十八、最佳外部工具整合方式：Capability-Based Provider Architecture

CNPGP 不應把工具名稱直接寫死在所有 Skills 中。

應該將工具抽象成遊戲生產能力。

例如：

```text
geometry.generate
geometry.validate
material.generate
character.generate
animation.generate
asset.render
asset.compare
world.generate
audio.synthesize
game.launch
game.playtest
game.capture
game.profile
game.verify
```

每項能力再映射至現有 Provider。

| Capability | Primary Provider | Supplementary Provider |
|--------|--------|--------|
| `geometry.generate` | Three.js Procedural | GeoMeshy |
| `character.generate` | AAF-CN Generator | Blender Python |
| `geometry.validate` | 既有 Geometry Validator | GeoMeshy |
| `asset.render` | Three.js Observatory | GeoMeshy／Blender |
| `material.generate` | GLSL／Canvas | Blender |
| `world.generate` | Seeded PCG | FastNoiseLite |
| `audio.synthesize` | Web Audio | ZzFX／Tone.js |
| `game.playtest` | Playwright | Native Browser |
| `game.profile` | CDP | Spector.js |
| `game.verify` | Vitest／fast-check | Playwright |

這個 Provider Registry 只管理遊戲能力及工具映射，不管理 Agent 任務排程。

如此，未來出現更好的程序化建模工具，只需要新增或替換對應 Provider，而不是重寫 CNPGP 或 AES。

---

# 十九、CNPGP-AES 協作契約正式候選內容

建議 CAC 至少具備以下十二項邏輯契約。

| ID | 契約 | 責任 |
|--------|--------|--------|
| CAC-01 | Identity &amp; Dependency | AES 版本、授權及身份 |
| CAC-02 | Activation | CNPGP 啟用時自動接合 AES |
| CAC-03 | Authority | GDD、AMBP、Goal、Plan 權威 |
| CAC-04 | Capability Discovery | 發現已獲准的 AES 能力 |
| CAC-05 | Blueprint Mapping | CNPGP-AMBP 領域投影 |
| CAC-06 | Execution | AES Mode、Grant、Lane、Scope |
| CAC-07 | Research | CKRS 研究及 RCA 觸發 |
| CAC-08 | Assurance | Game Oracle 與 PA-ASES 接合 |
| CAC-09 | Evidence | 遊戲跡證及 AES Manifest |
| CAC-10 | Evolution | DOGFOOD 及改善提案 |
| CAC-11 | Provider Governance | 外部工具准入、版本及替換 |
| CAC-12 | Delivery | DEMO 交付及發布權限 |

不必將十二項契約做成十二個獨立執行框架。

大部分可以由一份主契約、機器可讀配置及現有 AES Schema 引用承載。

## 19.1 協作契約配置示例

```json
{
  "kind": "CNPGP_AES_COLLABORATION",
  "version": "0.1.0",
  "controller": {
    "provider": "AES",
    "required": true,
    "admittedVersion": "0.5.0",
    "activeProfile": "aes-joint"
  },
  "authority": {
    "product": "canonical-gdd",
    "blueprint": "pa-ases-ambp",
    "taskSource": "existing-openspec-working-change",
    "canonicalWriter": "main"
  },
  "activation": {
    "autoDiscover": true,
    "autoLoadWorkflow": true,
    "verifyDependencies": true,
    "silentFallback": false
  },
  "capabilities": {
    "research": "aes-ckrs",
    "blueprint": "pa-ases-blueprint-compiler",
    "execution": "aes-native",
    "assurance": "pa-ases-fde",
    "evidence": "aes-evidence",
    "extensions": "approved-capabilities-only"
  },
  "governance": {
    "duplicateScheduler": false,
    "duplicateGoal": false,
    "duplicatePlan": false,
    "duplicateTaskAuthority": false,
    "respectAESBudget": true,
    "requireManagedGrant": true
  },
  "evolution": {
    "captureEveryRun": true,
    "verifiedExperienceOnly": true,
    "upstreamChanges": "proposal-only",
    "promotion": "authorized-regression-gate"
  },
  "delivery": {
    "target": "release-quality-demo",
    "publicRelease": "owner-gated"
  }
}
```

這是 CNPGP 自己的領域協作配置提案，不是 AES v0.5.0 已支援的正式 JSON Schema。

它應引用 AES 的現行規範，而不是將 AES 的全部規則重新複製進來，否則 AES 升級後容易發生雙方契約漂移。

---

# 二十、CNPGP Skills-Plugin 最佳結構

經過本回合交叉比對，建議將前回合的十項 Skills 進一步收斂。

AES 已有通用 Research、RCA、Execution、Assurance、Evidence 等能力，CNPGP 沒有必要將這些重新包裝成大型獨立 Skills。

建議 CNPGP 核心保留八項遊戲領域 Skills。

| Skill | 責任 |
|--------|--------|
| `cnpgp` | 主入口、CAC、AES 啟用 |
| `cnpgp-game-design` | 原意、GDD、專業設計補缺 |
| `cnpgp-ambp-domain` | 遊戲契約投影至 PA-ASES AMBP |
| `cnpgp-procedural-assets` | AAF-CN 及程序化資產 |
| `cnpgp-game-runtime` | 遊戲系統、Runtime、AI |
| `cnpgp-experience` | UI／UX、美術、音訊、玩家體驗 |
| `cnpgp-observatory-qa` | 真實觀測、試玩及 Game Oracle |
| `cnpgp-evolution` | 遊戲領域 DOGFOOD 及改善提案 |

CKRS Research、Technical Investigation、PA-ASES Execute／Assure／Deliver 等能力直接引用 AES 已獲准的工具鏈。

### 建議邏輯目錄

```text
CNPGP/
├── AGENTS.md
├── plugin.json
├── .codex-plugin/
├── skills/
│   ├── cnpgp/
│   ├── cnpgp-game-design/
│   ├── cnpgp-ambp-domain/
│   ├── cnpgp-procedural-assets/
│   ├── cnpgp-game-runtime/
│   ├── cnpgp-experience/
│   ├── cnpgp-observatory-qa/
│   └── cnpgp-evolution/
├── contracts/
│   ├── aes-collaboration/
│   ├── game-domain/
│   └── schemas/
├── profiles/
│   └── cnpgp-production.json
├── stack/
│   ├── toolchain.lock.json
│   ├── capabilities.json
│   └── providers/
├── adapters/
│   ├── aes/
│   ├── pa-ases/
│   └── game-tools/
├── generators/
├── observatory/
├── verification/
└── reference-projects/
    └── kouya/
```

這個結構保留 CNPGP 作為獨立產品的完整性，同時不複製 AES Runtime、SQLite Control Ledger、Goal Registry、Plan Registry 或通用研究引擎。

---

# 二十一、實際使用 CNPGP 時，Agent 應如何自主運作？

假設未來主人只輸入：

> 使用 CNPGP，依照《口牙爭霸》設計原意及全部專案資料，完成符合正式品質要求的首版可玩 DEMO。

理想的正式執行流程如下。

| 階段 | 自動執行內容 | 主要能力 |
|--------|--------|--------|
| 01 | 啟用 CNPGP | CAC |
| 02 | 發現及檢查 AES | AES Doctor |
| 03 | 取得有效設計資料 | CNPGP Game Design |
| 04 | 分析原意及缺口 | CNPGP＋CKRS |
| 05 | 補足遊戲設計 | CNPGP |
| 06 | 編制 CNPGP-AMBP | PA-ASES Compiler |
| 07 | 建立施工義務及依賴 | AES／OpenSpec |
| 08 | 選擇施工模式 | AES Activation |
| 09 | 調用專業 Skills | CNPGP＋外部 Skills |
| 10 | 生成角色、場景及材質 | AAF-CN |
| 11 | 遊戲 Runtime 施工 | Codex＋AES／PA |
| 12 | 實際啟動及試玩 | Observatory＋Playwright |
| 13 | 審查及驗收 | Game Oracle |
| 14 | 研究及 RCA | CKRS |
| 15 | 修補及回歸 | AES／PA-ASES |
| 16 | 更新有效證據 | AES Evidence |
| 17 | 完整產品驗收 | CNPGP＋PA-ASES |
| 18 | 封裝可玩 DEMO | FDE Deliver |
| 19 | 沉澱改善經驗 | DOGFOOD |
| 20 | 保存候選能力演進 | AES＋CNPGP |

這二十項是完整生命週期的邏輯階段，不是每個任務都必須執行的固定二十步流水線。

實際施工仍應採 JIT Orchestration。

### 21.1 動態 DAG 與 AES PlanRevision

當遊戲試玩發現新問題，CNPGP 產生領域施工義務，由 AES 管理新的 PlanRevision。

例如：

```text
狐狸士兵生成
    ↓
Asset Observatory
    ↓
動畫穿模 FAIL
    ↓
CKRS Technical Investigation
    ↓
新增修補義務
    ↓
AES PlanRevision
    ↓
Execution Grant
    ↓
生成器修補
    ↓
動畫及遊戲回歸
    ↓
Game Oracle
    ↓
PA-ASES Assure
```

CNPGP 不維護另一份獨立、可修改的 Dynamic DAG。

它應將遊戲領域依賴及新發現義務提交至 AES 的現行計畫治理。

---

# 二十二、與《口牙爭霸》五份文件的交叉比對

本回合重新檢索了全部五份專案文件中的相關技術與工程內容。

| 文件 | 相關原始規格 | 本次整合裁決 |
|--------|--------|--------|
| GDD L533、L1027 | Three.js、WebGL2 基線 | 不採用 WebGPU-only 工具作主 Runtime |
| GDD L534 | Blender Python、GLB、原創程序化 | AAF-CN 混合 Provider |
| GDD L544 | Vitest、fast-check、Playwright | 直接重用 |
| GDD L1013-1017 | 單一權威世界、RendererPort | 外部工具不得另建遊戲權威 |
| GDD L1024 | 本地運行、Loopback | 所有外部 AI 服務留在開發階段 |
| 核心玩法規格書 L900-934 | 性質測試及反例 | Game Oracle＋PA-ASES Assure |
| AI 遊戲製作藍圖 L615-617 | 單一 Runtime、既有工具、混合生成 | Provider Architecture |
| AI 遊戲製作藍圖 L118 | 避免並行引擎 | 不引入第二完整引擎 |
| GCS 討論 L6630-6641 | 性質測試、狀態機及反例縮減 | fast-check |
| GCS 討論 L5737 | 不移植完整 OpenRA | 重用方法而非第二引擎 |
| 原始討論 L11593-11646 | Saltline、HOLLOW WAKE 2.0 | Code-Native＋混合生成 |

本次研究沒有發現需要推翻《口牙爭霸》既有核心 Runtime 選型的充分理由。

相反地，最新外部工具鏈更支持以現有技術路線為基礎，增加 Agent 專業生產、程序化資產及真實試玩能力。

---

# 二十三、最佳安裝與整合優先順序

## P0 - AES 協作基礎

先建立最小正式接合：

- CAC 協作契約。
- AES 版本及授權准入。
- PA-ASES AMBP 接合。
- CKRS 研究接合。
- AES Goal／Plan／Evidence 接合。
- CNPGP 主入口 Skill。

P0 的目標是證明 CNPGP 能成為 AES 的正式領域使用者，而不是建立另一個 Agent Framework。

## P1 - 最小遊戲生產工具鏈

安裝及接合 Three.js、TypeScript、Vite、Playwright、Vitest、fast-check，以及選定的 Three.js Game Skills。

建立第一個高質感程序化場景及真實遊戲觀測能力。

## P2 - AAF-CN 程序化生產

接合 GeoMeshy、Blender Python、CSG、Noise、GLB 優化及程序化音訊。

建立角色、場景、材質、動畫及特效生成能力。

## P3 - CNPGP-AMBP 領域能力

使用《口牙爭霸》完整 GDD、核心玩法及歷史設計資料，建立遊戲領域契約及專業設計補缺。

將結果交給 PA-ASES 編譯。

## P4 - Native E2E 高品質 DEMO

透過 AES 執行完整遊戲生產、試玩、RCA、修補及驗收。

內部可以使用技術驗證場景，但對用戶的正式交付不得是低品質灰盒原型。

## P5 - DOGFOOD 與 AES 擴充接合

以真實生產跡證推動 SBB、AIKD、OIRP 等 R2-P8 能力的專屬協作提案。

這些擴充不應阻塞 P0～P4 核心遊戲生產路線。

---

# 二十四、客觀可落地性與價值評估

以下是基於實際 AES 原始契約、現有專案規格及外部工具能力所做的定性工程評估，不是實測成功機率。

| 技術方向 | 可落地性 | 價值 | 裁決 |
|--------|--------|--------|--------|
| CNPGP 內嵌 AES 協作契約 | 很高 | 很高 | GO |
| 自動發現及啟用 AES | 高 | 很高 | GO |
| 受管制工具 Grant 驗證 | 高 | 很高 | GO |
| 重用 PA-ASES AMBP | 高 | 很高 | GO |
| 重用 CKRS 研究及 RCA | 高 | 很高 | GO |
| 重用 AES Evidence | 很高 | 很高 | GO |
| 遊戲領域多模態 Oracle | 高 | 很高 | GO |
| Three.js Game Skills 整合 | 高 | 高 | GO |
| GeoMeshy 程序化資產接合 | 高 | 高 | GO，候選准入 |
| SBB／AIKD 正式整合 | 尚未完成接口資格確認 | 高 | R2-P8 提案 |
| OIRP 正式整合 | 尚未完成接口資格確認 | 高 | R2-P8 提案 |
| AES／CNPGP 雙向 DOGFOOD | 高 | 很高 | GO，分離權威 |
| 建立第二 Agent Scheduler | 技術可行 | 低 | NO-GO |
| 自建第二 AMBP Compiler | 技術可行 | 低 | NO-GO |
| 安裝全部外部 Game Framework | 技術可行 | 低 | NO-GO |
| 直接宣稱完整自主 DEMO 已獲驗證 | 無實際產品證據 | 無 | NO-GO |

---

# 二十五、最終推薦技術架構

## User Intent

遊戲原意、產品要求、參考資料

## CNPGP Skills-Plugin

Game Design · GDD · Domain AMBP

**CAC 專屬協作契約**

自動啟用、版本、能力、權限、證據

## AES v0.5.0

Native Engineering Control Plane

PA-ASES Compiler

PA-ASES FDE

CKRS

Native Goal / Plan

Grant / Lane / Loop

Evidence / Manifest

R2-P8 擴充接合

SBB · AIKD · OIRP · RCA · CEE · CI

依各自 CR 及正式能力狀態准入

## CNPGP Game Production

AAF-CN

Game Runtime

Game Design Contracts

Asset Observatory

Game Observatory

Multi-Oracle QA

### External Game Toolchain

Three.js

GeoMeshy

Blender

Game Skills

Playwright

Vitest

fast-check

Yuka

Recast

Rapier

Web Audio

CSG / Noise

**Release-Quality Game Demo**

真實遊戲、獨立驗收、可追溯交付

**Evidence-Driven DOGFOOD**

已驗證經驗 → 改善提案 → AES／CNPGP 能力演進

---

# 二十六、本回合研究限制及必要揭露

**研究狀態：LIMITED。**

本回合用戶指定的外掛程式名稱為空白，因此我依照前回合研究脈絡，實際載入 CKRS Research Skill 作為研究方法。

本次已直接取得 AES 最新 GitHub 原始文件，包括 README、Integration Lock、Joint Profile、Reuse Decisions、CLOSEOUT、MASTER-BLUEPRINT、GOAL、AES Workflow Skill 及 License Pending 文件，也重新檢索五份《口牙爭霸》專案文件，並搜尋近期外部 AI 遊戲工具鏈。

仍存在以下限制：

- 未取得可執行的 CKRS CLI，沒有完成正式 CKRS DAG、Evidence Verify、Challenge、Report Audit 及 Manifest Verify。
- 未完整取得 SBB、AIKD、OIRP 各自的原始規格及可執行接口，故不能將候選功能映射冒充正式能力。
- AES v0.5.0 已有 Owner 發布授權，但 Host Attestation、PA-ASES J5、授權及正式資格狀態仍存在限制。
- AES 部分舊文件仍保留 P7-PG PLANNED 或舊發布狀態；本報告採用較新的 CLOSEOUT、Integration Lock 及 Owner 發布紀錄作為狀態依據。
- AES 授權文件明確要求另外取得 Owner 書面授權，不能將可讀取 GitHub Repo 等同取得使用、修改及散布權利。
- 外部工具沒有全部安裝、獨立執行、安全審計或效能比較。
- 本次專案文件採相關內容檢索，未完成全部文件逐句覆蓋稽核。
- 部分外部工具是歷史成熟候選，而非本回合已確認於指定期間發布的新工具。
- CAC 名稱、十二項契約、八項 Skills、Provider Registry 及安裝優先順序，均為本報告提出的候選設計，尚未獲主人正式批准。
- 本次沒有修改 AES、CNPGP 或《口牙爭霸》正式原始碼。

因此，本次可以對架構方向做出高信心度的工程裁決，但不能宣稱整套協作架構已完成正式工程資格認證。

---

# 二十七、最終結論

主人應該將 CNPGP 定位為：

**以 AES 為必要工程控制層、以遊戲領域專業契約為核心、以 Code-Native 程序化技術為主要生產方式、以真實遊戲跡證持續自我演進的 AI Agent 遊戲生產引擎。**

雙方的最佳分工可以濃縮成一句話：

**AES 負責讓 Agent 正確地完成工程；CNPGP 負責讓 Agent 完成正確且高品質的遊戲。**

最值得投入的自主研發內容只有五大類：

1. CNPGP-AES 專屬協作契約 CAC。
2. 遊戲設計原意與 CNPGP-AMBP 領域投影。
3. AAF-CN 程序化遊戲生產能力。
4. Asset／Game Observatory 與 Game Oracle。
5. 遊戲領域 Evidence-Driven DOGFOOD 演進能力。

其餘通用工程能力，最大化重用 AES、PA-ASES、CKRS、Native Codex，以及現有成熟外部工具。

**最終推薦 Stack：**

```text
CNPGP
  + CAC
  + AES
  + PA-ASES
  + CKRS
  + Native Codex
  + CNPGP-AMBP
  + AAF-CN
  + Three.js Game Skills
  + Three.js / TypeScript / Vite
  + GeoMeshy / Blender Python
  + Playwright / Vitest / fast-check
  + Observatory / Game Oracle
  + Evidence-Driven DOGFOOD
```

SBB、AIKD、OIRP 則保留正式擴充接合位置，透過 AES 的 R2-P8 各別變更治理逐步納入，而不是為了追求表面上的全功能整合，提前建立未獲驗證的依賴。

這是目前最符合**高重用、低重複建設、高自主性、高可維護性、持續演進及高品質遊戲交付**的整體架構方向。



---
Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)