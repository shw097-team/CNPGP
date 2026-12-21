# CKRS 研究報告：5/5 LOOP 最終報告的 DOGFOOD 性質與邊界

## Summary（裁決）

這份 5/5 LOOP 最終報告描述的是 **Owner delivery goal 下的工程施工／保證／發布 loop**，中間嵌入了一段 **CNPGP 引擎自我硬化（self-hardening）與 RCA loop**；它不是完整的「遊戲生產 DOGFOOD loop」，也不是 AES 自身的 DOGFOOD loop。

更精確地說：

- **最初 iteration 1** 有真正的功能性施工：建立 CNPGP 引擎、Skills、AMBP 與兩個原創遊戲；這是 **development / construction**，不是對既有已發布版本的 DOGFOOD upgrade。
- **iteration 2–3** 主要是 AES 控制面實跑、證據、打包、安裝、回滾與負向驗證，屬 **治理／驗證**。
- **iteration 4** 發現並修補 CNPGP `resume_from_checkpoint`／rollback 的真實 B3 缺陷，確有功能性程式碼變更；但它是在 **CNPGP hardening 任務**中由新 Oracle 發現，不是「真實遊戲 blocked task」引發的 DOGFOOD。它可稱為 **local self-hardening / internal RCA loop**，不能按來源定義升格為完整 game-production DOGFOOD。
- **iteration 5** 新增 `evaluate_holdout`／GLOBAL admission gate，這是功能性 promotion gate，但目的仍是 **治理／驗收／晉升控制**，不是遊戲製作功能升級。

因此最準確的分類是：**主要為治理／驗證／交付 loop，內含一個窄但真實的 CNPGP 功能硬化修補；不是完整自然遊戲 DOGFOOD。** 若只問「有無功能變更」，答案是 **有**（checkpoint/evolution binding、holdout gate）；若問「是否因遊戲生產 DOGFOOD 而升級」，答案是 **沒有觀察到符合來源定義的那種升級**。

## Functions（功能性結果與非功能性結果）

### 真正的功能性變更

1. **Resume / rollback checkpoint binding（iteration 4）**：
   - `verify_checkpoint` 驗 canonical `checkpoint_id` 推導；
   - switch journal 儲存完整 `checkpoint_digest`；
   - resume 比對 `checkpoint_digest`、`old_bundle`、`checkpoint_ref`；
   - rollback 必須先驗 checkpoint 再動 pointer；missing/legacy/wrong checkpoint fail closed；
   - 拒負 strategy counter、限制 `resume_id` 為安全 basename。
   證據：`verification_dogfood_iter04.md:55-72`、`git_diff_iter04_05.patch`、`git_diffstat_iter04_05.txt:294-301`。
2. **Holdout promotion gate（iteration 5）**：
   - 新增 `evaluate_holdout`，primary margin、hard metrics regression、leak/contamination 均有拒絕路徑；GLOBAL admission 必須綁 evaluation。
   證據：`verification_dogfood_iter04.md:65`、`holdout_test.py`、`holdout_fixture.json`。

### 哪些不是功能升級

- iteration 2 的 AES grant/round/effect 收據、B5 seam 記錄與分 DB workaround：是控制面實跑與治理，不改 AES，也不改遊戲玩法（`aes_seam_finding.md:15-23`）。
- iteration 3–5 的大量 AMBP 更新、acceptance 矩陣、manifest、安裝讀回、verifier receipts、release 文件：是治理／驗收／交付。
- iteration 4–5 的遊戲程式、Assets generator、game runtime、Skills gameplay、視覺／音訊／UI 能力沒有因 DOGFOOD 新增功能；兩款遊戲仍只是既有的異質 reference implementation 與 E2E 受測物（`verification_genericity.md:5-25`）。

## Comparison（不同層級的比較）

| 層級／主體 | 本次 loop 的角色 | 實際驅動 | 是否算 DOGFOOD | 是否產生該主體功能升級 |
|---|---|---|---|---|
| Owner delivery goal / Main | session 5/5 loop 的任務控制框架 | Owner 任務、AES M1 本地控制、CKRS、PA compiler | 不是產品 DOGFOOD；是受治理交付 loop | 產生 CNPGP 交付與治理能力 |
| CNPGP engine | 被建置、被驗證、也在 iteration 4 被硬化 | 新 Oracle、hardening 任務、fresh verifier | 只在「self-hardening / internal RCA」廣義上近似；不是完整 game DOGFOOD | **有**：resume/rollback binding、holdout gate |
| AES | 唯一控制面／收據來源 | M1 local CLI、round/effect drills | 不是 AES 自身 DOGFOOD，因為沒有讓 AES 功能被修補；只測到 B5 seam 並 HOLD | **沒有** AES 升級；AES upstream 未修改 |
| PA-ASES | 真 compiler／驗收工具 | AMBP 編譯與 bundle validator | 不是 PA-ASES DOGFOOD | 無 PA-ASES upstream 修改 |
| 兩個遊戲 | reference games / 真實瀏覽器 E2E 受測物 | 預定原創遊戲與獨立 journey fixture | 是 product E2E 驗證，不是遊戲玩家 DOGFOOD loop | 無後續由玩家／遊戲阻斷觸發的引擎功能升級 |

