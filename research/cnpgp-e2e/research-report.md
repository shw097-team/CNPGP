# CNPGP × AES 研究報告：可施工範圍、反證與驗收邊界

## 0. 研究裁決

授權語料支持以 AES v0.5.0/r6 作為唯一治理控制面，把 CNPGP 做成外部 domain engine、以既有 PA-ASES Blueprint Compiler 編譯 AMBP，並以「Game Production Loop / Engine Evolution Loop」分離遊戲生產與引擎演化。工程上可先交付一個 **code-native、雙參考遊戲、具 fail-closed 演化交易的 engineering candidate**；不能僅憑這四份文件宣稱完成《口牙爭霸》完整權威 GDD、正式 host attestation、J5 或公開發布。

## 1. Requirements｜需求：已明示的施工義務

1. **唯一控制面**：AES 管 Goal、Plan、Grant、Effect、RoundGuard、Evidence；CNPGP 狀態只引用 AES，不建立第二 scheduler/task store。兩個 LOOP 共用同一治理核心；active CNPGP 不得直接覆寫自己，修補在隔離 candidate，經獨立回歸、holdout、核准與可回復切換後才恢復原 Goal。見 `source/AES × CNPGP_E2E＋DOGFOOD+雙LOOP_討論.md:1047-1119`、`source/AES × CNPGP_E2E＋DOGFOOD+雙LOOP_討論.md:1121-1163`。
2. **完整 CAC 與 AMBP 投影**：CAC-01..12 覆蓋 identity、activation、authority、discovery、blueprint、execution、research、assurance、evidence、evolution、provider、delivery；GDD 是產品設計權威，AMBP 是可由真 compiler 編譯的工程投影，至少追溯 A00–A15。見 `source/CNPGP_藍圖.md:134-192`、`source/CNPGP_討論.md:4933-4962`、`source/CNPGP_討論.md:5225-5304`。
3. **八項 Skills 與薄引擎**：入口、game-design、ambp-domain、procedural-assets、game-runtime、experience、observatory-qa、evolution；external providers 以 capability registry 與 lock 管理，core 不得含遊戲特定規則。見 `source/CNPGP_藍圖.md:222-273`、`source/CNPGP_討論.md:3452-3483`。
4. **Code-native 資產與可觀察性**：recipe、seed、generator/license、cache digest、atomic rebuild 與 domain validators；實際 build 的 screenshot/tick/input/telemetry 才可作視覺證據。見 `source/CNPGP_藍圖.md:274-332`。
5. **七類 blocker 與 E01–E12**：B0 game-local、B1 GDD/CR、B2 skill/workflow、B3 generator/adapter/oracle、B4 provider、B5 AES、B6 rights/security/cost/quality；只有 B2/B3 可在本輪受管進入引擎候選修補。見 `source/AES × CNPGP_E2E＋DOGFOOD＋雙LOOP 完整工程執行方案.md:361-467`、`source/AES × CNPGP_E2E＋DOGFOOD+雙LOOP_討論.md:1220-1294`。
6. **Durable Checkpoint + restart**：保存 Goal key、plan revision、game/save/generator/oracle/lock/round/effect refs；先 quiesce、reconcile UNKNOWN、封存 checkpoint，再以 journal/CAS 原子切 whole bundle；新 session 使用 fresh grant，失敗 rollback/HOLD。見 `source/AES × CNPGP_E2E＋DOGFOOD＋雙LOOP 完整工程執行方案.md:394-467`。
7. **十道 Gate 與完整反例**：G00–G09、T01–T40、F01–F12、NL01–NL15；自然發生的 B2/B3 才算完整 DOGFOOD，fixture 只證控制，不冒充自然缺陷。見 `source/AES × CNPGP_E2E＋DOGFOOD＋雙LOOP 完整工程執行方案.md:468-651`、`source/CNPGP_藍圖.md:781-860`。
8. **產品品質**：首版必須是完整可交付玩家旅程的 DEMO，不是白盒 placeholder；真入口、教學、勝負、失敗/重試、存檔、原創視聽、性能與獨立品質檢視；減少內容量不可降低核心體驗品質。見 `source/CNPGP_討論.md:5476-5512`、`source/AES × CNPGP_E2E＋DOGFOOD＋雙LOOP 完整工程執行方案.md:321-360`。

## 2. Evidence｜工作區可核事實

