# CNPGP 藍圖｜通用 AI-Native 遊戲生產引擎

## 1. 封面卡（Title & Cover Card）

| 欄位 | 裁決 |
|---|---|
| 日期 | 2026-12-20（UTC+8） |
| 版本 | v0.1.0-blueprint-candidate |
| 最終狀態 | **FAIL-CLOSED**（准許設計候選及隔離施工準備；正式宿主接合、產品驗收與發布 BLOCKED） |
| 研究狀態 | LIMITED；原始討論已找到，AES 原碼、授權、宿主證據及外部雙獨立實測尚不足 |
| 核心結論 | 以 AES 為唯一工程控制層，CNPGP 為獨立通用遊戲領域生產引擎，以 Code-Native 程序化生成為首選、可視化真實觀測與多重 Oracle 為驗收基礎，以證據驅動 DOGFOOD 演進；不另造通用控制器，不綁死任何遊戲或渲染器。 |
| 定位 | Code-Native Procedural Game Production（CNPGP）；Evidence-Driven Self-Evolving Contract-Integrated Agentic Game Production Engine |
| 非目標 | 非新的通用渲染器、物理引擎、LLM 平台、工作流排程器、第二個 AMBP Compiler；不是保證一次生成 AAA；不是既有遊戲複製。 |

**讀法／證據契約。** N = 本輪明示用戶命令； C1–C6 = 附件六輪 Prompt（NORMATIVE 意圖）；D = 該附件各 Response（DERIVED/HIST 候選，非已核准實作）；P1–P5 = 專案文件（遊戲內現行規範、歷史或候選依文件標記）；W = 2026 本輪 Web SUPPORT。以下工程措辭 MUST/MUST NOT 是**本藍圖待採納的實施契約**，來源為 N、C、P、W 的對應推導，不是聲稱 AES 已實作的接口。任何缺乏來源、原始碼、獨立重現或資格的主張一律 UNVERIFIED；產品門禁不得因本文件交付而 PASS。外部頁面以 URL＋章節/日期定位，平台檢索非 CKRS DIRECT_U1_GET，不構成正式 VERIFIED。所有施工模板是候選；除明示本輪執行的文件生成和檢索命令外，測試均 NOT_RUN。

## 2. Inputs Manifest｜清點與定位證明

| ID／來源 | 角色 | 原始定位（實體行號） | 狀態 |
|---|---|---|---|
| N 本輪可見對話 | Normative | 全域角色、泛用架構、8 章輸出、雙源、Fail-Closed、單 MD | Found |
| C《CNPGP_討論.md》 | Prompt Normative / Response Derived・Support leads | L1–7680，六輪 L9–31、855–875、2063–2079、3403–3427、4638–4656、6088–6108 | Found |
| P1《口牙爭霸_GDD.md》（01-_GDD.md） | 專案 Normative / Derived | L1–1900；§3.1 L124–145、§5 L198–末、Gates | Found |
| P2《口牙爭霸_核心玩法規格書.md》（02-_-.md） | 專案 Normative / Derived | L1–1948；§3.1、§5 L198–784、§6.2–6.4 L804–末 | Found |
| P3《口牙爭霸_討論.md》（03-_-.md） | 原始 Prompt Normative / Response HIST | L1–17241；L9–35、778–1715、1716–2839、2840–4084、4085–5141；後續輪次見附錄 | Found |
| P4《口牙爭霸_AI遊戲製作_藍圖.md》（04-_AI-_-.md） | 專案工程 Normative / Derived | L1–2816；L57–96、L125–1182、L1183–1672、L1673–2816 | Found |
| P5《口牙爭霸_GCS討論.md》（05-_GCS-.md） | Prompt Normative / Response HIST | L1–7163；L690–735、L812–840、L4035–4104、L5547–5597、L5964–6496、L6930–7024 | Found |
| A AES repo v0.5.0 README/lock/CLOSEOUT/GOAL/profile/license/contract | 候選依賴規範；歷史轉述不是原件 | C L6183–6254、6450–6599、7610–7634；https://github.com/shw097-team/AES ，本輪 open 不可用 | MISSING 原件；ACCESS_UNAVAILABLE |
| A-HOST AES 實際 host、grant、J5、Owner/license、acceptance logs、SBB/AIKD/OIRP | Normative prerequisite | C L6189–6254、6794–6866、7610–7634 | MISSING |
| W 本輪公開檢索 | Support | §4 各來源網址 | Found（平台提取，非正式雙源資格） |
| 其他對話歷史／未掛載圖片與互動試玩、原始遊戲檔、已部署 repo | Normative/Support 未知 | 本輪沒有其完整可讀原件；P1 D15 | MISSING；不搜尋無授權範圍 |

### 2.1 六輪核心原意→設計義務（雙向）

| 義務 | 用戶原句定位 | 工程出口 / gate |
|---|---|---|
| I01 AES 基底、重用 ≥ 自研、全 AI Skills Plugin Stack Profile | C L9–31：「整合使用外界現有AI遊戲製作工具鏈」 | CAC、capability registry / G00–01 |
| I02 Saltline 全代碼 JIT 優先，命名與工具／趨勢 | C L855–875 | CN-0…5、AAF / G02 |
| I03 混血可視化生成命令、設計者與多模態 Agent 看結果 | C L2063–2079 | Observatory/Oracle / G03、G05 |
| I04 每次留證、AES DOGFOOD 持續升級，不停留薄契約 | C L3403–3427 | Evidence、promotion / G08 |
| I05 100% 承接設計原意、專業補缺、GDD→AMBP、JIT/HARNESS/LOOP/動態 DAG、可發布 DEMO 非低質 | C L4638–4656 | Intent/front-end、四 PACK、回歸／玩家旅程 / G01、04–07 |
| I06 每次 CNPGP 自動使用 AES 全套、外界工具接合 | C L6088–6108 | activation/dependency/grant 三層；optional capability / G00 |
| I07 通用、不綁遊戲；完整覆蓋、雙來源、無腦補、一次交付/單 MD | N 本輪 | Profiles＋雙異質 reference，CR_OPEN / G00、G09 |
| I08 高自動化：固定義務、動態施工，真實運行才算完成 | C L5342–5475、7392–7427；N | AES PlanRevision、Oracle exact-set / G04–07 |
| I09 低門檻高質感、非粗糙驗證體驗，保留玩家決策 | P1 L124–167、488–511；P5 L690–735 | per-game experience contract，非通用玩法硬編碼 / G05–06 |

## 3. Authority Stack & RCA（權威堆疊、現況診斷）

優先序：平台真實授權及安全 > 本輪 N > 較新明確用戶原意 C > 各 game profile 的有效 canonical GDD / 明確批准 ADR > AES 正式版本規約（控制層；不凌駕產品需求，衝突阻斷）> PA-ASES 正式 schema > 遊戲領域候選契約 > 舊 Response/HIST > 外部 W。助手輸出即使寫成「正式」也不自動升格。若不同 domain 互相抵觸，保留雙方證據與 CR，禁止選任一較寬鬆版本。所有數值須有作用域、量測方法與批准 provenance。

### 3.1 RCA 根因樹（系統性分析假說，非重現過的事故）

| 症狀 | 推定根因 → 次因／鑑別實驗 | 來源／處置 |
|---|---|---|
| Agent 施工成功卻沒遊戲 | 只看 build → 沒真實玩家旅程、狀態、感官一致；故意破壞 HUD/任務後測試是否失敗 | C L2141–2329、5342–5570；P4 L78–96 → multi-oracle |
| 設計被遺漏或撤銷功能復活 | 摘要取代原文，不追溯 revision；以已刪功能注入 negative test | C L4897–4933、5072–5341；P1 L124–145 → intent 活性投影 |
| 自造輪子/治理重覆 | 把 CNPGP 當平台總控；同時存在 Plan/Goal/AMBP 執行權威 | C L6433–6446、6553–6601 → 外部 domain consumer |
| 技術鎖死、擴充高成本 | Skills 寫死 Provider 或渲染器；用 2D/3D 異質樣片替換 | C L7167–7212，N → capability port |
| 資產質感低、成本高 | 文字模型無視覺回饋；縮小圖標不可辨、穿模、光影不一致；固定視角、運動與場內距離壓測 | C L2330–2583、1539–1689；P4 L755–760 → AAF＋Observatory |
| 全代碼被誤解 | PNG/GLB 檔案禁令替代來源可重建性；每幀生成高成本；冷/暖載入比較 | C L1659–1689、1832–1858 → CN 等級及快取 |
| 自動修補無終點 | 無 budget/round/strategy、同根因反覆與自寫答案；注入不可修復故障 | C L3074–3093、5451–5475、6234–6254 → bounded loop |
| 自我演進越修越差 | 成功樣本偏差、知識過期、訓練案例當 holdout、放寬 Oracle | C L3606–3652、4335–4376、4467–4480 → 獨立回歸、promotion |
| 假全套 AES | 安裝 ≠ activation ≠ authorized/grant ≠ Host attestation；模擬缺 PA/J5/授權及 SBB | C L6189–6254、6477–6530 → dependency preflight |
| 成功開發卻無法釋出 | release ≠ accept；license、SBOM、SHA、CI status skip 或不可信 producer | C L7610–7634；P1 L124–145、P4 L1371–1425 → separate release |
| 專案既有玩法混亂 | 高 APM、首玩先基地、決策窗口爆炸、假自主演戲、永久損失/刷資源、世界狀態洩漏、品質效能 | P1 L146–167；P2 L114–132；P5 L690–735 → 僅專案 profile 與場景 Oracle；不得上升通用規則 |
| 無法核准「2026 最佳」、「100%」 | 星數/話題非品質、單一上游多鏡像不獨立；缺原始授權/實測 | N；C L5311–5341、7610–7634 → provisional，不承諾無試錯 |

### 3.2 跨輪次取捨裁決（comparison / tradeoffs）

| 方案 | 保留 | 淘汰／代價 |
|---|---|---|
| 一次 Prompt 或純 codegen | 快速、可低成本原型 | 不作正式工程；無可追因原意、驗收及重跑 |
| 通用 engine 重寫 | 不採用 | 渲染、物理、音訊、CI 等重覆；除非獨立 CR 及效能證明 |
| 全套外部多 Agent mega framework | 選擇性吸收 Skills、QA | 不引第二排程器/權威；外部工具可能有遙測/授權風險 |
| 傳統 GUI 人工主導 | GUI 作證據與低成本資產查看 | 編輯器可以存在，不能是不可重建 SSOT；不硬禁 Godot/Unity/Unreal |
| **thin contract→成熟 CNPGP** | 先接 AES、一次完整 loop；有重用證據再編譯成 library/adapter | 高度依賴授權、宿主邊界；加少量契約和測試成本；必要而非充分條件 |
| 嚴格 code-only vs hybrid | 預設 CN-2/3/4/5＋原始生成程式＋可視化 | CN-0/1 必須權利、品質、Owner 批准；不要求每幀全重建 |

## 4. Web Research（2026 Support Evidence）

檢索日期 2026-12-20，特別查 11/1 後案例、現行官方文件與 GitHub 社群。以下為 **比較候選，不等於經 CKRS 雙獨立 DIRECT 驗證**。同作者論文與 repo、新聞引用同一展示、同組織多網頁皆不得當兩獨立實驗。未能取得支援或反證完整正文、版本/SHA/license 或 host smoke 的能力均 UNVERIFIED。截止日期內查到的近期工作不代表全部 2026 共識。

