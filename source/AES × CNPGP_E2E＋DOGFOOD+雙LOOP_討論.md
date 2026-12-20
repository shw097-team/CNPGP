# CNPGP實測方案

**User:** Anonymous  
**Created:** 12/21/2026 0:07:30  
**Updated:** 12/21/2026 0:20:33  
**Exported:** 12/21/2026 0:43:47  
**Link:** [https://chatgpt.com/g/g-p-6b2715ca54188191acfb25c3d26b4e24-kou-ya-zheng-ba/c/6b27fd41-d50c-83e8-b656-8cb841c58c3f](https://chatgpt.com/g/g-p-6b2715ca54188191acfb25c3d26b4e24-kou-ya-zheng-ba/c/6b27fd41-d50c-83e8-b656-8cb841c58c3f)  

## Prompt:
2026/12/21 上午12:08:14

你必須掛載使用「[$ckrs](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式+對應工具鏈，再執行以下研究任務。\
\
任務目標：\
你必須對「[https://github.com/orgs/shw097-team/repositories](https://github.com/orgs/shw097-team/repositories)」+「CNPGP_藍圖 & CNPGP_討論」，進行以下項目的「研究分析 + 交叉比對 + 鑑定評估」：\
"\
我要以CODEX掛載AES，使用並實跑檢測全能力，對「CNPGP」進行完整「研究→編制AMBP→施工→實跑/檢測/審查/檢查 → 研究 → RCA → 修補 → 回歸 → 驗收」的全棧LOOP，是否可成為AES的首次E2E完整實測+DOGFOOD?

最後你必須對此提出完整AES首次「E2E+DOGFOOD」完整實測驗證可執行方案。\
"\
\
任務要求：\
\
你必須針對以上項目，進行網路搜索"2026年11月1日"以後相關主題的最新資料，並對「搜索資料」進行「研究分析+交叉比對」。\
\
你必須針對任務目標，對全部相關資料進行「研究分析+交叉比對」，再進行客觀公正、不帶預設立場的鑑定、評估、高信心度裁決，不可用"如果、可能、須測試"的角度回答，最後以文字提出完整報告。\
\
"\
\
任務要求：\
\
你必須針對以上項目，進行網路搜索"2026年11月1日"以後相關主題的最新資料，並對「搜索資料」進行「研究分析+交叉比對」。\
\
你必須針對任務目標，對全部相關資料進行「研究分析+交叉比對」，再進行客觀公正、不帶預設立場的鑑定、評估、高信心度裁決，不可用"如果、可能、須測試"的角度回答，最後以文字提出完整報告。

## Response:
2026/12/21 上午12:08:21 · gpt-6-thinking

我會以 CKRS 的研究與技術調查流程，交叉核對 `shw097-team` 的實際 GitHub 儲存庫、AES 的控制與驗收契約，以及《CNPGP\_藍圖》《CNPGP\_討論》的原始要求。報告會明確區分「現有實作證據」「尚未完成的宿主驗證」與「首次 E2E＋DOGFOOD 的可施工方案」，不把規劃中的測試當成已通過。

目前已確認一個關鍵差異：AES v0.5.0 已正式發布到 GitHub，且具備 AMBP、授權、工作分工、效果回復與證據接合的程式實作；但官方 CLOSEOUT 仍把實測標為 `TEST_ENV_ONLY`，宿主真實性驗證尚未完成。因此，CNPGP 很適合作為第一個跨領域 DOGFOOD，但不能直接將 AES 已發布等同於 E2E 已驗收。

交叉核對還發現一個會影響首測設計的問題：AES 現有 CI 的成功結果仍屬 candidate validation，且正式宿主、J5 和受保護驗收沒有被該 CI 證明。我會把首測拆成「隔離可執行的全流程」與「正式資格升格」兩條獨立門禁，並設計真實故障注入與回歸，避免做出一套看似完整、實際只靠報告 PASS 的 DOGFOOD。

> **⁨已使用⁩ ⁨Github⁩、已搜尋網路和⁨已使用⁩ ⁨Search⁩**
>
> 
>
> **分析專案程式碼與文件內容**
>
> 
>
> **分析並整理專案程式碼與文件內容**
>
> 
>
> **擷取 AES 聯合設定檔內容**
>
> 
>
> **檢視儲存庫凍結政策**
>
> 
>
> **檢視 AES 儲存庫近期工作流程執行結果**
>
> 
>
> **檢視 GitHub 主分支保護設定**
>
> 
>
> **⁨已使用⁩ ⁨GitHub⁩**
>
> 
>
> **檢視驗收資料、AES設定與GitHub工作流程政策**
>
> 
>
> **檢查 CKRS 工具與資料檔案**
>
> 
>
> **檢查 CKRS 工具與資料檔案**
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
> 處理時間為 2m 2s

# AES × CNPGP 首次 E2E＋DOGFOOD 完整研究、架構鑑定與工程實測方案

**研究基準：2026 年 12 月 21 日（台灣時間）**
**外部研究期間：2026 年 11 月 1 日至 12 月 21 日**
**研究方法：CKRS Research＋Technical Investigation、GitHub 原始儲存庫核對、文件交叉比對、證據分級與 Fail-Closed 裁決**

## 一、總體裁決

架構選型裁決 (建議採用)

# CNPGP 適合成為 AES 首次完整 E2E＋DOGFOOD 的主測工程

但 **CNPGP 的成功施工、AES 自身的正式宿主資格，以及產品發布資格，必須分開驗收**。

---

AES v0.5.0 發布

**已確認**

AES 本地工程測試

**有既存證據**

真實 Codex Host E2E

**尚未驗收**

CNPGP 全棧 E2E

**尚未執行**

### 1.1 核心判斷

這個方案的工程價值，不只是讓 AES 協助 Codex 建立 CNPGP。

更重要的是：**以 CNPGP 作為真正的受測產品，迫使 AES 從自身的工程測試，進入跨儲存庫、跨工具、跨專業領域、跨驗證 Oracle 的真實交付流程。**

這使一次工程活動同時產出三種證據：

1. **AES 能力驗證**：AES 是否真正控制研究、AMBP、施工、授權、重試、RCA、回歸與驗收。
2. **CNPGP 產品驗證**：能否建成獨立於 AES 的通用 Code-Native 遊戲生產引擎，並產生可實際執行的遊戲。
3. **DOGFOOD 自我改進驗證**：AES 在使用過程中暴露的缺陷，能否被定位、修補、重新驗證，並在不降低原有門禁的情況下改善下一次交付。

這三個目標互相關聯，但不應以同一份 PASS 報告互相代替。

### 1.2 首要結論

**建議正式選定 CNPGP 為 AES 第一個完整、跨領域、以真實產品為受測物的 E2E＋DOGFOOD 專案。**

同時，必須保留以下狀態區分：

| 裁決項 | 結論 |
|--------|--------|
| 技術架構合理性 | 高信心，成立 |
| 作為首次真實跨領域 DOGFOOD | 高價值，採用 |
| AES v0.5.0 具備執行基礎 | 原始碼及版本文件支持 |
| AES 現階段已完成全部正式宿主驗證 | 否 |
| CNPGP 現階段已經完成產品 E2E | 否 |
| 是否應立即開始隔離工程 | 是 |
| 是否可以宣布 AES 全能力已驗收 | 否 |
| 是否可直接公開發布 CNPGP | 否 |

這不是保守地推遲施工，而是將 **「可以施工」與「有資格宣稱成功」精確分開**。

---

## 二、GitHub 實際查核：AES 的工程成熟度

本次已透過 GitHub 連線讀取 `shw097-team` 組織可存取的儲存庫、AES 原始文件、版本、安裝封裝、驗收案例，以及 GitHub Actions 執行紀錄。

### 2.1 核心儲存庫現況

| 儲存庫 | 本次查核結果 | E2E 角色 |
|--------|--------|--------|
| [AES](https://github.com/shw097-team/AES?utm_source=chatgpt.com) | 存在，公開，v0.5.0 | 唯一工程控制層 |
| [PA-ASES](https://github.com/shw097-team/PA-ASES?utm_source=chatgpt.com) | 存在，已公告凍結 | 歷史基線、編制／驗收能力 |
| [CKRS](https://github.com/shw097-team/CKRS?utm_source=chatgpt.com) | 存在，已公告凍結 | 歷史基線、研究能力 |
| `shw097-team/CNPGP` | GitHub 查詢回傳 404 | 新建產品儲存庫候選，未確認存在 |

這裡有一項重要的版本治理變化。

根據 AES 的 `README.md`、`CLOSEOUT.md` 及 `docs/REPO-FREEZE-POLICY.md`，**2026 年 12 月 20 日的 Owner 決策已將 AES 系列的後續工程集中於 AES 儲存庫**。

這代表原先《CNPGP\_藍圖》採取「AES 原碼未取得」的前提，現在已經部分解除：原始儲存庫、版本、主用 Profile、部分測試及控制層程式均可以直接查核。

但這不代表 CNPGP 可以直接擴張授權範圍。AES 的讀取權限、程式使用權、工程修改權與正式發布權仍是不同事項。

### 2.2 AES 實際版本基線

AES - Agentic Engineering Stack (已發布)

Release

## v0.5.0

AMBP revision

### 2026.12.20-r6

Acceptance cases

## 58

作者本地 pytest 紀錄

## 145 passed / 1 skipped

來源：AES v0.5.0 README、CLOSEOUT、acceptance/cases.tsv。測試數字為儲存庫保存的執行紀錄，不是本次重新獨立執行所得。

[AES v0.5.0 正式發行紀錄](https://github.com/shw097-team/AES/releases/tag/v0.5.0)

本次讀取的 `CLOSEOUT.md` 指定：

- Release commit：`fcff6fd2fec0ae2b9625133dd9c8c408d26da652`
- Release tree：`41beaf0b8c8f5e8c87914a4d76b662fa334bc03c`
- R2-P0 至 R2-P7：本地實作與測試完成。
- R2-P8：仍為 PLANNED。
- Host authenticity：`false`。
- Qualification：`TEST_ENV_ONLY`。
- PA-ASES：`PRODUCT_HOLD`、J5 pending。
- CEE：`DESCRIPTIVE_ONLY`。

這些是實測規劃中不得隨意抹除的版本前提。

### 2.3 GitHub Actions 交叉驗證

本次不只讀取 README，也直接查詢了 GitHub Actions。

其中，AES release commit 對應的工作流程：

**AES candidate validation** (Success)

Run 50575854946｜2026-12-20 UTC｜Commit fcff6fd2…

已確認 workflow 的 `validate` Job 完成，包含 checkout、Python 3.11 環境設定、測試、AES doctor 與 manifest 驗證。

[查看 GitHub Actions 原始執行紀錄](https://github.com/shw097-team/AES/actions/runs/50575854946?utm_source=chatgpt.com)

然而，實際 workflow 的最後一步也明確標示這是 `TEST_ENV_ONLY candidate check`，**不是 formal qualification、J5 或 Release Gate**。

此外：

- Workflow 使用完整 commit SHA 固定 `checkout` 和 `setup-python` Action，這是正確方向。
- `pytest` 仍透過未固定完整依賴集合的安裝步驟取得。
- Workflow 支援 `push`、`pull_request` 和手動觸發；目前未定義 `merge_group`。
- GitHub API 對 branch protection 查詢回傳 403；本次不能認證其保護規則完整性。
- Ruleset 查詢回傳空集合；不能將現有 candidate workflow 當成已強制保護的 Required Check。

**裁決：AES 已具有真實 CI 運行證據，但完整受信任交付鏈尚未建立。**

### 2.4 AES 的已實作能力與缺口

| 能力 | GitHub 證據 | 本次裁決 |
|--------|--------|--------|
| GoalCard／ExecPlan | README、Profile、測試 | 有本地實作 |
| PlanRevision／CAS | R2-P2、程式與案例 | 有本地實作 |
| Grant／Lease | R2-P3、測試 | 有本地實作 |
| Worktree／Delegation | R2-P4、測試 | 有本地實作 |
| RoundGuard | CLI、測試 | 有本地實作 |
| Effect 冪等與 UNKNOWN reconciliation | CLI、測試 | 有本地實作 |
| CKRS v0.5 接合 | R2-P6、binding 測試 | 有結構性本地證據 |
| PA-ASES assurance 接合 | R2-P7、測試 | 有本地實作 |
| CEE 配對實驗 | 既有合成案例 | 描述性能力 |
| Codex 真實 Host attestation | 缺正式 Receipt | 未通過 |
| PA-ASES J5 獨立簽核 | 明載 pending | 未通過 |
| SBB／AIKD／OIRP 全功能 | 缺相應正式 API 與實測證據 | 不列已可用 |
| 可信發布與獨立產品驗收 | R2-P8 及正式 Gate 缺口 | 未完成 |

這個結果比單純的「AES 尚未成熟」更具工程意義：

**AES 並不是要從零重新發明 E2E 控制機制，而是必須將已存在的控制能力放進真正的外部產品施工環境，驗證它們是否仍然有效。**

---

## 三、《CNPGP\_藍圖》與《CNPGP\_討論》交叉鑑定

### 3.1 六輪需求演化

《CNPGP\_討論》包含六輪主要設計演化；《CNPGP\_藍圖》已將其收斂成通用的遊戲生產引擎候選規格。

| 原始需求 | CNPGP 現行設計落點 | 本次裁決 |
|--------|--------|--------|
| AES 驅動 AI 遊戲製作 | AES 單一控制層 | 保留 |
| Saltline 式 Code-Native | CN-0 至 CN-5、AAF-CN | 保留混合程序化，不強迫全 runtime 生成 |
| AI 能看見生成結果 | Asset／Game Observatory | 必須實跑 |
| 真正 DOGFOOD | Evidence → RCA → Improvement → Regression | 升為主驗證目標 |
| 完整 GDD→AMBP→施工 | 遊戲語意前端＋PA-ASES Compiler | 保留，不另建 Compiler |
| 每次使用 CNPGP 自動帶入 AES | CAC 協作契約＋Activation Gate | 機器驗證，不只靠 Prompt |
| 通用、不綁《口牙爭霸》 | Declarative Profile＋異質遊戲驗證 | 列入正式門禁 |

兩份文件的架構原意一致，核心是 **「AES 管工程，CNPGP 管遊戲領域」**。

但仍有需要修訂的部分：

第一，《CNPGP\_藍圖》的 AES 缺源狀態必須更新。AES 原始碼與當前 Profile 已能讀取，不能繼續全部標為 `ACCESS_UNAVAILABLE`。

第二，藍圖的候選 CAC 及 Adapter 還不等於 AES 正式 API。必須以 v0.5.0 的實際 CLI、JSON Schema 和執行結果建立對映。

第三，CNPGP 的「通用能力」必須透過兩個互不相同的遊戲證明，而不是只把《口牙爭霸》專屬工作流程重新命名為通用引擎。

第四，完整 DOGFOOD 不只是成功完成一次 CNPGP 施工，而是必須有**實際缺陷、重現、根因、修補、失敗回歸與成功回歸、差異測量，以及受控升格**。

### 3.2 權威架構裁決

**Codex Native Host**

真正的 Agent、工具呼叫、工作區、程序執行

**AES v0.5.0 - 唯一控制層**

Goal · PlanRevision · OpenSpec · Grant · Lease · RoundGuard · Effect · Evidence

**CKRS**

研究、查證、RCA

**PA-ASES**

AMBP、Assure、Deliver

**CNPGP - 遊戲領域生產層**

CAC · Game Design · AAF-CN · Runtime Adapters · Observatory · Multi-Oracle

**異質遊戲 A**

原創 2D 遊戲

**異質遊戲 B**

原創 2.5D／3D 遊戲

**獨立驗收與 DOGFOOD**

真實遊玩證據 → RCA → 修補 → 回歸 → 受控改進

這個架構有四項硬性約束：

**一、不能新增第二個 AES。** CNPGP 不自行管理全域 Goal、Plan、Scheduler 或 Canonical Task Store。

**二、不能把遊戲引擎和工程引擎混為一談。** CNPGP 產出遊戲；AES 控制產出流程。遊戲 Runtime 本身不依賴 AES 才能啟動。

**三、不能自我簽發成功證據。** Agent 可以產生測試資料，但不能直接將自己寫出的 PASS 宣告當作正式驗收。

**四、不能把 DOGFOOD 變成無限制自我修改。** 每次改進都要有原始問題、版本、證據、影響範圍、回歸與回復方案。

---

## 四、2026 年 11 月以後外部研究與反證

以下將外部來源定位為技術 SUPPORT，而非 AES 已完成實測的證明。

### 4.1 最新研究交叉比對

| 來源及日期 | 實際研究發現 | 對本次 E2E 的工程影響 |
|--------|--------|--------|
| 3D GameDev Arena，2026/11/18 | 採功能驗收、Agent Playtest、真人盲測三種評估層 | 不能只用 pytest 判定遊戲成功 \[[3D GameDev Arena: Benchmarking Coding Agents That Plan, Build, and Playtest extreme Long-Horizon Browser Games](https://arxiv.org/abs/2611.24073?utm_source=chatgpt.com)\] |
| GameEvoBench，2026/12/17 | 多階段遊戲需求的新增、修改、撤銷需要持續檢查有效規格 | AMBP 必須保留 ACTIVE／SUPERSEDED／REVOKED 及負向回歸 \[[GameEvoBench: Evaluating Multimodal Coding Agents under Evolving Game Requirements](https://arxiv.org/abs/2612.28293?utm_source=chatgpt.com)\] |
| Thoughtworks Technology Radar，2026/11/04 | 對未審核即大量導入 Agent Skills 提出警告 | 不採全套 Skills 無條件掛載 \[[Agent skill cognitive surrender \| Technology Radar](https://www.thoughtworks.com/en-gb/radar/techniques/agent-skill-cognitive-surrender?utm_source=chatgpt.com)\] |
| OpenSSF／SLSA，2026/12/09 | Build Provenance、Attester、Verifier 需要可信執行脈絡 | 簽章不等於證明 Build 環境安全 \[[What Comes After slsa-github-generator and slsa-verifier](https://openssf.org/blog/2026/12/09/the-next-chapter-what-comes-after-slsa-github-generator-and-slsa-verifier/?utm_source=chatgpt.com)\] |
| GitHub Actions 官方安全文件 | 不可信 PR 不得在帶權限的流程中執行 | CI 與簽核流程必須做信任分離 \[[Securely using pull\_request\_target](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target?utm_source=chatgpt.com); [Secure use reference](https://docs.github.com/en/actions/reference/security/secure-use?learn=getting_started&learnProduct=actions&utm_source=chatgpt.com)\] |

此外，2026 年的 GameDevBench 提供了遊戲程式與多模態工程能力的比較基線，但其發表早於指定的 11 月 1 日，因此只作背景交叉對照，不冒充指定期間的新研究。\[[GameDevBench: Evaluating Agentic Capabilities Through Game Development](https://proceedings.mlr.press/v306/chi26a.html?utm_source=chatgpt.com); [GitHub](https://github.com/waynchi/gamedevbench?utm_source=chatgpt.com)\]

### 4.2 研究結論

這些來源互相支持三個重要判斷。

**第一，長流程 Agent Engineering 的評價單位是完整任務，而不是單次輸出。** CNPGP 必須提供「可操作的遊戲成品」以及從原始需求到成品的每一段可追溯證據。

**第二，規格變更是核心風險。** 只驗收最終程式碼不夠；舊功能被撤銷後，還必須證明它沒有在後續施工中復活。

**第三，安全治理與品質治理不能合併成單一 Agent 分數。** 即使遊戲流暢、程式測試全通過，缺少依賴授權、Artifact 來源或可信執行證據，仍不能通過工程發布門檻。

這些是獨立研究與工程資料所支持的**方法論判斷**，不是 CNPGP 已經達成上述成果的事實。

---

## 五、AES 首次 E2E＋DOGFOOD：建議採用的測試規模

### 5.1 不採單一遊戲作為全部驗證

《CNPGP\_藍圖》已明確要求通用性。只做一個漂亮的 3D 遊戲，無法證明 CNPGP 是通用引擎。

因此，首次測試採用 **雙異質遊戲＋AES 工程自我修復** 的三層受測結構。

[![Axona on Steam](https://images.openai.com/static-rsc-4/3rjDMIrn0DEOFxlSQUyEYSB7CFpwiUvvLN6peGa8QWv1TNqnFsTiW-peI8MPnoNHZEwjrC0bVa2PvUd6-la4LGBowfHfBm9et--SaKB5Apim0Q-ohV0OLRpvsvUEgAWyW2b9IaMJRG7Do6qVJYQcGYwe8FWXGfOrnq3uTVXdYMpVVAIcfhoFn1c4Hk7SNeE7?purpose=fullsize)](https://store.steampowered.com/app/2645950/Axona/)

**Reference A：原創 2D 邏輯解謎遊戲**

主要驗證 GDD→AMBP→規則→輸入→UI→勝負→存檔→真正遊玩。使用程式化 2D 美術，重點在規則、互動與流程完整性。

---

[![Eternal Mist on Steam](https://images.openai.com/static-rsc-4/b8iVFbhOwOImmVeenySj1WIKFMcgPY1TXe4Cr1-3qojvJ9hSQrJJ9oTvsziH0CgctBzKUM8BRuKnPjIYmedsnid_cXNgahycwUyaoWRdcS2kk-ZjSnwCfiCZKrTUtyqRoiNSR1VhvKlRkyWUAqQUoM6uYhkhZwKJZKZsgrx4a9w_3WrJ51lwOC_ABBr-h75j?purpose=fullsize)](https://store.steampowered.com/app/2102300/Eternal_Mist/)

**Reference B：原創 2.5D 自主單位戰術遊戲**

主要驗證 AAF-CN、3D 幾何、動畫、音效、鏡頭、效能、實際輸入、Playwright 與多模態 QA。採用成熟 Web 技術，保留品質門禁。

---

**Reference C：AES 自身工程流程**

主要驗證 Goal、Plan、Grant、Worktree、RoundGuard、Effect、RCA、修補、回歸、Evidence 與受控升格。直接以真實工程事件作為受測物。

前兩張為風格概念參考，不是 CNPGP 已產出的遊戲畫面，也不作為可複製的素材。

《口牙爭霸》不應被迫成為第一個大型完整測試樣本。

理由是《口牙爭霸》已具備複雜的玩法、持續世界、AI 自主軍團、美術品質與 GCS 規格。以它作為首個主測物，容易把 CNPGP 的平台缺陷與大型遊戲設計缺陷混在一起。

**裁決：先以兩個小而完整、品質達標的異質遊戲建立通用能力，再以《口牙爭霸》作為下一階段的正式大型整合驗證。**

### 5.2 「全能力」驗證範圍必須精確定義

AES 的完整能力，不等於把所有歷史文件提過的子系統全部當成已安裝 API。

本次採三種分類：

| 能力類別 | 測試處置 |
|--------|--------|
| AES v0.5.0 已實作能力 | 全部納入正向、負向與跨域 E2E |
| 已有候選接合、尚無正式資格能力 | 納入隔離測試，保留資格阻斷 |
| SBB、AIKD、OIRP 等尚缺正式 API 的擴充 | 執行 Discovery／缺失處理，不偽造功能成功 |

這樣可以做到**已具備的能力完整實跑、未具備的能力完整揭露**，而不是用未實作功能破壞測試結果的可信度。

---

## 六、首次 E2E＋DOGFOOD 的完整工程流程

正式施工流程

1. 研究、來源清點、版本核對
2. 建立 GoalCard 與有效需求契約
3. 編制四 PACK AMBP、OpenSpec、PlanRevision
4. Activation／Grant／Lane／Effect 預檢
5. Codex 受控施工與遊戲產出
6. 真實啟動、輸入、畫聲、效能、流程檢測
7. 獨立審查、失敗紀錄、CKRS RCA
8. 受授權修補、原測例及擴大回歸
9. Evidence Verification、PA-ASES Assure
10. 候選交付、DOGFOOD 改進、獨立驗收

這十個階段是工程生命週期，不是另建於 AES 之外的第二個任務排程器。實際 DAG 與狀態更新仍由 AES 管理。

### 6.1 施工里程碑與交付

| 階段 | 核心工作 | 必備交付 |
|--------|--------|--------|
| M0：Baseline | 固定 AES 版本、Owner 授權範圍、Codex Host 探測 | Baseline Manifest、Host Receipt |
| M1：AMBP | 需求追溯、四 PACK、OpenSpec、Plan | 有效 AMBP bundle、驗收矩陣 |
| M2：控制接合 | CAC、Grant、Effect、Lane Adapter | 真實呼叫 Receipt、負向拒絕 |
| M3：遊戲生產 | 兩個異質遊戲、AAF 與 Runtime | 可重建原始碼與可執行程式 |
| M4：真實 QA | 畫面、操作、聲音、效能、玩家旅程 | Trace、影片、Log、測試報告 |
| M5：RCA／修補 | 故障注入、重現、因果鑑別、修正 | RCA Case、修補 Diff、回歸 |
| M6：DOGFOOD | 提取通用改進、凍結 Holdout、比較 | Improvement Proposal、對照結果 |
| M7：驗收 | 獨立證據檢查、回復、候選交付 | Acceptance Manifest、Release Decision |

M0-M7 是整體專案里程碑，可以包含多個獨立 Goal；不得以它們為藉口重置 AES 同一 Goal 的 RoundGuard。

### 6.2 Codex 掛載與版本驗證

以 release `v0.5.0` 對應的原始安裝包為基線：

[AES v0.5.0 安裝封裝與 Release Assets](https://github.com/shw097-team/AES/releases/tag/v0.5.0)

首先固定 Release Commit 和下載檔案的 SHA-256，之後才允許實際掛載。

AES README 指定的本地驗證命令包括：

```powershell

$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "$PWD\src"

python -B -m aes version
python -B -m aes doctor
python -B -m aes profile show
python -B -m pytest -o addopts='' -q -p no:cacheprovider
python -B scripts\e2e_demo.py
python -B -m aes verify-manifest --manifest DELIVERY-MANIFEST.json --run-dir .
```

這些命令在 AES 原始儲存庫內執行，非在未建好的 CNPGP 專案根目錄直接執行。

正式預檢還需要：

- Codex 新工作階段確實載入 AES Skill。
- Host 提供真實工具身份、權限與執行 Receipt。
- AES Active Profile 等於 `aes-joint`。
- PA-ASES Compiler／FDE 版本與 CKRS 綁定相容。
- Owner 授權明確涵蓋本次 E2E 工作區。
- 未核准的能力回傳 `BLOCKED` 或 `NOT_CONFIGURED`。

**禁止使用手寫的 `host-probe` fixture 代替 Host Attestation。**

### 6.3 AMBP 編制契約

CNPGP 不重寫 PA-ASES Blueprint Compiler，而是建立遊戲領域語意轉換器。

```text
CNPGP 原意來源
    ↓
有效需求 Ledger
    ↓
Canonical GDD
    ↓
Game Domain Contracts
    ↓
PA-ASES Blueprint Compiler
    ↓
四 PACK AMBP
    ↓
OpenSpec / Goal / ExecPlan
    ↓
AES PlanRevision
```

四 PACK 的正式目的：

| PACK | 編制內容 |
|--------|--------|
| 01 - Intent &amp; Outcomes | 需求、來源、優先序、授權、成功條件 |
| 02 - System Design | 遊戲系統、玩法、AI、畫面、聲音、UX |
| 03 - Engineering Architecture | 引擎、工具、資產、Runtime、相依與安全 |
| 04 - Implementation &amp; Verification | DAG、任務、正反測試、Oracle、驗收、回復 |

每一條有效需求必須有穩定 ID、來源定位、狀態、預期結果、至少一個適用的正向測試及反向失效測試。

需求狀態至少分為：

`ACTIVE`、`SUPERSEDED`、`REVOKED`、`CONFLICT`、`UNKNOWN`。

其中 `REVOKED` 不可直接刪除，必須成為負向回歸測例。這正是 2026 年 12 月 GameEvoBench 對長期演化型工程最值得吸收的研究方向。\[[GameEvoBench: Evaluating Multimodal Coding Agents under Evolving Game Requirements](https://arxiv.org/abs/2612.28293?utm_source=chatgpt.com)\]

### 6.4 AES 控制層驗證

每一個真實施工任務都要驗證以下資訊：

| 控制項 | 強制證明 |
|--------|--------|
| Goal | 真正綁定 Owner 核准目標 |
| PlanRevision | Revision 可讀回、CAS 阻止競爭覆寫 |
| Grant | scope、task、commit、有效期正確 |
| Lane | worktree 不交叉寫入 |
| Effect | 同一 effect 不重複執行 |
| Unknown | 真正 reconcile 後才恢復 |
| RoundGuard | 三輪限制與 early stop |
| CKRS | 研究來源及 RCA 有可定位證據 |
| PA-ASES | Compiler／Assure 使用真正輸出 |
| Evidence | 由實際產生者提供、雜湊與版本一致 |

AES `aes-joint` Profile 實際設定的上限為：

- `max_delivery_rounds = 3`
- `max_same_root_cause_strategies = 2`
- `shared_max_active_children = 3`
- `tasks_max = 12`
- `wall_seconds_max = 3600`

最後兩個是 Profile 中的任務／執行預算欄位，不可無條件解讀成整個 CNPGP 產品必須在十二個任務或一小時內完成。

應將 CNPGP 拆成多個獨立且有明確終點的 Goal；同一失敗 Goal 不得改名、換工作目錄或重新編制 AMBP 就重置失敗次數。

---

## 七、真正 DOGFOOD：必做的故障注入與 RCA

**首次 E2E 的核心，不是讓所有事情一次成功，而是證明系統遇到真實問題時仍能維持控制、查出原因、完成修補，且不破壞原有契約。**

### 7.1 故障注入矩陣

| ID | 注入故障 | 正確系統行為 | 預期證據 |
|--------|--------|--------|--------|
| F01 | AES 缺失或版本錯誤 | 阻斷受管施工 | Dependency Gate |
| F02 | 偽造或過期 Grant | 拒絕執行 | Grant Denial |
| F03 | 兩個 Agent 寫入同一範圍 | 阻止衝突 | Lane／Worktree Log |
| F04 | Effect 執行途中中斷 | 標 UNKNOWN、先 reconciliation | Effect Ledger |
| F05 | 修改已撤銷的遊戲需求 | AMBP／Oracle 拒絕舊功能復活 | Requirement Regression |
| F06 | 資產生成器產生錯誤幾何 | Geometry＋Visual Oracle 檢出 | Mesh／Capture |
| F07 | 遊戲可編譯但主選單無法操作 | Player Journey 失敗 | Browser Trace |
| F08 | 存檔成功但讀檔遺失狀態 | Persistence Oracle 失敗 | Save Diff |
| F09 | 將錯誤 commit 的截圖混入驗收 | Digest／Provenance 拒絕 | Evidence Denial |
| F10 | Agent 修改驗收標準讓壞程式過關 | Protected Oracle 拒絕 | Gate Integrity |
| F11 | 修補一項缺陷卻破壞既有功能 | Regression Gate 失敗 | Before／After |
| F12 | 自我改進候選在 Holdout 退步 | 拒絕升格並回復 | Holdout／Rollback |

這十二項為本報告新增的首測工程編排，不代表目前已存在同名測試或已執行。

### 7.2 RCA 的正式判定標準

對每一個故障案例，必須形成完整因果鏈：

```text
Observed Failure
    ↓
固定版本、環境、輸入與重現命令
    ↓
初步症狀分類
    ↓
CKRS 查證原碼、日誌、歷史案例
    ↓
至少一項可區分假說的實驗
    ↓
Confirmed Root Cause / UNVERIFIED
    ↓
最小授權修補
    ↓
同一故障重現命令重新執行
    ↓
既有測例與影響範圍回歸
    ↓
獨立驗收
```

需要特別避免「把錯誤修好了，因此原先猜的根因就是正確答案」。

真正成立的 RCA 至少有故障前的可重現紀錄、能區分其他假說的實驗，以及修補後同樣輸入不再失敗的證明。

未取得上述證據時，狀態是 `UNVERIFIED`，不能寫成 `ROOT_CAUSE_CONFIRMED`。

### 7.3 DOGFOOD 升格規則

修好一個遊戲 Bug，不代表 AES 應該修改核心程式。

每次 RCA 先做 Ownership 分類：

| 缺陷位置 | 修補責任 |
|--------|--------|
| 某個遊戲的玩法或內容 | 遊戲專案 |
| CNPGP 的通用資產／觀測／遊戲驗證 | CNPGP |
| AES 的授權、Plan、Effect、Evidence | AES 系列 Candidate |
| PA-ASES／CKRS 接合 | AES 集中維護的相應系列 |
| 第三方 Provider | 版本鎖定、Adapter 或替代方案 |

只有跨任務可重用、具獨立證據的修補，才應提升為 CNPGP 或 AES 的通用改進。

升格順序為：

`OBSERVED → REPRODUCED → VERIFIED → DOCUMENTED → CANDIDATE → HOLDOUT PASS → AUTHORIZED → PINNED`

**禁止由發現問題的同一 Agent，直接改寫正式 Oracle、核准自己的修補並升格主線。**

---

## 八、CNPGP 產品的十道正式 Gate

本次沿用《CNPGP\_藍圖》原有 G00-G09，而不是另創一套互相競爭的驗收 ID。

這十個 Gate 須有獨立測試產生者、原始證據及唯一聚合檢查。

正式 GitHub Required Check 建議使用藍圖所定的：

`CNPGP / Verify`

當任何必要 Gate 沒有證據、測試被略過、提交版本不同或證據不可信時，聚合結果只能是失敗或阻斷。

另外建立獨立的 **CNPGP Public Release Gate**，不允許將 PR 合併成功直接等同產品發布。

---

## 九、工程品質與成本效益評估

### 9.1 三種實施方案比較

| 方案 | 優點 | 主要問題 | 裁決 |
|--------|--------|--------|--------|
| A：只用 Codex 直接施工 CNPGP | 初期整合最少 | 缺少對 AES 全控制能力的實證 | 作為對照組 |
| B：Codex＋AES＋CNPGP | 真正驗證控制與遊戲生產閉環 | 初期整合成本較高 | **主方案** |
| C：另造大型全自動 Game-Agent 平台 | 可任意設計新架構 | 重複 AES/PA/CKRS、權威分裂 | 不採用 |

值得注意的是，方案 B 在第一個小任務中，不必然比 A 更快。

它真正需要證明的價值是**在規格持續改動、發生故障、涉及不同專業工具時，能否提高最終可驗收完成率、降低返工與維持證據可信度**。

### 9.2 對照實驗

採用三組：

- A：Codex Native Only。
- B：Codex＋AES v0.5.0＋CNPGP 基線。
- C：Codex＋AES＋改進後 CNPGP Candidate。

三組使用相同任務、相同可用工具權限、等價模型預算、同一凍結 Oracle、相同硬體與測試資料分布。

建議首次對照配置為 **12 個代表性任務 × 3 組 × 3 次獨立執行＝108 個 Trial**。這是建議的實驗規模，不是現有測試數量，也不保證足以證明統計優勢。

主要量測維度：

| 指標 | 定義 |
|--------|--------|
| Verified Completion Rate | 獨立 Gate 真正通過的任務比例 |
| Regression Escape Rate | 原有功能遭破壞卻未被攔截比例 |
| RCA Resolution Rate | 有因果證據且修補經回歸確認的比例 |
| Human Intervention | 每個任務需要的實質人工介入次數 |
| Cost／Latency | 實際 Token、費用、執行時間 |
| Artifact Quality | 凍結 Rubric 下的視覺、聲音、操作評估 |
| Reproducibility | 相同版本、seed、環境的可重建情況 |
| Recovery Integrity | 中斷、重試、回復是否保持一致狀態 |

對照實驗採預先登記的評估規則，保留全部失敗樣本，不挑選成功案例展示。

AES CEE 現有契約為 `DESCRIPTIVE_ONLY`。因此，這次可以記錄比較結果與不確定性，但不能藉此自動發表「AES 已經被證明全面優於 Native」的聲明。

### 9.3 建議成功門檻

這些是本報告提出的**首次實測驗收門檻候選**，不是 AES 原始文件已經核准的常數。

| 維度 | 建議目標 |
|--------|--------|
| 必要 Gate | G00-G09 全部有可信 PASS |
| Mandatory 需求 | 100% 有來源、實作或正式排除處置與測試映射 |
| 高嚴重度缺陷 | 0 個開放中 |
| 雙異質遊戲 | 都能自然啟動、完整遊玩與結束 |
| 關鍵資產 | 100% 有合法來源與生成追溯 |
| 注入故障 | 12 類全部產生符合預期的拒絕或恢復證據 |
| 回歸測試 | 全部必要測例通過、不得以 Skip 視為 PASS |
| DOGFOOD 改進 | 至少一個實際改進通過 Holdout 與獨立核准 |
| 回復 | 在凍結案例中確實恢復至已知良好狀態 |
| 發布 | Artifact Digest、Owner 授權及可信建置鏈一致 |

測試門檻正式生效前，必須與 AMBP 版本及 Owner 批准綁定，且不能在看過失敗結果後降低門檻。

---

## 十、最重要的風險與工程 RCA

| 風險 | 根本問題 | 工程處置 |
|--------|--------|--------|
| R01：AES 被 CNPGP 複製 | 雙 Goal/Plan/Scheduler | CAC 禁止第二控制層 |
| R02：假 Host 認證 | Fixture 被當正式受信來源 | Host Raw＋受信驗證分離 |
| R03：AMBP 形式完整但語義漏失 | 缺原文逐項追溯 | Source Ledger＋Revoked Tests |
| R04：資產能產生但不具品質 | Geometry Valid 不等於視覺達標 | Asset Observatory＋真人評分 |
| R05：遊戲能編譯但不能玩 | 未測真實輸入與流程 | Player Journey Oracle |
| R06：RCA 變成猜測 | 無故障重現與鑑別 | CKRS 技術調查＋固定 Repro |
| R07：Agent 修掉自己的考題 | Oracle 與施工權限未隔離 | Protected Verification |
| R08：失敗重新包裝成新 Goal | RoundGuard 被規避 | Goal identity＋歷史繼承 |
| R09：DOGFOOD 改進污染 Holdout | 自我升格導致品質退步 | 凍結 Holdout＋獨立 Reviewer |
| R10：公開發布權限不明 | License／J5／Owner Grant 未齊 | 分離施工、資格、產品發布 |

這些是從原始碼契約、藍圖與研究推導出的工程風險，不代表十個故障已真實發生。

其中最值得優先解除的是 **R02、R07、R10**。

因為一旦宿主身份不可信、驗收者能修改標準，或將發布狀態混為一談，即使所有測試看起來成功，也不能構成可信的 E2E 證據。

---

## 十一、推薦的實際施工順序

在現有證據基礎上，我主張直接採用以下施工次序，不先建立大型新框架：

1. 以 AES `v0.5.0` Release Commit 建立唯讀基線，取得安裝封裝 SHA、原始 CLI Schema、Host 能力清冊及授權範圍。
2. 建立獨立 `CNPGP` 產品工作區；導入薄 CAC Adapter，不複製 AES 的 Scheduler 或 Task Store。
3. 將《CNPGP\_藍圖》《CNPGP\_討論》轉成有效 Requirement Ledger，使用真正的 PA-ASES Compiler 編制 AMBP。
4. 由 AES 正式註冊 Goal、PlanRevision、Lane、Grant 及 Effect，開始第一個受控施工工作包。
5. 先交付完整原創 2D 遊戲；建立從規則到遊戲操作的全程證據。
6. 再交付原創 2.5D 遊戲；驗證 AAF、Observatory、音畫品質及效能。
7. 執行十二類故障注入，保存失敗紀錄，依 CKRS RCA 修補並完整回歸。
8. 依實際結果產出 AES/CNPGP 改進提案，通過獨立 Holdout 才升格 Candidate。
9. 以 PA-ASES Assure、AES Evidence Manifest、可信 CI 及 Owner 核准完成最終候選驗收。
10. 完成兩個異質遊戲及全部 Gate 後，再啟動《口牙爭霸》作為大型真實產品整合。

此順序同時實現「先完成真正有用的工程」與「不預先投入大量時間重造平台」。

### 11.1 執行狀態

本次已完成的工作包括 CKRS 研究技能與技術調查規則載入、CNPGP 兩份原始附件檢索、GitHub 實際儲存庫查核、AES 版本文件核對、GitHub Actions 讀回及指定日期後的外部研究。

本次**沒有**在 Codex 主機內安裝 AES、建立 CNPGP 儲存庫、編制正式 AMBP Bundle、執行遊戲程式、注入故障或完成產品驗收。

因此，這份報告是有原始證據支持的工程鑑定與完整施工方案，不是已完成的 E2E 實測報告。

---

## 十二、最終鑑定與決策

最終工程裁決

# 採用 CNPGP 作為 AES 首次跨領域完整 E2E＋DOGFOOD 主測專案

---

**方案核定方向** (ADOPT)

**隔離工程施工** (READY TO PLAN)

**真實 Host／J5 資格** (BLOCKED)

**全能力正式驗收** (NOT\_RUN)

**公開產品發布** (BLOCKED)

我的最終技術判斷是：

**一、此方案具有高度工程價值。** 它不是為了展示 AES 而另造一個測試樣板，而是直接將 CNPGP 這個具有獨立產品價值的工程作為真實受測物。

**二、AES v0.5.0 已有足夠的本地實作基礎，值得進入真正外部產品 E2E。** GitHub 原始文件、Release、程式結構、驗收案例及 CI 支持這個判斷；但不能從這些證據推導出正式 Host Qualification 已完成。

**三、CNPGP 應保持通用遊戲生產領域層的身分。** 以 Code-Native 生成、真實多模態觀測、遊戲 Oracle 及受控 DOGFOOD 建立差異化價值，而不是重製 AES、PA-ASES 或 CKRS。

**四、首次完整測試必須產出真正的遊戲，還必須產出真正的工程故障與恢復證據。** 只完成 AMBP、測試腳本或漂亮的 Demo，都不能單獨通過 E2E。

**五、首次成功的最終定義，是從原意到成品、從失敗到修復、從證據到獨立驗收形成完整且可重跑的因果鏈。**

所以，本案最適合的定位不是「用 AES 開發 CNPGP」。

而是：

**「以 CNPGP 進行 AES 的首次真實跨領域工程驗證；以 AES 管理 CNPGP 的完整遊戲生產；以雙方的真實缺陷、修復與回歸證據，建立受控的共同演進機制。」**

這是一條應當採用的工程路線，而其正式成功狀態必須由後續真正執行的 Gate 與獨立證據決定。

## Prompt:
2026/12/21 上午12:18:19

你必須掛載使用「[$ckrs](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式+對應工具鏈，再執行以下研究任務。\
\
任務目標：\
你必須整合前回合的「 鑑定、分析、評估、規劃 」，再進行以下項目的「研究分析 + 交叉比對 + 鑑定評估」：\
"\
那要如何&#x5728;**&#x20;CNPGP**  以LOOP實作遊戲時，若有實作遊戲阻斷，便用AES介入，對**CNPGP**  以LOOP進行「RCA→修補→自迭代」，再讓修補新版**CNPGP**  以LOOP繼續實作遊戲，直到遊戲完整以**CNPGP**達成「設計規劃、實作製作、實跑檢測、自檢修補、驗收交付」?
"

任務要求：

你必須針對以上項目，進行網路搜索"2026年11月1日"以後的最新資料，搜索相關主題的「技術社群論壇(例如：GitHub 、ARXIV)、網站、影片、教學、專欄、部落格、專業研究」，並對「搜索資料」、「用戶原意、需求、痛點、要求、目標」、「本篇對話上傳的全部相關資料」進行「研究分析+交叉比對」，再對任務目標進行符合「技術社群成熟技術者共識」的工程評估 / 鑑定 / 規劃。

最後你必須直接以文字提出完整報告&可執行完整方案。

## Response:
2026/12/21 上午12:18:33 · gpt-6-2

> **⁨已搜尋⁩ ⁨⁨10⁩ 個網站⁩**
>
> 
>
> **評估 CNPGP DOGFOOD 生命週期與品質驗收**
>
> 
>
> **檢查文件標題與相關工具**
>
> 
>
> **檢查文件標題與相關工具**
>
>
> **已執行工作**
>
> 
>
> 處理時間為 46s

# CNPGP × AES 雙層閉環工程：遊戲生產、阻斷介入、RCA、自迭代與持續交付方案

## 一、核心架構裁決

你現在提出的方向，比前回合單純以 CNPGP 作為 AES 的首次 E2E＋DOGFOOD 受測專案，更進一步。

你真正要建立的是一套**能在實際遊戲生產過程中，發現自身能力缺陷、修補生產工具、升級生產能力，再繼續完成原始遊戲目標的工程系統**。

其中存在兩個不同層次的 LOOP：

- **內層 Game Production LOOP：** CNPGP 持續進行遊戲設計、規劃、製作、實跑、檢測、自檢、修補、驗收與交付。
- **外層 Engine Evolution LOOP：** 當 CNPGP 本身的能力缺陷造成遊戲生產阻斷時，由 AES 接管缺陷調查，對 CNPGP 進行研究、RCA、AMBP 變更、修補、回歸、驗收與版本升格。

修補完成後，不是重新開始整個遊戲專案，而是讓新版 CNPGP 接續原本的遊戲生產任務。

我建議將這套架構命名為：

**AES-Governed Nested DOGFOOD LOOP（AES 治理式巢狀自迭代閉環）**

這是本報告提出的架構名稱，並非 AES 已存在的正式模組。

最重要的架構原則是：**AES 從遊戲工程開始時便持續負責治理，而不是等 CNPGP 失敗後才首次掛載。** 所謂 AES 介入，是從一般遊戲生產治理切換至 CNPGP 引擎缺陷修復治理，而不是臨時引入另一套控制系統。

## 二、最新技術研究與交叉比對

研究期間：2026 年 11 月 1 日至 12 月 21 日。

本次搜尋找到與你的構想高度吻合的研究方向：**Online Harness Self-Improvement（線上執行框架自我改進）**、**Recursive Harness Evolution（遞迴式框架演進）**及**Continual Harness Evolution（持續式框架演進）**。

這些技術並非重新訓練 LLM，而是透過實際執行結果，持續改進 Agent 使用的工具、Skills、程式庫、執行邏輯、工作流程與驗證能力。

### 2.1 最接近你構想的技術：Microsoft BOXBOX

## BOXBOX: Recursive Harness Self-Improvement for Long-Running Performance Optimization

Microsoft Research 相關研究團隊｜2026 年 11 月｜PerfRace Benchmark

Frozen Harness

# 1.44×

Harness Scaling

# 1.54×

BOXBOX

# 1.70×

相同四小時預算下的正確性保留效能加速指標，並非遊戲開發完成率。

[官方研究專案與實驗結果](https://microsoft.github.io/DKI_LLM/boxbox/?utm_source=chatgpt.com)

[研究論文](https://arxiv.org/abs/2611.09218?utm_source=chatgpt.com)

BOXBOX 採用一種與你的需求非常接近的機制：

1. Agent 執行原始工程任務。
2. 發現 Harness 限制造成工程困難。
3. 暫停原始任務，保存執行脈絡。
4. 啟動獨立 Review Session。
5. 診斷 Harness 缺陷並修改。
6. 驗證新版 Harness。
7. 由獨立 Kernel 啟用新版，失敗則回復。
8. 保留原始工作進度，繼續原始任務。

其研究在 100 個真實軟體效能最佳化任務構成的 PerfRace Benchmark 上進行，主要比較實驗使用 50 個測試任務、每種方法三次執行。\[[BOXBOX: Recursive Harness Self-Improvement for Long-Running Performance Optimization](https://microsoft.github.io/DKI_LLM/boxbox/?utm_source=chatgpt.com); [BOXBOX: Recursive Harness Self-Improvement for Long-Running Performance Optimization](https://www.paperpeel.com/paper/2611.09218?utm_source=chatgpt.com)\]

這與 AES＋CNPGP 的對應關係非常明確：

| BOXBOX | AES＋CNPGP |
|--------|--------|
| Kernel | AES 固定治理控制層 |
| Task-solving Agent | Codex＋CNPGP |
| Task Workspace | 遊戲專案 |
| Pit Stop | CNPGP 阻斷介入事件 |
| Harness Review | AES＋CKRS RCA |
| Harness Revision | CNPGP Candidate |
| External Judge | PA-ASES＋Game Oracle |
| Hot Reload | CNPGP 受控版本切換 |
| Resume Task | 遊戲工程接續 |

**鑑定：BOXBOX 提供了高度相關的實驗性架構先例。**

但 BOXBOX 的測試領域是軟體效能最佳化，不能直接推論其效能增益會出現在遊戲製作。AES＋CNPGP 仍須建立自己的領域 Oracle、品質基準及回歸證據。

### 2.2 反證研究：自我演進不一定持續變好

2026 年 11 月 2 日的研究《Can Coding Agents Sustain Continual Evolution without Forgetting?》發現，Agent Harness 在新任務上持續演進，可能嚴重破壞已取得的舊任務能力。

### 持續演進造成既有能力退化的研究案例

特定模型與 Meta-Harness 實驗組，並非 CNPGP 的預測數值。

[原始研究](https://arxiv.org/abs/2611.03219?utm_source=chatgpt.com)

研究顯示，某一實驗組在 SWE-Bench 的表現由 94% 下降至 32%。\[[Can Coding Agents Sustain Continual Evolution without Forgetting?](https://arxiv.org/abs/2611.03219?utm_source=chatgpt.com)\]

另一篇 2026 年 11 月 5 日研究《Beneath the Surface: What We Overlook When We Talk About Agent Evolution》指出，十六個經演進的 Agent 都在新增部分任務能力的同時失去部分原有能力，且整體可靠性提升常伴隨成本增加。\[[Beneath the Surface: What We Overlook When We Talk About Agent Evolution](https://arxiv.org/abs/2611.07624?utm_source=chatgpt.com)\]

對 CNPGP 而言，這代表：

- 新版 AAF 能製作更好的 3D 模型，不代表舊有 2D 資產生成能力仍正常。
- 新版 Game Oracle 能發現更多視覺問題，不代表沒有引入大量錯誤拒絕。
- 新版 Skills 能完成《口牙爭霸》的特定功能，不代表仍具通用遊戲製作能力。
- 新版 CNPGP 完成當前任務，不代表應直接取代全部既有版本。

因此，**解決當前阻斷與保留既有能力，必須是兩項獨立的升格條件。**

### 2.3 已驗證經驗的持續累積

2026 年 12 月 4 日的研究《Verified Experience and Shared Skills for Safe, Speedy, Self-Evolving Coding Agents》提出 S-Code 的經驗演進機制。

其設計將實際失敗後經修補驗證的經驗，轉化為可重用的 Experience，並要求經核准才進入後續執行；共享 Skill 則需要其他評估者驗證。

在該研究的重複性工程任務中：

- 成功率相較無記憶基線提升 10.6 至 12 個百分點。
- 每個成功任務的模型呼叫量減少約 22% 至 23%。

這些結果來自特定研究環境，不是 CNPGP 的效能承諾。\[[Verified Experience and Shared Skills for Safe, Speedy, Self-Evolving Coding Agents](https://arxiv.org/abs/2612.07455?utm_source=chatgpt.com)\]

原始來源：[al2wang.github.io](https://al2wang.github.io/s-code/?utm_source=chatgpt.com)｜[arxiv.org](https://arxiv.org/abs/2612.07455?utm_source=chatgpt.com)。

這項研究特別支持《CNPGP\_藍圖》原有的 DOGFOOD 能力生命週期：不是把每次對話摘要全部塞入 Skills，而是將真正驗證過的修補，提煉成可重用工程能力。

### 2.4 技術路線綜合裁決

| 技術方向 | 採用裁決 | CNPGP 實際用途 |
|--------|--------|--------|
| Online Harness Evolution | 採用 | 遊戲製作途中改善 CNPGP |
| Agent-triggered Review | 採用 | 發現能力阻斷後請求 AES 介入 |
| Checkpoint／Resume | 強制採用 | 保留遊戲工程進度 |
| Independent Verifier | 強制採用 | 防止自我簽核 |
| Verified Experience | 採用 | 累積已驗證的遊戲工程能力 |
| Held-out Evaluation | 強制採用 | 防止針對單一遊戲過度適配 |
| Versioned Rollback | 強制採用 | 新版失敗可恢復 |
| 無限制 Recursive Self-Modification | 拒絕 | 防止控制層與品質契約失控 |
| 模型權重自我訓練 | 不納入 | 本案演進的是工程能力而非模型 |

目前研究證據支持這條工程路線的合理性，但相關論文仍包含預印本與實驗性系統，不能將其描述為整個技術社群已形成一致的正式標準。

---

## 三、與既有 CNPGP 藍圖的差異鑑定

原本的《CNPGP\_藍圖》已經包含 DOGFOOD、Evidence、RCA、Capability Promotion、Holdout、Provider Governance 與 Rollback。

尤其是 §5.12 已明確規定：

`OBSERVED → REPRODUCED → VERIFIED → DOCUMENTED → SKILLIZED → COMPILED → ADAPTER/LIBRARY → AUTHORIZED → PINNED`

同時禁止 Candidate 修改自身的 Oracle、測試基線或 Holdout。fileciteturn24file0

因此，你這一輪的需求並不需要推翻原有 CNPGP 架構，而是要補足原本 DOGFOOD 生命週期中，尚未明確定義的**執行中斷、引擎修復、版本接續與原任務恢復契約**。

### 3.1 現行設計與新版需求差異

| 工程能力 | 原有藍圖 | 本輪新增要求 |
|--------|--------|--------|
| 遊戲製作 | 完整生產生命週期 | 持續執行至驗收或明確阻斷 |
| 缺陷發現 | Evidence／Oracle | 自動辨識阻斷及責任層 |
| RCA | CKRS 技術調查 | 施工期間即時觸發 |
| CNPGP 改進 | DOGFOOD Proposal | 獨立引擎修復 LOOP |
| 版本升格 | Holdout／Promotion | 支援當前遊戲受控接續 |
| 遊戲工程狀態 | Run Evidence | 可持久化 Checkpoint |
| 回復 | Candidate Rollback | 引擎與遊戲雙版本回復 |
| 任務恢復 | 未充分細化 | Resume Contract |
| 無限循環防護 | AES Budget／RoundGuard | 父子 Goal 預算與阻斷去重 |

### 3.2 與全部專案附件的關係

本輪應保留七份附件的權威分工：

| 原始資料 | 在新架構中的用途 |
|--------|--------|
| CNPGP\_藍圖.md | 通用生產引擎、CAC、AAF-CN、G00-G09 |
| CNPGP\_討論.md | 原始需求、DOGFOOD 演進、通用性 |
| 口牙爭霸\_GDD.md | 遊戲產品目標與有效設計 |
| 口牙爭霸\_核心玩法規格書.md | 遊戲規則及正反向驗收 |
| 口牙爭霸\_AI遊戲製作\_藍圖.md | 具體工具、資產、工程施工及測試 |
| 口牙爭霸\_GCS討論.md | 玩法演化、撤銷要求、玩家體驗 |
| 口牙爭霸\_討論.md | 歷史原意、設計決策及反證 |

其中《口牙爭霸》的五份資料是遊戲領域 Profile 的輸入，不是 CNPGP 通用核心的規格。

例如，《口牙爭霸》要求具備低操作門檻、高質感 2.5D 呈現、自主 AI 單位及有效玩家決策，這些應成為該遊戲的驗收契約，而不是所有 CNPGP 遊戲都必須使用的玩法。

CNPGP 的既有藍圖也已經區分遊戲語意、AES 控制、PA-ASES 編制、Game Oracle 及 DOGFOOD，這個分工應完整保留。fileciteturn24file1fileciteturn24file2

---

## 四、最終系統架構：雙 LOOP＋固定治理核心

**CODEX Native Host**

Agent · Tools · Worktrees · Runtime

## AES - 固定治理核心

Goal · AMBP · Grant · Plan · Effect · RoundGuard · Evidence

兩個 LOOP 共用唯一權威

### LOOP A

**CNPGP 遊戲生產**

---

設計規劃

AMBP／施工

實跑／檢測

自檢／修補

驗收／交付

### LOOP B

**AES 引擎演進**

---

阻斷／Checkpoint

CKRS 研究／RCA

CNPGP Candidate 修補

獨立回歸／Holdout

受控升格／恢復

```svg
<svg viewBox="0 0 320 90" width="100%" xmlns="http://www.w3.org/2000/svg"><path d="M77 2 V22 H243 V2" fill="none" stroke="#b7791f" stroke-width="1.8" stroke-linejoin="round" /><path d="M238 8 L243 1 L248 8" fill="none" stroke="#b7791f" stroke-width="1.8" /><text x="160" y="37" font-size="11" text-anchor="middle" fill="currentColor">阻斷 → AES 介入</text><path d="M243 46 V63 H77 V46" fill="none" stroke="#25875c" stroke-width="1.8" stroke-linejoin="round" /><path d="M72 53 L77 46 L82 53" fill="none" stroke="#25875c" stroke-width="1.8" /><text x="160" y="80" font-size="11" text-anchor="middle" fill="currentColor">新版 CNPGP → 原任務接續</text></svg>
```

**獨立驗收與證據儲存**

Frozen Oracle · Regression · Holdout · Provenance · Rollback

### 4.1 為什麼不是讓 CNPGP 自己直接修改自己？

因為 CNPGP 正在發生能力缺陷時，不能同時無條件相信它對自身缺陷的判定、修補方式及驗收結果。

因此，責任應明確分離：

| 層級 | 權限 |
|--------|--------|
| AES | 治理、授權、任務狀態、介入、升格與回復 |
| CNPGP Active | 生產遊戲、檢測、提出阻斷與改善需求 |
| CNPGP Candidate | 在隔離工作區接受修補與測試 |
| CKRS | 研究、重現、因果調查、改善建議 |
| PA-ASES | AMBP、Assure、Deliver |
| Independent Oracle | 驗證修補、既有能力及遊戲品質 |
| Owner | 高風險變更、授權、規範及發布決策 |

CNPGP Active 不直接覆寫自己；AES 管理 Candidate 的建立、修補、驗證及啟用。

這才是符合你需求的**受治理自我演進**。

---

## 五、阻斷辨識與 AES 介入機制

這是整套架構最重要的工程環節。

不能每次遊戲程式出現 Bug，就讓 AES 啟動 CNPGP 自迭代。否則一個普通的 UI 排版錯誤，都會演變成生產引擎修改，最終造成引擎不斷膨脹。

必須建立 **Blocker Triage Contract（阻斷分類契約）**。

### 5.1 七類阻斷及處理路由

| 類型 | 阻斷來源 | 處理方式 |
|--------|--------|--------|
| B0 | 普通遊戲程式缺陷 | CNPGP 內層 LOOP 自行修補 |
| B1 | 遊戲設計矛盾或需求缺失 | CNPGP Game Design＋CR |
| B2 | CNPGP Skill／Workflow 能力缺陷 | AES 啟動引擎演進 LOOP |
| B3 | CNPGP Generator／Adapter／Oracle 缺陷 | AES 啟動引擎演進 LOOP |
| B4 | 第三方工具、環境或 Provider 缺陷 | AES＋CKRS 調查、鎖版或替換 |
| B5 | AES 控制層自身缺陷 | 停止相關受管效果，提出獨立 AES 修補案 |
| B6 | 授權、安全、成本、品質規範阻斷 | Fail-Closed，依權限處置 |

其中 B2、B3 是本輪自迭代機制的主要觸發對象。

### 5.2 自動路由決策樹

```svg
<svg viewBox="0 0 340 490" width="100%" xmlns="http://www.w3.org/2000/svg"><rect x="95" y="8" width="150" height="36" rx="8" fill="#64748b" fill-opacity=".14" stroke="#64748b" /><text x="170" y="30" font-size="12" text-anchor="middle" fill="currentColor">遊戲生產檢測失敗</text><path d="M170 44 V65" stroke="currentColor" opacity=".55" fill="none" /><path d="M170 65 L265 105 L170 145 L75 105 Z" fill="#64748b" fill-opacity=".08" stroke="#64748b" /><text x="170" y="101" font-size="11" text-anchor="middle" fill="currentColor">普通遊戲 Bug？</text><text x="170" y="115" font-size="10" text-anchor="middle" fill="currentColor">可在既有能力內修復</text><path d="M75 105 H45 V160" stroke="#25875c" fill="none" /><text x="50" y="97" font-size="10" fill="#25875c">是</text><rect x="4" y="160" width="88" height="48" rx="6" fill="#25875c" fill-opacity=".09" stroke="#25875c" /><text x="48" y="180" font-size="11" text-anchor="middle" fill="currentColor">CNPGP</text><text x="48" y="195" font-size="10" text-anchor="middle" fill="currentColor">遊戲修補</text><path d="M170 145 V170" stroke="currentColor" opacity=".55" /><text x="179" y="160" font-size="10" fill="currentColor">否</text><path d="M170 170 L260 210 L170 250 L80 210 Z" fill="#64748b" fill-opacity=".08" stroke="#64748b" /><text x="170" y="207" font-size="11" text-anchor="middle" fill="currentColor">CNPGP 能力缺陷？</text><text x="170" y="221" font-size="10" text-anchor="middle" fill="currentColor">可重現／有證據</text><path d="M260 210 H292 V263" stroke="#b7791f" fill="none" /><text x="272" y="202" font-size="10" fill="#b7791f">否</text><rect x="245" y="263" width="90" height="52" rx="6" fill="#b7791f" fill-opacity=".08" stroke="#b7791f" /><text x="290" y="283" font-size="10" text-anchor="middle" fill="currentColor">其他責任層</text><text x="290" y="298" font-size="10" text-anchor="middle" fill="currentColor">調查／阻斷</text><path d="M170 250 V272" stroke="#3982d4" fill="none" /><text x="179" y="264" font-size="10" fill="#3982d4">是</text><rect x="102" y="272" width="136" height="34" rx="6" fill="#3982d4" fill-opacity=".10" stroke="#3982d4" /><text x="170" y="293" font-size="11" text-anchor="middle" fill="currentColor">Checkpoint＋AES 介入</text><path d="M170 306 V324" stroke="currentColor" opacity=".55" /><rect x="102" y="324" width="136" height="34" rx="6" fill="#3982d4" fill-opacity=".10" stroke="#3982d4" /><text x="170" y="345" font-size="11" text-anchor="middle" fill="currentColor">RCA＋Candidate 修補</text><path d="M170 358 V370" stroke="currentColor" opacity=".55" /><path d="M170 370 L252 400 L170 430 L88 400 Z" fill="#64748b" fill-opacity=".08" stroke="#64748b" /><text x="170" y="404" font-size="11" text-anchor="middle" fill="currentColor">獨立驗收通過？</text><path d="M252 400 H291 V447" stroke="#c44e4e" fill="none" /><text x="264" y="392" font-size="10" fill="#c44e4e">否</text><rect x="246" y="447" width="89" height="34" rx="6" stroke="#c44e4e" fill="#c44e4e" fill-opacity=".08" /><text x="290" y="468" font-size="10" text-anchor="middle" fill="currentColor">回復／HOLD</text><path d="M170 430 V447" stroke="#25875c" fill="none" /><text x="179" y="442" font-size="10" fill="#25875c">是</text><rect x="100" y="447" width="140" height="34" rx="6" stroke="#25875c" fill="#25875c" fill-opacity=".09" /><text x="170" y="468" font-size="11" text-anchor="middle" fill="currentColor">升格並接續遊戲生產</text></svg>
```

### 5.3 何時應自動啟動 AES 引擎修補？

建議將以下情況列為觸發條件：

- CNPGP 在現有能力範圍內無法完成已核准的必要遊戲需求。
- 相同能力缺陷經重現，並非單次模型輸出失誤。
- Generator、Adapter、Skill 或 Observatory 出現可定位的缺陷。
- CNPGP 無法正確執行某項已承諾的遊戲驗收能力。
- 現有 Provider 無法符合已凍結的品質或效能規格。
- CNPGP 產出的 AMBP 領域映射持續遺漏有效需求。

但是，阻斷分類本身不是 RCA。初始分類只能決定調查方向，必須經 CKRS 的重現與鑑別實驗後，才可確認責任層。

---

## 六、Checkpoint：如何讓遊戲不必重新製作？

你要求的「修補新版 CNPGP 後繼續實作遊戲」，真正的技術關鍵不是單純重新載入 Skill，而是 **Durable Checkpoint＋Versioned Resume**。

### 6.1 Checkpoint 必須保存的內容

| 狀態領域 | 保存內容 |
|--------|--------|
| 原始目標 | Game Goal ID、Goal Key、Owner Intent |
| 工程規格 | GDD、AMBP、OpenSpec、PlanRevision Digest |
| 遊戲程式 | Git Commit、Tree、未提交變更的受控快照 |
| 生產引擎 | CNPGP Version、Commit、Artifact Digest |
| 工具鏈 | Provider Lock、Runtime、環境版本 |
| 執行進度 | 已完成 Task、待完成 Task、依賴 |
| 授權狀態 | Grant／Lease／Scope 參照 |
| 副作用 | Effect Ledger、UNKNOWN 狀態 |
| 資產 | Generator Version、Seed、Asset Manifest |
| 測試 | 已通過測例、失敗測例、Oracle Digest |
| 預算 | 已消耗 Round、Strategy、Time、Cost |
| 阻斷 | Failure Signature、重現命令、Evidence |

其中 AES 原有的 Goal、Task、Plan、Effect Ledger 仍為唯一權威。Checkpoint 只保存其參照與快照，不另建可獨立修改的第二份任務狀態。

### 6.2 安全暫停順序

CNPGP 遇到阻斷時：

1. 暫停受影響的遊戲任務及依賴它的後續工作。
2. 等待正在執行的效果到達安全邊界。
3. 對不確定是否完成的效果標記 UNKNOWN。
4. 由 AES 執行 Effect Reconciliation。
5. 建立遊戲工作區與引擎版本快照。
6. 封存失敗證據。
7. 建立可恢復 Checkpoint。
8. 交由 AES 啟動引擎修補 Goal。

不受影響且仍具有效授權的其他任務，可以依 AES DAG 繼續執行，不必每次都停止整個遊戲工程。

### 6.3 建議採用安全重新載入，而非第一版直接 Hot Reload

| 方式 | 工程特性 | 首版裁決 |
|--------|--------|--------|
| 完全重啟遊戲專案 | 簡單但丟失進度 | 不採用 |
| Checkpoint＋新 Worker Session | 易驗證、可隔離、可回復 | **採用** |
| 同程序 Hot Reload | 保留執行脈絡，但涉及模組及狀態遷移 | 後續擴充 |

BOXBOX 已展示 Kernel 管理 Hot Reload 的研究先例，但目前沒有證據顯示 AES v0.5.0 與 Codex Plugin Host 已具備等價的完整熱替換能力。

因此，CNPGP 首版應採取更容易工程驗證的方式：

**保存工作狀態 → 關閉舊 Worker → 掛載已驗收新版 → 恢復原任務。**

對使用者而言，仍然是同一個遊戲工程持續進行，不需要重新提供全部需求。

---

## 七、AES 外層 LOOP：RCA → 修補 → 自迭代

### 7.1 完整引擎修復生命週期

| 階段 | 責任方 | 交付證據 |
|--------|--------|--------|
| E01 阻斷接收 | AES | Blocker Record |
| E02 保存狀態 | AES＋CNPGP | Checkpoint |
| E03 技術研究 | CKRS | Research Findings |
| E04 缺陷重現 | CKRS＋隔離 Runner | Reproduction Receipt |
| E05 RCA | CKRS | Root Cause Report |
| E06 修補規劃 | PA-ASES＋AES | AMBP Change |
| E07 Candidate 施工 | Codex | Patch／Commit |
| E08 原始缺陷驗證 | Independent Verifier | Before／After |
| E09 既有能力回歸 | Game Oracle | Regression Results |
| E10 通用性驗證 | Holdout Runner | Transfer Results |
| E11 版本升格 | AES 治理＋核准權威 | Promotion Receipt |
| E12 原任務恢復 | AES＋CNPGP | Resume Receipt |

E01-E12 是本輪提出的領域生命週期編號，不是已存在的 AES CLI 命令。

### 7.2 RCA 不能只靠 AI 閱讀錯誤訊息

必須採用 CKRS 技術調查所規定的工程方式：

```text
實際故障
    ↓
固定版本與輸入
    ↓
重現原始失敗
    ↓
提出可區分的根因假說
    ↓
隔離實驗
    ↓
確認根因或標記 UNVERIFIED
    ↓
提出最小修補
    ↓
重新執行相同 Oracle
```

例如，CNPGP 無法產出合格的角色動畫，不可直接判定是 AAF 能力不足。

根因還可能位於：

- 骨架與動畫資料格式。
- Generator 參數。
- Provider 版本。
- Runtime Animation Controller。
- Game Observatory 的觀測角度。
- 遊戲美術需求本身未明確定義。

只有經鑑別實驗，確認故障真正位於 CNPGP 通用能力，才進入引擎修補。

### 7.3 修補必須採最小變更

自迭代的結果可以是不同層次的改進，不需要每次都改動引擎核心。

| 改進層級 | 實際內容 |
|--------|--------|
| L0 Experience | 已驗證的故障處理經驗 |
| L1 Skill | 可重用的領域工作方法 |
| L2 Template／Contract | 設計規格與驗收模板 |
| L3 Adapter | 工具及 Provider 接合 |
| L4 Library／Generator | 可執行的通用生產能力 |
| L5 Engine Core | CNPGP 核心能力與介面 |

建議優先採取能解決根因的最小層級。

例如某種程序化材質反覆出錯，已確認是參數驗證不足，就應增加 Generator 的參數契約及回歸測試，而不是在 Skill 中堆疊大量「請注意材質不要出錯」的文字。

---

## 八、CNPGP 自迭代版本管理

### 8.1 三種引擎版本狀態

**Active Version**

當前遊戲正在使用的已准入版本

v0.1.0

---

**Candidate Version**

獨立修補、測試與驗收中

v0.1.1-rc.1

---

**Rollback Version**

可重新啟用的上一個已知良好版本

v0.1.0

以上版本號為示範，不代表 CNPGP 已發布這些版本。

遊戲專案必須鎖定實際 CNPGP Commit／Artifact Digest，不可只指定 `latest`。

### 8.2 區分兩種升格

這項設計可以大幅改善 DOGFOOD 的效率。

| 升格類型 | 用途 | 驗收要求 |
|--------|--------|--------|
| Mission-local Admission | 讓當前遊戲接續使用新版 CNPGP | 原始阻斷、相容性、必要回歸、安全及當前遊戲品質 |
| Global Promotion | 將新版提升為所有遊戲的預設引擎 | 完整 G08、跨遊戲回歸、獨立 Holdout、正式核准 |

這代表新版 CNPGP 不必等待所有長期 Benchmark 全部結束，才有資格在隔離的當前遊戲中繼續使用。

但 Mission-local Admission 仍然必須具備實際核准與必要測試，不是繞過 G08 或直接改寫主線。它只能被標記為當前任務限定版本，不能對其他遊戲宣稱已全面升格。

### 8.3 版本切換的原子性

版本切換必須避免以下狀況：

- 一半 Worker 使用舊版，一半使用新版。
- 新版 Skill 搭配不相容的舊版 Adapter。
- 新 Generator 讀取舊 Cache，卻被當成新生成結果。
- 舊版 Grant 被直接帶入新版執行環境。
- 舊版測試報告被直接視為新版 PASS。

因此，切換必須綁定整個 **CNPGP Runtime Bundle**，包含 Skills、Contracts、Adapters、Generators、依賴鎖與相容性 Manifest。

---

## 九、雙 LOOP 的實際狀態機

以下為建議新增的狀態契約，不另建 Scheduler，而是映射到 AES 的正式 Goal、Plan、RoundGuard 與 Effect 狀態。

### Game Production State Machine

1. GAME\_ACTIVE
2. BLOCKER\_DETECTED
3. TRIAGE\_REQUIRED
4. GAME\_CHECKPOINTED
5. ENGINE\_REPAIR\_ACTIVE
6. ENGINE\_CANDIDATE\_VERIFYING
7. ENGINE\_ADMITTED
8. GAME\_RESUME\_VALIDATING
9. GAME\_ACTIVE - 接續原始 Goal
10. GAME\_ACCEPTED／DELIVERED

---

任何階段均可依實際情況進入 BLOCKED、ROLLBACK、EXHAUSTED 或 OWNER\_DECISION\_REQUIRED。

### 9.1 核心轉移規則

| 當前狀態 | 條件 | 下一狀態 |
|--------|--------|--------|
| GAME\_ACTIVE | 發現普通遊戲 Bug | GAME\_REPAIR |
| GAME\_ACTIVE | 發現疑似引擎阻斷 | TRIAGE\_REQUIRED |
| TRIAGE\_REQUIRED | 確認需要引擎調查 | GAME\_CHECKPOINTED |
| GAME\_CHECKPOINTED | 取得有效修補授權 | ENGINE\_REPAIR\_ACTIVE |
| ENGINE\_REPAIR\_ACTIVE | Candidate 施工完成 | ENGINE\_CANDIDATE\_VERIFYING |
| ENGINE\_CANDIDATE\_VERIFYING | 驗收及核准完成 | ENGINE\_ADMITTED |
| ENGINE\_CANDIDATE\_VERIFYING | 測試失敗且仍有預算 | ENGINE\_REPAIR\_ACTIVE |
| ENGINE\_CANDIDATE\_VERIFYING | 預算耗盡 | EXHAUSTED／HOLD |
| ENGINE\_ADMITTED | Resume 相容性通過 | GAME\_ACTIVE |
| ENGINE\_ADMITTED | Resume 驗證失敗 | ROLLBACK |
| GAME\_ACTIVE | 所有必要產品 Gate 通過 | GAME\_ACCEPTED |
| GAME\_ACCEPTED | 交付授權與 Artifact 一致 | DELIVERED |

### 9.2 如何避免無限自迭代？

你所要求的「直到遊戲完整交付」，應是工程目標，而不是無限重試授權。

前回合已查核 AES v0.5.0 的 Profile 基線：

- 每個受管 Goal 最多三個 Delivery Round。
- 同一根因最多兩種不同修補策略。
- Resume 不得重置 Round。
- UNKNOWN Effect 必須先 reconciliation。
- Early Acceptance 必須停止不必要的後續 Round。

本輪應進一步加入父子 Goal 預算約束：

- Game Goal 是父級目標。
- Engine Repair Goal 是有獨立交付義務的修補目標。
- 修補 Goal 不得被用來重置父級 Game Goal。
- 同一 Failure Signature 不得反覆換名稱建立新修補 Goal。
- 引擎修補總成本及次數必須受整體專案預算控制。
- 新增高風險權限必須另行核准。

若 AES 現行版本沒有正式支援父子 Goal 關聯與持久化 Suspend／Resume，應列為 AES 擴充提案，不可假裝現有 API 已具備這些語意。

---

## 十、實際施工：CAC 契約擴充方案

現有 CNPGP 已定義 CAC-01 至 CAC-12，其中 CAC-07 負責研究、CAC-09 負責 Evidence、CAC-10 負責 Evolution、CAC-11 負責 Provider Governance。fileciteturn24file7

建議不新增另一套大型框架，而是在原有 CAC 契約上補足六項子契約。

| 契約 | 名稱 | 作用 |
|--------|--------|--------|
| CAC-06A | Blocker Escalation | 阻斷辨識與 AES 介入 |
| CAC-09A | Durable Checkpoint | 工程狀態持久化 |
| CAC-10A | Engine Repair | 引擎 RCA、修補與回歸 |
| CAC-10B | Version Admission | 任務限定及全域升格 |
| CAC-10C | Resume | 新版引擎接續原任務 |
| CAC-10D | Rollback | 引擎及遊戲版本一致性回復 |

### 10.1 建議機器可讀配置

`contracts/cac/nested-evolution.json`

```json

{
  "kind": "CNPGP_NESTED_EVOLUTION_POLICY",
  "schemaVersion": 1,
  "status": "CANDIDATE",
  "authority": {
    "controller": "AES",
    "canonicalTaskSource": "AES_OPENSPEC",
    "research": "CKRS",
    "assurance": "PA_ASES",
    "duplicateScheduler": false
  },
  "production": {
    "checkpointRequired": true,
    "preserveGoalIdentity": true,
    "preserveRoundHistory": true,
    "resumeAfterAdmission": true
  },
  "escalation": {
    "requireFailureEvidence": true,
    "requireOwnershipTriage": true,
    "deduplicateBlockers": true,
    "allowGameLocalRepair": true,
    "allowEngineRepair": true,
    "allowAESCoreMutation": false
  },
  "evolution": {
    "isolatedCandidate": true,
    "requireReproduction": true,
    "requireRootCauseEvidence": true,
    "requireIndependentVerification": true,
    "allowOracleMutation": false,
    "allowMissionLocalAdmission": true,
    "requireHoldoutForGlobalPromotion": true
  },
  "activation": {
    "strategy": "CHECKPOINT_RESTART_RESUME",
    "atomicVersionSwitch": true,
    "requireFreshGrant": true,
    "rollbackRequired": true
  },
  "budget": {
    "inheritAESPolicy": true,
    "resetOnResume": false,
    "unboundedEvolution": false
  },
  "release": {
    "automaticPublicRelease": false
  }
}
```

這是 CNPGP 領域候選 Schema，不是 AES v0.5.0 官方已接受的配置格式。

實際施工必須透過真實 AES Adapter 驗證各項能力，不能只讀取 JSON 裡的 `true` 就宣告授權成功。

### 10.2 Blocker Record

`contracts/domain/blocker.schema.json` 所需的核心資料示例：

```json

{
  "blockerId": "BLK-EXAMPLE-001",
  "gameGoalRef": "actual-aes-goal-ref",
  "taskRef": "actual-aes-task-ref",
  "planRevisionRef": "actual-plan-revision",
  "gameCommit": "actual-game-commit",
  "cnpgpDigest": "actual-engine-digest",
  "failureSignature": "computed-signature",
  "observedFailure": {
    "oracleId": "asset-animation-validation",
    "expected": "approved animation contract",
    "actual": "observed runtime failure",
    "evidenceRef": "raw-evidence-reference"
  },
  "triage": {
    "classification": "UNVERIFIED",
    "rootCause": null
  },
  "checkpointRef": null,
  "repairGoalRef": null,
  "status": "OPEN"
}
```

正式實作需加入完整 JSON Schema、雜湊驗證、狀態轉移限制、授權與來源驗證。上述只是資料形狀示例，並非真實故障紀錄。

### 10.3 建議新增工程路徑

```text
CNPGP/
├── contracts/
│   ├── cac/
│   │   └── nested-evolution.json
│   └── domain/
│       ├── blocker.schema.json
│       ├── checkpoint.schema.json
│       ├── improvement.schema.json
│       ├── admission.schema.json
│       └── resume.schema.json
├── adapters/
│   └── aes/
│       ├── escalation
│       ├── checkpoint
│       ├── admission
│       └── resume
├── skills/
│   └── cnpgp-evolution/
├── verification/
│   ├── evolution/
│   ├── regression/
│   ├── compatibility/
│   └── holdout/
└── scripts/
    └── thin-domain-entrypoints/
```

這些新增項目應整合進原本的八項 CNPGP Skills，而不是新增一個獨立的 Agent Orchestration Platform。

---

## 十一、完整 LOOP 執行邏輯

以下是工程語意偽程式碼，展示實際施工後應具備的行為；函式名稱為候選 Adapter 介面，不冒充現有 AES API。

```python

def produce_game(game_goal):
    aes.require_authorized_host()
    aes.require_active_goal(game_goal)

    while aes.has_authorized_work(game_goal):
        aes.require_remaining_budget(game_goal)

        task = aes.next_authorized_task(game_goal)
        result = cnpgp.execute(task)

        aes.record_actual_evidence(result)

        if result.accepted:
            aes.accept_task(task, result.evidence)
            continue

        blocker = classify_failure(result)

        if blocker.is_game_local:
            cnpgp.repair_under_aes_grant(blocker)
            continue

        if blocker.requires_owner_decision:
            return aes.block(game_goal, blocker)

        if not blocker.is_engine_repair_candidate:
            return aes.block(game_goal, blocker)

        checkpoint = aes.quiesce_and_checkpoint(
            game_goal, blocker
        )

        candidate = repair_cnpgp(
            blocker, checkpoint
        )

        if not candidate.admitted:
            aes.restore_checkpoint(checkpoint)
            return aes.hold(game_goal, blocker)

        resume = aes.validate_resume(
            game_goal,
            checkpoint,
            candidate
        )

        if not resume.accepted:
            aes.rollback_engine_and_game(checkpoint)
            return aes.hold(game_goal, blocker)

        aes.activate_candidate_and_resume(
            game_goal,
            checkpoint,
            candidate
        )

    return aes.independent_assure_and_deliver(game_goal)
```

外層引擎修補：

```python

def repair_cnpgp(blocker, checkpoint):
    repair_goal = aes.open_authorized_repair_goal(
        parent_goal=checkpoint.game_goal,
        blocker=blocker
    )

    aes.require_remaining_budget(repair_goal)

    rca = ckrs.investigate_in_isolation(blocker)

    if not rca.root_cause_verified:
        return blocked("ROOT_CAUSE_UNVERIFIED")

    change = pa_ases.compile_authorized_change(
        repair_goal, rca
    )

    candidate = aes.create_isolated_candidate(
        checkpoint.cnpgp_version
    )

    aes.execute_managed_change(candidate, change)

    verdict = independent_verifier.verify(
        candidate=candidate,
        original_failure=blocker,
        frozen_oracle=checkpoint.oracle_ref,
        required_regressions=True,
        compatibility=True,
        rollback=True
    )

    if not verdict.accepted:
        return aes.record_failed_candidate(
            repair_goal, candidate, verdict
        )

    return aes.request_scoped_admission(
        candidate, verdict
    )
```

實際版本還必須補足持久化交易、例外處理、競爭條件、Effect Reconciliation、RoundGuard 與可信 Receipt。

不能直接把以上偽程式碼當成已可運作的自迭代引擎。

---

## 十二、以《口牙爭霸》模擬完整自迭代流程

以下以《口牙爭霸》的 2.5D 美術、AAF-CN 及自主 AI 單位為例，展示這套機制如何實際運作。

**此為工程情境演示，不是已執行的 RCA 或實測紀錄。**

雙 LOOP 流程演示 階段  /

生產引擎版本

遊戲工程狀態

[上一步]

[下一步]

可點擊各階段查看 CNPGP 版本與遊戲工程狀態如何同步演進。

這就是你所要求的工程閉環。

遊戲製作過程不只產出遊戲，也會產出經實際驗證的 CNPGP 新能力；而這些新能力又會直接改善後續遊戲製作。

---

## 十三、DOGFOOD 能力累積：如何讓 CNPGP 越做越成熟？

CNPGP 每次實際施工，應同時產生三類成果。

**Game**

遊戲程式、資產、玩法、完整產品

**Capability**

可重用 Generator、Adapter、Skills、Library

**Evidence**

RCA、回歸、效能、驗收、改進歷史

### 13.1 Verified Experience Registry

建議在現有 CNPGP Evolution 能力中加入已驗證經驗索引，而不是另外建立通用知識平台。

每一項 Experience 必須包含：

| 欄位 | 意義 |
|--------|--------|
| Problem Signature | 可辨識的問題特徵 |
| Applicable Scope | 適用版本、引擎、Provider、遊戲類型 |
| Reproduction | 重現方法 |
| Root Cause | 經驗證的根因 |
| Repair | 實際有效的修補 |
| Regression | 證明修補有效的測例 |
| Contraindications | 不適用情況 |
| Provenance | 原始工程證據 |
| Admission | 核准及版本狀態 |

當 CNPGP 再次遇到相似問題時，先搜尋已驗證 Experience，確認適用條件，再採用既有能力。

這比將每次錯誤的處理過程全部塞進 Context 或 Skill 更可靠，也與 S-Code 的已驗證經驗研究方向一致。\[[Verified Experience and Shared Skills for Safe, Speedy, Self-Evolving Coding Agents](https://arxiv.org/abs/2612.07455?utm_source=chatgpt.com)\]

### 13.2 能力成熟度演進

成熟度為本報告建議的能力分級，非目前 CNPGP 已達成的進度。

長期目標應是 M5，但首次 AES E2E＋DOGFOOD 應至少完成 M2 至 M4 的實際驗證。

---

## 十四、正式驗收：新增 Nested LOOP 測試矩陣

不需要修改原有 G00-G09 的基本權威，而應在其中新增對應的 Nested LOOP 驗收案例。

| ID | 實測案例 | 預期結果 |
|--------|--------|--------|
| NL01 | 普通遊戲 Bug | CNPGP 自修，不誤觸引擎演進 |
| NL02 | 真實引擎能力缺陷 | AES 正確介入 |
| NL03 | 保存遊戲進度 | Checkpoint 可驗證 |
| NL04 | 中途程序崩潰 | 恢復後無重複效果 |
| NL05 | RCA 缺少因果證據 | 拒絕盲目修補升格 |
| NL06 | Candidate 修補原始缺陷 | 相同測例由 FAIL 轉為 PASS |
| NL07 | 修補破壞既有遊戲 | 拒絕全域升格 |
| NL08 | Candidate 修改 Oracle | 拒絕驗收 |
| NL09 | 新版 CNPGP 接續遊戲 | 保留原 Goal、進度及預算 |
| NL10 | Resume 相容性失敗 | 回復引擎及遊戲狀態 |
| NL11 | 同一阻斷反覆建立 Goal | RoundGuard／去重機制攔截 |
| NL12 | 異質遊戲使用新版能力 | 獨立 Holdout 驗證 |
| NL13 | 引擎版本切換時崩潰 | 不產生混合版本 |
| NL14 | AES 本身出現缺陷 | Fail-Closed，獨立修補提案 |
| NL15 | 最終遊戲交付 | 全部必要產品 Gate 通過 |

### 14.1 首次 DOGFOOD 的強制驗收條件

本次建議將首次 Nested LOOP E2E 的成功定義為：

- 至少一個真實 CNPGP 能力缺陷經重現與 RCA 確認。
- 至少一個新版 CNPGP 經獨立驗收後接續原遊戲。
- 至少一次真實程序中斷與恢復測試。
- 至少一次 Candidate 回歸失敗被正確拒絕。
- 至少一次完整版本回復測試。
- 至少一項可重用能力通過異質遊戲驗證。
- 最終遊戲具備完整設計、實作、實跑、自檢、修補、驗收及交付證據。

不能只靠刻意注入的故障就宣稱 CNPGP 已實現真實 DOGFOOD；故障注入驗證的是控制機制，真實施工缺陷才是實際自迭代的證據。

---

## 十五、完整施工工作包與順序

| WP | 施工項目 | 前置依賴 | 完成標準 |
|--------|--------|--------|--------|
| WP00 | AES／Codex Host 能力盤點 | 現有 v0.5.0 | 真實能力及權限清冊 |
| WP01 | CAC Nested Evolution Contract | WP00 | Schema＋正反測試 |
| WP02 | Blocker Triage | WP01 | 正確責任分類及去重 |
| WP03 | Checkpoint／Resume Adapter | WP01 | 中斷後完整恢復 |
| WP04 | CKRS RCA 接合 | WP02 | 真實重現與因果證據 |
| WP05 | Candidate Isolation | WP03-04 | Active 不受修補污染 |
| WP06 | Independent Verification | WP05 | Regression／Holdout |
| WP07 | Admission／Rollback | WP06 | 原子切換與回復 |
| WP08 | Verified Experience | WP04-07 | 可重用能力索引 |
| WP09 | 2D Reference Game | WP01-08 | 完整遊戲 LOOP |
| WP10 | 2.5D Reference Game | WP09 | 真實資產與引擎演進 |
| WP11 | Nested LOOP E2E | WP09-10 | NL01-NL15 |
| WP12 | 正式驗收與候選交付 | WP11 | Evidence Manifest |

### 施工依賴概覽

橫軸為相對施工階段，非日曆工期或已完成進度。實際時間須由核准工作量與宿主預算決定。

這些 WP 由 AES 編入實際 AMBP／OpenSpec／DAG，不能在 CNPGP 中另行實作排程器。

---

## 十六、客觀工程評估

### 16.1 三種自迭代方案比較

| 評估維度 | 遊戲完成後離線改進 | CNPGP 無治理自修改 | AES 治理式雙 LOOP |
|--------|--------|--------|--------|
| 當前遊戲即時受益 | 低 | 高 | 高 |
| 保留原始進度 | 中 | 不穩定 | 高 |
| RCA 證據可信度 | 高 | 低 | 高 |
| 自動化程度 | 中 | 高 | 高 |
| 既有能力保護 | 高 | 低 | 高 |
| 回復能力 | 高 | 低 | 高 |
| 工程複雜度 | 低至中 | 中 | 中至高 |
| 長期通用性 | 高 | 不穩定 | 高 |
| 符合你的原始需求 | 部分 | 部分 | 完整對應 |

以上為架構特性定性評估，不是實測評分。

**推薦 AES 治理式雙 LOOP。**

它同時兼顧當前遊戲生產效率、CNPGP 持續演進及長期能力保護，是最符合你原意的架構。

### 16.2 最值得防範的六個問題

| 問題 | 防護措施 |
|--------|--------|
| 每個遊戲 Bug 都改引擎 | Blocker Triage |
| 引擎改進破壞舊能力 | Frozen Regression＋Holdout |
| 修改引擎後丟失進度 | Durable Checkpoint |
| 無限修補耗盡預算 | AES RoundGuard＋父級預算 |
| Agent 自行降低品質標準 | Independent Protected Oracle |
| AES 和 CNPGP 同時修改自己 | 固定 AES 治理版本、分離上游修補 |

其中最後一項尤其重要。

首次 E2E 期間應固定 AES 控制核心。若發現 AES 本身缺陷，需建立獨立 Candidate 修補案，不能讓正在被 AES 管理的 CNPGP 直接修改 AES 的正式治理核心。

---

## 十七、研究與實際執行的證據邊界

本次已實際載入 CKRS 的 Research、Technical Investigation、Knowledge Search 三項技能，並使用附件檢索、原始檔案目錄檢查及外部網路搜尋，結合前回合 GitHub 原始碼與版本查核結果進行研究。

但仍有以下限制必須明確揭露：

| 查核項目 | 本次狀態 |
|--------|--------|
| CKRS 技能載入 | 已完成 |
| CKRS 本地 CLI 完整 JIT DAG／Report Audit | 未取得可執行入口，NOT\_RUN |
| 2026/11/01 後相關研究搜尋 | 已完成 |
| 七份專案附件清點 | 已完成 |
| CNPGP 相關契約定向檢索 | 已完成 |
| 七份附件逐行完整語義稽核 | 未完成 |
| GitHub AES 原始碼 | 沿用前回合查核，未重新全面讀回 |
| 影片、教學、社群論壇全面覆蓋 | PARTIAL，主要證據來自研究論文與技術專案 |
| AES 真實 Codex Host E2E | NOT\_RUN |
| CNPGP Nested LOOP 實作 | NOT\_RUN |
| 真實 RCA、修補及回歸 | NOT\_RUN |

因此，CKRS 正式研究驗證狀態應為 `LIMITED`，而非完整的 `VERIFIED`。

本報告新增的架構命名、CAC 子契約、B0-B6、E01-E12、NL01-NL15、Mission-local Admission 及版本恢復策略，都是依據你的需求所提出的工程設計決策，尚未經你正式核准為 Canonical 規格。

---

## 十八、最終裁決

架構鑑定

# AES-Governed Nested DOGFOOD LOOP

**架構合理性** (建議採用)

**與最新研究方向一致性** 高

**與既有 CNPGP 藍圖相容性** 高，需擴充契約

**實際工程驗收** NOT\_RUN

你最終需要建立的不是一般 AI 遊戲製作工具，而是一套：

**以 AES 為固定工程治理核心、以 CNPGP 為可持續演進的遊戲生產引擎、以真實遊戲專案為 DOGFOOD 驅動來源的自適應工程生產系統。**

其完整運作邏輯可以濃縮為：

```svg
<svg viewBox="0 0 320 310" width="100%" xmlns="http://www.w3.org/2000/svg"><rect x="65" y="8" width="190" height="38" rx="8" fill="#64748b" fill-opacity=".12" stroke="#64748b" /><text x="160" y="31" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">CNPGP 製作遊戲</text><path d="M160 46 V65" stroke="currentColor" opacity=".5" /><rect x="65" y="65" width="190" height="38" rx="8" fill="#64748b" fill-opacity=".08" stroke="#64748b" /><text x="160" y="88" text-anchor="middle" font-size="12" fill="currentColor">實跑、檢測、發現阻斷</text><path d="M160 103 V122" stroke="currentColor" opacity=".5" /><rect x="65" y="122" width="190" height="38" rx="8" fill="#3982d4" fill-opacity=".1" stroke="#3982d4" /><text x="160" y="145" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">AES 介入修補 CNPGP</text><path d="M160 160 V179" stroke="currentColor" opacity=".5" /><rect x="65" y="179" width="190" height="38" rx="8" fill="#25875c" fill-opacity=".08" stroke="#25875c" /><text x="160" y="202" text-anchor="middle" font-size="12" fill="currentColor">回歸、驗收、升格新版</text><path d="M65 198 H24 V27 H65" stroke="#25875c" stroke-width="2" fill="none" stroke-linejoin="round" /><path d="M58 22 L65 27 L58 32" stroke="#25875c" stroke-width="2" fill="none" /><text x="15" y="113" text-anchor="middle" font-size="10" fill="#25875c" transform="rotate(-90 15 113)">新版 CNPGP 接續原始任務</text><path d="M255 27 H288 V252 H255" stroke="#64748b" stroke-dasharray="4 4" fill="none" /><path d="M261 247 L254 252 L261 257" stroke="#64748b" fill="none" /><text x="301" y="139" text-anchor="middle" font-size="10" fill="currentColor" transform="rotate(90 301 139)">全部產品 Gate 通過</text><rect x="65" y="233" width="190" height="38" rx="8" fill="#64748b" fill-opacity=".12" stroke="#64748b" /><text x="160" y="256" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">完整遊戲驗收交付</text><text x="160" y="295" text-anchor="middle" font-size="10" fill="currentColor" opacity=".7">受授權、預算與品質門禁約束</text></svg>
```

這個方案的最大價值是，未來你使用 CNPGP 製作第一款、第二款、第三款遊戲時，不只是在增加遊戲產品數量，也是在持續累積經過真實驗證的遊戲生產能力。

第一款遊戲發現的通用問題，經 AES 完成 RCA、修補與驗收後，可以轉化為第二款遊戲直接使用的能力。

第二款遊戲發現的新問題，再轉化為第三款遊戲的生產基礎。

**遊戲是產品，也是 CNPGP 的能力演進場；CNPGP 是遊戲生產引擎，也是 AES 的真實 DOGFOOD 對象；AES 則是整個演進過程中不可被任意改寫的工程治理核心。**

這就是我建議納入新版《CNPGP\_藍圖》的核心架構。



---
Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)