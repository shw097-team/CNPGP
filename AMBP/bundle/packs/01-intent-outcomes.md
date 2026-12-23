# PACK01 · 原意、成果與非目標（CNPGP-E2E-DOGFOOD）

## 原意 ledger（逐輪，不升格推論）
- `USER-TASK-2026-12-21` [explicit] 以 AES + AES-CKRS + AES-PA-ASES 對 CNPGP 四份來源文件研究、編制並自檢 AMBP，實作 AES × CNPGP E2E＋DOGFOOD＋雙 LOOP 工程，最多 5 次全棧迭代，最後在 shw097-team 建立 CNPGP repo 上傳過程與交付。
- `OWNER-SCOPE-BOUNDARY` [explicit] CNPGP 必須是泛用版 AI Agent 全自動化遊戲製作工具，不檢視口牙爭霸或任何特定遊戲資料，不局限於任何單一遊戲；CNPGP 產物存 C:/Projects/Agent_Workspace/CNPGP_Workspace，AES DOGFOOD 產物存 C:/Projects/Agent_Workspace/AES_Workspace；憑證只用於建立全新 shw097-team/CNPGP repo；不得假造驗收。
- `OWNER-SCOPE-GENERIC` [explicit] CNPGP 的產品目標是通用、game-neutral 的 AI Agent 全自動化遊戲製作引擎；來源中的口牙爭霸段落只作歷史研究案例，不作本輪前置、權威 GDD、必要輸入或交付目標。
- `REJECT-UNSAFE-AUTONOMY` [rejected] 拒絕第二 scheduler/task store、CNPGP 自簽 Oracle 或 holdout、AES active 被同 run 修改、未授權公開發布、把 fixture 假稱自然 DOGFOOD。
- `CONFLICT-AES-PIN` [conflict] 執行方案記 AES release commit fcff6fd；本機 tag v0.5.0 實際 HEAD 為後續結案 commit f72472b。以實際 checkout doctor/version 與 tag 實測記錄，不改 AES。
- `DELEGATION-COOPERATIVE` [delegation] 可使用 native multi-agent read-only lanes、PA compiler 與 AES 本地 CLI；host 未提供獨立 attestation 前所有結果限 TEST_ENV_ONLY。
- `DOGFOOD-ITER04-B3` [inferred] 真實 B3 DOGFOOD 發現並修補 resume checkpoint/journal 綁定：舊版死碼守衛接受不屬於 journal 的 checkpoint；獨立 verifier 進一步用同 ID 重算 digest、負 strategy counter、resume_id 路徑逃逸否定第一版修補；最終版需綁完整 checkpoint_digest/old_bundle/checkpoint_ref、驗 checkpoint_id 推導與 counter/resume_id 安全，且 GLOBAL admission 需通過 holdout evaluation。
- `OWNER-AMBP-R4-DIRECTIVE` [explicit] 完成「AES全棧」LOOP：以《CNPGP x AES_全域升級藍圖》為主藍圖並整合《CNPGP_升級_討論》，對 CNPGP 現版 AMBP 進行研究、比對、升級、施工、自檢、破壞性缺漏測試、回歸與驗收，產出可直接進入實作施工的新版定案 AMBP，並依授權將過程證據、產物與交付物推送至目標 REPO；修補升級新版 AMBP 升格為主用＋可執行施工。
- `OWNER-PROMPT-01` [explicit] Owner 提出研究問題（非該回合的直接產品裁決）：以 CKRS 重新鑑定 AI CODE NATIVE 與 2.5D 像素/DuneCrawl 式 2D 手繪投影+3D 場景混合的技術適配，不得預設立場；r4 以本次明示委託與主藍圖作成施工投影。
- `OWNER-PROMPT-02` [explicit] Owner 明確要求研究可學習的 DuneCrawl 類畫面遊戲與近兩個月高熱度開源工具/技術/方法論，避免重造輪子並支援 Agent E2E 原創可玩 DEMO（工具清單非安裝授權）。
- `OWNER-PROMPT-03` [explicit] Owner 提出美術命名、是否重構及雙核心混合美術的評估問題（非已選定答案），並明確要求建立真正的 AI Code-Native 美術/美感檢查能力與專業級審查方向；r4 以本次委託採納主藍圖的 additive profile 路線。
- `OWNER-PROMPT-04` [explicit] Owner 明確要求 CNPGP 與 AES/CKRS/PA-ASES 以薄契約最大化複用、不重造控制面，並用 FDE-SBB 在美術資產製作前做研究/資源複用裁定；原句『每次資產多輪』與主藍圖 family/R0–R3 的粒度差保留為 CR-22。
- `OWNER-PROMPT-05` [explicit] Owner 提出研究問題（非該回合的採納裁決）：reuse-first 是否應擴展到全遊戲生命週期玩法、設計、開發與製作資產，並要求評估落地性與價值；r4 以本次明示委託採納主藍圖的 R0–R3 分層投影。
- `OWNER-PROMPT-06` [explicit] Owner 明確要求整理新版完整工具鏈總表並重評舊版工具價值/必要性；此為研究清單，不構成安裝、Qualified 或 Active 授權。
- `OWNER-PROMPT-07` [explicit] Owner 明確目標是從一句話構想到完整可發布試玩級 DEMO 的全 AI 全自動生命週期，並提出覆蓋/可行性問題；8 階段/20 域/100 項/7 gate 與 Windforge 是主藍圖方法投影，non-goal 不得當成 Owner 指定固定 steps。
- `OWNER-PROMPT-08` [explicit] Owner 明確要求採用 Grill Me/非專業用戶前提與 AI 自行補足設計缺口，並建立排除訪談的專業 DEMO 品質 SPEC；是否導入其他方法論仍為開放問題，PDQS 60/15HG/分數是主藍圖提案而非 Valve 官方或 Owner 字面數字。
- `CONFLICT-AES-PIN-R4` [conflict] r3 與舊 CAC 綁 AES 0.5.0/r6、Compiler 0.3.4；本輪實際掛載為 AES 0.6.0/AMBP r7、Compiler 0.3.5、FDE 0.1.1、CKRS 0.5.1。r4 以實際 pin 編譯並保留 0.5.0/r6 僅作 local legacy cohort，strict same-DB 正向/跨 mission 負向/restart 仍為 CR-03 HOLD。
- `OWNER-UPGRADE-REJECTIONS` [rejected] 拒絕：把工具清冊或 Selected 當成已安裝/Qualified/Active；把 PDQS 冒稱 Valve 官方規格或人類偏好證明；新增第二 scheduler/task store 或 CNPGP 替代 SBB/OIRP/RCA；修改 AES upstream 或自簽 formal/host attestation；擷取商業遊戲資產或逆向重作關卡；將 AMBP r4 升格偷渡為新產品 release/tag；未經授權安裝 Godot/Blender、付費或發布。
- `CONFLICT-SBB-GRANULARITY` [conflict] 歷史 Owner 要求每次美術資產先做數輪研究；主藍圖 §5.3 改為 asset family/variant 共享 decision 並按 R0–R3 分層。r4 依本次明示委託採主藍圖作為施工投影，但該粒度差保留 CR-22，SBB 正式 enforcement 前需 Owner 確認。
- `CONFLICT-PROMPT-QUESTION-ADOPTION` [conflict] 8 個歷史 Owner 段落含研究問句，不能被主藍圖 AI Response 偷升為該回合 Owner 決策。r4 採納 R22–R32 的權威是本次用戶明示委託與主藍圖主參考；歷史問句保留 OPEN 並列 CR-23。
- `DELEGATION-WORKER-LANES-READONLY` [delegation] Main 為唯一 canonical writer；3 條子代理僅唯讀研究/審查 lane；CKRS 0.5.1 使用 brief/JIT/search/report-audit 動態研究；AES 0.6.0 M1/E1 或明確 local-limited control receipts；PA Compiler 0.3.5 真編譯；所有結果限 TEST_ENV_ONLY。
- `OWNER-AMBP-R5-DIRECTIVE` [explicit] 以 AES 全棧 0.9.0（AES workflow、matching CKRS 0.6.0、PA Blueprint Compiler 0.4.0、FDE 0.2.0）與原生多子代理，將前輪 RCA/研究方案整合進 CNPGP AMBP，完成可執行新版 AMBP 的編譯、修補、狀態/驗證/契約/測試、破壞性缺漏檢查、回歸、需求與工具覆蓋/防降級/漂移/治理審查，保留 v0.1.0/v0.2.0 與 r4 歷史，將新版 AMBP 升格為主用可執行施工基線，提交並安全推送至目標 GitHub repo。
- `OWNER-AMBP-R5-PREAUTH` [explicit] 用戶預授權，對於進行「檢測、檢查、修補」後產出的修補升級新版 AMBP，直接升格/授權/宣達為「主用 + 可執行施工」；並授權以指定本地憑證推送本次執行過程內容、證據、產物與交付到執行目標 REPO，供外部 AI 與工程團隊後續開發。
- `R5-DELEGATION-MAIN-WRITER` [delegation] Main 為唯一 canonical/merge writer；原生子代理只作並行唯讀研究/審查；以 CKRS JIT、AES 0.9.0 doctor/closure/tools/capability 與 PA Compiler 0.4.0 產生可重放收據；不建立第二 scheduler 或第二 task store。
- `R5-CONFLICT-STACK-REBIND` [conflict] r4 的 AES 0.6.0/r7、Compiler 0.3.5、FDE 0.1.1、CKRS 0.5.1 收據保留為歷史 provenance；r5 current construction baseline 改綁 AES 0.9.0/r10、CKRS 0.6.0 tree 6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1、Compiler 0.4.0、FDE 0.2.0；不把歷史收據改寫成新版本。
- `OWNER-R5-REJECTIONS` [rejected] 拒絕：假造 AES ticket/grant/host attestation/formal qualification；把 Selected、Installed、Qualified、Active 互換；把 history r4 或 v0.1.0/v0.2.0 tag/assets 改寫；以 headless 或離線 Blender 預覽冒充真實 rendered gameplay；以 game-local B0 修補冒充共用引擎 Loop B；建立第二 scheduler/task store/canonical writer；未授權公開發布。
- `OWNER-FULL-LANDING-2026-12-21` [explicit] 以 AES 全棧 0.9.0/r10 與原生多子代理，將 CNPGP AMBP、CNPGP × AES 全域升級藍圖及全部相關設計原意完整全量落地；整合前輪 RCA 與 v0.2.0 鑑定缺口，不留候選、未實作、PLANNED、runtime 缺口或 HOLD。
- `OWNER-FULL-LANDING-PREAUTH` [explicit] 授權使用指定本地 GitHub 憑證把執行過程、證據、產物和交付推送到執行目標 repo，供外部 AI 與工程團隊後續開發。
- `R6-DELEGATION-MAIN-WRITER` [delegation] Main 唯一 canonical/merge writer；子代理只讀研究/review；所有實質工作包先取得 AES 0.9.0 ticket/grant 並於 effect 前 verify-grant，不新增第二 scheduler/task store/writer。
- `R6-STRICT-NO-LEFTOVER` [conflict] 本輪 r6 以真實執行證據消除本 local scope 的候選/PLANNED/runtime 缺口；外部平台提交、host/J5/formal 與 OSS 授權仍只能依其權限誠實標示，不冒充完成。
- `OWNER-R7-AUDIT-REMEDIATION` [explicit] 用戶授權 AES 全棧 LOOP，解決前回合確認檢查與 RCA 提出的全部主要未完成／被降級缺口，把藍圖、AMBP 與鑑定報告全部需求與設計原意完整全量落地。
- `R7-MAIN-WRITER` [delegation] Main 唯一 canonical writer；子代理只讀研究與 fresh review；r6 archive 與 v0.1.0/v0.2.0 tags immutable。
- `OWNER-R8-FULLSTACK-LOOP` [explicit] 用戶授權 AES 全棧 LOOP：整合 APGGE RCA、APGGE×AES 鑑定/驗收報告與藍圖，對 CNPGP 全量升級修補，關閉 R-A1..R-D2 全部 OPEN 項目；不可留下候選、PLANNED、未實作核心能力、DEFER 或核心缺口；外部獨立評測/J5/宿主簽章/Steam/OSS license 只列可選待辦非阻斷。
- `R8-MAIN-WRITER` [delegation] Main 唯一 canonical writer；子代理只讀研究稽核與 fresh review；r4..r7 archive 與 v0.1.0..v0.2.2 tags/assets immutable。

