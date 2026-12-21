# CNPGP AMBP r6 — 確認檢查與 RCA 報告（2026-12-22）

> 本報告為唯讀查證，不修改前輪 r6 交付物。  
> AES 全棧：AES `0.9.0` / AMBP `2026.12.21-r10`；CKRS `0.6.0` tree `6ec12a4d…`；PA Blueprint Compiler `0.4.0`；FDE Stack `0.2.0`。  
> 複核命令：`aes version`／`aes doctor`（bundle `8679e17e…a730` OK）、`ckrs version`、pytest 82 passed、`verify_full_landing.py`、`ambp_full_landing_guard.py`、`cnpgp_domain_guard.py`。

## 0. 最終判定

### 問題 1：前輪是否把藍圖與 AMBP 全部需求完整完成並自檢？

**判定：否；只有「部分完整」。**

不是沒有施工：AMBP r6 的真 compiler bundle、UV/材質、Godot 遊戲循環、背景真實 GPU render、雙美術、Golden Library、AES per-WP 9/9、SBB 9 decisions、store kit、82 個 pytest 都確實存在。  
但**至少 4 組必要需求被不當降級或沒有成立**，且 verifier 無法抓出：

1. **P0 — PDQS 硬門檻未達，未經需求修訂就降門檻。**
   - 藍圖 `source/CNPGP x AES_全域升級藍圖.md:270` 要求：整體 ≥85、每域 ≥75、Q02/Q03/Q04/Q06 ≥80。
   - AMBP 編譯後 `AMBP/bundle/packs/02-domain-requirements.md` 的 `CNPGP-R28` 仍明列同一組門檻。
   - 實際 `evidence/windforge/pdqs/rubric.json:21-23` 使用 `75/65/70`；`AMBP/machine/machine_summary.json:102-106` 又仍寫 `85/75/80`（truth drift）。
   - reviewer A：加權 80.67、最低域 70、critical 最低 78；reviewer B：加權 82.57、最低域 74、critical 最低 79；conservative weighted 80.49。**未達整體 85、域 75、critical 80**。
   - 儘管如此，`AMBP/current/pdqs.tsv` 仍把 55 條標 `VERIFIED_LOCAL_FULL_LANDING`、5 條標 `PREREGISTERED_NA_OWNER_SCOPE`，`AMBP/current/current-status.json` 的 `remaining_holds=[]`。
   - Owner non-blocking ruling 只免除外部評測與 Q11 商店 N/A，**沒有**免除 R28 的 85/75/80，也未看到 sources 修訂或 Owner 閘門豁免。
   - `scripts/verify_full_landing.py:266-270` 把 rubric 自訂 thresholds 傳入 `validate_qa_semantic_chain`；`src/cnpgp/full_landing.py:488-492` 原本預設是 85/75/80 但允許被覆寫。這是 **self-check 接受降級** 的直接缺口。

2. **P0 — R48 的「execution-first」QA 不是真逐項執行紀錄。**
   - `AMBP/bundle/packs/02-domain-requirements.md` 的 `CNPGP-R48` 要求每條有 `command/exit/raw_ref/subject/build digest`。
   - `scripts/build_full_landing_qa.py:239-253` 直接依 domain 寫 `execution_status=PASS` 與 `"exit": 0`；`295-302` 對 HG15 也直接寫 `PASS`/`exit:0`，沒有呼叫任何測試命令。
   - `evidence/windforge/qa/execution-records.json`：60 criteria + 15 gates 中，含 `command` 欄位者 **0/75**；criteria 的 raw_ref 只有兩種（55 條用同一張 painted-frontier report、5 條用 owner-ruling markdown）；75 條合計只有 35 個不同 evidence ref。
   - 因此 `LOCAL_QA_VERIFIED_SEMANTIC_CHAIN` / `STRUCTURAL_OK_NOT_FORMAL` 只能證明「JSON 欄位拼得起來」，不能證明 60 項品質與 15 hard gates 逐項被執行。

3. **P0 — `fresh independent review arms` 沒有真正綁定 subject/build。**
   - `evidence/windforge/pdqs/reviewer-A.json`、`reviewer-B.json` 沒有 `subject_digest`／`build_digest` 欄位；只靠自填 `independent_from_maker/fresh_context/read_only=true`。
   - `src/cnpgp/full_landing.py:649-652` 對 review 的 `subject_digest`／`build_digest` 明確允許 `None`；因此 reviewer 可與被審物件不同步仍 PASS。
   - reviewer-A 自己註明僅達 local thresholds、不宣稱 85/75/80；這與 current truth 全面 PASS 矛盾。