- 四份授權來源實際存在：`source/AES × CNPGP_E2E＋DOGFOOD＋雙LOOP 完整工程執行方案.md`、`source/AES × CNPGP_E2E＋DOGFOOD+雙LOOP_討論.md`、`source/CNPGP_藍圖.md`、`source/CNPGP_討論.md`。本輪只研究該目錄，無 web/direct fetch。
- 執行方案自己明列 P1 口牙爭霸 GDD、P2 核心玩法規格等八份來源與 SHA；目前 workspace 只掛載四份，P1/P2/P3/P4/P5 原始附件不在授權目錄，屬實質 `MISSING`，不能補寫或假造。見 `source/AES × CNPGP_E2E＋DOGFOOD＋雙LOOP 完整工程執行方案.md:48-76`、`source/AES × CNPGP_E2E＋DOGFOOD＋雙LOOP 完整工程執行方案.md:697-709`。
- 本機 AES checkout 的 `doctor --ckrs-root` 回讀 `ok=true`，CKRS `0.5.0` 的 `plugin_tree_sha256` 與 `aes-joint` 期望值相同（`6fbabda2…e7ce82f`）；AES `HEAD` 為 `f72472b`，是 `v0.5.0` release 後文件結案 commit，而執行方案 baseline 記 `fcff6fd`，需在 baseline receipt 明確區分，不可混稱同一 commit。
- CKRS JIT 檢索共 6 組有效 exact lexical queries：`CAC` 119、`checkpoint` 59、`G00` 62、`口牙爭霸` 158、`反證` 22、`UNVERIFIED` 22 筆命中（命中未去重，不代表獨立支持）；先前 5 組因 registry `allowed_base` 設定造成 `ACCESS_DENIED`，已保留失敗 ledger 並修正 registry 後重跑，不以失敗查詢充當 coverage。
- 方案基於四份文件與外部研究提出之較新限制，包括：不能把本地 `TEST_ENV_ONLY` 當 J5/host attestation；不能把 fixture 當自然 DOGFOOD；不能以 game-specific scope 偷換完整口牙。見 `source/AES × CNPGP_E2E＋DOGFOOD＋雙LOOP 完整工程執行方案.md:577-647`、`source/AES × CNPGP_E2E＋DOGFOOD＋雙LOOP 完整工程執行方案.md:661-691`。

## 3. Counterevidence｜反證、衝突與限制

- **自我演進非單調**：語料收錄 harness 回顧研究 125 提案、24 實作、12 後續評估，只有少數完全消除目標問題，部分修改增加其他負擔；支持 bounded candidate、保留先前版本、holdout 與 rollback，不支持「反思後自動發布」。見 `source/CNPGP_討論.md:3606-3652`。
- **外部研究不是本機結果**：論文、工具頁與影片是歷史討論的二手支持；本輪未做 web direct、獨立複現或語義挑戰，因此只能列 DESIGN_INPUT，不能升為 VERIFIED。見 `source/AES × CNPGP_E2E＋DOGFOOD＋雙LOOP 完整工程執行方案.md:147-172`、`source/AES × CNPGP_E2E＋DOGFOOD+雙LOOP_討論.md:1847-1872`。
- **口牙權威 GDD 缺失**：CNPGP_討論雖摘要部分 P1/P2 紅線（玩家局內命令、首固定軍團、時序、120 agents、16.7/25ms、5 人 QA 等），但摘要不能取代原 GDD/核心玩法規格；故本輪不能完成或認證原汁原味的《口牙爭霸》全 GDD。需 Owner 補掛 P1/P2 或明確批准 scoped 改版。見 `source/CNPGP_藍圖.md:861-868`、`source/AES × CNPGP_E2E＋DOGFOOD＋雙LOOP 完整工程執行方案.md:329-343`。
- **AES host/identity**：AES CLI 真實可跑，但本輪 native tool 未被 host 產出獨立 attestation；所有 Plan/Goal/Effect 結果仍是本地結構證據，不能升格 hosted M3/J5。見 `source/AES × CNPGP_E2E＋DOGFOOD＋雙LOOP 完整工程執行方案.md:124-146`。

## 4. Synthesis｜可施工決策

1. 以 `shw097-team/CNPGP` 新 repo 儲存引擎、兩款原創 reference games、真 compiler AMBP、原始證據和限制；R1 是完整 2D puzzle；R2 是**明示為 scoped、非權威 GDD**的 2.5D tactical autobattler 候選，不冒稱完整口牙。
2. 引擎核心以 Python stdlib 提供 fail-closed preflight、canonical digest、asset recipe/cache、blocker/checkpoint、E01–E12 狀態交易、experience、evidence exact-set；所有 game-specific 規則留在 game profile/game code。
3. 以 AES 真 CLI 執行 Goal binding、ExecPlan/CAS、RoundGuard、Effect UNKNOWN→reconcile 與 manifest；不得假造 M3 host receipt，B5 維持 HOLD。
4. 自然 blocker 若在施工中實際出現，保存第一次失敗 raw 並走 B2/B3；若沒有自然 B2/B3，只完成故障注入與控制驗收，回報 `NATURAL_DOGFOOD_NOT_OBSERVED`，不製造假缺陷。
5. S5/S6 分離：本地 candidate 可交付 repo；host attestation、J5、license/qualified、公開發布仍為 PENDING/NOT_AUTHORIZED。

## 5. Limitations

- 覆蓋 4 份可見文件，未取得 P1–P5 口牙原始附件、圖片、互動卡、影片或原遊戲檔。
- 未做 CKRS direct U1、QMD hybrid、兩獨立 origin semantic verification 或 empirical benchmark。
- 未從外部安裝 Three.js、Playwright、Blender 等 provider；以零依賴 Python/Canvas/Edge CDP 完成可驗本地 candidate，formal provider admission 仍 HOLD。
- 未取得真玩家盲評與獨立人評；視覺/可玩性只記錄實機截圖、腳本化旅程與主觀自檢，不作「fun 已保證」宣稱。
- 本報告是 candidate 研究輸出，不是 formal review、不是資格判定，也不是發布授權。