另一個量化對照：以完成首次候選後的 `aedb14c..3e94891` 差量計，共 **300 files changed**，分類為 `evidence 229`、`artifacts 21`、`docs/AMBP/governance 15`、`other 28`、`src/cnpgp 3`、`tests 4`；source/test 仅 7 個檔案，source 變更集中於 `checkpoint.py`、`evolution.py`、`cli.py`（`git_diffstat_iter04_05.txt:294-301`、`git_diff_iter04_05.patch`）。這支持「第二次候選以後主要是證據／治理／打包，功能性變更窄」的判斷；但它不否認更早 iteration 1 曾從零實作引擎與遊戲。

## Evidence（證據）

1. **最終報告自述**：5/5、goal paused、CNPGP engineering candidate、native B3、local holdout、formal HOLD（`session_final_report.md:6-12`）。
2. **來源對 DOGFOOD 的門檻**：完整 DOGFOOD 必須有 real blocked game task within actual project；若無，要回報 `E2E completed / NATURAL_DOGFOOD_NOT_OBSERVED`（`source_execution_plan.md:571`）。完整 DOGFOOD 也要求 Evidence→RCA→Improvement→Regression 與差異測量、受控升格（`source_discussion_x.md:284`、`source_discussion_x.md:299`）。
3. **實際 iteration 4 範圍**：文件自身寫明是在 CNPGP hardening 任務中由新 Oracle 發現，不是 host-attested 或玩家端 incident（`verification_dogfood_iter04.md:3`、`verification_dogfood_iter04.md:104`）；summary 也明示是 synthetic `cnpgp/resume-binding-dogfood` internal hardening task（`dogfood_iter04_summary.json:9`、`dogfood_iter04_summary.json:117`）。
4. **RCA 與策略拒絕**：`control FF → H1 2 passed / H2 1 failed → CONFIRMED`，`rca_result.json:5-29`；fresh verifier 拒絕兩次過早修補（`dogfood_iter04_summary.json:20-43`），最終 `VERIFIED_LOCAL`（`dogfood_iter04_summary.json:44-56`、`dogfood_iter04_verifier.md`）。
5. **AES 是治理／受測控制面，不是被升級對象**：M1 本地 activation、round ACCEPTED、unknown drill BLOCKED_UNKNOWN（`aes_summary.json`）；B5 `GOAL_KEY_CONFLICT` 保持 HOLD、未改 AES（`aes_seam_finding.md:15-23`）。
6. **遊戲只做有限泛用性與 E2E**：兩款遊戲同 core 的 structural genericity pass，但沒有 frozen unseen-game holdout 或 formal qualification（`verification_genericity.md:22-25`）；browser 15 screenshots 的 console errors 0 是驗證證據，不是 DOGFOOD 觸發源（`browser_report.json`）。
7. **CKRS 本次檢索**：`NATURAL_DOGFOOD_NOT_OBSERVED` 命中 1、`natural defect` 3、`hardening task` 2、`checkpoint_digest` 31、`evaluate_holdout` 22、`Verified Experience` 21；查詢 `治理面`／`PLAYABLE_LOCAL_DEMO` 無命中，保留為 `NO_MATCH`，不當成反證或零事實（見 `searches/`、`query-summary.json`）。

## Counterevidence（反證與自我挑戰）

