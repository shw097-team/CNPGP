# CNPGP_藍圖

**User:** Anonymous  
**Created:** 12/20/2026 17:52:04  
**Updated:** 12/21/2026 13:36:03  
**Exported:** 12/21/2026 13:42:27  
**Link:** [https://chatgpt.com/g/g-p-6b28b873b1808191b85f17427fc14bf7-cnpgp/c/6b27a543-d8c0-83ec-9127-94345055195b](https://chatgpt.com/g/g-p-6b28b873b1808191b85f17427fc14bf7-cnpgp/c/6b27a543-d8c0-83ec-9127-94345055195b)  

## Prompt:
2026/12/21 上午1:20:26

你必須掛載使用「[$ckrs](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式+對應工具鏈，再執行以下研究任務。\
\
任務目標：\
你必須整合前回合的「 鑑定、分析、評估、規劃 」，再進行以下項目的「研究分析 + 交叉比對 + 鑑定評估」：\
"\
CNPGP除了AES，還有導入啥製作遊戲的外界現有工具嗎?
"\
\
任務要求：\
\
你必須針對以上項目，進行網路搜索"2026年11月1日"以後相關主題的最新資料，並對「搜索資料」進行「研究分析+交叉比對」。\
\
你必須針對任務目標，對全部相關資料進行「研究分析+交叉比對」，再進行客觀公正、不帶預設立場的鑑定、評估、高信心度裁決，不可用"如果、可能、須測試"的角度回答，最後以文字提出完整報告。

## Response:
2026/12/21 上午1:20:32 · gpt-6-2

> **搜尋 CNPGP 藍圖與外部工具整合**
>
> 
>
> **⁨已搜尋⁩ ⁨⁨3⁩ 個網站⁩**
>
> 
>
> **⁨已搜尋⁩ ⁨⁨6⁩ 個網站⁩**
>
> 
>
> **已執行工作**
>
> 
>
> **已執行工作**
>
> 
>
> **檢視藍圖指定段落內容**
>
> 
>
> **檢視藍圖指定段落內容**
>
>
> **已執行工作**
>
> 
>
> 處理時間為 57s

# CNPGP 外部遊戲製作工具鏈整合研究與工程鑑定報告

研究基準：2026 年 12 月 21 日
最新資料檢索範圍：2026 年 11 月 1 日至 12 月 21 日
上位依據：《CNPGP\_藍圖》、《CNPGP\_討論》及前回合工程整合裁決

## 一、核心結論

主人，**有，而且 CNPGP 的實際遊戲製作能力，主要就應該來自這些外部現成工具，而不是 AES。**

AES 本身是通用 Agent 工程治理與執行控制體系，並非遊戲製作引擎，不直接提供程序化建模、材質生成、角色動畫、物理模擬、場景渲染、音效合成等能力。

根據《CNPGP\_討論》已收錄的規劃，CNPGP 除了 AES，還規劃整合多種遊戲專用 Agent Skills、程序化生成工具、渲染函式庫、遊戲測試工具及持續演進工具。fileciteturn36file0

不過，必須嚴格區分三種狀態：

| 狀態 | 定義 |
|--------|--------|
| 核心選型 | 已列為藍圖推薦的技術底座 |
| 候選整合 | 已列入外部工具選型及重用規劃 |
| 實際導入 | 已安裝、接合、執行並通過工程驗收 |

目前不能將前兩種狀態直接宣稱為第三種。

CNPGP 的核心價值，正是將這些分散的外部工具，以統一的遊戲生產契約整合起來，讓 Agent 不必每次從零摸索如何製作遊戲。

## 二、CNPGP 的完整外部工具鏈架構

**用戶設計原意 → GDD → CNPGP-AMBP**

產品規範、設計補缺、施工契約、驗收標準

**AES × Codex × CKRS**

工程治理、原生執行、研究、RCA、修補

**CNPGP Engine**

Skills／Plugin／Stack／Profile／Provider Contracts

**Asset Observatory × Game Observatory**

真實畫面、動畫、遊玩、效能、結構化證據

**Multi-Oracle QA → DOGFOOD → AES**

驗收遊戲、修補缺陷、持續演進 CNPGP

這張圖是整合前回合規劃與本次研究後的建議架構，不是已安裝工具的運行拓撲。

其中最重要的是：**CNPGP 不應只整合底層函式庫，更應整合外界已經專門為 AI Coding Agent 設計的遊戲製作 Skills 與可執行 Pipeline。**

---

## 三、最值得導入的四套外部 AI-Native 遊戲製作工具

這四套工具的價值遠高於單純提供遊戲開發教學，因為它們已經開始將遊戲生產知識、生成能力及驗證方法封裝成 Agent 可以使用的形式。

### 3.1 Three.js Game Skills

建議優先級：P0｜遊戲製作技能供應商

官方儲存庫：[github.com](https://github.com/majidmanzarpour/threejs-game-skills?utm_source=chatgpt.com)

本次重新檢索官方儲存庫，確認其提供十項共用技能，支援 Codex、Claude Code 等 Coding Agent，並包含 TypeScript／Vite／Three.js Scaffold、固定 Seed、Playwright 測試模板及程序化 VFX 資源。\[[GitHub - majidmanzarpour/threejs-game-skills: Agent skills for building playable, polished Three.js browser games with gameplay, AAA-style graphics, UI, QA, and optional AI-generated 3D, image, and audio assets.](https://github.com/majidmanzarpour/threejs-game-skills?utm_source=chatgpt.com); [threejs-game-skills/README.md at main · majidmanzarpour/threejs-game-skills](https://github.com/majidmanzarpour/threejs-game-skills/blob/main/README.md?utm_source=chatgpt.com)\]

| 現成 Skill | CNPGP 重用方向 |
|--------|--------|
| `threejs-game-director` | 遊戲製作方法及品質規劃 |
| `threejs-gameplay-systems` | 玩法、物理、控制、鏡頭 |
| `threejs-aaa-graphics-builder` | 材質、模型、燈光、美術品質 |
| `threejs-aaa-vfx-builder` | 戰鬥特效、Shader、粒子 |
| `threejs-game-ui-designer` | HUD、選單、互動介面 |
| `threejs-debug-profiler` | 遊戲除錯與效能分析 |
| `threejs-qa-release` | 實機試玩及釋出驗證 |
| `threejs-3d-generator` | 外部 3D 生成服務接合 |
| `threejs-image-generator` | 外部圖片生成服務接合 |
| `threejs-audio-generator` | 外部音訊生成服務接合 |

**CNPGP 不需要重新從零編寫這十種遊戲製作知識。**

但最後三項涉及外部生成服務，不符合 CNPGP 預設的 Code-Native 程序化生產路線，因此只應作為明確授權的替代 Provider，不應預設啟用。

此外，`threejs-game-director` 不得取代 AES 的主控權威。

**工程裁決：GO，優先選擇性整合。**

### 3.2 GameFactory-3A

建議優先級：P0／P1｜跨引擎遊戲生產能力供應商

官方儲存庫：[github.com](https://github.com/OpenDCAI/GameFactory-3A?utm_source=chatgpt.com)

這套工具對於主人要求的「通用、泛用款 CNPGP」尤其重要。

它已提供多種遊戲製作 Pipeline、Agent Skills、引擎接合及實際遊戲範例，支援：

- Three.js
- Godot 4
- Unity
- Unreal Engine 5
- Blender 相關生產流程

官方文件涵蓋 3D 物件、場景、角色動作、音效、CG 動畫、玩法、UI、資產驗證及完整可玩遊戲切片。\[[GitHub - OpenDCAI/GameFactory-3A: A comprehensive open-source 3A game-generation skill and asset framework.](https://github.com/OpenDCAI/GameFactory-3A?utm_source=chatgpt.com); [GameFactory-3A/agent\_skills/setting\_overview.md at main · OpenDCAI/GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A/blob/main/agent_skills/setting_overview.md?utm_source=chatgpt.com); [GameFactory-3A/README.md at main · OpenDCAI/GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A/blob/main/README.md?utm_source=chatgpt.com)\]

| GameFactory-3A 能力 | CNPGP 接合位置 |
|--------|--------|
| 3D Object Generation | AAF-CN Geometry Provider |
| 3D Scene Generation | World Factory |
| Motion Generation | Animation Factory |
| Rigging | Character Factory |
| Audio Generation | Audio Factory |
| VFX Generation | VFX Factory |
| Gameplay CodeGen | Game Runtime Skills |
| UI CodeGen | UI／UX Factory |
| Asset QA | Asset Observatory |
| Engine Adapters | Runtime Provider Registry |
| Playtest &amp; Refinement | Game Observatory |

#### 2026 年 12 月的新研究價值

12 月 1 日發布的 [arxiv.org](https://arxiv.org/abs/2612.01413?utm_source=chatgpt.com)，將遊戲生產拆分成白盒施工、資產生成、遊玩及改善等階段。

研究指出，即使單獨生成的資產品質良好，也不代表整合後的遊戲能成功運作。這直接支持 CNPGP 必須採用完整遊戲驗收，而不能只驗收個別模型或程式碼。\[[3AGameFactory-GameBench: A Benchmark for Evaluating LLMs' Real-World Game Development Capabilities](https://arxiv.org/abs/2612.01413?utm_source=chatgpt.com)\]

其近期的 [github.com](https://github.com/OpenDCAI/GameFactory-3A/blob/main/docs/papers/GameFactory3A-VFX.md?utm_source=chatgpt.com) 則將特效表示成可執行的 Effect Tree，再編譯為不同引擎的原生特效。這與 CNPGP 的 Code-Native、契約化生成方向高度一致。\[[GameFactory-3A/docs/papers/GameFactory3A-VFX.md at main · OpenDCAI/GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A/blob/main/docs/papers/GameFactory3A-VFX.md?utm_source=chatgpt.com)\]

但 GameFactory-3A 本身是混合式 AI 資產生產框架，部分流程依賴 Meshy、Hunyuan3D 等生成模型或外部素材，不是純 Saltline 式全代碼生成架構。

**工程裁決：GO，重用其跨引擎接合、資產驗證、動作與特效生產能力；不全量移植其主控流程。**

### 3.3 GeoMeshy

建議優先級：P1｜Code-Native 3D 資產生成候選

官方儲存庫：[github.com](https://github.com/LucasLuchetta/GeoMeshy?utm_source=chatgpt.com)

這是目前已查得與 CNPGP 核心生產理念最直接吻合的外部工具之一。

本次重新查閱官方文件，確認其目前採用 Rust 幾何核心、`.geo` 宣告式模型語言及 Rhai 腳本，並提供：

| 功能 | 對 CNPGP 的價值 |
|--------|--------|
| Models as Code | 模型來源是程式碼 |
| 固定 Seed | 可重複生成 |
| 程序化幾何 | Agent 可直接編輯 |
| CPU 渲染 | 不強制依賴 GPU |
| 多角度預覽 | 多模態 Agent 審查 |
| 拓撲及尺寸檢查 | 結構化驗收 |
| GLB／OBJ／STL | 跨引擎使用 |
| HTML Viewer | 可視化確認 |
| MCP | Agent 工具接合 |

官方儲存庫已提供動物、機械、建築、島嶼及微縮場景等範例。\[[GitHub - LucasLuchetta/GeoMeshy: Game-ready 3D models written as code by AI agents. No image or 3D generators, no Blender, no GPU.](https://github.com/LucasLuchetta/GeoMeshy?utm_source=chatgpt.com)\]

2026 年 12 月 6 日的 [reddit.com](https://www.reddit.com/r/coolgithubprojects/comments/1yeo78d/i_wanted_to_create_3d_game_assets_without/?utm_source=chatgpt.com) 亦描述了代碼建模、渲染、自檢及反覆修正的設計目標。早期討論稱其採用 Python，現行官方文件則顯示已轉向 Rust，這是應以最新原始規範為準的版本差異。\[[I wanted to create 3D game assets without spending a fortune on AI generators, so I built a Python engine that lets coding agents model them from scratch.](https://www.reddit.com/r/coolgithubprojects/comments/1yeo78d/i_wanted_to_create_3d_game_assets_without/?utm_source=chatgpt.com)\]

GeoMeshy 的生成流程非常接近前回合規劃的：

它有機會減少 CNPGP 自建 Geometry Factory、模型預覽器及幾何檢查工具的工作量。

但它主要是代碼原生的離線模型生成器，而非直接在遊戲執行期生成所有資產的 Runtime Engine。

**工程裁決：GO，列入 AAF-CN 隔離式 Provider 整合；不授予首版唯一模型生產工具地位。**

### 3.4 Mirage Engine

建議優先級：P1｜Saltline 式程序化世界生成候選

官方儲存庫：[github.com](https://github.com/paraldaMeta/mirage-engine?utm_source=chatgpt.com)

Mirage 的定位就是面向 AI Agent 的 Code-Only World Engine。

其官方資料顯示，透過 Three.js 程式碼建立庭院、花園、碼頭、建築及其他環境，不以 Blender、模型檔案或傳統編輯器為必要條件，並提供腳本化場景遊玩檢查。\[[GitHub - paraldaMeta/mirage-engine: A code-only world engine for AI agents: build whole towns and landscapes in three.js as code (pre-alpha)](https://github.com/paraldaMeta/mirage-engine?utm_source=chatgpt.com)\]

| 技術特徵 | 與 CNPGP 的關聯 |
|--------|--------|
| Code-Only World | 高度吻合 |
| 程序化場景模組 | World Factory |
| 程序化材質 | Material Factory |
| 場景配置 | Scene Contract |
| 腳本化遊玩 | Game Observatory |
| 單一 HTML 封裝 | 輕量遊戲交付 |
| Agent 分工建造 | AES 受控 Lane 接合 |

在目前四套重點工具中，Mirage 最貼近 Saltline 式程序化世界生成路線；GeoMeshy 則更貼近代碼原生模型生產。

但 Mirage 官方仍標示為 pre-alpha，不能將它視為成熟通用遊戲引擎。

**工程裁決：GO，優先吸收其程序化場景生成模組與驗證方法；NO-GO，直接取代 CNPGP 或既有 Runtime。**

---

## 四、CNPGP 現行藍圖到底已經規劃了哪些工具？

重新核對《CNPGP\_藍圖.md》第 88-124 行的外部證據及 Stack 選型，以及第 171 行 CAC-11 Provider 契約後，可以確認，前回合並沒有只規劃 AES。

現行藍圖已經採取多 Provider、跨引擎及按需選用的架構。

以下將現有藍圖的工具與本次新增建議分開整理。

### 4.1 遊戲 Runtime Engine

| 外部工具 | 用途 | 定位 |
|--------|--------|--------|
| [github.com](https://github.com/mrdoob/three.js?utm_source=chatgpt.com) | Web 3D／2.5D 渲染 | 首選 Web 參考實作 |
| [github.com](https://github.com/phaserjs/phaser?utm_source=chatgpt.com) | 2D 遊戲 | Web 2D Provider |
| [github.com](https://github.com/pixijs/pixijs?utm_source=chatgpt.com) | 高效能 2D 渲染 | Web 2D Provider |
| [github.com](https://github.com/godotengine/godot?utm_source=chatgpt.com) | 原生 2D／3D 遊戲 | Native Provider |
| [github.com](https://github.com/bevyengine/bevy?utm_source=chatgpt.com) | Rust ECS 遊戲引擎 | 候選 Provider |
| [unity.com](https://unity.com/?utm_source=chatgpt.com) | 跨平台商業遊戲 | 可選 Provider |
| [unrealengine.com](https://www.unrealengine.com/?utm_source=chatgpt.com) | 高階 3D 遊戲 | 可選 Provider |

這些工具不需要全部安裝，也不應在同一款遊戲中同時使用。

CNPGP 應保有選擇不同遊戲 Runtime 的能力，但每款遊戲只選擇符合其 AMBP 契約的主要 Runtime。

如此才能確保 CNPGP 不會被《口牙爭霸》的 Three.js／RTS 技術選型限制。

### 4.2 AAF-CN 程序化幾何與模型生成

| 外部工具 | 現成能力 | 定位 |
|--------|--------|--------|
| Three.js BufferGeometry | 直接以代碼建立幾何 | 核心 |
| Three.js ExtrudeGeometry | 拉伸建模 | 核心 |
| Three.js LatheGeometry | 旋轉建模 | 核心 |
| [docs.blender.org](https://docs.blender.org/api/current/?utm_source=chatgpt.com) | 複雜建模、骨架、動畫、烘焙 | 核心離線 Provider |
| [github.com](https://github.com/LucasLuchetta/GeoMeshy?utm_source=chatgpt.com) | Code-Native 模型生成 | 候選 |
| [github.com](https://github.com/gkjohnson/three-bvh-csg?utm_source=chatgpt.com) | 幾何布林運算 | 按需 |
| [github.com](https://github.com/elalish/manifold?utm_source=chatgpt.com) | 實體幾何運算 | 按需 |
| [github.com](https://github.com/mikedh/trimesh?utm_source=chatgpt.com) | Mesh 分析與處理 | 按需 |
| [github.com](https://github.com/Be1l-ai/asset-maker?utm_source=chatgpt.com) | 程序化資產生成 | 歷史研究候選 |
| [github.com](https://github.com/DJ-Huang/PCG-AI?utm_source=chatgpt.com) | 程序化生成圖與資產契約 | 歷史研究候選 |

這些工具主要解決：

- 建築、載具、道具、角色的程序化建模。
- 幾何布林、拓撲、網格處理及模型驗證。
- 代碼生成資產與傳統遊戲引擎的相容性。
- 模型生成代碼的反覆修改與重建。

其中 GeoMeshy、AssetMaking、PICG 並非現行藍圖已正式驗收的依賴。

### 4.3 材質、地形、世界及視覺特效

| 外部工具／技術 | 用途 |
|--------|--------|
| GLSL | 程序化 Shader、材質及特效 |
| WGSL | WebGPU Shader |
| Three.js ShaderMaterial | 自訂程序化渲染 |
| Three.js TSL | Shader 邏輯組合 |
| Canvas API | 程序化貼圖及 2D 圖像 |
| [github.com](https://github.com/Auburn/FastNoiseLite?utm_source=chatgpt.com) | 地形、材質及自然噪聲 |
| Mirage Engine | 程序化世界及場景 |
| Three.js Game Skills VFX | 戰鬥與視覺特效生產 |
| GameFactory-3A VFX | 跨引擎特效生成方法 |
| Blender Python | 離線程序化材質與烘焙 |

這一層是實現 Saltline 式技術的主要基礎。

CNPGP 不需要自造 Shader 語言、噪聲演算法或渲染核心，而是將它們封裝成具有統一輸入、輸出、版本、Seed 及驗收證據的生成能力。

### 4.4 物理、碰撞、尋路與遊戲 AI

這一層值得進一步補強，因為通用遊戲生產引擎不能只有美術資產生成能力。

| 外部工具 | 用途 | 建議定位 |
|--------|--------|--------|
| [github.com](https://github.com/dimforge/rapier?utm_source=chatgpt.com) | 2D／3D 物理 | 新增優先候選 |
| [github.com](https://github.com/jrouwe/JoltPhysics?utm_source=chatgpt.com) | 3D 物理 | Native 候選 |
| [github.com](https://github.com/erincatto/box2d?utm_source=chatgpt.com) | 2D 物理 | 2D 候選 |
| [github.com](https://github.com/gkjohnson/three-mesh-bvh?utm_source=chatgpt.com) | 空間加速及射線查詢 | 既有候選 |
| [github.com](https://github.com/recastnavigation/recastnavigation?utm_source=chatgpt.com) | NavMesh 與尋路 | 新增候選 |
| [github.com](https://github.com/isaac-mason/recast-navigation-js?utm_source=chatgpt.com) | Web 尋路接合 | 新增候選 |
| [github.com](https://github.com/Mugen87/yuka?utm_source=chatgpt.com) | 遊戲 AI、轉向及決策 | 新增候選 |
| [github.com](https://github.com/NateTheGreatt/bitECS?utm_source=chatgpt.com) | JavaScript ECS | 新增候選 |

這些是本次提出的補強方向，不代表它們全部已經列入原藍圖的固定依賴，也不代表它們是 2026 年 11 月以後才出現的新技術。

CNPGP 應優先重用所選 Runtime 已內建的物理、尋路及動畫能力，避免同一款遊戲重複引入相同功能的函式庫。

### 4.5 程序化音效與音樂

| 外部工具 | 用途 |
|--------|--------|
| Web Audio API | 即時音訊合成 |
| [github.com](https://github.com/KilledByAPixel/ZzFX?utm_source=chatgpt.com) | 程序化遊戲音效 |
| [github.com](https://github.com/keithclark/ZzFXM?utm_source=chatgpt.com) | 程序化遊戲音樂 |
| [github.com](https://github.com/Tonejs/Tone.js?utm_source=chatgpt.com) | 合成器、音序及 DSP |
| GameFactory-3A Audio | 混合式音訊生成 |
| Runtime 原生音訊系統 | 遊戲音效整合 |

其中 Web Audio、ZzFX、Tone.js 的技術方向最符合 CNPGP 的全代碼程序化生產理念。

### 4.6 遊戲資產交換與最佳化

| 外部工具／標準 | 用途 |
|--------|--------|
| glTF／GLB | 跨引擎 3D 資產交換 |
| [github.com](https://github.com/KhronosGroup/glTF-Validator?utm_source=chatgpt.com) | 資產格式驗證 |
| [github.com](https://github.com/donmccurdy/glTF-Transform?utm_source=chatgpt.com) | 資產處理與最佳化 |
| [github.com](https://github.com/zeux/meshoptimizer?utm_source=chatgpt.com) | Mesh 最佳化與壓縮 |
| [github.com](https://github.com/google/draco?utm_source=chatgpt.com) | 幾何壓縮 |
| KTX2／Basis Universal | GPU 貼圖壓縮 |
| Runtime Instancing／LOD | 大量物件渲染最佳化 |

這些工具可以讓 AAF-CN 生成的資產從「可以展示」進一步成為「可以在實際遊戲中高效運行」的資產。

其中格式驗證、壓縮及最佳化工具屬於本次建議進一步明確化的 Provider 能力。

---

## 五、CNPGP 已規劃的其他 AI Agent 遊戲製作框架

除了上述四套重點工具，《CNPGP\_討論》也收錄了其他遊戲製作 Skills、框架與研究候選。

| 外部框架 | 建議重用方向 | 本次裁決 |
|--------|--------|--------|
| [github.com](https://github.com/Tencent/Game-Creation-Agents?utm_source=chatgpt.com) | 遊戲生成與驗證 | 方法參考 |
| [github.com](https://github.com/hongyuanc/codex-game-studios?utm_source=chatgpt.com) | Codex 遊戲製作生命週期 | 方法參考 |
| [github.com](https://github.com/Skyrant/gamedev-agent-skills?utm_source=chatgpt.com) | 多引擎遊戲製作技能 | 選擇性重用 |
| [github.com](https://github.com/FunplayAI/funplay-skill?utm_source=chatgpt.com) | 資產、場景、音效 | 候補 |
| [github.com](https://github.com/sekaikx/ForgeSkills?utm_source=chatgpt.com) | 3D、VFX、除錯 | 候補 |
| [github.com](https://github.com/penstic123-code/Threedog.js-Game-Engine?utm_source=chatgpt.com) | Agent-Friendly Runtime | 隔離候選 |
| [github.com](https://github.com/agentskills/agentskills?utm_source=chatgpt.com) | 通用技能封裝規格 | 基礎標準 |

這些屬於前回合的候選工具池，並未在本次全部重新完成版本、授權及功能稽核。

**不建議將這些框架全部完整安裝。**

因為它們當中部分已經具備自己的 Director、Agent 分工、任務規劃及執行流程。全量導入反而會和 AES 及 CNPGP 的既有治理契約發生重疊。

最好的做法是抽取其具體遊戲生產能力，而非引入另一套總主控。

### 5.1 上一版藍圖還有幾項值得重視的現成 Skills

在《CNPGP\_藍圖》第 4.2 節中，還已列入以下外部技能來源：

| Skills 來源 | 重用方向 |
|--------|--------|
| [github.com](https://github.com/openai/plugins/tree/main/plugins/game-studio?utm_source=chatgpt.com) | 原生 Agent 遊戲開發工作流 |
| [github.com](https://github.com/wolffe/three.js-skills?utm_source=chatgpt.com) | Three.js 專業開發知識 |
| [github.com](https://github.com/MengTo/Skills?utm_source=chatgpt.com) | 遊戲開發與設計技能 |
| ThreeNative | Code-Native 遊戲開發候選 |
| GameStudio | 遊戲生產流程候選 |

這些技能來源也應納入 CNPGP 的能力索引，由 Agent 根據 AMBP 的施工需求按需載入，而不是每次執行都將全部 Skills 塞入上下文。

---

## 六、遊戲自動試玩、自檢、驗收的外部工具

CNPGP 要達到可發布 DEMO 級品質，不能只具備製作能力，還需要具備專業遊戲 QA 能力。

| 工具 | 實際用途 |
|--------|--------|
| [github.com](https://github.com/microsoft/playwright?utm_source=chatgpt.com) | 真實瀏覽器遊戲操作 |
| Playwright Trace Viewer | 操作、錯誤及截圖跡證 |
| [github.com](https://github.com/vitest-dev/vitest?utm_source=chatgpt.com) | 遊戲規則及單元測試 |
| [github.com](https://github.com/dubzzz/fast-check?utm_source=chatgpt.com) | Property-Based Testing |
| [github.com](https://github.com/BabylonJS/Spector.js?utm_source=chatgpt.com) | WebGL 渲染分析 |
| Chrome DevTools Protocol | 效能、記憶體及瀏覽器觀測 |
| Godot CLI | 原生遊戲測試及建置 |
| Three.js Game Skills QA | 遊戲品質及釋出驗證 |
| GameFactory-3A Asset QA | 資產及整合品質驗證 |

### 外部工具與 Observatory 的關係

### Asset Observatory

資產級驗證

---

### Game Observatory

遊戲級驗證

**CNPGP Multi-Oracle Acceptance**

整合各工具的驗收證據，不重新發明測試工具

這正是混血架構的價值：

**Agent 使用代碼生產遊戲，使用現成工具執行遊戲，再透過多模態及結構化證據共同驗證遊戲。**

---

## 七、CNPGP 持續自我演進所使用的外部工具

除了遊戲製作本身，前回合也已規劃整合支援 DOGFOOD 與持續演進的工具。

| 外部工具 | 用途 |
|--------|--------|
| Git／Git Worktree | 隔離候選修補、版本比較、回滾 |
| OpenTelemetry | 執行跡證及觀測語義 |
| Langfuse | Agent 執行分析候選 |
| Phoenix | Agent 觀測候選 |
| GEPA | 特定 Skill／Prompt／參數優化候選 |
| Renovate | 外部工具版本更新 |
| Dependabot | 依賴更新替代方案 |
| OSV-Scanner | 已知漏洞檢查 |
| CycloneDX | SBOM 軟體物料清單 |
| SLSA | 建置來源證明 |
| GitHub Actions | 自動化 CI 及回歸驗證 |
| OpenSSF Scorecard | 供應鏈風險評估 |

這些不是遊戲 Runtime 的必要依賴，而是 CNPGP 生產與演進階段使用的工具。

其設計目的，是讓 AES 能根據 CNPGP 實際製作遊戲的跡證，對工具選型、Skills、生成器、Provider Adapter、驗收能力進行有界的修補與升級。

不需要 CNPGP 自行研發一套完整的依賴更新平台、觀測平台或版本管理系統。

---

## 八、2026 年 11 月以後最新研究的交叉比對

本次取得的近期公開資料中，以下四項尤其具有工程價值。

| 最新資料 | 主要技術方向 | CNPGP 對應 |
|--------|--------|--------|
| 12 月 1 日 GameFactory-GameBench | 完整遊戲生產週期評估 | Native E2E QA |
| 12 月近期 GameFactory-VFX | 可執行、可編輯、跨引擎特效 | VFX Factory |
| 12 月 6 日 GeoMeshy 社群發布 | Models as Code | Geometry Factory |
| 近期 Three.js Game Skills 官方內容 | Agent Skills、實機測試及品質門禁 | Game Production Skills |

相關來源已於第三節提供。Three.js Game Skills 的近期索引可證明目前公開內容，但不足以精確判定每項功能的首次發布日期。

### 技術方向交叉比對

| 技術能力 | Three.js Game Skills | GameFactory-3A | GeoMeshy | Mirage |
|--------|--------|--------|--------|--------|
| Agent 專屬 Skills | ✓ | ✓ | ✓ | ✓ |
| 遊戲玩法製作 | ✓ | ✓ | - | 部分 |
| 代碼原生建模 | ✓ | 部分 | ✓ | ✓ |
| 程序化世界 | ✓ | 混合 | ✓ | ✓ |
| 模型可視化驗證 | ✓ | ✓ | ✓ | 部分 |
| 完整遊戲試玩流程 | ✓ | ✓ | - | 部分 |
| 跨引擎生產 | - | ✓ | 資產交換 | - |
| 不依賴外部生成模型的路線 | 支援 | 部分 | ✓ | ✓ |

此表為根據公開文件所做的能力分類，不是實機效能或成熟度評分。

**研究裁決：這四套工具具有互補性，而不是單純互相取代的關係。**

- Three.js Game Skills 解決 Agent 如何製作 Web 遊戲。
- GameFactory-3A 解決多引擎及多種類型資產生產。
- GeoMeshy 解決代碼原生模型生成。
- Mirage 解決代碼原生世界生成。
- AES 解決整體工程治理與執行。
- CNPGP 解決如何將這些能力整合為符合用戶設計原意的完整遊戲生產體系。

---

## 九、我建議進一步升級 CNPGP 的外部工具整合方式

現行《CNPGP\_藍圖》已經具備 CAC-11 Provider 契約及外部工具選型，但仍可進一步將外部工具從「候選清單」轉化為可由 Agent 自動調用的正式能力目錄。

建議命名為：

**CNPGP Game Production Capability Registry（GPCR）**

它不應是一個新的大型系統，而是現有 Stack、Provider 契約及鎖檔的具體化。

### 9.1 按能力調用，而非按工具名稱調用

**CNPGP-AMBP 施工任務**

生成具有指定風格的程序化角色

**Capability：character.generate**

依 Profile、授權、品質契約及已驗證能力選用一個 Provider

**統一輸出契約**

模型／生成代碼／Seed／預覽／驗收跡證

未來出現更成熟的程序化建模工具時，CNPGP 只需要增加或替換 Provider，不需要重新設計整個引擎。

### 9.2 建議建立的遊戲能力目錄

| Capability ID | 能力 |
|--------|--------|
| `design.compile` | 遊戲設計規格編制 |
| `game.scaffold` | 遊戲工程建立 |
| `geometry.generate` | 幾何生成 |
| `character.generate` | 角色生成 |
| `material.generate` | 材質生成 |
| `texture.generate` | 貼圖生成 |
| `world.generate` | 世界與場景生成 |
| `terrain.generate` | 地形生成 |
| `animation.rig` | 骨架及綁定 |
| `animation.generate` | 動作生成 |
| `vfx.generate` | 視覺特效 |
| `audio.generate` | 音效及音樂 |
| `physics.simulate` | 物理模擬 |
| `navigation.solve` | 尋路 |
| `gameplay.implement` | 玩法實作 |
| `ui.generate` | 遊戲介面 |
| `asset.optimize` | 資產最佳化 |
| `asset.inspect` | 資產觀測 |
| `game.playtest` | 實際遊玩 |
| `game.profile` | 效能檢測 |
| `game.validate` | 遊戲驗收 |
| `game.package` | 建置及交付 |
| `provider.qualify` | 外部工具資格驗證 |

這 23 項是建議的邏輯能力分類，不是要求自建 23 套工具或 23 個常駐 Agent。

### 9.3 Provider 契約配置示意

```json
{
  "capability": "geometry.generate",
  "selection_policy": "qualified-only",
  "preferred_production": "code-native",
  "providers": [
    {
      "id": "threejs-procedural",
      "mode": "runtime",
      "status": "CANDIDATE"
    },
    {
      "id": "geomeshy",
      "mode": "build-time",
      "status": "CANDIDATE"
    },
    {
      "id": "blender-python",
      "mode": "build-time",
      "status": "CANDIDATE"
    }
  ],
  "required_evidence": [
    "source_recipe",
    "toolchain_lock",
    "license",
    "geometry_report",
    "visual_preview",
    "integration_report"
  ],
  "fail_closed": true
}
```

這是建議的領域配置示意，尚非現行 CNPGP 或 AES 已通過驗證的正式 Schema。

---

## 十、CNPGP 外部工具的最佳導入優先序

## P0

**第一批：核心遊戲生產能力**

Codex、AES、CKRS、Three.js、TypeScript、Vite、Blender Python、Playwright、Vitest、fast-check、Three.js Game Skills 專業技能。

目標：先建立真正能製作及驗收遊戲的完整生產閉環。

---

## P1

**第二批：擴充程序化生產能力**

GeoMeshy、GameFactory-3A 選定模組、FastNoiseLite、Manifold、ZzFX、Rapier、Recast、glTF 工具。

目標：減少 Agent 重複生成及自行實作底層功能的成本。

---

## P2

**第三批：跨引擎與進階生產**

Godot、Phaser、Mirage、進階 VFX、動畫及其他專業 Provider。

目標：擴大遊戲類型覆蓋，證明 CNPGP 的通用性。

---

## P3

**第四批：規模化與持續演進**

GEPA、OpenTelemetry 進階接合、Langfuse／Phoenix、Provider 自動比較及升級。

目標：依實際 DOGFOOD 跡證提高長期生產效率。

以上是本次建議的導入順序，並非上一版藍圖的原始優先級逐字重述。例如，原藍圖將 GeoMeshy 列為 P2 試驗候選，本次根據重新取得的官方能力資料，建議提前至 P1 隔離整合，但不代表已通過資格驗證。

---

## 十一、哪些能力應該由 CNPGP 自建？

即使外部工具已經相當豐富，CNPGP 仍具有不可被單一外部工具取代的核心價值。

| 工程能力 | 外部重用 | CNPGP 專屬建設 |
|--------|--------|--------|
| 渲染引擎 | ✓ |  |
| 物理引擎 | ✓ |  |
| 幾何演算法 | ✓ |  |
| 音訊合成 | ✓ |  |
| 程序化生成器 | 優先 | 缺口補足 |
| 遊戲製作 Skills | 優先 | 契約適配 |
| 遊戲測試框架 | ✓ |  |
| Agent 工程治理 | AES |  |
| 研究與證據檢索 | CKRS |  |
| 用戶設計原意承接 | 部分 | ✓ |
| 遊戲設計缺口補足 | 部分 | ✓ |
| CNPGP-AMBP 領域投影 | AES 基礎 | ✓ |
| Code-Native 生產契約 |  | ✓ |
| 遊戲 Provider 統一接合 |  | ✓ |
| Asset／Game Observatory 整合 | 重用底層 | ✓ |
| 遊戲領域 Multi-Oracle | 重用測試 | ✓ |
| Native E2E 遊戲生產閉環 | AES 基礎 | ✓ |
| 遊戲領域 DOGFOOD 演進 | AES 基礎 | ✓ |

這才是「不造輪子」與「形成專屬引擎能力」之間的最佳平衡。

CNPGP 不應只是 Skills 的集合，也不應只是一份提示詞。

它應逐步形成一套能夠調用成熟外部工具、執行遊戲生產契約、保存完整跡證，並持續改善自身遊戲生產能力的工程體系。

---

## 十二、最終工程鑑定

| 鑑定項目 | 裁決 |
|--------|--------|
| CNPGP 除 AES 外是否已有外部工具規劃？ | **有** |
| 是否包含專門面向 AI Agent 的遊戲製作工具？ | **有** |
| 是否包含 Saltline 式程序化生成工具？ | **有** |
| 是否具備跨引擎擴充設計？ | **有** |
| 是否應全量安裝所有候選工具？ | **NO-GO** |
| 是否應整合現成 Skills 與 Pipeline？ | **GO** |
| 是否應建立 Capability Registry？ | **GO** |
| 是否應自造渲染、物理及測試框架？ | **NO-GO** |
| 是否已有全部工具的實際整合驗收證據？ | **MISSING** |
| 是否已證明完整自動化遊戲生產成熟？ | **尚未成立** |

### 研究證據及限制

本次已讀取並使用 CKRS Research Skill、檢索專案文件、核對現行《CNPGP\_藍圖》，以及重新搜尋公開 GitHub、arXiv 和 Reddit 資料。

研究狀態為 **LIMITED**，原因如下：

- CKRS 完整 CLI 動態 DAG、Evidence Verify 及 Manifest Audit 本次未執行。
- 四套重點工具已取得公開能力資料，但尚無完整獨立實機驗收證據。
- 其他工具主要沿用現行藍圖、歷史研究及本次工程補強建議，未全部完成最新版本稽核。
- 尚未修改 CNPGP 藍圖、安裝外部工具或建立正式 Provider Adapter。
- 不能將本次的 GO 選型裁決當作正式工程 PASS。

## 十三、最終推薦方案

我建議將 CNPGP 的整體定位收斂為：

## CNPGP Engine

Evidence-Driven Self-Evolving Contract-Integrated Agentic Game Production Engine

---

**最值得進一步補強《CNPGP\_藍圖》的地方，不是再增加更多工具名稱，而是將已有的外部工具正式轉化成可被 Agent 自主選用、調用、驗證、替換及持續升級的遊戲生產能力。**

如此，CNPGP 才能真正利用整個外界 AI 遊戲開發生態的技術進步，而不需要依靠自身從零研發所有遊戲製作技術。

## Prompt:
2026/12/21 上午1:22:37

你必須掛載使用「[$ckrs](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式+對應工具鏈，再執行以下研究任務。\
\
任務目標：\
你必須整合前回合的「 鑑定、分析、評估、規劃 」，再進行以下項目的「研究分析 + 交叉比對 + 鑑定評估」：\
"\
這些工具為啥現在才推薦??而不是前幾回合就推薦?
"

任務要求：\
你必須針對任務目標，對全部相關資料進行「研究分析+交叉比對」，再進行鑑定、評估、規劃，並以文字提出完整報告。

## Response:
2026/12/21 上午1:22:48 · gpt-6-2

> **整理 CNPGP 技術選型與工具藍圖**
>
> 
>
> **已執行工作**
>
> 
>
> **已執行工作**
>
> 
>
> **Used container tool**
>
> 
>
> 處理時間為 24s

主人，這個問題確實指出了前幾回合研究與工程規劃上的缺失。

**不是這些外部工具現在才出現，也不是 CNPGP 發展到現在才需要它們，而是前幾回合沒有將「外部現成遊戲生產能力的完整盤點、選型、接合與驗收」提升為一項必須結案的核心工程義務。**

而且需要區分兩種問題：

- 部分工具早在前幾回合就已推薦，卻沒有充分轉化成 CNPGP 的正式生產能力規劃。
- 部分成熟工具直到上一回合才被補充，屬於前期研究覆蓋不足，而非合理的技術時序安排。

這兩種問題的根因不同，不能全部歸咎於外部技術更新太快。

# CNPGP 外部工具選型延遲與研究規劃缺失 RCA 報告

## 一、歷史研究交叉比對：哪些工具其實早就推薦過？

重新檢索《CNPGP\_討論》後，發現上一回合的回答存在一項需要糾正的問題：**將部分早已出現在歷史規劃中的工具，錯誤地描述成新增推薦。**

### 1.1 外部工具推薦歷史追溯

| 外部工具 | 歷史規劃中已出現的階段 | 上一回合是否真正新增 |
|--------|--------|--------|
| Three.js Game Skills | AES 遊戲製作整合研究 | 否 |
| GameFactory-3A | AES 遊戲製作整合研究 | 否 |
| GeoMeshy | AES 遊戲製作整合研究 | 否 |
| Codex Game Studios | AES 遊戲製作整合研究 | 否 |
| Mirage Engine | Saltline 全代碼技術研究 | 否 |
| AssetMaking | Saltline 全代碼技術研究 | 否 |
| PICG | Saltline 全代碼技術研究 | 否 |
| Threedog.js | Saltline 全代碼技術研究 | 否 |
| Manifold | 程序化生成工具研究 | 否 |
| FastNoiseLite | 程序化生成工具研究 | 否 |
| three-bvh-csg | 程序化生成工具研究 | 否 |
| three-mesh-bvh | 程序化生成工具研究 | 否 |
| Rapier | 既有遊戲製作規劃 | 否 |
| Recast Navigation JS | 既有遊戲製作規劃 | 否 |
| Yuka | 既有遊戲製作規劃 | 否 |
| glTF Transform | CNPGP 資產生產規劃 | 否 |
| meshoptimizer | CNPGP 資產生產規劃 | 否 |
| Playwright | 早期遊戲製作規劃 | 否 |
| Vitest | 早期遊戲製作規劃 | 否 |

歷史文件明確保留了 Three.js Game Skills、GameFactory-3A、GeoMeshy 等工具的早期選型矩陣，以及 Mirage、AssetMaking、PICG 等程序化工具的比較結果。fileciteturn37file7fileciteturn37file2

更值得注意的是，《CNPGP\_討論》第十五節甚至已經明確將 Rapier、Recast Navigation JS、Yuka 定位為 Physics、Navigation、AI Provider。fileciteturn37file6

因此，上一回合將 Rapier、Recast、Yuka、glTF Transform、meshoptimizer 描述為新增補強方向，並不準確。

### 1.2 真正的問題不是完全沒有推薦，而是推薦之後沒有完成工程轉化

| 工程階段 | 歷史研究表現 |
|--------|--------|
| 發現外部工具 | 已有相當程度覆蓋 |
| 介紹工具功能 | 已進行 |
| 比較技術方向 | 已進行 |
| 提出採用建議 | 已進行 |
| 映射 CNPGP 能力需求 | 部分完成 |
| 固定 Provider 接合契約 | 已有方向，未完整結案 |
| 逐項版本及授權稽核 | 未完整完成 |
| 實際工具接合 | 缺乏驗收證據 |
| 自主調用及替換 | 缺乏驗收證據 |
| 完整遊戲生產閉環 | 缺乏驗收證據 |

**前幾回合最大的問題，是將「找到外部輪子」當成了「完成外部輪子整合規劃」。**

這兩者的工程價值存在很大差距。

---

## 二、重新鑑定《CNPGP\_藍圖》：問題比單純漏掉工具更深一層

本次直接核對《CNPGP\_藍圖.md》及相關歷史規劃，發現現行藍圖其實已經具備以下設計：

| 原始定位 | 已規劃內容 |
|--------|--------|
| L37 | 外部工具重用優先、Capability Registry |
| L58 | 避免 Provider 與渲染器技術鎖死 |
| L76 | 從薄契約逐步演進成成熟 CNPGP |
| L91 | GeoMeshy、Blender 的選型與成熟度限制 |
| L115 | 程序化幾何、材質及貼圖工具 |
| L116 | 骨架、動畫、SkinnedMesh |
| L118 | Rapier、Recast、Yuka、bitECS |
| L171 | CAC-11 Provider 契約 |
| L548–560 | Provider 介面及調用程式設計 |
| L948 | 遊戲工具 Adapter 施工項目 |

這代表上一回合所提出的 GPCR（Game Production Capability Registry），其核心概念也不是全新的。

現行藍圖早已包含 Capability Registry、Provider 契約及 Adapter 設計。

**因此，不應再另外設計一套 GPCR 子系統，而應補完現有 Capability Registry 的能力覆蓋、工具選型及實際施工規格。**

否則會形成另一種重複造輪子：不只重複造外界的輪子，甚至重複設計自己前幾回合已經規劃的輪子。

---

## 三、為什麼前幾回合會出現這種問題？

以下是依歷史文件可觀察結果所進行的規劃層 RCA。這不是已透過程式重現及排他性實驗確認的軟體根因。

### RCA-01：過度集中在頂層架構設計

**嚴重度：高**

前幾回合的研究重心逐步集中於：

- AES 工程治理與 Native-first。
- CNPGP-AMBP 與用戶原意承接。
- JIT Orchestration、HARNESS、LOOP、動態 DAG。
- Asset Observatory、Game Observatory。
- DOGFOOD、RCA、自迭代與引擎演進。
- Multi-Oracle、Evidence、Fail-Closed。

這些都具有價值，但研究比例失衡。

CNPGP 的首要任務是製作高品質遊戲，而不是建立一套理論上非常完善的 Agent 工程治理體系。

前幾回合應同步深入研究：

| 遊戲生產領域 | 應完成的研究 |
|--------|--------|
| 遊戲設計 | 現成設計 Skills、GDD、玩法設計工具 |
| 程序化建模 | 現成 Geometry Generator |
| 角色製作 | 動物造型、骨架、蒙皮、動畫 |
| 材質製作 | 程序化 PBR、Shader、貼圖 |
| 世界製作 | 地形、道路、建築、植被 |
| 遊戲玩法 | 戰鬥、經濟、狀態、物理 |
| 遊戲 AI | 感知、決策、尋路、群體行為 |
| UI／UX | HUD、選單、操作反饋 |
| 音效 | DSP、程序化音訊 |
| 遊戲 QA | 真實遊玩、視覺、效能 |
| 遊戲交付 | 打包、相容性、授權 |

不應等到用戶再次追問，才將這些能力逐項展開。

### RCA-02：沒有將 Reuse-First 轉化為強制結案門禁

**嚴重度：高**

前幾回合反覆強調：

> 不重複自造外界現有可用輪子。

但實際規劃仍主要停留在原則、候選清單及部分 Provider 契約。

缺少的是逐項回答：

「這項遊戲生產能力，外界是否已有可用實作？現有工具能否直接重用？需要補足什麼？為什麼還需要自行開發？」

例如：

| CNPGP 能力 | 外部重用來源 | 自研責任 |
|--------|--------|--------|
| Geometry Factory | GeoMeshy、Three.js、Manifold | 遊戲特定生成配方 |
| World Factory | Mirage、FastNoiseLite | 遊戲世界規則 |
| Animation Factory | Blender、GameFactory-3A | 角色特有動作 |
| Physics | Rapier | 遊戲規則接合 |
| Navigation | Recast | 戰術移動語義 |
| Asset Observatory | GeoMeshy Viewer、Blender | 統一證據契約 |
| Game Observatory | Playwright、CDP | 遊戲狀態及觀測語義 |
| Game QA | 現成 QA Skills、Vitest | 產品驗收契約 |

應該先完成這種能力映射，再決定 CNPGP 的自研施工範圍。

### RCA-03：研究成果沒有充分累積成單一權威工具目錄

**嚴重度：高**

這是本次交叉比對中最直接、最有證據支持的缺失。

早期已推薦 Three.js Game Skills、GameFactory-3A、GeoMeshy，後續又研究 Mirage、Manifold、FastNoiseLite，再後續加入 Rapier、Recast、Yuka。

但到了上一回合，部分既有工具又被描述為新增推薦。

這顯示歷史研究成果雖然已被保存，卻沒有在回答時充分完成跨回合的工具身分去重及採用狀態對照。

應有的做法是維護同一份版本化工具紀錄：

| 欄位 | 責任 |
|--------|--------|
| Tool ID | 工具唯一識別 |
| First Discovery | 首次發現紀錄 |
| Source | 原始研究來源 |
| Capability | 對應遊戲生產能力 |
| Version | 已核對版本 |
| License | 授權狀態 |
| Decision | 採用、候選、拒絕或延後 |
| Integration | 實際接合狀態 |
| Evidence | 驗收證據 |
| Supersedes | 替換或淘汰關係 |

如此，後續研究應輸出的是**真正的增量變更**，而不是反覆重新推薦同一批工具。

### RCA-04：沒有充分區分「工具研究」與「工具工程資格」

**嚴重度：高**

前幾回合使用了大量「GO」、「優先採用」、「高度適配」等裁決，但這些多數屬於架構選型判斷。

它們不等於：

- 已安裝工具。
- 已確認版本相容。
- 已完成授權與安全審查。
- 已建立 Provider Adapter。
- Agent 已能自主調用。
- 已能產出符合品質要求的遊戲。
- 已通過真實遊戲回歸。

這種狀態區分不足，容易讓用戶誤以為 CNPGP 已經擁有這些實際生產能力。

### RCA-05：研究過度受到近期新工具的吸引

**嚴重度：中高**

主人要求研究 2026 年 11 月 1 日以後的最新技術，目的是吸收最新成果，而不是排除更早已成熟的工具。

Rapier、Recast、Blender Python、Three.js、Manifold、Web Audio 等既有技術，仍然應是重要選型基礎。

正確的研究範圍應同時覆蓋：

| 研究來源 | 目的 |
|--------|--------|
| 成熟既有技術 | 降低自研成本與工程風險 |
| 近期新興技術 | 吸收 Agent-Native 生產能力 |
| 最新研究論文 | 改善方法及驗收策略 |
| 真實遊戲案例 | 驗證技術方向的產品價值 |
| 專案歷史研究 | 避免重複研究及決策漂移 |

不能因為新工具比較符合近期研究日期，就給予超過其實際成熟度的優先權。

### RCA-06：前幾回合沒有完整執行 CKRS 的研究閉環

**嚴重度：高**

CKRS Research Skill 本身已明確要求：

- OutcomeContract。
- 動態 DAG。
- 授權來源完整覆蓋。
- Coverage Gap Check。
- Evidence Verify。
- Triggered Challenge。
- Report Audit。
- Delivery Manifest。

但前幾回合的研究報告多次明確標示 `LIMITED`，並未完成完整 CLI 稽核。

這表示問題不在於 CKRS 缺少相關研究方法，而在於**研究執行沒有完整落實 CKRS 所要求的證據及覆蓋閉環**。

本次也不能把這項問題直接判定為 CKRS 軟體本身的缺陷；目前證據支持的是研究流程落實不足。

---

## 四、前幾回合正確的工程規劃順序應該是什麼？

CNPGP 從最初設計時，就應該以「遊戲生產能力需求」為出發點，反向決定需要哪些外部工具，以及 CNPGP 自己需要補足什麼。

前幾回合並非完全沒有執行這些工作，而是第 02～04 項沒有完整結案，就大量深入第 05、06、08 項。

結果就是頂層架構越來越完善，但底層實際遊戲生產能力仍需要用戶反覆追問。

---

## 五、這會對 CNPGP 造成什麼工程風險？

| 問題 | 潛在後果 | 風險 |
|--------|--------|--------|
| 外部工具研究不完整 | 重複開發已有功能 | 高 |
| 工具能力映射不完整 | AMBP 施工能力出現缺口 | 高 |
| 重複推薦既有工具 | 研究 Token 與時間浪費 | 中高 |
| Provider 未實際接合 | Agent 找不到可用工具 | 高 |
| 候選被誤認為已導入 | 虛假的生產能力宣告 | 高 |
| 過早設計通用框架 | 架構複雜度增加 | 高 |
| 缺乏工具比較基準 | 無法客觀選擇更好的工具 | 高 |
| 過度集中工程治理 | 遊戲實際品質未同步提升 | 高 |
| 研究成果未轉為執行能力 | DOGFOOD 無法有效累積 | 高 |

尤其最後一項，直接影響主人要求的自我演進能力。

CNPGP 不只需要累積遊戲製作經驗，也必須累積「哪些外部工具在什麼情境下最有效」的實際工程經驗。

---

## 六、最佳修補方案：強化既有 CAC-11，而非再造新系統

我不建議推翻《CNPGP\_藍圖》，也不建議新增另一套獨立的工具治理平台。

應直接補強既有的 CAC-11 Provider 契約及 Capability Registry。

建議將下列機制命名為 **Reuse-First Capability Closure（RFCC，重用優先能力閉合）**。

這是本次提出的候選工程方法名稱，不是已存在的業界標準，也不是要求新增一個獨立 Plugin。

### 6.1 建立完整遊戲生產能力覆蓋矩陣

| 生產領域 | 必須盤點的能力 |
|--------|--------|
| Game Design | GDD、玩法、關卡、平衡、經濟 |
| Game Engineering | Runtime、架構、資料、狀態 |
| Procedural Geometry | CSG、SDF、Mesh、模型 |
| Procedural Materials | Shader、PBR、貼圖 |
| Character Production | 角色、骨架、蒙皮 |
| Animation | IK、FK、動作、混合 |
| World Production | 地形、道路、建築、植被 |
| Game AI | 感知、決策、群體行為 |
| Physics | 碰撞、剛體、空間查詢 |
| Navigation | 尋路、NavMesh、避障 |
| VFX | 粒子、光效、戰鬥特效 |
| Audio | 音效、音樂、DSP |
| UI／UX | HUD、選單、互動、可用性 |
| Optimization | LOD、快取、壓縮、批次 |
| Game QA | 實跑、試玩、規則、畫面 |
| Delivery | 打包、授權、相容性 |
| Engine Evolution | 跡證、RCA、Provider 升級 |

這 17 個領域應作為通用 CNPGP 的候選覆蓋矩陣，再依個別遊戲的 AMBP 確定哪些能力適用，而非要求每款遊戲全部使用。

### 6.2 強制執行 Reuse／Adapt／Build 裁決

每項能力必須具有明確處置狀態。

**REUSE：直接重用**

現有工具已滿足能力契約，不再自行開發。

---

**ADAPT：薄接合**

現有工具提供核心能力，CNPGP 只補 Adapter、契約及驗收。

---

**BUILD：必要自研**

已有證據證明外部工具無法滿足需求，才開發必要缺口。

---

**DEFER／N/A：延後或不適用**

非當前施工必要能力，保存理由及重新啟用條件。

不能只因 Agent 有能力寫出某個函式庫，就允許它重新製作已有成熟實作的功能。

### 6.3 將外部工具轉化為真正的可執行能力

建議建立以下工具生命週期：

未通過後續階段的工具，不能因為研究報告推薦過，就直接跳到 `ACTIVE`。

---

## 七、如何讓 AES＋CKRS＋CNPGP 自動避免再次發生這類問題？

這次研究缺失本身，就可以成為 CNPGP 未來 DOGFOOD 的一個案例。

建議將它轉化為以下執行規則。

| 觸發事件 | 自動處理方式 |
|--------|--------|
| AMBP 出現新的遊戲生產能力 | 查既有 Capability Registry |
| 找到已合格 Provider | 直接重用 |
| 找到候選 Provider | 執行必要資格審查 |
| 沒有適合 Provider | 觸發 CKRS 外部工具研究 |
| 外部工具部分滿足需求 | 建立薄 Adapter |
| 外部工具無法滿足需求 | 產生自研必要性證據 |
| 工具執行失敗 | 進入 RCA，區分工具、Adapter、環境及輸入問題 |
| 工具反覆造成阻斷 | AES 啟動受控 Provider 修補或替換 |
| 發現更成熟工具 | 建立候選版本及比較驗收 |
| 新 Provider 通過驗收 | 更新 Registry 與 Stack Lock |
| 歷史工具被再次推薦 | 去重，僅保存新增證據與決策差異 |

這樣就不需要每次由主人提醒：「外面不是已經有這種工具了嗎？」

CNPGP 應將外部輪子的搜尋、重用、接合、驗收與演進，視為自身生產能力的一部分。

但也不應每次執行任務都重新搜尋整個網路。已合格且沒有失效跡象的 Provider 應直接重用，只有能力缺口、版本變更、實際失敗或新需求才觸發 JIT Research。

這才符合主人要求的效率最大化。

---

## 八、建議新增的工程驗收門禁

以下門禁應整合進現有 CAC-11 與 G00／G01／G02 等適用門禁，而不是另外建立一套互相競爭的 Gate 系統。

| 驗收項目 | 建議標準 |
|--------|--------|
| Capability Coverage | 已識別的必要能力處置率 100% |
| Reuse Assessment | 必要能力的重用評估覆蓋率 100% |
| Build Justification | 無理由重複自研項目為 0 |
| Provider Traceability | 已選工具來源及版本可追溯率 100% |
| Duplicate Tool Identity | 未處理的重複工具身分為 0 |
| License Coverage | 正式使用工具授權處置率 100% |
| Provider Qualification | 當前任務使用的 Provider 均已合格 |
| Invocation Evidence | 實際工具調用具有可追溯證據 |
| Integration Regression | Provider 替換不破壞既有合格能力 |
| Unresolved Critical Gap | 當前交付範圍內未處置的關鍵能力缺口為 0 |

這裡的 100% 是針對已固定範圍、已識別的必要能力與工程義務，不是宣稱已搜尋到全世界所有工具。

---

## 九、對 CNPGP 現有藍圖的修補規劃

| 既有模組 | 建議修補內容 |
|--------|--------|
| CNPGP-AMBP | 加入遊戲生產能力需求映射 |
| CAC-11 Provider | 強化 Reuse-First 強制處置 |
| Capability Registry | 補足工具身分、版本、來源、資格與歷史 |
| Stack Lock | 固定實際採用的外部工具 |
| Skills | 優先重用外部成熟遊戲 Skills |
| Profile | 明確定義不同遊戲類型的 Provider 選用政策 |
| AAF-CN | 建立外部生成器能力與自研缺口映射 |
| Observatory | 優先重用外部觀測、渲染及分析工具 |
| HARNESS | 實際工具調用、隔離及證據保存 |
| JIT DAG | 加入能力缺口觸發的研究與資格驗證 |
| AES DOGFOOD | 累積工具成功、失敗、成本及修補經驗 |
| Acceptance | 增加能力覆蓋與重用證據驗收 |

**這是一項針對現有藍圖的補缺修正，不需要重新設計 CNPGP。**

---

## 十、最終鑑定裁決

| 鑑定問題 | 裁決 |
|--------|--------|
| 這些工具是否全部是現在才發現？ | 否 |
| 前幾回合是否已推薦多數重點工具？ | 是 |
| 上一回合是否存在重複推薦及新增狀態誤判？ | 是 |
| 前期研究是否充分完成工具工程轉化？ | 否 |
| 是否過度集中在頂層架構？ | 是，從歷史報告的規劃重心可見 |
| 是否已完整落實 Reuse-First？ | 證據不足 |
| 是否需要推翻 CNPGP？ | 不需要 |
| 是否需要新增另一套 GPCR 系統？ | 不需要 |
| 是否應補強 CAC-11 與 Capability Registry？ | **GO** |
| 是否應建立外部工具重用優先門禁？ | **GO** |
| 是否應將本次缺失納入 DOGFOOD？ | **GO，作為候選改善提案** |

### 本次研究的證據限制

本次已掛載並讀取 CKRS Research、Technical Investigation Skills，使用專案文件檢索及本地藍圖核對進行歷史交叉比對。

但目前環境未找到可直接執行的 CKRS CLI，因此完整動態 DAG、Evidence Verify、RCA 排他性實驗及 Manifest Audit 未執行。研究狀態仍為 `LIMITED`。

本次未逐行重審全部七份附件，也未重新查證每套外部工具的最新版本及授權；裁決主要針對歷史研究與規劃缺失，而非工具本身的正式資格認證。RFCC、生命週期及補強門禁是我提出的候選設計，尚未經主人核定，亦未修改原始藍圖。

---

## 十一、建議下一步

我建議下一步不要再單純進行一輪外部工具推薦，而是直接對《CNPGP\_藍圖》進行一次專項補缺：

**CNPGP External Capability &amp; Reuse-First Closure Audit**

完整交付外部工具歷史去重、能力覆蓋矩陣、現成輪子盤點、Provider 選型、Reuse／Adapt／Build 裁決、施工缺口及正式驗收映射，並逐項確認哪些內容已經存在於藍圖，哪些才是真正需要新增的內容。

[執行 CNPGP 外部工具與重用能力完整稽核]

**最終而言，主人原本要求的就是一套最大化整合外界成熟遊戲生產技術的 CNPGP，而不是一套主要依靠自身研發遊戲製作技術的 CNPGP。**

這項原意從一開始就已經相當明確。前幾回合沒有充分將它落實為可執行、可驗收的工程義務，是我的研究與規劃缺失，不應該由主人透過一次又一次追問來補足。

## Prompt:
2026/12/21 上午1:24:36

你必須掛載使用「[$ckrs](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式+對應工具鏈，再執行以下研究任務。\
\
任務目標：\
你必須整合前回合的「 鑑定、分析、評估、規劃 」，再進行以下項目的「研究分析 + 交叉比對 + 鑑定評估」：\
"\
&#x20;@CNPGP_藍圖.md 內是否有整合前述提出的工具?
"\
\
任務要求：\
\
你必須針對任務目標，對全部相關資料進行「研究分析+交叉比對」，再進行客觀公正、不帶預設立場的鑑定、評估、高信心度裁決，不可用"如果、可能、須測試"的角度回答，最後以文字提出完整報告。

[Attachment: CNPGP_藍圖.md]

## Response:
2026/12/21 上午1:24:46 · gpt-6-2

> **檢查遊戲開發資源與環境**
>
> 
>
> **檢查遊戲開發資源與環境**
>
>
> **已執行工作**
>
> 
>
> **已執行工作**
>
> 
>
> **已執行工作**
>
> 
>
> 處理時間為 17s

主人，本次鑑定的重點不是《CNPGP\_藍圖.md》有沒有提到這些工具的名稱，而是這些工具是否真正被納入 CNPGP 的 **Skills-Plugin、Stack、Profile、Provider、HARNESS、JIT Orchestration、AMBP 施工與驗收體系**。

必須嚴格區分以下五個整合層級，否則會再次將「研究推薦」誤判為「工程整合」。

| 層級 | 整合程度 | 判定依據 |
|--------|--------|--------|
| L1 | 研究收錄 | 藍圖提及工具及其用途 |
| L2 | 架構選型 | 明確定位工具的責任及採用政策 |
| L3 | 契約整合 | 具有 Provider、調用、輸入輸出及驗收規格 |
| L4 | 實作整合 | 已安裝、接合並可由 Agent 實際調用 |
| L5 | 生產驗收 | 已通過真實遊戲生產及回歸驗收 |

藍圖具備 L2 或 L3，不代表 CNPGP 已經具備 L4 或 L5 的實際能力。

# CNPGP 藍圖外部工具整合完整性鑑定報告

**鑑定對象：**《CNPGP\_藍圖.md》
\*\*文件版本：\*\*2026-12-20｜v0.1.0-RC1
\*\*鑑定方式：\*\*CKRS Research、Technical Investigation、專案文件交叉比對、原始文件定位、契約完整性分析。

## 一、核心鑑定結論

**外部工具研究收錄**

前述主要工具已納入藍圖

(已具備)

---

**外部工具架構選型**

已區分工具類別及採用優先級

(已具備)

---

**通用 Provider 整合契約**

CAC-11、Registry、Adapter、生命週期

(已規劃)

---

**個別工具專屬整合規格**

缺少逐工具完整接合及施工細節

(部分具備)

---

**工具實際安裝與自主調用**

文件未提供已完成的工程證據

(NOT\_RUN)

---

**完整遊戲生產資格**

沒有正式生產驗收證據

(MISSING)

**最終裁決：有整合，而且前述主要外部工具大部分已經正式收錄於藍圖的架構規劃之中。但目前完成的是「候選工具選型＋通用整合架構」，尚未完成「逐工具可執行的工程整合規格」。**

因此，並不需要重新建立一套 CNPGP 外部工具整合架構，而是需要補完現有架構的施工細節。

---

# 二、前述外部工具逐項交叉比對

以下依據《CNPGP\_藍圖.md》第 4.8 節及相關章節進行鑑定。

## 2.1 AI AGENT 遊戲製作 Skills／Plugin

| 外部工具 | 藍圖定位 | 整合程度 |
|--------|--------|--------|
| Three.js Game Skills | L63、L212 | L2：選擇性重用 |
| OpenAI three-webgl-game | L212 | L2：選擇性重用 |
| CloudAI-X Skills | L212 | L2：選擇性重用 |
| GameFactory-3A | L218 | L1：候選 |
| Tencent Game Creation Agents | L218 | L1：候選 |
| Codex Game Studios | L218 | L1：候選 |
| wolffe Three.js Skills | L218 | L1：候選 |
| ThreeNative | L218 | L1：候選 |
| Automated GDD | L218 | L1：候選 |
| BMAD | L218 | L1：候選 |
| Godogen | L218 | L1：候選 |
| guizang-game-skill | L218 | L1：候選 |

### 鑑定

這部分工具已經被納入 CNPGP 的整體規劃。

但藍圖目前沒有逐項規定：

- 哪些外部 SKILL.md 直接重用。
- 哪些 Skills 需要薄接合或改寫。
- 哪些 Skills 由 CNPGP 自動載入。
- 外部 Skills 如何映射至 CNPGP 的八個核心 Skills。
- 外部 Skills 的觸發、版本、輸入輸出與驗收條件。

因此，**AI AGENT 遊戲製作 Skills 的整合，目前主要停留在選型及重用政策，而不是完整的技能接合施工規格。**

---

## 2.2 CNPGP 核心程序化遊戲生產工具

| 外部工具 | 藍圖定位 | 整合程度 |
|--------|--------|--------|
| Three.js | L205、L210 | L2：預設 Web Runtime |
| GeoMeshy | L64、L213 | L2：P1 按需 |
| Blender Python | L213、L224 | L2：P1 按需 |
| Mirage Engine | L218 | L1：候選 |
| AssetMaking | L218 | L1：候選 |
| PICG | L218 | L1：候選 |
| Threedog.js | L218 | L1：候選 |
| three-bvh-csg | L213 | L2：P1 按需 |
| Manifold | L213 | L2：P1 按需 |
| FastNoiseLite | L213 | L2：P1 按需 |
| three-mesh-bvh | L213 | L2：P1 按需 |
| glTF Transform | L213 | L2：P1 按需 |
| meshoptimizer | L213 | L2：P1 按需 |
| ShaderMaterial | L215 | L2：P1 按需 |

### 鑑定

這是 CNPGP 最重要的核心技術領域。

《CNPGP\_藍圖.md》L213 已經明確記載：

> GeoMeshy、Blender Python、three-bvh-csg、Manifold、FastNoiseLite、three-mesh-bvh、glTF Transform、meshoptimizer

這代表前幾回合研究提出的程序化幾何、模型生成、布林運算、噪聲生成、空間加速及資產最佳化工具，確實已經整合進候選 Stack。

但仍然存在一個重要缺口：

**藍圖沒有明確規定這些工具如何共同構成 AAF-CN 的實際生產 Pipeline。**

例如，尚未完整固定以下能力鏈的個別工具責任。

建議補足的 AAF-CN 工具接合鏈（非現有已實作流程）

這些工具不需要每項資產全部使用。CNPGP 應根據資產需求、生成時機及品質契約，按需選擇合格 Provider。

---

## 2.3 遊戲 Runtime、AI、物理與尋路

| 外部工具 | 藍圖定位 | 整合程度 |
|--------|--------|--------|
| Node.js | L210 | L2：P0 Reference |
| TypeScript | L205、L210 | L2：P0 Reference |
| Vite | L205、L210 | L2：P0 Reference |
| Three.js WebGL2 | L205、L224 | L2：預設 Web Runtime |
| Rapier | L214 | L2：P1 按類型 |
| Recast Navigation JS | L214 | L2：P1 按類型 |
| Yuka | L214 | L2：P1 按類型 |
| XState | L214 | L2：P1 按類型 |
| OpenSpiel | L214 | L2：P1 按類型 |
| Godot | L205 | L2：候選 Runtime |
| Phaser | L205 | L2：候選 Runtime |
| Pixi | L205 | L2：候選 Runtime |
| bitECS | 未找到明確收錄 | MISSING |

### 鑑定

主要 Runtime、遊戲 AI、物理及導航工具均已被收錄。

但本次直接重新核對原始文件後，發現 **bitECS 並未出現在《CNPGP\_藍圖.md》的明確工具選型中**。

上一回合我曾將 bitECS 誤列為藍圖已有內容，本次予以糾正。

另外，Rapier、Recast Navigation JS、Yuka 在《口牙爭霸\_AI遊戲製作\_藍圖.md》中的整合規劃，實際上比通用 CNPGP 藍圖更加具體。

例如該文件 L1208-1210 已經記載：

| 領域 | 具體套件 |
|--------|--------|
| Navigation | `@recast-navigation/core`、`@recast-navigation/generators` |
| Physics | `@dimforge/rapier3d-compat` |
| AI | `yuka` |

而 CNPGP 藍圖目前只記錄工具名稱、優先級及通用 Provider 政策。

這說明部分既有專案級工程知識，尚未充分轉化為 CNPGP 的可重用 Provider 規格。

不過 CNPGP 是通用遊戲生產引擎，不能因此將《口牙爭霸》的 RTS 技術選型強制套用於所有遊戲。

---

## 2.4 程序化音效、音樂及 VFX

| 外部工具 | 藍圖定位 | 整合程度 |
|--------|--------|--------|
| Web Audio | L210 | L2：P0 Reference |
| ZzFX | L215 | L2：P1 按需 |
| Tone.js | L215 | L2：P1 按需 |
| three.quarks | L215 | L2：P1 按需 |
| ShaderMaterial | L215 | L2：P1 按需 |
| ElevenLabs | L219 | L2：預設關閉 |

### 鑑定

符合 CNPGP 的 Code-Native 及混血技術方向。

但缺少個別音訊與特效工具的正式調用契約，包括程序化音效生成、音樂生成、空間音訊、音量混合、粒子生成、視覺特效及效能預算。

其中 ElevenLabs 被定位為需 Owner 授權的外部媒體工具，而非 CNPGP 預設的程序化音訊生成方式。這項區分符合原始設計方向。

---

## 2.5 Observatory、Game QA 與真實遊戲試玩

| 外部工具 | 藍圖定位 | 整合程度 |
|--------|--------|--------|
| Playwright Test | L211 | L2：P0 |
| Playwright CLI | L65、L211 | L2：P0 |
| Playwright Skills | L65、L211 | L2：P0 |
| Chromium | L211 | L2：P0 |
| Vitest | L211 | L2：P0 |
| fast-check | L211 | L2：P0 |
| JSON Schema | L211 | L2：P0 |
| Chrome DevTools Protocol | L216 | L2：P1／P2 |
| Spector.js | L216 | L2：P1／P2 |
| FFmpeg | L216 | L2：P1／P2 |
| OpenTelemetry GenAI | L216 | L2：P1／P2 |
| Weaver | L216 | L2：P1／P2 |

### 鑑定

這部分的架構規劃相對完整。

除了工具名稱，藍圖也已經規定：

- Asset Observatory。
- Game Observatory。
- Multi-Oracle Verification。
- 真實玩家操作及旅程驗收。
- 多模態視覺審查。
- 執行跡證與回歸驗收。
- 效能門禁。
- 獨立審查及 Fail-Closed。

缺口主要在於個別工具如何自動完成這些義務，而非缺少 QA 架構本身。

例如 Playwright 已被列為 P0，但藍圖沒有提供完整的 Game Playtest Provider 實作規格，包含啟動遊戲、操作 Canvas、取得遊戲狀態、擷取畫面、保存 Trace、比對 Oracle、失敗後交付 RCA 等細節。

---

## 2.6 DOGFOOD、自我演進、供應鏈及工具治理

| 外部工具 | 藍圖定位 | 整合程度 |
|--------|--------|--------|
| AES | L103-120、L209 | L3：核心協作契約候選 |
| CKRS | L106、L209 | L3：研究協作契約候選 |
| PA Blueprint Compiler | L107 | L3：AMBP 接合候選 |
| PA FDE | L108 | L3：施工及驗收接合候選 |
| Git | L209 | L2：P0 |
| Python 3.11+ | L209 | L2：P0 |
| Renovate | L217 | L2：按需 |
| Dependabot | L217 | L2：按需 |
| OSV | L217 | L2：按需 |
| CycloneDX | L217 | L2：按需 |
| SLSA | L217 | L2：按需 |
| OpenSSF Scorecard | L217 | L2：按需 |
| GEPA | L217 | L2：隔離局部最佳化 |
| Langfuse | 未找到明確收錄 | MISSING |
| Phoenix | 未找到明確收錄 | MISSING |

AES 的 SBB、AIKD、OIRP、RCA／CI 擴充及 CEE 也已經納入藍圖，但正式接口仍被標記為 `MISSING`。

### 鑑定

CNPGP 的 DOGFOOD、自我演進及工具升級治理，已經具有相當明確的設計方向。

Langfuse、Phoenix 等早期研究提及的觀測平台未被正式收錄，但不構成當前核心阻斷。藍圖已選擇先使用本地 JSONL 與 AES Evidence，避免過早部署額外服務。

這是合理的精簡方向，不應為了追求工具數量而將所有候選全部安裝。

---

# 三、藍圖到底有沒有建立外部工具整合機制？

有，而且不只一處。

## 3.1 CAC-11 Provider 協作契約

《CNPGP\_藍圖.md》L102：

> CAC11｜Provider｜版本、授權、安全、接口、比較、回滾

這已經明確規定外部工具需要經過統一的治理契約。

## 3.2 Capability Provider Registry

L221 規定每個 Provider 應記錄：

| 欄位 | 工程責任 |
|--------|--------|
| ID | 工具唯一識別 |
| Version／Commit／Hash | 版本及來源固定 |
| License | 授權管理 |
| Capabilities | 提供的遊戲生產能力 |
| Input／Output Schema | 輸入輸出契約 |
| Host／Platform | 執行環境 |
| Permissions／Network | 權限及網路 |
| Cost | 使用成本 |
| Verification | 驗收規格 |
| Rollback | 回滾機制 |

因此，**Capability Registry 的核心資料結構已經被規劃。**

前一回合提出的 RFCC 重用優先能力閉合，應該直接擴充這個 Registry，而不是再建立另一個 Registry。

## 3.3 Provider 生命週期

L202 已經明確記載：

這代表前一回合建議建立的工具生命週期，大部分核心內容已存在於藍圖。

真正需要補充的是生命週期各階段的可執行條件、狀態轉換及證據要求，而不是重新命名並另建系統。

## 3.4 通用 Adapter 程式設計

藍圖 L315-326 已經提供以下 TypeScript 候選接口：

```typescript
export interface ManagedProvider<I, O> {
  readonly capability: string;

  execute(
    input: I,
    context: RunContext
  ): Promise<O>;
}
```

並提供 AES Grant 驗證後再執行 Provider 的候選程式：

```typescript
export async function managed<I, O>(
  aes: AesPort,
  p: ManagedProvider<I, O>,
  input: I,
  c: RunContext
): Promise<O> {
  if (!(await aes.verifyGrant(c, p.capability))) {
    throw new Error('BLOCKED_GRANT');
  }

  return p.execute(input, c);
}
```

這是實際存在於藍圖中的設計，而不是本次新提出的架構。

不過 L328 也明確指出，該示例尚未完整實作 scope、lease、revision、effect reconciliation 等正式施工要求，不得直接用於正式施工。

所以這屬於 L3 通用契約候選，而不是 L4 已完成的 Adapter。

---

# 四、八個核心 Skills 是否已經整合外部工具？

現有藍圖 L205 定義八個核心 Skills。

| CNPGP Skill | 已規劃職責 | 應補完的外部工具接合 |
|--------|--------|--------|
| cnpgp | 入口、CAC | AES、CKRS、Provider 發現 |
| cnpgp-game-design | 遊戲設計 | BMAD、Automated GDD、GameFactory-3A |
| cnpgp-ambp-domain | AMBP 領域映射 | PA Blueprint Compiler |
| cnpgp-procedural-assets | 程序化資產 | GeoMeshy、Blender、Manifold 等 |
| cnpgp-game-runtime | 遊戲 Runtime | Three.js、Rapier、Recast、Yuka 等 |
| cnpgp-experience | 遊戲體驗 | Game Skills、音訊、VFX、UI／UX |
| cnpgp-observatory-qa | 觀測與驗收 | Playwright、Vitest、CDP、FFmpeg 等 |
| cnpgp-evolution | 證據演進 | AES DOGFOOD、GEPA、Renovate 等 |

上表右欄是本次依現有工具分類整理的建議映射，並非藍圖已逐項完成的 Skill 調用配置。

### 裁決

**八個核心 Skills 已具備承接外部工具的合理責任邊界，但尚未完整規定每個 Skill 如何自動調用相應外部工具。**

因此，不需要再增加十幾個獨立的 CNPGP Skills，而應優先完成現有八個 Skills 的外部能力映射。

---

# 五、Stack、Profile、HARNESS、JIT 整合完整性

| 系統環節 | 現有藍圖內容 | 鑑定 |
|--------|--------|--------|
| Skills-Plugin | 八個核心 Skills、宿主打包政策 | 部分完整 |
| Stack | 分類工具及 P0／P1／P2 選型 | 已規劃 |
| Stack Lock | 規劃建立固定依賴文件 | 未實作 |
| Production Profile | AES 協作及治理配置 | 已有候選 |
| Game Profile | Runtime、資產政策、品質配置 | 已有候選 |
| Capability Registry | 能力映射及 Provider 欄位 | 已規劃 |
| Provider Adapter | 通用 TypeScript 接口 | 已有候選 |
| 個別工具 Adapter | 尚無完整逐工具規格 | 缺口 |
| HARNESS | AES Grant、執行及證據治理 | 已規劃 |
| JIT Orchestration | 按需研究及施工 | 已規劃 |
| 動態 DAG | 使用 AES 任務治理 | 已規劃 |
| 工具自動選用 | 能力型 Provider 方向 | 部分完整 |
| 工具自動替換 | 比較、晉升、回滾 | 已規劃 |
| Reuse-First 強制門禁 | 已有原則及部分契約 | 部分完整 |
| 工具生產驗收 | 通用 Gate 及回歸要求 | 尚無實跑證據 |

## 關鍵反證：藍圖自己已承認尚未完成工具工程整合

《CNPGP\_藍圖.md》L221：

> 所有候選均未在本輪安裝或資格測試。

L392 的 CR07：

> 外部工具版本、license、漏洞、benchmark 未核。

L484-485 的施工變更計畫：

| 施工項目 | 狀態 |
|--------|--------|
| `stack/toolchain.lock.json` | ADD，未實作 |
| `stack/providers/` | ADD，未實作 |

因此，不能將目前藍圖的工具整合規劃直接認定為已經完成工具鏈整合。

---

# 六、前一回合提出的補強方案，有多少已經存在？

這是本次交叉比對的重要結果。

| 前一回合建議 | 藍圖現有內容 | 裁決 |
|--------|--------|--------|
| 建立 Capability Registry | L221 | 已存在，不重建 |
| 建立 Provider 契約 | CAC11、L102 | 已存在，不重建 |
| 工具版本及授權管理 | L221、G09 | 已存在 |
| Provider 生命週期 | L202 | 已存在 |
| Provider 比較及替換 | L202、T14 | 已存在 |
| Stack Lock | L484 | 已規劃施工 |
| Provider Adapter | L315-328 | 已有通用候選 |
| 工具失敗 RCA | L191、AES 協作 | 已規劃 |
| DOGFOOD 工具演進 | L200-202 | 已規劃 |
| 工具回滾 | CAC11、T14 | 已存在 |
| 完整能力覆蓋矩陣 | 僅部分能力列舉 | 需要補完 |
| Reuse／Adapt／Build 逐項裁決 | 未完整展開 | 需要補完 |
| 外部工具歷史去重 | 未形成完整工具紀錄 | 需要補完 |
| 個別工具調用規格 | 缺少逐工具施工細節 | 需要補完 |
| Skill→Capability→Provider 映射 | 未完整展開 | 需要補完 |
| Provider 專屬驗收矩陣 | 通用 Gate 已有，個別不足 | 需要補完 |

**前一回合提出的改善方向，有相當一部分其實已經存在於《CNPGP\_藍圖.md》。**

因此，前一回合的修補範圍估計過大。現在應縮小至真正缺失的部分。

---

# 七、真正需要補強的七項工程義務

## 7.1 完整 Capability Coverage Matrix

現有 L221 列舉了 Geometry、Material、Character、Animation、World、Audio、Asset Render、Game Playtest 等能力。

但尚未形成完整的遊戲生產能力矩陣。

建議補足以下領域，並與 AMBP A00-A15 映射。

| 能力領域 | 主要候選工具 |
|--------|--------|
| Game Design | BMAD、Automated GDD |
| Procedural Geometry | Three.js、GeoMeshy、Manifold |
| Procedural Materials | ShaderMaterial、Noise |
| Character | GeoMeshy、Blender Python |
| Animation | Three.js、Blender Python |
| World Generation | FastNoiseLite、Mirage |
| Game Runtime | Three.js、Godot、Phaser、Pixi |
| Game AI | Yuka、OpenSpiel |
| Physics | Rapier |
| Navigation | Recast Navigation JS |
| State／ECS | XState、bitECS 候選 |
| Audio | Web Audio、ZzFX、Tone.js |
| VFX | three.quarks、ShaderMaterial |
| UI／UX | Three.js Game Skills、Web UI |
| Optimization | meshoptimizer、glTF Transform |
| Playtest／QA | Playwright、Vitest、fast-check |
| Observability | CDP、Spector.js、FFmpeg |
| Evolution | AES、CKRS、GEPA |
| Supply Chain | OSV、CycloneDX、Renovate |

這些是能力覆蓋項目，不是要求所有工具成為必裝依賴。

## 7.2 逐工具 Reuse／Adapt／Build 裁決

以下是建議的初始工程處置，而非已取得資格的正式選型。

| 工具 | 建議處置 |
|--------|--------|
| Three.js | REUSE＋遊戲 Runtime 接合 |
| GeoMeshy | ADAPT |
| Blender Python | ADAPT |
| Manifold | REUSE |
| FastNoiseLite | REUSE |
| Rapier | ADAPT |
| Recast Navigation JS | ADAPT |
| Yuka | REUSE／ADAPT |
| Playwright | REUSE＋遊戲領域 Adapter |
| Vitest | REUSE |
| Three.js Game Skills | 選擇性 REUSE |
| GameFactory-3A | 選擇性 REUSE |
| Mirage Engine | 局部能力評估 |
| AAF-CN 統一契約 | BUILD |
| Game Observatory 領域語義 | BUILD |
| Game Oracle 領域驗收 | BUILD |

CNPGP 應自行開發的是外部工具之間真正缺少的領域能力、契約及接合，而非重新開發物理、尋路、幾何運算等成熟技術。

## 7.3 個別 Provider 完整規格

以 GeoMeshy 為例，現有藍圖只有工具選型及通用 Provider 欄位。

應進一步形成如下候選規格：

```yaml
provider:
  id: geomeshy
  status: CANDIDATE

  capabilities:
    - geometry.generate
    - geometry.validate
    - asset.render

  integration:
    ownerSkill: cnpgp-procedural-assets
    execution: external-cli
    generationMode: build-time

  qualification:
    license: MISSING
    version: MISSING
    executableInterface: MISSING
    compatibility: NOT_RUN
    productionBenchmark: NOT_RUN

  evidence:
    - generator-source
    - input-parameters
    - seed
    - generated-artifact
    - geometry-report
    - rendered-preview

  promotion:
    regressionRequired: true
    rollbackRequired: true
```

這是本次提出的示意規格，不是 GeoMeshy 官方接口，也不是現有 CNPGP 已實作的設定。

重點在於每套工具都應具有這種可供 Agent 讀取、施工及驗收的個別能力契約。

## 7.4 Skill 與 Provider 自動調用映射

應讓 Agent 接到 AMBP 任務後，依據能力需求自動找到合格工具，而非重新猜測工具名稱。

**CNPGP-AMBP**

任務需要程序化角色模型

**cnpgp-procedural-assets**

解析角色及資產契約

**Capability Registry**

geometry.generate／character.generate

**AES HARNESS**

授權、執行、跡證、失敗處理

**Observatory ＋ Game Oracle**

可視化、規則、品質及回歸驗收

上述是現有架構需要補足的具體調用映射，而不是新的 Orchestration Engine。

## 7.5 外部工具專屬驗收

| Provider | 核心驗收義務 |
|--------|--------|
| GeoMeshy | 模型生成、幾何品質、可重現性 |
| Blender Python | 建模、骨架、動畫、匯出 |
| Manifold | 布林運算、拓撲正確性 |
| FastNoiseLite | Seed、地形生成、邊界一致性 |
| Rapier | 碰撞、初始化、物理一致性 |
| Recast | 路徑、障礙、導航更新 |
| Yuka | 感知、行為及決策接合 |
| Playwright | 真實遊戲操作、Trace、截圖 |
| Vitest | 規則、狀態及回歸 |
| meshoptimizer | 資產壓縮及品質保留 |
| ZzFX | 音效生成、播放及資源預算 |

現有 G04-G09 及 T14 已經提供上層驗收框架，應直接將這些 Provider 專屬驗收義務掛接至既有 Gate。

## 7.6 完整工具歷史及選型證據

Capability Registry 應增加首次發現來源、歷史決策、拒絕原因、替換關係及失效條件。

這樣 CKRS 在進行下一次研究時，才能先查詢已有研究成果，避免重複推薦及反覆消耗 Token。

## 7.7 Reuse-First 強制施工門禁

每一項 AMBP 施工能力，都應具有以下其中一種明確處置：

`REUSE`、`ADAPT`、`BUILD`、`DEFER`、`NOT_APPLICABLE`。

缺少處置證據的必要能力，不得直接進入正式施工。

這是前一回合 RFCC 建議真正需要新增的核心工程約束。

---

# 八、是否需要大幅修改《CNPGP\_藍圖.md》？

**不需要推翻或重新設計，但需要進行一次具體的工程補缺修訂。**

建議修訂位置如下。

| 原始章節／模組 | 修訂內容 | 處置 |
|--------|--------|--------|
| §4.8 Skills／Plugin／Stack／Profile | 完整工具及能力映射 | 擴充 |
| CAC11 Provider | Reuse-First 強制裁決 | 擴充 |
| Provider Registry | 工具歷史、選型、資格狀態 | 擴充 |
| §5.6 Adapter 接口 | 個別工具接合規格 | 擴充 |
| CNPGP-AMBP | Capability Requirements | 擴充 |
| Production／Game Profile | Provider 選用政策 | 擴充 |
| §6 Implementation &amp; Test | Provider 施工與驗收清單 | 擴充 |
| G02／G03／G09 | 能力覆蓋、調用、准入驗收 | 擴充 |
| CR07 | 分解外部工具資格缺口 | 細化 |
| Change Plan | 個別 Provider 施工義務 | 細化 |
| AES 協作架構 | 保持現有權責 | 保留 |
| 八個核心 Skills | 保持現有架構 | 保留 |
| DOGFOOD 架構 | 保持現有架構 | 保留 |
| Observatory／Oracle | 保持現有架構 | 保留 |

建議修訂名稱：

**CNPGP v0.1.0-RC2 - External Capability &amp; Provider Integration Closure**

這是候選版本名稱，並非本次已修改或發布的新版本。

---

# 九、客觀鑑定與最終裁決

| 鑑定項目 | 最終裁決 |
|--------|--------|
| 前述主要工具是否已收錄？ | 是 |
| 是否已納入 Stack 選型？ | 是 |
| 是否已有 Provider 整合架構？ | 是 |
| 是否已有通用 Adapter 接口？ | 是，候選設計 |
| 是否已有工具生命週期？ | 是 |
| 是否已有工具版本及授權治理？ | 是，規劃層 |
| 是否已有 DOGFOOD 工具演進機制？ | 是，規劃層 |
| 是否所有歷史工具均已收錄？ | 否 |
| 是否已有逐工具完整施工規格？ | 否 |
| 是否已有完整 Skill→Provider 映射？ | 否 |
| 是否已有完整 Reuse／Adapt／Build 裁決？ | 否 |
| 是否已有正式工具鎖定版本？ | 缺乏完成證據 |
| 是否已有實際安裝及自主調用？ | NOT\_RUN |
| 是否已有完整遊戲生產驗收？ | MISSING |
| 是否需要重新設計 CNPGP？ | 否 |
| 是否需要補強現有藍圖？ | 是 |
| 是否需要再造 GPCR 或第二工具治理平台？ | 否 |

---

# 十、本次 CKRS 研究狀態及限制

本次已實際載入 CKRS Research 與 Technical Investigation Skills，直接核對《CNPGP\_藍圖.md》原始內容，並交叉檢查《口牙爭霸\_AI遊戲製作\_藍圖.md》及前述歷史研究規劃。

研究狀態仍為 `LIMITED`，原因如下：

- 本地可檢查範圍內未找到 CKRS CLI，未執行正式 DAG、Evidence Verify、Report Audit 及 Manifest Verify。
- 本次針對工具整合相關章節進行核對，未完成全部七份附件的逐行語義稽核。
- 本次沒有重新查證所有外部工具的最新版本、授權及實際功能。
- 沒有安裝外部工具、執行遊戲生產或修改原始文件。
- 本次已糾正上一回合將 bitECS 誤認為藍圖既有工具的錯誤。
- RC2、個別 Provider 規格、能力映射及補強方案均屬本次提出的候選設計，尚未經主人批准。

這些限制不影響本次對「工具是否已經被寫入藍圖」的直接文件鑑定，但不允許將文件鑑定升格為正式工程資格認證。

---

# 十一、最終建議

主人現在不需要再從頭研究 CNPGP 如何整合外界工具，也不需要再設計新的外部工具管理架構。

現有《CNPGP\_藍圖.md》已經具有相應的架構基礎。

真正缺少的是將：

**外部工具候選清單 → 個別能力契約 → Skill 自動調用映射 → Provider Adapter 施工規格 → 版本鎖定 → 生產驗收**

完整閉合。

[補完 CNPGP 藍圖 RC2 工具整合規格]

**一句話總結：現有 CNPGP 藍圖已經設計好如何容納這些外部輪子，也已經收錄大部分輪子；但尚未逐一設計好如何讓 Agent 實際、自主、可靠地使用這些輪子完成遊戲製作。這才是目前真正需要補完的工程缺口。**

## Prompt:
2026/12/21 上午9:09:32

你必須掛載使用「[$ckrs](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式+對應工具鏈，再執行以下研究任務。\
\
任務目標：\
你必須整合前回合的「 鑑定、分析、評估、規劃 」，再對 [https://github.com/shw097-team/CNPGP](https://github.com/shw097-team/CNPGP) 進行以下項目的「研究分析 + 交叉比對 + 鑑定評估」：\
"\
目前的以REPO提供的CNPGP實作內容和相關證據來看，藍圖的規劃和前輪的想官工具導入，是否已經有做到?
"\
\
任務要求：\
\
你必須針對以上項目，進行網路搜索"2026年11月1日"以後相關主題的最新資料，並對「搜索資料」進行「研究分析+交叉比對」。\
\
你必須針對任務目標，對全部相關資料進行「研究分析+交叉比對」，再進行客觀公正、不帶預設立場的鑑定、評估、高信心度裁決，不可用"如果、可能、須測試"的角度回答，最後以文字提出完整報告。

## Response:
2026/12/21 上午9:09:36 · gpt-6-thinking

我會以 GitHub 儲存庫的實際檔案、提交紀錄與 CI 證據為準，逐項對照《CNPGP\_藍圖》的工程義務及前幾回合的外部工具清單，區分「已寫成規格」、「已有可執行程式」與「已通過實跑驗收」，並明確列出未閉合項目。

已確認 Repo 的核心 CLI、八項 Skills、兩款參考遊戲與本地 E2E 證據確實存在；而且 `v0.1.0` 已發布。不過，直接讀取 `stack/toolchain.lock.json` 後發現，鎖檔目前只列出 CNPGP 自身與本地 Edge/CDP，沒有前幾回合推薦的 Three.js、GeoMeshy、GameFactory-3A 等生產 Provider。這是「藍圖有規劃、實作未導入」的直接證據。我正在進一步檢查驗收矩陣及 DOGFOOD 原始紀錄，避免低估已完成的核心工程。

> **正在評估 CNPGP 儲存庫資訊**
>
> 
>
> **列出 CNPGP 儲存庫內容**
>
> 
>
> **檢視 CNPGP 儲存庫內容、文件、提交與 Actions 狀態**
>
> 
>
> **已搜尋 ⁨github.com⁩**
>
> 
>
> **整理 CNPGP Stack 目錄內容**
>
> 
>
> **檢視 CNPGP 生成器原始碼**
>
> 
>
> **檢視 CNPGP 儲存庫檔案結構**
>
> 
>
> **擷取 CNPGP 原始碼目錄內容**
>
> 
>
> **取得 CNPGP v0.1.0 發行資訊**
>
> 
>
> **瀏覽 CNPGP 技能目錄內容**
>
> 
>
> **整理 CNPGP 遊戲內容**
>
> 
>
> **整理 CNPGP 證據目錄內容**
>
> 
>
> **檢視工具鏈鎖定設定**
>
> 
>
> **擷取協作合約設定檔內容**
>
> 
>
> **檢視巢狀演化合約設定**
>
> 
>
> **檢視預檢查模組程式碼**
>
> 
>
> **檢視 CNPGP 資產程式碼**
>
> 
>
> **讀取 CNPGP 技能文件內容**
>
> 
>
> **檢視 CNPGP 程序資產技能文件**
>
> 
>
> **檢視 CNPGP 遊戲執行環境技能文件**
>
> 
>
> **檢視一般性驗證文件內容**
>
> 
>
> **評估專案品質驗證流程**
>
> 
>
> **檢視 DOGFOOD-ITER04 驗證文件**
>
> 
>
> **整理 AES-SEAM 尋找流程**
>
> 
>
> **檢視瀏覽器報告內容**
>
> 
>
> **檢視專案依賴套件**
>
> 
>
> **檢視專案設定檔案內容**
>
> 
>
> **檢視專案目標文件內容**
>
> 
>
> **檢視 CNPGP 專案結構、程式碼、文件與驗證流程**
>
> 
>
> **擷取驗收文件內容**
>
> 
>
> **檢視 CNPGP 泛化性驗證文件**
>
> 
>
> **檢視專案品質驗證文件**
>
> 
>
> **檢視專案交接文件內容**
>
> 
>
> **檢視 CNPGP v0.1.0 發布內容**
>
> 
>
> **分析瀏覽器報告證據**
>
> 
>
> **檢查 CNPGP 端對端稽核報告**
>
> 
>
> **檢視 CNPGP 端到端查詢摘要**
>
> 
>
> **擷取 CNPGP 交付清單檔案內容**
>
> 
>
> **正在擷取 AMBP 套件設定檔**
>
> 
>
> **讀取生產環境設定檔**
>
> 
>
> **檢視 Neon Tactics 專案套件設定**
>
> 
>
> **檢視 Spectrum Harbor 專案設定**
>
> 
>
> **搜尋 CNPGP 儲存庫中的 Three.js 程式碼**
>
> 
>
> **搜尋 GeoMeshy 相關程式碼**
>
> 
>
> **搜尋 CNPGP 專案中的 GameFactory**
>
> 
>
> **搜尋 CNPGP 專案中的 Playwright 程式碼**
>
> 
>
> **搜尋 CNPGP 專案中的 Rapier 相關程式碼**
>
> 
>
> **搜尋 GitHub 中的 Recast 相關程式碼**
>
> 
>
> **搜尋 CNPGP 專案中的 Yuka 相關內容**
>
> 
>
> **搜尋 CNPGP 儲存庫中的流形相關程式碼**
>
> 
>
> **⁨已使用⁩ ⁨GitHub⁩**
>
> 
>
> **已執行工作**
>
> 
>
> **複製並驗證 GitHub 專案倉庫**
>
> 
>
> **複製並驗證 GitHub 專案倉庫**
>
>
> **已執行工作**
>
> 
>
> **確認關鍵風險與未完成項目**
>
> 
>
> **擷取迭代摘要並確認風險**
>
> 
>
> **確認 AES-Dogfood 測試狀態**
>
> 
>
> **確認金鑰風險與工具日誌**
>
> 
>
> **擷取架構文件並確認風險**
>
> 
>
> **確認測試日誌與風險缺口**
>
> 
>
> **確認檔案內容與風險摘要**
>
> 
>
> **確認架構、測試日誌與金鑰風險及未完成項目**
>
> 
>
> **已搜尋 ⁨github.com⁩**
>
> 
>
> 處理時間為 1m 24s

## 一、已確認：GitHub 上的 CNPGP 不再只是藍圖

截至 2026 年 12 月 21 日，本次已直接讀取 [github.com](https://github.com/shw097-team/CNPGP?utm_source=chatgpt.com) 的 `main` 分支、README 與提交紀錄。

**第一項重要發現：前回合對「尚未實作」的判斷，已不能直接套用到目前的 Repo。**

目前儲存庫已有 Python 引擎原始碼、八項 CNPGP Skills、契約、Game Profiles、程序化資產生成器、兩款原創參考遊戲、驗證文件、證據資料及發行包。最新取得的 `main` 提交為：

`6b82f2c0a42a95af2a143a286971e9954dca887c`

提交時間為 **2026 年 12 月 21 日 01:07 UTC**。

原始證據：[最新提交](https://github.com/shw097-team/CNPGP/commit/6b82f2c0a42a95af2a143a286971e9954dca887c?utm_source=chatgpt.com)、[README](https://github.com/shw097-team/CNPGP/blob/main/README.md?utm_source=chatgpt.com)。

但 README 同時明確揭露：目前技術驗證仍屬 `TEST_ENV_ONLY_LOCAL_STRUCTURAL`，沒有正式 Host Attestation、PA-ASES J5 資格，也沒有第三方遊戲製作 Provider 的正式准入證據。

因此需要分開裁決：

- **CNPGP 核心引擎是否已有可執行實作？有。**
- **是否已有兩款參考遊戲及本地測試紀錄？有。**
- **是否已完成前輪推薦的外部遊戲製作工具導入？目前 README 明確說明尚未安裝、准入。**
- **是否已取得全域正式工程資格？沒有。**

這是「核心工程已開始落地、外部工具生產生態尚未閉合」的狀態，不是純文件計畫，也不是已完成的正式通用遊戲製作平台。

## 二、藍圖與 Repo 實作：逐項對照

最重要的是 Repo 已將原先的候選設計推進到具體工程產物，但實作範圍經過明顯收斂。

| 藍圖義務 | Repo 現況 | 裁決 |
|--------|--------|--------|
| 通用、非遊戲專屬核心 | `src/cnpgp/` 已有 Python 模組 | 已實作核心候選 |
| 八個 CNPGP Skills | `skills/` 八個對應目錄與 `SKILL.md` | 已落地 |
| Plugin 封裝 | Plugin manifest、ZIP、Wheel | 已發布 |
| AES 協作 CAC | `contracts/cac/`、`preflight.py`、AES 收據 | 本地部分實作 |
| CNPGP-AMBP | 四個 PACK、DAG、bundle digest | 已有真編譯產物 |
| AAF-CN | `assets.py`、SVG 生成配方、快取驗證 | 2D 資產局部完成 |
| 多種遊戲 Runtime | Canvas／DOM 兩個參考遊戲 | 已展示有限類型 |
| 遊戲真實試玩 | Edge CDP 自動操作、15 張截圖 | 有本地實跑紀錄 |
| 證據與驗收 | exact-set、manifest、驗證矩陣 | 本地結構實作 |
| 雙 LOOP、DOGFOOD | B3 RCA、候選修補、回滾、恢復 | 本地實作並保存紀錄 |
| 外部工具 Provider Registry | `stack/toolchain.lock.json` | 僅本地能力 |
| 前輪推薦的專業遊戲工具 | 沒有正式鎖定或准入紀錄 | 尚未完成 |
| 完整高品質遊戲生產 | 兩款有限規模參考遊戲，無獨立人評 | 尚未證明 |
| 正式工程資格 | Host、J5、Provider 准入未閉合 | BLOCKED |

上述 Repo 內容可以直接從 [github.com](https://github.com/shw097-team/CNPGP/tree/main/src/cnpgp?utm_source=chatgpt.com)、[github.com](https://github.com/shw097-team/CNPGP/tree/main/AMBP?utm_source=chatgpt.com)、[github.com](https://github.com/shw097-team/CNPGP/blob/main/verification/ACCEPTANCE.md?utm_source=chatgpt.com) 與 [github.com](https://github.com/shw097-team/CNPGP/tree/main/games?utm_source=chatgpt.com) 核對。

### 兩款參考遊戲的實際驗證範圍

**光譜港（Spectrum Harbor）**

[![画像ギャラリー | PC版 謎解きの達人：光と影](https://images.openai.com/static-rsc-4/8hcBtmjnxHuAVgU8E7qYMJAPO9OQ62h1WrAacai7nJLp_SGti2qg9ox9R-fwrO47kDQJY_2aV0CHBpAJnChR7priEY3BqbgTH_nZa1Zu2JDugSoM3WavM-GS6fLsbWIaKueTKx7iSf3iFLiSyYxH8WJaJN3IE9O3U3xZTJ_gf9FB1TuQOFCt_fuW7mk3462m?purpose=fullsize)](https://www.4gamer.net/games/861/G086168/screenshot.html)

2D 燈謎；包含五關、Undo、重試、勝敗、進度保存、設定及程序化 SVG／Web Audio。

Repo 證據：7 張 Edge CDP 截圖；5 項 Node 測試通過的作者紀錄。

[查看遊戲原始碼](https://github.com/shw097-team/CNPGP/tree/main/games/spectrum-harbor?utm_source=chatgpt.com)

**霓虹戰術（Neon Tactics）**

[![IndieGameLover | #PitchYaGame June 5 #TeaseYaGame (@IndieGameLover) on X](https://images.openai.com/static-rsc-4/i-uTt6gb8zh2tMsSS8p-KUS29B3ZpUQNZWBHX80-9ZvODwwH3WVKQqF6cCgK3JWQ_vPVj4B12eorUSNu6fQF_STNRaYRkKjZpl0ANyS0GtL0tHTunVA9qdpF6fU4p8sIdvjdtwYpitgUDJwye__2BUwJpE8Li8-Oz_k8BvRV5Ib02FdapKvCzyvmA1MIcUSr?purpose=fullsize)](https://x.com/IndieGameLover)

2.5D 風格戰術自動戰鬥；包含三個戰役區段、小隊決策、戰鬥回放、升級及存檔。

Repo 證據：8 張 Edge CDP 截圖；7 項 Node 測試通過的作者紀錄。

[查看遊戲原始碼](https://github.com/shw097-team/CNPGP/tree/main/games/neon-tactics?utm_source=chatgpt.com)

這兩款作品是真實具有原始碼、玩家互動流程及測試跡證的遊戲候選，不是純文字模擬。但這些資料只能支持其既有功能與本地測試範圍，不能推論 CNPGP 已具備完整 3D、跨引擎或發布級美術生產能力。

## 三、前輪推薦的外部工具：實際導入鑑定

我直接讀取了 Repo 的 [github.com](https://github.com/shw097-team/CNPGP/blob/main/stack/toolchain.lock.json?utm_source=chatgpt.com)。

這是本次裁決的關鍵證據。

目前鎖檔只有兩個 Provider：

| 已登錄 Provider | 能力 | 狀態 |
|--------|--------|--------|
| `cnpgp-local-engine` | 資產生成、檢查、RCA、Checkpoint、Evolution、Evidence | `LOCAL_TESTED_CANDIDATE` |
| `edge-cdp-local` | 遊戲啟動、瀏覽器試玩、畫面擷取 | `LOCAL_TESTED_CANDIDATE` |

第二項使用本地 Microsoft Edge，不是 Playwright。

其中 Edge 的版本欄位是 `installed-local-edheadless`，Digest 為 64 個零，並非真正固定的瀏覽器執行檔雜湊。因此，**即使本地瀏覽器測試有紀錄，仍未達成藍圖要求的完整版本與來源鎖定。**

### 3.1 外部遊戲製作工具導入矩陣

| 工具／技術 | 藍圖已選型 | Repo 實際使用 | 本次裁決 |
|--------|--------|--------|--------|
| AES v0.5.0 | ✓ | 有 M1 CLI 收據 | 部分完成 |
| CKRS | ✓ | 有研究執行 Ledger | 本地完成，正式資格未證 |
| PA-ASES Compiler | ✓ | 有四 PACK 編譯產物 | 本地完成 |
| Python 標準函式庫 | ✓ | 實際用於 CNPGP Core | 已實作 |
| 原生 JavaScript／Canvas | ✓ | 實際用於參考遊戲 | 已實作 |
| Web Audio | ✓ | 遊戲程式碼使用 | 已實作 |
| Microsoft Edge／CDP | QA 候選 | 有腳本與實跑紀錄 | 本地完成 |
| Three.js | ✓ | 未見實際依賴 | 未導入 |
| Three.js Game Skills | ✓ | 未見正式技能接合 | 未導入 |
| GameFactory-3A | ✓ | 未見生產 Pipeline 接合 | 未導入 |
| GeoMeshy | ✓ | 未見 CLI／Adapter | 未導入 |
| Mirage Engine | ✓ | 未見場景生成接合 | 未導入 |
| Blender Python | ✓ | 未見資產建置 Pipeline | 未導入 |
| Manifold／CSG／FastNoiseLite | ✓ | 未見實作依賴 | 未導入 |
| Rapier／Recast／Yuka | ✓ | 未見實作依賴 | 未導入 |
| glTF Transform／meshoptimizer | ✓ | 未見 3D 資產 Pipeline | 未導入 |
| ZzFX／Tone.js／three.quarks | ✓ | 未見套件接合 | 未導入 |
| Playwright／Vitest／fast-check | ✓ | 未見套件接合 | 未導入 |
| Spector.js／FFmpeg | ✓ | 未見正式觀測接合 | 未導入 |
| Renovate／OSV／GEPA | ✓ | 未見正式工具流程 | 未導入 |

**這是高信心度的 Repo 範圍裁決。** 除了鎖檔，兩款遊戲的 `package.json` 也只有 Node 原生測試腳本，未宣告 Three.js、Rapier、Playwright 等套件；Python `pyproject.toml` 的執行期 `dependencies` 亦為空陣列。

不能因此宣稱任何開發者電腦上都沒有安裝這些工具，但可以明確裁決：**目前版本沒有將它們納入可追溯、可重現、經正式准入的 CNPGP 生產工具鏈。**

---

## 四、2026 年 11 月以後外部技術交叉比對

本次也重新檢索了前輪最重要的外部工具官方資料，避免因為 Repo 沒採用就錯誤判定其沒有價值。

| 工具 | 公開提供的現成能力 | CNPGP v0.1.0 缺少的對應接合 |
|--------|--------|--------|
| [Three.js Game Skills](https://github.com/majidmanzarpour/threejs-game-skills?utm_source=chatgpt.com) | Codex 遊戲製作 Skills、Vite／Three.js Scaffold、遊戲 QA 模板 | 專業 Game Skills 接入與 WebGL3D 生產流程 |
| [GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A?utm_source=chatgpt.com) | 資產、Gameplay、UI、跨引擎生產 | 外部 Pipeline／能力 Adapter |
| [GeoMeshy](https://github.com/LucasLuchetta/GeoMeshy?utm_source=chatgpt.com) | Rust 程序化模型、CPU 預覽、GLB 匯出 | 3D Geometry Provider |
| [Mirage Engine](https://github.com/paraldaMeta/mirage-engine?utm_source=chatgpt.com) | Code-Only Three.js 世界生成 | 程序化 World Provider |
| [Rapier](https://github.com/dimforge/rapier?utm_source=chatgpt.com) | 2D／3D 物理及 JS／TS 接口 | Physics Provider |

Three.js Game Skills 的官方文件明確提供十個遊戲製作技能、可重現測試設計與 Playwright 模板；GeoMeshy 提供可編輯的模型程式、幾何驗證及資產匯出；GameFactory-3A 則包含跨遊戲引擎的生成工作流。這些都是 CNPGP 目前尚未充分吸收的現成能力。\[[GitHub - majidmanzarpour/threejs-game-skills: Agent skills for building playable, polished Three.js browser games with gameplay, AAA-style graphics, UI, QA, and optional AI-generated 3D, image, and audio assets.](https://github.com/majidmanzarpour/threejs-game-skills?utm_source=chatgpt.com); [GitHub - LucasLuchetta/GeoMeshy: Game-ready 3D models written as code by AI agents. No image or 3D generators, no Blender, no GPU.](https://github.com/LucasLuchetta/GeoMeshy?utm_source=chatgpt.com); [GitHub - OpenDCAI/GameFactory-3A: A comprehensive open-source 3A game-generation skill and asset framework.](https://github.com/OpenDCAI/GameFactory-3A?utm_source=chatgpt.com); [GameFactory-3A/pipeline/README.md at main · OpenDCAI/GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A/blob/main/pipeline/README.md?utm_source=chatgpt.com)\]

近期的 GameFactory-3A VFX 與 GameBench 資料還分別展示了特效生成契約及遊戲開發驗證方法，但它們本身不構成 CNPGP 已完成導入的證據。\[[GameFactory-3A/docs/papers/GameFactory3A-GameBench.md at main · OpenDCAI/GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A/blob/main/docs/papers/GameFactory3A-GameBench.md?utm_source=chatgpt.com); [GameFactory-3A/docs/papers/GameFactory3A-VFX.md at main · OpenDCAI/GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A/blob/main/docs/papers/GameFactory3A-VFX.md?utm_source=chatgpt.com)\]

另有一個維護細節：Rapier 官方目前將 JavaScript／TypeScript 實作維護於主儲存庫的 `typescript` 目錄，原 `rapier.js` 儲存庫已標示遷移。這類來源變更正是工具資格管理應處理的事情。\[[GitHub - dimforge/rapier.js: Official JavaScript bindings for the Rapier physics engine ⚠️ MIGRATED TO https://github.com/dimforge/rapier/tree/master/typescript ⚠️](https://github.com/dimforge/rapier.js/?utm_source=chatgpt.com); [rapier/website/docs/about\_rapier.mdx at master · dimforge/rapier](https://github.com/dimforge/rapier/blob/master/website/docs/about_rapier.mdx?utm_source=chatgpt.com)\]

---

## 五、Repo 中真正有價值的實作

不能因為第三方工具尚未導入，就否定目前 CNPGP 已完成的核心工程。

### 5.1 八個 Skills 已有實體文件

Repo 實際具備八份獨立 `SKILL.md`，包含觸發條件、權限、輸入輸出、禁止事項及驗收引用，與藍圖規劃一致。

不過，這些主要是 CNPGP 自身的領域 Skills，尚未展現完整的「外部專業 Skill → CNPGP Capability → Provider 執行」接合鏈。

### 5.2 AAF-CN 已有可執行生成器

`src/cnpgp/assets.py` 實際實作了 `cnpgp.svg-glyph.v1`，具備 Seed、參數檢查、資產來源、Cache、Hash 驗證與原子重建邏輯。

目前可驗證的生產範圍是 **2D SVG Glyph**，共兩份 Recipe、11 個生成資產。

這是有效的 Code-Native 最小實作，但與藍圖的八類資產工廠仍有顯著差距，尤其尚無 3D Geometry、Rigging、Animation、World Generator 及 VFX 工廠的完整接合。

### 5.3 Native E2E 已有本地執行證據

[github.com](https://github.com/shw097-team/CNPGP/blob/main/verification/ACCEPTANCE.md?utm_source=chatgpt.com) 記錄：

# 54

Python 測試

# 12

兩款遊戲 Node 測試

# 15

Edge CDP 截圖

這些數字有 Repo 原始測試紀錄支持，但本次並未在獨立環境重新執行。兩款遊戲完整旅程、真實 Pointer 輸入、存檔破損恢復及畫面擷取，也都有相應腳本與證據檔。

### 5.4 雙 LOOP／DOGFOOD 並非只有文件

本次查閱 [github.com](https://github.com/shw097-team/CNPGP/blob/main/verification/DOGFOOD-ITER04.md?utm_source=chatgpt.com) 與 `evidence/dogfood/iter04/summary.json`，確認 Repo 保存了一次實際引擎強化任務中的 B3 缺陷處理紀錄：

- Resume 使用的 Checkpoint 與 Switch Journal 綁定不完整。
- 原始驗證案例失敗。
- 兩個過早修補被審查拒絕並回滾。
- 最終修補加入完整 Digest、Checkpoint 身分及回滾前驗證。
- 保存同一 Goal 的恢復紀錄及回歸結果。

這已經超越純粹的 LOOP 流程圖，屬於有原始碼、失敗反例、修補差異及收據的本地 DOGFOOD 實例。

但它修補的是 **CNPGP 自身的 Checkpoint／Resume 工程缺陷**，不是程序化 3D 遊戲生產失敗後，經 AES 自動修補 GeoMeshy、Three.js 或其他 Provider 的完整案例。

這個差別對本次評估非常重要。

---

## 六、發現的主要規格與實作差異

### 差異 A：藍圖的 13 道 Gate，Repo 變成 10 道 Gate

《CNPGP\_藍圖.md》定義 G00-G12，Repo 驗收矩陣則採 G00-G09。

兩者的編號不只是數量不同，**相同 Gate ID 的意義也不完全相同**。

例如：

| Gate ID | 原藍圖 | Repo |
|--------|--------|--------|
| G02 | Design | AAF |
| G03 | Execution | Observation |
| G04 | Assets | Gameplay／Runtime |
| G08 | Experience | Evolution |
| G09 | Supply Chain | Supply／Release |

因此，不能把 Repo 的 `G08 PARTIAL_LOCAL_STRONG` 直接理解成藍圖的體驗品質門禁已完成。

必須補上版本化 Gate Crosswalk，以 Requirement ID 與驗收義務對照，不可用相同編號自動視為通過。

### 差異 B：Repo 已發布，但 CAC 候選契約仍記載禁止公開發布

直接讀取 `contracts/cac/collaboration.json`，可以看到 `publicReleaseAuthorized: false`；Production Profile 亦記載 `publicRelease: false`。

但 GitHub Release 已存在，且 Release Note 與 Owner 授權文件記載了 2026 年 12 月 21 日的發布批准。

這不代表 Repo 一定違反授權。從來源可以區分：

- 候選施工 Profile 預設禁止公開發布。
- Owner 後續另行授權 GitHub Release。

**問題是，Repo 缺少更直接的權威映射，讓機器與審查者可以清楚識別「候選執行禁令」與「特定發布授權」之間的關係。** 建議以 Release Authorization Receipt 明確關聯兩者，而非直接將所有 Profile 的 `publicRelease` 改為 `true`。

### 差異 C：AES 整合存在已重現阻斷

[github.com](https://github.com/shw097-team/CNPGP/blob/main/aes-dogfood/AES-SEAM-FINDING.md?utm_source=chatgpt.com) 明確記載：

`GOAL_KEY_CONFLICT`

發生於同一 State DB 先執行 `plan import-native`，再進行 `RoundGuard.init` 的接合流程。

Repo 目前使用分離 State DB 的 Workaround，並將正式單一 DB 接合保留為 HOLD。

這是一個具體的跨系統工程缺陷紀錄，不應被「AES 已整合」的簡化表述掩蓋。

### 差異 D：外部工具准入尚未進入正式施工閉環

前輪藍圖要求的 Provider 生命週期為：

`Discover → Qualify → Adapt → Compare → Verify → Promote → Monitor/Rollback`

目前 Repo 具備部分通用准入檢查與回滾基礎，但尚無 GeoMeshy、Three.js Game Skills、GameFactory-3A 等工具完成此生命週期的實際收據。

這是本次最直接的未完成義務。

---

## 七、最小差異工程修補規劃

不建議重寫 CNPGP Core、八個 Skills、AES 控制面或現有兩款參考遊戲。下一階段應補足現成工具的真正執行接合。

| 優先序 | 施工項目 | 明確退出條件 |
|--------|--------|--------|
| P0 | 建立藍圖 G00-G12 ↔ Repo G00-G09 Crosswalk | 所有有效 Requirement 及驗收義務有明確歸屬 |
| P0 | 修正 Release Authorization 權威映射 | 預設禁令與已授權 Release 可被機器區分 |
| P0 | 補完 Provider Registry 與可追溯 Lock | 版本、Hash、License、Schema、Smoke、Rollback 均可驗證 |
| P1 | 導入 Three.js Game Skills 的選定能力 | Agent 實際使用技能完成一段可玩 Three.js 場景並保留調用證據 |
| P1 | 導入 Three.js／程序化 3D 幾何工具 | 有 3D 資產、場景及真實 WebGL 畫面 |
| P1 | 接合 GeoMeshy 或 Blender Python | 原始生成配方、模型匯出、預覽及幾何驗收形成完整 Pipeline |
| P1 | 導入正式遊戲 QA Provider | 真實瀏覽器操作、遊戲狀態、圖像與回歸證據綁定同一 Build |
| P2 | GameFactory-3A 選定 Asset／Animation／VFX 能力 | 具體生產能力與 CNPGP 契約接合，不導入第二 Director |
| P2 | 物理、尋路、AI Provider | 至少一款適用遊戲完成實際功能及回歸 |
| P2 | 以第三款異質遊戲驗證外部工具鏈 | 在未更改遊戲中立核心規則的情況下完成新遊戲 |
| P3 | 完成 AES B5、Host、J5 與正式資格缺口 | 各自取得權威驗收，不以本地收據冒充正式批准 |

最有價值的下一個驗收任務不是再做一款純 Canvas 小遊戲，而是完成一段 **高質感原創 3D／2.5D 可玩場景**，實際使用選定的外部 Game Skills、Geometry Provider、Runtime 與 QA Provider。

這將直接驗證 CNPGP 的核心主張：不重造現有輪子，並能由 Agent 自主接合它們來製作遊戲。

---

## 八、最終高信心度裁決

| 評估問題 | 最終結果 |
|--------|--------|
| CNPGP 是否已從文件進入可執行工程？ | **是** |
| 是否已有可用 CLI、Skills、遊戲與發布包？ | **是** |
| 是否已有實際本地 E2E 與 DOGFOOD 紀錄？ | **是** |
| 是否已證明基本遊戲中立核心可服務兩種遊戲？ | **本地有限範圍成立** |
| 是否已實際導入前輪主要外部遊戲製作 Skills？ | **否，Repo 未提供相應實作或准入證據** |
| 是否已建立完整 3D／跨引擎生產 Pipeline？ | **否** |
| 是否已完成外部 Provider 資格與替換驗收？ | **否** |
| 是否已證明高品質可發布級遊戲製作能力？ | **否，缺獨立體驗與目標硬體證據** |
| `v0.1.0` 是否已由 Owner 發布？ | **是** |
| 是否已完成正式工程資格認證？ | **否** |

**總體狀態：`IMPLEMENTED_LOCAL_CORE / EXTERNAL_GAME_PROVIDERS_NOT_ADMITTED / FORMAL_QUALIFICATION_HOLD`。**

### 證據信心與限制

本次實際讀取了 GitHub Repo 的最新提交、完整目錄樹、核心實作、Skills、鎖檔、AMBP、驗收矩陣、Browser E2E 報告、DOGFOOD 及 AES 原始收據副本；也已讀取 CKRS Research 與 Technical Investigation Skill，並重新搜尋外部官方工具資料。

Repo 中存在一套已完成的 CKRS JIT、Report Audit 與 Delivery Manifest 紀錄；但本次沒有獨立重跑 CKRS CLI。GitHub Actions API 在本次查詢時顯示 `total_count: 0`，並沒有可用的雲端 CI 執行紀錄。

我也嘗試取得完整 Repo 進行獨立測試，但此執行環境無法連線 GitHub 進行 Git Clone。因此，**54 項 Python 測試、12 項 Node 測試及 Edge E2E 的 PASS 屬於可核對的 Repo 作者保存紀錄，不是本次獨立重新執行的結果。**

另外，前面顯示的遊戲示意圖片不應作為 Repo 的視覺品質證據；有效的畫面來源應以 [github.com](https://github.com/shw097-team/CNPGP/tree/main/evidence/browser/screenshots?utm_source=chatgpt.com) 的實際截圖為準。

---

## 九、最後結論

目前的 CNPGP 不是空殼，也不是只有提示詞與架構圖。它已經交付了**一套可以執行、可以保存證據、可以在本地進行缺陷修補與恢復的通用遊戲生產工程核心**。

但是，它現在真正能做的遊戲生產工作，主要仍靠自身的 Python SVG 生成器、原生 JavaScript、Canvas／DOM 與 Web Audio。

**前幾回合提出的外部專業遊戲製作工具，仍然主要停留在藍圖選型，尚未變成 CNPGP 真正可用的生產能力。**

所以本次裁決不是「全部沒做到」，而是：

**工程控制、基礎程序化生產、兩款參考遊戲與 DOGFOOD 已有實質成果；外部專業工具導入、高品質 3D／跨引擎生產能力及正式驗收仍是下一階段的主要工程缺口。**

這也是現階段最值得優先投入的方向：**保留已完成的 CNPGP Core，把前輪研究的成熟外部輪子真正接上去，讓遊戲生產能力，而不只是工程治理能力，開始顯著提升。**



---
Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)