| W | 可查網址／日期・定位 | 交叉比對及適用性 / 限制 |
|---|---|---|
| W01 | [Saltline 索引](https://saltline.games/) 首頁；[TweakTown 2026-11-10](https://www.tweaktown.com/news/114611/saltline-is-a-playable-fps-created-by-anthropics-fable-5-2-in-8-hours/index.html)；[技術拆解](https://huggingface.co/blog/aiddroid/how-saltline-ai-game-was-built-with-claude-fable) | 生成模型、材質、聲音的案例；報導的是相同展示，不能把 1.4MB、8h、成本當普適基準。未下載原始碼/執行。 |
| W02 | [GameDevBench ICML](https://proceedings.mlr.press/v306/chi26a.html) 2026，Abstract；[repo](https://github.com/waynchi/gamedevbench)；[GameEvoBench arXiv](https://arxiv.org/abs/2612.28293) 2026-12-17，Abstract | 前者測多模態任務、正式版 333 tasks（早期 arXiv 132，不能混用）；後者 360 多輪任務，以現行需求驗證新舊功能與撤銷。兩不同團隊支持多模態+active spec 研究方向，非本引擎效能測量。 |
| W03 | [Play2Evolve 摘要索引](https://benchmark-radar.org/records/hugging-face-papers/2611.33457/) 2026-11-24；原文 https://arxiv.org/abs/2611.33457 本輪不可用；W02 | 對「真正遊玩」有提示價值；數字與主文不具正式證據，不作閘值。 |
| W04 | [Three.js InstancedMesh](https://threejs.org/docs/pages/InstancedMesh.html) class；[Godot ArrayMesh](https://docs.godotengine.org/en/stable/classes/class_arraymesh.html)；[Blender 5.1 CLI](https://docs.blender.org/manual/en/5.1/advanced/command_line/arguments.html) | 不同工具均可程式生成/批次建置；大量同材質網格用 instancing，並非 universal GPU 改善保證。 |
| W05 | [Godot CLI](https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html) exporting；[Unity 6000.3 CLI](https://docs.unity.com/en-us/engine/6000.3/manual/unity-editor/command-line-arguments/editor) batch mode | 兩獨立 engine 支持自動化，反駁 Code-Native 只能 Three.js；headless 無畫面不能代替真渲染；Unity 授權與平台額外門禁。 |
| W06 | [Playwright Trace viewer](https://playwright.dev/docs/trace-viewer) actions/screenshots；[playwright-three](https://github.com/TimJentzsch/playwright-three/blob/main/README.md) | 前者操作/DOM/Console/network/trace；後者指出 Canvas 無 DOM 物件語義，需專案狀態或獨立 Oracle。不能把單張 snapshot 等同可玩。 |
| W07 | [GeoMeshy](https://github.com/LucasLuchetta/GeoMeshy) README、MIT 標示；[12/6 作者貼文](https://www.reddit.com/r/coolgithubprojects/comments/1yeo78d/i_wanted_to_create_3d_game_assets_without/)；W04 | 新興 Code-as-geometry 候選，repo 顯示 Rust crates，貼文談 Python，需固定 revision/API；作者同源，獨立品質不足。Blender 作成熟兼容出口。 |
| W08 | [Mirage Engine](https://github.com/paraldaMeta/mirage-engine) README 明列 pre-alpha；[SceNoCo](https://github.com/RomaRogov/scenoco-three) README；W04 | 適合研究 scenes-as-code、live inspection；預先排除 pre-alpha 當必要依賴。兩者不是成熟性獨立評測。 |
| W09 | [Three.js Game Skills](https://github.com/majidmanzarpour/threejs-game-skills) README/AGENTS；[OpenAI game-studio Three WebGL Skill](https://github.com/openai/plugins/blob/main/plugins/game-studio/skills/three-webgl-game/SKILL.md)；[MengTo game-dev skills](https://github.com/MengTo/Skills/blob/main/agent-skills/game-development/README.md) | 多組織存在 code-first game specialist guidance。前者 director 路由可能與 AES 重覆；只吸收專業 Skill，禁其自行規劃與接管授權；雲端生成器另批准。 |
| W10 | [GitHub secure use](https://docs.github.com/en/actions/reference/security/secure-use) least privilege、untrusted checkout、third-party actions；[OpenSSF Scorecard checks](https://github.com/ossf/scorecard/blob/main/docs/checks.md)；[GitHub workflow dependency lockfiles](https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles) | 安全措施交叉：釘 SHA、最小讀權限、阻止不信任 PR 取得 secret、審核依賴；Scorecard 是指標，不是安全證書。lockfile 不涵蓋 reusable workflows、環境或參數。 |
| W11 | [GitHub merge queue](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue) merge_group；[required checks troubleshooting](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks)；W10 OpenSSF | PR 和 merge-group 必須各自報回指定 check；同組織文檔不是雙獨立證據，執行 smoke 之前 UNVERIFIED。禁止 skip/neutral 冒充內容驗收。 |
| W12 | [SLSA 2026-11-02](https://slsa.dev/blog/2026/11/slsa-tooling-next-chapter) 工具轉移；[build provenance](https://github.com/slsa-framework/slsa/blob/main/spec/build-provenance.md)；[GitHub attest-build-provenance](https://github.com/actions/attest-build-provenance) | 來源證明以 artifact digest 綁 build；GitHub 新實作建議 actions/attest（須當地方案支持、版本與 attestation verify）。不把簽名當 gameplay 品質或自稱 SLSA L3。 |
| W13 | [Saltline 獨立社群觀察](https://www.reddit.com/r/bevy/comments/1xtmqrt/i_rebuilt_the_anthropic_showcase_in_bevy/) 11/11；[HackMD 評估](https://hackmd.io/%40kawaiiemoji/HkLiLSX-Ql) | 可用不同 runtime 探索程序化生成；非完整重現驗收，勿複製現有遊戲資產或 level。 |
| W14 | AES [repo](https://github.com/shw097-team/AES) 及 [CLOSEOUT](https://github.com/shw097-team/AES/blob/v0.5.0/CLOSEOUT.md) 不可讀 | C L6189–6254 轉述基線 0.5.0、145 passed/1 skipped、R2-P8 等僅 HIST，正式 current primary MISSING。 |

### 4.1 技術命名與客觀趨勢

PCG（程序化內容生成）、procedural modeling/materials/audio、runtime generation、data-driven、code-first、scene-as-code、asset-as-code、deterministic replay、generative design、headless/CLI production、agentic game development、demoscene/size coding 是成熟組合概念，不把非正式 CNPGP 命名聲稱為 ISO/W3C/產業標準。此處 JIT 主要指按需生成/按需施工，不等於 JavaScript JIT compiler；建置時、載入時、執行時、每幀是不同時域。Code-Native 適合可參數化、變體多、可記錄重建的遊戲資產；畫風特定、手工精修、表演/敘事、移動端電量或首屏時間可能要求離線烘焙或經批准的外部資產。高價值方向是工程判斷而非市場占有率預測。C L986–1063、1406–1480、1832–1858；W01–05。

歷史案例（C L1246–1405）HOLLOW WAKE 2.0、MAAD MAXXING、Neon District、Grumbulus、Lumenvale、雾锁山门及 demoscene 只保留為比較線索；本輪未驗原始成果/來源，體積、分鐘、token 或關節數均 UNVERIFIED。案例參考僅取技術抽象、質感與可讀性，禁直接再造既有作品。媒體報導、論壇、blog 同起源不可作兩項獨立成熟度證據。

### 4.2 外部工具採用策略（不造輪子而非不做准入）

P0=必需能力而非硬綁套件；P1=選配；P2=有證據才試用。下面「baseline」是建議需通過 G00/01 才 pin 的候選；版本採用不得依想像，lock 內未填 SHA / license / smoke 為 BLOCKED。來源 C L1090–1245、2883–3045、3850–3999、6255–6366、6933–7212。

| 能力 | 建議候選 / 替代 | 選用範圍、淘汰原因與准入 |
|---|---|---|
| 控制/研究/執行/保證/交付 | AES native Codex＋CKRS 0.5.0＋PA-ASES | P0 需 CAC 和實際 API/授權；不建第二 scheduler |
| Web 2D/2.5D/3D | TS＋Vite＋Three.js WebGL2；Phaser/PixiJS 2D；WebGPU 可選 | P0 Web reference；native/profile 可選；GLSL/TSL 需同畫質/規則驗證 |
| native runtime | Godot CLI/GDScript/C#；Unity/Unreal/Bevy 候選 | P1，W05；支持平台 export、headless simulation 以及 actual GPU capture；不宣告同能力完全可換 |
| Geometry/material/texture | Three.js BufferGeometry/CSG/GLSL/Canvas、Blender Python、GeoMeshy | P0 生成與校驗；Blender 依 CLI 鎖；GeoMeshy P2 先比較 API/GLB 骨架/UV/效能；Mirage、AssetMaking、Threedog.js、PICG 僅試驗 |
| skeleton/animation | Three.js animation/skinnedmesh；Blender/ glTF | P1；骨骼/權重/穿模/LOD、重用 skeleton，不為每個角色重新建立動畫 |
| World | seeded PCG、FastNoiseLite、Wave Function Collapse（適用時） | P1；可達性/分布/連接及 seed 再現，不等同遊戲設計品質 |
| Physics/nav/AI | Rapier、Matter.js、Recast/Detour/導航網格、Yuka、行為樹/Utility/GOAP/ECS（如 bitECS） | P1；引擎已有功能優先；不可讓 plugin 偷改權威狀態；固定 tick、可重播 |
| Audio/VFX | Web Audio、Tone.js、ZzFX、shader/particles，native mixer | P1；音高、clip、LUFS、聽感／事件同步與無障礙；原創聲音或合法授權 |
| Test | Vitest、fast-check、Playwright test/CLI/trace，runtime native headless | P0 對應 profile；W06/W02；非 web 不假裝瀏覽器可測全部；Playwright MCP 如已准用才接 |
| profiling | CDP、Spector.js、native GPU profiler | P1；target hardware 實測；不能以 headless 軟渲染代替 |
| docs/schema | JSON Schema、Ajv、TypeScript、既有 AES AMBP/OpenSpec | P0；domain adapter，不自立任務 SSOT |
| Skills | OpenAI game-studio、Three.js Game Skills、wolffe/three.js-skills、ThreeNative、GameStudio、MengTo | P1 selective import；外部 instructions sandbox、license、pin、衝突評估，禁自動全域安裝及額外 director |
| 研究模式 | GameDevBench、GameEvoBench、GameCrafter、Game-QA、A2Z GameSpec-Bench、3AGameFactory-GameBench、Play2Evolve、Freehand、Tencent GCA、Automated GDD、SDD | P2 只借方法；W02/03 及 C L4747–5063；未重新取得其他原件；不得假稱具成熟 API |
| Evidence & evolution | AES evidence、Git/worktree、Playwright trace；OpenTelemetry（語義）、Langfuse/Phoenix（scale 後） | P0 本地摘要；P1/Otel schema、P3 server；避免重做觀測平台 |
| Improvement | S-Code/Verified Experience、Zep Trace-to-Skill、SkillCompiler、AgentEvolver、ELITE、GEPA | P2 方法/候選優化非第二 controller；C L3850–3999；外部目前版本 UNVERIFIED |
| supply chain | GitHub Actions、Renovate OR Dependabot、OSV-Scanner、CycloneDX SBOM、SLSA/in-toto/attest、Scorecard | P0 CI、來源、鎖檔；P1 optional dashboards/attest；W10–12；升級需隔離比較 |
| 策略 | 不承諾全部無試錯 | 以 compatibility matrix、已有用例、maintenance/date、license、security、exit cost、測試一票否決。社群好評/熱門度只排序，不是 gate。 |

每個候選導入 checklist：來源/owner→版本 tag 指向 commit→下載 hash→license/SPDX/商用及衍生權→issue/maintenance/security/SBOM→現有示例在隔離 runner→正負測試→性能/品質差異→記錄 ADR/rollback→Owner 批准→更新 lock→獨立重跑。硬閘未過不得以 weighted score 代替；兩個不同真獨立 origin 對同 claim 都要有語義對齊，否則 CR_OPEN。

## 5. Integrated Solution｜工程施工藍圖

### 5.1 架構與實際依賴方向

```text
User Intent / source corpus / project owner
             ↓
CNPGP skill entry → CAC activation / dependency / authorization
             ↓                       ↓
Semantic Game Design Frontend     AES control plane (single active family)
  → GDD → game domain contracts     Goal / Plan / OpenSpec / grant / scope / budget
  → PA-ASES AMBP Domain Adapter → existing Blueprint Compiler / digest
             ↓                       ↓
CNPGP game production data plane (isolated provider adapters)
  AAF-CN → runtime adapter → game executable → observatory / player journeys
             ↓                       ↓
 evidence extension / manifest ← Game Oracle + FDE Assure ← CKRS RCA
             ↓                       ↑
  FDE Deliver candidate           AES PlanRevision / controlled repair
             ↓
 Owner release separate       DOGFOOD → proposal → regression/holdout → promotion
```

CNPGP control only domain semantics and managed tool dispatch; AES controls task, plan, grants, evidence acceptance, release separate. Game runtime independent from production Agent; game AI is gameplay logic not necessarily LLM. Native E2E means actual host tools, process execution, browser/native input, real build and acceptance; never substitute mock for native receipt. Domain Profile is declarative data consumed by AES active profile, not a competing active profile. Core policy settings game-neutral, per-game constitution controls gameplay, genre, target and quality; at least two unrelated reference projects use same core unchanged. C L2632–2780、6433–6601、7295–7427；N.

### 5.2 CAC（十二項條款，MUST 施作但外部 API 待確認）

| ID | 規則/actor | 執行契約與拒絕測試 |
|---|---|---|
| CAC-01 Identity | CNPGP launcher 查實 AES identity、version、tree、license、host 和 adapter | 不符/無 Owner 權利→BLOCKED_DEPENDENCY；錯版測試 |
| CAC-02 Activation | 每次啟用先讀 CAC、發現 active AES、load aes-workflow、bind existing goal | 只在未授權研究時輸出候選；禁止靜默 fallback |
| CAC-03 Authority | Owner 決策；Main canonical writer；AES AMBP/OpenSpec/Goal/Plan | 禁第二個修改 task store；互相矛盾 CR |
| CAC-04 Discovery | 能力實際 discover/probe，列 mandatory/optional、scope、版本 | 缺 mandatory 阻斷；optional NOT_CONFIGURED；不得創造 API |
| CAC-05 Blueprint | CNPGP game semantics 投影既有 PA-ASES Compiler 四 PACK | compiler/schema mismatch fail；不私創 digest |
| CAC-06 Execution | AES 提供 mode/grant/lane/scope/budget；受管 provider 驗 grant | 範圍、commit、TTL、task、effect identity 不符或已用→拒；Native Direct 合作式限制非全域沙箱 |
| CAC-07 Research | CKRS 依風險必要調用 research/tech investigation | No-Source-No-Norm、2 independent、challenge；技術事實不足 UNVERIFIED |
| CAC-08 Assurance | Oracle 產出 domain receipts；PA-ASES Assure 依正式 schema 核准 | verifier fresh context/independent fixture；拒 skip/stale |
| CAC-09 Evidence | AES manifest 保存 domain evidence references/hash/producer | 每 run 包括 fail，缺/竄改不得 accept |
| CAC-10 Evolution | DOGFOOD 產 proposal、owner 歸屬及獨立回歸 | 禁自改 AES core、Oracle 或批准者 |
| CAC-11 Provider | adapter least privilege、版本 pin、license、schema/compatibility/rollback | unknown/mismatch fail；只同 capability + acceptance 替換 |
| CAC-12 Delivery | FDE Deliver 產可玩 artifact，accept≠public release | 簽核必須 scope/digest/revision；無批准禁止發布 |

來源 C L7213–7294、6433–6601。歷史 C L6189–6254 提到 AES 0.5.0、AMBP 2026.12.20-r6、Compiler 0.3.4、FDE 0.1.0、CKRS 0.5.0、aes-joint、max active 3/rounds 3/root strategies 2：暫列兼容上限候選；僅 CKRS 本輪 CLI 已實查；AES 原件已缺，故不能宣稱上述版本或上限已正式生效。保守本地上限取相同數字且不可超越實測 host 限額；更嚴者優先。M0–M4 路由歷史候選：低風險 UI M0/1、asset M1/2、場景/AMBP M2/3、核心/交付 M3、效率實驗 M4；真正模式由 AES activation 決定，不重設。C L6530–6552。

### 5.3 安裝/依賴預檢（實際接口未知時 Fail Closed）

下列 CLI names 是 C L6477–6530 提供的歷史線索，**UNVERIFIED，不應盲執行**：`aes version`, `aes doctor`, `aes profile show`, `aes host-probe`, `aes plan bind-goal/import-native`, `aes orchestrate activate/next/grant/verify-grant/record-result/verify-accept`。在隔離環境依實際 release README、help、schema 及 Owner grant 產生 adapter mappings；禁止將文字報告轉成偽造 grant。已獲批准方案若無官方機器 verifier，正式 managed tool path BLOCKED，不自造 verifier 取代 AES。Native Direct 需 host capability attestation；操作前後只描述能看見的證據。

| AES 能力 | domain 應用 | 狀態與 fallback |
|---|---|---|
| CKRS Research / Technical Investigation | 技術、玩法、商業權利原件、bug、效能、RCA | 本輪 CKRS 0.5.0 已執行；與 AES 接合未驗；研究可候選，執行阻斷 |
| PA-ASES Blueprint Compiler | 四 PACK bundle/digest | 原件 MISSING；輸出 domain mapping draft，不偽造 bundle |
| FDE Execute / Assure / Deliver | 實際施工、獨立證據驗收、候選打包 | Host J5/授權 MISSING→不宣稱 formal mode |
| Native Goal/Plan/Subagent/Worktree | existing goal/tasks、isolated lanes | Main writer；按實際 grant；最多3 同時不是必須啟動 |
| Execution Grant/Lane Lease/Effect/RoundGuard | scope + authorization + idempotency | 不自簽；未知 effect reconciliation，不盲補送 |
| SBB | 遊戲 Skill 產生/改善候選 | R2-P8 線索，正式接口 MISSING；proposal-only |
| AIKD | 驗證後的 game design/prod/failure/tool knowledge | MISSING；域內 evidence refs，不新建向量 DB |
| OIRP | 候選 intent/outcome mapping | MISSING，不臆測 acronym 或 API |
| RCA extension / CEE / CI | 深化調查/paired experiment/供應鏈 | CEE 歷史 DESCRIPTIVE_ONLY；P8 separate CR；有原件才接 |
| 證據 | assets、scene/replay、截圖、audio、review、performance | 只擴充 AES evidence domain types，manifest 一份 |

### 5.4 Intent / AMBP（固定義務、動態施工）

流程：掃授權 sources（含負向和過往迭代）→保存 byte hash/raw locator、作者/角色與時間→逐一 intent stable ID（重用原 ID；不替換 P1 R01–R22）→ACTIVE/SUPERSEDED/REVOKED/CONFLICT/UNKNOWN→有效 GDD→領域 obligations→既有 PA compiler→雙向 trace 到 task/test/evidence gate。每筆 MUST 包含來源短語、precedence、scope、strictness、acceptance、negative、supersedes、dependency、decision ID、status。不抹除原文；歷史撤銷項也要 negative oracle；新增設計標 DERIVED 與授權級別。原意 100% 指**已授權可見 corpus 逐條處置率 100%，active requirement 追溯與有效 gate 映射 100%，撤銷負例 100%，無未決 mandatory**；非主觀感知/全部原意讀心，也不代表已經玩法成功。分母為固定 snapshot，不許刪掉未完成改成 100%；exclusions 有 Owner 及 revision，任何新增要求重算。

缺口七類：coverage（暫停/續玩）、rule（仲裁）、state（存檔/遷移）、interaction（非法操作 feedback）、experience（可讀性與情緒）、technical（性能/SDK）、acceptance（可驗證指標）。每項 RESOLVED/NA（有理由）/DEFERRED（有 scope 且非 mandatory）/OWNER_DECISION_REQUIRED/BLOCKED。D0 工程細節，D1 可回滾呈現自主；D2 數值在授權區間內；D3 核心體驗需 ADR/授權；D4 改核心意圖、範圍、不可逆權益 Owner 決策。沒有授權不得因「自主」自動修改產品；使用者本輪不要求追問，因此留 CR、繼續隔離的可逆工作。C L5072–5224。

四 PACK 僅邏輯映射（C L6553–6601，正式欄位 MISSING）：

| 遊戲領域（16） | 必需輸出與判定 | 既有 PACK |
|---|---|---|
| A00 Authority | source manifests，licensing，revision / hash | 01 |
| A01 Intent | ledger，constitution，禁止 / supersession | 01 |
| A02 Product | 核心幻想，受眾，平台，scope / non-goals / demo 定義 | 01 |
| A03 Canonical GDD | 完整玩家旅程、system dependencies | 02 |
| A04 Gameplay | 規則、狀態機、公式、失敗、合法 action 和不變量 | 02 |
| A05 World/content | 角色、關卡、任務、平衡、內容量、敘事 | 02 |
| A06 AI/sim | 感知、決策、行為、seed、authority、數值 | 02 |
| A07 Experience | UI/UX、教學、控制、資訊、可及性、玩家主導權 | 02 |
| A08 Art/audio | 原創視覺 bible、相機、材質、動畫、音訊與回饋 | 02 |
| A09 Asset | generator、source、seed、cache、license、quality | 03 |
| A10 Tech | runtime ports、data schema、offline/network、performance | 03 |
| A11 Quality | profile、視覺/音訊/效能基準、目標 hardware | 02/04 |
| A12 Verification | oracle、測試、raw evidence、反例、holdout | 04 |
| A13 Implementation | existing tasks、dependency、grant、revision | 04 |
| A14 Release | clean package、platform、rights、save/migration、rollback | 04 |
| A15 Evidence/Evolution | accepted manifest ref、dogfood/rollback | 04 |

十五專業設計領域按需載入：direction、systems、gameplay、AI、level、economy、progression、narrative、art、audio、UI/UX、accessibility、technical、QA、release。非十五個常駐 Agent；可用 Main＋受授權 lane。實際 GDD 不得留空模板：每個 player action 都有 precondition、success/failure、反馈與存檔；每種 content 有數量、來源、finish condition；每項視覺/聲音有對應場景、實際相機、操作及 budget。每個 mandatory obligation 至少一 positive 和一 negative test，核對 exact-set；每個 task 有 source IDs，缺源不能自行擴 scope。C L5151–5341。

### 5.5 CNPGP Plugin / Skills / Stack / Profile

```text
CNPGP/
  AGENTS.md                         # 單一 activation & authority
  .codex-plugin/                    # host schema validated, candidate
  skills/{cnpgp,cnpgp-game-design,cnpgp-ambp-domain,cnpgp-procedural-assets,
          cnpgp-game-runtime,cnpgp-experience,cnpgp-observatory-qa,cnpgp-evolution}/SKILL.md
  contracts/{cac,domain,schemas}/
  profiles/production.json          # AES active family 內 domain settings
  stack/{toolchain.lock.json,capabilities.json,providers/}
  adapters/{aes,pa-ases,game-tools}/ # only boundary mappings
  generators/{geometry,materials,characters,world,audio,vfx}/
  observatory/{asset,game}/
  verification/{oracles,fixtures,negative,holdout}/
  reference-projects/{kouya,original-2d-puzzle}/
  scripts/                          # thin validation / adapter entrypoints
  .github/workflows/
```

| Skill | Input→output | Stop/Gate |
|---|---|---|
| cnpgp | objective+scope→CAC preflight/real AES binding | dependency/grant/G00 |
| game-design | corpus→intent/GDD/decisions/design gaps | unresolved hard intent/G01 |
| ambp-domain | approved GDD→domain packs/obligations mapped | actual compiler missing/G01 |
| procedural-assets | asset recipe/quality→generator/cache/manifest | rights/validation mismatch/G02 |
| game-runtime | contracts+grant→actual runtime/module/command | authority/hash/dirty/outscope/G04 |
| experience | game design+art bible→UI/audio/control & usability | readability/quality/G05–06 |
| observatory-qa | build+scenario+oracle→observations/raw receipts | missing/different revision/input cheat/G03–07 |
| evolution | executed evidence→proposal/holdout/promotion | insufficient/stale or holdout regression/G08 |

All Skills MUST use same metadata: required capabilities, valid profile, bounded preconditions, input schema, scope, evidence, exact stop rules, rollback, acceptance refs. Reference implementation is not core asset, rule, threshold or mandatory workflow. No 2.5D/RTS-only data fields as core types. C L7295–7356、N.

### 5.6 Game-domain 契約 Registry（只補缺）

| contract | 必需欄位/責任 | oracle |
|---|---|---|
| product | GDD rev, requirement IDs, target audience/platform/version | active coverage |
| production | CN class allowed, generation stage, reproducibility | rebuild |
| tool | provider id/version/trust/capability/lock/io | smoke |
| asset | recipe hash, seed, dimensions, pivots, materials, LOD, sockets | geometry+visual |
| style | original art direction, silhouette, palette, camera, lighting | scene rubric |
| runtime | authority, clock, save schema, public input, profile | replay/hash |
| observation | build hash, tick, scene/camera, capture device, artifact digest | synchronization |
| interaction | real input routes, observable outputs, legal commands | player path |
| verification | test ids, exact expected evidence types, oracle version, thresholds | independent verifier |
| repair | defect id, causal evidence, diff, impacted requirements, plan rev | same oracle before/after |
| provenance | raw sources, generator version/license, SBOM, lineage | hash + license |
| release | package/platform, no critical bugs, signed decisions and rollback | release gate separate |

來源 C L2696–2780。Profile declares which contracts actually mandatory per game. If one inapplicable mark NA with owner-scoped policy, not unconditional bypass.

### 5.7 AAF-CN：Code-Native 資產工廠與時域

| CN class | 真正來源 | 政策 |
|---|---|---|
| CN-0 | 固定外部資產、無生成來源 | 預設禁；特批權利 |
| CN-1 | 外部資產＋代碼變換 | 特批、記來源/License |
| CN-2 | 建置期生成 cache/export | 允許；同 recipe 可重建 |
| CN-3 | 啟動/載入時依 seed 生成 | 主要目標，cold-start budget |
| CN-4 | 執行按需生成及串流 | 主要目標，chunk budget、取消 |
| CN-5 | shader/DSP/時域每幀計算 | 動態效果；不每幀重建 geometry |

Recipe SSOT = generator source commit＋version＋parameter schema＋seed＋dependency lock＋source license＋export settings。生成輸出是 artifact，不會反寫 generator；PNG/GLB/WAV 本來由生成器產出可合法快取，不以後綴判定；偷把外部模型編 Base64 不算 CN。快取 key = canonical input / platform / provider/version；校驗 cache digest、miss 重建；hash 決定 exact output（同平台）；跨 GPU 浮點 shader/視覺允許明訂容差，不偽稱位元一致。輸出 staging 同 FS、完成校驗才 atomic promote，超時取消、限制 CPU/RAM/source sizes，隔離 worker，拒 symlink/path traversal。C L1539–1689、1832–1858。

| 資產域 | Generator & validation |
|---|---|
| geometry | parametric primitives、CSG、curve、mesh buffer；閉合/normal/winding/finite vertex/tri budget、pivot/collider、可辨輪廓 |
| material/texture | PBR/shader/Canvas/noise、UV、AO、roughness；固定光照色域、tile seam、fallback |
| character/equipment | authored body/rig presets＋sockets、weights、IK；bone name、pose、穿模、物種/角色一致性、遠近距離輪廓 |
| animation | clip curves、blend、state transitions、procedural IK；循環/foot sliding/事件同步、LOD |
| environment/level | terrain tile/road/biome/architecture/props、seed＋story constraints；導航連通、意圖與 encounter 分布、可達可讀 |
| VFX | particles/shader/camera feedback；事件、生命週期、過度閃爍、遮擋；不能改 gameplay |
| audio/music | DSP、oscillator/envelope、noise/procedural arrangement（原創）、空間化；clip/loop/time/volume ducking、字幕、聽感 |
| UI | declarative components, icons generated or licensed, layout responsive；keyboard/controller/touch/focus/contrast |

每資產 acceptance: schema→generation→bounds/finite→visual multi-angle＋actual gameplay distance→animation or sound samples→perf→manifest→approved. 視覺調整須修 recipe/contract，不只修 screenshot；調用 cache 同源校驗。若純代碼無法達到 profile style，先換成熟生成器、CN2 bake/LOD，再依 Owner 批准 CN1；不可降低 rubric。鏡頭與畫風由 per-game profile 決定；original assets only。

### 5.8 Observatory（可視化不是編輯器權威）

雙面向：Asset Observatory gallery（geometry、material、texture、character、skeleton、animation、VFX、audio waveform/listen、world、actual camera、performance、regression diff），Game Observatory（runtime state、player-visible UI、camera/video、input/action timeline、events/replay、audio、performance、save transitions）。同一 run id/scene/seed/build sha/tick/clock 對齊資料；人類與多模態模型可看/聽；輸出 immutable artifact digest。CLI/API/GUI 三端共用同一 read-only domain state；作者工具可提議 parameter changes，透過 AES controlled generator 更新，不能把視覺手工改成隱藏權威。Player Agent route 僅 real input：鍵鼠/手把/觸控/正式可見 UI；debug state 只給獨立 reviewer，不能作弊、teleport、直接注入 health/quest、隱藏敵情。Test fixtures 可初始化但在 gameplay scenario 開始後禁止 mutating debug. 同 schema 定義 query/timeout/capture contract（C L2393–2583、2780–2882、5553–5590）。

建議自建 domain CLI 接口（未實作）：
- cnpgp inspect asset --id --seed --camera --out：generator provenance＋render/mesh metrics。
- cnpgp observe scene --scenario --run --build --out：以 sim tick 綁 video, trace, snapshot, audio。
- cnpgp verify --run --contract-digest：只讀、執行固定 Oracle；不改 baseline。
- cnpgp diff --baseline --candidate --scope：對比視覺/狀態/耗時，未知值 null。
- cnpgp propose --evidence：candidate only，走 AES 正式 proposal。

### 5.9 Native E2E 生命週期與事件矩陣（不另建 DAG）

有效 obligation graph 由 AES OpenSpec/Plan authoritative；CNPGP domain dependency 只是輸入映射、不可獨立寫計畫。DAG 每版 acyclic、loop 透過新 PlanRevision 而非循環邊；JIT 只 materialize 當前 ready obligation，並依 impact graph invalidate downstream evidence。每一步要有 digest、grant、effect idempotency key、producer identity、exit/timestamp、artifact pointer。目標固定，施工可調整；STOP 後不透過其他 Skill 重啟同一無效 loop。C L5342–5475、7357–7427。

| Event | 前置 → 行為 | 成功→後續 / 失敗 |
|---|---|---|
| invocation | scope snapshot→CAC preflight / AES mode & bind | admitted→intent；缺必需→BLOCKED |
| requirement changed | approved ADR→active projection＋new PlanRevision | invalidate related evidence incl downstream；撤銷 feature negative |
| obligation ready | dependency PASS、lease、grant、scope、lock | dispatch exactly once→receipt；缺則 wait/blocked |
| generator done | verify hash/geometry/style | publish cache internal→runtime；FAIL→triage |
| build done | actual exit/build digest | launch same bytes；缺 artifact BLOCKED |
| launched | same artifact, environment profile | real gameplay/player journey/capture；crash record |
| gate FAIL | issue, triggering test, raw trace | classify, CKRS R&D/RCA if needed, plan revision |
| root hypothesis confirmed | same repro, controlled mutation, separate oracle | change candidate in worktree + new grant; unresolved→CR |
| repair committed | diff impact and regression exact-set | rerun failed + affected + mandatory prior; old evidence stale |
| effect timeout/unknown | reconcile execution ledger before retry | if effect proven absent new grant; UNKNOWN block, no blind replay |
| all requirements valid | trusted fresh oracle, independent assurance, clean build | FDE Deliver release-quality candidate |
| release request | separate Owner grant/digest, rights/security/rules | release only trusted protected event; no authorization→candidate only |
| any run ended | capture failed/success evidence → improvement proposal if warranted | bounded candidate trial, holdout, separate approval; no self-promotion |

Task state mapping candidate: REQUIRED→READY→GRANTED→RUNNING→EVIDENCE_PENDING→VERIFIED→ACCEPTED; FAILED/STALE/BLOCKED/MISSING/UNKNOWN/CANCELLED remain explicit; AES official state mapping pending. Budget stop: earliest of AES actual limit, per-task elapsed/model cost/iteration, local cap ≤3 delivery rounds, ≤2 distinct strategies/root, concurrent ≤3 only if host permits; no progress or no feasible repair→FAIL CLOSED. A single failed run never becomes ACCEPTED after log deletion. Impact invalidation on commit/spec/provider/hash/profile/oracle change; conservatively invalidate full if graph unknown (not always run every expensive test; no mandatory stale exemptions).

### 5.10 Permissions / trust / Degrade Matrix

| Actor | Can | Cannot |
|---|---|---|
| Owner | authorize scope/license/release/core design/risks | skip mandatory quality without recorded new contract revision |
| Main | canonical GDD/AMBP mapping/proposal in permitted workspace | self-approve grants, rewrite AES upstream |
| AES authorized controller | plan/grant/record/verify per actual formal contract | assume modules absent, published artifacts outside scope |
| Provider worker | given path/capability/inputs, isolated execution, write staging | arbitrary network/secrets/host paths or canonical writes |
| Player | actual UI/controls, observable info | mutation debug/hidden world telemetry |
| Oracle/reviewer | readonly build/evidence/fixtures, independent decision | modify code, bless baseline it judged |
| CI PR runner | read contents, test untrusted code on ephemeral no secrets | checkout untrusted via privileged workflow, deploy, write checks arbitrary |
| release runner | separate approved job minimal write, OIDC only if approved | untrusted PR execution, long-lived secret, unapproved scope |
| DOGFOOD lane | proposal/worktree/held-out evaluation | alter current oracle/thresholds/signed policy in same PR |

| 缺失／失效 | 降級 | 封鎖 |
|---|---|---|
| AES not installed/version/rights/J5/attestation unavailable | research/blueprint dry candidate，隔離 no-managed-action | G00 formal |
| optional SBB/AIKD/OIRP no official API | evidence ref＋proposal backlog，不 second platform | 不阻核心；extension BLOCKED |
| actual PA compiler/manifest unavailable | domain map draft；不 fake compiler | G01/G07 |
| no GPU/camera/multimodal | headless logic only；actual visual capture authorized later | G03/G05 visual |
| narrator/player lacks access | controller-native input only，保留 MISSING | G06 |
| code-native provider poor quality | alternate locked provider/CN2 bake, approved CN1 | G02/05 until acceptable |
| no WebGPU | tested WebGL2 或 project alternative；只有同 approved quality 可 degrade | per profile |
| no runtime WAN/LLM allowed | local deterministic logic | forbid fallback to cloud |
| inaccessible dependency or cache | approved pinned offline mirror with verified hash；no unapproved download | G00 |
| CI merge queue disabled | explicitly approved equivalent local+remote trust policy with same check; not automatic | G09 remote release |
| true benchmark baseline/holdout unavailable | descriptive proposal only | G08 promotion |
| evidence/data privacy limit | redact/minimize + hash; unknown null; if critical evidence unavailable | G07 |
| user intent ambiguity | D0/1 reversible only；D3/4 CR_OPEN no speculation | G01 mandatory |
| duplicate effect timeout | reconcile via actual ledger | unknown effect BLOCKED |
| unavailable rights for art/music/model | original generator/authorized asset replacement | release blocked |

Source C L6234–6254、6477–6530、6867–6932；P1 D16、P4 §6.5；W10–12.

### 5.11 Game Oracle：Multi-Oracle 與品質

Four maturity stages: internal experiment → vertical slice (quality representative) → release-quality demo candidate (complete offered player journey, no placeholder/core defects) → approved public release; product complete distinct from demo. 首版非粗糙驗證版 requirement；允許隔離施工中的非玩家可見 fixtures，不把它交作 DEMO。每個 profile 需自然入口、教學/可達性、完整玩法循環、勝負、失敗/返回、存檔/重啟（適用）、設定/音訊、原創美術、完整內容範圍、性能與平台包。數值依遊戲設定不得用固定 RTS 閾值；質量門檻未核准→BLOCKED。

| Oracle | 判定 | 反例 |
|---|---|---|
| mechanical | schema/authority/replay/property/state | invalid command, stale revision, revoked behavior |
| runtime | boot, crash/console/network, actual scene, interaction | missing scene, invisible interactive affordance |
| visual | approved reference rubric, actual target resolution/camera, animation/video multi-context | broken rig, blank UI, occlusion, silhouette; diff threshold not sole oracle |
| audio | real triggered events, gain/clipping, intelligibility, accessibility | muted mandatory feedback or mismatch |
| player journey | real input, natural entry→goal/result, failure→retry, onboarding and agency | direct debug success, no possible goal |
| performance | target hardware, cold/warm/load scenario, percentile + memory, payload | severe stalls, leak, wrong test environment |
| human / independent review | consent, predeclared rubric, source and sample, blind where possible | model grade sole verdict, contaminated references |
| release | artifacts same tested digest, source/license/security/SBOM/provenance/scoped approval | stale/dirty/tag mismatch, skip, missing package |

Visual rubric candidate: composition/readability, art coherence, animation/feedback, UI legibility, atmospherics/lighting, original assets, no critical artifacts. Assign anchored 1 broken / 2 obstructive / 3 usable but rough / 4 polished / 5 excellent, thresholds project-specific; record actual gameplay screenshots, review reason and evaluator not generated by the checker. P1 L124–145 P1 style, C L5476–5590. No unsupported claim of "fun guaranteed."

### 5.12 DOGFOOD engine maturity lifecycle

Evidence every run: identity (AES run/goal/task, plan rev, CNPGP commit, host version/identity), intent+GDD+contract digests, environment OS/GPU/browser/runtime/device, tool lock, grants/scope, argv+input digest+seed, output+exit+duration+retries, asset provenance, gameplay replay/events/audio/visual, test/oracle raw, defect/RCA/diff/regression, observed cost/time/tokens (unavailable=null), outcome, proposal/decision/rollback references. Secrets/redaction and authorized privacy scope; not capture hidden prompts. Retention summary/test logs every run, failure traces+key visual captures, full video on representative journey/acceptance only; large assets content-dedup; accepted regressions long-lived. C L3778–3849、6913–6932.

Capability promotion: OBSERVED→REPRODUCED→VERIFIED→DOCUMENTED→SKILLIZED→COMPILED→ADAPTER/LIBRARY (only stable reusable procedure)→candidate compatibility→holdout / independent regressions→AUTHORIZED→PINNED or REJECTED/ROLLBACK. Separate game repair vs CNPGP vs AES upstream improvement vs GDD change. AES generic control issues upstream proposal-only; no direct modification AES main. SBB/AIKD/OIRP later optional. No rule, test baseline, fixture or benchmark holdout edited by candidate optimization agent; Oracle changes separate approval and independent evaluation.

Benchmark three arms same tasks, seed, hardware, model, permissions, workload, equivalent budget and same frozen oracle: A Native alone, B AES+CNPGP current, C candidate CNPGP. Train/validation distinct held-out set frozen before change; repeat with fresh runs; report pass fraction/active coverage/regressions/quality, latency, cost (null if unavailable), criteria, defect severity, replay reproducibility, intervention counts, reuse, warmup vs recurring. Promotion must no hard regression (exact-set), no altered Oracle, quality meets profile, improvement on declared primary metric with budget and meaningful effect under preregistered method. CEE remains descriptive unless properly authorized; publish uncertainty, failed cases and rollback time, no invented tokens. C L4000–4152、4335–4480、5818–5907. Avoid endless automatic self-modification; external package/provider upgrades require comparable hardware and disjoint holdout, preserve old provider lock and rollback artifact.

### 5.13 可直接套用的候選配置與程式碼（Bootstrap）

以下是可落地的最小 glue，不是假裝 AES 官方 JSON schema。先依實際原碼把 mappings 釘死；未有批准簽章驗證器前，所有正式 CI 閘 fail。採取「能安全拒絕」的 runnable scaffold 而非偽造 pass；每份程式以 fenced filename 指示實際建立路徑。來源 CAC-01…12，C L7236–7294，P4 L1201–1425，W10–12。

`contracts/cac/collaboration.json`

```json
{
  "kind": "CNPGP_AES_COLLABORATION",
  "schemaVersion": 1,
  "version": "0.1.0-candidate",
  "controller": {
    "required": true,
    "provider": "AES",
    "candidateAdmittedVersion": "0.5.0",
    "candidateActiveProfile": "aes-joint",
    "requireHostAttestation": true,
    "requireLicenseAuthorization": true
  },
  "authority": {
    "product": "canonical-gdd",
    "blueprint": "actual-pa-ases-compiler",
    "tasks": "actual-aes-openspec",
    "canonicalWriter": "main"
  },
  "activation": {
    "autoDiscover": true,
    "autoLoadWorkflow": true,
    "managedGrantRequired": true,
    "silentFallback": false
  },
  "capabilities": {
    "mandatory": ["identity", "host-attestation", "authorization", "goal", "plan",
      "grant", "compiler", "execution", "assurance", "delivery", "manifest", "research"],
    "optional": ["SBB", "AIKD", "OIRP", "RCA-extension", "CEE", "CI-extension"]
  },
  "localConservativeCaps": {"parallel": 3, "deliveryRounds": 3, "strategiesPerRoot": 2},
  "state": "BLOCKED_UNTIL_REAL_ADAPTER_ADMITTED",
  "release": "separate-owner-approval"
}
```

`profiles/production.json` （通用基線；game-specific overrides 為明示資料）

```json
{
  "profileId": "cnpgp-production",
  "isAesActiveProfile": false,
  "controllerRef": "../contracts/cac/collaboration.json",
  "gameId": null,
  "genre": null,
  "runtimeCapability": null,
  "targets": [],
  "assetPolicy": {
    "preferredClasses": ["CN-3", "CN-4", "CN-2", "CN-5"],
    "externalRequiresApproval": ["CN-0", "CN-1"],
    "reconstructibleSource": true,
    "requireProvenance": true
  },
  "quality": {
    "target": "release-quality-demo-candidate",
    "rubricRef": null,
    "hardwareProfileRef": null,
    "requiredOracleIds": [],
    "requiredJourneys": [],
    "noCriticalDefects": true
  },
  "limits": {"wallSeconds": null, "costBudget": null, "maxRetries": null},
  "publicRelease": false
}
```

Null / empty 是未配置，正式 preflight 要求 gameId, runtime, targets, rubric, hardware, scenario, limits（實際授權）完整。有合法 inapplicability 例外則以正式 revision/ADR 而非 null 跳過。引擎可有多個遊戲 config 但同一 invocation 單一 AES active family。Profile samples:
- web-2d: Phaser/Canvas，60fps target device，pointer/keyboard，完整 original puzzle journey；本身不依 RTS。
- web-orthographic-3d: Three.js、WebGL2、procedural art、game-sim state separated。
- native-3d: Godot export CLI＋actual GPU/native input capture，需原生測試 runner，不硬套 Playwright。
- game policy（如口牙爭霸零 WAN／零 runtime LLM）是 profile override，不是所有遊戲共同限制。多人、付費、網路等另加安全、隱私、同步、服務可用性及 release CR。

`stack/capabilities.json` 候選 registry（無同一 capability 已承認時不調用）：

```json
{
  "capabilities": [
    {"id": "geometry.generate", "candidates": ["three-procedural", "blender-python", "geomeshy"]},
    {"id": "geometry.validate", "candidates": ["mesh-validator", "blender-python"]},
    {"id": "material.generate", "candidates": ["glsl-canvas", "blender-python"]},
    {"id": "character.generate", "candidates": ["aaf-rig", "blender-python"]},
    {"id": "animation.generate", "candidates": ["aaf-animation", "blender-python"]},
    {"id": "asset.render", "candidates": ["three-observatory", "blender-python"]},
    {"id": "asset.compare", "candidates": ["visual-oracle"]},
    {"id": "world.generate", "candidates": ["seeded-pcg", "fastnoise"]},
    {"id": "audio.synthesize", "candidates": ["web-audio", "native-audio"]},
    {"id": "game.launch", "candidates": ["vite-web", "godot-native"]},
    {"id": "game.playtest", "candidates": ["playwright", "native-input"]},
    {"id": "game.capture", "candidates": ["playwright", "native-capture"]},
    {"id": "game.profile", "candidates": ["cdp", "native-profiler"]},
    {"id": "game.verify", "candidates": ["vitest-fastcheck", "native-test"]}
  ],
  "admitted": []
}
```

`stack/toolchain.lock.json` 未批准時刻意 deny：

```json
{
  "schemaVersion": 1,
  "status": "BLOCKED",
  "providers": [],
  "requiredFields": ["id", "capabilities", "version", "commitOrArtifactDigest",
    "origin", "license", "licenseGrantRef", "schemaDigest", "securityReviewRef",
    "smokeReceiptRef", "rollbackRef", "approvalRef"]
}
```

`contracts/domain/asset.schema.json` JSON Schema 2020-12 starter：

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "additionalProperties": false,
  "required": ["id","sourceCommit","generator","generatorDigest","dependencyDigest",
    "seed","cnClass","parameters","sourceRefs","licenseRef","qualityContractRef"],
  "properties": {
    "id": {"type":"string","minLength":1},
    "sourceCommit":{"type":"string","pattern":"^[a-f0-9]{40}$"},
    "generator":{"type":"string","minLength":1},
    "generatorDigest":{"type":"string","pattern":"^[a-f0-9]{64}$"},
    "dependencyDigest":{"type":"string","pattern":"^[a-f0-9]{64}$"},
    "seed":{"type":"integer","minimum":0,"maximum":4294967295},
    "cnClass":{"enum":["CN-0","CN-1","CN-2","CN-3","CN-4","CN-5"]},
    "parameters":{"type":"object"},
    "sourceRefs":{"type":"array","minItems":1,"items":{"type":"string","minLength":1}},
    "licenseRef":{"type":"string","minLength":1},
    "qualityContractRef":{"type":"string","minLength":1},
    "externalApprovalRef":{"type":"string","minLength":1}
  },
  "allOf":[{
    "if":{"properties":{"cnClass":{"enum":["CN-0","CN-1"]}}},
    "then":{"required":["externalApprovalRef"]}
  }]
}
```

`adapters/game-tools/provider.ts` type boundary only, no orchestration:

```ts
export type GrantRef = Readonly<{ ref:string; runId:string; taskId:string;
  planRevision:string; commit:string; effectId:string; scopeDigest:string }>;
export type Invocation = Readonly<{ capability:string; providerId:string;
  inputDigest:string; inputPath:string; outputDir:string; grant:GrantRef }>;
export type Receipt = Readonly<{ runId:string; taskId:string; effectId:string;
  capability:string; providerId:string; providerDigest:string;
  inputDigest:string; outputDigest:string|null; exitCode:number|null;
  status:"PASS"|"FAIL"|"BLOCKED"|"UNKNOWN"; artifacts:readonly string[] }>;
export interface AdmittedProvider {
  readonly id:string;
  readonly lockedDigest:string;
  readonly capabilities:readonly string[];
  execute(input:Invocation):Promise<Receipt>;
}
export interface AesBoundary {
  // Implement by calling actually admitted AES verifier and effect ledger.
  // NOT a local JWT checker nor a bool supplied by agent.
  verifyAndReserve(invocation:Invocation):Promise<void>;
  recordResult(receipt:Receipt):Promise<void>;
}
export async function dispatch(aes:AesBoundary,p:AdmittedProvider,i:Invocation){
  if(p.id!==i.providerId || !p.capabilities.includes(i.capability))
    throw new Error("BLOCKED_PROVIDER");
  await aes.verifyAndReserve(i); // atomically verified grant/effect scope
  // On interrupted process reconciliation is required before retry.
  const r=await p.execute(i);
  if(r.runId!==i.grant.runId || r.taskId!==i.grant.taskId ||
     r.effectId!==i.grant.effectId || r.capability!==i.capability ||
     r.providerId!==p.id || r.providerDigest!==p.lockedDigest ||
     r.inputDigest!==i.inputDigest ||
     (r.status==="PASS" && (r.exitCode!==0 || !r.outputDigest)))
    throw new Error("BLOCKED_RECEIPT");
  await aes.recordResult(r);
  return r; // producer success is not assure/accept/release
}
```

Adapter 必須由實際 AES schema/正式 verifier 完成；不能把 AesBoundary 空實作 resolve 或接受 caller bool。要求 process argv 陣列非 shell interpolation、root realpath containment、symlink 拒絕、wall/RAM limits、allowlisted network and env、staging tmp/atomic commit、effect reconciliation、timeout 記 UNKNOWN；原始碼和輸入都非可信指令。文件型 trust separation：測試只讀、worker 無機會在 protected verifier 變更 acceptance rules、provider receipt 由受信獨立驗證。C L6503–6530。

`verification/required-checks.json` 固定初始集合；更改受 Owner CR 保護：

```json
{
  "schemaVersion":1,
  "required": ["G00", "G01", "G02", "G03", "G04",
    "G05", "G06", "G07", "G08", "G09"],
  "trust": "protected-verifier-attestation-required",
  "releaseRequiresSeparateApproval": true
}
```

`scripts/preflight.py` 可直接執行：對未建立信任鏈的安裝必返回 1。這不是替代 AES；只有 CI protected trusted verifier 接合後才可允許 further entry，直接讀 JSON 不賦予授權。

```python
#!/usr/bin/env python3
import json
from pathlib import Path
import sys
root = Path(__file__).resolve().parent.parent

def load(rel):
    f = root / rel
    if not f.is_file() or f.is_symlink():
        raise ValueError("missing/unsafe " + rel)
    return json.loads(f.read_text(encoding="utf-8"))

def main():
    try:
        profile = load("profiles/production.json")
        lock = load("stack/toolchain.lock.json")
        for k in ("gameId", "runtimeCapability", "targets"):
            if not profile.get(k):
                raise ValueError("missing profile." + k)
        for k in ("rubricRef", "hardwareProfileRef", "requiredOracleIds",
                  "requiredJourneys"):
            if not profile["quality"].get(k):
                raise ValueError("missing profile.quality." + k)
        if any(v is None for v in profile["limits"].values()):
            raise ValueError("missing budget limits")
        if lock.get("status") != "ADMITTED" or not lock.get("providers"):
            raise ValueError("provider lock not admitted")
        # No trusting user-controlled status for formal authentication.
        raise ValueError("AES host/license/grant real protected verifier not wired")
    except (OSError, ValueError, KeyError, TypeError) as e:
        print("BLOCKED:", e, file=sys.stderr)
        return 1
if __name__ == "__main__":
    raise SystemExit(main())
```

`scripts/validate_candidate.py` structural validation, **永不自行宣稱 formal PASS**。輸入路徑、run identity、fresh digest 綁定。真正的 producer attestation、protected check、CR 開放狀態、test reports parsing 等須由實際 AES/PA 及 protected runner 核認，不能使用任意手寫 receipts 當證據。

```python
#!/usr/bin/env python3
import argparse, hashlib, json, re, sys
from pathlib import Path
REQUIRED = {f"G{i:02}" for i in range(10)}
HEX64 = re.compile(r"^[0-9a-f]{64}$")

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def safe_file(root, rel):
    p = Path(rel)
    if p.is_absolute() or ".." in p.parts or not p.parts:
        raise ValueError("unsafe evidence path")
    cursor = root
    for part in p.parts:
        cursor = cursor / part
        if cursor.is_symlink():
            raise ValueError("symlink")
    cursor = cursor.resolve(strict=True)
    if not cursor.is_relative_to(root) or not cursor.is_file():
        raise ValueError("outside evidence root")
    return cursor

def structural_check(root, manifest, expected):
    for k in ("runId", "commit", "contractDigest", "lockDigest",
              "buildDigest", "oracleDigest"):
        if not expected.get(k) or manifest.get(k) != expected[k]:
            raise ValueError("wrong identity: " + k)
    for k in ("contractDigest","lockDigest","buildDigest","oracleDigest"):
        if not HEX64.fullmatch(expected[k]):
            raise ValueError("wrong digest: " + k)
    if manifest.get("openMandatoryCRs") != []:
        raise ValueError("mandatory CR open/unknown")
    results = manifest["gates"]
    ids = [x["id"] for x in results]
    if set(ids) != REQUIRED or len(ids) != len(REQUIRED):
        raise ValueError("missing/extra/duplicate gate")
    for g in results:
        if g.get("status") != "PASS" or g.get("skipped") != 0:
            raise ValueError("gate not PASS: " + g["id"])
        if any(g.get(k) != expected[k] for k in expected):
            raise ValueError("stale/mixed receipt identity")
        files = g.get("evidence", [])
        if not files:
            raise ValueError("empty evidence")
        seen = set()
        for f in files:
            p = safe_file(root, f["path"])
            if p in seen or not HEX64.fullmatch(f["sha256"]) or sha(p) != f["sha256"]:
                raise ValueError("duplicate/tampered evidence")
            seen.add(p)
    # A hash only proves bytes; a malicious producer can fabricate both.
    return "STRUCTURAL_OK_NOT_FORMAL"

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,required=True)
    p.add_argument("--expected",type=Path,required=True)
    a=p.parse_args()
    try:
        r=a.root.resolve(strict=True)
        m=json.loads(safe_file(r,"manifest.json").read_text())
        e=json.loads(a.expected.read_text())
        print(structural_check(r,m,e))
        print("BLOCKED: protected producer/semantic attestation required",file=sys.stderr)
    except (OSError, ValueError, KeyError, TypeError) as err:
        print("FAIL:",err,file=sys.stderr)
    sys.exit(1)
```

預期正式實現：expected 由可信 job 的實際 checked-out commit/lock/build/oracle/contract digest 計算，required gates 讀受保護契約，不信任 PR manifest 自報 expected 或 openCR 空陣列。獨立驗證 producer identity/permission/signature 源於 protected infrastructure，逐項 parse JUnit/Playwright/native raw，compare distinct test IDs、actual exit=0、skip=0、fresh run、clean worktree、package provenance、review；只在 trusted path 完整時正式 check=success。避免自我循環：G09 release evidence 在 protected job 驗 G00–08 receipts；G07 驗當前產品證據但不等待 G09；G00–06 各自獨立，G08 engine promotion gate 只有 engine 發布必需，game-only 仍有 evidence retention test，不冒稱晉升。

`.github/workflows/cnpgp-verify.yml` — 施工前必將 placeholder 以官方已核准 commit SHA 取代（不可運行不存在 action；未替換時故意 failing）。採單一 required merge check 由 aggregate job 回報；不因 path filters 跳過，merge queue 配置若有需 merge_group；PR & merge_group 不用 secret。拒用 pull_request_target checkout 不信任的 PR code。實際 provider tests 必在固定 runner image/版本、可信 verifier 外部於 PR 控制範圍；以下是安全阻斷 starter，不冒充功能已整合。

```yaml
name: CNPGP
on:
  pull_request:
  merge_group:
  push:
    branches: [main]
  workflow_dispatch:
permissions:
  contents: read
concurrency:
  group: cnpgp-${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: false
jobs:
  verify:
    name: CNPGP / Verify
    runs-on: ubuntu-latest # before admission pin trusted runner/toolchain identity
    timeout-minutes: 30
    steps:
      - name: checkout
        uses: actions/checkout@REPLACE_WITH_APPROVED_40_HEX_SHA
        with:
          persist-credentials: false
      - name: preflight - denies unadmitted dependencies
        run: python3 scripts/preflight.py
      # Do not add a success path until real protected AES/PA adapters,
      # pinned bootstrap, required test producers and protected verifier exist.
      - name: fail closed until official verifier is installed
        run: exit 1
```

正式 CI wiring 次序：C00 trusted preflight→checkout exact tested revision（merge_group ref/sha 不是 PR head）→install locked dep on ephemeral unprivileged runner、separate explicit download stage→build→test actual runtime/GPU where needed→raw reports→verify exact gates via protected signer/verifier→single aggregate job with expected check app name→branch/ruleset require that exact check→merge with same tested revision→release separate protected environment after Owner approved artifact digest. If fan-out jobs needed, aggregate with always() and explicit all expected jobs success rather than default skipped successes; keep stable unique check name, check source app and status. Fail if actual name differs from registered required check, auto-registration not guessed. Use dependency lockfiles if supported, otherwise pin full SHAs and image digests incl transitive dependencies and review. GitHub security and OpenSSF W10–11; P4 Gate hardening. Upload attestations from dedicated trusted build only, no PR OIDC; if unsupported, retain signed independent local receipts and record blocked public distribution until equivalent authorized policy approved. Never put raw secrets in artifacts; no public release on a push event alone.

### 5.14 Minimal working AAF demonstration pattern (original primitive, not finished game)

Candidate example reproducible seed geometry recipe for browser Three.js (only after lock setup). Construction intentionally simple for *unit test*, not delivered demo artwork. Profile chooses scene/style and actual generated model thereafter.

```ts
// generators/geometry/seeded-prop.ts
import { BufferGeometry, Float32BufferAttribute } from "three";
export function seededProp(seed:number):BufferGeometry{
  if(!Number.isInteger(seed)||seed<0||seed>0xffffffff)throw Error("invalid seed");
  const h=1+((Math.imul(seed,1664525)+1013904223)>>>0)/4294967296;
  // original stylized prism; base ground contact, deterministic geometry
  const xyz=[-1,0,-1, 1,0,-1, 1,0,1, -1,0,1, 0,h,0];
  const g=new BufferGeometry();
  g.setAttribute("position",new Float32BufferAttribute(xyz,3));
  g.setIndex([0,1,2,0,2,3,1,0,4,2,1,4,3,2,4,0,3,4]);
  g.computeVertexNormals(); g.computeBoundingBox();
  return g;
}
```

```ts
// verification/fixtures/seeded-prop.test.ts
import { expect, test } from "vitest";
import fc from "fast-check";
import { seededProp } from "../../generators/geometry/seeded-prop";
test("recipe same seed, finite buffers, ground contact",()=>{
  fc.assert(fc.property(fc.integer({min:0,max:0xffffffff}), seed=>{
    const a=seededProp(seed), b=seededProp(seed);
    try{
      expect(Array.from(a.attributes.position.array))
        .toEqual(Array.from(b.attributes.position.array));
      expect(Array.from(a.attributes.position.array).every(Number.isFinite)).toBe(true);
      expect(a.boundingBox?.min.y).toBe(0);
    }finally{a.dispose();b.dispose();}
  }));
});
test("invalid seed rejected",()=>expect(()=>seededProp(-1)).toThrow());
```

以上不是 G02 全部，而是可作第一個 test fixture；尚需 closed mesh/normal/LOD/unit/license/visual checks。這些程式未安裝依賴、未跑 test。生成器和 schema 只允許本身 code-generated 原創模型，避免將外部遊戲 level/素材帶入。

## 6. Implementation & Test｜工程落地計畫

### 6.1 Milestones／變更清單（候選施工次序）

| Milestone | 實際新增路徑／目的 | 退出條件／依賴及風險 |
|---|---|---|
| M0 inventory/authority | AGENTS、contracts/cac、adapters/aes、stack lock；核驗 repo/source/license | CAC-01–04 actual host grant/schema/rights；缺即停正式路線 |
| M1 domain front end | skills/game-design、ambp-domain、contracts/domain、profiles | 100% mapped known intent + revoked tests、real PA compiler output validated；無第二 AMBP |
| M2 minimal game stack | adapters/game-tools、generator、runtime providers；原創小型 slice | actual execution on host, seed rebuild, oracle fail negative；費用/相容 |
| M3 observatory+quality | observatory/asset, game、verification/oracles/fixtures | screenshots/audio/view+state sync、real gameplay screen；GPU and visual budget |
| M4 release-quality demo candidate | per-game reference project, all journeys, build/save/license | independent G00–07/09 exact-set；無 critical core defects；Owner separate release |
| M5 domain maturity | second unrelated 2D/3D profile, replay benchmark, held-out regressions | same core/CAC, no game-specific path; G08 |
| M6 governed evolution | skills/evolution、proposal refs + approved provider replacement, optional SBB etc | actual improvement measured/no hard reg; CR individual extension approvals |

每階段先建立 test+negative 再施工；source of truth 不改動歷史原文；按真實 AES PlanRevision 發工作，不新增第二 execution authority；release level gate 最後仍需真實產品。M0–M6 是施工策略非硬性時間承諾，缺證據不估工程工時。C L7452–7498、5908–5968。

### 6.2 Gate 定義（與歷史遊戲 G00–11 不相混）

本表 ID 作用域 `cnpgp-engine`；P1 G00–11 留在各 game profile（如 kouya），不得拿通用 PASS 取代原玩法 gates，也不要同名 GitHub check 模糊責任。全部 NOT_RUN/BLOCKED。

| Gate | 不可省略的通過條件 | FAIL/BLOCKED |
|---|---|---|
| G00 admission | actual AES/PA/CKRS identity/license/host/profile/grant/verifier & locked provider; deny tests | 缺任一卻運行正式任務 |
| G01 intent/AMBP | source exact manifest；所有 active/revoked 100% mapped；mandatory unresolved=0，real compiler valid | 撤銷復活、fake compile、缺意圖 |
| G02 AAF | recipe/provenance/legal；same-platform seeded rebuild、validator & cache tamper reject、approved style/resource budgets | asset lacks provenance/lod/layout |
| G03 observation | actual build、同步 raw capture/telemetry/trace、real device；tamper test | screenshot from different revision/empty canvas |
| G04 gameplay/runtime | all mandatory rule+state+negative test exact-set、replay/save as required、zero crash/authority breach | skip/handwritten receipt/invalid action accepted |
| G05 sensory & perf | actual target hardware/visual/audio/UI rubric, no critical issues、performance threshold per approved profile | fallback only/headless/blank assets, rubric missing |
| G06 player journey | actual natural entry complete core loop + failure/retry, onboarding, accessibility and human/independent review where required | scripted bypass or unvalidated fun claims |
| G07 assurance | PA Assure validated evidence source/digest/exact IDs/no open mandatory CRs/independent producer; FDE Deliver candidate identical digest | stale/dirty/skip/forged/missing |
| G08 evidence & evolution | every run recorded; for promotion heldout no mandatory regression & improvement, rollback verified | missing failure traces, oracle drift, fake improvement |
| G09 supply/release | clean reproducible candidate packaging, rights/SBOM/security, CI correct check on tested sha, explicit release approval before publishing | unknown license/skip source or wrong digest; private candidate allowed only authorized, not public |

Engineering PASS for blueprint implementation requires all ten Gate actual PASS and second game diversity fixture passes. Public release additionally separate actual Owner grant specific digest and protected workflow. Gate definitions require objective negative tests; subjective quality cannot be reduced to hashes.

### 6.3 最小回歸清單（Test Tracking List all NOT_RUN）

| ID | Gate | 測試/反例 | Expected |
|---|---|---|---|
| T01 | G00 | AES absent or unsupported version | deny no managed work |
| T02 | G00 | wrong active profile、missing license/J5/host | deny |
| T03 | G00 | expired or scope-mismatch grant, replay effect | deny; reconcile unknown |
| T04 | G00 | optional SBB not configured | explicit unavailable, core not blocked if authorized |
| T05 | G00 | provider spoof id/unsafe path/network | deny |
| T06 | G01 | active source has no mapping/mandatory gap | fail |
| T07 | G01 | replaced/revoked feature still present | fail |
| T08 | G01 | conflicting GDD source, no approved ADR | block |
| T09 | G01 | wrong PA bundle/schema, duplicate scheduler | deny |
| T10 | G02 | same seed same platform; wrong generator hash | reproduce; reject drift |
| T11 | G02 | finite vertex/bounds/normal/UV/rig/LOD; malformed parameter | pass good; reject bad |
| T12 | G02 | missing license or disguised embedded asset | deny |
| T13 | G02 | altered cache and interrupted build | reject and rebuild atomically |
| T14 | G03 | same run/camera/tick capture | align |
| T15 | G03 | screenshot from stale commit, headless no GPU | reject visual gate |
| T16 | G04 | legal/invalid/repeated input & authority | pass/reject/idempotent |
| T17 | G04 | gameplay fixed step and render independence | replay equivalence under declared scope |
| T18 | G04 | save migration, corrupt save, interrupted persistence | restore or safe explicit rejection |
| T19 | G04 | missing test, duplicate ID, skip/neutral | fail |
| T20 | G05 | approved style+actual camera+animation/audio | rubric pass |
| T21 | G05 | worst scene frame p95, cold boot, memory/package | within declared budgets on actual hardware |
| T22 | G05 | clipped audio, missing caption, bad contrast, inaccessible control | fail |
| T23 | G06 | natural launch→learn→play→outcome→retry/restart | no debug bypass |
| T24 | G06 | blind player can't understand goal, reward/fail | fail rubric |
| T25 | G06 | Player Agent tries hidden state/injected command | deny |
| T26 | G07 | tampered file, mixed build/revision/lock/oracle, dirty | deny |
| T27 | G07 | fake PASS receipt from untrusted producer | deny |
| T28 | G07 | failed code unchanged but PASS assertion manually edited | deny |
| T29 | G08 | capture failed as well as successful runs | evidence exact-set |
| T30 | G08 | candidate improves training, worsens holdout | reject |
| T31 | G08 | stale skill/provider, rollback from approved lock | regression and restore |
| T32 | G08 | budget exhaust, repeated root, unknown effect | stop/reconcile |
| T33 | G09 | PR & merge_group report same unique gate name on correct sha | actual required check source |
| T34 | G09 | attacker PR tries secret/write or unpinned action | deny |
| T35 | G09 | package digest, SBOM, license mismatch | block |
| T36 | G09 | public publish no Owner grant | deny |
| T37 | G01–08 | same core runs web-orthographic and original 2D puzzle/native sample | no project-specific rules in core |
| T38 | G05–07 | quality candidate complete offered scope, no placeholders | independent confirm |
| T39 | G07 | accepted evidence invalidation after changed oracle/build | stale and rerun |
| T40 | G08 | modified gate/holdout included in promotion change | deny or separate approved governance change |

### 6.4 Reference project（非通用核心）— 口牙爭霸

保留 P1 authoritative freeze D01–D17（P1 L124–145、P2 L200–549；P4 L57–77、1317–1370）：首玩固定軍團及軍師直接戰、戰後家園、後續正常基地選任務；玩家局內只 CHOOSE_DECISION/CAST_SKILL、五宏觀 action 是副官內部；四種博弈與低微操、核心玩家主導權；2 次普通抽牌、ST0、240s 節奏 0/240/480/720 秒；OSF/BSCP 三合一、公共 lease 生效/撤銷，已施放不回溯；合法決策預設 5s 推薦、ordinary/chain/super 上限15s；事件有來源、有界 batch、CHSS 獎勵不刷；士兵個性、HP+morale 0–100、三支援鏈、局部感知，BES 不變 authority；BAS/HDU、COFE、搜打撤合約、未完成撤離違約、永久損失/一次結算；持續軍團、世界知識與場內牌池分離；六勢力/CWE local first、P2 人口正規化須另批准；三文明非同皮，原創 animal assets，易讀 2.5D 戰場取靈感不複製商業遊戲內容。Renderer WebGL2 baseline，WebGPU optional；zero runtime LLM/WAN（此遊戲特定），multi-rate logic budget、visual LOD 不影響 sim hash。First run natural draft→stage0→choose→autonomous battle→extraction→debrief→home→second mission，禁 debug bypass。Gate ID 採 P1/P2 G00–G11 唯一規則（P4 舊 G0–8 不再並列）；舊五命令與第一次先基地是 negative tests。P1 D12 p95 target16.7ms/硬上限25ms，33.3ms development only；3×3分鐘測試、120 agents 5 分鐘、包體100MB cap（30–60 target），5 玩家至少4 完成且可述至少3/4博弈、視聽操作平均≥4無≤2；這些**只**在 kouya profile 使用。P1 D14 要 source/hash/assets/dist/real reports/reviewer/CR，示例 ZIP 不是成品。D15 歷史例不可重現→CR；D16 不保證零試錯；D17 persistent world knowledge vs arena lease。

此專案測試映射原 P2 L804–935（含原 36 IDs）、P4 L1335–1370；其實際 rules/data fixtures/所有原測試仍由 game AMBP 保留，CNPGP core 不另抄寫它們、不得裁掉。例：兩個版本 regression 測 public lease transfer 不重領、morale support chain causal、撤離合法/超時、撤銷 first-base；real visual sample 角色遠景/rig/animation/戰場 feedback。P3 原設計、P5 試玩為歷史與用戶修訂來源，Response 不冒充實機測試。C L5590–5722。

第二個泛用驗證：原創 2D puzzle（非 RTS）或 native 3D traversal；不同 genre/rules/no squad/economy/network，仍使用 CAC、intent→GDD→AMBP、CN asset generator、real launch→goal→fail/retry→result、Oracle、evidence；只替換 game profile、provider、scenarios，不修改 core 任何 gameplay classes/認可閾。兩案 tests 全 NOT_RUN，泛用資格 CR-08。

## 7. Risk Register & CR_OPEN（封鎖條件）

| CR | 事實/風險 | 封鎖 / 替代 / 關閉證據 |
|---|---|---|
| CR-01 | AES repo 原件本輪不可讀；版本、owner 授權書、J5、Host attestation、actual interface MISSING | G00、01、07、09；取確切 tag+hash+README/lock/contract/license/host receipt、approved adapter smoke；僅 research |
| CR-02 | SBB/AIKD/OIRP/P8 正式契約 MISSING，CEE descriptive only source 未重新驗 | optional extensions blocked；明確 schema, rights, smoke, independent acceptance；不阻 authorized core |
| CR-03 | 所有 web 平台提取非 CKRS direct；兩獨立 origin/semantic challenge 未全面通過 | all technical claims UNVERIFIED for formal adoption；可選 shortlist，需 permitted source fetch/replications & semantic alignment；無法宣稱2026全產業最優 |
| CR-04 | 舊對話裡 GameCrafter/Game-QA 等最新研究與案例未全量重新查原始正文，搜尋存在錯配 | 不固定結論/數據；逐 origin 查權威 metadata 原文日期；歷史索引保留 |
| CR-05 | 無已核准實際 stack lock、toolchain binaries, licenses, provider APIs/schema smoke | G00–05；用成熟 alternatives、隔離評估；不得直接安裝未知 provider |
| CR-06 | 無 game repo 實現、實跑、裝置測量、真實 QA 或玩家盲評 | G02–07/09；所有 tests NOT_RUN；收集真實源、畫音/性能及独立測試 |
| CR-07 | intended source 附件存在但歷史對話中指向原圖/交互/影片未掛載；所有未展示前史亦缺 | 只限本輪可見 corpus，不能保證完整語義 coverage；做全量 intent ledger/owner-approved exclusions；G01 |
| CR-08 | 尚未用異質遊戲實跑驗証通用性 | G08+engine release；同 core 兩款 original references test |
| CR-09 | formal provider signing/verifier/CI branch policy/required check/merge queue/environments 未實際配置 | G00/G07/G09；模板 fail-closed；需 authorized CI configuration / real pass |
| CR-10 | 自我演進尚無 baseline/holdout、cost/token telemetry, promotion experiment | G08 promotion blocked；null unknown；real matched runs |
| CR-11 | TypeScript/Python/YAML/JSON 都是 bootstrap scaffold 未裝 game stack 接真正 provider，無完整 application | 不宣稱 product ready；port mapping + smoke+regression+protected verifier |
| CR-12 | 藍圖涉及 normative engineering recommendations 未獲各 domain Owner 採納；可能有超出可見資料的衝突 | candidate only；各 work package official ADR and authority adjudication |
| CR-13 | 主體為廣覆蓋綜合+定位索引，不是逐句機器 mapping 完成證明 | G01；逐句 intent ledger exact-set、semantic audit後方稱全部覆蓋 |
| CR-14 | lack of source license for external art/game examples | forbid reproduction; original assets / licensed sources with receipts |

**最終裁決：FAIL-CLOSED。** 可執行的是工程候選的設計、隔離驗證、取得與核對授權資料，並非已驗證的 CNPGP/AES native E2E 產品。拒絕將現有工具的廣泛流行性、歷史對話報告或本 MD 視為發布許可。不要求使用者再提供已知資料；CR 的下一步已列入施工，未取得的事實不得假定。

## 8. Machine-Readable Blocks（機器讀取）

下列為提議的新檔案內容，**未生成外部 repo 或發布**；一個 Markdown 包裝便於 extract，JSON/TSV 不依賴人類段落解析。所有 path relative，引用實際 artifact 須另行驗證。Template status 不代表 gate status。

### machine_summary.json

```json
{
  "kind": "CNPGP_BLUEPRINT",
  "date": "2026-12-20",
  "version": "0.1.0-blueprint-candidate",
  "overall": "FAIL-CLOSED",
  "researchStatus": "LIMITED",
  "authority": "visible-user-intent > active-game-spec > actual-aes-contract > domain-candidate > support",
  "recommendedArchitecture": {
    "controlPlane": "AES_REQUIRED_UNVERIFIED",
    "nativeHost": "Codex_or_admitted_host",
    "domainPlugin": "CNPGP_external_domain_consumer",
    "blueprint": "game_semantic_frontend_to_existing_PA_ASES_AMBP",
    "production": ["AAF-CN","capability-based-providers","runtime-adapters"],
    "assurance": ["Asset-Observatory","Game-Observatory","Multi-Oracle","PA-ASES"],
    "evolution": "evidence-driven-dogfood-proposal-only",
    "duplicateScheduler": false,
    "gameSpecificCore": false
  },
  "requiredGates": ["G00","G01","G02","G03","G04","G05","G06","G07","G08","G09"],
  "gateStatus": {
    "G00":"BLOCKED","G01":"BLOCKED","G02":"NOT_RUN","G03":"NOT_RUN",
    "G04":"NOT_RUN","G05":"NOT_RUN","G06":"NOT_RUN","G07":"BLOCKED",
    "G08":"NOT_RUN","G09":"BLOCKED"
  },
  "optionalCapabilities": ["SBB","AIKD","OIRP","RCA-extension","CEE","CI-extension"],
  "openCRs":["CR-01","CR-02","CR-03","CR-04","CR-05","CR-06","CR-07","CR-08",
    "CR-09","CR-10","CR-11","CR-12","CR-13","CR-14"],
  "requiredMergeCheck": "CNPGP / Verify",
  "requiredCheckSource": null,
  "publicReleaseAuthorized": false,
  "allTestsExecuted": false
}
```

### change_plan.tsv

```tsv
path	change_type	reason	gate	source
AGENTS.md	ADD	Single activation and authority	G00	C:L6433-L6530
contracts/cac/collaboration.json	ADD	External domain consumer and grant contract	G00	C:L7213-L7294
adapters/aes/	ADD	Actual AES API boundary, no local fake grants	G00	C:L6477-L6530
adapters/pa-ases/	ADD	Existing compiler and assure/deliver mapping	G01,G07	C:L6553-L6601
skills/cnpgp/	ADD	Entry activation CAC	G00	C:L7295-L7356
skills/cnpgp-game-design/	ADD	Effective intent and design gap closure	G01	C:L5072-L5224
skills/cnpgp-ambp-domain/	ADD	Domain projection to existing compiler	G01	C:L6553-L6601
contracts/domain/	ADD	Game contract schema and references	G01	C:L2696-L2780
profiles/production.json	ADD	Generic production profile	G01	N;C:L2994-L3045
stack/capabilities.json	ADD	Capability mapping not scheduler	G00	C:L7167-L7212
stack/toolchain.lock.json	ADD	Pin trusted providers and rights	G00	W10;C:L7213-L7294
skills/cnpgp-procedural-assets/	ADD	Generator pipeline	G02	C:L1539-L1689
generators/	ADD	Reusable original source recipes	G02	C:L1832-L1858
adapters/game-tools/	ADD	Provider IO and real effect boundaries	G02	C:L7167-L7212
skills/cnpgp-game-runtime/	ADD	Game authority runtime implementation	G04	C:L7295-L7356
skills/cnpgp-experience/	ADD	Actual art/audio/UX rubric	G05	C:L5476-L5545
observatory/asset/	ADD	Real asset inspection	G03	C:L2393-L2507
observatory/game/	ADD	Synchronized real gameplay observation	G03	C:L2780-L2882
skills/cnpgp-observatory-qa/	ADD	Real playtest multi-oracle	G06	C:L5545-L5590
verification/oracles/	ADD	Independent fixed acceptance	G07	C:L5571-L5590
verification/fixtures/	ADD	Positive negative and heldout scenes	G04	C:L5342-L5475
verification/required-checks.json	ADD	Exact-set gate contract	G07	N;P4:L1371-L1425
scripts/preflight.py	ADD	Fail-closed candidate bootstrap	G00	C:L6477-L6530
scripts/validate_candidate.py	ADD	Structural evidence inspection, not formal	G07	P4:L1371-L1425
.github/workflows/cnpgp-verify.yml	ADD	Required check PR and merge_group	G09	W10-W12
reference-projects/kouya/	ADD	Project-specific profile not core	G04	P1:L124-L167
reference-projects/original-2d-puzzle/	ADD	Genericity negative control	G08	N
skills/cnpgp-evolution/	ADD	Proposal workflow and promotion	G08	C:L6867-L6932
verification/holdout/	ADD	Independent frozen benchmark	G08	C:L5863-L5907
```

### checkrun_contract.tsv

```tsv
required_check_name	gate	reporter	event	degrade_policy
CNPGP / Verify	G00	protected_aggregate_actual_aes_attestation	pull_request,merge_group,push,workflow_dispatch	BLOCKED if dependency/auth missing
CNPGP / Verify	G01	protected_aggregate_real_compiler	pull_request,merge_group,push,workflow_dispatch	BLOCKED if untraced or unresolved
CNPGP / Verify	G02	protected_aggregate_asset_oracle	pull_request,merge_group,push,workflow_dispatch	alternate locked provider only; no skip
CNPGP / Verify	G03	protected_aggregate_observation_oracle	pull_request,merge_group,push,workflow_dispatch	headless logic not visual PASS
CNPGP / Verify	G04	protected_aggregate_runtime_oracle	pull_request,merge_group,push,workflow_dispatch	FAIL missing required test or stale
CNPGP / Verify	G05	protected_aggregate_quality_reviewer	pull_request,merge_group,push,workflow_dispatch	BLOCKED no actual device or rubric
CNPGP / Verify	G06	protected_aggregate_player_journey_reviewer	pull_request,merge_group,push,workflow_dispatch	BLOCKED missing real play or required human
CNPGP / Verify	G07	protected_aggregate_pa_assure	pull_request,merge_group,push,workflow_dispatch	BLOCKED unverifiable producer/evidence
CNPGP / Verify	G08	protected_aggregate_dogfood_oracle	pull_request,merge_group,push,workflow_dispatch	no promotion if holdout missing
CNPGP / Verify	G09	protected_aggregate_supplychain	pull_request,merge_group,push,workflow_dispatch	FAIL wrong digest or unsafe supply chain
CNPGP Public Release	separate_release_authorization	trusted_release_job	approved_protected_dispatch	BLOCKED no Owner approved digest
```

Only one required merge check reports aggregate as the job name (not ten same-name concurrent check runs); final app/source must be observed and configured. Separate public release check not PR merge-check unless owner policy requires; no release without actual authorized decision. G08 evidence retention in game runs, holdout required for engine promotions. Candidate status remains fail closed.

## 附錄 A｜歷史各輪對應／逆向覆蓋

| C 輪 | Response 章節原始定位 | 藍圖承接或淘汰 |
|---|---|---|
| C1 | L90–853 AES-KY Profile, stack, roles, milestones, quality | 5.1–5.5, 6.1, 6.4；將專案導向升成通用；歷史 AES 成熟度不採信 |
| C2 | L893–2062 Saltline、CNPGP、案例、CN-0…5、AAF | 4.1–4.2, 5.7；命名內部，代碼重建允許生成 cache，案例數據 UNVERIFIED |
| C3 | L2104–3402 混血、12 game contract、Observatory、JIT、QA | 5.6–5.11；不另建 scheduler；實際試玩 |
| C4 | L3452–4637 DOGFOOD、證據保留、promotion、provider swaps | 5.12, G08；禁止自動升格、擴大成熟度 |
| C5 | L4696–6087 Intent Corpus、AMBP、16領域、7 gaps、D0–4、demo | 5.4, 5.9–5.11, 6.4；通用 compiler 交 PA |
| C6 | L6161–7680 AES locks、CAC、R2-P8、8 Skills、20 life stages | 5.1–5.5, 5.9, 5.13, G00/01/07；optional extensions MISSING |

**未完成語義逐句覆蓋聲明：** 下列附錄 B 以原始 sources 的 heading / Prompt 範圍掃描機械形成全篇 source map（包含未敘述的歷史原文、子節與候選），不表示每一句均已核證或採為規範。遇到 project-specific source 由相關 profile 接管；其 all requirement ledger 屬施工 Gate G01。若來源只見 assistant response 且缺用戶明示批准，保留 HIST/DERIVED。所有聲稱「已運行、已獨立驗證」需另具 receipt。

## 附錄 B｜來源完整性、機械區段清冊


### 01-_GDD.md

- SHA-256: `5034375edf204de3e8ff9e81945da79e4e1f878c608e97dfc919db910306a81b`
- 1900 lines / 185202 bytes

| 章節索引 | 原始位置 |
|---|---|
| 口牙爭霸｜完整遊戲設計文件（Game Design Document） | `01-_GDD.md:1` |
| 1. 封面卡與產品設計定位 | `01-_GDD.md:8` |
| 1.1 使用契約 | `01-_GDD.md:10` |
| 1.2 產品一頁規格 | `01-_GDD.md:23` |
| 1.3 設計支柱與刻意排除 | `01-_GDD.md:40` |
| 2. Inputs Manifest｜清點與定位證明 | `01-_GDD.md:49` |
| 2.1 需求主索引 | `01-_GDD.md:67` |
| 3. Authority Stack & RCA｜版本裁決、根因與最小磨合 | `01-_GDD.md:120` |
| 3.1 跨文件實質衝突清單與凍結裁決 | `01-_GDD.md:124` |
| 3.2 RCA（症狀 → 根因 → 證據；研究假說，不虛構 crash） | `01-_GDD.md:146` |
| 4. Web Research｜2026 Support Evidence | `01-_GDD.md:168` |
| 4.1 歷史支持登記與候選源索引 | `01-_GDD.md:189` |
| 5. Integrated Solution｜完整核心玩法藍圖 | `01-_GDD.md:198` |
| 5.1 頂層玩法合約 | `01-_GDD.md:200` |
| 5.2 內容世界、陣營、六勢力 | `01-_GDD.md:229` |
| 5.3 副官花色、初始軍團、策略偏好 | `01-_GDD.md:241` |
| 5.4 起手、階段策略 SPS（Stage-Based Strategy） | `01-_GDD.md:256` |
| 5.5 OSF｜副官技能融合與 BSCP 共享牌池 | `01-_GDD.md:271` |
| 5.6 戰場事件、決策窗口與 CHSS 連攜戰略 | `01-_GDD.md:311` |
| 5.7 戰場實體、任務、小隊自主與敵 AI | `01-_GDD.md:356` |
| 5.8 BMD｜每名士兵 HP + 動態士氣、三大支援鏈 | `01-_GDD.md:384` |
| 5.9 工事與英雄（BAS/HDU/BES） | `01-_GDD.md:428` |
| 5.10 COFE 因果機會與命運引擎 / 八飛輪 | `01-_GDD.md:438` |
| 5.11 搜打撤、戰役契約與持續性軍團（Persistent Organization） | `01-_GDD.md:459` |
| 5.12 CWE｜文明世界共築（首先本地） | `01-_GDD.md:480` |
| 5.13 BES／MCCS｜戰場視覺、角色、聲音品質 | `01-_GDD.md:488` |
| 5.14 FGTL｜熟悉化的 3 場景、操作與教學 | `01-_GDD.md:502` |
| 5.15 七系統域、依賴與最小引擎整合 | `01-_GDD.md:512` |
| 5.16 全局玩家視角規則試跑（非實際實機） | `01-_GDD.md:549` |
| 5.17 權威資料契約與可套用程式片段 | `01-_GDD.md:575` |
| 5.18 世界觀、內容量與長期產品設計（製作藍圖補缺） | `01-_GDD.md:786` |
| 5.19 工程、美術與生產規格 | `01-_GDD.md:1007` |
| tools/asset-generation/BUILD.md 命令示例（D14:15144–15202，W-T05/W-T06） | `01-_GDD.md:1099` |
| package-lock 完成、npm ci 後，用已鎖定的本地 CLI，而非 npx 臨時網路下載： | `01-_GDD.md:1102` |
| 校驗輸出後 runtime pack 只含 fox.glb，不含 raw/參考圖/生成腳本、Blender 本體 | `01-_GDD.md:1104` |
| 6. Implementation & Test｜工程落地計畫 | `01-_GDD.md:1145` |
| 6.1 工程計畫（不預設 repo 已存在） | `01-_GDD.md:1147` |
| 6.2 驗收 Gates（checkrun_contract，全部未實作故 NOT_RUN） | `01-_GDD.md:1164` |
| 6.3 Test Tracking List（包含附件最後 36 項原有 ID） | `01-_GDD.md:1183` |
| 6.5 工程變更、Codex 操作約束 | `01-_GDD.md:1384` |
| 7. Risk Register & CR_OPEN｜風險與釋出裁決 | `01-_GDD.md:1397` |
| 8. Machine-Readable Blocks｜機讀附錄 | `01-_GDD.md:1430` |
| machine_summary.json | `01-_GDD.md:1434` |
| change_plan.tsv | `01-_GDD.md:1636` |
| checkrun_contract.tsv | `01-_GDD.md:1658` |
| test_tracking.tsv | `01-_GDD.md:1679` |
| 8.5 來源索引及實作模板 | `01-_GDD.md:1780` |
| 8.6 可套用模板原文（候選，未執行產品測試） | `01-_GDD.md:1790` |
| TEMPLATE ONLY. Do not rename until owner approved private repository and immutable action pin. | `01-_GDD.md:1860` |
| Deliberately no remote uploads, package publishing, secrets, PR write, or release job. | `01-_GDD.md:1879` |
| Repository agent contract (candidate) | `01-_GDD.md:1885` |
| 8.7 本次交付核驗 | `01-_GDD.md:1898` |

### 02-_-.md

- SHA-256: `3a2d90fe0c514c9c61a3956376b658312a858031750f707e3ee6521203cf95be`
- 1948 lines / 171158 bytes

| 章節索引 | 原始位置 |
|---|---|
| 口牙爭霸｜核心玩法規格書（Core Gameplay Spec） | `02-_-.md:1` |
| 讀取及規範約定 | `02-_-.md:11` |
| 1. 封面裁決與產品範圍 | `02-_-.md:23` |
| 1.1 產品不是什麼 | `02-_-.md:25` |
| 1.2 完整產品目標、非目標及版本分層 | `02-_-.md:36` |
| 2. Inputs Manifest｜來源清點、定位與覆蓋原則 | `02-_-.md:50` |
| 2.1 全版本主張追溯（規格邊界，不保留已廢規則） | `02-_-.md:66` |
| 3. Authority Stack、版本裁決與 RCA | `02-_-.md:93` |
| 3.1 優先序 | `02-_-.md:95` |
| 3.2 RCA 根因樹（分析性推論，不冒充實際故障或事故） | `02-_-.md:114` |
| 4. Web Research｜2026 Support Evidence | `02-_-.md:133` |
| 5. Integrated Solution｜完整核心玩法藍圖 | `02-_-.md:198` |
| 5.1 頂層玩法合約 | `02-_-.md:200` |
| 5.2 內容世界、陣營、六勢力 | `02-_-.md:229` |
| 5.3 副官花色、初始軍團、策略偏好 | `02-_-.md:241` |
| 5.4 起手、階段策略 SPS（Stage-Based Strategy） | `02-_-.md:256` |
| 5.5 OSF｜副官技能融合與 BSCP 共享牌池 | `02-_-.md:271` |
| 5.6 戰場事件、決策窗口與 CHSS 連攜戰略 | `02-_-.md:311` |
| 5.7 戰場實體、任務、小隊自主與敵 AI | `02-_-.md:356` |
| 5.8 BMD｜每名士兵 HP + 動態士氣、三大支援鏈 | `02-_-.md:384` |
| 5.9 工事與英雄（BAS/HDU/BES） | `02-_-.md:428` |
| 5.10 COFE 因果機會與命運引擎 / 八飛輪 | `02-_-.md:438` |
| 5.11 搜打撤、戰役契約與持續性軍團（Persistent Organization） | `02-_-.md:459` |
| 5.12 CWE｜文明世界共築（首先本地） | `02-_-.md:480` |
| 5.13 BES／MCCS｜戰場視覺、角色、聲音品質 | `02-_-.md:488` |
| 5.14 FGTL｜熟悉化的 3 場景、操作與教學 | `02-_-.md:502` |
| 5.15 七系統域、依賴與最小引擎整合 | `02-_-.md:512` |
| 5.16 全局玩家視角規則試跑（非實際實機） | `02-_-.md:549` |
| 5.17 權威資料契約與可套用程式片段 | `02-_-.md:575` |
| 6. Implementation & Test｜工程落地計畫 | `02-_-.md:785` |
| 6.1 工程計畫（不預設 repo 已存在） | `02-_-.md:787` |
| 6.2 驗收 Gates（checkrun_contract，全部未實作故 NOT_RUN） | `02-_-.md:804` |
| 6.3 Test Tracking List（包含附件最後 36 項原有 ID） | `02-_-.md:823` |
| 6.4 Workflow、腳本、權限及 Required Checks | `02-_-.md:936` |
| .github/workflows/gcs.yml -- TEMPLATE, resolve exact approved SHA before use | `02-_-.md:941` |
| 6.5 工程變更、Codex 操作約束 | `02-_-.md:1020` |
| 7. Risk Register & CR_OPEN｜風險與釋出裁決 | `02-_-.md:1028` |
| 8. Machine-Readable Blocks｜機讀單檔附錄 | `02-_-.md:1060` |
| 8.1 machine_summary.json | `02-_-.md:1064` |
| 8.2 change_plan.tsv | `02-_-.md:1310` |
| 8.3 checkrun_contract.tsv | `02-_-.md:1340` |
| 8.4 原始對話區段完整索引（自動擷取，非語義覆蓋證明） | `02-_-.md:1359` |
| 8.5 規範原句定位核對（檔案引用格式） | `02-_-.md:1871` |
| 8.6 本次文件自檢與 CKRS 記錄（非遊戲測試） | `02-_-.md:1939` |

### 03-_-.md

- SHA-256: `b9b8472214a043018ce31d82121f2001b134d4841ed78c402c99dac797b21579`
- 17242 lines / 844953 bytes

| 輪次 | 區段定位（原文含 Prompt 與 Response） | 原始 Prompt 巡覽（首個非空非日期行） |
|---|---|---|
| 1 | `03-_-.md:9-777` (Prompt L12) | &#x20;你必須掛載使用「[$ckrs](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式+對應工具鏈，再執行以下研究任務。\ |
| 2 | `03-_-.md:778-1715` (Prompt L782) | \ |
| 3 | `03-_-.md:1716-2839` (Prompt L1720) | \ |
| 4 | `03-_-.md:2840-4084` (Prompt L2844) | \ |
| 5 | `03-_-.md:4085-5141` (Prompt L4089) | \ |
| 6 | `03-_-.md:5142-6288` (Prompt L5146) | \ |
| 7 | `03-_-.md:6289-7593` (Prompt L6294) | 任務目標： |
| 8 | `03-_-.md:7594-8737` (Prompt L7598) | \ |
| 9 | `03-_-.md:8738-10235` (Prompt L8742) | \ |
| 10 | `03-_-.md:10236-11484` (Prompt L10240) | \ |
| 11 | `03-_-.md:11485-13176` (Prompt L11489) | \\\ |
| 12 | `03-_-.md:13177-13690` (Prompt L13181) | \ |
| 13 | `03-_-.md:13691-14655` (Prompt L13695) | \ |
| 14 | `03-_-.md:14656-16021` (Prompt L14661) | 任務目標： 你必須整合前回合的「 鑑定、分析、評估、規劃 」，再進行以下項目的「研究分析 + 交叉比對 + 鑑定評估」： |
| 15 | `03-_-.md:16022-17242` (Prompt L16026) | \ |

### 04-_AI-_-.md

- SHA-256: `2ec84200695d7a6af4c5fbecfa017356d601fc1c1e2ff2b952d78b517b9e26b8`
- 2816 lines / 233844 bytes

| 章節索引 | 原始位置 |
|---|---|
| 口牙爭霸｜AI 遊戲製作藍圖 | `04-_AI-_-.md:1` |
| 0. 如何使用本藍圖 | `04-_AI-_-.md:13` |
| 1. Inputs Manifest｜清點與定位證明 | `04-_AI-_-.md:21` |
| 1.1 全輪次雙向追溯（A01） | `04-_AI-_-.md:35` |
| 2. Authority Stack｜權威堆疊、衝突解決 | `04-_AI-_-.md:57` |
| 3. RCA｜現況診斷（未聲稱發生實際 bug） | `04-_AI-_-.md:78` |
| 4. 2026 Support Evidence｜外部案例、反證與技術選型證據 | `04-_AI-_-.md:97` |
| 5. The Integrated Solution｜系統架構落點（D01–D12） | `04-_AI-_-.md:123` |
| 5.0 系統面板與時域契約 | `04-_AI-_-.md:125` |
| tools/asset-generation/BUILD.md 命令示例（D14:15144–15202，W-T05/W-T06） | `04-_AI-_-.md:755` |
| package-lock 完成、npm ci 後，用已鎖定的本地 CLI，而非 npx 臨時網路下載： | `04-_AI-_-.md:758` |
| 校驗輸出後 runtime pack 只含 fox.glb，不含 raw/參考圖/生成腳本、Blender 本體 | `04-_AI-_-.md:760` |
| Repository agent contract | `04-_AI-_-.md:823` |
| 僅審查/下載階段有網路；遊戲 runtime 無網路。 | `04-_AI-_-.md:869` |
| 上述命令失敗不能吞掉退出碼；gate 另外解析漏洞報告。 | `04-_AI-_-.md:873` |
| 6. Implementation & Test｜施工包、驗收與回歸 | `04-_AI-_-.md:1183` |
| 6.1 最小變更與工作順序 | `04-_AI-_-.md:1185` |
| 6.2 直接套用的 Bootstrap 配置（D13 / W-T01–09、OPS-E01–05） | `04-_AI-_-.md:1201` |
| 6.3 Gate 0–8｜唯一正式 stage gate | `04-_AI-_-.md:1317` |
| 6.4 Test Tracking List（最小回歸） | `04-_AI-_-.md:1335` |
| 6.5 門禁強化（OPS gate runner 的已知缺口） | `04-_AI-_-.md:1371` |
| include field in emitted receipt: | `04-_AI-_-.md:1420` |
| "regressionIndexSha256": sha(E / "regression-index.json") | `04-_AI-_-.md:1421` |
| 7. Risk Register & CR_OPEN | `04-_AI-_-.md:1426` |
| 8. Machine-Readable Blocks（唯一機器契約） | `04-_AI-_-.md:1449` |
| machine_summary.json | `04-_AI-_-.md:1453` |
| change_plan.tsv | `04-_AI-_-.md:1590` |
| checkrun_contract.tsv | `04-_AI-_-.md:1655` |
| 附錄 A｜完整來源定位索引與逆向覆蓋 | `04-_AI-_-.md:1673` |
| N01（P3歷史索引 L9–777） | `04-_AI-_-.md:1677` |
| N02（P3歷史索引 L778–1715） | `04-_AI-_-.md:1726` |
| N03（P3歷史索引 L1716–2839） | `04-_AI-_-.md:1793` |
| N04（P3歷史索引 L2840–4084） | `04-_AI-_-.md:1863` |
| N05（P3歷史索引 L4085–5141） | `04-_AI-_-.md:1939` |
| N06（P3歷史索引 L5142–6288） | `04-_AI-_-.md:2020` |
| N07（P3歷史索引 L6289–7593） | `04-_AI-_-.md:2103` |
| N08（P3歷史索引 L7594–8737） | `04-_AI-_-.md:2188` |
| N09（P3歷史索引 L8738–10235） | `04-_AI-_-.md:2262` |
| N10（P3歷史索引 L10236–11484） | `04-_AI-_-.md:2342` |
| N11（P3歷史索引 L11485–13176） | `04-_AI-_-.md:2423` |
| N12（P3歷史索引 L13177–13690） | `04-_AI-_-.md:2510` |
| N13（P3歷史索引 L13691–14655） | `04-_AI-_-.md:2567` |
| N14（P3歷史索引 L14656–16021） | `04-_AI-_-.md:2633` |
| N15（P3歷史索引 L16022–17241） | `04-_AI-_-.md:2734` |
| 附錄 B｜實際研究執行與自查收據 | `04-_AI-_-.md:2808` |

### 05-_GCS-.md

- SHA-256: `493cbcd8802fe40443ff47320f78eb8b2d214d101323903668ea62ea74c208ac`
- 7164 lines / 279191 bytes

| 輪次 | 區段定位（原文含 Prompt 與 Response） | 原始 Prompt 巡覽（首個非空非日期行） |
|---|---|---|
| 1 | `05-_GCS-.md:9-811` (Prompt L13) | \ |
| 2 | `05-_GCS-.md:812-1877` (Prompt L816) | \ |
| 3 | `05-_GCS-.md:1878-2787` (Prompt L1882) | \ |
| 4 | `05-_GCS-.md:2788-4034` (Prompt L2792) | \ |
| 5 | `05-_GCS-.md:4035-5546` (Prompt L4039) | \ |
| 6 | `05-_GCS-.md:5547-7164` (Prompt L5551) | \ |

### CNPGP_討論.md

- SHA-256: `42394dd946917f61d8bc3610444f743c9b5b8c7899a0a8f2a6f733ed5a5389c4`
- 7681 lines / 322046 bytes

| 輪次 | 區段定位（原文含 Prompt 與 Response） | 原始 Prompt 巡覽（首個非空非日期行） |
|---|---|---|
| 1 | `CNPGP_討論.md:9-854` (Prompt L13) | \ |
| 2 | `CNPGP_討論.md:855-2062` (Prompt L859) | \ |
| 3 | `CNPGP_討論.md:2063-3402` (Prompt L2067) | \ |
| 4 | `CNPGP_討論.md:3403-4637` (Prompt L3407) | \ |
| 5 | `CNPGP_討論.md:4638-6087` (Prompt L4642) | \ |
| 6 | `CNPGP_討論.md:6088-7681` (Prompt L6093) | 任務目標： |

所有區段均是原始文件定位索引；未宣稱逐行的每個語句均已讀回或裁決。

## 附錄 C｜CKRS 實際執行狀態及證據軸

- 實際載入 CKRS Research、Knowledge Search、Technical Investigation。CLI `version` 回 ckrs@0.5.0，plugin tree SHA-256 `b5a4a6a76879428db96eade135d549db1b48099142bd1b8b840dacc1594feecf`；`plugins` load_errors=[]。不借用 PA-ASES 身份。
- 已讀 normative-completeness / ARIS 方法（非安裝 ARIS runtime）；使用授權的 project_sources 與 upload，CKRS exact lexical 搜索（非冒稱 hybrid/QMD）。既有同工作區 query ledgers 加本輪 CNPGP 檢索共 6 個、1,096 hits（不是獨立文件數或全語義讀完），本輪重查 CNPGP=428 hits。
- Web Search / open 已執行：官方、GitHub、arXiv、研究出版、專欄與論壇。已確認 AES 原始 repo/open 不可讀；W02 GameEvoBench 原文摘要可讀；W03 原文不可用。既有 operator-fed intake 類別不升格，正式 r5 evidence-verify 回 **HOLD**，代表性 SECURITY/MULTIMODAL/JIT/AES claims 均 DEFERRED，來源獨立性與 semantic formal qualification 尚不足；沒有宣稱完成所有技術主張的雙獨立證據。
- Triggered challenge CAC-NATIVE-BYPASS：用《CNPGP_討論.md》原文「Native Direct 屬合作式約束」的真實 file hash + line 檢索，`evidence-challenge` 出 REVISED / COUNTEREXAMPLE_FOUND, tested_candidates=1。此僅證明歷史文件反例存在，不證明實際 AES host 行為。其餘高風險 provider、授權、game quality、benchmark 反證尚未跑 native experiments，保留 CR_OPEN。
- CKRS Outcome DAG：O0–O3 完成已知工作（corpus inventory, retrieval, outline, synthesis）；O4 semantic exact-set 與來源缺口 BLOCKED；O5 formal evidence BLOCKED；O6 部分 challenge 已執行但完整驗證 BLOCKED。不得將 O7/O8 正式關閉冒充完成。此 MD 是 LIMITED 候選交付。
- CKRS deterministic strict report-audit 已在五份 project_sources 的 scope 上跑，第一次未使用 explicit file locators 而失敗，定向補入 source map 並修正歷史別名後重跑 PASS（全部 4 requested dimensions、source filename coverage 5/5）。《CNPGP_討論.md》另以原始檔實際 line-count 驗證 6 個 Prompt ranges。此 audit 只能檢查定位、維度及形式，不能證明語義完整或所有要求已被裁決。
- JSON 7 blocks 成功 parse，兩段 Python AST 純語法解析通過，兩份 TSV 欄數一致；抽取 preflight template 隔離執行返回 exit 1（未配置 gameId），證明負向阻斷模板可運行；不是 G00 真正宿主測試。TypeScript、CI workflow、engine runtime、GPU/音畫和 production tests 仍未跑。
- Budget telemetry: ADVISORY，未有可信 host resource ledger，不報告未取得的成本/時間/token；不宣稱 native subagents/parallel worker 或真實 game playtest 已執行。
- 最後保持 **FAIL-CLOSED**；不改原始附件或已存在產品 repository，僅交付本 MD 候選方案。CR-01/03/06/07/09/13 是關鍵阻斷。