## 已記錄衝突／取代

- `CONFLICT-AES-PIN` 取代 ['source/AES × CNPGP_E2E＋DOGFOOD＋雙LOOP 完整工程執行方案.md:107-123 的 fcff6fd metadata-only pin']: 執行方案記 AES release commit fcff6fd；本機 tag v0.5.0 實際 HEAD 為後續結案 commit f72472b。以實際 checkout doctor/version 與 tag 實測記錄，不改 AES。
- `CONFLICT-AES-PIN-R4` 取代 ['contracts/cac/collaboration.json@0.1.0-candidate AES 0.5.0/r6', 'AMBP r3 host pin AES 0.5.0/r6 / Compiler 0.3.4']: r3 與舊 CAC 綁 AES 0.5.0/r6、Compiler 0.3.4；本輪實際掛載為 AES 0.6.0/AMBP r7、Compiler 0.3.5、FDE 0.1.1、CKRS 0.5.1。r4 以實際 pin 編譯並保留 0.5.0/r6 僅作 local legacy cohort，strict same-DB 正向/跨 mission 負向/restart 仍為 CR-03 HOLD。
- `CONFLICT-SBB-GRANULARITY` 取代 []: 歷史 Owner 要求每次美術資產先做數輪研究；主藍圖 §5.3 改為 asset family/variant 共享 decision 並按 R0–R3 分層。r4 依本次明示委託採主藍圖作為施工投影，但該粒度差保留 CR-22，SBB 正式 enforcement 前需 Owner 確認。
- `CONFLICT-PROMPT-QUESTION-ADOPTION` 取代 []: 8 個歷史 Owner 段落含研究問句，不能被主藍圖 AI Response 偷升為該回合 Owner 決策。r4 採納 R22–R32 的權威是本次用戶明示委託與主藍圖主參考；歷史問句保留 OPEN 並列 CR-23。
- `R5-CONFLICT-STACK-REBIND` 取代 ['AMBP r4 current AES 0.6.0/r7 pin; AES 0.7.0/r8 middle readback']: r4 的 AES 0.6.0/r7、Compiler 0.3.5、FDE 0.1.1、CKRS 0.5.1 收據保留為歷史 provenance；r5 current construction baseline 改綁 AES 0.9.0/r10、CKRS 0.6.0 tree 6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1、Compiler 0.4.0、FDE 0.2.0；不把歷史收據改寫成新版本。
- `R6-STRICT-NO-LEFTOVER` 取代 ['r5 current target HOLD/PLANNED/candidate runtime gaps for this local scope']: 本輪 r6 以真實執行證據消除本 local scope 的候選/PLANNED/runtime 缺口；外部平台提交、host/J5/formal 與 OSS 授權仍只能依其權限誠實標示，不冒充完成。