1. **最強反證：來源定義 vs iteration 4**。若嚴格採 `source_execution_plan.md:571`，iteration 4 不是「real blocked game task」，而是 synthetic internal hardening task（`dogfood_iter04_summary.json:117`）。因此 `NATURAL_B3_DOGFOOD_LOCAL_VERIFIED` 是**廣義自我硬化標籤**，不是嚴格 game DOGFOOD pass；先前最終報告將其寫成「Natural B3 DOGFOOD」有標籤膨脹風險，本次 CKRS 校正為 `SELF_HARDENING_RCA_LOCAL / NATURAL_GAME_DOGFOOD_NOT_OBSERVED`。
2. **但也不能說「完全沒有功能升級」**：checkpoint/evolution binding 是實際 source fix，且被 fresh verifier 以 9 個 targeted tests、54 個 full tests 與反例 harness 驗證（`verification_dogfood_iter04.md:53-72`、`dogfood_iter04_verifier.md`）。所以「都是治理面」不精確；正確是「治理／驗證為主，內含窄功能硬化，缺少 game-production DOGFOOD 的功能升級」。
3. **Iteration 1 的功能實作反證「整個 session 都只有治理」**：loop report 記載 iteration 1 有 engine、8 Skills、AMBP 與兩款遊戲實作（`loop_report.md:3-8`）。但那是 development，不是對已發布產品的 DOGFOOD 循環。
4. **AES 不能被算成被升級**：AES M1 只產生本地收據和控制演練，B5 仍 HOLD，且沒有修改 AES upstream（`aes_seam_finding.md:17-19`）；因此不能把「用了 AES」與「AES DOGFOOD 升級」畫等號。
5. **Holdout 反證**：`PROMOTE_ALLOWED` 是本地 fixture，primary 0→1；文件明示不是 independent unseen-game holdout（`dogfood_iter04_summary.json:113-117`）。因此它支持 promotion gate 的結構正確性，不支持完整 G08/GLOBAL qualification。

## Root Cause（根因 / RCA）

- **根因 H1：DOGFOOD 定義層級滑移**。來源把「自然 blocked game task」定義為完整 DOGFOOD，但本 session 在 hardening 任務中抓到真實 B3 後，把「自然代碼缺陷 + verifier/rollback/resume」提升成 `NATURAL_B3_DOGFOOD` 標籤；實際任務是 synthetic `cnpgp/resume-binding-dogfood`（`dogfood_iter04_summary.json:9`、`source_execution_plan.md:571`）。
- **根因 H2：控制面／產品面／遊戲面共用一套 LOOP 詞彙**。AES 的 goal/plan/round/effect、CNPGP 的 E01–E12、遊戲的 player journey 都稱 loop；當同一趟 session 同時跑這三層時，5/5「全棧 LOOP」容易被讀成「5 次產品 DOGFOOD」。實際上 iteration 4 才有一條 self-hardening RCA。
- **根因 H3：治理產物量體掩蓋功能增量**。後期 300+ changed files 中絕大多數為 evidence/artifacts/governance（`git_diffstat_iter04_05.txt:294-301`），容易讓「程序嚴謹」被誤讀成「產品功能經 DOGFOOD 大幅升級」。
- **非根因**：CI/pytest/manifest 的通過本身不是 DOGFOOD；它們只是支持證據。也未發現 AES 上游被本 session 修改；AES B5 是控制面接縫，不是 CNPGP game-DOGFOOD 功能。

## Recommendation（後續怎麼補正）

1. 對外與後續報告改用三層標籤：`SESSION_ENGINEERING_LOOP`、`CNPGP_SELF_HARDENING_RCA_LOCAL`、`GAME_PRODUCTION_DOGFOOD_NOT_OBSERVED`；不要把 iteration 4 單獨稱為完整自然 DOGFOOD。
2. 若真要做 CNPGP game-production DOGFOOD，需挑一個真實遊戲生產／修改任務，在既有版本遇到可重現 B2/B3，完成 block task→checkpoint→RCA→candidate→獨立回歸→holdout→同 Goal resume，且保留原遊戲既有功能無退化；這與本次 synthetic hardening 任務不同。
3. 保留本次 functional hardening 成果（checkpoint/evolution binding、holdout gate）作為 **engineering RCA/self-hardening value**，不要因標籤校正而抹除；它證明了受管修補流程有真實功能。
4. Governance loop 本身有價值（OBSERVED→VERIFY→REJECT→ROLLBACK→RESUME、AES M1 receipts、CI/manifest），但要與「產品 DOGFOOD」分開陳述，避免質量量測替代產品功能量測。

## Limitations（限制）

- 本研究為本機授權 corpus 的 CKRS v0.5 adaptive 結構研究，不是外部網路／正式 protected qualification；沒有兩個獨立 origin 的 formal VERIFIED claim，沒有做 semantic entailment 或 triggered challenge 的 formal PASS。
- Corpus 是 33 個 session 檔案快照，包含 session report transcript 與 copies；原始對應路徑/hash 見 `corpus-manifest.json`。`source_*` 為原始四份來源文件副本，`source_execution_plan.md:571` 等定位為本 corpus 行號。
- diff 數量以首次候選後 `aedb14c..3e94891` 為界，不能單獨代表更早從零建置的 iteration 1；此限制已用 loop report 反證列入。
- 未重新跑遊戲或修改任何程式；本次只做 CKRS 研究與報表，未變更 CNPGP repo、Release 或既有證據。
- 最終 `source` 文件所要求的自然 blocked game task、unseen-game holdout、host attestation、human review、formal qualification 均未由本研究證明。