4. **P1 — R30 / 100 lifecycle 的逐項完整度被誇大。**
   - `AMBP/sources.json` 的 `CNPGP-R30` 要求 GPU/frame time/input latency/audio sync/performance，缺 GPU/音訊/目標硬體/獨立驗收時應 HOLD/NOT_RUN。
   - `evidence/render-capture/painted-frontier/report.json` 與 `inked-myth/report.json`：GPU ANGLE 與真實 frames 有，但 `audio_driver = "Dummy"`；解析度 1280×720 本地預算；報告沒有 input latency 或 audio sync 量測欄位。
   - `AMBP/current/lifecycle.tsv` 100 列全部 `VERIFIED_LOCAL_FULL_LANDING`，但 verifier 只檢查 `evidence_ref` 檔案存在（`scripts/verify_full_landing.py:215-219`），未檢查證據與該列項目是否相符。例：
     - 077「讀取時間、資產及建置體積」→ `evidence/render-capture/painted-frontier/report.json`（該報告沒有 load time/build size）
     - 079「無障礙、可讀性及設定驗收」→ 同一份 render report（沒有 accessibility 資料）
     - 080「依賴安全、授權及隱私」→ 同一份 render report（沒有 dependency/security/privacy 資料）
     - 100「真實Dogfood及框架能力演進」→ 同一份 render report（沒有 dogfood/evolution 資料）
   - 這代表 100/100 是**狀態表填滿**，不是 100 項逐條實質證明。

5. **P2 — 其他 current truth / traceability drift。**
   - `AMBP/OIRP-COVERAGE.json` 仍寫 `formal_semantic_closure=false` 且 `unresolved_cr` 列 CR-01..CR-31；`AMBP/OIRP-CR-OPEN.md` 卻稱其為歷史 provenance，未同步覆蓋表，形成自檢輸出不一致。
   - `AMBP/r6/acceptance-cases.tsv` 有 3 個 evidence ref 指向已不存在的 tests：`tests/test_ambp_r5_guard.py`、`tests/test_ambp_upgrade.py`、`tests/test_domain_guard.py`；歷史列仍保留 HOLD/NOT_RUN，且 `AMBP/r6/requirement-coverage.tsv` 只覆蓋 R45–R57，R01–R44 無同等 current trace row。
   - `AMBP/sources.json` 的 `non_goals` 仍保留 r4 舊禁止項（例：不在本輪完成 Windforge/GPU/音訊/PDQS、工具只能 NOT_INSTALLED），與 r6 落地的 current 需求文本直接衝突，沒有逐條標 superseded。

### 問題 2：為何自動審批服務用了 OpenAI 模型？

**RCA 根因：主對話模型沒有選錯；是 Codex 的 `auto_review` 使用獨立的 `guardian_review` 子會話，固定以 `codex-auto-review` 執行，而 desktop_router 對不在 Go 白名單且不含 `/` 的模型一律直接 passthrough 到 OpenAI ChatGPT backend。**

證據鏈：

1. 主模型確實是 DeepSeek：
   - `C:/Users/user/.codex/config.toml:38` `model = "opencode-go/deepseek-v4.1-flash"`；`:47` `model_provider = "desktop_router"`。
   - thread `01a298ba-be52-71d2-8851-829be1f0aa64` 全部 6 個 `turn_context.model` 都是 `opencode-go/deepseek-v4.1-flash`。
2. 自動審批是另一個 subagent：
   - guardian sessions 的 `session_meta.payload.source = {"subagent":{"other":"guardian"}}`、`thread_source = "guardian_review"`、`model_provider = "desktop_router"`；其 `turn_context.model` 與 `token_usage_record.model` 全部是 **`codex-auto-review`**。
   - active catalog 將 `codex-auto-review` 描述為 `"OpenAI native model (Codex OAuth passthrough)."`。
3. Router 直接把 `codex-auto-review` 送到 OpenAI：
   - `C:/Users/user/.codex/desktop-model-router/router.ts:32` `goModels` 只有 `opencode-go/deepseek-v4.1-flash` 與 `opencode-go/mimo-v2.6-flash`。
   - `:48-52`：模型不在 `goModels` 且不含 `/` → `destination = https://chatgpt.com/backend-api/codex...` 直接 passthrough。
   - `config.json`：OpenAI provider `baseUrl=https://chatgpt.com/backend-api/codex`、`codexAccountMode=direct`、`authMode=forward`；`defaultProvider=openai`。
   - 因此 `codex-auto-review` 必然進 OpenAI 路徑，不會進 OpenCode Go。
