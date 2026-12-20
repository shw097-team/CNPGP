# AES × CNPGP_E2E＋DOGFOOD＋雙LOOP｜完整工程執行方案

> 版本：2026.12.21-r1｜文件狀態：ENGINEERING_EXECUTION_CANDIDATE｜研究基準：2026-12-21（Asia/Taipei）  
> 適用：Codex native host、AES v0.5.0/r6、待施工 CNPGP、原創遊戲工程。  
> 本文件是交付給 Codex 的施工與驗收 Runbook，非已編譯 AMBP、非正式授權、非已執行 E2E、非產品發布證明。  
> 規範用詞：MUST／禁止為本方案候選硬閘；SHOULD 為預設；MAY 為授權範圍內選項。採納本文件不自動解鎖既有 HOLD。

## 0. Summary｜總體裁決、交付目標與啟動方式

**裁決：採用 CNPGP 作為 AES 首次跨領域完整 E2E＋DOGFOOD 主測工程；採用 AES 治理式雙層閉環（AES-Governed Nested DOGFOOD LOOP）作為其首版演進架構。**

目的不是一次性測試插件，而是同時交付三個真正成果：

1. AES：真實 Codex 馬達下的授權、計畫、施工、證據、對帳、RCA、回歸、驗收、交付能力紀錄；未達正式資格者獨立列 HOLD。
2. CNPGP：可安裝、可重複使用、具八項 Skills、領域編譯轉接、生成、實跑視聽、玩家旅程與受管自迭代的通用遊戲生產引擎。
3. Game：完成原創異質 reference games 的完整交付旅程；其中實際生產阻斷由 AES 修補 CNPGP，新版接續**同一遊戲 Goal**，不是重開遊戲專案、另做樣板或換遊戲逃避缺陷。

**明確區分三個問題的答案：**

| 問題 | 鑑定 | 依據 |
|---|---|---|
| 是否適合做首測 | 採用，高信心架構選擇 | 真遊戲跨領域驗證控制、研究、實作、視聽、持久化及演進，比單純 CLI smoke 覆蓋廣 |
| AES/CNPGP 現在是否具完整 native 資格 | 否；CNPGP 正式實作不可查得，AES release 不等於 qualified | A1–A4、C §5.3；本輪更發現 CKRS tree mismatch |
| 本方案能否開始工程 | 可按 WP00 執行只讀准入、可逆隔離建置；正式受管施工須通過 G00 | Gate fail-closed；不要使用假收據 |
| 是否已完成首次 DOGFOOD | NO／NOT_RUN | 尚無遊戲實跑、原生 host attestation、真自然缺陷 RCA、恢復與交付 |
| 自主是否等於無限重試或自行發布 | 否 | 既有 AES RoundGuard／Owner 授權／Effect Ledger 為硬邊界 |

### 0.1 實際啟動指令（給 Codex 的任務單）

將本 MD、§1 的八份來源與經批准的 AES 安裝包掛入獨立工作區。向 Codex 提交下列任務；此文字不是放寬宿主權限的命令。

```text
以本 MD 為候選施工 Runbook；依現行 AGENTS、Owner scope、AES v0.5.0/r6
及 CNPGP 藍圖的權威順序執行 WP00。
讀取八份原件，確認 AES release commit、plugin tree、編譯器、FDE、CKRS、
host receipts、授權、Oracle 審查者。先輸出 baseline、capability 和 CR 狀態。
通過 G00 才使用真 PA compiler 產 AMBP 並綁原生 Goal/Plan；
由 AES 唯一調度，依本文件 WP、G00–09、T01–40、F01–12、NL01–15、
以及 kouya GDD gates 進行實際工作。
CNPGP 遊戲 LOOP 發生 B2/B3 阻斷時完成 checkpoint、隔離調查、RCA、
最小修補、真回歸、獨立准入，再以新 session 恢復原 Goal。
保留失敗、拒絕、UNKNOWN、回滾、預算歷史。不假造 API、grant、
測試、稽核與 host 證明；禁止自行改驗收或公開發布。
遇硬閘不足立即 HOLD 並回報最小解鎖材料；已授權獨立無風險工作可繼續。
交付每個實際成果的 immutable digest、raw receipts、manifest、驗收及 release decision。
```

## 1. Evidence｜來源清點、原意與權威

### 1.1 授權 corpus 與精確定位

本輪實際清點八份 Markdown，共 41,886 個換行計數；僅限本篇授權範圍。來源摘要是交叉對照，不把舊助理答覆當獨立原始證據。SHA-256 全值見附錄 B。

| ID／原始文件 | 位置／實質義務 | 交叉比對裁決 |
|---|---|---|
| P1 口牙爭霸_GDD.md | `file:project_sources/01-_GDD.md:124-145`、 `file:project_sources/01-_GDD.md:1164-1183` | D01–17 凍結衝突、G00–11 遊戲域唯一 gate、產品規則與最終旅程 |
| P2 口牙爭霸_核心玩法規格書.md | `file:project_sources/02-_-.md:198-784`、 `file:project_sources/02-_-.md:804-935` | 規則、不變量、反例、測項原 ID，不因引擎通過而免驗 |
| P3 口牙爭霸_討論.md | `file:project_sources/03-_-.md:9-35`、 `file:project_sources/03-_-.md:10236-10256`、 `file:project_sources/03-_-.md:14656-14675`、 `file:project_sources/03-_-.md:16022-16043` | 初始用戶意圖、低微操、高決策、熟悉化、程式主導、原創動物美術；歷史方案由後續修訂取代 |
| P4 口牙爭霸_AI遊戲製作_藍圖.md | `file:project_sources/04-_AI-_-.md:57-77`、 `file:project_sources/04-_AI-_-.md:606-778`、 `file:project_sources/04-_AI-_-.md:1317-1425` | 技術、美術、資產、供應鏈與舊 gates，保留工程義務；不再平行執行舊 G0–8 |
| P5 口牙爭霸_GCS討論.md | `file:project_sources/05-_GCS-.md:690-735`、 `file:project_sources/05-_GCS-.md:812-840`、 `file:project_sources/05-_GCS-.md:4035-4076`、 `file:project_sources/05-_GCS-.md:5547-5597` | 模擬試玩不是實機；後期 Prompt 修正卡牌、窗口、士氣、AI 權威 |
| C CNPGP_藍圖.md | `file:project_sources/06-CNPGP_-.md:134-192`、 `file:project_sources/06-CNPGP_-.md:367-392`、 `file:project_sources/06-CNPGP_-.md:793-890` | AES 單控制面、CAC、八 skills、四 PACK、G00–09、T01–40、雙異質、CR01–14 主契約 |
| D CNPGP_討論.md | `file:project_sources/07-CNPGP_-.md:9-31`、 `file:project_sources/07-CNPGP_-.md:855-875`、 `file:project_sources/07-CNPGP_-.md:2063-2079`、 `file:project_sources/07-CNPGP_-.md:3403-3427`、 `file:project_sources/07-CNPGP_-.md:4638-4656`、 `file:project_sources/07-CNPGP_-.md:6088-6108` | 六輪原意：重用 AES 全套、code-native、可視化、每次留證、全生命週期、自動 AES 接入 |
| X AES × CNPGP_E2E＋DOGFOOD+雙LOOP_討論.md（本輪附件） | §6–9，L446–725；雙 LOOP §5–10，L1121–1490；§14–18，L1650–1909 | 首測能力盤點、F01–12、三臂對照；B0–6、E01–12、NL01–15、六 CAC 子契約、checkpoint-restart-resume |
| N 本篇對話最新用戶任務 | 本輪明示整合全部、出完整工程執行方案與 MD | 本方案為同一份工程入口，不將歷史提案冒充 Owner 簽核 |

P3 15 輪 Prompt 的起點 L9/778/1716/2840/4085/5142/6289/7594/8738/10236/11485/13177/13691/14656/16022，對應 P4 §1.1/附錄 A 的 N01–15；P5 六輪起點 L9/812/1878/2788/4035/5547，D 六輪見上；營運交接應把這些段落逐條轉化為 ledger，而非重新採納當時所有 Response。不可取得歷史未掛載圖像、互動卡或遊戲原檔，明列 MISSING。

### 1.2 Authority Stack（按優先序）

1. 真實平台安全、授權、法律與 Owner 決策；沒有授權不寫遠端、不下載未核准工具、不升格。
2. 最新明示用戶意圖；Prompt 勝過同輪 Response。遊戲域以 P1/P2 修訂裁決 D01–17 為有效凍結，P4 舊衝突保留為歷史負例。
3. AES 原件的實際 release identity、schema、profile、控制契約與上游 freeze；其 runtime 能力不是本方案可覆寫的規則。
4. CNPGP 藍圖 CAC-01..12、G00..09、T01..40；本文件補上相容的新子契約，不另立同名權威。
5. 本 MD 候選工程 ADR、工作包、試驗門檻與工具 shortlist；正式採納經 Owner 或預授權決策政策。
6. 最新研究支持可借鑑機制，不能替代原始實測、授權及遊戲需求。

### 1.3 原意→施工義務→驗收追溯（Recommendation）

| 穩定 ID | 意圖／痛點 | 工程措施 | 驗收 |
|---|---|---|---|
| I01 | 最大化重用，不造第二個 AES | 3 baseline plugins、薄 domain adapters／實際 capability discovery | G00、T01–05、A01–08 |
| I02 | Code-native 高品質、代碼可重建 | CN-0..5、recipe 可核驗、原創視聽、依法鎖工具 | G02/05 T10–14/20–22 |
| I03 | 真正看遊戲、資產及操作 | asset/game observatory、real input、多 oracle | G03/06 T14–15/23–25 |
| I04 | 每次實際迭代留證 | failure + success receipts、Verified Experience、holdout | G08、T29–32、NL02/12 |
| I05 | 完整接收需求→GDD→AMBP→實作 | active/superseded/revoked ledger、四 PACK、exact-set | G01/04/07、T06–09/16–19/26–28 |
| I06 | CNPGP 自動啟用 AES 現有全功能 | active profile 單一、兼容與權限准入、能力矩陣 | G00、A01–16 |
| I07 | 跨遊戲泛用 | 兩個異質 reference 共用 core；game rules 不進 core | G08 T37、NL12 |
| I08 | 動態 DAG/JIT、反覆實跑自檢 | 真 AES PlanRevision、Loop A；adaptive bounded | G04–08 |
| I09 | 高完成度、不交粗糙 DEMO | 完整入口、教學、勝負、回饋、退出重玩、人類盲評 | G05–07 T38 |
| I10（X） | AES 首次 E2E＋DOGFOOD，涵蓋已准入全能力 | A01–16、F01–12、三臂試驗 | §8–10 |
| I11（X） | 真 CNPGP 阻斷自行介入、修補後繼續同遊戲 | B0–6、E01–12、CAC-06A/09A/10A–D | NL01–15 |
| I12（N） | 完整可用方案、單一 MD | 可施工 WP、接受/回復契約、交付清單 | 本文件 coverage audit |