## 非目標

- 建立第二個 AES 或第四個 plugin/scheduler
- 修改 AES upstream/src 或偽造 host attestation/J5
- 把 CNPGP 侷限於口牙爭霸、RTS、2.5D 或任何單一遊戲/題材
- 把特定遊戲角色、規則、關卡或世界觀寫入 game-neutral core
- 擷取商業遊戲角色、圖像、音樂或關卡
- 未經 Owner 公開發布或宣稱 formal qualification
- v0.1.0/v0.2.0 歷史 tag、Release、assets 保持 immutable；新版本發布只依 Owner 明確授權，歷史 archive 不改寫。
- PDQS 是 CNPGP 內部候選品質協議，不是 Valve 官方規格、不證明人類偏好、玩家喜好或購買意願，也不執行問卷/訪談。
- 不建立第二套 OIRP/AIKD/SBB/CEE/RCA/CI runtime 或第二 scheduler/task store；本地受管 runtime 與契約投影不得冒充 AES 原權面或 formal qualification。
- 不把測試清單、研究報告、bundle digest 或工具的 Selected 狀態冒充目標遊戲/目標硬體的 runtime PASS。
- 不以 r5 AMBP structural baseline 冒充新遊戲版本、GPU 品質、Steam store kit 或 formal qualification。
- 不把 r4 historical baseline 的 PENDING_IMPLEMENTATION/NOT_RUN 直接回寫成 PASS；改由 current overlay 標示現況。
- 不以 R5 acceptance structural PASS 代表全部目標遊戲功能已實作；目標實作仍需後續 WP 與 granted execution。
- 不以 r6 local full landing 冒充新產品 tag/release、Steam AppID/提交、host attestation、J5、formal qualification、人類偏好或 OSS license 選擇。
- 不修改 v0.1.0/v0.2.0 tag/Release/assets、r4/r5 archive 或保護 CI/ruleset。
- 不以 r7 local 85/75/80 evidence 冒充 formal qualification、host attestation、J5、Steam/store 提交、人類偏好或 OSS license 選擇。
- 不再以任何低於 85/75/80 的自訂 rubric threshold 作為 PDQS PASS；降門檻即 fail-closed。
- 不以 R8 local structural/evidence 冒充 formal qualification、host attestation、J5、Steam/store 提交、人類偏好、OSS license 法律選擇或 protected CI 變更。
- 外部獨立評測、J5/宿主簽章、Steam/store/AppID、OSS license 選擇、protected CI 只列 OPTIONAL_NONBLOCKING，不列 HOLD、不阻斷核心交付。