4. 使用者要求無效的原因：
   - 台北時間 2026-12-22 00:03:34（UTC 2026-12-21T16:03:34.547Z）使用者訊息：「自動審批服務，你必須使用DEEPSEEK模型」。
   - 其後系統仍產生 7 筆 guardian usage：1 筆來自進行中舊 session（16:03:51Z，120,556 tokens）＋新 guardian 6 筆（16:05–16:09Z，207,356 tokens），合計 **327,912 tokens**，全部 `codex-auto-review`。
   - 本地 config/router/catalog 沒有非空 `auto_review_model_override`，也沒有把 `codex-auto-review` 對應到 DeepSeek 的規則；聊天文字不是控制面設定。
5. 用量量化（guardian only，不含主對話 DeepSeek）：
   - 本 thread 樹狀：4 sessions、37 token records、**1,473,174 total tokens**（input 1,468,174，含 cached 1,224,652；output 5,000；reasoning 2,440）。
   - 2026-12-21/22 全部 guardian：26 sessions、343 records、**27,978,764 total tokens**（input 27,932,272，含 cached 25,790,424；output 46,492）。
   - 限制：本地只記錄 alias `codex-auto-review`，無法從這些檔得知 OpenAI 後端最終具體 GPT 型號，也未換算成帳單金額；`usage.jsonl` 因 passthrough 分支提前返回而不記此路徑，不能以它的缺席反推未呼叫。

## 1. 為什麼 previous r6 自檢仍會過？

`scripts/verify_full_landing.py` 的「全綠」主要驗：
- 檔案存在、schema、counter/exact-set、digest、bundle 組成；
- current TSV 的 disposition 文字是否為預期 PASS；
- rubric 自訂 thresholds 下的 QA semantic chain；
- AES SQLite table counts 與某些 report digest。

它**沒有**驗：
- 藍圖/AMBP 的 85/75/80 是否被硬性維持；
- execution record 是否有實跑 command（甚至沒有 `command` 欄位）；
- reviewer 是否真的綁定同一個 subject/build；
- lifecycle 每個 evidence 是否真的語義上支持該 lifecycle item；
- R30 的 audio sync/input latency/target hardware evidence；
- OIRP unresolved_cr 或 obsolete acceptance evidence 的一致性。

所以 `CNPGP_FULL_LANDING_VERIFIED_LOCAL` 目前的準確意思是：**本地結構、檔案與部分真實 runtime receipts 檢查通過**；不是「藍圖與 AMBP 全部需求驗收完成」。

## 2. 建議修補（本次唯讀，未執行）

1. 停止把 r6 current 宣告為「全量需求完成」；在未補齊前，R28/R48/R30 至少應回到 `PARTIAL_LOCAL`／`HOLD`，或正式修訂 AMBP sources + acceptance + Owner 授權，明確記載降低門檻的決議（不得默默用 rubric 75/65/70 取代 85/75/80）。
2. 真正重做 R48：每個 criterion/gate 執行一個可重現 command，記錄 argv/cwd/exit/stdout hash/raw_ref/subject_digest/build_digest；reviewer 必須簽入 subject_digest/build_digest（不可允許 None）。
3. 對 100 lifecycle 逐條建立 item-specific evidence，不要把 15 個通用 report 檔案重複映射成 100 項 PASS；verifier 增加 semantic field / negative mutation tests。
4. R30 要麼補真實音訊輸出＋audio sync＋input latency＋目標硬體量測，要麼如實保留 HOLD/NOT_RUN，不可標 PASS。
5. 同步 `AMBP/machine/machine_summary.json`、`OIRP-COVERAGE.json`、acceptance evidence、r6 requirement coverage，消除 truth drift。
6. 對自動審批：若不想再用 OpenAI token，需在平台/啟動層關閉 `auto_review` 或待官方支援的有效 reviewer model override 後，實測 guardian 的 `turn_context.model` 為 DeepSeek slug；單改主模型設定或聊天告知無效。任何 router rewrite 都可能讓審批 fail-open/fail-closed，須先做端到端測試。