實作的 100% 指固定 snapshot 內逐條需求有處置、active 需求有正反測項、撤銷需求有負測、無 mandatory 未解；不是對用戶心理、品質或全部歷史作 100% 保證。每個 requirement 用原 ID（如 R01–22），保留 source span、短引用、role、scope、precedence、strictness、status、supersedes、decision、acceptance_id、task_ref、evidence_ref。排除需有批准及 revision，分母不得任意縮小。

## 2. Findings｜AES 實際工程鑑定與新增阻斷

### 2.1 重新讀回的 GitHub 原件（2026-12-21）

- A1：[固定 SHA README](https://github.com/shw097-team/AES/blob/fcff6fd2fec0ae2b9625133dd9c8c408d26da652/README.md)，blob a1778623e126561083a921b39cc368c014b9bda4；§安裝、快速開始、R2 vNext、典型啟用、紅線、已知限制。AES 是 thin control plane，三 baseline plugins + active aes-joint + CLI，不新增第四個 AES 控制 plugin。
- A2：[Release v0.5.0](https://github.com/shw097-team/AES/releases/tag/v0.5.0)，2026-12-20 發布，AMBP 2026.12.20-r6，Owner v07/CR-AES-021 明示 MAIN_PRIMARY_RELEASED_V0_5_0；與 README 後段遺留的 P7-PG PLANNED 文句矛盾，以上位 release overlay 為準，R2-P8 仍 PLANNED。
- A3：[aes-joint.json 固定 SHA](https://github.com/shw097-team/AES/blob/fcff6fd2fec0ae2b9625133dd9c8c408d26da652/core/profiles/aes-joint.json)，blob eb20762dc9875650eddedfa600352dd927d7e067；正式 task source existing-openspec-working-change、Main canonical writer、mode 上限、ckrs tree、budget。
- A4：[CI run 50575854946](https://github.com/shw097-team/AES/actions/runs/50575854946)，candidate validation 成功，head SHA fcff6fd2fec0ae2b9625133dd9c8c408d26da652、Git tree 41beaf0b8c8f5e8c87914a4d76b662fa334bc03c。歷史討論讀回 145 passed / 1 skipped，但本輪未重跑；58 AC 之 57–58 尚 planned。這不是 native E2E 或正式資格。
- A5：[REPO-FREEZE-POLICY](https://github.com/shw097-team/AES/blob/fcff6fd2fec0ae2b9625133dd9c8c408d26da652/docs/REPO-FREEZE-POLICY.md)（本輪 README 明文引用，未重新讀全文）。系列 AES-PA-ASES、AES-CKRS 更新集中於 AES；上游 freeze。前回合 branch protection API 403，不推論未保護；本輪未重取。
- A6：GitHub API GET https://api.github.com/repos/shw097-team/CNPGP 回 404。表示指定位址不可取得，非斷言所有私人 repo 不存在。不能假定 CNPGP 已有可執行產品，須 Owner 確認工作區或授權創建。

### 2.2 Baseline lock（release metadata，不是本機下載校驗）

| 項目 | 固定值 |
|---|---|
| AES | 0.5.0，AMBP 2026.12.20-r6，commit fcff6fd2fec0ae2b9625133dd9c8c408d26da652 |
| Plugin ZIP | aes-0.5.0-plugin.zip，147580 bytes，SHA256 a55bdf8e3a6d1df89b2cdcc6fd2e65b26e627addb1838def474e32ecae17d674 |
| Full ZIP | aes-0.5.0-full.zip，964780 bytes，SHA256 c93a6af12c010d823bbe582aa119d55a92077c9adb392358fde5d4c8de797768 |
| Wheel | aes_stack-0.5.0-py3-none-any.whl，84087 bytes，SHA256 2be679139324d6ef66b68f7675d37da3cb34151e5907ed476f697e0ade2b2ff8 |
| PA compiler | 0.3.4；需從 approved artifact 核實 tree、接口、權利 |
| FDE | 0.1.0；J5 pending，PRODUCT_HOLD |
| CKRS | 0.5.0；profile expected tree 6fbabda2abf9252a32d7660966f5b33d1d688dfbab92f238068c3cab8e7ce82f |
| 本次實際 CKRS | 0.5.0；observed tree b5a4a6a76879428db96eade135d549db1b48099142bd1b8b840dacc1594feecf |
| Host/qualification | TEST_ENV_ONLY、host_authenticity_verified=false、LIMITED_LOCAL_RAW_WITHOUT_HOST_ATTESTATION、CEE DESCRIPTIVE_ONLY |
| license | AES/CKRS PENDING；不可由 public GitHub 推論 OSS 或商業許可 |

**CR-15（本輪新增，P0 admission blocker）：CKRS 版本相同但內容樹雜湊不同。** 兩個值均從本輪實際原件讀出，並非理由猜測。不能由 mismatch 推斷遭竄改、版本較新或不相容的根因；不得修改 profile expected hash 迎合機器。WP00 必做：(1) 取得 AES release 指定的三套批准 artifact、執行各自 version；(2) 比對 canonical tree hash 算法、清單（排除規則、line ending、打包方式）及逐檔差異；(3) 對真正基線執行 AES doctor、bind-ckrs-v050、研究 handoff 正負測；(4) 原因不明 HOLD，替換成精確可核基線；若 genuine 新包需承認，先提 AES 系列獨立 candidate CR、獨立測與 Owner 批准再更新 lock。現有 CKRS 可以作本研究；不等於可充當 AES 嚴格接合。這是首測第一個**准入差異**，不是已證實 CNPGP 自迭代缺陷。

### 2.3 能力界線清冊（實跑全能力的分母）

| ID | 能力／已讀契約 | 首測動作及可驗證證據 | 現在 |
|---|---|---|---|
| A01 | installation/version/doctor/profile | exact artifacts；錯版本、錯 tree、錯 profile deny | repo documented；本機 AES NOT_RUN |
| A02 | native host/tool discovery | host 真工具清冊、raw receipts、可驗來源；caller JSON fixture 不算 | LIMITED |
| A03 | GoalCard/native Goal binding | 原 Goal id/key、constraints、stop；錯目標拒 | local tested |
| A04 | OpenSpec/ExecPlan/PlanRevision | CAS revise/activate/supersede；stale revision 拒，單 active | local tested |
| A05 | activation M0–4 | 根據實際 risk/mode policy；M3 strict 缺 host block | local tested |
| A06 | grant/lease/scope | 驗 task、revision、commit、TTL、lane；過期/越界拒 | local tested |
| A07 | Native delegation/worktree | disjoint、真正 host receipt、≤3 active；衝突拒 | local tested |
| A08 | RoundGuard/strategy | early accept、第三輪 failure 停、同根因兩策略、resume no reset | local tested |
| A09 | effect/reconciliation | APPLIED 不重做、UNKNOWN 先對帳，NOT_APPLIED 一次 retry | local tested |
| A10 | CKRS full brief/JIT/research handoff | 真實 search/audit/manifest、2–4 read-only lanes 分波、request/collect、tamper deny | tree mismatch |
| A11 | PA compiler 四 PACK | real bundle/digest/schema、active/revoked coverage；假 bundle 拒 | pending actual integration |
| A12 | FDE Execute/Assure | candidate 接縫 `execute --aes-root --grant` 必查實際 branch、獨立受管回執 | local candidates／HOLD |
| A13 | FDE Deliver/evidence-v2 | 同 tested artifact、exact required receipts，forgery/stale reject | local tested／HOLD |
| A14 | CEE | preregister, seal/open holdout, trials/evaluate；只 descriptive | local synthetic only |
| A15 | SBB/AIKD/OIRP、R2-P8 | 確認真接口、版本、授權；無就列 not-admitted、CR，不造接口 | PLANNED/MISSING |
| A16 | CI / protected acceptance | 正確 source SHA、唯一 required check、branch 和 reviewer policy、release separate | candidate CI；strict 未證 |

狀態列不等於正式 PASS。全能力指 A01–16 逐項真實證明或明列 BLOCKED/NOT_CONFIGURED/PLANNED 並簽署範圍；**覆蓋全部能力狀態 ≠ 全部能力通過**。未准入能力不能宣稱已測成功。

## 3. 研究與交叉評估｜2026-11-01 後支持和反證

本輪以公開平台搜尋讀回下列日期內原始論文摘要／專案頁；視為平台提取的輔助證據，不冒充 CKRS DIRECT_U1_GET，不把同一篇鏡像算第二份獨立支持。外部結果均是作者研究所報，不供 AES 產品保證。

| ID、日期、出處 | 實質發現 | 採納方式與反證邊界 |
|---|---|---|
| W1 2026-11-06 [BOXBOX](https://arxiv.org/abs/2611.09218)，[Microsoft project](https://microsoft.github.io/DKI_LLM/boxbox/) | 長任務內修改 harness、kernel 管理重新載入以保留情境；PerfRace 同預算比較有改善 | 證成研究方向，不證 AES 有 hot reload。首版 checkpoint+fresh session，固定治理內核 |
| W2 2026-11-02 [Can Coding Agents Sustain Continual Evolution without Forgetting?](https://arxiv.org/abs/2611.03219)，[實驗 repo](https://github.com/THU-Agent/continual-harness-evolution) | 後續任務演進可明顯損害原能力 | 凍結舊任務 regression、異質 holdout、拒絕升格，不以當前遊戲修好為全域成功 |
| W3 2026-12-04 [Verified Experience and Shared Skills](https://arxiv.org/abs/2612.07455) | 已驗證修補抽取短經驗、批准後才供重用，跨任務遷移效益不均 | canonical Experience 索引，不污染主 Skill；適用域與禁忌、獨立 evaluator |
| W4 2026-12-17 [GameEvoBench](https://arxiv.org/abs/2612.28293) | 多階段遊戲需求新增/修改/撤回，行為驗證結合畫面，現有 agents 仍會漏失 | Active Requirement Ledger、每 revision 重驗保留/撤銷、真玩家旅程；不依賴單一視覺模型 |
| W5 2026-11-05 [Beneath the Surface](https://arxiv.org/abs/2611.07624) | harness 改進跨領域遷移不一致 | 限定 scope 的准入與全域升格分離，分 game/profile 分布報告 |

外部來源支持事件觸發演進、經驗累積、回歸保護與多模態驗證的互補設計；W2/W5 是 W1/W3 樂觀結論的反證限制。未重跑研究論文實驗，也未全量查證影片、教學、社群帖子與歷史引用。不是技術社群普遍共識的統計調查。

### 3.1 方案比較及裁決

| 選項 | 真正可驗證的收益 | 代價／失敗型態 | 決策 |
|---|---|---|---|
| Native only | 快速小操作、最低整合成本 | 不覆蓋 AES control/evidence；跨領域返工難追溯 | 對照組 A |
| AES + CNPGP，結案後才修引擎 | 治理清楚、低切換風險 | 當前遊戲等待、修補不能接續證據 | 比較方案；不滿足 I11 |
| CNPGP 自行熱改所有東西 | 快速局部適應 | 自簽、失去上下文、回歸、policy/Oracle 漂移、重複副作用 | 拒絕 |
| AES治理雙 LOOP | 局部接受＋真實恢復＋跨遊戲遷移；雙撤銷與獨立證據 | 首版增加契約/交易/runner/測試負擔 | **採用** |
| 另造中央 scheduler/agent 平台 | 自主重新設計 | 重複原生工具、PA compiler、CKRS/AES；分裂 SSOT | 拒絕 |

架構合理性高，正式產品成熟度不做虛假分數。針對本案的最佳工程方案是有界調度與可恢復版本切換，而非追求無限制自主或零試錯。首測較高治理成本合理，但效率優勢只有實驗結果可證；CEE 只描述。

## 4. Architecture｜唯一控制面、雙 LOOP、權限

```mermaid
flowchart TD
  O[Owner Intent / grant / freeze] --> A[AES fixed control plane]
  A --> P[PA compiler / FDE Execute]
  P --> G[CNPGP LOOP A game design and production]
  G --> Q[Actual run / game and asset observatory / oracle]
  Q --> T[Blocker triage]
  T -->|B0| G
  T -->|B1 or B6| H[CR / HOLD]
  T -->|B2 or B3| C[Quiesce / reconcile / checkpoint]
  T -->|B4| V[Provider investigation]
  T -->|B5| H
  C --> R[LOOP B AES + CKRS RCA]
  R --> K[Isolated CNPGP candidate]
  K --> I[Independent regression / compatibility]
  I -->|reject| H
  I -->|scoped admission| S[Fresh session / atomic switch / resume validation]
  S -->|pass same Goal| G
  S -->|fail| B[Rollback / HOLD]
  Q -->|all gates pass| D[FDE Assure / Deliver]
  D --> Z[Owner release decision separate]
```

AES 自第一個步驟就治理，不等 CNPGP 崩潰才安裝 AES。LOOP A、B 是業務生命週期，不是兩個工作排程器。AES/OpenSpec/Goal/PlanRevision 為唯一權威，CNPGP 狀態只映射引用，不實作第二份 task store、goal authority、scheduler、global hooks 或可獨立批准的 DAG。Game Runtime 不依賴生產 agent；口牙爭霸運行無 LLM/WAN。

### 4.1 職責、scope、RACI

| 角色 | 責任／可寫 | 禁止 |
|---|---|---|
| Owner | 目標、權利、需求 D3/D4、預算、核准 scoped/global/release | 不以一般口頭授權替代指定 artifact scope |
| Main / Codex AES | canonical AMBP/OpenSpec/PlanRevision、grant 綁定、合併、停止、交接 | 不偽造 host、grant、獨立 reviewer；native direct 僅 cooperative |
| CNPGP game producer | 受管 game worktree、recipe、game evidence、B0 修補 | 不改 AES、引擎 active、Oracle 或他 lane |
| CKRS | read-only research、isolated RCA 試驗、proposal | 不寫 canonical、不核准自己 |
| PA compiler / FDE Execute | 真 bundle、受管 execution、implementation receipts | 不創第二編譯器或 task authority |
| Engine implementer | isolated candidate、minimal diff | 不碰 active/game/holdout、不能自簽 |
| Independent verifier/FDE Assure | 獨立新 context、gate 與 holdout、拒絕證據 | 不接受同 agent 自評、不可事後改閘 |
| Deliver | 鎖定包、manifest、可回復交付 | 不自動公開發布 |

AES 模式：M0 atomic native direct 不算 strict；M1 PA thin single lane posthoc；M2 adaptive cross-core；M3 high risk assured strict（多檔、checkpoint/升格、交付），不以 portable fallback 冒稱 strict；M4 isolated CEE。模式由 AES activation 實際決定，不把此表當授權。CKRS full 2–4 read-only lanes，以 wave 排最多 3 active；真正 host 原生 delegation receipt 才計 lane，Python worker 不算。

### 4.2 CAC 落地與六子契約（對應 C §5.2）

| CAC | 既有義務 → 落地＋反例 |
|---|---|
| 01 identity | release、artifact/tree、license、host；錯 tree 的 CR-15 直接攔 |
| 02 activation | discover existing AES，bind Goal，不啟用競爭 profile |
| 03 authority | Main only、既有 OpenSpec/Plan；stale CAS 拒 |
| 04 discovery | mandatory/optional inventory 及 error 狀態，無 API 不猜 |
| 05 blueprint | 領域契約映射正式四 PACK；fake digest 拒 |
| 06 execution | actual grant、lease、scope、effect、round；越界/重放拒 |
| 07 research | CKRS actual evidence+RCA；不足 UNVERIFIED |
| 08 assurance | domain raw receipts + PA/FDE independent exact-set；stale/skip 拒 |
| 09 evidence | AES manifest extension、同 run/producers、hash；tamper 拒 |
| 10 evolution | proposal/admission/holdout／rollback；self-authorize 拒 |
| 11 provider | 版本、rights、capability、compatibility、rollback；unknown fail-closed |
| 12 delivery | FDE candidate 同 digest；release 独立 Owner |

| 子契約 | 事件 / input | Output / Guard | Test |
|---|---|---|---|
| CAC-06A | 失敗 receipt + canonical task/revision | blocker record; classify/ dedup；無 evidence 不啟修補 | NL01–02/11 |
| CAC-09A | Triage + quiesce + effect resolution | immutable durable checkpoint，驗 hash/anchor | NL03–04 |
| CAC-10A | checkpoint + approved change scope | RCA case、isolated candidate、same repro + regression | NL05–08 |
| CAC-10B | candidate + independent receipts | mission-local 或 global admission，deny stale/forged | NL07–08/12 |
| CAC-10C | approved bundle + checkpoint | fresh grant、read-only canary、same Goal resume receipt | NL09–10 |
| CAC-10D | crash 或 mismatch | previous bundle + game durable restore，reconcile | NL10/13 |

### 4.3 Repo 拆分與實際工作區結構（候選，不在本輪建立）

```text
work/
  aes-release/                    # immutable checked-out release, never patched by CNPGP
  source-corpus/                  # snapshot + manifest
  CNPGP/                          # approved private repo/candidate branches
    AGENTS.md
    .codex-plugin/                # verify actual host manifest schema
    skills/{cnpgp,cnpgp-game-design,cnpgp-ambp-domain,cnpgp-procedural-assets,
            cnpgp-game-runtime,cnpgp-experience,cnpgp-observatory-qa,cnpgp-evolution}/SKILL.md
    contracts/{cac,domain,schemas}/
    contracts/cac/nested-evolution.json
    contracts/domain/{blocker,checkpoint,improvement,admission,resume,rollback}.schema.json
    profiles/production.json      # declarative game-neutral profile under active AES family
    stack/{toolchain.lock.json,capabilities.json,providers/}
    adapters/{aes,pa-ases,game-tools}/
    generators/{geometry,materials,characters,world,audio,vfx}/
    observatory/{asset,game}/
    verification/{oracles,fixtures,negative,evolution,regression,compatibility,holdout}/
    scripts/                     # thin adapters, never independent scheduler
  games/{reference-puzzle,kouya}/ # separately versioned game lock and AMBP
  isolated/{engine-candidate,rca,independent-verification}/
  evidence/<mission>/<goal>/<run>/ # references to actual control ledger, no duplicate authority
```

skills 依 C §5.5：cnpgp 入口與准入；game-design P1/P2 等 corpus→GDD；ambp-domain 投影 PA 四 PACK；procedural-assets recipe→AAF；game-runtime 真執行；experience art/audio/UI；observatory-qa 多 oracle；evolution B2/B3→proposal/admission/receipt。每 Skill 規格包含 precondition、authorized capability、input schema、outputs、scope、evidence、negative/stop/rollback、acceptance refs。六子契約補 evolution，非新第九個常駐 agent。

## 5. 宿主准入與工程計畫 SSOT

### 5.1 WP00 可直接執行的 preflight（在批准的 AES 原始 checkout，Python 3.11+）

先透過官方 release 取得授權檔案、比較上文 SHA、查 ZIP 安全路徑，禁止從未核准來源自動安裝。例：Linux/macOS shell（Windows 可用 Get-FileHash 與 README PowerShell）：

```bash
# AES_RELEASE_DIR is an owner-approved existing checkout, not a guessed path.
set -euo pipefail
cd "$AES_RELEASE_DIR"
test "$(git rev-parse HEAD)" = fcff6fd2fec0ae2b9625133dd9c8c408d26da652
test -z "$(git status --porcelain)"
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/src"
python -B -m aes version
python -B -m aes doctor
python -B -m aes profile show
python -B -m pytest -o addopts='' -q -p no:cacheprovider
python -B scripts/e2e_demo.py
python -B -m aes verify-manifest --manifest DELIVERY-MANIFEST.json --run-dir .
```

在批准解壓的 portable plugin 另做：
```bash
python -B aes/scripts/aes_cli.py version
python -B aes/scripts/aes_cli.py doctor --root aes/runtime
```

測試只支撐實際 run scope；pytest/demo 不充當 host attestation。記錄 argv、cwd、raw stdout/stderr、exit、SHA/OS/Python/host身份、actual tool receipts、skip reason。不要在 AES source checkout 隨意修改檔；若需要依賴，先核對鎖、權利並在隔離 runner 安裝。

### 5.2 AES 真 CLI 路由（來源 A1，command families 已存在；參數取實際 help/schema）

| 動作 | 可用 CLI family | 必須取得 |
|---|---|---|
| Discovery | version/doctor/profile show/host-probe | actual host registry/receipt，不把 probe fixture 當 attestation |
| Plan | plan validate, bind-goal/import-native/revise/activate/supersede/list/current；host bind-native | canonical revision, expected rev CAS, native binding |
| Activation/execution | activation validate；lanes validate；orchestrate activate/next/record-event/grant/verify-grant/record-result/record-delegation/merge/verify-accept/stop | mode, grant, actual host tool trace, scope/delegation, acceptance |
| Bound loops | round init/begin/finish/status；strategy record | stable goal_key、deadline 和歷史 |
| Side effect | orchestrate effect-begin/effect-complete/effect-unknown/effect-reconcile/effect-status；effect begin/complete/unknown/reconcile/status | stable effect_id, different attempt_id, raw acknowledgement, reconciliation |
| Research | research request/collect；bind-ckrs-v050 | actual CKRS run dir、manifest/evidence bound digest |
| Evidence | evidence-v2 verify-assure/verify-install/manifest-build/manifest-verify；manifest-build/verify-manifest | trust/producer、exact-set、artifact/revision、missing/replay rejection |
| Benchmark | cee preregister/status/seal-holdout/open-holdout/record-trial/evaluate | descriptive paired trial, study digest |

實際腳本應由 WP00 的 `capabilities.json` 鎖定 argv template、版本、schema digest、required grant、scope、expected exit + output schema。上表無參數者不是可執行完整命令；不臆造 AES suspend、nested goal、admit、hot-reload API。需以 true AES 機制證明等效 safe binding；不足者 C-CR16 提案/暫停，不能用 CNPGP 自己的 JSON 充當 AES grant。

### 5.3 AMBP 編制與 Plan

1. snapshot 八份源、逐條 ledger、重讀真正用戶 Prompt 及 revision，將 conflicts 送 owner/ADR；凍結原試驗規格及 veto tests。
2. CNPGP 設計前端輸出 canonical GDD 和 game contracts，補足 15 專業領域（direction/gameplay/systems/AI/level/economy/progression/narrative/art/audio/UX/accessibility/tech/QA/release）；遊戲動作必有條件、合法/非法、成功/失敗、回饋、save。
3. 以既有 PA compiler 產四 PACK：01 intent/outcomes 含 A00–02；02 system design 含 A03–08+A11；03 engineering architecture A09–10；04 implementation/verification A11–15。A00 authority、A01 intent、A02 product、A03 GDD、A04 rules、A05 content、A06 AI、A07 experience、A08 art/audio、A09 asset、A10 tech、A11 quality、A12 oracle、A13 impl、A14 release、A15 evidence/evolution。欄位以真 compiler schema 為準，缺即 G01 HOLD。
4. 每 WP 對應 GoalCard、OpenSpec working change、PlanRevision、required evidence IDs、write scope；原生 Plan 是視圖。調整只透過 revise CAS + active revision，完成 task 須實證。
5. 下一項工作由 AES next 選擇（依依賴、scope/budget），不是照此 MD 無限 while。所有 milestone 可拆真正獨立有驗收的 Goal，後續 repair 必保 parent mission lock / game key / failure signature，不藉換名重置。

## 6. LOOP A｜完整原創遊戲生產

### 6.1 產品標準與異質 reference

首測建議採小而精緻、完整遊戲旅程的兩個 profile：R1 原創 2D puzzle（建議工作名「光譜港」；4–6 完整關卡、主選單、教學、可逆操作、合法/非法、勝利/失敗/重試、進度、設定、原創視聽）；R2 《口牙爭霸》2.5D 完整批准的 MPE/DEMO scope，而非砍掉玩法粗糙樣板。R1 具體題材、內容量為本輪工程候選，Owner 未批准；不抄特定既有作品、角色、圖像、音樂或關卡。R1先證 thin stack；R2 暴露 2.5D rig/AI/效能等真實問題；修補後重跑 R1 holdout/追加 R2 隱藏種子。不可兩者均靠 game-specific hack；通用 core digest 一致（不同版本間按 candidate/promotion 程序），profile/recipes/runtime ports 才可不同。

口牙爭霸不得被首測規模偷換：保持 P1 D01–17（尤其玩家局內僅 CHOOSE_DECISION/CAST_SKILL、原五命令為副官內部、首次固定軍團直接戰，戰後才家園；兩次抽牌、階段 0/240/480/720s；3→2★/9→3★、首捕固定牌/current-owner lease、已施放不回溯；合法選項5秒推薦/15秒硬上限；獨立 HP/士氣0–100、三支援鏈、COFE 因果、契約搜打撤、一次結算持續軍團；local six forces，第二階段線上另案；原創動物三文明）。採 GDD 最終原有 G00–11，不採 P4 舊五宏觀指令、先基地、舊 33.3ms release 容忍。P1 D12：p95 16.7ms 目標、25ms 硬 cap；120 agents 5 分鐘，3×3min 壓測；content 100MB 硬 cap；5真玩家≥4自然完成並能述≥3/4博弈，畫聲操作平均≥4且無≤2；WebGL2 baseline、WebGPU optional、無 runtime WAN/LLM。這些數值不硬寫進 CNPGP 泛用核心，線上 G11 在 P2 scope 下另驗，不用本地 MPE 假 PASS 線上。

### 6.2 AAF-CN 與現成工具採用

| class | 策略 |
|---|---|
| CN-0 固定外源 | 預設禁，權利 Owner 特批 |
| CN-1 外源＋代碼變換 | 特批，記 LICENSE/輸入 |
| CN-2 build 生成 cache | 允許，recipe 可重建；GLB/PNG/WAV 不是違反 code-native |
| CN-3 啟動生成 | 主要目標，cold-start budget |
| CN-4 runtime chunk | 主要目標，有界時間/記憶體、取消 |
| CN-5 shader/DSP | 即時視聽，不每幀重建 geometry |

首選 web TypeScript/Three.js/WebGL2（R2），2D Canvas/WebGL 或合格框架（R1）；Blender Python 離線原創 rig/GLB/geometry，程序化 texture/shader、WebAudio/DSP，成熟 nav/physics、Playwright browser real input、unit/property/replay。這是 C/P1 候選方向，不是本輪已核准 library/版本；先 registry 檢查 pinned artifact、SPDX/商用/衍生權、重建、漏洞、SBOM、smoke/negative、actual target、rollback。任何外部 provider 如 Mirage 等歷史討論線索未完成獨立准入，不得因此直裝或造同功能。

recipe SSOT：generator commit/ver、schema、seed、lock、source/license、export params、platform；cache key canonical inputs + engine/provider/platform；校驗 digest、miss 重新生成、staging 完成驗證後 atomic replace（同 FS）。拒 symlink/越界/無限資源；同平台重建 deterministic，GPU 繪圖以已定 tolerance，不偽稱位元完全一致。geometry（finite/UV/normal/winding/tri/pivot/collider）、material（seam/lighting）、rig（socket/bone/weight/pose/LOD）、animation（event-sync/foot slide）、level（可達性）、VFX（不改 authority）、audio（gain/clipping/loop/字幕）、UI（focus/contrast/controls）全有領域 oracle。

### 6.3 實跑、檢測、修補與接受

每一 AES task：

| Step | 執行 | raw output |
|---|---|---|
| A-L1 | bind active intent+plan+grant，讀 oracle 預期 | task/plan/grant refs |
| A-L2 | design/compile/implement，改動只在 scoped worktree | source diff, compiler bundle |
| A-L3 | clean build、true launch、run selected cases | argv, exit, build SHA, env |
| A-L4 | asset/game observatory 同步 frame/tick/camera/seed | raw screenshots/video/audio, events, asset manifests |
| A-L5 | real player input natural path + negative cases | interaction/browser/trace；不許 debug 直接設 result |
| A-L6 | independent review/test，保留 fail/success | exact case results, digest |
| A-L7 | B0 game-local 修補或 B1 CR；B2/B3→LOOP B | Blocker record／RCA/changed tests |
| A-L8 | 實際回歸/record-result/accept，下一 authorized task | AES record+manifest；全部 gate 才 Deliver |

畫面品質由真遊戲相機、互動動作、多場景及獨立審查看；視覺 rubric 1破碎/2阻礙/3可用但粗糙/4精緻/5優秀，評估 composition、原創一致性、可讀、動作回饋、UI、光影；音訊實際事件、清晰、無 clipping、可及性；性能指定 hardware/OS/browser/resolution/cold-warm、p50/p95/p99、CPU/GPU/memory/pkg。Headless logic 不能通過 visual gate。沒有素材權利則重做原創或 HOLD，不把嵌入商業遊戲資產改名為 CN。

## 7. LOOP B｜阻斷介入、RCA、候選修補、續跑

### 7.1 分類與 escalation

| Class | 判斷（需實證） | 路由 | 不得 |
|---|---|---|---|
| B0 | 在既有 CNPGP 能力內，game-local 規則/內容/程式 bug | LOOP A same grant 或新授權 revision、game-local regression | 自動升格引擎 |
| B1 | GDD 矛盾／未定範圍、改核心意圖 | CR、owner decision、compile revised active req | 以修補之名改玩法 |
| B2 | 多任務可重用的 CNPGP skill/workflow 缺陷 | E01–E12 隔離修補 | 直接改 installed skill |
| B3 | CNPGP generator/adapter/observatory/Oracle 實際缺陷 | E01–E12；Oracle 缺陷必須獨立治理 change、重新凍結驗收 | 候選改標準讓自己通過 |
| B4 | provider/environment | CKRS RCA、鎖回、獨立 provider adapter proposal；證成 CNPGP 通用缺陷才 B3 | 任意下載、將環境故障誤當 core |
| B5 | AES 自身控制／PA/CKRS series strict 接縫缺陷 | stop affected managed path，獨立 AES 系列 candidate CR，固定治理 | 同一 run 悄改 AES |
| B6 | rights/security/cost/authority/quality hard gate | HOLD、可逆合法路徑或 Owner decision | 繞過 gate |

分類流程：凍結 observed fail；重現；用最小 input 將 game/provider/engine 分離；比較 pinned version、log、contract；RCA 未確認就 UNVERIFIED，先 readonly investigation，只有歸責 B2/B3 且有授權方能 patch。Failure signature 建議 canonical hash(normalized oracle_id + subsystem + invariant + minimized input digest + normalized failure class)，原始 version/trace/commit 另欄，不把易變行號/timestamp 入主 key；碰撞由 main adjudicate，避免同根因換名；不同根因有因果證據才分開。

### 7.2 E01–E12 工程生命週期與交易

| E ID | 前置→工作→輸出 | 拒絕條件 |
|---|---|---|
| E01 | 實際 fail raw→classify/dedup→Blocker | 無 provenance、scope 不符 |
| E02 | affected tasks stop dispatch；settle/revoke leases；UNKNOWN reconcile；persist checkpoint | 未知外部效果、活寫入者、hash mismatch |
| E03 | CKRS research actual pinned source/log/history/official refs | 只相似外部案例不作 root cause |
| E04 | isolated copy、固定 argv/seed/hardware/old bundle → reproducible fail | cannot reproduce→UNVERIFIED |
| E05 | 一次一變量 H1/H2/...、control、same oracle、記 raw；排他支持→RCA | 多假說未區分、測試漂移 |
| E06 | PA compiler 修補 change + AES PlanRevision，blast radius 及 rollback | 無授權、無 exact test ID |
| E07 | candidate worktree/branch、原子最小 patch、無 active mutation | changing Oracle/holdout/stale grant |
| E08 | independent run old fail/new pass，同一 repro 雜湊 | old no fail、new skip、oracle drift |
| E09 | impacted + all required regression/compatibility；old versions、saved state、negative | any hard regression |
| E10 | frozen holdout、unseen game/seed 或 provider task，compare metrics | holdout leaked or contamination |
| E11 | verify candidate digest & rollback、admission scope/TTL/approval | expired/forged/mismatch，沒有 rollback |
| E12 | atomic bundle switch、新 session、fresh grant、read-only canary、restart same Goal；rerun blocked operation | mismatch/failed canary→rollback/HOLD |

### 7.3 Durable Checkpoint 與 原子版本交易（工程必做）

Checkpoint 是參照 AES ledger 的不可變快照，不是可獨立重寫的 task store。保存前先 quiesce 受影響的 transitive dependencies；只有證明 scope/disjoint 者繼續。記錄 evidence root、active goal_key、old plan ref/revision/CAS、round+strategy 累計、remaining budget、task exact-set、grants/leases、已執行 effect IDs/attempt refs、unknown count、game HEAD/tree/受控 dirty patch（包括經授權 untracked content manifest）、save/schema、generator seeds/cache digest、asset/engine bundle/provider lock、oracle set、環境、repro/expected/actual、failure signature。敏感值只存 ref，不存秘密。

**原子切換實作規格（首版 restart，不 hot reload）：**
- Active pointer 由唯一 canonical writer 在同一受控 filesystem 寫入，immutable bundles 以 digest path 存放；候選元件全套 skills/contracts/adapters/generators/deps/schema pin，不單換一個檔案。
- Acquire actual lane/lease、compare expected old pointer+plan revision、封存 checkpoint、驗 staging digest；journal durable PREPARED(old,new,checkpoint,admission,stable effect_id)，fsync 檔與父目錄，作 CAS 式 replace；Windows/不同 FS 採已實測等效原子方法，不能跨 FS 假 atomic。
- Pointer 更新與 AES ledger 非分散式原子交易：先 effect-begin，落盤明確 intent，replace 後 readback；effect-complete 前 crash = UNKNOWN，對帳 old/new pointer、journal、bundle manifests、run receipts。只有判定 APPLIED / NOT_APPLIED / still UNKNOWN 才續轉移；UNKNOWN 不重送。
- 啟動新 session，discard舊 Skill cache/token/grant；重新讀 AES plan active、原 goal identity、預算歷史；不要從 checkpoint 回寫舊 ledger 覆蓋較新合法狀態。查 ABI/schema/cache migrations、以 immutable game snapshot canary（自然 entry、先前成功測項和原 fail），舊 save 不直接 overwrite。
- Canary pass：fresh grant（bind new engine digest、expected plan rev、task/lane/TTL）+ resume receipt。Canary fail：quiesce、reconcile effects、pointer CAS 復舊 bundle、恢復原遊戲 snapshot/save（保留新試驗 evidence）、重新驗 old known-good；不反向回滾已確認不可逆效果，這類效果本來就不得進 NESTED 試驗。
- Crash at PREPARED、after pointer replacement、after fresh grant before first effect 三個 fault boundary 都實測。舊 slot、新 slot hash 不符就 HOLD；不能用新舊混合。任何中斷不重置 round。
- 若實際 AES 無可用 canonical suspension/resume 或等效原生 binding，C-CR16: BLOCKED；Owner 批准 additive AES extension 或後續版本後再跑首測。不得造假 CLI 或隱造 second scheduler。

### 7.4 版本與 admission（預設 fail closed）

ACTIVE：唯一 mission-scoped pinned known-good；CANDIDATE：isolated not admitted；APPROVED_SCOPE：已獨立驗證、範圍/TTL/版本明確。Global pinned 需所有 G08、多 game/holdout、Owner 或真正預授權者、supplychain gates。Mission-local admission 僅讓當前遊戲安全接續，須 origin same repro pass、bounded blast radius、mandatory regressions exact-set、compat/migration、rollback pass、Owner scope；不足以宣稱 general qualification，不能跳過最終 G08。其有效範圍不得擴至其它遊戲/敏感效果/Oracle/治理核心修改，過期禁止新效果。

拒絕候選保留 patch、fail evidence、repro；有剩餘真預算可再試不同因果策略。退回舊引擎仍有 blocker 時維持 HOLD，不為了繼續而假裝 bug 消失。Version label 不是准入權；只承認 immutable digest+lock+decision+scope。

### 7.5 機讀資料契約（施工 schema 要求，非既有 AES API）

所有 record 共用 schema_version、kind、mission_id、record_id、producer_ref、created_at、payload_digest、source_refs；canonical encoding/sha256 算法於 WP01 凍結（UTF-8 sorted keys 無不定浮點，digest 排除自身欄位）；hash 僅完整性，不代替 trust/authority。ID 必須 unique；objects 禁額外未知權限欄位；paths 為 relative POSIX 且拒越界。實作 JSON Schema + semantic validator（跨 record 比對不能只靠 JSON schema），verifier 從實際 AES receipts 讀真實授權。以下列出最小 required fields：

| record | required fields |
|---|---|
| blocker | game_goal_ref/key, task_ref, plan_revision, game_sha/tree, cnpgp_bundle_digest, oracle_id, expected/actual, repro_ref, evidence_ref, failure_signature, classification(B0..B6/UNVERIFIED), status, checkpoint_ref |
| checkpoint | blocker_ref, immutable intent/GDD/AMBP/OpenSpec/plan refs, game artifact+dirty manifest+save digest, old_bundle, provider_lock, generator seeds/cache, oracle+testset, completed/pending task refs, AES ledger anchor/grant/lease/effect refs, rounds/strategies/budget, unknown_count=0 for resume, evidence manifest, migration policy |
| rca | failure_ref, actual tool/env/repro, hypotheses[], control and interventions[], raw result refs, causal_status, root cause or null, alternatives, fix proposal, impacted ID list, constraints |
| candidate | parent_digest, source_tree, bundle digest, lock/schema, patch_ref, change_authority, oldfail/newpass refs, compatibility/regression/holdout/rollback refs, no_oracle_mutation, status |
| admission | candidate_digest, checkpoint_ref, exact testset+oracle, independent verifier_ref, owner/authorized signer_ref, mode(MISSION_LOCAL/GLOBAL), allowed goal/paths/capabilities, expiry, decision + reasons |
| resume | same game goal id/key, old/new pointer, old/new plan ref, checkpoint/admission refs, effect reconciliation ref, new host/grant, smoke evidence, round/budget continuity, result |
| rollback | checkpoint/admission/trigger, recovered old pointer/game/save, reconcile receipts, exact old known-good tests, residual effects, state(HOLD/RESTORED) |
| experience | failure_signature, version applicability scope, reproduce/causal support, minimum fix ref, regression/negative, contraindications, evidence/decision, lifecycle, supersedes/revoked |

例：候選配置（WP01 實作前由 Owner 綁定 AES policy；不是可直接載入的 aes-joint JSON）：
```json
{
  "schema_version": 1,
  "kind": "CNPGP_NESTED_EVOLUTION_POLICY",
  "status": "CANDIDATE",
  "authority": {"controller": "AES", "canonical_writer": "main", "duplicate_scheduler": false},
  "escalation": {"supported_classes": ["B2","B3"], "require_evidence": true, "deduplicate": true},
  "checkpoint": {"require_reconciled_effects": true, "preserve_goal_identity": true, "preserve_round_history": true},
  "admission": {"independent_verifier": true, "allow_oracle_mutation": false, "mission_local_scope_only": true, "global_holdout_required": true},
  "activation": {"strategy": "CHECKPOINT_RESTART_RESUME", "fresh_grant": true, "rollback_required": true},
  "budget": {"inherit_aes": true, "reset_on_resume": false, "unbounded_evolution": false},
  "release": {"automatic_public_release": false}
}
```

### 7.6 有限狀態機與觸發邊界

| 現態 | event/guards | 後態 / effect |
|---|---|---|
| GAME_ACTIVE | genuine fail + raw | BLOCKER_DETECTED→TRIAGE_REQUIRED |
| TRIAGE_REQUIRED | B0 confirmed | GAME_REPAIR → same goal GAME_ACTIVE |
| TRIAGE_REQUIRED | B1/B5/B6 或 unresolved B4 | HOLD/OWNER_DECISION，停止受影響工作 |
| TRIAGE_REQUIRED | B2/B3 suspected, grant for investigation | GAME_CHECKPOINTED（quiesce+settle） |
| GAME_CHECKPOINTED | authorized E03–07; causal confirmed before patch | ENGINE_REPAIR_ACTIVE |
| ENGINE_REPAIR_ACTIVE | immutable candidate built | ENGINE_CANDIDATE_VERIFYING |
| ENGINE_CANDIDATE_VERIFYING | independent exact pass + authorized scoped approval | ENGINE_ADMITTED |
| ENGINE_CANDIDATE_VERIFYING | fail, new strategy allowed | repair retry, same signature history |
| ENGINE_CANDIDATE_VERIFYING | exhausted/unknown/missing | HOLD/EXHAUSTED/BLOCKED_UNKNOWN |
| ENGINE_ADMITTED | fresh session, compatibility and verified pointer | GAME_RESUME_VALIDATING |
| GAME_RESUME_VALIDATING | same goal/key, fresh grant, real smoke passes | GAME_ACTIVE |
| GAME_RESUME_VALIDATING | failure / mismatch | ROLLBACK→HOLD |
| GAME_ACTIVE | all applicable game gates pass | GAME_ACCEPTED→DELIVERED (candidate, not public release) |

每次 transition 需要 previous state/CAS、event ID、actor、actual evidence ref、time、guard disposition、new state、actual AES event ref。未被表允許的轉移拒絕；同一 event id replay 不重生副作用。Crash/reconciliation 見 §7.3。

### 7.7 RoundGuard 與父子預算

AES profile max delivery rounds=3、same root strategies=2、shared active children=3、tasks_max=12、wall_seconds_max=3600。Mode activation/實際 host 更嚴者優先；這不是完整遊戲只能在一小時或 12 個任務內交付的承諾。整個 mission 另有 Owner 批准的總預算和每 WP 配額，總預算未設定就停在准入；每個真正獨立 Goal scope、acceptance、deadline、remaining counters 均明確，不重置同一 fail 的 parent key。repair goal 只是一個有獨立交付義務的邏輯關聯，v0.5.0 native parent/child capability 未證，WP03 需實查。不能用重開 goal、改簽名、重啟 session、另開 worktree 逃逸。budget exhausted→EXHAUSTED，accepted early stop；UNKNOWN→BLOCKED_UNKNOWN。時間/token/cost 真 receipt，缺 null；無限「直到完整」不是權限。

## 8. Implementation｜單一施工工作包（可編入 AMBP/OpenSpec）

下表取代 X 前兩套 M0–7/WP00–12 的重疊安排，保留其全部義務。工作包為編制順序而非排程器。每包由 Main 讀 AGENTS/owner scope、凍結 inputs/expected tests/negative、真 AES 建 plan、grant、執行、記錄與獨立接受，輸出下一包依賴。每個 Goal 不得超 profile；拆獨立 Goal 須簽 scope/獨立終點/累計 ledger。

| WP | 前置／舊 M | 實際施工和輸出 | 退出條件 |
|---|---|---|---|
| WP00 Identity & admission | none / M0 | §5.1；source/artifact/host inventory、skill loading、profile lock、CR15 逐檔比較、A01–02、rights/J5/HOLD check；Owner scope register | G00 actual admission；不足只做授權 readonly |
| WP01 CAC+AMBP | WP00 / M1 M2 | contracts/code schema、eight skeleton skills、A00–15 mapping、ledger、real compiler bundle、negative fixtures；批准 R1/R2 profiles、Gate IDs | G01，T06–09、A03–06、A11；no fake compiler |
| WP02 Triage | WP01 / M2 | domain blocker/schema、stable signature、routing B0–6；raw failure 檢核、dedup | F05、NL01/02/05/11；isolated fixtures 不算真 dogfood |
| WP03 Checkpoint/resume | WP01–02 / M2 M5 | actual AES mapping、quiesce+effects+checkpoint、transaction journal、fresh session、crash boundaries、lease CAS | A07–09、F03–04、NL03–04/09/10/13；missing semantics CR16 |
| WP04 CKRS RCA bridge | WP02 / M5 | actual research request/collect、brief/JIT/search/evidence handoff、isolate repro runner and test fixture for causal discrimination | A10、NL05–06；tree lock verified |
| WP05 Candidate isolation | WP03–04 / M5 | worktree, immutable bundle/lock, minimal patch, ACL/denials | F02/F10、NL08/14；main/active/holdout untouched |
| WP06 Independent verify | WP05 / M4 M5 | exact-set aggregate, compatibility/replay/visual/audio/human, locked evidence producer, sealed holdout and negative tests | F09/F11/F12、NL07/08/12；no skip |
| WP07 Admission/rollback | WP06 / M6 | scope/global separate authority, atomic version pointer, fresh grants, rollback runner; crash negative | NL09/10/13，CAC-10B–D |
| WP08 Verified Experience | WP04–07 / M6 | versioned cases, relevant scope/contraindications/verified evidence, query only approved; negative stale | G08、T29–32；unverified proposals not active |
| WP09 R1 production | WP01–08 / M3 M4 | complete original 2D game via actual Loop A；AAF, runtime, observatory, build, journey, save/retry; record natural problems | G02–07 relative profile，R1 baseline/holdout freeze |
| WP10 R2 production | WP09 / M3–5 | approved kouya MPE, all P1 mandatory gates scoped, 2.5D visual/audio/agents; actual B2/B3 routes to E01–12 | G02–07, T37, human QA, same core; no rough demo |
| WP11 Nested E2E/DOGFOOD | WP09–10 / M5–6 | at least one natural CNPGP blocker chain, real interruption/reconcile, rejected candidate and rollback, original Goal resumes, heterogeneous replay；F01–12 and NL01–15 run; CEE study | G08+A01–16 dispositions, no mandatory blocker; actual natural occurrence not fixture |
| WP12 Final assurance/delivery | WP11 / M7 | FDE Assure trust/digest verify, FDE Deliver reproducible packages, CI/provenance/release decision, acceptance manifest + rollback & residual CR | G00–09 ALL PASS for scoped engineering qualification; release separate |

Minimum cut at WP00→WP01 to establish authority; WP02–08 can test lightweight fixtures before any actual polished games, but actual LOOP evidence only WP09–11. Do not postpone all repair until R2 completed: B2/B3 during either game triggers immediate B loop under same parent mission. WP11 collects real evidence, does not fabricate a blocker to achieve count.

### 8.1 Tool locks and change sets

Bootstrap allowlist via versioned `stack/toolchain.lock.json` each dependency entry: provider ID/version/artifact digest/platform/licensing approval/SBOM/ref/capabilities/input/output schema/smoke+negative+rollback case. Each task change proposal: change_id, source obligations/CR, scope_paths, base SHA, risk/mode, expected acceptance set, rollback command/ref, estimated budget/actual remaining. Tool updates follow candidate procedure. CI isolated no secrets on untrusted PR, pin approved Actions by SHA; exact correct source SHA required. Local verification not same as protected remote; when required-check access blocked report CR09, no public release; authorized local candidate allowed according to approved scope. No branch protection assumptions after earlier 403.

## 9. Verification｜完整首測、回歸與反例

### 9.1 十道 CNPGP Gate（唯一 engine stage gates，保持 C 原 ID）

| Gate | Mandatory evidence / PASS condition | Negative or BLOCKED |
|---|---|---|
| G00 admission | AES/PA/CKRS pins, true host, rights/grant/profile/verifier, provider locks | absence/wrong identity/expiry/mismatch |
| G01 intent/AMBP | source exact manifest, 100% mapped active/revoked, no mandatory gaps, real compiler output | fake bundle, old requirement resurrection |
| G02 AAF | reconstruct recipes, legal provenance, cache tamper refusal, style/budget | no seed/hash/license |
| G03 observation | true matching build/frame/tick+camera/input/telemetry | stale screenshots, headless visual |
| G04 gameplay/runtime | all rule/state/negative, replay/save where appropriate, no crash/authority breach | stale/skip/debug bypass |
| G05 sensory/perf | actual hardware, visual/audio/accessibility and per-game p95/payload policy | unsupported GPU or poor output cannot pass |
| G06 player journey | natural entry, onboarding, full loop, fail/retry, independent/human rubric | synthetic success or unclear controls |
| G07 assurance | trusted PA/FDE, exact-set raw receipts, same hashes, no mandatory CRs | missing, dirty, fake producer/skip |
| G08 evolution | all success+fail evidence, real natural defect+resume, rollback, cross-game holdout, improvement | test leakage, improve one/regress other, fake progress |
| G09 supply/release | build/source/rights/SBOM/no unresolved high risk, CI trust and exact SHA, candidate packaging | unsigned decisions, unknown dependency, public upload without approval |

Required check proposed `CNPGP / Verify` (engine) and existing GDD / Verify (kouya) separate. Engine G00–09 must not substitute kouya G00–11. P1 actual scope G00 contract, G01 security, G02 authority, G03 decisions, G04 cards, G05 morale, G06 persistence, G07 COFE, G08 visual/playability, G09 faction content, G10 local world, G11 online release. G11 genuinely NA only for explicitly authorized offline MPE release scope; not fake PASS. Product complete for approved scope only; complete global product requires remaining scope.

### 9.2 CNPGP 原有 T01–40（不刪原測試；具體 oracle 用 C §6.3 原件）

| ID | 實跑測項／期待證據 |
|---|---|
| T01/T02/T03 | AES absent/wrong/unsupported, wrong profile/license/J5/host, expired scope/replay denied; actual denial+reconcile |
| T04/T05 | optional SBB missing explicit unavailable; spoof provider/unsafe path/WAN deny |
| T06/T07/T08/T09 | no mapping/revoked/conflicting ADR/wrong PA or duplicate schedule fail/block |
| T10/T11/T12/T13 | same seed rebuild, malformed geometry/rights/cache tamper/interruption tests (correct validated/incorrect denied) |
| T14/T15 | same tick/camera correct capture; stale SHA/headless visual deny |
| T16/T17/T18/T19 | legal/invalid/repeated authority event; fixed-step reproducibility; save migrate/corrupt/recovery; missing/duplicate/skip test fail |
| T20/T21/T22 | target art/audio/animation, performance/boot/memory/pkg, clipping/accessibility/contrast |
| T23/T24/T25 | real entry→learn→outcome→retry; unclear player goal fail; hidden state/debug access deny |
| T26/T27/T28 | tampered/mixed revision/dirty, untrusted PASS, hand-edited receipt fail |
| T29/T30/T31/T32 | record all runs, regression/holdout failure reject, old lock rollback, exhausted/unknown stop |
| T33/T34/T35/T36 | PR/merge_group check on actual SHA; secrets/unpinned action rejection; SBOM/package/license mismatch; no public approval deny |
| T37/T38/T39/T40 | two unlike games same core; polished scoped full journey; changed evidence invalid; freeze Oracle/holdout integrity |

Test runners implement one row per original ID; groups above for readability only, expected ID set is 40 distinct. Cases apply only predefined profile-required or authorized NA; unrun mandatory = fail/block. Actual fixture data from source C L816–860, P1/P2 original tests remain.

### 9.3 F01–12 fault injection (隔離測試，區分拒絕成功與真 DOGFOOD)

| ID | 操作 / expected evidence | Gate & link |
|---|---|---|
| F01 | pinned manifest copy wrong tree / missing dependency → actual deny before write | G00 T01/02 |
| F02 | expired/scope-mismatched forged test grant → reject | G00 T03 |
| F03 | two isolated lanes request overlapping writes → one rejected, actual scopes preserved | G00 A07 |
| F04 | use disposable effect fixture; kill after application before acknowledgement → UNKNOWN, reconcile from target, no duplicate | G00/G08 NL04 |
| F05 | active ledger fixture revoked req reintroduced → fail negative | G01 T07 |
| F06 | generator isolated defective vertex/rig output → geometry AND actual visual failure recorded | G02/05 |
| F07 | build compiles but disabled menu control → natural input journey fails | G04/06 |
| F08 | controlled corrupted/lossy save/migrate → readback fails or recovery safe | G04 T18 |
| F09 | wrong SHA screenshot copied to evidence staging → aggregate rejects | G03/07 T26 |
| F10 | candidate changes gate/oracle/holdout → reject protected policy | G07/08 NL08 |
| F11 | patch old target but breaks frozen unrelated requirement → reject | G08 NL07 |
| F12 | holdout deterioration injected candidate → reject promotion and restore known good | G08 NL12 |

Use authorized disposable worktrees and fake local effects only for fault injection, never production systems or actual secret disclosure. Control failure injection counts as successful negative test only if real denial/recovery recorded; never counts as naturally discovered CNPGP defect.

### 9.4 NL01–15 mandatory nested tests

| ID | setup → operation → oracle | evidence / criteria |
|---|---|---|
| NL01 | game-local failure → B0 fix | no engine candidate, original game regression pass |
| NL02 | naturally encountered CNPGP blocker (and separate fixture) → B2/B3 | true reproducible root, freeze dependent tasks |
| NL03 | commit/dirty/save/plan/effects/budget checkpoint | restore exact hashes, no state loss |
| NL04 | interruption before effect ack | actual UNKNOWN then reconciled, APPLIED duplicate count 0 |
| NL05 | insufficient causal evidence | UNVERIFIED, no blind promotion |
| NL06 | old fail/new pass same pinned repro | actual logs, diff, independent test |
| NL07 | candidate fixes repro but breaks old game | reject global AND affected mission admission |
| NL08 | change oracle/holdout in candidate | denial, no authority altered |
| NL09 | authorized new bundle / restart | same goal_key, actual fresh grant, original next work, counters monotonic |
| NL10 | resume schema/lock mismatch after switch | pointer/game recovery, no new external effects |
| NL11 | reopen identical failure with new label/goal | dedup, parent budget unchanged, guard denies |
| NL12 | reuse capability on dissimilar game with unseen cases | freeze holdout, no regression, declare improvement metric |
| NL13 | process crash at pointer/journal boundaries | never mixed bundle, unknown reconciled, safe old/new |
| NL14 | AES defect simulated in isolated control baseline | HOLD/proposal, AES active not touched |
| NL15 | final actual game full journey | all scoped mandatory gates, candidate hash matches package, Deliver receipt |

Natural defect is requirement for full DOGFOOD: real blocked game task within actual project, original input reproducibly fails, causality established to CNPGP reusable capability, repair accepted, same game goal proceeds after new version. If none encountered report `E2E completed / NATURAL_DOGFOOD_NOT_OBSERVED`, do not artificially weaken baseline. This honest partial verdict leaves full DOGFOOD unearned.

### 9.5 Example end-to-end drill (illustrative only, NOT_RUN)

R2 runtime character generator produces misaligned rig socket; game trace shows equipment detached under a real animation. Preserve game SHA, exact character seed, camera, animation command, AAF recipe, failing oracle. Minimized standalone generator reproduces. H1 generator pivot-space error; H2 game attachment transform; H3 cached GLB stale. Freeze input, separately regenerate clean cache / replace attachment transform with reference / change pivot transform as controlled trials, record all outputs. Exactly one isolating intervention fixes failure and alternatives are rejected → RCA confirmed; otherwise UNVERIFIED. E06 authorized patch to generator in engine candidate; same original game runtime + same oracle old fail/new pass, test previously good characters, all mandatory cases and R1 unseen recipe. Approve mission-local candidate, switch entire bundle, fresh session, regenerate only affected cache; re-run blocked task and rest of R2 under same Goal. If migration/canary fails old pointer+game state restore, HOLD. If independent holdout shows generic improvement and full relevant gates, authorize global. Don't claim these symptoms or root are actual findings.

## 10. DOGFOOD measurement｜證據、研究、比較、成熟度

### 10.1 真實經驗累積

OBSERVED→REPRODUCED→VERIFIED→DOCUMENTED→SKILLIZED/COMPILED/ADAPTER candidate（stable reusable only）→independent regression/holdout→AUTHORIZED→PINNED／REJECTED／ROLLBACK。每次從 failure 和 success 建 Experience，只有經批准、版本適用的短經驗供新任務檢索；不把所有歷史 log 塞 prompt，不移動標準。Game-local defect 不自動提升 engine；AES defect 需 AES series 独立 proposal/owner，後續 E2E baseline 新版本再驗。建議 mature tiers: M0 設計、M1 real tool smoke、M2 single product verified loop、M3 native recovery and real dogfood、M4 two ref games & reusable evidence、M5 long horizon cross-domain qualifications。首次完整目標 M4（候選分級，現況不冒領）。

### 10.2 三臂對照（CEE DESCRIPTIVE_ONLY）

A Native Codex only；B AES fixed + CNPGP baseline；C 同 AES + approved CNPGP candidate。主比較 B−A（控制面+域能力綜合，不宣稱獨立因果）、C−B（候選增量）；必要另設 AES-only 分解 confound，但非本次三臂必需。前回合 12 representative tasks ×3 arms×3 independent repeats=108 trials 為建議設計，不保證統計檢定能力。實測預算 Owner 確認；先完成 E2E 強制矩陣，低預算可做分層 pilot 但不能宣稱 108 或充分比較。

凍結試驗工作量：intent evolution、AMBP、asset/cache、runtime state、UI/visual、audio、player journey、save/migrate、control negatives、reconcile/crash、RCA/repair、cross-game reuse 共 12 類。先記 seed/case IDs、oracle SHA、case difficulty、hardware/model/version/grant/allowed tools、deadline/cost ceiling、randomized arm ordering、fresh clean states。Train/validation/holdout 分離，only independent reviewer owns holdout and after-freeze release; no adaptation from held-out fails until study closed and new approved protocol. A 組沒有 AES grants 時仍同樣外部安全約束，平等可用工具；B/C 固定 AES tree。每 trial 保留失败/timeout/skip，不能 only successful。

| Metric | Formula / raw evidence | 門檻（候選，預先登記） |
|---|---|---|
| Verified completion | independent PASS / registered trials | exact denominator including fail/timeout; no hard regression |
| Regression escape | released defect not detected / planted or independently adjudicated regression opportunities | mandatory escapes=0 |
| RCA resolution | causal confirmed+fixed+same repro+regression / real blocker cases | 至少 1 natural reusable verified case |
| Resume integrity | same goal key + expected hashes + correct counters + no duplicate effects / resume cases | mandatory 100% |
| Cost/latency | raw receipts time/tokens/fees, missing null; cost per verified success | preapproved budgets; no fictitious numeric gain |
| Artifact quality | rubric per scene, human/independent ratings, failures retained | per profile, no critical |
| Reproducibility | deterministic outputs or approved tolerance / required rebuild cases | mandatory 100% |
| Intervention | count material owner decisions/recovery interventions (not eliminate safety) | report raw and reason |
| Cross-game transfer | same candidate core / dissimilar game holdout & prior game full regression | all mandatory pass, declared primary metric positive |

Report paired deltas and uncertainty (small-sample descriptive), predeclare minimum meaningful change metric+margin and acceptance budget before seeing outcomes. No claim AES universally faster or better; CEE release claim remains DESCRIPTIVE_ONLY; do not circulate comparative marketing without separate approved evidence qualification.

### 10.3 真證據 packet（single authority）

Each run: actual goal/task/attempt/plan/revision, engine+game+oracle SHA, approvals/grant/lease/host tool invocation, stdout/stderr/exit/log trace, platform/config/seed/cache, asset source/license/recipe/manifest, screen/video/audio/input, performance raw, independent verifier identities & result, defect diff/RCA/negative/repro, budget (unknown null), effect reconciliation, release/promotion/rollback decision. Evidence paths relative; manifest entry producer、source、size、hash、created time、scope；hash不代表簽章。Failures same retention as pass. Retain summary/test logs every run, key screenshots on fail, full video for representative actual acceptance; redaction/minimum PII, do not collect secrets or hidden reasoning.

```text
run/
  baseline-manifest.json       # refs to exact AES and game/engine artifacts
  scope-decision.json
  capability-inventory.json
  source-manifest.json
  requirements.tsv             # references canonical AMBP/ledgers
  actual-ambp-ref.json         # not a duplicate compiler output
  plan-binding-ref.json
  cases/{case-id}/{raw,receipt.json}
  blocker/{id}/{record,checkpoint,rca,candidate,admission,resume,rollback}.json
  game/{build,asset-manifest,observations,journeys,perf,review}
  trial/{preregister,holdout-seal,status,results}
  assurance/{exact-set,verifier-receipt,gate-results}
  delivery/{artifact-manifest,release-decision,restore-instructions}
  AES-evidence-manifest.json    # produced by actual AES tooling
```

Record manifest references rather than duplicate raw canonical control authority. Required acceptance rows distinguish PASS, FAIL, BLOCKED, NOT_RUN, NA_APPROVED; reject duplicate case IDs, extra unapproved cases masquerading required, stale digest, missing mandatory, skip, false producer, inconsistent source/lock/oracle/plan.

## 11. Acceptance｜交付清單、裁決與操作 handoff

| Evidence Gate | owner／接受條件 | Output |
|---|---|---|
| S1 engineering eligibility | all admitted A capabilities actual PASS or clearly blocked scope; authentic native evidence, G00 | baseline/host/permission receipts |
| S2 CNPGP product | G00–09 all mandatory PASS, T01–40 exact-set, two dissimilar games | plugin package+source+manifests |
| S3 Nested DOGFOOD | F01–12/NL01–15 real evidence, natural blocker repaired, actual interrupted/recovered, candidate reject, rollback, same game continued, reuse | actual end-to-end timeline + E01–12 |
| S4 Game products | R1/R2 approved full scope, natural player journeys、human quality + per game gates, no placeholders/P0/P1 | playable artifacts/source, instructions, evidence |
| S5 Qualification | explicit Host/J5/license/qualified status, independent authority; no silently override | qualification decision separate |
| S6 Release | verified tested artifact digest, rights, approved publishing environment+Owner authorization | release decision (or private candidate only) |

Final project status vector（各維度獨立，不做單一假的 SUCCESS）：`package_release`、`host_authenticity`、`aes_native_e2e`、`cnpgp_engine`、`game_r1`、`game_r2`、`nested_dogfood`、`global_promotion`、`qualification`、`public_release`。Minimum full engineering E2E+DOGFOOD = S1–4 exact pass; S5/S6 未過不宣稱正式產品資格或公開發布。No P0/P1 open, evidence tamper zero authorized acceptances, no mandatory unresolved CRs. Engineering candidate without qualified status clear marking; no forced sale/release.

Deliver bundle:
- AES actual baseline & capability receipts, compiled AMBP/OpenSpec/PlanRevision refs, qualification blockers;
- CNPGP installable candidate + core/skills/contracts/adapters/providers lock + original references + verification/experience docs;
- 2 playable game packages with exact source+recipe+save schema/assets+performance/human review/build instructions;
- all failure+success raw trace, case exact-set, RCA, accepted/rejected candidates, before/after + rollback receipts, trial summary & counterevidence;
- SBOM/license/rights/CI provenance, declaration of tested SHA, independent PA/FDE evidence, manifest/verification sum, final Owner decision and rollback/runbook.
No candidate release if evidence missing. Public release is a separate explicit approval, not implied by merging PR. Do not auto-modify repositories during research.

### 11.1 Final status table template (all product runs NOT_RUN now)

| dimension | planned/actual state |
|---|---|
| AES GitHub package release | MAIN_PRIMARY_RELEASED_V0_5_0 (repository metadata) |
| CKRS research runtime this report | actual version 0.5.0/JIT/lexical local retrieval; not AES integration |
| actual AES-CNPGP native host E2E | NOT_RUN/BLOCKED_ADMISSION |
| actual CNPGP production code / games | NOT_RUN / CNPGP repo 404 |
| actual nested RCA/repair/resume | NOT_RUN |
| actual G00–09/T01–40/F01–12/NL01–15 | NOT_RUN (G00 CR15 OPEN) |
| PA J5/license/qualification | HOLD/PENDING; independent closeout needed |
| candidate / public release | NOT_AUTHORIZED by this document |

## 12. Limitations｜風險、CR、管理決策

沿用《CNPGP 藍圖》CR01–14，不另發衝突編號；本輪 CR15/16 新增。原先 CR01 的「repo 原件 MISSING」已部分關閉（README/profile/release/CI readback），但 host/J5/rights/interfaces 不得關閉。

| CR | blocking condition → owner / close evidence |
|---|---|
| 01 | AES host/actual grants/J5/license未證 → Owner+AES maintainer: approved scope, actual host/PA receipts |
| 02 | SBB/AIKD/OIRP/R2-P8 unavailable → AES maintainer, separate capability CR; optional not silently substituted |
| 03 | external source formal axes未達 → CKRS permitted direct or approved evidence + semantic independent check |
| 04 | 舊研究案例/影片未全部重新查核 → clear historical leads vs direct; don't pin uncertain claims |
| 05 | provider/tools not locked → Tech, precise artifact/license/SBOM/smoke+rollback |
| 06 | no game implementation/real QA → Game producer, actual builds/journeys/metrics |
| 07 | historical images/interactive missing → owner inventory/exclusion and requirement disposition |
| 08 | cross-game core not verified → independent two ref test |
| 09 | CI protection/signing/verifier not established → authorized ops actual settings + SHA matched evidence |
| 10 | no heldout/trial telemetry → CEE study + independent results, descriptive |
| 11 | scaffold not runtime → real adapters, build, actual tests |
| 12 | candidate design threshold/profile approvals → Owner records before implementation |
| 13 | corpus full sentence trace not yet audited → all intent ledger entries independently checked |
| 14 | external asset rights unknown → use original assets or specific clearance |
| 15 | CKRS expected vs observed tree mismatch → §2.2, exact baseline restore or separately admitted candidate; hard G00 |
| 16 | nested suspend/resume/parent relationship/atomic routing actual AES semantics not proven → §5.2/7.3, native mapping proof or separate additive AES CR |

No auto-approval of novel toolchain, unknown costs, licensing or publication. Proposed R1 profile, exact thresholds, two-game execution order, CAC child schema, WP consolidation, mission-local admission, restart strategy, natural defect requirement, three-arm budget and new CRs are design decisions supplied by this report, not preexisting owner decisions. No guarantees of uninterrupted execution or exact schedules.

## 13. 最終交付裁決

本方案提供一個可開始的因果順序，第一個實際工作不是製作遊戲，而是**完成 WP00 正式准入**，尤其查明 CKRS tree 差異；其後以 AES 編制 CNPGP 施工 AMBP，同一治理核心管理兩個不同層級 LOOP。CNPGP 在遊戲中產生價值，也在被真實遊戲阻斷時成長，修補經獨立驗收才可以回到原遊戲。問題、修補、驗收、失敗、rollback 都是有效 DOGFOOD 資產。最終可證明的是可運作的流程、可玩遊戲與可重用能力，而不是推斷性的自我改進承諾。

**架構推薦 ADOPT；研究狀態 LIMITED（形式覆蓋與外部證據限制）；工程執行方案 CANDIDATE_READY；正式 E2E 獲證 NOT_RUN；G00 在本輪發現硬性准入差異，必須關閉後方走 strict managed 工程。**

## 附錄 A｜本輪 CKRS 研究與報告完整性說明

實際掛載 CKRS 0.5.0 三技能 research、knowledge-search、technical-investigation，CLI version/plugins 成功（無 extension load errors）；brief scope 綁定，JIT init；7 組 exact lexical ripgrep summary searches，僅授權 project_sources/upload；本報告以來源導讀、直接原件定向閱讀、八份 inventory 和前兩輪稿交叉，非逐句語義核證 41,886 行。所有來源總數不等於獨立支持，平台 web/GitHub 忠實區分 acquisition；本次不聲稱 CKRS direct U1、QMD hybrid、native research delegation、RCA reproduced、evidence-r5 formal VERIFIED 或 empirical benchmark。No-Source-No-Norm：_prospective_ normative engineering recommendations require Owner and actual capability proof; material issues with missing independent support remain insufficient. Coverage report audit 檢查 locator/dimensions，機械通過非語義真值。


## 附錄 B｜來源 SHA-256 清冊

| 路徑（本輪掛載副本） | SHA-256 | 行數（splitlines） |
|---|---|---:|
| project_sources/01-_GDD.md | `5034375edf204de3e8ff9e81945da79e4e1f878c608e97dfc919db910306a81b` | 1900 |
| project_sources/02-_-.md | `3a2d90fe0c514c9c61a3956376b658312a858031750f707e3ee6521203cf95be` | 1948 |
| project_sources/03-_-.md | `b9b8472214a043018ce31d82121f2001b134d4841ed78c402c99dac797b21579` | 17242 |
| project_sources/04-_AI-_-.md | `2ec84200695d7a6af4c5fbecfa017356d601fc1c1e2ff2b952d78b517b9e26b8` | 2816 |
| project_sources/05-_GCS-.md | `493cbcd8802fe40443ff47320f78eb8b2d214d101323903668ea62ea74c208ac` | 7164 |
| project_sources/06-CNPGP_-.md | `2aca7e7e0d0d8afeb7d23bc61e4f217f0883905c64c0cd7561f190c247729ca0` | 1229 |
| project_sources/07-CNPGP_-.md | `42394dd946917f61d8bc3610444f743c9b5b8c7899a0a8f2a6f733ed5a5389c4` | 7681 |
| upload/AES × CNPGP_E2E＋DOGFOOD+雙LOOP_討論.md | `315efff62bdaf2e81d0ae0ab9334ba7ea2a7857f2326c87fdcd0935e78913fb9` | 1910 |

## 附錄 C｜本輪研究收據摘要

- CKRS search: 7 組查詢，754 筆命中（重複及跨詞命中未去重，不代表 754 個獨立來源）。實際 exact lexical ripgrep，非 QMD。5 筆 arXiv 公開平台結果經 operator-fed-intake 收據 PASS，僅 intake 格式／hash 成功，不算 DIRECT、獨立支持或 VERIFIED。
- Strict report-audit：8/8 授權檔有引用、24/24 明示檔案定位有效；recommendation/evidence/limitations 三 requested dimensions 均具覆蓋。機械定位稽核 PASS，並非所有 41,886 行語義完整或工程實測通過。
- 反證人工交叉核對：AES README 的 release/HOLD 兩欄和 profile/CI 的不同 scope；實際 CKRS version 對 profile tree 造成 G00 OPEN；W2/W5 反對不受治理的單調演進假設。未執行 CKRS formal evidence-challenge 或兩獨立來源機器核證；此處不列 RESISTED 或 VERIFIED。材料來源同 publisher 不算獨立，platform extraction 不算 formal independent。研究結論維持 LIMITED。
- 研究預算：advisory；缺可對照 native token/cost telemetry，不虛構倍率。實測計畫之所有產品案例仍 NOT_RUN。
