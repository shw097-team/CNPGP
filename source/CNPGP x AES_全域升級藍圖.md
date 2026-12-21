# CNPGP × AES 全域升級藍圖
## 1. 封面卡｜Architecture Decision & Construction Blueprint

| 欄位 | 裁決 |
|---|---|
| 日期／版次 | 2026-12-21（Asia/Taipei）／Integration Blueprint 2026.12.21-candidate-r1 |
| 設計定位 | AI Code-Native Procedural Game Production Framework — AES-powered, Research-driven, Reuse-first, Full-Lifecycle |
| 工程產品基準 | CNPGP v0.1.0（AMBP r3）；AES v0.6.0（AMBP r7）；Compiler 0.3.5／FDE 0.1.1／CKRS 0.5.1（AES release lock） |
| 最終裁決 | **FAIL-CLOSED — 可施工候選設計，非正式釋出／非全能力已落地** |
| 研究狀態 | LIMITED；五個直接附件均 Found；repo 選定文件 Found；原始手寫 CNPGP 藍圖 bytes 未取得；外部主張雙獨立直接證據尚未逐條封閉 |
| 建議 | 保留核心與雙 LOOP、補 CAC-11 與 AES 薄契約，先以單一 Godot/Blender Hybrid 3D profile 生產原創可玩 DEMO，再以真實 E2E、獨立驗收與 SBB 證據升格；不重寫引擎、不新建通用調度器。 |
| 授權 | 本回合 Owner 委託的是藍圖撰寫及初步工具裁定；不等於批准實際安裝、付費、上架、任何 repo mutation、撤銷 HOLD 或改動歷史 release。 |

**核心結論（summary）：** CNPGP 的真正產品不是一個新的 3D 引擎，而是能將意圖、設計品質及可重建資產配方交給成熟引擎並自主遊玩、審查、修正、交付的遊戲領域生產層。AES 是唯一工程控制面；AES-CKRS 是唯一研究專責；AES-PA-ASES 是規格編譯、SBB、施工、Assure、Deliver 的責任面。所有新增工作應是遊戲領域薄投影及 Oracle，不重複實作通用能力。[U；N1 L2675–2855、L6307–6369、L7527–7583、L8895–8934；G1、G2、G3]

### 1.1 交付邊界與閱讀規則

本文件完整展開候選架構、工程契約、施工依賴、優先工具清冊、檢查項目及機器契約；附錄將既有 100 項工作與 60 項品質要求逐項映射，並保留先前工具清冊。所有本文件新 ID、閾值、路徑及程式碼皆 **PROPOSED**（Owner 已授權初步規劃，不是已編譯/採納規範）；舊正式識別碼不改名。文件內的 PASS 規則是將來的驗收條件，非本輪測試結果。未驗基礎不得接受；所有實作與安裝 NOT_RUN。對外來源為 SUPPORT，不得自升 normative。下文使用 [N# Lx–y]、[G# §/key]、[W#] 可定位至 §2/4；所有無相應證據的實測主張一律 UNVERIFIED。沒有將爬取日期當發布日期、stars 當採用證據、兩個鏡像當兩個來源。

## 2. Inputs Manifest｜輸入清單及定位證明

| ID／檔名或來源 | 角色 | 定位證明（直接讀取） | 狀態 |
|---|---|---|---|
| U 本頁對話 Owner 各回合＋本指令 §0–8 | Normative：明示目標、禁令、授權 | DuneCrawl vs Tooth and Tail；雙核心美術；全資產 CKRS/SBB；工具鏈；全生命週期；Grill Me；排除訪談的 PDQS；本輪 Fail-Closed | Found（當前上下文；歷史 assistant 全文以 N1 補足） |
| N1 CNPGP_升級_討論.md | Owner prompt Normative；歷史回答 Support/候選 | L1–10459，SHA256 70fa2f527cb7676d61145dce0a0c33b6a2232b8a85846c8c76e11812e9719189 | Found |
| N2 CNPGP 藍圖外部工具整合_討論.md | 同上 | L1–2591，SHA256 c0fa98f7403a6aa01629cf548e3e5b657a1de90c81af5a70eb8ef67cd055a28c | Found |
| N3 AES-CKRS_升級藍圖.md | Normative 候選／歷史證據 | L1–2594，SHA256 50f0bff1092c34b49df8e9b082472c48ec855fea457d59524e519dc19b4a37c1；§5、§6、附錄 D/E | Found |
| N4 AES-PA-ASES_升級藍圖.md | 同上 | L1–2629，SHA256 76febe1906e660ba9329ec63408a61a15f678a6ad4a18aa71fa347d2cc7b7eb9；§5.2–5.11、§6/7/8 | Found |
| N5 AES_全域藍圖.md | 同上 | L1–3934，SHA256 0f5f43f396ef3ff7cc7be8a3db29e28ca4483c80b3cc507f4015557855d8fdbd；§5/6/7、附錄 B–G | Found |
| G1 [CNPGP README](https://github.com/shw097-team/CNPGP/blob/main/README.md) | Normative as-is / release readback | blob 5bee222746c6ce7eb3ce2ded426e972424020eff；狀態向量、八 Skills、CLI、限制 | Found |
| G2 [AES README](https://github.com/shw097-team/AES/blob/main/README.md) | Normative as-is | blob 52696261534d18745f04f5737e18004a613662a4；v0.6.0、R2-P8、唯一控制面、freeze | Found |
| G3 [CNPGP Master Blueprint](https://github.com/shw097-team/CNPGP/blob/main/AMBP/MASTER-BLUEPRINT.md) | Normative 歷史施工索引（非原手稿） | blob 8c5fe7b7d779a3012a890182a4e95075f817e634；§1–5、A00–15/G00–09 | Found |
| G4 [CNPGP sources](https://github.com/shw097-team/CNPGP/blob/main/AMBP/sources.json) | Normative 編譯來源 | requirements R01–R21、附件清單、contracts | Found |
| G5 [CNPGP acceptance](https://github.com/shw097-team/CNPGP/blob/main/verification/ACCEPTANCE.md) | Support 執行證據摘要／規範門禁 | blob 40a72b56c0e6a30f04f5cb7847bd089cb2af26f5；G/F/NL/T、54+12 tests | Found |
| G6 [CAC](https://github.com/shw097-team/CNPGP/blob/main/contracts/cac/collaboration.json) | Normative 機器合約 | blob 2309a488917b42c4e657650f62630736fac1cbdb；controller、optionalStatus、authority | Found |
| G7 [CNPGP provider lock](https://github.com/shw097-team/CNPGP/blob/main/stack/toolchain.lock.json) | Normative as-is | blob b79760d9f6b8c5b6056bd3e29a4c11294fd5ba92；兩個 provider，formalAdmission=false | Found |
| G8 [AES lock](https://github.com/shw097-team/AES/blob/main/core/AES.lock.json) | Normative as-is | blob 99e9aaa4659c600e34ad21234e7a025f5259592e；components、caps、claim boundaries | Found |
| G9 [AES AMBP architecture](https://github.com/shw097-team/AES/blob/main/AMBP/blueprint/03-architecture-contracts.md) | Normative contract family（舊版文字） | blob 523aa58efbdd50cf52ac8c5940d273494f6f1f6a；§1–5 | Found |
| G10 [AES release 0.6.0](https://github.com/shw097-team/AES/blob/main/RELEASE-v0.6.0.md) | Normative promotion record | blob 70ec388fa4303554da79899cbcc6a29366dc8b14；同 DB seam、P8 candidate、限制 | Found |
| G11 [CNPGP AES seam](https://github.com/shw097-team/CNPGP/blob/main/aes-dogfood/AES-SEAM-FINDING.md) | Support 原始摘要 | blob ad01e806b5291b39621b3bf42134bd3f2a686ae3；GOAL_KEY_CONFLICT | Found |
| G12 [CNPGP session audit](https://github.com/shw097-team/CNPGP/blob/main/docs/SESSION-AUDIT-2026-12-21.md) | Support／範圍修正 | blob c6348aed3a753f54618946392da91271a37f374e；natural game dogfood 未觀測 | Found |
| G13 [CNPGP AMBP README](https://github.com/shw097-team/CNPGP/blob/main/AMBP/README.md) | Normative | blob dad692c7348fc6fbbbd05936d70376081e8b7fbe；sources 唯一編譯輸入 | Found |
| G14 [AES AMBP README](https://github.com/shw097-team/AES/blob/main/AMBP/README.md) | Normative 歷史索引 | blob 520fb1295498acc693af13459a94da49b125fbfa；47 REQ/50 DAG/76 AC | Found |
| G15 [CNPGP entry skill](https://github.com/shw097-team/CNPGP/blob/main/skills/cnpgp/SKILL.md) | Normative skill | blob d5a2ee036683c4a65f2eda52f65ff1a3f65afff3；preconditions、scope、negative/rollback | Found |
| M1 原始 CNPGP_藍圖.md（G4 SRC-BLUE 106148 bytes SHA256 2aca7e7e0d0d8afeb7d23bc61e4f217f0883905c64c0cd7561f190c247729ca0） | Normative 歷史原始 | G4 metadata、N2 引述；非當前五份附件 | MISSING 原始 bytes；不可以 G3 當同一檔 |
| M2 G4 SRC-MAIN/SRC-TALK/SRC-DISCUSS 三歷史源 | Normative 歷史 | sources.json 的附件 ID/bytes/hash | MISSING 本輪原始 bytes |
| M3 N3–5 引用的歷史 ZIP、原始 Owner 逐字檔與 raw local receipts | Normative/Support 依原角色 | N3 附錄 A–F、N4 附錄 A–D、N5 附錄 A–G | MISSING 本輪實物；已繼承其定位索引，不能宣稱原文複核 |
| M4 全 repo commit/tree 鎖定與執行重現 | Evidence | main metadata 可讀，逐 blob 讀取，未取得完整 tree/checkout；4 個 CNPGP 類 AES 四 PACK 路徑 404，不能以此推論無 compiler bundle | PARTIAL／UNVERIFIED |
| W 外部檢索 | Support | §4 source links、時間窗、獨立性 | Found 部分；formal direct U1 MISSING |

本回合所有直接附件合計 22,207 行；機械掃描全文行與 headings，人工定向深讀核心章節；並非每一段歷史回覆都已完成獨立語義原子核證。完整覆蓋的工程標準是每條 mandatory atom 有反向對應、衝突有 disposition；附錄索引補足後仍須 NRTV 獨立讀者驗證。G4 是原藍圖編譯 SSOT，不是原稿 bytes 之替代證明。兩 repo 皆 public、main，authenticated read-only connector 成功；不把 README 摘要當自己實跑。

### 2.1 原意演進及反向追蹤（findings）

| Trace | 原意／痛點／決策 | 原始位置 | 施工落點 |
|---|---|---|---|
| I01 | 風格路線由 2.5D 像素優先修正為 3D code-native 混合；像素也可 3D render-to-sprite | N1 L50–844 | §5.4/A08，保持多 profile |
| I02 | 類 DuneCrawl 固定俯視手繪 3D，且原創遊戲 demo E2E；非抄遊戲 | N1 L896–2269 | §5.4/5.8 |
| I03 | DuneCrawl＋Hades 雙核心，不單一 Shader；美感檢查、參考、技術、場景與遊玩 | N1 L2337–至後續 Prompt；L2970–3300 | §5.4/5.5 |
| I04 | AES×CNPGP 薄契約、最大內部複用、先 CKRS/SBB 對美術 | N1 L3923–5074；L6307–6369 | §5.1/5.3 |
| I05 | 全遊戲資產（含玩法/方法/流程）先研究及複用，不只美術 | N1 L5139–6621 | §5.3，附錄 A |
| I06 | 全生命週期工具鏈，舊版重複造輪子及落地不足 | N1 L6699–7925；N2 L776–1216、L1285–1972 | §5.6，附錄 B |
| I07 | 8 階段/20 域/100 任務；7 品質里程碑；不能以工具表宣稱 E2E | N1 L7992–9287 | §5.2/5.8、附錄 A |
| I08 | AES 方法論共享；Grill Me 只問關鍵原意；AI 自主五原則 | N1 L9332–9738 | §5.2 |
| I09 | 專業可發布 DEMO 要有不依訪談的品質規範；完整而非占位原型 | N1 L9738–10232 | §5.5、附錄 C |
| I10 | CNPGP eight skills / AAF / OBS / dual LOOP；保留引擎泛用性 | G1、G3 §1–5、G4 R01–21；N2 L2269–2575 | §5.1/5.7 |
| I11 | OIRP AIKD、CEE、SBB、RCA maturity；保留 45 REQ/32 drift、原始 baseline、no alternate scheduler | N3 §5、附錄 D/E；N4 §5/§6；N5 §5、附錄 B–F | §5.1/5.3/§7，外部依賴而非複製 |
| I12 | 過早選型或只收錄不安裝；CAC-11 既存，不能重造入口 | N2 L833–1190、L1734–1900 | §5.3/5.6 |
| I13 | 源缺、雙來源、無推測、一次性交付 | U §0–8 | §2/4/7/8 |

## 3. Authority Stack & RCA｜權威堆疊、根因樹（root_cause）

優先序：最新 Owner 明示有效 scope > 既有效 Owner CR/版本化授權 > 現行 AMBP/OpenSpec 雜湊鎖定的需求與契約 > 既有 repository 實作/已驗收證據（描述 as-is、不自行修改規範）> 上傳藍圖候選及歷史 assistant 提案 > 外部 SUPPORT。任何 scope 內授權不得擴展到他 repo／支付／外部公開；新舊不一致先建立 CR，不靜默覆蓋。AES CKRS / PA 產品 release/promotion 是獨立權面，CNPGP 不能 self-sign。G10 比 G9/G14 舊版表頭更新；G6 舊 pin 與 G8 不同，必須 compatibility migration，不准假定成功。N5 附錄明確 CEE 僅 DESCRIPTIVE_ONLY、不復活已撤回比較優勢；任何本案高效率宣稱須實測，CEE 只描述絕對結果。

| 症狀 | 根因／證據（區分 observed 與 inference） | 修補及反證測試 |
|---|---|---|
| 工具清冊多但未真實安裝/調用 | OBSERVED G7 只有本地 engine 與 Edge；Edge digest 全 0；N2 L1684–1900 七缺口 | CAC-11 擴充 registry/mapping + per-provider qualification；missing lock/digest/actual smoke 拒 |
| 舊 pin 不能承接最新 AES | OBSERVED G6 0.5.0/r6 vs G8 0.6.0/r7；Compiler G13 0.3.4 vs G8 0.3.5 | 可逆 migration、pin/version/tree/bundle exact readback、舊版 cohort 回歸；禁止直接改 version string |
| 此次 CKRS 同版本不同樹 | OBSERVED CKRS CLI version tree 60640f485377a0c84a3b75b299355099fb422f5efd62c13481116de440955434 vs AES lock dd09fa9781ac95799029e62146067bb0e8102e2dee8d8f1c565732ac5446c204 | 只准研究候選；檢查官方 release ZIP、manifest member diff、provenance，獨立授權後重綁；不能僅比較 SemVer |
| SBB/OIRP/AIKD 期待全面落地但實際未 configured | OBSERVED G6 optionalStatus；G2/G8 R2-P8 PLANNED | 共用 PA capability，先 stage0/1 shadow 記錄及 advisory；必要准入缺則停止，不造 CNPGP 替代 SBB |
| GOAL_KEY_CONFLICT，Missions row 遺漏 | OBSERVED G11 plan import 後 round init exit2；同 DB bootstrap seam；G10 宣稱 additive 修正，但未在 CNPGP 版本組合重跑 | 不直接修改 AES；以新 pin 做同 DB 正向/跨 mission 負向/restart，失敗仍 B5/CR-16；歷史 split DB 只 local workaround |
| 自我硬化被誤認完整遊戲 DOGFOOD | OBSERVED G12：iteration4 為 internal hardening；5/5 工程 loop 非遊戲生產；自然 game incident 未見 | 真遊戲 blocked task 才起 LOOP B；fixture/NATURAL_SELF_HARDENING/NATURAL_GAME 分欄；未出現則 NOT_OBSERVED |
| checkpoint/journal 不綁完整身份 | OBSERVED G4 R21、G5 NL02/06/09：歷史實際缺陷已有局部修補 | 全 digest、old bundle、checkpoint_ref、canonical ID、counter、path、fresh grant、holdout、rollback 前驗；不得回退 |
| 遊戲可玩而美感/手感不足 | OBSERVED G5 G05/T24/T38 PARTIAL/NOT_RUN；W1/W2/W3 研究反例；推論：缺對目標 build 的 profile/oracle | AD-VQA＋PDQS＋影片／真輸入；評分不能蓋硬缺失；非人評不得冒稱人類喜歡 |
| 3D 能力缺口 | OBSERVED G5 G02 無 rig/LOD、G03 無 camera/tick GPU、G06 browser only | Godot profile、Blender recipe、GLB 及渲染證據；保留 SVG/web，不遷移兩參考遊戲 |
| 外部資產不可追溯／授權漂移 | 既有 G4 R05/R19、N1 L6234–6271 要求；未觀察到實際侵權，為風險 | 每 asset rights record/hash/derivation/credit、offline distribution smoke；無授權封鎖 |
| 研究與驗收同個 maker、自行給高分 | N3 §5/§6、G9 §4.3、W1/W2 反證；本項為設計風險非已證實缺陷 | fresh verifier、凍結 oracle/set 與 raw、baseline comparison、上下文隔離、缺證據不計 PASS |
| 一句話導出過度範圍/玩法斷裂 | N1 L8784–8863、L9593–9721（候選設計缺口） | OIRP 原意＋有限 Grill Me，canonical decision trace、核心 loop、非目標、vertical slice gate |
| 過度工程化重複控制面 | G6 authority.duplicateScheduler=false；N4 §5、N5 §5，W3 體驗反例 | native-first、唯一 active Plan/Main/Effect，CNPGP 僅領域工件；試驗新工具不得自行執行額外全域 loop |
| 對 public package release 等同 formal | G1/G2/G5/G8/G10：明顯分離；G6 publicReleaseAuthorized=false 是此候選權限非歷史 release 選擇 | 保留 Owner release 歷史，未授權本案上架；J5/host/protected CI/license 獨立 gates |

## 4. 2026 Web Research｜SUPPORT 證據、反證、選型比較（comparison）

窗口：2026-11-01 至 2026-12-21；穩定技術官方文件允許較早但另列歷史基線。以 Web search 實際檢索 GitHub、arXiv、Godot、Valve、OpenSSF、Wharton、獨立部落格、Reddit。下表為 platform extracted text，**OPERATOR_FED_NOT_DIRECT_FETCH**；不是 CKRS U1 direct transport、正式雙獨立驗證或成熟社群共識。源內日期與發布日期取實際結果，未標日期＝不明；不能證明近兩月所有熱門工具，也不能保證零試錯。

| ID | 來源／定位 | 證據內容（自行概括） | 反證或獨立交叉對照 |
|---|---|---|---|
| W1 | [GameAtlas, arXiv:2611.36351](https://arxiv.org/abs/2611.36351)，2026-11-26，Abstract | 91 個分階段視覺/空間可執行任務，最高模型仍有顯著缺口 | W2 不同研究團隊；不能將單項獨立成功等同完整成品 |
| W2 | [3D GameDev Arena, arXiv:2611.24073](https://arxiv.org/abs/2611.24073)，2026-11-18，Abstract | 108 個 browser game、14 genres；功能、AI 遊玩、盲人類偏好三種證據；長流程代價非常高 | W1、W3：分階段驗收 + 真遊玩，功能不等於偏好 |
| W3 | [Wharton Generative AI Labs, Pre-Obsoleted Report 1](https://gail.wharton.upenn.edu/research-and-insights/pre-obsoleted-report-1/)，12 月近兩週搜尋結果；What Worked, and What Expired | 單一 orchestrator 優於模擬 studio 的整合困難；原生 CLI 取代自建 bridge；搜尋資產太慢曾轉生成；遊戲通 checklist 仍不夠有趣 | W1/W2；此一案例不是普遍性能基準。反對每資產無限三輪或永遠優先網搜 |
| W4 | [htdt/godogen README](https://github.com/htdt/godogen/blob/master/README.md)，近期爬取，日期未確定；Two skills | 現版本定位 engine-guide、asset-gen；不代替計畫及完成裁決 | W3 類方法論；W9 實務例；沒有精確 commit/獨立 Godogen 基準，選型候選 |
| W5 | [Godot4-Addons/godot-agent-kit](https://github.com/Godot4-Addons/godot-agent-kit)，近期爬取；play-testing、MCP | editor/runtime、輸入、截圖、狀態與 errors 能力宣告 | W9 有 CLI-only 路線，證明 bridge 非必需；需隔離/真輸入負測，未證明此 kit 可靠性 |
| W6 | [OpenDCAI/GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A)，當前 README/Quick Start；搜尋快照 1.9k stars（不是近期增長） | 有多引擎資產、動作、音訊、VFX pipeline；例子用外部模型與資產 | W4/W3 皆有替代資產路線；模型/GPU/API/license 差異，不能直接裝全套 |
| W7 | [Godot stable CLI documentation](https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html) §Exporting / Running a script；穩定基線 | headless import/export 需匹配 editor 與 export template/preset | W8 獨立測試教學、W9 社群案例；正式 build 需 GPU/真遊玩另測 |
| W8 | [Open Red Software：GUT/GdUnit4 CLI](https://www.openredsoftware.com/blog/run-godot-unit-tests-command-line/)，近一月；版本/測試實例；[GUT 官方 repo](https://github.com/bitwes/Gut) | 報告匹配 Godot 4.7.x 的 GUT 9.7.1、Godot 4.7.2 乾淨容器測試（作者聲明）；只選一個框架 | 日期/版本由 release bytes 確認，非本輪實測；GUT 單元測試不代表真輸入 |
| W9 | [2026-11-27 社群實務](https://www.reddit.com/r/aigamedev/comments/1y713r7/my_full_ai_godot_workflow_gdd_art_bible/)；檢索時 +189 votes；[2026-12-01 template](https://www.reddit.com/r/aigamedev/comments/1y9qg2i/opensource_godot_ai_agents/) +1 vote | Git/GDD/Art Bible/GDScript/Blender headless/遊玩循環；前者表示不用 MCP，後者未曾 ship game | W3 與 W7；不同作者；僅自述，不能把投票數當品質證明 |
| W10 | [Khronos Blender glTF converter](https://github.com/KhronosGroup/glTF-Tutorials/blob/main/BlenderGltfConverter/README.md)，Script usage；[Blender CLI 官方指引](https://docs.blender.org/manual/en/latest/advanced/command_line/arguments.html)（前者明確連結） | 由 Blender CLI 執行 Python 及匯出 glTF 的可重用做法 | W9 獨立實務；W7 支援 script/export；mesh 語義/視覺品質並非 glTF 格式通過即完成 |
| W11 | [Steam demos](https://partner.steamgames.com/doc/store/application/demos) §quality/technical config/release checklist/separate store page；[Content Survey](https://partner.steamgames.com/doc/gettingstarted/contentsurvey?language=english) §AI content | 小而高品質核心玩法、demo app ID、depot/build、review，獨立 demo 頁有 trailer＋至少 5 screenshots；揭露出貨 AI 內容（含 pre/live-generated 不同義務） | W3 獨立產品品質觀察；Valve 規則只有 Valve 為權威，翻譯鏡像非獨立；不能推出統一 85 分標準 |
| W12 | [Matt Pocock skills](https://github.com/mattpocock/skills) grill-me/grilling、[ask-matt](https://github.com/mattpocock/skills/blob/main/skills/engineering/ask-matt/SKILL.md) | 原作者用訪談釐清決策；技術事實由 agent 查；grill-with-docs 留文檔 | W9 不同作者限制問題數；N4 OIRP 而非整套 Matt workflow 取代 AES；版本/license 暫待 pin |
| W13 | [GitHub artifact attestations](https://docs.github.com/en/actions/concepts/security/artifact-attestations)；[pull_request_target security](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target) | provenance 可綁 repo/workflow/commit/event；高風險 trigger 限制 secrets/token | [OpenSSF Scorecard](https://securityscorecards.dev/) W14；簽章來源可信度不等於玩法品質 |
| W14 | [OpenSSF 2026-12-09 SLSA 遷移](https://openssf.org/blog/2026/12/09/the-next-chapter-what-comes-after-slsa-github-generator-and-slsa-verifier/?hsLang=en)；[SLSA 2026-11-02 原文](https://slsa.dev/blog/2026/11/slsa-tooling-next-chapter) | legacy slsa-github-generator/verifier 已走向 deprecation，優先新工具或 GitHub attestations | 同篇轉載不算兩源；W13 獨立 GitHub 文檔支持 provenance，遷移事實單一 upstream，UNVERIFIED formal |
| W15 | [DuneCrawl developer](https://www.alientrap.com/games/dunecrawl/)，團隊 credit/2D animator/art director | 原作品是視覺參照，並未披露所有投影/Shader 實作 | N1 參考分析可支援美術目標，而非真實內部引擎斷言；Hades 細節/實作需另取官方製作材料 |

### 4.1 主張證據契約（evidence）

| Claim | 交叉核證、限制 | disposition |
|---|---|---|
| C01 保留 code-native 3D 幾何＋相機＋2D 視覺混合比逐格像素適合主 demo | N1 比較；W7/W10/W9 支援可 script 化；未測同一需求 A/B 產量 | RECOMMENDED；相對工時 UNVERIFIED |
| C02 原生 Godot＋Blender 是最短工程候選 | W7/W10/W9/W8 不同來源；Godot agent kit 額外風險，先 CLI | SELECTED_CANDIDATE；精確效益/相容性 UNVERIFIED |
| C03 AI E2E 不等於可發布品質 | W1/W2/W3 不同公開來源，反證一致 | SUPPORT_CONVERGENT（直接 provenance/semantic formal 尚不足） |
| C04 Godogen/kit 可降低工作量 | W4/W5 個別專案主張；W9 提供無 bridge 反例 | SELECTED_CANDIDATE；單工具專屬第二來源及實際效果 MISSING |
| C05 SBB 深研逐 asset 最省 | N1 R0–3；W3 反證搜尋過慢，W2 長流程成本 | 全域決策 MUST（Owner 方向），深度分層；效率優勢不可證 |
| C06 Steam PDQS 絕對門檻 | W11 Valve 官方權威＋W3/W2 品質反例 | Valve checklist 支援；PDQS 85/75/80 為內部提案非業界共識 |
| C07 Protected provenance/least privilege | W13/W14 不同組織；N5 安全候選 | 採用工程控制；尚無 required check/attestation |
| C08 新近熱門高成熟工具 | 無近 60 日逐工具 stars/dl/issue 可靠時間序列；W9 votes 單例 | MISSING；不宣熱門排名 |
| C09 AI 評審可取代人類喜好 | W1/W2/W3 指向不足，不可由 benchmark 推論人群喜愛 | REJECT 宣稱；技術/美術規範可自動審查，真玩家偏好另列 NOT_RUN |
| C10 AES 既有 R2 能支援同 DB CNPGP | G10 release 宣告 vs G11 既有實際失敗；版本差異未重跑 | UNVERIFIED，CR-03 |

每個新採用技術的工程 claim 必須在實施 M1 制作 claim ledger：claim_id、精確版本、兩不同 upstream、來源品質、hash＋locator、semantic_alignment 原文短引、反查具體問題及候選、scope/TTL。不接受兩個翻譯頁、作者 repo＋作者官網、同文轉載為兩來源；若規範機構本身是唯一權威，同時記外部獨立實踐為支援、不偽造第二規範。對目前 W1–W15 沒有逐條 CKRS direct verification receipts，因此正式 VERIFIED 仍為零；工具選型可初步裁決，不能進 formal Active。

## 5. The Integrated Solution｜完整整合藍圖（recommendation）

### 5.1 架構落點：雙核心、唯一控制面、八 Skills additive

```mermaid
flowchart TD
 U[Owner intent + authority] --> A[AES native Goal / Plan / Grants / Effects]
 A --> P[PA-ASES OIRP / Compiler / FDE]
 P --> C[CNPGP game-neutral domain]
 C --> D[Game GDD / domain decisions / A00-A15]
 D --> S[CKRS research request + SBB acquisition decision]
 S --> P
 P --> B[AMBP four PACK / OpenSpec / exact cases]
 B --> C
 C --> R[AAF-CN recipes + profile providers]
 R --> G[Godot native hybrid or retained Web]
 G --> Q[Asset + Game Observatory / AD-VQA / PDQS]
 Q --> H[PA Assure independently evaluates same digest]
 H -->|B0/B1 game fix| C
 H -->|B2/B3 confirmed| E[CNPGP governed LOOP B]
 E --> A
 H -->|accepted| F[PA Deliver / install / LKG / release candidate]
 F --> U
```

不重構基座，維持 CNPGP core 無特定遊戲、同 digest 跨 profile；新增 Godot adapter、原創 recipes、art & quality profile。AES 四接面：① intent—OIRP/AIKD 建 adopted atoms → domain GDD；② acquisition—CKRS handoff → PA SBB Decision；③ execution—AES grant/fence → PA Execute → domain provider；④ assurance/delivery—domain raw/oracle → PA Assure/Deliver → AES binding/acceptance。AES 的 active Plan/Goal/ledger/retry/lease/round/effect 一套，CKRS run 唯一 research evidence，PA subordinate receipt 不決策；CNPGP domain state 不當新調度器。保留 G4 R01–21、A00–15、CAC-01–12、E01–12、G00–09、F01–12、NL01–15、T01–40，新增案例不得覆寫舊 oracle。N4/N5 既有 OIRP/AIKD/CEE/SBB/RCA/P8 工程不搬到 CNPGP。原始上游 freeze；AES 系列以 G2/G8 集中交付。所有 45 AIKD req/32 drift、AES REQ 001–047/AC01–76 是外部依賴，不在 CNPGP 重編或重新裁決；適用性映射於 integration lock，獨立成果驗收以 AES 原驗收為準。[N3 §5/附錄D/E；N4 §5；N5 §5/附錄B–F；G2/G4/G8/G9]

| 現有 Skill | 保留能力；最小新增領域投影 | 事件輸入/輸出 |
|---|---|---|
| cnpgp | CAC admission / discover；pin compatibility / profile routing | goal + tool identity → preflight/deny |
| cnpgp-game-design | 原意、D0–D4；Grill Me 方法、delegated design、MDA、design quality | intent atoms → GDD/DesignDecision |
| cnpgp-ambp-domain | A00–15、真 compiler；新增生命週期/PDQS trace | sources → four PACK + exact cases |
| cnpgp-procedural-assets | AAF-CN seed/cache；外部合法資源 receipt、3D recipe/import/variant | AssetSpec/SBB ref → source/digest/GLB/etc |
| cnpgp-game-runtime | 狀態/replay/save；Godot runtime adapter，保留 web | input trace → build/state/replay/export |
| cnpgp-experience | art/audio/UX；雙 profile、AD-VQA rubric | art bible/golden → quality findings |
| cnpgp-observatory-qa | 真 input/observations/exact set；native screen/audio/gameplay, PDQS | immutable build → oracle reports |
| cnpgp-evolution | B0–B6/evolution；reuse/verified experience 等回收 | blocker/RCA/fresh receipts → candidate or HOLD |

**A00–A15** 對應：A00 authority/rights/coverage；A01 OIRP/decision ledger；A02 product/audience/scope；A03 GDD；A04 rules/core loops；A05 world/levels/content；A06 AI/simulation/economy；A07 UX/FTUE/accessibility；A08 art/audio/VFX；A09 AAF recipe/provider; A10 engine/runtime/profile；A11 PDQS/AD-VQA；A12 Oracle/exact cases；A13 plan/work packages/grants；A14 package/store/rights；A15 evidence/evolution。PACK01 A00–02，PACK02 A03–08/A11，PACK03 A09–10，PACK04 A11–15；現有 Compiler 產物從 G4 sources.json versioned revise/recompile，不手改 bundle。來源缺、拒絕、撤回保留。新 ID 建議 CNPGP-R22..R32，對應下表；生成 Case ID 必須去重並由 compiler 決定版本化命名。

| Req 候選 | 義務 | Gate |
|---|---|---|
| R22 | 最新 AES versioned compatibility/strict same DB | G00/G07 |
| R23 | OIRP + autonomous design delegated intent trace | G01 |
| R24 | all work packages reuse-first SBB decision, maturity & scope | G00/G02 |
| R25 | Godot Hybrid profile + adapter, old games unchanged | G02–06 |
| R26 | dual art + AD-VQA seven layers | G02/G03/G05 |
| R27 | 100 work items exact applicable mapping | G01/G07 |
| R28 | PDQS 60 criteria +15 HG release gating | G05–07/G09 |
| R29 | provider qualification lock and supply chain | G00/G09 |
| R30 | real native journey/performance/store build evidence | G03–07/G09 |
| R31 | loop B + natural game/holdout classification | G08 |
| R32 | independent review/required check/provenance/rights | G07/G09 |

### 5.2 設計規劃方法論與一句話到完整 DEMO

不新增 BMAD/Spec/Claude harness 為 controller。沿用 AES SDD/AMBP、Goal/Plan/contract/evidence/fail-closed，TDD（純邏輯及可測不變量）、BDD（玩家行為公開驗收）、property/metamorphic（seed/經濟/save/碰撞/replay）、RCA（排他因果）、JIT（研究/計畫按需展開）；加入專業遊戲 MDA、design pillars、core loop、graybox、vertical slice、gameplay-first playtest、art-direction-driven、data-driven content、quality-target-driven、polish/feature freeze。先凍結驗收再施工，視覺探索不強迫全 TDD；每次更動重跑受影響 case 及完整發行路徑。[N1 L9412–9542；N4 §5；W1–3/W12]

**Grill Me × OIRP**：首輪只問 3–5 個最高資訊價值問題，十類池（幻想/感受/不可失特色/參考/排除/視覺/單協競/產品目標/限制/自主授權）；本輪藍圖任務不再問已知偏好。只有 Owner 未交付而且不可逆偏好或授權必須澄清時阻斷；有既有答案則讀取，不覆問。專業事實、數值、引擎、架構、QA、asset format、可逆設計由 AI 承擔。OIRP 以 stable atom ID、source/locator/hash、authority、category、status、supersedes、scope、REQ/Case 反向追溯；OWNER_DIRECT/CONFIRMED 不可降級成 default；AI_DELEGATED/RESEARCH_DERIVED/DOMAIN_DEFAULT/NOT_APPLICABLE/CONFLICTED/BLOCKED 分開，決策狀態投影不另建 DB。對高風險真支出、對外發布、IP 等無授權 HOLD。GDD 包含 audience、target fantasy、pillars、mechanics/inputs、win/loss、core loop/feedback、economy/pacing、content budget、camera/art/audio/UX、platform/hardware、scope & non-goals、acceptance、rights。五原則：Feasibility（提供可用資源與預算）；Coherence（規則一致）；Complementarity（機制互相增益）；Closed Loop（行為→結果→回饋→下一步）；Reinforcing Loops（不同循環正向強化，有限制/消耗/風險防數值失控）。益智、敘事不強制經濟成長；測空循環、唯一最優策略、雪崩、卡關及不可理解回饋。[N1 L9593–9721；N4 L156–233；W12]

| 全生命期里程碑 | 输入→輸出 | 最低接受（新 gate 只是 G00–09 projection） |
|---|---|---|
| L0 concept/authority | 一句話、歷史資料 → intent、decision scope、references、budget | G00/G01 source closure、conflict disposition |
| L1 preproduction | GDD、research、SBB、art bible/PDQS、AMBP | G01 exact requirements+case mapping；scope freeze |
| L2 graybox | 玩法 skeleton、移動、規則、可完成核心 loop | G04 真遊玩、勝敗/重試、無主路徑卡死 |
| L3 vertical slice | 代表性場景/敵人/角/動作/介面/音訊 | G02–06 golden acceptance，未達不批量生產 |
| L4 production & integration | 批次資產、玩法、關卡、存檔/UX | G02–06 所需內容完整、性能與風格一致 |
| L5 QA & polish | frozen candidate、raw journey/PDQS、安全、負測 | G07 exact set、HG 全過、質量門檻、缺陷關閉 |
| L6 delivery & evolution | reproducible export、install、store kit、LKG、manifest | G09 delivery pass/authorized release separate；G08 evidence + holdout |

八宏觀階段／20 域／100 工作見附錄 A（不固定 100 個 agent/steps：依實際計畫分包、每個 ID 必須 EXISTS/NOT_APPLICABLE with reason/FAIL；不可空白）。每包先 acquisition decision，再 AES grant，最後 domain Oracle。Missing 兩域為審美/趣味與發布外權面，不能用「18/20」設計覆蓋率冒充實測成功。[N1 L8136–8543、L8764–8784]

### 5.3 全域 CKRS × SBB：Research-before-design，Reuse-before-build

全資產＝設計 Patterns、玩法模型、數值系統、腳本、模組、UI、場景、3D/2D、動畫、VFX、音訊、技術工具、測試、案例/Oracle、文案、發布素材、流程、修補、經驗。每個生產 work package 都要有有效 acquisition decision ref（Reuse、Adapt、Build Delta、Defer、Reject）；已核准的 asset family/variant 可共享同 decision 的 scope/hash，不能將義務擴展為每個像素三輪。選擇順序：①本任務已核准資產/decision；②CNPGP verified experience/recipe；③AES 已准入輪子/引擎原生；④已核准可改外部資源；⑤新合法外部 provider；⑥adapt 最小差量；⑦必要原創 build。Build 不是低品質替代，需說明無合格替代或創意差異化。研究 R0 查 reusable receipt；R1 內檢＋定向外搜；R2 新系統／資產家族做 discovery→比較深讀→反證；R3 引擎或重大架構，跨域多輪且量化比較。CKRS 原生 JIT 負責 gap/research/challenge，不另建 orchestration；AES 預算；FDE-SBB 唯一准入。最新、熱度、成熟度分離：近 30/60 日 release/issue/PR、使用案例、下載/增長、security、license，無數據＝null。比較 25 功能原意/20成熟度/15整合/15全生命成本/10可維護/5近期/5社群/5退出；先 rights/pin/scope/security/compat/smoke/rollback 等硬門檻，後評分。記 search cost vs acquisition and rework cost，按 R0–3 停止差量。禁止自建 SBB replacement。[N1 L5900–5962、L6195–6250；N4 §5.4；N5 §5.3；W3]

SBB **maturity** Stage0 契約/聲明，Stage1 isolated pilot，Stage2 advisory，Stage3 protected enforcement；與 **technology status** Named→Selected→Qualified→Active 分開；CNPGP L1研究/L2選型/L3契約/L4真調用/L5真生產接受只作映射，不另生命周期。當前 G6 SBB NOT_CONFIGURED、G8 P8 PLANNED；故 local candidate shadow decision 只輸出候選，不得假裝 SBB gate 已執行。無正式 SBB 授權的 provider 不進 production formal Active。可以在明確 candidate scope 為最小 demo 試驗，必帶 TEST_ENV_ONLY、隔離、不能發布。

最小 Provider 交接新增 field：capability_id、domain、profile、asset_family、requirement_ref、decision_ref、research_request/handoff digest、provider_id、manifest identity、version/commit/content hash、platform、dependencies、license/source/rights、invocation argv/schema、IO/resolved writable paths、expected case IDs、raw evidence、rollback/LKG、freshness、qualified/activation receipt。原 lock fields 保留，schemaDigest 要求真正 digest 而非目錄字串；原 Edge 零 hash 只 legacy local。Provider identity binds exact binary/zip/source, no mutable latest. skill-only 來源可摘取有授權的方法，無需任意執行上游 hooks、solver。外部取得策略要與 Agent production assets contract 一體。

```yaml
# candidate projection, not existing AES API
kind: CNPGP_GAME_WORK_PACKAGE
schema_version: 1
req_id: GAME-REQ-042
lifecycle_ids: ["042", "072"]
asset_family: enemy_navigation
profile: godot-hybrid-3d
needs:
  capability: navigation.behavior
  editable_source: true
  distributable: true
acquisition:
  depth: R2
  decision_ref: null
  state: HOLD
  research_handoff_digest: null
authority:
  aes_grant_ref: null
  plan_revision_digest: null
  write_scope: ["games/original-demo/"]
acceptance:
  cases: ["GAME-042-NAV", "GAME-072-JOURNEY"]
  required_oracles: [technical, gameplay, integration]
  failure_disposition: BLOCKED
```

Acquisition record MUST include idempotent input capability/profile/version/hash, internal reuse result, actual queries/locators, selected and rejected candidates, independent source cluster, decision reason, rights and grant refs. expiry/revocation/tool update invalidates downstream derived caches/renders; pinned old LKG preserved; no network during runtime/export.

### 5.4 雙核心美術｜Stylized Illustrative 2D/3D Hybrid Game Art

業界常見上位詞 Stylized 3D Game Art、NPR（Non-Photorealistic Rendering）、Hand-painted Stylized Art、Illustrative Rendering、Toon/Cel Shading、Isometric/Orthographic/Fixed-view（攝影機）；Billboard/Sprite-in-3D/Projection/Decal（技術手法），不能把所有視覺稱為 cel-shading 或假定真正等角。CNPGP 建議標準名稱為自家 **Stylized Illustrative Hybrid 2D/3D**，非正式 ISO 風格標準。DuneCrawl-style 原創參考重視平面圖像表達、構圖及 3D 場景；Hades-style 參考重視有方向性的光影、剪影、張力與動態構圖。不是對其模型、角色、台詞、關卡、音樂、源碼進行擷取或複製；W15 credit 不證明內部實作。Tooth and Tail 像素風可用 3D→sprite/bake，不必逐格手造；本次只優先示碼可編輯的 Hybrid 3D，不廢 pixel/Web。[N1 L213–327、L406–602、L2359–2507、L2798–2855；W10/W15]

| Profile | 相機/造型/材質/表達 | Scope |
|---|---|---|
| Painted Frontier（原創） | 固定 azimuth/pitch 的正交或低 FOV 相機，造型偏誇張與大色塊；地面/巨型移動物件用 simple mesh，投影紋理、decal 與看向固定角度的植物/小物 sprite | DuneCrawl 類型只取技術方向 |
| Inked Myth（原創） | 固定斜俯視＋高對比材質與動態 VFX；骨架角色、空間遮擋與方向光；可用 2D portrait/UI 與插畫元素 | Hades I–II 類型只取風格語法 |
| Shared skeleton | 兩套共享 geometry/UV/rig/animation/export/replay 標準；分開 palette/camera/outline/material/light/effect presets | 同一 recipe 多風格輸出，不疊加兩作品外觀 |
| Pixel optional | 3D 多角度 bake→pixel sprite atlas／palette/dither/animation; 獨立 Profile | Tooth and Tail 類型研究，不預設首版 |

參考研究矩陣：DuneCrawl（fixed perspective / 2D3D integration）、Hades I/II（視覺分層、戰鬥回饋）、Ravenswatch（漫畫式戰鬥可讀性）、Curse of the Dead Gods（模組場景與光照）、DREDGE（載具探索）、Sable（NPR材質）、The Ascent（複雜遮擋與場景，非首版優先）、Tunic（俯視可讀性）、Death's Door（幾何剪影）、Bastion/Transistor（插畫構圖與可讀性）、The Wild at Heart（2D/3D 層次）、Cult of the Lamb（角色/環境對比）、Hyper Light Drifter（色彩及敵招提示，像素對照）。優先組合 DuneCrawl 環境美術／Death’s Door 內容規模／TUNIC 簡化3D／Ravenswatch 漫畫表達／Hades 視覺打磨；出自 N1 L980–1132。這些作為觀察與公開技術學習候選，不宣稱其實際 engine/shader/投影內部技術或授權。禁止取得原遊戲資源、反編譯重作關卡、照抄 UI/角色/音樂；只能用公開方法、可合法使用的獨立素材與原創表達。reference pack 保存來源/日期/受權觀察、抽象特徵、明確禁止模仿元素；不得把未授權截圖當實際 shipping textures/輸入生成器複刻。獨立美術 goldens 由原創樣例生成。

**AAF-CN 生產**：geometry generator.py/geometry nodes/Godot scene scripts → UV/baked projection/painted texture/material/shader → skeleton/animation/collision/LOD → GLB＋sidecar → Godot import → camera-bound contact sheet + in-scene real-game capture → AD-VQA → immutable acceptance/experience. 每 assets 程式/recipe + seed + deterministic spec + pinned tool + source input/output hash + usage rights + import config + dependency graph + bounds/units + shader/camera profile + exported artifact。CN-0/1 外部核准才使用；純程式生成可測 determinism；AI 模型可能不再可取得原 weights 或 nondeterministic，則將原輸入、model/version、實際輸出 bytes/hash 固定，可重建 downstream，不主張可重抽相同模型輸出。保留 cache staging/atomic swap、tamper拒絕、generator/version/dependency hash invalidation、LOD/rig and collision。Runtime 承接 Godot/Three native，不自行寫 rendering/physics/nav/audio 引擎。[G4 R05/G5 G02；N1 L2855–2970、L1506–1692]

每 asset family 薄規格：logical id、kind、use cases、style_ref、geometry bounds/unit/pivot、LOD min/max、texture dimensions/colorspace/alpha、UV line/overlap policy、skin bone mapping、animation clip names/time/loop/events、collision/nav mask、dependency digest、performance budget、provenance/license、golden IDs、required captures／cases。用 Blender 原生 geometry/rig/material/CLI、Godot native UV/projected texture/shader params；不要先自寫全物體 generator。原創美術標準以 shape language、palette、value hierarchy、line/surface/detail、camera/light、character/VFX、negative constraints、reference binding。固定角度的投影有視角依賴：前後場、遮擋、相機 zoom、角色移動、深度/影子錯誤都要測；不得在主鏡頭外故障且未命名限制。

### 5.5 自主美術品質 AD-VQA 與專業 Demo PDQS

七層（責任分類，不創七個 agent）：
1. L0 Original intent/Reference Pack/Art Bible/Golden: exact approved origin、style scope、negative prompts；
2. L1 technical asset geometry/UV/texture/shader/rig/clip/collision/dependency/format/license budget，glTF Validator + Blender/Godot import + mesh metrics；
3. L2 style fidelity：色盤、剪影、明暗、線條質感、比例、局部比較真實輸出；
4. L3 aesthetics：分項 judge（造型、色彩、明暗、構圖、節奏、材質、detail、polish），原意、風格、剪影、比例等 12 dimensions，固定 camera/context、原創 golden pairwise/blind；
5. L4 scene/game integration：同畫面可讀、遮擋/穿模/陰影/選擇焦點、對照角色/背景/UI、場景一致；
6. L5 dynamic/performance：實際輸入、走動/打擊/動畫/VFX/聲音同步，影格與資產載入、真 GPU；
7. L6 fresh review/regression：分離 maker/verifier，多輪修補，protected exact set、拒絕 stale evidence，輸出 review receipt，非人類偏好證明。

技術 oracle 明確量測、影像 comparator 只同條件使用 SSIM/LPIPS/open_clip/DINO 等輔助；不得把像素相似度等同美感、偏好。捕捉定點相機 raw、縮圖/剪影/grayscale、materials、viewport/context、sprite atlas/animation montage、gameplay clip（含音訊）、budget/perf；可用消融比較看相機及色彩影響。每項 review 保存 asset/build digest、reference id/licence、reviewer/model/version/prompt rubric、blind order/random seed、raw score/reason、failure region、repair suggestion、case verdict。判斷一致性差、缺 golden/證據、reviewer 曾施工則 HOLD；禁止工程師自己改 gate/提高分數。美術候選分數權重 15 原意/20 風格/25 美感/15 技術/15 場景/10 遊玩可讀；75–84 demo級候選、85+高品質候選；硬 fail（侵權、破圖/穿模、不可辨識、shader錯誤、缺素材、效能超預算、未核准等）無法加權抵銷。這是 N1 L3000–3300 提案，校準前不可 formal；W1/W2/W3 支援可執行＋盲比方法，未證明 AI 足夠替代玩家。

**PDQS**（Professional Demo Quality Specification）是 CNPGP 內部候選品質協議，不是 Valve 官方規格、無訪談要素；自動 QA 分四類：deterministic/technical、behavior/gameplay、multimodal aesthetic/UX/audio、independent acceptance/store/rights。附錄 C 全 12×5 条件與 15 HG。預先 freeze Genre Quality Profile：同類型中位專業試玩、代表性高品質及最低可接受 anchor（合法公開觀察），不只挑頂級 Hades；profile 定義時間、內容、操作方式、關鍵成功路徑、性能/設備、畫面/字幕及 accessibility。候選 0–100 anchored 0 無、25 重大缺陷、50 原型、75 完整、85 專業候選、100 充分滿足 prereg anchor；不能用模型自製 ground truth。建議權重 Q01 8,Q02 10,Q03 16,Q04 12,Q05 8,Q06 14,Q07 7,Q08 7,Q09 6,Q10 7,Q11 2,Q12 3，合計 100（本文件工程初始提案，非重述先前不可讀的圖形）。整體>=85、每適用域>=75、Q02/Q03/Q04/Q06>=80、全 HG PASS、無重大未解專業差距、全部 evidence same build 才可標專業候選；缺/skip/N/A 無 justification 為 HOLD；N/A 預註冊且獨立認可，不能剔除核心域；評分來源為 raw/evidence、兩獨立 review 中較低者作 conservative decision，分歧過大（提案 >10）先查 evidence，再審；不能改分母。評審能判可用與規範一致，不聲稱人群喜歡或購買意願，真人評價另列 NOT_RUN；PDQS 不包含訪談或問卷。技術 quality thresholds profile 開始前經 Owner/授權接受，未驗的預設不能當硬體 SLA。[N1 L9738–10232；W1–3/W11]

Steam readiness: 私有 candidate build 可建立，不自動上架。真 Steam demo app ID／base app association、depots、configuration、build and store checklist、Content Survey、review、release permissions 必須另有真 receipts；獨立 demo page 才適用 trailer + 5 screenshots 等額外條件，明確區分 base page。AI 生成 shipping content如 artwork/audio/narrative/localization 正確揭露 pre-generated/live-generated；預設無 runtime WAN/LLM，live-generated 另案批准且 guardrail。商品頁聲明、控制器/語言/平台及真遊戲畫面相符，生成的宣傳圖不可冒充 gameplay。正式 release 只有 Owner/平台權面可批准；private artifact 到 Steam stage readiness 可分，不要求 agent 偷登入或付費。

### 5.6 工具鏈初步裁定（不是安裝證據）

採用 P0 core、P1 首款 3D needed、P2 profile-on-demand、P3 research only。P0 既有工具先 probe；「選定」均 Selected 候選，不是 Qualified / Active。鎖定策略：runtime Godot 4.7.2／GUT 9.7.1 先前獨立教學所列匹配候選（W8），不可當已核對 release hash；Blender 選官方受維護適配版、對應 glTF exporter；Python 3.11+ 依現有 contract；不臆造 patch, commit, license。精準版本在 M1 official release/asset bytes/sha/license/smoke 固定，未填不可正式施工；工具與 export templates 均單版本 content-pinned。附錄 B 逐行承接前輪總表及舊版工具。以下首批優先做 probe→download staged→verify→smoke，按授權—not bulk install.

| 工具/來源 | 初步選擇；profile/trigger | 最小真 smoke / 退出 |
|---|---|---|
| Native Codex AES 0.6.0 / CKRS 0.5.1 / PA 0.3.5+0.1.1 | P0 REUSE 原權面；G8 exact identity；tree mismatch CR | version/doctor，native receipts，same DB grant/research/assure；回 LKG 0.5.0 僅兼容 local |
| Python 3.11+、Git/worktree、JSON Schema、pytest | P0 REUSE；已有 stdlib core，不增無用 runtime | existing 54 tests baseline replay，API rejection；依賴清單/lock |
| Godot editor + matching Export Templates | P1 SELECTED；native hybrid / Windows 64-bit example；GDScript | CLI headless import, actual render，fresh Windows export & clean launch；rollback old profile |
| Blender + Python API/geometry nodes | P1 SELECTED；GLB generation, UV, rig | CLI deterministic recipe/GLB import+camera render、rebuild hash，rollback old generator |
| glTF/GLB + Khronos Validator | P1 SELECTED format/validator | valid/broken GLB, wrong rig/uv/chunk rejection；原 bytes 保留 |
| Godogen | P1 ADAPT engine-guide/asset-gen only，禁止整套 workflow，取得授權/pin | 手寫原創 asset sample + export，不引入 scheduler；停用 skill 即回 native |
| Godot Agent Kit | P1 SELECTED adapter（W5）；只用本機白名單的 input/state/screenshot; native CLI baseline | localhost server, no external port/secret，真 input journey、wrong build/timeout拒絕；stop bridge, CLI/input driver fallback local |
| GUT | P1 SELECTED 單一測試工具；GdUnit4 HOLD alternative | GDScript pass+fail exit、JUnit exact case，無雙裝 |
| FFmpeg | P1 SELECTED/REUSE record encode/audio；不做 runtime 依賴 | timestamped capture encode，decode、audio stream sync/ffprobe；保留 raw |
| Node/npm + Playwright/Chromium | P0 舊 Web 保留 Edge CDP；Godot agent kit 依實際需求才 Node | 既有 12 tests + 真 CDP；新 Web 3D 再選 Three/Vite/TS/Playwright |
| Pillow/Trimesh | P1 REUSE 共用/mesh 檢查，僅必要新增；OpenCV/SSIM 選配 | malformed mesh/image reject、silhouette/camera tests |
| Kenney/Quaternius/PolyHaven/ambientCG/game-icons/Freesound/OpenGameArt | P1 acquisition pool，逐項核授權/credit/derivative，非安裝 | normalize metadata + source restored from cache；移除未授權 asset |
| OSV Scanner, REUSE, SPDX/CycloneDX | P1 由 AES 共用／supply evidence | dependency scan/SBOM/license reject missing, pin; CNPGP 不重複治理 |
| Godot Native physics/Jolt/Nav/Resource/AnimationTree/InputMap/Control/AudioBus/Particles | P1 native，先 simple state machines | replay, collision/path, audio/animation event timing, UI keyboard/controller，profile 退出 |
| GameFactory-3A、GeoMeshy | P2 選擇性（rig/motion/VFX/static geom 缺口） | 单独 CPU smoke and legal GPU/API profile，fallback procedural/original; 禁止全工作流 |
| LimboAI/GLoot/Dialogic/Ink | P2 需要行為樹/背包/分支敘事才 adopt | integration/compat/negative migration & rollback |
| ComfyUI、godogen_assets、Meshy/Tripo/Replicate/ElevenLabs | P2 gated generation services；預設 OFF，需 spending/data/model/license consent | offline frozen result/provenance, no secret in argv；fallback source recipe/legal assets |
| GitHub Actions＋actionlint/zizmor、attestation、SLSA new tools | 共用 AES CI，先 local/candidate；R2-P8 check protected CR | required check readback exact from trusted app；no PR secrets；歸還 ruleset 不關閉 gate |
| 其他研究框架（WASD, Draum, PICG, ThreeDog.js, ThreeNative, Mirage, AssetMaking, BMAD, Tencent, Codex Game Studios） | P3 REFERENCE ONLY / no competing controller | 若需特定 capability 再進 SBB；不以 stars 取代實測 |

未指定的 core dependencies 一律維持原狀；Profile A Core（AES/Git/Python/JSON）；B Godot Hybrid 3D；C Web Code-Native（已存在 Canvas/Edge、將來 Three.js/TypeScript/Vite/Playwright）；D Extended（按需 additive），不是第二 runtime；同一 game 選 A+B 或 A+C 加 subset D。不能為某一遊戲強迫所有 games 上 Godot。每個工具的 installation sandbox、origin pin、license、provider mapping、negative/rollback 是正式工作包；集成成熟度按 L1–5，不將 named/selected 等同已安裝。[N1 L7527–7864；N2 L1734–1900；G7；W4–W10/W13–14]

### 5.7 事件、權限、降級、雙 LOOP

| Event | Producer → Consumer | 必須綁定 | 禁止／失敗處置 |
|---|---|---|---|
| INTENT_RESOLVED | OIRP/Main→Compiler | source/atom/authority/GDD digest | conflict/missing -> HOLD |
| RESEARCH_REQUESTED / COLLECTED | AES→CKRS→AES | scope/plan/request/run/manifest/evidence | 未直接證來源不 VERIFIED |
| ACQUISITION_DECIDED | SBB→CNPGP | decision/technology state/license/version/TTL | 未准入不得取得或執行 |
| PLAN_ACTIVATED | AES→FDE | single active PlanRevision CAS/GoalBinding | plan alias、舊 digest 拒 |
| DISPATCH / GRANT / LEASE | AES→Maker/provider | ticket+lease+fence+role+write_scope+expiry | auto-discovered != permission；fresh verify each effect |
| EFFECT_BEGIN/COMPLETE/UNKNOWN | FDE/provider→AES | stable effect_id/attempt_id/raw hash | unknown 先 reconcile，NOT_APPLIED 僅一次 retry |
| OBSERVATION / TEST_RESULT | domain→Assure | build/input/tick/camera/raw/evidence | debug-mutation 非 journey；missing/foreign/stale reject |
| ACCEPTANCE | independent verifier→AES | exact cases/oracle/subject/fresh context | 不允 maker self-sign |
| BLOCKER_CLASSIFIED | CNPGP→RCA/AES | B-class/minimized replay/signature | B0 game fix，B2/B3 only eligible evolution |
| CHECKPOINT / CANDIDATE | CNPGP→AES/Assure | entire bundle/old pointer/checkpoint digest/goal/counters | protected gate/oracle mutation deny |
| ADMIT / SWITCH / RESUME | AES + scoped authority→CNPGP | verifier/admission TTL/journal/full bundle CAS/fresh grant | UNKNOWN or mixed versions or stale deny |
| DELIVER / PROMOTE | FDE Deliver→Owner | exact artifact digest/install replay/SBOM/rights | package qualification & public promotion distinct |

權限：Owner 授權規格/外部動作/發布；Main 唯一 canonical writer；Researcher/read-only no checkout mutation；Maker 只 disjoint worktree/paths；Reviewer/verifier 必須 fresh、read-only/no repair；合併由 Main，Oracle/holdout/workflow/ruleset protected；CKRS 允許讀 public U1 scope，禁止 execution; provider CLI sandbox no outbound except approved acquisition, MCP stdio/local ports restricted, no open network; CI PR read-only/no secrets，自行 fork 不使用 privileged pull_request_target checkout；release environment owner-approved，短期 OIDC only configured；secret helper/env，永不進 logs/receipt/argv。AES caps：delivery max3、same root max2、engineering iterations max5（G8）、shared active children <=3，CKRS 2–4 read-only lanes 但 shared cap 3，不起第二個 pool；早停 accepted 或 exhausted/unknown。禁止 resume reset counters。

| Degrade ID | 觸發 | 合法降級（claim ceiling） | 阻斷 |
|---|---|---|---|
| DG01 | 主基線 AES mismatch/CKRS hash | 封存現證據、只 local research/compat probe | formal G00 |
| DG02 | OIRP/AIKD/SBB P8 未 ready | advisory/manual evidence candidate，Stage0/1 pilot（明示授權） | 全自動正式 SBB claim G00 |
| DG03 | no host raw/attestation/J5 | portable explicitly LIMITED, local M1 receipts | strict M3/J5/G00/G07 |
| DG04 | selected provider unavailable/license unclear | 已 qualified 原生替代，同 profile 重新 compile/cases；未核准只能 placeholder graybox | production G02/G09 |
| DG05 | no GPU/audio/frame capture | headless functional tests only；待實機錄測 | AD-VQA/PDQS/G05 |
| DG06 | Godot kit 宕機 | CLI import/export + approved native input；無真 UI trace 則 HOLD | G03/G06 |
| DG07 | reviewer/holdout unavailable | preserve findings/NOT_RUN，禁止自評 pass | G07/G08 |
| DG08 | UNKNOWN effect | stop dispatch、查 external readback；reconcile before retry | all mutation |
| DG09 | budget cap/exhaustion | freeze current artifact+open blockers，replan only within authorized caps | unfinished deliver |
| DG10 | source/license/legal/platform missing | 原創或可合法替代原料，禁止 export shipment until evidence | G09/HG11–15 |
| DG11 | store account/permission/review missing | 只 private package+store kit，NOT_AUTHORIZED_TO_PUBLISH | public release |
| DG12 | no natural game blocker | 不製造 fake 自然事件；fault injection separate | G08 GLOBAL claims |

LOOP A：意圖→GDD→SBB→AMBP→graybox→slice→production→observatory→assure→deliver→experience。LOOP B 不等於新 scheduler：B0 game code fix；B1 OWNER_CR（需求或權限異動；不可當普通 asset fix）；B2 reusable generator/provider capability failure；B3 core engine failure；B4 PROVIDER_INVESTIGATION；B5 AES_SERIES_PROPOSAL_HOLD；B6 HOLD；UNVERIFIED READ_ONLY_INVESTIGATION（精確路由直接核對 [src/cnpgp/triage.py](https://github.com/shw097-team/CNPGP/blob/main/src/cnpgp/triage.py) CLASS_ROUTES / triage_route）。B2/B3 具有可重現 blocker，stable failure signature=oracle/subsystem/invariant/minimized-input/failure-class；RCA 控制與單變因干預，恰一排他原因 CONFIRMED 才修 candidate（其餘 UNVERIFIED），基於 git disjoint worktree；checkpoint sealed goal/plan/game/save/provider lock/seed/round/effect refs；unknown_count>0 stop；protected Oracle / holdout cannot edit；exact regression + independent holdout fresh lane，MISSION_LOCAL scope 不升 GLOBAL；journal PREPARED→pointer CAS→readback→effect complete，crash reconcile、whole bundle rollback；full checkpoint_digest/old_bundle/checkpoint_ref/canonical id、safe resume id/monotonic counter、same goal + fresh grant; LKG restore. Record failures/rejected strategies not delete. Verified Experience DRAFT→VALIDATED→AUTHORIZED/PINNED→REVOKED；scope/maturity/license/version/negative lessons/rerun evidence; reused sample not proof of new game qualification. CEE only descriptive absolute per task completion/scope/time/token/hardware/defect/rework, missing null; never advertise relative "X% better" without protocol. [G1/G4/G5/G11/G12；N4 §5；N5 §5；N1 L8863–8895]

### 5.8 第一個原創 E2E 施工樣本（不是複製參考作品）

候選《風爐遠征 Windforge Expedition》只取 N1 L1914–1985 構想：原創 wind-powered mobile workshop、陌生鹽原遺跡、探索／收集／修復／防衛／撤返；不同設定/人物/world/地圖/音樂/界面及 mechanics details 由原創 GDD 明確定義。Single-player offline，Windows 64-bit，固定俯視 camera profile，鍵鼠，後續 controller 由明確承諾決定。先 1 個 compact level/3 encounters、1 玩家角色、2 種敵人、1 小型 boss 或明確終章、2–3 可理解升級、完整 start/tutorial/death/retry/save/end；用量體而非像素描摹實現風格。5–10 分鐘內部 slice（前輪 N1 L2044–2064），正式 demo scope 提案 10–20 分鐘可完成主路徑，依 genre reference 校準；不得以時間硬塞重複內容。核心 loop：探索取得地圖信息→戰鬥/解環境問題→資源改良工具/修理→開啟新路徑→明確終章；消耗和風險平衡，不模仿兩作品獨特戰鬥/世界觀。至少 30 個 gameplay/negative case 預註冊，另有 3D native journey（menu/tutorial→combat→loot→upgrade→loss→retry→save/reload→victory→exit）；完整 hud/settings/feedback/accessibility。目標 1080p 60fps（指定實體 hardware 之後 freeze；p95 frame <= 16.7ms 提案，低規 profile 30fps p95<=33.3ms 選擇需預先核准），無 crash/softlock，記 CPU/GPU/memory/scene load/raw frame time 及 min spec；headless 只功能。量測 input latency/animation hit timing audio sync，audio clipping/volume mix 不明則 HOLD。最短路線先交付 slice 真合格後整批內容；兩舊遊戲 baseline 不動，第三個 unseen-game holdout 不公開給 maker；跨 genre 泛用性以同 core digest 和 independently sealed holdout 測，不能把 Windforge 成功等於所有遊戲成功。自然 game production B2/B3 真 incident 未出現則如實記 NOT_OBSERVED。[N1 L1908–2082、L6272–6307、L9120–9165；G12]

## 6. Implementation & Test｜工程落地、可套用候選程式碼

### 6.1 施工 DAG／變更清單

實作新 branch（例如 candidate/cnpgp-aes-hybrid，不移動 v0.1.0/tag）；先 git status/readback base commit+tree（當前未 pin），保留未提交使用者工作。所有路徑下表是**候選**，先查實際 repo tree，若存在同職責模組在原模組 additive change；不重複造同名路徑。只改 CNPGP；AES B5/P8 由 AES Owner 另案。以 G4 sources+OpenSpec revise、真 PA compiler、AES native plan registry 接新 requirements。預算依 actual grant，以下序列而非固定工期承諾。

| Task | 依賴 | 路徑/目的 | 交付、驗收/rollback |
|---|---|---|---|
| T-U00 | none | README, AMBP/sources.json, existing tests/verification read-only | base commit/tree+old tests/lock/evidence+inputs atom map；missing HOLD；無變更 |
| T-U01 | U00 | contracts/cac/collaboration.json, stack/toolchain.lock.json, AES adapter existing seam | versioned compatibility schema, constrained local vs formal；same-state probe, revoke wrong version; restore old CAC+lock |
| T-U02 | U01 | AMBP/sources.json, OpenSpec existing change、profiles/ | R22..32/A00–15/D/Q mapping、OIRP decision/GDD、real compiler export & AES plan import | exact-set/collision/missing source negative/revision CAS；LKG bundle |
| T-U03 | U01/U02 | existing provider registry & CAC-11 projection, contracts/domain | SBB lifecycle/rights/lock, R0–3 routing, real handoff; shadow until P8 | deny selected-not-qualified; rollback registry + deactivate |
| T-U04 | U03 | profiles/production/godot-hybrid-3d.json proposal, src/cnpgp/adapters existing directory | Godot+Blender+export template+validator install/lock/smoke; no existing Web modifications | positive/negative import/export; uninstall isolated tools |
| T-U05 | U04 | skills/cnpgp-game-runtime, src/cnpgp domain runtime, games/original-demo/ | CLI adapter + selected bridge + input trace + graybox | clean launch, core loop/replay/loss/reset; revert profile |
| T-U06 | U04/U05 | generators/, skills/cnpgp-procedural-assets, profile art specs | AAF GLB/UV/rig/texture/recipe, golden visuals, AD-VQA | deterministic/capture/invalid asset/rights; old cache LKG |
| T-U07 | U05/U06 | games/original-demo/ only | vertical slice then content, UX, audio/VFX, balance, save, tutorial | end-to-end raw true journey, 3D at runtime, core digest unchanged |
| T-U08 | U07 | verification/, protected independent oracle set | PDQS/HG, GPU/audio, fresh independent quality, test manifest | no skip, fail stale/extra/wrong digest; revert candidate not gate |
| T-U09 | U08 | dist/, store kit, evidence/, scripts/ | reproducible build, install, clean platform journey, credits/SBOM/LKG/rollback; offline package | package same validated hash, real install + rollback; external actions separate |
| T-U10 | U07/U08 | existing evolution/experience contracts | natural game blockage handling if observed, independent unseen holdout; two old games regress | fixture vs natural separated; G08 no global if missing |
| T-U11 | U09/U10 | docs/, .github/workflows/ candidate + external ruleset CR | final exact closure/required check readback, owner-decision; no formal self-sign | old release unchanged; protected rollback not disable gate |

No cross-repo code import/mutation, no global skill installer; actual tools in isolated venv/tool dir, permission checks and network allowed list. P-1 retain all tags/zip/manifest; failed candidate deactivate, artifact atomic switch, record exact evidence. AES CR-16/GOAL seam verify v0.6.0 before T-U01 passes; AES P8 dependencies remain external, scheduling never assumes completion.

### 6.2 可直接套用的最小程式骨架（UNVERIFIED repo integration）

程式碼是本版候選新增檔內容，避免發明 AES CLI 參數。先使用實際 `--help` 查 CLI，G1/G2/G9/G13 既有命令只讀 probe 如下。下列 scripts 僅做薄領域驗證，不代替 AES signature/authority、source authenticity 或 PA Assure。CI 的真 trusted check 需獨立 protected verifier 原權面。任何錯誤 return nonzero，嚴禁 `|| true`。

```bash
# scripts/probe-integration.sh — Linux/macOS candidate, isolated repo
set -euo pipefail
python -B -m cnpgp version
python -B -m aes version
python -B -m aes doctor
python -B -m aes profile show
python -B -m pa_ases --help
python -B "${CKRS_CLI:?set approved path}" version
# existing repository readback: old candidate test, not formal
python -B -m pytest -q -p no:cacheprovider
( cd games/spectrum-harbor && node --test tests/*.test.mjs )
( cd games/neon-tactics && node --test tests/*.test.mjs )
# real existing preflight formal must fail closed until all preconditions met
python -B -m cnpgp preflight --profile profiles/games/spectrum-harbor.json --lock stack/toolchain.lock.json --local-candidate
```

需另執行 strict preflight（去掉 local flag），預期未授權環境拒絕、記錄 exit；strict deny 是 negative test pass，不是 admission PASS。以編譯器實際 `compile --sources AMBP/sources.json --out <new isolated dir>` 重建，不覆寫既有 bundle，核對 exact members/digest/sources 和 import。不要自填 host receipt 充 attestation。現有 AES orchestration 依 G2/G9 真 `plan bind-goal/import-native`、`orchestrate activate/next/grant/verify-grant/record-result`、`research request/collect`、`evidence-v2 verify-assure`，具體旗標由實際版本 help、state DB migration、有效授權決定；禁止用下面領域 guard 製造 grant。

```bash
# scripts/build-godot-candidate.sh — only after qualified provider & AES grant
set -euo pipefail
: "${GODOT:?approved binary absolute path}" "${BLENDER:?approved binary absolute path}"
: "${GAME_ROOT:?authorized game project}" "${OUTPUT_DIR:?authorized artifact staging}"
test -f "$GAME_ROOT/project.godot"
test -f "$GAME_ROOT/export_presets.cfg"
test -f "$GAME_ROOT/addons/gut/gut_cmdln.gd"
mkdir -p "$OUTPUT_DIR"
"$BLENDER" --version
"$GODOT" --version
# optional generation through separately qualified recipe and glTF validation
"$GODOT" --headless --path "$GAME_ROOT" --editor --import
"$GODOT" --headless --path "$GAME_ROOT" -s addons/gut/gut_cmdln.gd -gdir=res://tests -gexit
"$GODOT" --headless --path "$GAME_ROOT" --export-release "Windows Desktop" "$OUTPUT_DIR/demo.exe"
test -s "$OUTPUT_DIR/demo.exe"
# Actual target hardware gameplay, install, logs, screenshots, audio and independent
# verification are separate gates; this script cannot claim PASS for those.
```

腳本來源 W7/W8/G1；GUT CLI 路徑與 preset 必須按已 pin version help/實際專案核驗。預設 build artifact exact path absolute，Windows EXE/PCK/依賴一同封存；不要以 test env 的 headless pass 冒充圖像/輸入。

```python
# scripts/cnpgp_domain_guard.py — candidate standalone standard-library guard.
# Structural check only. Authority validation remains AES/PA and protected verifier.
import hashlib
import json
import math
import re
from pathlib import Path
import sys

HEX = re.compile(r"[0-9a-f]{64}")
WEIGHTS = dict(zip(
    [f"Q{i:02}" for i in range(1, 13)],
    [8, 10, 16, 12, 8, 14, 7, 7, 6, 7, 2, 3]
))
CRITICAL = {"Q02", "Q03", "Q04", "Q06"}
HG = {f"HG{i:02}" for i in range(1, 16)}

def need(ok, reason):
    if not ok:
        raise ValueError(reason)

def digest(s):
    return isinstance(s, str) and bool(HEX.fullmatch(s)) and s != "0"*64

def read_json(path):
    def pairs(items):
        out = {}
        for k, v in items:
            need(k not in out, "duplicate JSON field")
            out[k] = v
        return out
    return json.loads(Path(path).read_text(encoding="utf-8"),
                      object_pairs_hook=pairs)

def file_digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()

def checked_file(root, relative, expected):
    need(isinstance(relative, str) and relative and
         not any(c in relative for c in ("\\", ":", "\x00")) and
         not relative.startswith("/") and
         all(p not in ("", ".", "..") for p in relative.split("/")),
         "unsafe relative path")
    need(digest(expected), "bad digest")
    root = root.resolve(strict=True)
    p = root
    for component in relative.split("/"):
        p = p / component
        need(not p.is_symlink(), "symlink not permitted")
        need(not getattr(p.lstat(), "st_file_attributes", 0) & 0x400,
             "reparse point")
    need(p.is_file() and p.resolve(strict=True).is_relative_to(root),
         "missing/escaped file")
    need(file_digest(p) == expected, "tampered file")
    return p

def validate(receipt, root):
    # All supplied digests are evidence references, NOT self-authenticating.
    need(receipt.get("claim_scope") == "TEST_ENV_ONLY", "wrong local scope")
    subject = receipt.get("subject_digest")
    need(digest(subject), "missing subject")
    checked_file(root, receipt["artifact_path"], subject)
    need(digest(receipt.get("preregistered_case_set_digest")), "case set missing")
    gates = receipt["hard_gates"]
    need(isinstance(gates, list), "bad gate list")
    ids = [x["id"] for x in gates]
    need(len(ids) == len(set(ids)) and set(ids) == HG, "hard gate exact-set")
    for gate in gates:
        need(gate["verdict"] == "PASS" and gate["subject_digest"] == subject,
             "hard gate failed/stale")
        checked_file(root, gate["evidence_path"], gate["evidence_sha256"])
    # candidate full demo policy: every 12 domains applicable.
    scores = receipt["scores"]
    need(set(scores) == set(WEIGHTS), "score exact-set")
    for k, s in scores.items():
        need(type(s["score"]) in (float, int) and math.isfinite(s["score"]) and
             0 <= s["score"] <= 100, "invalid score")
        need(s["score"] >= (80 if k in CRITICAL else 75), "domain below floor")
        need(s["subject_digest"] == subject, "stale score")
        checked_file(root, s["evidence_path"], s["evidence_sha256"])
    mean = sum(scores[k]["score"] * v for k, v in WEIGHTS.items()) / 100
    need(mean >= 85, "overall below floor")
    need(receipt.get("unresolved_major_gaps") == [], "major gaps not closed")
    # Structural success never asserts reviewer or source identity/J5.
    return {"status": "STRUCTURAL_OK_NOT_FORMAL", "weighted_score": mean,
            "subject_digest": subject, "formal_release": False}

if __name__ == "__main__":
    try:
        result = validate(read_json(sys.argv[1]), Path(sys.argv[2]))
        print(json.dumps(result))
    except (ValueError, KeyError, TypeError, AttributeError, OSError, IndexError) as e:
        print(json.dumps({"status": "FAIL_CLOSED", "error": str(e)}))
        sys.exit(1)
```

安全限制：此 guard 須在獨立 verifier 的 immutable read-only snapshot 執行，path TOCTOU/信任根須由 host sandbox 保證；它只確認樣式和檔雜湊，未確認每 evidence 內容、完整 60 cases 或可信 producer。正式 gate 必附 AES/PA verified receipts、canonical exact case set/negative tests 和外部 attestation readback；不能用這個 script 作信任根。保留原 cnpgp evidence exact-set/manifest-verify 及 AES evidence-v2，不重複實作通用 manifest；只補遊戲 PDQS domain 額外斷言。此局部程式例 code path 的 unit fixture 可獨立執行，但本回合不改 repo。選欄位後需用現有 schema validator 正式 mapping。

```json
{
  "kind": "CNPGP_HYBRID_PROFILE_CANDIDATE",
  "profile_id": "godot-hybrid-3d",
  "state": "SELECTED_NOT_QUALIFIED",
  "base_profile": "core",
  "target_platform": "windows-x86_64",
  "provider_refs": ["godot-editor", "godot-export-templates", "blender", "gltf-validator", "gut", "godot-agent-kit", "ffmpeg"],
  "rights_policy": "reuse-first-no-unknown-rights",
  "art_profile": "painted-frontier-original",
  "release": {
    "network_runtime": false,
    "pdqs_profile": "professional-demo-v1-candidate",
    "requires_protected_assure": true,
    "allow_publication": false
  },
  "lock_digest": null,
  "qualification_receipt": null
}
```

配置空 lock 明確 HOLD，不允以 placeholder digest 呈現安裝完成。

### 6.3 GitHub Actions 候選（不可自動打開 release 權限）

目標將既有 AES shared workflow/CI-extension 延伸，而非兩套控制面；G2 P8 candidate workflow non-required。以下最小示例可落檔但預設只跑 local structural CI；必須由 M0 取得 action 真 commit 源、checkout/pipeline YAML lint、安全掃描。使用 actions/checkout 已知 commit 範例須由官方 tag→commit readback（本輪未驗該 commit，故先 hold activation）；不用 mutable tags。GitHub merge_queue 要有 merge_group trigger（實際 ruleset 開通後）。外部 artifact attester 優先 native GitHub（W13）、跨平台需 W14 新 SLSA；不得新採已淘汰 legacy generator。PR 無 secrets、無 write；protected release job 另 CR（人工環境批准及 provenance 檢查）不在此候選 workflow。只有正式 trust chain 可簽成 required formal gate。

```yaml
# .github/workflows/cnpgp-candidate-check.yml
name: CNPGP Candidate
on:
  pull_request:
  merge_group:
  workflow_dispatch:
permissions:
  contents: read
jobs:
  candidate-local:
    name: cnpgp-candidate-local
    runs-on: ubuntu-24.04
    timeout-minutes: 20
    steps:
      - uses: actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683
        with:
          persist-credentials: false
      - name: Verify local source without formal claim
        shell: bash
        run: |
          set -euo pipefail
          python3 --version
          export PYTHONPATH="$PWD/src"
          python3 -B -m cnpgp version
          python3 -B scripts/secret_scan.py --root .
          # pinned test dependencies must be approved and installed offline
          # missing pytest or lock must fail instead of silently skipping.
          python3 -B -m pytest -q -p no:cacheprovider
          (cd games/spectrum-harbor && node --test tests/*.test.mjs)
          (cd games/neon-tactics && node --test tests/*.test.mjs)
  release-hold:
    name: cnpgp-formal-readiness
    runs-on: ubuntu-24.04
    needs: candidate-local
    if: always()
    steps:
      - name: Formal authority has not yet been integrated
        run: |
          echo "FAIL_CLOSED: protected AES/PA Assure and release attestations not wired."
          exit 1
```

此例 deliberately red formal check：不可因存在 check name 就開啟 required 推進；待獨立 verifier 實際 readback 同一 SHA/case set/attestation、至少正負測試後以版本化 CR 替換 release-hold step；在此之前只 candidate check，不能把故意永紅當完成的 protected CI。Pin exact action hash、runner image/toolchain 版本、dependency lock＋hash wheel/npm、token least-priv、no untrusted script interpolation、cache immutable per digest。應以 existing AES candidate CI/required workflow 的接口和 actual runner tools 取代示例，避免第二套 gate authority。Windows target hardware capture 使用專用隔離 runner，只跑 trusted revision；never execute fork PR code on privileged self-hosted runner.

### 6.4 Engineering acceptance model / Test Tracking List

Gate G00–09 保留，不替代原 T01–T40、F01–12、NL01–15。所有 cases 以 actual producer, scope, test input digest, tested revision, artifact digest, oracle digest, timestamps, raw refs, verdict；缺失/額外/重複/skip/stale/foreign/tamper 即 FAIL；optional=N/A 需 frozen scope reason 且 independent accepted。歷史 PASS_LOCAL 約束不能提升；下列全為新 regression obligations NOT_RUN。

| Gate | 正向 | 負向／拒絕 | 現行 ceiling |
|---|---|---|---|
| G00 admission | Pinned profile/identity/host authority/J5/provider actual receipts | wrong same-version hash/expired revoked grant/untrusted origin/missing P8 | BLOCKED_FORMAL |
| G01 | OIRP source & 100 coverage + true compiler/AES plan binding | missing source/rejected decision reintroduced/duplicate required case/cycle | local limited |
| G02 | original recipe regen/repro/import art assets, rights | malformed meshes/NaN/UV/rig/sprite/missing license/cache tamper | 2D local limited |
| G03 | same build native true camera/tick/focus/input video/state/raw | frame from old build/debug mutation/no GPU | browser only |
| G04 | deterministic game rules/replay/legal input/save/loop | impossible route/invalid input/softlock/migration corrupted | local reference |
| G05 | PDQS & AD-VQA plus performance/audio/fresh review | placeholders, missing audio/GPU, judge disagreement, frame misses | PARTIAL_LOCAL |
| G06 | clean install true player journey; complete branches | hidden-state solver/debug, input spoof, wrong build/skip | browser only |
| G07 | strict Assure exact cases + independent host signed/anchored receipt | maker self sign/foreign/extra/missing/skipped/tamper | structural |
| G08 | domain RCA + frozen unseen holdout + same goal rollback/regrant | checkpoint stale/tamper/unknown/mixed bundle/failure counters reset | natural game NOT_OBSERVED |
| G09 | clean export/install/distribution, SBOM/rights/store config and authorized release | changed artifact, wrong AppID, missing survey/authorization | package v0.1 released historically; new release HOLD |

| Regression ID | Test | Expected results / evidence |
|---|---|---|
| U-T01 | actual repo baseline current version, 54 Python / 12 Node / Edge E2E | same locked core no regressions; count exact baseline cases (not merely count green) |
| U-T02 | strict preflight missing host/J5, local candidate flag | strict DENY, explicit local ceiling; both raw exits |
| U-T03 | CKRS same SemVer different hash, provider hash zero, wrong AES revision | BLOCK; raw version/doctor and expected lock |
| U-T04 | actual same DB import-native→round init→effect, repeated idempotent import | no GOAL_KEY_CONFLICT same mission; different mission same key DENY; restart state readback |
| U-T05 | scope overlap/lease expiry/old PlanRevision/grant replay | DENY no mutation; real disjoint git worktree receipts |
| U-T06 | missing source/retired Owner atom/canonical mismatch; valid OIRP/AMBP | reject missing; true compiler exact four PACK & case map |
| U-T07 | reuse stale license/expired decision / selected but inactive / valid cached R0 | first three HOLD, valid decision readback, no duplicate search/install |
| U-T08 | R2 research 3 rounds; contradictory sources/internal no match | uncertainty & explicit candidate exclusion; no false Verified |
| U-T09 | Godot/Blender/GLB good & malformed; wrong export templates | good import/export, invalid reject; actual logs, signed origin |
| U-T10 | GLB units/pivot/UV/rig/clip/collision/LOD and dependency | invalid asset rejected, deterministic rebuild or frozen output hash |
| U-T11 | generator same recipe/seed and changed seed/inputs | stable output within declared deterministic constraints, cache invalidation; stale digest reject |
| U-T12 | graybox player movement/interact/core loop, win/loss/retry | true inputs and event stream, not test cheat |
| U-T13 | native camera/scene render screenshots/depth & VFX/animation audio sync | real build-bound captures, wrong view/build negative |
| U-T14 | independent AD-VQA with approved original golden/anti-reference | technical/semantic rubric and raw; swapped/ambiguous order hold; hard fail despite high score |
| U-T15 | UI FTUE/menu/pause/settings/keyboard/resize/controller as claimed | no overflow/unreadable, focus navigation, input map correct |
| U-T16 | difficulty/economy/property tests across seed sets | no negative balance/softlock/unfair unavoidable hit; replays |
| U-T17 | save/corrupt save/old schema/restart/retry | backup/recovery/migration proof; malformed reject |
| U-T18 | target machine CPU/GPU/VRAM/frames/loading/audio capture | actual budgets, no headless substitution; raw traces |
| U-T19 | end-to-end clean export Windows full journey | install from exact artifact, stdout/errors/screens/video, exit gracefully |
| U-T20 | PDQS exact 60 + HG15; score 90 but HG failure, domain < floor | deny despite mean; omitted/duplicate/stale/NA unapproved deny |
| U-T21 | fresh independent reviewer/no-repair vs maker or same context | deny self/nonfresh/protected diff; raw verifier receipt |
| U-T22 | tamper/missing/extra/duplicate evidence, wrong subject/oracle, path traverse/symlink | fail closed manifest & local guard |
| U-T23 | B0/B1 vs B2/B3; failure injection and real blocked task classification | only eligible routed evolution; NATURAL status correct |
| U-T24 | controlled RCA two hypotheses with both/no interventions, exactly one cause | ambiguous deny, exclusive repair candidate only |
| U-T25 | crash at prepare/CAS before ack/after readback; UNKNOWN retries | reconcile, no duplicate effect, no mixed pointer, exact rollback |
| U-T26 | checkpoint_digest/ref/old bundle mismatch, rehashed forged ID/bad resume path/negative counter | deny before mutation; fresh grant same goal resumes only |
| U-T27 | frozen unseen game holdout/protected oracle tamper/regression | GLOBAL deny no holdout or leak/regression; old games unchanged |
| U-T28 | supply-chain scan/license/binary tamper/SBOM/external provenance | deny unknown vulnerabilities/rights/manifest mismatch per policy |
| U-T29 | Steam demo page metadata/store survey/content match, package hash | release-ready private only until account/app/review authority |
| U-T30 | workflow fork PR least privilege/no secrets/required-check wrong app or SHA/merge_group | protected readback actual trusted check, nonzero on missing; release disabled |
| U-T31 | delivery manifest/clean install/LKG rollback and no new provider | old release preserved, raw extraction/install/version/readback |
| U-T32 | experience candidate unauthorized/revoked/foreign vs authorized compatible | deny/valid scoped retrieval; record rejected candidates |
| U-T33 | cost/effectiveness measured with no host token telemetry | null NOT_MEASURED; CEE DESCRIPTIVE_ONLY, no claim superiority |

先跑 unit/license/lock pure checks，再 integration headless，再 real 3D GPU/game journey，最後 independent/oracle/packaging。Semantic coverage 原意必須有獨立 reviewer 的 source-to-REQ-to-case audit；不存在「文件完整因此 runtime PASS」。Target actual code 及 tools 未在本回合安裝與重跑。既有 G5 G09 release PASS_OWNER_AUTHORIZED 不影響新 candidate G00.

## 7. Risk Register & CR_OPEN｜Fail-Closed 限制（limitations）

| CR | 風險／缺口與來源 | 封鎖範圍 | 降級及關閉證據 |
|---|---|---|---|
| CR-01 | M1/M2 原始 CNPGP 手稿/歷史 source bytes missing（G4）；N2 只引述 | 原意 100% semantic closure、新 formal AMBP | G3/G4 + 5附件候選，取合法 pinned originals、逐 atom NRTV |
| CR-02 | AES pin mismatch 0.5/r6→0.6/r7；CKRS same version different tree；Compiler 0.3.4→0.3.5 | G00 formal | exact official release identity+hash/migration/test LKG; actual tree/diff and signed source auth |
| CR-03 | B5 GOAL_KEY_CONFLICT；G10 声稱補 seam，但 CNPGP 未驗 | single DB strict E2E | U-T04 new version positive/negative, preserve legacy split DB as local only |
| CR-04 | P8 OIRP/AIKD/SBB/CEE/RCA runtime 未完整實作（G2/G8/N4/N5） | 全域自動 M3/SBB enforcement | stage0/1 shadow, only authorized pilot；AES formal receipts + approved stage |
| CR-05 | host authenticity false, PA PRODUCT_HOLD/J5 pending | formal qualification G00/G07 | local structural only, protected external attestation + PA independent signoff |
| CR-06 | provider selected 未下載、license/commit/hash/compat/smoke/exit 缺 | L4/L5/Qualified/Active | tool manifests actual release lock, actual smoke+negative+exit, SBB grant |
| CR-07 | external C01–C10 雙獨立 direct U1/semantic/challenge missing；recent hotness unverified | no strong verified external claim or formal selection | W support only; CKRS direct scoped retrieval & separate two-source evidence, recent metrics |
| CR-08 | 原始 reference game 技術內幕及權利未確認 | 不可宣稱相同內部方法、禁止複製 assets | public observable analysis only, independent owned originals |
| CR-09 | native 3D rig/LOD/camera/tick/hardware/audio not tested G5 | G02/03/05/06 | graybox/headless only; actual GPU/clean native journey |
| CR-10 | PDQS/AD-VQA thresholds not calibrated, no independent quality | G05/G07/HG15 | freeze genre rubric+goldens+fresh calibrated reviews, honest no human preference claim |
| CR-11 | true game production DOGFOOD not observed, unseen holdout missing | G08 GLOBAL | natural incident when real; fixture only control; independent holdout |
| CR-12 | CNPGP/AES/CKRS license pending, PA private | redistribution/OSS claim | owner legal clearance, only authorized own project local; per-asset licenses |
| CR-13 | protected independent CI/checks/signing no host proof G2/G5 | formal release | approved CI workflow and SHA-pinned check origin/negative validation/attestation |
| CR-14 | demo app/depot/account/AI survey/platform review not present | Steam actual publish | private build + store kit, Owner/platform release authority |
| CR-15 | full repository tree/commit + rerun baseline missing M4 | exact source freeze/acceptance | fetch/verify real commit+tree, read full applicable files, run U-T01 |
| CR-16 | source file old G6 flags conflicts public release history; as-of versions old doc | stale auth/scope | versioned schema + separate historical release vs candidate authority |
| CR-17 | budgets, hardware, token/cost benchmark, external GPU/API rights not known | cost/SLA/fully automatic superiority statements | pre-approved budget and real telemetry, null missing, descriptions only |
| CR-18 | N3–5 indirect historical corpora original bytes & algorithm coverage not re-audited | inherited normative closure | reference original authenticated snapshots/evidence without copying products |
| CR-19 | CKRS QMD binary/model missing; exact lexical only; no true independent reviewer | formal research completeness claim | bounded lexical + deep reading; QMD optional approved install, independent NRTV |
| CR-20 | illustrative code/workflow not product tested; AES flags not all verified | deployment/check promotion | isolated extraction/smoke/negative, real schema mapping and protected CR |
| CR-21 | platform facts high-stakes rights, financial/third-party spend not authorized | actual install/spending/publication | approved least privilege, legal/license records, no credential leakage |

**Final fail-closed verdict:** research blueprint candidate can guide reversible isolated construction but no new production/qualifying release. All CRs remain open; no source control writes, installs, purchases, account actions in this turn. Release never depends only on scoring, research, package owner release, local fixture, or connected plugin version string.

## 8. Machine-Readable Blocks｜機器消費契約

下列均為 versioned PROPOSED projection，擷取成 JSON/TSV 再經實際 schema 審查；不改原 AMBP/bundle，也不是授權 ledger。

### 8.1 machine_summary.json

~~~json
{
  "schema_version": 1,
  "blueprint": "CNPGP x AES Global Upgrade 2026.12.21-candidate-r1",
  "decision": "FAIL-CLOSED",
  "construction": "REVERSIBLE_CANDIDATE_ONLY",
  "research_status": "LIMITED",
  "recommendation": "ADD_DOMAIN_ADAPTERS_NO_CORE_REWRITE",
  "base": {
    "cnpgp": "0.1.0",
    "cnpgp_ambp": "2026.12.21-r3",
    "aes": "0.6.0",
    "aes_ambp": "2026.12.21-r7",
    "ckrs": "0.5.1",
    "compiler": "0.3.5",
    "fde": "0.1.1"
  },
  "authority": {
    "controller": "AES",
    "canonical_writer": "Main",
    "new_scheduler": false,
    "game_neutral": true,
    "formal_qualification": false,
    "public_release_authorized": false,
    "host_authenticity_verified": false,
    "pa_product_hold": true,
    "p8_runtime": "PLANNED",
    "cee": "DESCRIPTIVE_ONLY"
  },
  "profiles": [
    "core",
    "godot-hybrid-3d",
    "web-code-native",
    "extended-on-demand"
  ],
  "selected_candidates": [
    "Godot 4",
    "Godot matching export templates",
    "Blender",
    "Godogen selected Skills",
    "Godot Agent Kit",
    "GUT",
    "FFmpeg",
    "glTF Validator"
  ],
  "mandatory_shared": [
    "AES",
    "CKRS",
    "PA-ASES",
    "Python",
    "Git",
    "existing JSON Schema/pytest"
  ],
  "artifact_gates": [
    "G00",
    "G01",
    "G02",
    "G03",
    "G04",
    "G05",
    "G06",
    "G07",
    "G08",
    "G09"
  ],
  "quality_hard_gates": [
    "HG01",
    "HG02",
    "HG03",
    "HG04",
    "HG05",
    "HG06",
    "HG07",
    "HG08",
    "HG09",
    "HG10",
    "HG11",
    "HG12",
    "HG13",
    "HG14",
    "HG15"
  ],
  "tests": [
    "U-T01",
    "U-T02",
    "U-T03",
    "U-T04",
    "U-T05",
    "U-T06",
    "U-T07",
    "U-T08",
    "U-T09",
    "U-T10",
    "U-T11",
    "U-T12",
    "U-T13",
    "U-T14",
    "U-T15",
    "U-T16",
    "U-T17",
    "U-T18",
    "U-T19",
    "U-T20",
    "U-T21",
    "U-T22",
    "U-T23",
    "U-T24",
    "U-T25",
    "U-T26",
    "U-T27",
    "U-T28",
    "U-T29",
    "U-T30",
    "U-T31",
    "U-T32",
    "U-T33"
  ],
  "open_cr": [
    "CR-01",
    "CR-02",
    "CR-03",
    "CR-04",
    "CR-05",
    "CR-06",
    "CR-07",
    "CR-08",
    "CR-09",
    "CR-10",
    "CR-11",
    "CR-12",
    "CR-13",
    "CR-14",
    "CR-15",
    "CR-16",
    "CR-17",
    "CR-18",
    "CR-19",
    "CR-20",
    "CR-21"
  ],
  "ready_if_all_requirements_satisfied": false,
  "proof_status": "NOT_RUN_FOR_TARGET",
  "required_case_counts": {
    "lifecycle": 100,
    "pdqs": 60,
    "hard_gates": 15
  },
  "caps": {
    "max_delivery_rounds": 3,
    "max_same_root_cause_strategies": 2,
    "max_engineering_loop_iterations": 5,
    "max_active_children": 3
  },
  "pdqs_candidate": {
    "overall_min": 85,
    "domain_min": 75,
    "critical_min": 80,
    "critical_domains": [
      "Q02",
      "Q03",
      "Q04",
      "Q06"
    ],
    "requires_all_applicable_hard_gates": true,
    "no_human_preference_claim": true
  },
  "source_refs": [
    "U",
    "N1",
    "N2",
    "N3",
    "N4",
    "N5",
    "G1",
    "G2",
    "G4",
    "G5",
    "G6",
    "G7",
    "G8",
    "G10",
    "W1",
    "W2",
    "W3",
    "W11"
  ]
}
~~~

### 8.2 change_plan.tsv

路徑為 proposed 落點，不宣稱已存在；施工前 inventory 正式定位、重用同責任現有實作。

~~~tsv
path	change_type	reason	task	gate	source
AMBP/sources.json	REVISE	R22–32, source/case trace; compiler input	T-U02	G01	G4/N1
AMBP/bundle/	GENERATE_ONLY	true PA Compiler output; no hand edits	T-U02	G01	G13
contracts/cac/collaboration.json	ADDITIVE_MIGRATION	AES latest compatibility, stage enforcement	T-U01	G00	G6/G8
stack/toolchain.lock.json	VERSIONED_UPDATE	provider digest origin rights actual smoke/rollback	T-U03	G00/G09	G7/N2
contracts/domain/	ADDITIVE	asset family/acquisition/AD-VQA/PDQS projections	T-U02	G01/G02	G4/N1
profiles/production/godot-hybrid-3d.json	ADD_CANDIDATE	one native profile, old Web preserved	T-U04	G02	N1/W7
src/cnpgp/adapters/	ADAPT_EXISTING	provider call under grant	T-U04	G00/G03	G4/G6
skills/cnpgp-game-design/	EXTEND	delegated intent + core-loop quality	T-U02	G01	G1/N1
skills/cnpgp-ambp-domain/	EXTEND	four PACK and lifecycle maps	T-U02	G01	G1/G13
skills/cnpgp-procedural-assets/	EXTEND	GLB recipe, lawful source and variant	T-U06	G02	G1/N1
skills/cnpgp-game-runtime/	EXTEND	Godot input/replay/export	T-U05	G03/G04	G1/W7
skills/cnpgp-experience/	EXTEND	art bible, golden, feedback	T-U06	G05	N1
skills/cnpgp-observatory-qa/	EXTEND	PDQS same-build evidence	T-U08	G03/G07	G1/N1
skills/cnpgp-evolution/	EXTEND	true game blocker/experience semantics	T-U10	G08	G12
skills/cnpgp/	EXTEND	CAC-11 profile gate discovery	T-U01	G00	G15
generators/	ADD_DOMAIN_RECIPES	original assets with AAF provenance	T-U06	G02	G4
games/original-demo/	ADD_ISOLATED	original Windforge candidate	T-U07	G04/G06	N1
verification/	EXTEND_CASESET	frozen independent PDQS/HG regressions	T-U08	G07	G5/N1
scripts/cnpgp_domain_guard.py	ADD_CANDIDATE	local auxiliary exact domain gate	T-U08	G07	N1
scripts/build-godot-candidate.sh	ADD_CANDIDATE	headless export through qualified tool	T-U09	G09	W7
evidence/	APPEND_ONLY	raw immutable artifacts and failures	T-U09	G07/G09	G4
dist/	NEW_VERSION_ONLY	installable build, rollback and manifest	T-U09	G09	G4
.github/workflows/cnpgp-candidate-check.yml	PROPOSED_ADAPT	shared candidate CI; trusted required gate separate	T-U11	G07/G09	G2/W13
AES repo	NO_DIRECT_CHANGE	handoff B5/P8/CI CRs to AES authority	T-U01	G00	G2/G10
games/spectrum-harbor/;games/neon-tactics/	PRESERVE_REGRESS	no forced conversion	T-U00	G04	G1/G5
~~~

### 8.3 checkrun_contract.tsv

Required Check 名稱是待 CR 核准的正式目標；目前 repository 沒有證據顯示這些 check 已受保護。每個 check 必須綁 trusted producer/app、expected commit/artifact, oracle digest；無 producer 或無報告即 BLOCKED，不允 skip 成功。G00–09 的聚合 check 由 PA Assure/AES 原權面取得。

~~~tsv
required_check	report_owner	current_status	degrade_strategy
cnpgp-g00-admission	AES protected verifier	BLOCKED_FORMAL	local explicitly TEST_ENV_ONLY
cnpgp-g01-intent-ambp	PA compiler + independent Assure	NOT_RUN	HOLD missing source
cnpgp-g02-assets-provider	CNPGP evidence + Assure	NOT_RUN	graybox only; no production
cnpgp-g03-observatory	native runtime telemetry + Assure	NOT_RUN	headless only LIMITED
cnpgp-g04-runtime	game runtime tests + Assure	NOT_RUN	fix game then rerun
cnpgp-g05-ad-vqa-pdqs	fresh domain reviewer + Assure	NOT_RUN	HOLD visual/perf
cnpgp-g06-player-journey	independent physical-input driver + Assure	NOT_RUN	no journey no pass
cnpgp-g07-exact-assure	PA Assure + AES	BLOCKED_FORMAL	structural only
cnpgp-g08-evolution	CNPGP RCA + independent holdout + AES	NOT_RUN	MISSION_LOCAL/NOT_OBSERVED
cnpgp-g09-delivery	PA Deliver + protected signer + Owner	BLOCKED_FORMAL	private candidate
cnpgp-candidate-local	GitHub read-only candidate workflow	NOT_RUN	candidate only not required
cnpgp-formal-readiness	protected checks aggregate + Owner	BLOCKED_FORMAL	deliberately fail closed
~~~

## 附錄 A｜既有 100 個生命週期項目逐條遷移（N1 L8175–8476）

各項必須在 AMBP/AcceptedCaseSet 對應真工件、case、provider decision，以下 domain→Gate 與對應成果是施工責任而非實跑。每一項的 PENDING 代表待實作/實際適用性判斷，並不覆蓋 G5 既有 local results。


### D01｜OIRP / game-design — G01

| ID | 工程項目 | 交付工件 | Trace/狀態 |
|---|---|---|---|
| 001 | 一句話構想解析 | Game Concept | N1 L8187 / PENDING |
| 002 | 用戶原意及隱含需求重建 | Intent Specification | N1 L8188 / PENDING |
| 003 | 玩家族群及使用情境定位 | Target Audience | N1 L8189 / PENDING |
| 004 | 遊戲類型、平台及操作定位 | Product Positioning | N1 L8190 / PENDING |
| 005 | 設計支柱、核心特色及禁止事項 | Design Pillars | N1 L8191 / PENDING |

### D02｜CKRS + SBB — G00/G01

| ID | 工程項目 | 交付工件 | Trace/狀態 |
|---|---|---|---|
| 006 | 同類型遊戲及競品研究 | Reference Game Matrix | N1 L8199 / PENDING |
| 007 | 玩法、系統及關卡逆向分析 | Mechanics Analysis | N1 L8200 / PENDING |
| 008 | 玩家評價、痛點及成功因素分析 | Player Insight | N1 L8201 / PENDING |
| 009 | 美術、音訊及體驗參考研究 | Reference Pack | N1 L8202 / PENDING |
| 010 | 外部技術、工具及合法資源研究 | Technology & Reuse Matrix | N1 L8203 / PENDING |

### D03｜game-design — G01/G04

| ID | 工程項目 | 交付工件 | Trace/狀態 |
|---|---|---|---|
| 011 | 核心遊玩循環 | Core Gameplay Loop | N1 L8217 / PENDING |
| 012 | 操作、互動及遊戲規則 | Mechanics Specification | N1 L8218 / PENDING |
| 013 | 勝敗、挑戰及玩家決策 | Rules & Objectives | N1 L8219 / PENDING |
| 014 | 成長、資源及獎勵系統 | Progression & Economy | N1 L8220 / PENDING |
| 015 | 系統相互作用及玩法深度 | System Interaction Map | N1 L8221 / PENDING |

### D04｜game-design + content — G01/G04

| ID | 工程項目 | 交付工件 | Trace/狀態 |
|---|---|---|---|
| 016 | 世界觀、主題及敘事 | World & Narrative Design | N1 L8229 / PENDING |
| 017 | 角色、敵人及互動物件設計 | Entity Design | N1 L8230 / PENDING |
| 018 | 關卡、地圖及空間規劃 | Level Design | N1 L8231 / PENDING |
| 019 | 任務、遭遇及內容節奏 | Encounter & Quest Design | N1 L8232 / PENDING |
| 020 | 難度曲線、教學及遊玩時間 | Pacing & Onboarding | N1 L8233 / PENDING |

### D05｜experience / Art Bible — G01/G05

| ID | 工程項目 | 交付工件 | Trace/狀態 |
|---|---|---|---|
| 021 | 美術方向及視覺風格 | Art Direction | N1 L8241 / PENDING |
| 022 | 色彩、形狀、材質及視覺規則 | Art Bible | N1 L8242 / PENDING |
| 023 | 攝影機、光影及場景構圖 | Camera & Lighting Guide | N1 L8243 / PENDING |
| 024 | UI、UX、HUD及無障礙設計 | UX Specification | N1 L8244 / PENDING |
| 025 | 音樂、音效及回饋風格 | Audio Bible | N1 L8245 / PENDING |

### D06｜AES / AMBP — G00/G01

| ID | 工程項目 | 交付工件 | Trace/狀態 |
|---|---|---|---|
| 026 | DEMO範圍、功能優先級及排除項目 | Scope & Backlog | N1 L8253 / PENDING |
| 027 | 引擎、語言及工具鏈選型 | Technology Profile | N1 L8254 / PENDING |
| 028 | 遊戲架構、資料及模組契約 | Technical Design | N1 L8255 / PENDING |
| 029 | 資產清單、效能及成本預算 | Asset & Production Budget | N1 L8256 / PENDING |
| 030 | 施工計畫、驗收條件及風險 | AMBP & Acceptance Contract | N1 L8257 / PENDING |

### D07｜runtime / Godot — G04/G06

| ID | 工程項目 | 交付工件 | Trace/狀態 |
|---|---|---|---|
| 031 | 專案初始化、版本及工具准入 | Project Scaffold | N1 L8271 / PENDING |
| 032 | 玩家移動、控制及攝影機 | Player Controller | N1 L8272 / PENDING |
| 033 | 核心玩法及必要互動 | Playable Graybox | N1 L8273 / PENDING |
| 034 | 基礎敵人、物理及碰撞 | Gameplay Prototype | N1 L8274 / PENDING |
| 035 | 核心循環真實遊玩及修正 | Graybox Playtest | N1 L8275 / PENDING |

### D08｜AAF / AD-VQA — G02/G05/G06

| ID | 工程項目 | 交付工件 | Trace/狀態 |
|---|---|---|---|
| 036 | 代表性美術資產製作 | Golden Assets | N1 L8283 / PENDING |
| 037 | 代表性角色及動畫 | Character Slice | N1 L8284 / PENDING |
| 038 | 代表性關卡及遭遇 | Level Slice | N1 L8285 / PENDING |
| 039 | UI、音效及VFX整合 | Experience Slice | N1 L8286 / PENDING |
| 040 | 完整垂直切片遊玩驗收 | Accepted Vertical Slice | N1 L8287 / PENDING |

### D09｜runtime / Godot native — G04

| ID | 工程項目 | 交付工件 | Trace/狀態 |
|---|---|---|---|
| 041 | 玩家能力、戰鬥及互動系統 | Player Systems | N1 L8305 / PENDING |
| 042 | 敵人AI、導航及行為 | Enemy Systems | N1 L8306 / PENDING |
| 043 | 物品、資源及成長系統 | Progression Systems | N1 L8307 / PENDING |
| 044 | 任務、事件及遊戲狀態 | Game State Systems | N1 L8308 / PENDING |
| 045 | 存檔、設定及生命週期管理 | Persistence & Settings | N1 L8309 / PENDING |

### D10｜AAF / Blender — G02

| ID | 工程項目 | 交付工件 | Trace/狀態 |
|---|---|---|---|
| 046 | 建築、地形及環境資產 | Environment Assets | N1 L8317 / PENDING |
| 047 | 角色、敵人及生物模型 | Character Assets | N1 L8318 / PENDING |
| 048 | 武器、道具及互動物件 | Prop Assets | N1 L8319 / PENDING |
| 049 | 材質、UV、貼圖及手繪投影 | Material Assets | N1 L8320 / PENDING |
| 050 | UI圖像、Icon及其他2D資產 | 2D Assets | N1 L8321 / PENDING |

### D11｜experience / native — G02/G05

| ID | 工程項目 | 交付工件 | Trace/狀態 |
|---|---|---|---|
| 051 | 骨架、蒙皮及動畫Retarget | Rigged Assets | N1 L8329 / PENDING |
| 052 | 移動、攻擊及互動動畫 | Animation Library | N1 L8330 / PENDING |
| 053 | 粒子、Shader及遊戲特效 | VFX Library | N1 L8331 / PENDING |
| 054 | 音效、環境音及音樂 | Audio Library | N1 L8332 / PENDING |
| 055 | 動畫、特效及音訊事件同步 | Feedback Events | N1 L8333 / PENDING |

### D12｜runtime / content — G04/G06

| ID | 工程項目 | 交付工件 | Trace/狀態 |
|---|---|---|---|
| 056 | 地圖、場景及空間建置 | Playable Levels | N1 L8341 / PENDING |
| 057 | 敵人、遭遇及互動配置 | Encounter Content | N1 L8342 / PENDING |
| 058 | 任務、獎勵及數值配置 | Gameplay Content | N1 L8343 / PENDING |
| 059 | 選單、HUD、暫停及設定 | Game Shell | N1 L8344 / PENDING |
| 060 | 教學、結局、失敗及重新遊玩 | Complete Player Journey | N1 L8345 / PENDING |

### D13｜AD-VQA — G03/G05

| ID | 工程項目 | 交付工件 | Trace/狀態 |
|---|---|---|---|
| 061 | 資產匯入及場景整合 | Integrated Assets | N1 L8359 / PENDING |
| 062 | 材質、光影及Hybrid渲染 | Consistent Rendering | N1 L8360 / PENDING |
| 063 | 視覺構圖、輪廓及辨識度 | Visual Readability | N1 L8361 / PENDING |
| 064 | 美術一致性及參考對齊 | Style Alignment | N1 L8362 / PENDING |
| 065 | 美感、細節及專業完成度 | Art Quality Review | N1 L8363 / PENDING |

### D14｜playtest / runtime — G04/G05/G06

| ID | 工程項目 | 交付工件 | Trace/狀態 |
|---|---|---|---|
| 066 | 輸入反應及操作手感 | Responsive Controls | N1 L8371 / PENDING |
| 067 | 打擊、命中及動作回饋 | Game Feel | N1 L8372 / PENDING |
| 068 | 音訊、VFX及攝影機協調 | Feedback Polish | N1 L8373 / PENDING |
| 069 | 難度、資源及數值平衡 | Balanced Gameplay | N1 L8374 / PENDING |
| 070 | 內容密度、節奏及趣味迭代 | Experience Polish | N1 L8375 / PENDING |

### D15｜GUT / real input — G04/G06/G07

| ID | 工程項目 | 交付工件 | Trace/狀態 |
|---|---|---|---|
| 071 | 單元、整合及屬性測試 | Automated Test Suite | N1 L8393 / PENDING |
| 072 | 真實輸入及完整遊玩路徑 | E2E Playtest | N1 L8394 / PENDING |
| 073 | 邊界、異常及失敗恢復 | Robustness Evidence | N1 L8395 / PENDING |
| 074 | 存檔、重啟及重新遊玩 | Lifecycle Verification | N1 L8396 / PENDING |
| 075 | 需求、功能及回歸覆蓋 | Regression Report | N1 L8397 / PENDING |

### D16｜profiler / supply — G05/G07/G09

| ID | 工程項目 | 交付工件 | Trace/狀態 |
|---|---|---|---|
| 076 | CPU、GPU及記憶體效能 | Performance Report | N1 L8405 / PENDING |
| 077 | 讀取時間、資產及建置體積 | Optimization Report | N1 L8406 / PENDING |
| 078 | 目標硬體、解析度及輸入相容 | Compatibility Report | N1 L8407 / PENDING |
| 079 | 無障礙、可讀性及設定驗收 | Accessibility Review | N1 L8408 / PENDING |
| 080 | 依賴安全、授權及隱私 | Compliance Report | N1 L8409 / PENDING |

### D17｜FDE Assure / PDQS — G07

| ID | 工程項目 | 交付工件 | Trace/狀態 |
|---|---|---|---|
| 081 | 遊戲設計原意及特色驗收 | Intent Verification | N1 L8417 / PENDING |
| 082 | 美術、音訊及體驗總驗收 | Experience Review | N1 L8418 / PENDING |
| 083 | 真實遊玩缺陷及品質評估 | Playtest Findings | N1 L8419 / PENDING |
| 084 | RCA、修補及回歸驗證 | Verified Fixes | N1 L8420 / PENDING |
| 085 | Release Candidate准入決策 | Release Readiness | N1 L8421 / PENDING |

### D18｜FDE Deliver / Godot export — G09

| ID | 工程項目 | 交付工件 | Trace/狀態 |
|---|---|---|---|
| 086 | 乾淨環境重建及版本鎖定 | Reproducible Build | N1 L8435 / PENDING |
| 087 | 目標平台正式匯出 | Executable Build | N1 L8436 / PENDING |
| 088 | 安裝、啟動及散布包裝 | Distribution Package | N1 L8437 / PENDING |
| 089 | 操作說明、授權及Credits | Player Documentation | N1 L8438 / PENDING |
| 090 | 最終散布包獨立驗收 | Verified Release Artifact | N1 L8439 / PENDING |

### D19｜store kit / FFmpeg — G09

| ID | 工程項目 | 交付工件 | Trace/狀態 |
|---|---|---|---|
| 091 | 遊戲名稱、簡介及特色文案 | Store Copy | N1 L8447 / PENDING |
| 092 | 封面、Logo及商店圖像 | Marketing Assets | N1 L8448 / PENDING |
| 093 | 真實遊戲截圖及預告影片 | Gameplay Media | N1 L8449 / PENDING |
| 094 | 平台頁面、版本及發布資料 | Release Metadata | N1 L8450 / PENDING |
| 095 | 發布授權及最終上架準備 | Publish-ready Package | N1 L8451 / PENDING |

### D20｜Deliver / experience — G08/G09

| ID | 工程項目 | 交付工件 | Trace/狀態 |
|---|---|---|---|
| 096 | 遊戲執行檔、原始碼及資產交付 | Complete Delivery | N1 L8465 / PENDING |
| 097 | 測試、遊玩及品質證據交付 | Evidence Bundle | N1 L8466 / PENDING |
| 098 | 已知限制及維護說明 | Maintenance Handoff | N1 L8467 / PENDING |
| 099 | 生產經驗、模組及資產複用 | Experience Registry | N1 L8468 / PENDING |
| 100 | 真實Dogfood及框架能力演進 | Verified Improvement | N1 L8469 / PENDING |

## 附錄 B｜工具逐列再裁定｜新版/舊版完整名單行級映射

以下依 N1 §5.1–5.15、N2 §2.1–2.6、及 N1 補遺 extraction，保留來源用語；新版優先級屬**前輪歷史**，本版處置才是新候選。每列未實際取得 pinned bytes/smoke，故即使「SELECT」也為 Named/Selected，不是 Active。原工具表中的具體 URLs為歷史定位，不宣稱新鮮檢索。所有列統一執行 §5.3 的 SBB、rights/version/pin/smoke/exit 專屬契約；工具領域的真輸入輸出及驗收按 §5.6、附錄 A/C 路由。外部工具不預裝，只必要 capability。


### 5.1 Agent、研究、工程及基礎工具鏈

| 工具／技術 | 原用途 | 舊優先 | 新裁決 | 原定位 |
|---|---|---|---|---|
| Native Codex | Agent自主施工、Plan、Subagent | P0 | REUSE/SHARED | N1 L6885 |
| AES | 工程控制及治理 | P0 | REUSE/SHARED | N1 L6886 |
| AES-CKRS | 深度研究、知識及技術調查 | P0 | REUSE/SHARED | N1 L6887 |
| AES-PA-ASES | AMBP、SBB、FDE、RCA、CEE | P0 | REUSE/SHARED | N1 L6888 |
| Python | CNPGP核心及自動化工具 | P0 | REUSE/SHARED | N1 L6889 |
| Git | 版本、差量及回滾 | P0 | REUSE/SHARED | N1 L6890 |
| Git Worktree | 隔離施工及修補 | P0 | REUSE/SHARED | N1 L6891 |
| JSON Schema | 生產契約及Recipe驗證 | P0 | REUSE/SHARED | N1 L6892 |
| Pydantic | Python結構化資料驗證 | P1 | NEED-BASED / SBB | N1 L6893 |
| Node.js／npm | Skills CLI及Web工具 | P1 | NEED-BASED / SBB | N1 L6894 |
| MCP | 外部專業工具接合協議 | P1 | NEED-BASED / SBB | N1 L6895 |
| GitHub CLI | Repo、PR及Release操作 | P1 | SHARED/ON-DEMAND | N1 L6896 |
| Git LFS | 大型模型、音訊及貼圖 | P1 | SHARED/ON-DEMAND | N1 L6897 |

### 5.2 AI遊戲製作專業Skills及工作流

| 工具／技術 | 原用途 | 舊優先 | 新裁決 | 原定位 |
|---|---|---|---|---|
| [github.com](https://github.com/htdt/godogen?utm_source=chatgpt.com) | 引擎及資產專業Skills | P1 | SELECT/VERIFY | N1 L6905 |
| [github.com](https://github.com/OpenDCAI/GameFactory-3A?utm_source=chatgpt.com) | 跨引擎資產、動畫、音訊、玩法 | P1 | NEED-BASED / SBB | N1 L6906 |
| [github.com](https://github.com/TheMarco/godot-game-skills?utm_source=chatgpt.com) | 程序化世界、存檔、效能及驗收 | P1 | NEED-BASED / SBB | N1 L6907 |
| [github.com](https://github.com/setcodes/gamedev-skills?utm_source=chatgpt.com) | 遊戲設計、Godot、Blender | P1 | NEED-BASED / SBB | N1 L6908 |
| [gail.wharton.upenn.edu](https://gail.wharton.upenn.edu/research-and-insights/pre-obsoleted-report-1/?utm_source=chatgpt.com) | 六階段生產及遊玩迭代 | P1 | NEED-BASED / SBB | N1 L6909 |
| [github.com](https://github.com/monstermic/godot-ai-game-workflow?utm_source=chatgpt.com) | 遊戲規格、工作項目及證據 | P2 | NEED-BASED / SBB | N1 L6910 |
| Three.js Game Skills | WebGL遊戲製作知識 | P2 | WEB PROFILE / DEFER NEW | N1 L6911 |
| OpenAI three-webgl-game | Web遊戲開發Skills | P2 | WEB PROFILE / DEFER NEW | N1 L6912 |
| CloudAI-X Skills | 遊戲專業Skills | P2 | NEED-BASED / SBB | N1 L6913 |
| wolffe Three.js Skills | Three.js專業知識 | P2 | WEB PROFILE / DEFER NEW | N1 L6914 |
| guizang-game-skill | 遊戲製作方法 | P2 | NEED-BASED / SBB | N1 L6915 |
| Automated GDD | 遊戲設計文件生成 | P3 | REFERENCE / NO INSTALL | N1 L6916 |
| BMAD | 需求及軟體生產方法 | P3 | REFERENCE / NO INSTALL | N1 L6917 |
| Tencent Game Creation Agents | 遊戲Agent研究 | P3 | REFERENCE / NO INSTALL | N1 L6918 |
| Codex Game Studios | AI遊戲生產流程 | P3 | REFERENCE / NO INSTALL | N1 L6919 |

### 5.3 遊戲引擎及Runtime工具鏈

| 工具／技術 | 原用途 | 舊優先 | 新裁決 | 原定位 |
|---|---|---|---|---|
| [github.com](https://github.com/godotengine/godot?utm_source=chatgpt.com) | 主要2D／3D遊戲引擎 | P0 | SELECT/VERIFY | N1 L6929 |
| GDScript | 遊戲邏輯及資料驅動系統 | P0 | NEED-BASED / SBB | N1 L6930 |
| Godot CLI | 自動匯入、執行、建置及匯出 | P0 | NATIVE/REUSE | N1 L6931 |
| Godot Export Templates | 桌面及其他平台輸出 | P0 | SELECT/VERIFY | N1 L6932 |
| HTML／CSS／Canvas2D | 舊版輕量2D遊戲 | P2 | WEB PROFILE / DEFER NEW | N1 L6933 |
| [github.com](https://github.com/mrdoob/three.js?utm_source=chatgpt.com) | Web 3D渲染 | P2 | WEB PROFILE / DEFER NEW | N1 L6934 |
| TypeScript | Web遊戲開發 | P2 | WEB PROFILE / DEFER NEW | N1 L6935 |
| Vite | Web開發及建置 | P2 | WEB PROFILE / DEFER NEW | N1 L6936 |
| WebGL2 | Web渲染底座 | P2 | WEB PROFILE / DEFER NEW | N1 L6937 |
| WebGPU | 新一代Web GPU能力 | P2 | WEB PROFILE / DEFER NEW | N1 L6938 |
| [github.com](https://github.com/phaserjs/phaser?utm_source=chatgpt.com) | 完整2D Web遊戲框架 | P2 | NEED-BASED / SBB | N1 L6939 |
| [github.com](https://github.com/pixijs/pixijs?utm_source=chatgpt.com) | 高效2D渲染 | P2 | NEED-BASED / SBB | N1 L6940 |
| Babylon.js | Web 3D引擎 | P3 | REFERENCE / NO INSTALL | N1 L6941 |
| Bevy | Rust ECS遊戲引擎 | P3 | REFERENCE / NO INSTALL | N1 L6942 |
| ThreeNative | Three.js原生執行研究 | P3 | REFERENCE / NO INSTALL | N1 L6943 |
| ThreeDog.js | Agent-oriented Web遊戲框架 | P3 | REFERENCE / NO INSTALL | N1 L6944 |
| Unity／Unreal Engine | 大型遊戲生產生態 | P3 | REFERENCE / NO INSTALL | N1 L6945 |

### 5.4 3D程序化建模、幾何及場景生產

| 工具／技術 | 原用途 | 舊優先 | 新裁決 | 原定位 |
|---|---|---|---|---|
| [blender.org](https://www.blender.org/?utm_source=chatgpt.com) | 建模、材質、動畫及資產生產 | P0 | SELECT/VERIFY | N1 L6959 |
| Blender Python API | Code-Native自動建模 | P0 | REUSE/SHARED | N1 L6960 |
| Geometry Nodes | 程序化模型及環境 | P1 | NEED-BASED / SBB | N1 L6961 |
| Blender CLI | Headless資產生產 | P0 | SELECT/VERIFY | N1 L6962 |
| glTF／GLB | 3D資產交換格式 | P0 | SELECT/VERIFY | N1 L6963 |
| glTF Validator | 3D格式驗證 | P1 | SELECT/VERIFY | N1 L6964 |
| GeoMeshy | Models-as-Code幾何生成 | P2 | CONDITIONAL / OFF | N1 L6965 |
| [github.com](https://github.com/elalish/manifold?utm_source=chatgpt.com) | 幾何布林及拓撲 | P2 | NEED-BASED / SBB | N1 L6966 |
| [github.com](https://github.com/mikedh/trimesh?utm_source=chatgpt.com) | Mesh分析及處理 | P1 | NEED-BASED / SBB | N1 L6967 |
| [github.com](https://github.com/Auburn/FastNoiseLite?utm_source=chatgpt.com) | 地形及程序化噪聲 | P1 | NEED-BASED / SBB | N1 L6968 |
| three-bvh-csg | Web 3D布林 | P2 | WEB PROFILE / DEFER NEW | N1 L6969 |
| three-mesh-bvh | Web Mesh空間查詢 | P2 | WEB PROFILE / DEFER NEW | N1 L6970 |
| glTF Transform | GLB處理及最佳化 | P1 | NEED-BASED / SBB | N1 L6971 |
| meshoptimizer | Mesh最佳化及壓縮 | P1 | NEED-BASED / SBB | N1 L6972 |
| KTX2／Basis Universal | GPU貼圖壓縮 | P2 | NEED-BASED / SBB | N1 L6973 |
| Mirage Engine | 程序化場景及世界研究 | P3 | REFERENCE / NO INSTALL | N1 L6974 |
| PICG／PCG-AI | 程序化資產Graph | P3 | REFERENCE / NO INSTALL | N1 L6975 |
| AssetMaking | Code-Native資產製作研究 | P3 | REFERENCE / NO INSTALL | N1 L6976 |
| Draum | 程式化3D資產及Shader | P2 | REFERENCE / NO INSTALL | N1 L6977 |
| SpriteKiln | 程序化3D轉像素Sprite | P2 | NEED-BASED / SBB | N1 L6978 |

### 5.5 Hybrid手繪美術、材質、Shader及貼圖

| 工具／技術 | 原用途 | 舊優先 | 新裁決 | 原定位 |
|---|---|---|---|---|
| Godot Shader Language | 手繪式材質及NPR渲染 | P0 | NATIVE/REUSE | N1 L6988 |
| Blender UV工具 | UV展開及投影 | P0 | NATIVE/REUSE | N1 L6989 |
| Blender Texture Baking | 手繪貼圖及光影烘焙 | P1 | NATIVE/REUSE | N1 L6990 |
| Camera Projection | 固定視角2D投影至3D幾何 | P1 | NEED-BASED / SBB | N1 L6991 |
| Godot StandardMaterial3D | 基礎材質及快速白模 | P0 | NATIVE/REUSE | N1 L6992 |
| [github.com](https://github.com/python-pillow/Pillow?utm_source=chatgpt.com) | 貼圖處理、色盤及Atlas | P1 | REUSE/SHARED | N1 L6993 |
| CairoSVG | SVG轉點陣及資產輸出 | P2 | NEED-BASED / SBB | N1 L6994 |
| [github.com](https://github.com/opencv/opencv?utm_source=chatgpt.com) | 視覺分析及圖像處理 | P1 | NEED-BASED / SBB | N1 L6995 |
| Krita | 手繪圖像及貼圖編修 | P2 | NEED-BASED / SBB | N1 L6996 |
| GIMP | 圖像編輯及處理 | P2 | NEED-BASED / SBB | N1 L6997 |
| [github.com](https://github.com/RodZill4/material-maker?utm_source=chatgpt.com) | 程序化材質 | P2 | NEED-BASED / SBB | N1 L6998 |
| Godot Shaders資源庫 | 現有Shader搜尋及複用 | P1 | NATIVE/REUSE | N1 L6999 |
| Three.js ShaderMaterial／GLSL | Web NPR及特效 | P2 | WEB PROFILE / DEFER NEW | N1 L7000 |
| ComfyUI | 選配圖像及貼圖生成 | P2 | CONDITIONAL / OFF | N1 L7001 |

### 5.6 角色、骨架、動畫及動作生成

| 工具／技術 | 原用途 | 舊優先 | 新裁決 | 原定位 |
|---|---|---|---|---|
| Blender Armature | 角色骨架及蒙皮 | P0 | NATIVE/REUSE | N1 L7011 |
| Blender IK／FK | 動作及骨架控制 | P1 | NATIVE/REUSE | N1 L7012 |
| Godot Skeleton3D | 遊戲骨架Runtime | P0 | NATIVE/REUSE | N1 L7013 |
| Godot AnimationPlayer | 動作及事件控制 | P0 | NATIVE/REUSE | N1 L7014 |
| Godot AnimationTree | 動作混合及狀態 | P1 | NATIVE/REUSE | N1 L7015 |
| Godot Skeleton2D | 2D骨架動畫 | P2 | NEED-BASED / SBB | N1 L7016 |
| GameFactory-3A Motion | 自動骨架、動作及Retarget | P1 | NEED-BASED / SBB | N1 L7017 |
| Quaternius動畫資源 | 合法角色及動作資源 | P1 | NEED-BASED / SBB | N1 L7018 |
| Mixamo | 角色骨架及動作服務 | P2 | CONDITIONAL / OFF | N1 L7019 |
| Three.js AnimationMixer | Web動畫Runtime | P2 | WEB PROFILE / DEFER NEW | N1 L7020 |
| Three.js SkinnedMesh | Web骨架及蒙皮 | P2 | WEB PROFILE / DEFER NEW | N1 L7021 |

### 5.7 遊戲玩法、AI、物理及通用系統

| 工具／技術 | 原用途 | 舊優先 | 新裁決 | 原定位 |
|---|---|---|---|---|
| Godot CharacterBody | 角色控制 | P0 | NATIVE/REUSE | N1 L7029 |
| Godot Physics／Jolt | 碰撞及物理模擬 | P0 | NATIVE/REUSE | N1 L7030 |
| Godot NavigationServer | NavMesh及導航 | P0 | NATIVE/REUSE | N1 L7031 |
| Godot AStar | 尋路 | P1 | NATIVE/REUSE | N1 L7032 |
| Godot Resource | 資料驅動玩法 | P0 | NATIVE/REUSE | N1 L7033 |
| Godot InputMap | 鍵鼠及控制器 | P0 | NATIVE/REUSE | N1 L7034 |
| Godot FileAccess | 存檔及資料存取 | P1 | NATIVE/REUSE | N1 L7035 |
| [github.com](https://github.com/limbonaut/limboai?utm_source=chatgpt.com) | Behavior Tree、HSM、Blackboard | P1 | NEED-BASED / SBB | N1 L7036 |
| Game AI Kit | GOAP、MCTS、Utility AI等 | P3 | REFERENCE / NO INSTALL | N1 L7037 |
| Godot Gameplay Systems | 技能及Ability架構 | P2 | NEED-BASED / SBB | N1 L7038 |
| [github.com](https://github.com/peter-kish/gloot?utm_source=chatgpt.com) | 背包及物品系統 | P2 | NEED-BASED / SBB | N1 L7039 |
| [github.com](https://github.com/dialogic-godot/dialogic?utm_source=chatgpt.com) | 對話及劇情 | P2 | NEED-BASED / SBB | N1 L7040 |
| Dialogue & Quest System | 任務及對話 | P2 | NEED-BASED / SBB | N1 L7041 |
| [github.com](https://github.com/inkle/ink?utm_source=chatgpt.com) | 分支劇情腳本 | P2 | NEED-BASED / SBB | N1 L7042 |
| Godot MultiplayerAPI／ENet | 多人連線 | P2 | NEED-BASED / SBB | N1 L7043 |
| [github.com](https://github.com/heroiclabs/nakama?utm_source=chatgpt.com) | 多人遊戲後端 | P2 | NEED-BASED / SBB | N1 L7044 |
| [github.com](https://github.com/dimforge/rapier?utm_source=chatgpt.com) | Web物理 | P2 | WEB PROFILE / DEFER NEW | N1 L7045 |
| Recast Navigation JS | Web NavMesh | P2 | WEB PROFILE / DEFER NEW | N1 L7046 |
| [github.com](https://github.com/Mugen87/yuka?utm_source=chatgpt.com) | Web遊戲AI | P2 | WEB PROFILE / DEFER NEW | N1 L7047 |
| XState | Web狀態機 | P2 | WEB PROFILE / DEFER NEW | N1 L7048 |
| bitECS | Web ECS | P2 | WEB PROFILE / DEFER NEW | N1 L7049 |
| OpenSpiel | 策略博弈及AI研究 | P3 | REFERENCE / NO INSTALL | N1 L7050 |
| Wave Function Collapse | 程序化關卡 | P2 | NEED-BASED / SBB | N1 L7051 |

### 5.8 關卡、內容、遊戲設計及數值工具

| 工具／技術 | 原用途 | 舊優先 | 新裁決 | 原定位 |
|---|---|---|---|---|
| Godot GridMap | 模組化3D關卡 | P1 | NATIVE/REUSE | N1 L7061 |
| Godot TileMapLayer | 2D關卡 | P2 | NEED-BASED / SBB | N1 L7062 |
| Blender程序化場景 | 3D關卡及環境生成 | P1 | NATIVE/REUSE | N1 L7063 |
| [github.com](https://github.com/mapeditor/tiled?utm_source=chatgpt.com) | 2D地圖資料 | P2 | NEED-BASED / SBB | N1 L7064 |
| [github.com](https://github.com/deepnight/ldtk?utm_source=chatgpt.com) | 2D關卡編輯 | P2 | NEED-BASED / SBB | N1 L7065 |
| MDA Framework | 玩法、動態及玩家體驗設計 | P1 | NEED-BASED / SBB | N1 L7066 |
| Game Design Patterns | 成熟遊戲設計模式 | P1 | NEED-BASED / SBB | N1 L7067 |
| Machinations | 遊戲經濟及資源流模擬 | P2 | NEED-BASED / SBB | N1 L7068 |
| NumPy | 數值及平衡模擬 | P2 | NEED-BASED / SBB | N1 L7069 |
| SciPy | 最佳化及統計分析 | P2 | NEED-BASED / SBB | N1 L7070 |
| pandas | 遊戲數值及遊玩資料分析 | P2 | NEED-BASED / SBB | N1 L7071 |
| JSON／CSV | 資料驅動內容 | P0 | NEED-BASED / SBB | N1 L7072 |
| Godot Resource | 遊戲內容及數值 | P0 | NATIVE/REUSE | N1 L7073 |

### 5.9 UI、VFX、音效及音樂

| 工具／技術 | 原用途 | 舊優先 | 新裁決 | 原定位 |
|---|---|---|---|---|
| Godot Control／Theme | UI、HUD、選單 | P0 | NATIVE/REUSE | N1 L7085 |
| Godot GPUParticles3D | 3D粒子及特效 | P1 | NATIVE/REUSE | N1 L7086 |
| Godot CPUParticles | 低成本粒子 | P1 | NATIVE/REUSE | N1 L7087 |
| Godot Tween | UI及遊戲回饋 | P0 | NATIVE/REUSE | N1 L7088 |
| Godot AudioStream／AudioBus | 音效及混音 | P0 | NATIVE/REUSE | N1 L7089 |
| GameFactory-3A VFX | 可編輯跨引擎特效 | P1 | NEED-BASED / SBB | N1 L7090 |
| GameFactory-3A Audio | 音效、語音及環境音 | P1 | NEED-BASED / SBB | N1 L7091 |
| jsfxr／sfxr | 程序化遊戲音效 | P1 | NEED-BASED / SBB | N1 L7092 |
| ZzFX | 輕量程序化音效 | P2 | WEB PROFILE / DEFER NEW | N1 L7093 |
| Tone.js | 程序化音樂及音訊 | P2 | WEB PROFILE / DEFER NEW | N1 L7094 |
| Web Audio API | 瀏覽器音訊 | P2 | WEB PROFILE / DEFER NEW | N1 L7095 |
| three.quarks | Web 3D粒子特效 | P2 | WEB PROFILE / DEFER NEW | N1 L7096 |
| FFmpeg | 音訊、影片及格式處理 | P0 | SELECT/VERIFY | N1 L7097 |
| Audacity | 音訊編修 | P2 | NEED-BASED / SBB | N1 L7098 |
| LMMS | 音樂製作 | P2 | NEED-BASED / SBB | N1 L7099 |
| ElevenLabs | 語音、音效及音樂服務 | P2 | CONDITIONAL / OFF | N1 L7100 |

### 5.10 外部合法資產資源庫

| 工具／技術 | 原用途 | 舊優先 | 新裁決 | 原定位 |
|---|---|---|---|---|
| [kenney.nl](https://kenney.nl/assets?utm_source=chatgpt.com) | 2D／3D、UI、Icon、音效 | P1 | NEED-BASED / SBB | N1 L7110 |
| [quaternius.com](https://quaternius.com/?utm_source=chatgpt.com) | 3D角色、場景及動畫 | P1 | NEED-BASED / SBB | N1 L7111 |
| [kaylousberg.itch.io](https://kaylousberg.itch.io/?utm_source=chatgpt.com) | 風格化3D模型 | P1 | NEED-BASED / SBB | N1 L7112 |
| [polyhaven.com](https://polyhaven.com/?utm_source=chatgpt.com) | 材質、HDRI及模型 | P1 | NEED-BASED / SBB | N1 L7113 |
| [ambientcg.com](https://ambientcg.com/?utm_source=chatgpt.com) | 材質及貼圖 | P1 | NEED-BASED / SBB | N1 L7114 |
| [game-icons.net](https://game-icons.net/?utm_source=chatgpt.com) | 遊戲Icon | P1 | NEED-BASED / SBB | N1 L7115 |
| [freesound.org](https://freesound.org/?utm_source=chatgpt.com) | 音效及環境音 | P1 | NEED-BASED / SBB | N1 L7116 |
| [opengameart.org](https://opengameart.org/?utm_source=chatgpt.com) | 多類型遊戲資產 | P1 | NEED-BASED / SBB | N1 L7117 |
| Google Fonts | 字型 | P1 | NEED-BASED / SBB | N1 L7118 |
| Godot Asset Library／Store | 遊戲系統、工具及Shader | P1 | NATIVE/REUSE | N1 L7119 |
| itch.io Game Assets | 商業及免費遊戲資產 | P2 | NEED-BASED / SBB | N1 L7120 |
| GitHub | 開源遊戲、模組及範例 | P1 | REUSE/SHARED | N1 L7121 |

### 5.11 AI生成模型及外部服務

| 工具／技術 | 原用途 | 舊優先 | 新裁決 | 原定位 |
|---|---|---|---|---|
| 原生Agent圖像理解能力 | 美術及遊戲畫面驗收 | P0 | NEED-BASED / SBB | N1 L7129 |
| OpenAI圖像生成能力 | 概念圖、貼圖、Sprite | P2 | CONDITIONAL / OFF | N1 L7130 |
| Gemini圖像生成能力 | 圖像及貼圖 | P2 | CONDITIONAL / OFF | N1 L7131 |
| ComfyUI | 本機生成工作流 | P2 | CONDITIONAL / OFF | N1 L7132 |
| Meshy | 3D模型生成 | P2 | CONDITIONAL / OFF | N1 L7133 |
| Tripo | 3D模型及角色資產 | P2 | CONDITIONAL / OFF | N1 L7134 |
| Replicate | 外部模型服務 | P2 | CONDITIONAL / OFF | N1 L7135 |
| ElevenLabs | 語音、音效及音樂 | P2 | CONDITIONAL / OFF | N1 L7136 |
| godogen\_assets | 本機GPU資產生成 | P2 | SELECT/VERIFY | N1 L7137 |
| GameFactory-3A模型Providers | 多模態資產生成 | P2 | CONDITIONAL / OFF | N1 L7138 |

### 5.12 AI遊戲操作、Runtime觀測及自動化遊玩

| 工具／技術 | 原用途 | 舊優先 | 新裁決 | 原定位 |
|---|---|---|---|---|
| Godot CLI | 啟動、Headless、建置 | P0 | NATIVE/REUSE | N1 L7160 |
| [github.com](https://github.com/Godot4-Addons/godot-agent-kit?utm_source=chatgpt.com) | 引擎操作、資產搜尋、輸入、截圖及QA | P1 | SELECT/VERIFY | N1 L7161 |
| [github.com](https://github.com/satelliteoflove/godot-mcp?utm_source=chatgpt.com) | 遊戲輸入、狀態及確定性操作 | P1 | NEED-BASED / SBB | N1 L7162 |
| Godot AI MCP | 編輯器及Runtime操作 | P2 | NEED-BASED / SBB | N1 L7163 |
| Orca | Godot Agent操作及變更審查 | P2 | NEED-BASED / SBB | N1 L7164 |
| Ziva | AI遊玩及商業化工具 | P3 | REFERENCE / NO INSTALL | N1 L7165 |
| WASD Engine | 多工具AI遊戲生產 | P3 | REFERENCE / NO INSTALL | N1 L7166 |
| [github.com](https://github.com/microsoft/playwright?utm_source=chatgpt.com) | 瀏覽器E2E遊玩 | P2 | WEB PROFILE / DEFER NEW | N1 L7167 |
| Playwright CLI／Skills | Agent操作瀏覽器 | P2 | WEB PROFILE / DEFER NEW | N1 L7168 |
| Chromium／Edge | 真實瀏覽器Runtime | P2 | WEB PROFILE / DEFER NEW | N1 L7169 |
| Chrome DevTools Protocol | 瀏覽器狀態及效能 | P2 | NEED-BASED / SBB | N1 L7170 |
| Playwright Trace Viewer | 遊玩及操作證據 | P2 | WEB PROFILE / DEFER NEW | N1 L7171 |
| FFmpeg | 遊玩影片及證據處理 | P0 | SELECT/VERIFY | N1 L7172 |
| Godot Movie Maker | 引擎影片輸出 | P1 | NATIVE/REUSE | N1 L7173 |

### 5.13 測試、品質驗收及效能工具

| 工具／技術 | 原用途 | 舊優先 | 新裁決 | 原定位 |
|---|---|---|---|---|
| [github.com](https://github.com/bitwes/Gut?utm_source=chatgpt.com) | Godot單元及整合測試 | P1 | SELECT/VERIFY | N1 L7189 |
| [github.com](https://github.com/MikeSchulze/gdUnit4?utm_source=chatgpt.com) | Godot測試替代方案 | P2 | NEED-BASED / SBB | N1 L7190 |
| pytest | CNPGP Python核心測試 | P0 | REUSE/SHARED | N1 L7191 |
| Python unittest | 輕量原生測試 | P0 | REUSE/SHARED | N1 L7192 |
| Hypothesis | Python屬性測試 | P1 | NEED-BASED / SBB | N1 L7193 |
| Vitest | Web遊戲測試 | P2 | WEB PROFILE / DEFER NEW | N1 L7194 |
| fast-check | Web屬性及隨機測試 | P2 | WEB PROFILE / DEFER NEW | N1 L7195 |
| Playwright Test | Web端到端驗收 | P2 | WEB PROFILE / DEFER NEW | N1 L7196 |
| Godot Profiler | CPU、GPU及Runtime效能 | P1 | NATIVE/REUSE | N1 L7197 |
| [renderdoc.org](https://renderdoc.org/?utm_source=chatgpt.com) | GPU及渲染診斷 | P2 | NEED-BASED / SBB | N1 L7198 |
| Tracy | 深度效能分析 | P2 | NEED-BASED / SBB | N1 L7199 |
| Spector.js | WebGL渲染分析 | P2 | WEB PROFILE / DEFER NEW | N1 L7200 |
| OpenCV | 圖像比較及視覺檢查 | P1 | NEED-BASED / SBB | N1 L7201 |
| glTF Validator | 3D資產格式驗證 | P1 | SELECT/VERIFY | N1 L7202 |
| Trimesh | 幾何品質檢查 | P1 | NEED-BASED / SBB | N1 L7203 |
| GameDevBench | Agent遊戲開發能力評估 | P3 | REFERENCE / NO INSTALL | N1 L7204 |
| GameFactory-GameBench | 全週期遊戲製作評估 | P3 | REFERENCE / NO INSTALL | N1 L7205 |
| GameRecreationBench | 完整玩法重建及覆蓋評估 | P3 | REFERENCE / NO INSTALL | N1 L7206 |

### 5.14 Agent觀測、RCA及持續演進

| 工具／技術 | 原用途 | 舊優先 | 新裁決 | 原定位 |
|---|---|---|---|---|
| AES-CKRS | 知識、研究及技術調查 | P0 | REUSE/SHARED | N1 L7216 |
| AES RCA Specialist | 根因分析及修補路由 | P0 | REUSE/SHARED | N1 L7217 |
| AES CEE | 成本及效果比較 | P1 | REUSE/SHARED | N1 L7218 |
| OpenTelemetry | 通用執行跡證 | P2 | NEED-BASED / SBB | N1 L7219 |
| OpenTelemetry GenAI | Agent觀測語義 | P2 | NEED-BASED / SBB | N1 L7220 |
| Weaver | Telemetry Schema | P3 | REFERENCE / NO INSTALL | N1 L7221 |
| Langfuse | Agent追蹤及分析 | P3 | REFERENCE / NO INSTALL | N1 L7222 |
| Phoenix | LLM觀測及評估 | P3 | REFERENCE / NO INSTALL | N1 L7223 |
| GEPA | Prompt／Skill局部最佳化 | P3 | REFERENCE / NO INSTALL | N1 L7224 |
| Git Worktree | 候選修補隔離 | P0 | REUSE/SHARED | N1 L7225 |

### 5.15 供應鏈、版本、授權、建置及發布

| 工具／技術 | 原用途 | 舊優先 | 新裁決 | 原定位 |
|---|---|---|---|---|
| GitHub Actions | CI/CD及回歸 | P1 | SHARED/ON-DEMAND | N1 L7235 |
| OSV-Scanner | 依賴漏洞檢查 | P1 | REUSE/SHARED | N1 L7236 |
| SPDX | 授權及SBOM標準 | P1 | REUSE/SHARED | N1 L7237 |
| REUSE Tool | 授權資訊檢查 | P1 | REUSE/SHARED | N1 L7238 |
| CycloneDX | SBOM格式 | P1 | REUSE/SHARED | N1 L7239 |
| Syft | SBOM產生 | P2 | NEED-BASED / SBB | N1 L7240 |
| Renovate | 依賴更新 | P2 | NEED-BASED / SBB | N1 L7241 |
| Dependabot | 依賴更新替代方案 | P2 | NEED-BASED / SBB | N1 L7242 |
| OpenSSF Scorecard | OSS供應鏈風險 | P2 | NEED-BASED / SBB | N1 L7243 |
| SLSA | 建置及供應鏈完整性 | P2 | NEED-BASED / SBB | N1 L7244 |
| actionlint | GitHub Actions檢查 | P2 | NEED-BASED / SBB | N1 L7245 |
| zizmor | GitHub Actions安全分析 | P2 | NEED-BASED / SBB | N1 L7246 |
| Godot Export | 遊戲建置及輸出 | P0 | NATIVE/REUSE | N1 L7247 |
| SteamPipe | Steam遊戲發布 | P2 | NEED-BASED / SBB | N1 L7248 |
| itch.io Butler | itch.io發布 | P2 | NEED-BASED / SBB | N1 L7249 |
| Weblate | 在地化工作流 | P2 | NEED-BASED / SBB | N1 L7250 |
| Godot TranslationServer | 遊戲在地化 | P1 | NATIVE/REUSE | N1 L7251 |
| OBS Studio | 遊玩及宣傳影片 | P2 | NEED-BASED / SBB | N1 L7252 |
| FFmpeg | 宣傳及交付影片 | P0 | SELECT/VERIFY | N1 L7253 |

新版工具表抽取 225 列（含重複跨領域列，非唯一工具數）。

### B.2 舊版工具矩陣逐項歷史處置（N2 L1349–1558）

舊 L1–L3 不代表本版准入。所有舊版 named 工具下表均保留歷史處置；與 B.1 同名使用單一 provider ID，禁止重複安裝。未明確收錄的 bitECS/Langfuse/Phoenix 保留 MISSING 歷史註記，而非補稱舊版已導入。

| 舊工具 | 舊定位 | 舊整合 | 本版處置 | Locator |
|---|---|---|---|---|
| Three.js Game Skills | L63、L212 | L2：選擇性重用 | WEB PROFILE / DEFER NEW | N2 L1353 |
| OpenAI three-webgl-game | L212 | L2：選擇性重用 | WEB PROFILE / DEFER NEW | N2 L1354 |
| CloudAI-X Skills | L212 | L2：選擇性重用 | NEED-BASED / SBB | N2 L1355 |
| GameFactory-3A | L218 | L1：候選 | NEED-BASED / SBB | N2 L1356 |
| Tencent Game Creation Agents | L218 | L1：候選 | REFERENCE / NO INSTALL | N2 L1357 |
| Codex Game Studios | L218 | L1：候選 | REFERENCE / NO INSTALL | N2 L1358 |
| wolffe Three.js Skills | L218 | L1：候選 | WEB PROFILE / DEFER NEW | N2 L1359 |
| ThreeNative | L218 | L1：候選 | REFERENCE / NO INSTALL | N2 L1360 |
| Automated GDD | L218 | L1：候選 | REFERENCE / NO INSTALL | N2 L1361 |
| BMAD | L218 | L1：候選 | REFERENCE / NO INSTALL | N2 L1362 |
| Godogen | L218 | L1：候選 | SELECT/VERIFY | N2 L1363 |
| guizang-game-skill | L218 | L1：候選 | NEED-BASED / SBB | N2 L1364 |
| Three.js | L205、L210 | L2：預設 Web Runtime | WEB PROFILE / DEFER NEW | N2 L1386 |
| GeoMeshy | L64、L213 | L2：P1 按需 | CONDITIONAL / OFF | N2 L1387 |
| Blender Python | L213、L224 | L2：P1 按需 | SELECT/VERIFY | N2 L1388 |
| Mirage Engine | L218 | L1：候選 | REFERENCE / NO INSTALL | N2 L1389 |
| AssetMaking | L218 | L1：候選 | REFERENCE / NO INSTALL | N2 L1390 |
| PICG | L218 | L1：候選 | REFERENCE / NO INSTALL | N2 L1391 |
| Threedog.js | L218 | L1：候選 | REFERENCE / NO INSTALL | N2 L1392 |
| three-bvh-csg | L213 | L2：P1 按需 | WEB PROFILE / DEFER NEW | N2 L1393 |
| Manifold | L213 | L2：P1 按需 | NEED-BASED / SBB | N2 L1394 |
| FastNoiseLite | L213 | L2：P1 按需 | NEED-BASED / SBB | N2 L1395 |
| three-mesh-bvh | L213 | L2：P1 按需 | WEB PROFILE / DEFER NEW | N2 L1396 |
| glTF Transform | L213 | L2：P1 按需 | NEED-BASED / SBB | N2 L1397 |
| meshoptimizer | L213 | L2：P1 按需 | NEED-BASED / SBB | N2 L1398 |
| ShaderMaterial | L215 | L2：P1 按需 | NEED-BASED / SBB | N2 L1399 |
| Node.js | L210 | L2：P0 Reference | NEED-BASED / SBB | N2 L1427 |
| TypeScript | L205、L210 | L2：P0 Reference | WEB PROFILE / DEFER NEW | N2 L1428 |
| Vite | L205、L210 | L2：P0 Reference | WEB PROFILE / DEFER NEW | N2 L1429 |
| Three.js WebGL2 | L205、L224 | L2：預設 Web Runtime | WEB PROFILE / DEFER NEW | N2 L1430 |
| Rapier | L214 | L2：P1 按類型 | WEB PROFILE / DEFER NEW | N2 L1431 |
| Recast Navigation JS | L214 | L2：P1 按類型 | WEB PROFILE / DEFER NEW | N2 L1432 |
| Yuka | L214 | L2：P1 按類型 | WEB PROFILE / DEFER NEW | N2 L1433 |
| XState | L214 | L2：P1 按類型 | WEB PROFILE / DEFER NEW | N2 L1434 |
| OpenSpiel | L214 | L2：P1 按類型 | REFERENCE / NO INSTALL | N2 L1435 |
| Godot | L205 | L2：候選 Runtime | SELECT/VERIFY | N2 L1436 |
| Phaser | L205 | L2：候選 Runtime | NEED-BASED / SBB | N2 L1437 |
| Pixi | L205 | L2：候選 Runtime | NEED-BASED / SBB | N2 L1438 |
| bitECS | 未找到明確收錄 | MISSING | WEB PROFILE / DEFER NEW | N2 L1439 |
| Web Audio | L210 | L2：P0 Reference | WEB PROFILE / DEFER NEW | N2 L1471 |
| ZzFX | L215 | L2：P1 按需 | WEB PROFILE / DEFER NEW | N2 L1472 |
| Tone.js | L215 | L2：P1 按需 | WEB PROFILE / DEFER NEW | N2 L1473 |
| three.quarks | L215 | L2：P1 按需 | WEB PROFILE / DEFER NEW | N2 L1474 |
| ShaderMaterial | L215 | L2：P1 按需 | NEED-BASED / SBB | N2 L1475 |
| ElevenLabs | L219 | L2：預設關閉 | CONDITIONAL / OFF | N2 L1476 |
| Playwright Test | L211 | L2：P0 | WEB PROFILE / DEFER NEW | N2 L1492 |
| Playwright CLI | L65、L211 | L2：P0 | WEB PROFILE / DEFER NEW | N2 L1493 |
| Playwright Skills | L65、L211 | L2：P0 | WEB PROFILE / DEFER NEW | N2 L1494 |
| Chromium | L211 | L2：P0 | WEB PROFILE / DEFER NEW | N2 L1495 |
| Vitest | L211 | L2：P0 | WEB PROFILE / DEFER NEW | N2 L1496 |
| fast-check | L211 | L2：P0 | WEB PROFILE / DEFER NEW | N2 L1497 |
| JSON Schema | L211 | L2：P0 | REUSE/SHARED | N2 L1498 |
| Chrome DevTools Protocol | L216 | L2：P1／P2 | NEED-BASED / SBB | N2 L1499 |
| Spector.js | L216 | L2：P1／P2 | WEB PROFILE / DEFER NEW | N2 L1500 |
| FFmpeg | L216 | L2：P1／P2 | SELECT/VERIFY | N2 L1501 |
| OpenTelemetry GenAI | L216 | L2：P1／P2 | NEED-BASED / SBB | N2 L1502 |
| Weaver | L216 | L2：P1／P2 | NEED-BASED / SBB | N2 L1503 |
| AES | L103-120、L209 | L3：核心協作契約候選 | REUSE/SHARED | N2 L1530 |
| CKRS | L106、L209 | L3：研究協作契約候選 | REUSE/SHARED | N2 L1531 |
| PA Blueprint Compiler | L107 | L3：AMBP 接合候選 | REUSE/SHARED | N2 L1532 |
| PA FDE | L108 | L3：施工及驗收接合候選 | REUSE/SHARED | N2 L1533 |
| Git | L209 | L2：P0 | REUSE/SHARED | N2 L1534 |
| Python 3.11+ | L209 | L2：P0 | REUSE/SHARED | N2 L1535 |
| Renovate | L217 | L2：按需 | NEED-BASED / SBB | N2 L1536 |
| Dependabot | L217 | L2：按需 | NEED-BASED / SBB | N2 L1537 |
| OSV | L217 | L2：按需 | NEED-BASED / SBB | N2 L1538 |
| CycloneDX | L217 | L2：按需 | REUSE/SHARED | N2 L1539 |
| SLSA | L217 | L2：按需 | NEED-BASED / SBB | N2 L1540 |
| OpenSSF Scorecard | L217 | L2：按需 | NEED-BASED / SBB | N2 L1541 |
| GEPA | L217 | L2：隔離局部最佳化 | REFERENCE / NO INSTALL | N2 L1542 |
| Langfuse | 未找到明確收錄 | MISSING | REFERENCE / NO INSTALL | N2 L1543 |
| Phoenix | 未找到明確收錄 | MISSING | REFERENCE / NO INSTALL | N2 L1544 |

舊版比較表 72 列；未納入舊版工具仍有另外 named 候選見 B.1。

### B.3 共享研究/工程工具及歷史補缺
| 族群 | 工具 | 裁決 | 來源 |
|---|---|---|---|
| 共用 CKRS | QMD、pdfplumber、pypdfium2、python-docx、openpyxl、python-pptx、Pillow、HTTPX | 經 AES-CKRS 調用，缺 QMD binary 則 lexical fallback 不冒稱 hybrid | N1 L7533–7559；N3 §5 |
| CKRS optional | Docling、MarkItDown、Firecrawl、Context7、PaperQA2、Hyperresearch、RLM、last30days、ARIS、GraphRAG/RAPTOR/CRAG | 檢索功能缺口由 CKRS SBB/authorize；ARIS 方法可讀但無 runtime；拒重裝 | N1 L7533–7559；N3 §4 |
| Engineering shared | OpenSpec、OIRP、AIKD、AMBP、CEE、SBB、RCA/FDE Execute/Assure/Deliver | 依 AES 正式狀態，CNPGP 領域 mapping only | N1 L7560–7583；N4 §5 |
| 美術審查 | scikit-image、OpenCV、Pillow、Trimesh、glTF Validator、OpenCLIP、DINOv2、LPIPS、Qwen-Image-Bench/Q-Judger | P1 technical validator，P2 視覺輔助；未知 license/模型不預裝；不作美感 final oracle | N1 L2950–2988 |
| 手繪技術 | 固定 Camera Projection、UV bake、NPR、Godot StandardMaterial、ShaderLanguage、GLSL | 引擎原生，不是需獨立安裝套件 | N1 L6984–7006 |
| Steam | SteamPipe/itch.io Butler | 發布權限、帳號/外部 effect 與 game delivery 分別；先建 private package | N1 L7231–7258 |
| 對照近期平台 | Godot AI MCP、Orca、Ziva、Godot agent studio | 單一 bridge，次選 only after need；Ziva 商業服務 default off | N1 L2938–2970/L7154–7184；W9 |
| 獨立安全 | SLSA 新 actions、GitHub artifact attestations、actionlint、zizmor | 共用 AES CI，不新採淘汰工具。真 pin/provenance/readback先做 | W13/W14；N5 §5 |


## 附錄 C｜PDQS 60 項驗收＋15 Hard Gates（N1 L9800–10157）

所有 rows 預設 NOT_RUN。各 case 必須有實際 build digest、frozen baseline、raw evidence、獨立判讀者。測試責任如下：Q01 intent trace、Q02 FTUE real input、Q03 gameplay/E2E、Q04 input/render/event timing、Q05 content graph、Q06 AD-VQA、Q07 animation/audio/VFX capture、Q08 UI interaction/accessibility、Q09 simulation+playtest、Q10 clean build/hardware、Q11 store/rights、Q12 fresh blind comparative review。禁止 interview。具體 hard gates 按 §6.4 取證。


### Q01 — intent/G01

| Case | 品質要求 | Source/Status |
|---|---|---|
| Q01.1 | 遊戲符合已確立的核心構想及設計支柱 | N1 L9808/NOT_RUN |
| Q01.2 | 具備可明確辨識的核心遊戲特色 | N1 L9809/NOT_RUN |
| Q01.3 | 玩家能透過實際遊玩理解遊戲的主要價值 | N1 L9810/NOT_RUN |
| Q01.4 | 所有主要玩法共同支持核心體驗 | N1 L9811/NOT_RUN |
| Q01.5 | 不依靠尚未實作的正式版功能才能成立 | N1 L9812/NOT_RUN |

### Q02 — journey/G06

| Case | 品質要求 | Source/Status |
|---|---|---|
| Q02.1 | 遊戲啟動後具有一致且完成的視覺呈現 | N1 L9820/NOT_RUN |
| Q02.2 | 玩家能清楚理解如何開始遊戲 | N1 L9821/NOT_RUN |
| Q02.3 | 重要操作及初始目標具有適當引導 | N1 L9822/NOT_RUN |
| Q02.4 | 玩家能在合理時間內接觸核心玩法 | N1 L9823/NOT_RUN |
| Q02.5 | 不存在不必要的等待、冗長說明或初始操作障礙 | N1 L9824/NOT_RUN |

### Q03 — gameplay/G04

| Case | 品質要求 | Source/Status |
|---|---|---|
| Q03.1 | 核心玩法循環完整且可重複執行 | N1 L9832/NOT_RUN |
| Q03.2 | 玩家行為具有清楚且有意義的結果 | N1 L9833/NOT_RUN |
| Q03.3 | 存在符合遊戲類型的挑戰、探索、解題或決策 | N1 L9834/NOT_RUN |
| Q03.4 | 遊戲系統具有合理互補性 | N1 L9835/NOT_RUN |
| Q03.5 | 核心特色在DEMO中獲得充分展示 | N1 L9836/NOT_RUN |

### Q04 — input/G05

| Case | 品質要求 | Source/Status |
|---|---|---|
| Q04.1 | 操作反應符合遊戲類型及設計目標 | N1 L9842/NOT_RUN |
| Q04.2 | 玩家角色、攝影機及輸入行為一致 | N1 L9843/NOT_RUN |
| Q04.3 | 重要行為具有清楚的視覺或音訊回饋 | N1 L9844/NOT_RUN |
| Q04.4 | 動畫、碰撞及遊戲事件時間一致 | N1 L9845/NOT_RUN |
| Q04.5 | 不存在嚴重影響操作體驗的僵硬、卡頓或誤觸問題 | N1 L9846/NOT_RUN |

### Q05 — journey/G06

| Case | 品質要求 | Source/Status |
|---|---|---|
| Q05.1 | DEMO具有完整的開始、發展及結束 | N1 L9854/NOT_RUN |
| Q05.2 | 內容量足以展示遊戲核心特色 | N1 L9855/NOT_RUN |
| Q05.3 | 遭遇、事件及挑戰具有合理變化 | N1 L9856/NOT_RUN |
| Q05.4 | 不以重複內容或空白時間刻意延長遊玩時間 | N1 L9857/NOT_RUN |
| Q05.5 | 結束時具有適當的完成感及後續期待 | N1 L9858/NOT_RUN |

### Q06 — AD-VQA/G05

| Case | 品質要求 | Source/Status |
|---|---|---|
| Q06.1 | 具有明確且一致的Art Direction | N1 L9864/NOT_RUN |
| Q06.2 | 角色、環境、道具及UI形成統一風格 | N1 L9865/NOT_RUN |
| Q06.3 | 場景構圖、色彩、光影及輪廓具有合理層次 | N1 L9866/NOT_RUN |
| Q06.4 | 無重大占位素材、破圖、穿模或材質異常 | N1 L9867/NOT_RUN |
| Q06.5 | 重要遊戲資訊具有清楚的視覺辨識度 | N1 L9868/NOT_RUN |

### Q07 — audio/VFX/G05

| Case | 品質要求 | Source/Status |
|---|---|---|
| Q07.1 | 必要遊戲動作具有適當動畫或視覺表達 | N1 L9876/NOT_RUN |
| Q07.2 | 重要事件具有符合設計的音效 | N1 L9877/NOT_RUN |
| Q07.3 | 音樂、環境音及音效具有一致方向 | N1 L9878/NOT_RUN |
| Q07.4 | VFX能強化回饋而不妨礙操作辨識 | N1 L9879/NOT_RUN |
| Q07.5 | 音量、動畫及特效不存在重大不協調 | N1 L9880/NOT_RUN |

### Q08 — UI/G06

| Case | 品質要求 | Source/Status |
|---|---|---|
| Q08.1 | 主選單、暫停、設定及退出流程完整 | N1 L9888/NOT_RUN |
| Q08.2 | HUD及遊戲資訊具有清楚優先級 | N1 L9889/NOT_RUN |
| Q08.3 | 文字、圖示及介面在目標解析度下可辨識 | N1 L9890/NOT_RUN |
| Q08.4 | 已承諾的輸入方式及操作設定正常 | N1 L9891/NOT_RUN |
| Q08.5 | 具備符合遊戲需求的音量、顯示及必要輔助設定 | N1 L9892/NOT_RUN |

### Q09 — simulation/G04

| Case | 品質要求 | Source/Status |
|---|---|---|
| Q09.1 | 玩家能理解重要成功及失敗原因 | N1 L9898/NOT_RUN |
| Q09.2 | 挑戰難度符合目標玩家及遊戲定位 | N1 L9899/NOT_RUN |
| Q09.3 | 主要資源、能力及獎勵具有合理關係 | N1 L9900/NOT_RUN |
| Q09.4 | 不存在破壞核心玩法的重大數值失衡 | N1 L9901/NOT_RUN |
| Q09.5 | 失敗後具有合理恢復、重試或重新開始機制 | N1 L9902/NOT_RUN |

### Q10 — build/perf/G09

| Case | 品質要求 | Source/Status |
|---|---|---|
| Q10.1 | 乾淨環境可正常安裝、啟動及退出 | N1 L9908/NOT_RUN |
| Q10.2 | 所有必要遊玩路徑可完整執行 | N1 L9909/NOT_RUN |
| Q10.3 | 無已知阻斷發布的崩潰、軟鎖及資料損壞 | N1 L9910/NOT_RUN |
| Q10.4 | 效能符合已宣告的目標硬體預算 | N1 L9911/NOT_RUN |
| Q10.5 | 支援平台、解析度及輸入方式與產品聲明一致 | N1 L9912/NOT_RUN |

### Q11 — store/rights/G09

| Case | 品質要求 | Source/Status |
|---|---|---|
| Q11.1 | DEMO與正式遊戲的App關聯及發布配置正確 | N1 L9918/NOT_RUN |
| Q11.2 | 商店文案只承諾實際提供的試玩內容 | N1 L9919/NOT_RUN |
| Q11.3 | 截圖及影片來自真實DEMO體驗 | N1 L9920/NOT_RUN |
| Q11.4 | DEMO內容、限制及支援功能清楚標示 | N1 L9921/NOT_RUN |
| Q11.5 | 資產授權、內容調查及AI內容相關揭露符合適用規範 | N1 L9922/NOT_RUN |

### Q12 — fresh review/G07

| Case | 品質要求 | Source/Status |
|---|---|---|
| Q12.1 | 整款DEMO具有一致的產品識別 | N1 L9930/NOT_RUN |
| Q12.2 | 核心玩法及視聽體驗具有明確記憶點 | N1 L9931/NOT_RUN |
| Q12.3 | DEMO足以代表預定正式遊戲品質方向 | N1 L9932/NOT_RUN |
| Q12.4 | 相對同類型專業獨立遊戲，無明顯未完成感 | N1 L9933/NOT_RUN |
| Q12.5 | 遊戲具有可理解的後續內容及體驗期待 | N1 L9934/NOT_RUN |

### Mandatory Hard Gates

| Gate | 規則 | Source/Status |
|---|---|---|
| HG01 | 目標平台乾淨環境可正常啟動 | N1 L10135/NOT_RUN |
| HG02 | 真實玩家輸入可完成全部必要試玩流程 | N1 L10136/NOT_RUN |
| HG03 | 不存在已知阻斷遊玩的崩潰 | N1 L10137/NOT_RUN |
| HG04 | 不存在已知必要流程軟鎖 | N1 L10138/NOT_RUN |
| HG05 | 不存在重大存檔及資料損壞問題 | N1 L10139/NOT_RUN |
| HG06 | 核心遊戲特色已實際提供 | N1 L10140/NOT_RUN |
| HG07 | DEMO具有完整開始及結束 | N1 L10141/NOT_RUN |
| HG08 | 不存在重大占位素材及未完成核心功能 | N1 L10142/NOT_RUN |
| HG09 | 操作及遊戲資訊不存在重大辨識障礙 | N1 L10143/NOT_RUN |
| HG10 | 效能符合已宣告的最低硬體預算 | N1 L10144/NOT_RUN |
| HG11 | 資產及第三方內容具備合法使用權 | N1 L10145/NOT_RUN |
| HG12 | Steam相關聲明與實際Build一致 | N1 L10146/NOT_RUN |
| HG13 | 必要語言及輸入支援正常 | N1 L10147/NOT_RUN |
| HG14 | 發布Build與驗收Build具有相同版本證據 | N1 L10148/NOT_RUN |
| HG15 | 不存在偽造、缺失或過期的必要驗收證據 | N1 L10149/NOT_RUN |

## 附錄 D｜研究執行收據、覆蓋及自檢範圍

CKRS 外掛**已實際掛載並使用**：ckrs@0.5.1；tree SHA256 60640f485377a0c84a3b75b299355099fb422f5efd62c13481116de440955434；manifest SHA256 64d6f98f6b220d6feb06f5b5ae6e06321b474191cf5efb692463c34f6c943469；version/plugins 查驗三入口、load_errors=[]。已實跑 brief（初次 scope 格式不足後修正）、jit-init、五個 exact-lexical 搜尋、ledger-summary、QMD doctor（QMD_BIN_MISSING；無模型下載）。五 queries SUCCESS，CNPGP 867、SBB 506、OIRP 203、PDQS 26、CAC-11 10，總 1612 hits（重疊，非語義 atom/獨立證據數）；summary-only，配合直接檔案讀取定位。Web platform search + authorized GitHub connector read-only，未完成 direct U1 origin/evidence-r5 formal verification。CLI 研究 receipts 仍 local，不是 AES-CKRS exact-tree binding（CR-02）。沒有啟動額外研究 scheduler、不修改 plugins/repos、不宣稱 full formal DAG 結案。此文件是單一交付物（其他 scratch 為作業收據不另外交付）。

### D.1 機械來源反查清冊（不冒稱語義完備）

清冊按主要章節範圍定位，保留分回合與歷史附錄；每個章節皆為可 replay 原始區間，對本案關聯請查 §2.1、§3、§5–7。大型來源的全量機械掃描不是逐段語義裁決。所有歷史來源中缺實物的引述不升格。


#### AES-CKRS_升級藍圖.md

總行數 2594。SHA256 50f0bff1092c34b49df8e9b082472c48ec855fea457d59524e519dc19b4a37c1。

| 原始行號 | 主要標題 |
|---|---|
| L1 | AES-CKRS_升級藍圖 |
| L2 | 1. 封面卡｜Knowledge & Research Core |
| L17 | 2. Inputs Manifest｜來源清單及定位證明 |
| L64 | 3. Authority Stack & RCA |
| L103 | 4. 2026 Web Research｜SUPPORT 與工具准入 |
| L134 | 5. Integrated Solution｜完整整合藍圖（PROPOSED，須 CR） |
| L306 | candidate: plugin-dist/ckrs/skills/research/references/handoff/strict_guard.py |
| L307 | standalone Python 3.11+; API adapter must map existing field names explicitly |
| L420 | tests/test_strict_guard.py (synthetic standalone unit) |
| L533 | 6. Implementation & Test｜工程落地與驗收 |
| L593 | 7. Risk Register & CR_OPEN |
| L616 | 8. Machine-Readable Blocks｜獨立擷取機器區塊 |
| L709 | 附錄 A｜實際 bytes inventory（所有提供的 19 份副本） |
| L732 | 附錄 B｜兩 ZIP 完整 entries 定位與 hash（非語義採納證明） |
| L968 | 附錄 C｜所有 Markdown headings 行號機械索引 |
| L2494 | 附錄 D｜45 項 AIKD 歷史需求逐項定位與設計處置 |
| L2545 | 附錄 E｜32 項歷史漂移逐項定位與設計處置 |
| L2583 | 附錄 F｜本輪可重放驗證範圍 |

#### AES-PA-ASES_升級藍圖.md

總行數 2629。SHA256 76febe1906e660ba9329ec63408a61a15f678a6ad4a18aa71fa347d2cc7b7eb9。

| 原始行號 | 主要標題 |
|---|---|
| L1 | AES-PA-ASES 升級藍圖 |
| L2 | 1. 封面卡｜Engineering Core Architecture Decision & Construction Blueprint |
| L20 | 2. Inputs Manifest｜清點與定位 |
| L67 | 3. Authority Stack & RCA｜權威裁決 |
| L101 | 4. 2026 Web Research（SUPPORT） |
| L135 | 5. The Integrated Solution｜完整工程核心設計 |
| L376 | candidate: tests/helpers/strict_projection.py or existing verifier helper |
| L444 | 已授權的 AES 既有 clone；先查狀態，請勿重置未提交工作 |
| L449 | 應與批准的 base pin 相同；若不符停止、重新查證 |
| L458 | 原生宿主先 probe；依已註冊 marketplace 和可用 loader 查 --help |
| L506 | 6. Implementation & Test｜施工路線與驗收 |
| L564 | 7. Risk Register & CR_OPEN |
| L589 | 8. Machine-readable Blocks（施工候選索引；非現行 formal ledger） |
| L695 | 附錄 A｜本回合完整機械盤點與反向定位清冊 |
| L724 | 附錄 B｜ZIP 成員全清冊 |
| L949 | 附錄 C｜全文關鍵詞及章節反查 |
| L2621 | 附錄 D｜本輪驗證收據與交付界線 |

#### AES_全域藍圖.md

總行數 3934。SHA256 0f5f43f396ef3ff7cc7be8a3db29e28ca4483c80b3cc507f4015557855d8fdbd。

| 原始行號 | 主要標題 |
|---|---|
| L1 | AES_全域藍圖 |
| L2 | 1. 封面卡｜System Integration Chief Architect — Architecture Decision & Construction Blueprint |
| L17 | 2. Inputs Manifest｜輸入全域清點與定位證明 |
| L71 | 3. Authority Stack & RCA｜權威裁決及根因樹 |
| L126 | 4. Web Research｜2026 SUPPORT evidence、技術候選比較 |
| L161 | 5. The Integrated Solution｜完整全域設計（待獨立 CR） |
| L394 | PROPOSED: src/aes/p8_guard.py; standalone pure helper, Python 3.11+ |
| L546 | authorized isolated working tree, actual project root |
| L561 | Approved test environment with pinned pytest, not install by default |
| L630 | 6. Implementation & Test｜全域工程落地計畫 |
| L698 | 7. Risk Register & CR_OPEN（本藍圖僅候選） |
| L727 | 8. Machine-Readable Blocks｜機器消費 |
| L823 | 附錄 A｜輸入實物與完整定位清冊（機械覆蓋，不是語義 PASS） |
| L2610 | 附錄 B｜現行 AMBP r6 逐一來源、REQ、DAG、AC readback |
| L2848 | 附錄 C｜AIKD 45 REQ 與 32 drift 逐條繼承及本版處置 |
| L2939 | 附錄 D｜Engineering Core 細部施工契約（繼承 A1 §5.2–5.11） |
| L3283 | 附錄 E｜Knowledge & Research Core 細部施工契約（繼承 A2 §5.3–5.8） |
| L3628 | 附錄 F｜上一版規劃、雙核心逐項回歸／CR 對照 |
| L3928 | 附錄 G｜本輪原始設計保留與工具真實驗證收據 |

#### CNPGP 藍圖外部工具整合_討論.md

總行數 2592。SHA256 c0fa98f7403a6aa01629cf548e3e5b657a1de90c81af5a70eb8ef67cd055a28c。

| 原始行號 | 主要標題 |
|---|---|
| L1 | CNPGP_藍圖 |
| L9 | Prompt: |
| L26 | Response: |
| L62 | CNPGP 外部遊戲製作工具鏈整合研究與工程鑑定報告 |
| L68 | 一、核心結論 |
| L88 | 二、CNPGP 的完整外部工具鏈架構 |
| L116 | 三、最值得導入的四套外部 AI-Native 遊戲製作工具 |
| L255 | 四、CNPGP 現行藍圖到底已經規劃了哪些工具？ |
| L374 | 五、CNPGP 已規劃的其他 AI Agent 遊戲製作框架 |
| L412 | 六、遊戲自動試玩、自檢、驗收的外部工具 |
| L450 | 七、CNPGP 持續自我演進所使用的外部工具 |
| L477 | 八、2026 年 11 月以後最新研究的交叉比對 |
| L516 | 九、我建議進一步升級 CNPGP 的外部工具整合方式 |
| L612 | 十、CNPGP 外部工具的最佳導入優先序 |
| L656 | 十一、哪些能力應該由 CNPGP 自建？ |
| L689 | 十二、最終工程鑑定 |
| L716 | 十三、最終推薦方案 |
| L720 | CNPGP Engine |
| L730 | Prompt: |
| L744 | Response: |
| L776 | CNPGP 外部工具選型延遲與研究規劃缺失 RCA 報告 |
| L778 | 一、歷史研究交叉比對：哪些工具其實早就推薦過？ |
| L833 | 二、重新鑑定《CNPGP\_藍圖》：問題比單純漏掉工具更深一層 |
| L860 | 三、為什麼前幾回合會出現這種問題？ |
| L1018 | 四、前幾回合正確的工程規劃順序應該是什麼？ |
| L1028 | 五、這會對 CNPGP 造成什麼工程風險？ |
| L1048 | 六、最佳修補方案：強化既有 CAC-11，而非再造新系統 |
| L1118 | 七、如何讓 AES＋CKRS＋CNPGP 自動避免再次發生這類問題？ |
| L1148 | 八、建議新增的工程驗收門禁 |
| L1169 | 九、對 CNPGP 現有藍圖的修補規劃 |
| L1190 | 十、最終鑑定裁決 |
| L1216 | 十一、建議下一步 |
| L1230 | Prompt: |
| L1247 | Response: |
| L1285 | CNPGP 藍圖外部工具整合完整性鑑定報告 |
| L1291 | 一、核心鑑定結論 |
| L1345 | 二、前述外部工具逐項交叉比對 |
| L1349 | 2.1 AI AGENT 遊戲製作 Skills／Plugin |
| L1382 | 2.2 CNPGP 核心程序化遊戲生產工具 |
| L1423 | 2.3 遊戲 Runtime、AI、物理與尋路 |
| L1467 | 2.4 程序化音效、音樂及 VFX |
| L1488 | 2.5 Observatory、Game QA 與真實遊戲試玩 |
| L1526 | 2.6 DOGFOOD、自我演進、供應鏈及工具治理 |
| L1558 | 三、藍圖到底有沒有建立外部工具整合機制？ |
| L1562 | 3.1 CAC-11 Provider 協作契約 |
| L1570 | 3.2 Capability Provider Registry |
| L1591 | 3.3 Provider 生命週期 |
| L1599 | 3.4 通用 Adapter 程式設計 |
| L1639 | 四、八個核心 Skills 是否已經整合外部工具？ |
| L1664 | 五、Stack、Profile、HARNESS、JIT 整合完整性 |
| L1684 | 關鍵反證：藍圖自己已承認尚未完成工具工程整合 |
| L1705 | 六、前一回合提出的補強方案，有多少已經存在？ |
| L1734 | 七、真正需要補強的七項工程義務 |
| L1736 | 7.1 完整 Capability Coverage Matrix |
| L1768 | 7.2 逐工具 Reuse／Adapt／Build 裁決 |
| L1793 | 7.3 個別 Provider 完整規格 |
| L1838 | 7.4 Skill 與 Provider 自動調用映射 |
| L1864 | 7.5 外部工具專屬驗收 |
| L1882 | 7.6 完整工具歷史及選型證據 |
| L1888 | 7.7 Reuse-First 強制施工門禁 |
| L1900 | 八、是否需要大幅修改《CNPGP\_藍圖.md》？ |
| L1931 | 九、客觀鑑定與最終裁決 |
| L1955 | 十、本次 CKRS 研究狀態及限制 |
| L1972 | 十一、最終建議 |
| L1988 | Prompt: |
| L2005 | Response: |
| L2269 | 一、已確認：GitHub 上的 CNPGP 不再只是藍圖 |
| L2294 | 二、藍圖與 Repo 實作：逐項對照 |
| L2341 | 三、前輪推薦的外部工具：實際導入鑑定 |
| L2389 | 四、2026 年 11 月以後外部技術交叉比對 |
| L2409 | 五、Repo 中真正有價值的實作 |
| L2463 | 六、發現的主要規格與實作差異 |
| L2522 | 七、最小差異工程修補規劃 |
| L2546 | 八、最終高信心度裁決 |
| L2575 | 九、最後結論 |

#### CNPGP_升級_討論.md

總行數 10460。SHA256 70fa2f527cb7676d61145dce0a0c33b6a2232b8a85846c8c76e11812e9719189。

| 原始行號 | 主要標題 |
|---|---|
| L1 | CNPGP_升級 |
| L9 | Prompt: |
| L26 | Response: |
| L50 | CNPGP「AI CODE NATIVE」遊戲美術架構再鑑定報告 |
| L52 | 2.5D像素美術與DuneCrawl式2D手繪投影＋3D混合美術的技術路線比較 |
| L70 | 一、重新鑑定後的核心裁決 |
| L80 | 重新鑑定結果 |
| L102 | 二、最新研究資料與時間範圍鑑定 |
| L163 | 三、前回合評估模型的主要盲點 |
| L213 | 四、為什麼DuneCrawl式美術架構與AI CODE NATIVE高度契合？ |
| L327 | 五、為什麼傳統像素美術不一定更適合AI Coding Agent？ |
| L353 | 角色動畫資產規模計算器 |
| L406 | 六、關鍵反證：像素美術也能採用3D CODE NATIVE生產 |
| L474 | 七、重新建立CNPGP的技術適配性評估模型 |
| L546 | 八、CNPGP最佳長期架構：程序化資產核心＋多渲染後端 |
| L634 | 九、建議CNPGP修正後的工程發展路線 |
| L710 | 十、與前回合鑑定結果的整合及修正 |
| L740 | 十一、客觀反證與信心度鑑定 |
| L776 | 十二、最終專業裁決 |
| L806 | CNPGP應優先建立DuneCrawl式混合架構的底層程序化能力 |
| L856 | Prompt: |
| L879 | Response: |
| L896 | CNPGP 升級技術研究與工程選型報告 |
| L898 | AI Code-Native Procedural Game Production Framework：DuneCrawl 類型原創遊戲的 Agent E2E 自動化製作 |
| L902 | 一、研究目標與工程選型原則 |
| L918 | 二、2026年11月以後的AI遊戲製作技術趨勢 |
| L962 | 最佳系統的不同遊戲階段表現 |
| L974 | 三、值得CNPGP逆向技術學習的熱門遊戲 |
| L1133 | 四、外界現有AI遊戲製作工具：核心選型 |
| L1143 | Godogen |
| L1147 | 約 7,300 Stars |
| L1187 | Godot Agent Kit |
| L1228 | WASD Engine |
| L1262 | Draum |
| L1288 | ThreeDog.js |
| L1310 | ThreeNative |
| L1314 | 125 票 |
| L1334 | PICG / PCG-AI |
| L1350 | 五、外部AI Game Harness整體選型矩陣 |
| L1392 | 六、遊戲引擎選型：Godot、Three.js、Babylon.js、Unity、Bevy |
| L1418 | Godot 4＋Typed GDScript |
| L1430 | Three.js |
| L1442 | 七、如何以最少工程量建立DuneCrawl式美術？ |
| L1454 | CNPGP原生混合美術生產流程 |
| L1506 | 八、應直接整合的成熟外部工具鏈 |
| L1574 | 九、CNPGP哪些功能應自研？哪些絕對不應重複開發？ |
| L1607 | 首版工程資源配置建議 |
| L1621 | 十、CNPGP首版最佳升級架構 |
| L1692 | 十一、如何建立真正的AI Code-Native美術資產？ |
| L1799 | 十二、首版美術風格規格：DuneCrawl-inspired，而非複製DuneCrawl |
| L1845 | Painted Frontier v1 |
| L1853 | 45° |
| L1857 | 35° |
| L1861 | 25° |
| L1865 | 3階色塊 |
| L1875 | 十三、Agent E2E全自動開發方法論 |
| L1908 | 十四、首版DEMO應製作什麼？ |
| L1985 | 十五、首版工程開發順序與時間規劃 |
| L1989 | 首版工程排程預算 |
| L2009 | 十六、如何鑑定Agent真的完成了E2E全自動開發？ |
| L2048 | 1080p |
| L2056 | 30+ |
| L2060 | 5-10分鐘 |
| L2066 | DEMO E2E驗收清單 |
| L2082 | 十七、近期技術社群經驗與專業方法論整合 |
| L2135 | 十八、CNPGP升級前後的產品定位 |
| L2163 | 十九、客觀反證、研究限制與信心度 |
| L2198 | 二十、最終專業裁決 |
| L2200 | 20.1 最值得CNPGP學習的五款遊戲 |
| L2232 | 20.2 最推薦的首版外部技術組合 |
| L2234 | 20.3 最終架構選型 |
| L2270 | Prompt: |
| L2293 | Response: |
| L2337 | CNPGP 深度技術研究與升級鑑定報告 |
| L2339 | DuneCrawl × Hades I-II 雙核心美術、AI Code-Native Hybrid 與自主美術品質審查 |
| L2359 | 一、核心美術的業界命名與標準化 |
| L2444 | 二、CNPGP應採用的標準化美術命名 |
| L2450 | Stylized Illustrative 2D/3D Hybrid Game Art |
| L2507 | 三、2026年11月以後的最新研究：對CNPGP美術生產的直接影響 |
| L2535 | 最佳模型的迭代改善 |
| L2641 | 四、重要反證：AI目前不能完全取代專業美術總監 |
| L2649 | 跨三次候選順序變換，正確選出最佳與最差作品的比例 |
| L2675 | 五、重新鑑定CNPGP現有架構：是否需要重構？ |
| L2776 | 六、100%直線最短路線：CNPGP應如何升級？ |
| L2855 | 七、建立真正的AI Code-Native美術資產生產能力 |
| L2857 | 7.1 Code-Native不等於所有圖像必須由純程式碼逐像素繪製 |
| L2867 | 傳統美術製作與CNPGP Hybrid生產的對應 |
| L2920 | 八、最新外部工具與現有成熟工具的整合選型 |
| L2989 | 九、CNPGP最重要的新增能力：Art Direction &amp; Visual Quality Assurance |
| L3001 | 9.1 七層美術品質審查架構 |
| L3009 | 十、L0：如何確保符合用戶原意與範例？ |
| L3114 | 十一、L1：客觀技術美術檢查 |
| L3147 | 十二、L2與L3：如何真正檢查「風格」與「美感」？ |
| L3240 | 十三、CNPGP美術品質評分與硬性Gate |
| L3292 | / 100 |
| L3306 | 十四、L4與L5：場景美感與實際遊玩審查 |
| L3389 | 十五、L6：視覺回歸與Agent自動修正閉環 |
| L3481 | 十六、如何以最少工程量實作完整美術Multi-Oracle？ |
| L3496 | 16.1 各種視覺評估技術的正確用途 |
| L3514 | 16.2 建立真正的獨立審查 |
| L3540 | 十七、建立CNPGP自己的Golden Art Library |
| L3609 | 十八、CNPGP最小必要工程變更清單 |
| L3692 | 十九、100%直線升級的工程順序 |
| L3722 | 二十、工程優先級與範圍控制 |
| L3739 | 二十一、研究來源交叉比對與最終證據鑑定 |
| L3777 | 二十二、CKRS研究執行狀態與限制 |
| L3808 | 二十三、最終專業鑑定與高信心度裁決 |
| L3810 | 裁決一：業界美術命名 |
| L3844 | 裁決二：CNPGP不需要整體重構 |
| L3863 | 裁決三：真正的AI美術審查不能只依靠AI美感打分 |
| L3873 | 二十四、CNPGP建議最終產品架構 |
| L3875 | CNPGP |
| L3911 | 最終結論 |
| L3923 | Prompt: |
| L3947 | Response: |
| L3964 | CNPGP × AES 雙核心協作與 SBB 美術資源優先複用研究報告 |
| L3968 | 一、核心架構裁決 |
| L3982 | 二、現有AES能力與CNPGP的權責重新鑑定 |
| L4009 | 三、CNPGP × AES的最佳整體架構 |
| L4055 | CNPGP |
| L4086 | 四、前回合CNPGP升級規劃的去重鑑定 |
| L4126 | 五、薄契約協作：CNPGP究竟需要新增什麼？ |
| L4128 | 5.1 採用Domain Adapter，而非建立新的中介控制平台 |
| L4153 | 5.2 建議四個邏輯交接面 |
| L4170 | 5.3 CNPGP不應再建立的通用功能 |
| L4191 | 六、SBB如何成為CNPGP的美術生產核心原則？ |
| L4193 | 6.1 還原SBB的原始設計意圖 |
| L4215 | 6.2 SBB的遊戲美術領域擴充 |
| L4231 | 七、每次製作美術資產之前的CKRS＋SBB多輪深度研究 |
| L4233 | 7.1 建議採用三輪研究策略 |
| L4279 | 八、每個資產都深度研究三輪，是否符合最短工程路線？ |
| L4322 | 九、CNPGP美術資源的七層複用優先順序 |
| L4346 | 十、2026年11月1日以後的最新外部研究成果 |
| L4350 | 10.1 Godot美術資源搜尋與匯入指南 |
| L4362 | 10.2 Cosmo Tree Gen：直接複用程序化植物生成能力 |
| L4380 | 10.3 Easy Props：近期程序化環境資產工具 |
| L4396 | 10.4 NatureBlocks：現成風格化環境資產與工具 |
| L4416 | 十一、近期檢索到的Code-Native美術生產方案 |
| L4452 | 十二、CNPGP應優先搜尋的成熟外部美術資源 |
| L4456 | 12.1 3D模型、角色與環境資產 |
| L4506 | 12.2 依資產類型建立搜尋來源矩陣 |
| L4531 | 十三、如何合法且有效地「逆向」外部美術資源？ |
| L4552 | 13.1 最值得複用的通常是資產結構，而非最終外觀 |
| L4576 | 十四、SBB如何鑑定外部資源的「最新、高熱度、成熟度」？ |
| L4609 | 14.2 Hard Gates不能被高分抵銷 |
| L4628 | 十五、SBB四種技術狀態必須延用 |
| L4647 | 十六、完整美術生產閉環：CKRS＋SBB＋CNPGP＋AD-VQA |
| L4657 | 十七、薄契約的具體資料設計 |
| L4661 | 17.1 CNPGP美術需求 |
| L4700 | 17.2 SBB取得決策 |
| L4729 | 17.3 薄契約必須綁定同一資產版本 |
| L4751 | 十八、實際應用案例：DuneCrawl式手繪建築 |
| L4783 | 十九、實際應用案例：Hades式角色與戰鬥美術 |
| L4814 | 二十、CNPGP資產政策必須進行的局部升級 |
| L4840 | 二十一、如何最大化複用而不破壞Code-Native？ |
| L4864 | 二十二、CNPGP的複用效率應如何評估？ |
| L4895 | 小時 |
| L4899 | 小時 |
| L4909 | 二十三、最短工程升級施工順序 |
| L4929 | 23.1 需要新增的最小工程內容 |
| L4946 | 二十四、建議的CNPGP正式產品定位 |
| L4950 | CNPGP |
| L4970 | 二十五、研究證據、限制與CKRS執行狀態 |
| L5013 | 二十六、最終專業鑑定與高信心度裁決 |
| L5036 | 二十七、整合前回合後的CNPGP最終目標架構 |
| L5038 | AES |
| L5054 | CNPGP |
| L5074 | 最終結論 |
| L5086 | Prompt: |
| L5111 | Response: |
| L5139 | CNPGP 全生命週期 AI 自動化遊戲生產 × CKRS × SBB 研究與架構升級報告 |
| L5143 | 一、核心鑑定：你的設計原意是否正確？ |
| L5175 | 二、2026年11月1日以後的外部研究與技術趨勢 |
| L5179 | 2.1 Wharton：完整AI遊戲生產流程研究 |
| L5209 | 2.2 3AGameFactory-GameBench：全週期AI遊戲製作研究 |
| L5240 | 2.3 3D GameDev Arena：從零自主開發的實際成本 |
| L5258 | 約 1,000 |
| L5262 | 21.3 億 |
| L5284 | 2.4 近期實務教學：AI Agent＋既有引擎＋專業工具 |
| L5305 | 三、最新AI遊戲製作技術社群的共同方向 |
| L5329 | 四、重新定義CNPGP的「全域遊戲資產」 |
| L5341 | 4.1 全生命週期遊戲生產資產分類 |
| L5364 | 4.2 遊戲設計本身也是可研究及複用的資產 |
| L5387 | 五、全域SBB是否具有高可落地性及高價值？ |
| L5389 | 5.1 分領域鑑定 |
| L5414 | 5.2 最有價值的生產模式 |
| L5432 | 六、外界是否已經存在可直接複用的AI遊戲製作輪子？ |
| L5438 | 6.1 Godogen：自主AI遊戲開發框架 |
| L5440 | Godogen |
| L5446 | 7.3k |
| L5495 | 6.2 Godot Agent Kit：遊戲操作、資產搜尋及QA工具 |
| L5525 | 6.3 Godot Game Skills：可複用遊戲製作經驗 |
| L5552 | 6.4 Godot AI Game Workflow：完整生產契約與可玩版本 |
| L5581 | 6.5 Godot MCP：實際遊玩及結構化遊戲狀態 |
| L5603 | 6.6 2026年12月近期Godot AI工具 |
| L5619 | 七、遊戲玩法及通用系統：現成開源輪子的複用鑑定 |
| L5625 | 7.1 本回合進一步取得的遊戲系統開源方案 |
| L5633 | 3.2k |
| L5673 | 八、CNPGP全生命週期外部資源搜尋矩陣 |
| L5747 | 九、研究反證：為什麼不能直接複用所有現成遊戲系統？ |
| L5751 | 9.1 CEGame-Bench |
| L5763 | 9.2 VibeGame |
| L5777 | 9.3 OpenGame |
| L5794 | 9.4 GameDevBench |
| L5818 | 十、最佳架構規劃：全生命週期 Reuse-First CNPGP |
| L5872 | CNPGP |
| L5888 | 10.1 三個架構層次 |
| L5900 | 十一、全域SBB政策：每個生產工作包都必須先取得決策 |
| L5919 | 11.1 七層複用優先順序 |
| L5925 | 十二、CKRS＋SBB多輪深度研究的最佳執行方式 |
| L5929 | 12.1 四種研究深度 |
| L5940 | 12.2 R2／R3三輪深度研究 |
| L5962 | 12.3 為什麼不是每個細節都重新研究三輪？ |
| L6010 | 輪 |
| L6014 | 輪 |
| L6024 | 十三、全生命週期遊戲生產Pipeline |
| L6053 | 十四、玩法設計的SBB：避免AI自行發明低品質遊戲機制 |
| L6061 | 14.1 以DuneCrawl × Hades方向為例 |
| L6094 | 十五、將AD-VQA擴展為完整遊戲品質驗收能力 |
| L6119 | 15.1 不應自行重造驗收底層工具 |
| L6135 | 15.2 遊戲趣味性不能只靠程式化Oracle裁決 |
| L6155 | 十六、跨遊戲的Golden Production Library |
| L6195 | 十七、外部資源「最新、高熱度、成熟度」的正式選型方法 |
| L6201 | 17.1 建議SBB全域評選Rubric |
| L6234 | 17.3 強制Hard Gates |
| L6251 | 十八、如何合法複用或逆向整個遊戲的各環節？ |
| L6272 | 十九、具體生產案例：AI製作一款原創俯視角動作RPG |
| L6278 | 19.1 遊戲需求與外部資源複用 |
| L6307 | 二十、與AES雙核心的薄契約最終整合 |
| L6334 | 20.1 最小邏輯交接契約 |
| L6369 | 二十一、最高效率化的真正衡量方式 |
| L6411 | 二十二、不同AI遊戲製作架構的交叉評估 |
| L6436 | 二十三、最短工程升級施工規劃 |
| L6477 | 二十四、外部工具導入的優先級裁決 |
| L6501 | 二十五、CNPGP未來的產品定位 |
| L6505 | CNPGP |
| L6527 | 二十六、CKRS研究執行狀態及證據限制 |
| L6563 | 二十七、最終高信心度鑑定 |
| L6585 | 二十八、最終結論 |
| L6597 | Research Before Design |
| L6601 | Search Before Build |
| L6605 | Reuse Before Reinvention |
| L6609 | Adapt Before Rebuild |
| L6613 | Build Only the Necessary Delta |
| L6617 | Play Before Acceptance |
| L6621 | Learn Before the Next Game |
| L6629 | Prompt: |
| L6650 | Response: |
| L6699 | CNPGP 新版全生命週期外部工具鏈總表暨舊版工具整合重新鑑定報告 |
| L6703 | 一、核心鑑定與最終選型方向 |
| L6729 | 二、本次研究依據及工具選型原則 |
| L6755 | 三、近期外部研究對新版工具鏈的重大影響 |
| L6757 | 3.1 Wharton：避免AI框架過度工程化 |
| L6779 | 3.2 Godogen：高度符合新版CNPGP的薄Skills架構 |
| L6798 | 3.3 GameFactory-3A：舊版最值得保留的跨引擎生產工具之一 |
| L6825 | 3.4 近期Godot實務：真實遊玩能力是必要底座 |
| L6837 | 四、新版CNPGP外部工具鏈整體架構 |
| L6845 | CNPGP |
| L6877 | 五、新版CNPGP外部工具鏈總表 |
| L6881 | 5.1 Agent、研究、工程及基礎工具鏈 |
| L6901 | 5.2 AI遊戲製作專業Skills及工作流 |
| L6925 | 5.3 遊戲引擎及Runtime工具鏈 |
| L6955 | 5.4 3D程序化建模、幾何及場景生產 |
| L6984 | 5.5 Hybrid手繪美術、材質、Shader及貼圖 |
| L7007 | 5.6 角色、骨架、動畫及動作生成 |
| L7025 | 5.7 遊戲玩法、AI、物理及通用系統 |
| L7057 | 5.8 關卡、內容、遊戲設計及數值工具 |
| L7081 | 5.9 UI、VFX、音效及音樂 |
| L7104 | 5.10 外部合法資產資源庫 |
| L7125 | 5.11 AI生成模型及外部服務 |
| L7154 | 5.12 AI遊戲操作、Runtime觀測及自動化遊玩 |
| L7185 | 5.13 測試、品質驗收及效能工具 |
| L7212 | 5.14 Agent觀測、RCA及持續演進 |
| L7231 | 5.15 供應鏈、版本、授權、建置及發布 |
| L7259 | 六、舊版《CNPGP 藍圖外部工具整合\_討論》逐項重新鑑定 |
| L7267 | 6.1 舊版AI遊戲製作Skills及框架 |
| L7289 | 6.2 舊版Runtime及Web技術 |
| L7305 | 6.3 舊版程序化幾何及資產工具 |
| L7367 | 6.4 舊版物理、AI及遊戲系統 |
| L7384 | 6.5 舊版音訊、Shader及VFX |
| L7397 | 6.6 舊版測試、觀測及QA工具 |
| L7416 | 6.7 舊版觀測、供應鏈及演進工具 |
| L7439 | 七、舊版工具中最值得重新提升優先級的項目 |
| L7477 | 八、近期值得額外關注的Web工具：ThreeDog.js |
| L7503 | 九、舊版其他工具補遺及去重鑑定 |
| L7527 | 十、整合AES三份升級藍圖：哪些工具不應由CNPGP重複導入？ |
| L7533 | 10.1 CKRS共用研究工具 |
| L7560 | 10.2 PA-ASES共用工程工具 |
| L7584 | 十一、最終建議：建立四種工具鏈Profile |
| L7590 | Profile A - Core |
| L7598 | Profile B - Godot Hybrid 3D |
| L7606 | Profile C - Web Code-Native |
| L7614 | Profile D - Extended Production |
| L7635 | 十二、首款類DuneCrawl DEMO：實際應優先安裝哪些工具？ |
| L7641 | 12.1 建議首批生產Stack |
| L7670 | 12.2 第二批按需導入 |
| L7690 | 十三、工具整合施工方式：避免再次只完成藍圖、沒有實際生產能力 |
| L7708 | 13.1 每項外部工具的最小整合契約 |
| L7728 | 13.2 實際整合優先順序 |
| L7747 | 十四、哪些工具絕對不應在首版重複建造？ |
| L7771 | CNPGP真正值得自行建設的能力 |
| L7787 | 十五、工具鏈架構方案交叉評估 |
| L7812 | 十六、最終工具鏈選型摘要 |
| L7864 | 十七、CKRS研究執行狀態及證據限制 |
| L7903 | 十八、最終高信心度鑑定 |
| L7925 | 十九、最終結論 |
| L7941 | Prompt: |
| L7968 | Response: |
| L7992 | CNPGP 全AI自主遊戲生產全生命週期研究、能力覆蓋鑑定暨最佳工程規劃報告 |
| L8002 | 一、核心鑑定 |
| L8025 | 二、2026年11月以後最新AI遊戲製作研究與實務交叉比對 |
| L8029 | 2.1 Wharton：六個月AI遊戲生產實務研究 |
| L8054 | 2.2 3AGameFactory-GameBench：完整遊戲生產能力評估 |
| L8064 | 2.3 GameAtlas：專業遊戲製作階段化驗收 |
| L8078 | 2.4 GameEvoBench：遊戲需求持續演進及回歸驗收 |
| L8090 | 2.5 研究綜合判定 |
| L8107 | 2.6 現成端到端遊戲生產方案：哪些值得直接複用？ |
| L8136 | 三、遊戲設計開發實作--全生命週期環節總表 |
| L8164 | 3.1 八大宏觀生命週期 |
| L8181 | 階段A：Discovery &amp; Concept--遊戲構想及前期研究 |
| L8211 | 階段B：Pre-production--遊戲前期設計及生產規劃 |
| L8265 | 階段C：Prototyping &amp; Vertical Slice--白模原型及垂直切片 |
| L8299 | 階段D：Production--正式遊戲生產 |
| L8353 | 階段E：Integration &amp; Polish--整合及專業遊戲體驗打磨 |
| L8387 | 階段F：Quality Assurance--全遊戲品質驗收 |
| L8429 | 階段G：Release Engineering--可發布試玩版本製作 |
| L8459 | 階段H：Delivery &amp; Evolution--交付及持續演進 |
| L8477 | 四、CNPGP＋前回合全工具鏈，能否完整覆蓋上述100項生產工作？ |
| L8479 | 4.1 鑑定標準 |
| L8491 | 4.2 二十個生產環節能力覆蓋總表 |
| L8543 | 五、前回合外部工具鏈需要補充哪些能力？ |
| L8549 | 5.1 專業遊戲設計知識及方法庫 |
| L8568 | 5.2 遊戲設計品質審查 |
| L8591 | 5.3 專業美術及美感審查 |
| L8611 | 5.4 真實自主遊玩能力 |
| L8632 | 5.5 遊戲體驗品質審查 |
| L8657 | 5.6 可發布遊戲交付能力 |
| L8678 | 六、最佳規劃：CNPGP全生命週期自主生產架構 |
| L8712 | 完整可發布試玩級DEMO |
| L8726 | 七、100項工作是否需要變成100個固定工作流節點？ |
| L8764 | 八、建議使用七個里程碑品質閘門 |
| L8784 | 九、如何實現真正的「一句話構想 → AI全自動生產」？ |
| L8786 | 9.1 一句話構想不是完整規格 |
| L8804 | 9.2 建立自主設計決策契約 |
| L8821 | 9.3 自主生產運作方式 |
| L8863 | 十、CNPGP全自動生產的關鍵：四種自主修正閉環 |
| L8895 | 十一、現有八個CNPGP Skills是否需要大幅重構？ |
| L8912 | 建議新增的主要工件 |
| L8934 | 十二、完整可發布試玩級DEMO的正式定義 |
| L8951 | 12.1 DEMO必要交付標準 |
| L8980 | 12.2 自主生產與品質證明必須分開 |
| L8998 | 十三、全AI自主生產的可落地性及價值評估 |
| L9000 | 13.1 技術可落地性 |
| L9023 | 13.2 產品及工程價值 |
| L9033 | 十四、哪些能力已有成熟輪子，哪些才值得CNPGP自行建設？ |
| L9035 | 14.1 外部成熟能力直接複用 |
| L9059 | 14.2 CNPGP自身應集中建設的領域能力 |
| L9077 | 十五、最佳工程升級施工路線 |
| L9102 | 十六、如何證明CNPGP真正達成全AI全自動遊戲生產？ |
| L9120 | 16.1 建議使用三種不同原創遊戲進行資格驗證 |
| L9142 | 16.2 生產成效應採集的指標 |
| L9165 | 十七、與用戶設計原意及外部實務做法的一致性鑑定 |
| L9188 | 十八、CKRS研究執行狀態及證據限制 |
| L9220 | 十九、最終高信心度裁決總表 |
| L9243 | 二十、最終結論及推薦產品定位 |
| L9259 | One-line Game Idea |
| L9275 | Release-ready Playable Demo |
| L9289 | Prompt: |
| L9311 | Response: |
| L9332 | CNPGP 驅動開發方法論、非專業用戶需求探索暨 Steam 首版專業試玩 DEMO 品質規範研究報告 |
| L9338 | 一、核心鑑定與推薦方向 |
| L9364 | 二、第一項研究：CNPGP應導入哪些驅動開發方法論？ |
| L9366 | 2.1 最新AI遊戲製作研究的主要發現 |
| L9412 | 2.2 AI Agent Coding驅動開發方法論完整比較 |
| L9445 | 2.3 AES與AES-PA-ASES是否已足以承接上述方法論？ |
| L9487 | 三、CNPGP真正需要補充的遊戲領域驅動開發方法 |
| L9505 | 3.1 最佳架構：通用方法論與遊戲領域方法論分離 |
| L9521 | 3.2 TDD不應成為全遊戲唯一驅動方法 |
| L9542 | 四、第二項研究：Matt Skills - Grill Me的導入價值與最佳適配方式 |
| L9544 | 4.1 Grill Me原始方法鑑定 |
| L9585 | 五、最佳方案：Grill Me × OIRP × AI專業遊戲製作人 |
| L9593 | 5.1 原始Grill Me與CNPGP適配版比較 |
| L9608 | 5.2 非專業用戶只應確認哪些問題？ |
| L9631 | 5.3 不應要求非專業用戶回答的問題 |
| L9655 | 六、AI如何自主補充設計缺口？ |
| L9667 | 6.1 五大自主設計原則 |
| L9681 | 6.2 多向飛輪的實際遊戲設計示例 |
| L9706 | 6.3 自主設計缺口補全的正式處理方式 |
| L9721 | 6.4 Grill Me的最佳整合位置 |
| L9738 | 七、第三項研究：如何建立專業獨立遊戲製作等級的首版DEMO品質SPEC？ |
| L9746 | 7.1 Steam官方對DEMO的品質要求 |
| L9774 | 八、正式推薦：CNPGP Professional Demo Quality Specification |
| L9788 | 8.1 PDQS四層品質結構 |
| L9798 | 九、PDQS專業DEMO品質規範完整總表 |
| L9804 | Q01｜產品原意及核心特色 |
| L9816 | Q02｜第一印象及初次玩家體驗 |
| L9828 | Q03｜核心玩法及遊戲設計 |
| L9838 | Q04｜操作手感及遊戲回饋 |
| L9850 | Q05｜內容完整性及節奏 |
| L9860 | Q06｜美術方向及專業視覺品質 |
| L9872 | Q07｜動畫、特效及音訊 |
| L9884 | Q08｜UI、UX及基本無障礙 |
| L9894 | Q09｜挑戰公平性、平衡及玩家自主性 |
| L9904 | Q10｜技術品質及效能 |
| L9914 | Q11｜Steam發布及玩家預期管理 |
| L9926 | Q12｜整體完成度及產品吸引力 |
| L9940 | 十、如何建立不依賴訪談的業界專業品質基準？ |
| L9948 | 10.1 採用三層品質基準 |
| L9962 | 10.2 Genre Quality Profile如何自主形成？ |
| L9978 | 10.3 參考作品不能只選頂級獨立遊戲 |
| L10000 | 十一、不同遊戲類型的專業DEMO最低內容要求 |
| L10027 | 十二、如何讓AI真正知道「品質已達標」？ |
| L10033 | 12.1 四類驗收Oracle |
| L10044 | 12.2 PDQS與現有品質體系映射 |
| L10065 | 十三、PDQS建議量化評分制度 |
| L10075 | 13.1 品質領域權重 |
| L10087 | 13.2 建議發布資格 |
| L10109 | 13.3 互動式品質驗收示例 |
| L10115 | / 100 |
| L10129 | 十四、PDQS不可妥協的Hard Gates |
| L10157 | 十五、如何不經訪談，自動驗收遊戲的專業品質？ |
| L10159 | 15.1 建議採用多證據交叉驗收 |
| L10174 | 15.2 AI品質審查應避免自我評分偏差 |
| L10189 | 15.3 品質比較不等於AI猜測玩家喜好 |
| L10205 | 十六、如何讓PDQS從生產起點就開始驅動開發？ |
| L10232 | 十七、整合三項研究後的新版CNPGP最佳全生命週期 |
| L10282 | 十八、現有八個CNPGP Skills的最小升級規劃 |
| L10295 | 18.1 建議新增的領域工件 |
| L10313 | 十九、最佳施工優先順序 |
| L10335 | 二十、外部現成輪子複用裁決總表 |
| L10361 | 二十一、CKRS研究執行狀態及證據限制 |
| L10395 | 二十二、最終高信心度裁決 |
| L10423 | 二十三、最終推薦：CNPGP三大新增領域能力 |

### D.2 交付判定

本文件所有新提案未進 canonical AMBP；需依 Phase gate 逐項驗證，尤其不可把缺源/雙來源/實際 runtime/獨立 reviewer 自動歸為 PASS。原附件史料有不同時點，已在 §3 明確針對版本/權威分離；不存在「全部證據均已驗證」的宣稱。施工優先序 T-U00→U01→U02/U03→U04→U05/U06→U07→U08→U09/U10→U11，先關 critical CRs，從 Godot vertical slice 真實開始，不等待所有候選工具裝齊。


### D.3 直接檔案定位／CKRS coverage audit 格式

- 《CNPGP_升級_討論.md》: 8175-8476 — 實際行號範圍，見 §5、附錄對應。
- 《CNPGP 藍圖外部工具整合_討論.md》: 1734-1900 — 實際行號範圍，見 §5、附錄對應。
- 《AES-CKRS_升級藍圖.md》: 134-305 — 實際行號範圍，見 §5、附錄對應。
- 《AES-PA-ASES_升級藍圖.md》: 135-305 — 實際行號範圍，見 §5、附錄對應。
- 《AES_全域藍圖.md》: 161-393 — 實際行號範圍，見 §5、附錄對應。

機械定位：file:CNPGP_升級_討論.md:8175-8476
file:AES-CKRS_升級藍圖.md:134-305
file:AES-PA-ASES_升級藍圖.md:135-305
file:AES_全域藍圖.md:161-393

### D.4 本輪最小可重放檢查結果

- 機械抽取檢查：100 lifecycle rows、60 PDQS rows、15 HG rows、225 前回合新版工具跨領域列（含重複）、72 舊版工具列；JSON 可被 Python parser 解析；Python guard 語法 AST 通過。
- 實際抽出 §6.2 guard，以隔離臨時 synthetic artifact 進行 1 正向 + 6 負向測試：缺 gate、gate FAIL、Q04 低於底線、錯 subject、越權 path、錯 evidence hash，均按預期拒絕。這不是實際產品或任何 Godot 交付成果。
- CKRS strict report-audit 曾因未使用可機械解析 file locator 拒絕，補充原始路徑範圍後通過機械檢查，5/5 source filenames、全部 5 requested dimensions 可定位；四個 file locators 實際驗證，含空格 N2 路徑仍以人可讀書名/行號引用。注意此稽核不是逐條語義驗證。
- CKRS JIT O0–O3 DONE、O4 WAITING_GAP_CLOSURE，原始 CNPGP 手稿、獨立直接來源及全 repo tree 缺口尚未封閉；O5–O8 不宣稱 COMPLETE。資料已取得但 final technical evidence CLAIM 仍 LIMITED；本藍圖最終 gate FAIL-CLOSED，不以檔案稽核通過取代正式測試。
