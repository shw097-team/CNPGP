# AMBP r4 升級研究報告：來源反向追蹤、需求覆蓋、衝突與驗收邊界

## 1. Summary

本次依用戶明示委託，以 `CNPGP x AES_全域升級藍圖.md` 為主參考，整合 `CNPGP_升級_討論.md` 的 8 個 Owner 段落與主藍圖 R22–R32，將 CNPGP AMBP 由 `2026.12.21-r3` 升級為 `2026.12.21-r4`。r4 是 **Main-Primary Construction Baseline**，不是新版本軟體發布或 formal qualification：真 PA-ASES Compiler 0.3.5 已產生 4 PACK/DAG/discovery bundle，`scope_state=OPEN`；但 Godot/Blender/Windforge/PDQS 目標實作、host/J5、自然遊戲 DOGFOOD、unseen holdout、Steam/發布等仍為 NOT_RUN／HOLD。

核心裁決：不重寫 game-neutral core、不建立第二 scheduler/OIRP/SBB/CAC 控制面；保留兩款既有 Web 遊戲；以 additive profiles、provider qualification、OIRP projection、AD-VQA/PDQS local guard、100 lifecycle exact mapping 與 destructive verification 施工。歷史 Owner 問句不升格為已裁決產品政策；R22–R32 的採納權威是本次明示委託＋主藍圖主參考，並保留 CR-22..CR-24。

## 2. Requirements

### 2.1 來源與引用權威

- 主藍圖封面明列產品基準 CNPGP v0.1.0/AMBP r3、AES 0.6.0/AMBP r7、Compiler 0.3.5、FDE 0.1.1、CKRS 0.5.1，且所有新 ID/門檻均為 PROPOSED、最終為 FAIL-CLOSED；見 `file:CNPGP x AES_全域升級藍圖.md:1-18`。
- 原意與施工落點 I01–I13；見 `file:CNPGP x AES_全域升級藍圖.md:53-71`。
- 權威優先序與 root-cause 表（zero digest、舊 pin、B5 `GOAL_KEY_CONFLICT`、3D 缺口、過度工程化）；見 `file:CNPGP x AES_全域升級藍圖.md:73-90`。
- R22–R32 的來源義務；見 `file:CNPGP x AES_全域升級藍圖.md:133-185`。

### 2.2 Owner 原意分類與衝突

- Owner P1 以 CKRS 研究 DuneCrawl 式混合是否更適合 AI Code-Native，原句是問句且要求不預設立場；見 `file:CNPGP_升級_討論.md:9-25`。
- Owner P2/P4/P6 明確要求不重造既有輪子、薄契約最大化複用、重評舊工具；見 `file:CNPGP_升級_討論.md:856-878`、`file:CNPGP_升級_討論.md:3923-3946`、`file:CNPGP_升級_討論.md:6629-6649`。
- Owner P3/P5/P7 含美術命名、是否全生命週期 reuse、一句話到 release-ready DEMO 的研究問句；見 `file:CNPGP_升級_討論.md:2270-2292`、`file:CNPGP_升級_討論.md:5086-5110`、`file:CNPGP_升級_討論.md:7941-7967`。
- Owner P8 明確指定 Grill Me/非專業用戶前提與排除訪談的專業 DEMO 品質 SPEC，但 PDQS 60/15/分數是主藍圖提案；見 `file:CNPGP_升級_討論.md:9289-9310`。
- CR-22：Owner「每次美術資產多輪」與主藍圖 family/variant/R0–R3 粒度不同；CR-23：歷史問句不等於 Owner 明示採納；CR-24：R31 與 R06/R08/R18/R21 去重。全部保留於 `AMBP/OIRP-CR-OPEN.md`，不得靜默覆蓋。

### 2.3 r4 增量需求

R22 versioned AES/same-DB compatibility；R23 OIRP/delegated design；R24 work-package SBB reuse decision/maturity；R25 Godot Hybrid profile additive；R26 雙核心美術＋AD-VQA；R27 100 lifecycle exact mapping；R28 PDQS 60/HG15；R29 provider qualification/supply；R30 native journey/performance/store；R31 LOOP B/natural game/unseen holdout；R32 independent/protected checks/provenance/rights。逐條追蹤矩陣見 `AMBP/upgrade/requirement-coverage.tsv`，15 個 OIRP atom 見 `AMBP/OIRP-ATOMS.jsonl`。

## 3. Evidence

### 3.1 掛載與版本

- AES 0.6.0 / AMBP 2026.12.21-r7 的 version/doctor/profile 實測通過；doctor 確認 ambp bundle files_verified=6、digest `210291a5…`，CKRS live binding 未提供時明示 NOT_PROVIDED；限制為 structural only，見 `AMBP/machine/machine_summary.json` 與 `aes-dogfood/ambp-r4/`。
- CKRS 0.5.1 `version` 實測 plugin tree `dd09fa97…`、manifest `64d6f98f…`、load_errors=[]；僅使用 exact lexical search、brief/JIT/report-audit，不宣稱 QMD/hybrid/formal 雙獨立證據。原始查詢 ledger 在 `research/ambp-upgrade-r4/searches/`，JIT 狀態在 `research/ambp-upgrade-r4/jit-state.json`。
- PA Blueprint Compiler 實測為 plugin-dist 0.3.5／tag `pa-ases-blueprint-compiler-v0.3.5`；以真 compiler 重建 `AMBP/bundle`，digest `e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e`，`scope_state=OPEN`。舊 r3 bundle 封存在 `AMBP/archive/bundle-2026.12.21-r3/`，archive validation digest `0432c2db…`。

### 3.2 機械抽取與反向追蹤

抽取自 `file:CNPGP x AES_全域升級藍圖.md:916-1666`：lifecycle 100（001–100）、PDQS 60（Q01.1–Q12.5）、Hard Gates 15（HG01–HG15）、U-T 33（U-T01–U-T33）、工具矩陣 346 列（B.1 225 + B.2 72 + B.3 49）。`stack/provider-registry.json` 正規化為 267 個 provider 名稱，12 Selected／255 Named，**0 Qualified、0 Active**；所有外部 provider 精確 version/digest/license/smoke/rollback 為 null，Godot Hybrid profile 為 SELECTED_NOT_QUALIFIED、lock/qualification receipt=null。

結構驗證 `scripts/verify_ambp_upgrade.py` 回 `STRUCTURAL_OK_NOT_FORMAL`：來源附件 bytes/sha、R01–R32 連續唯一、52 個 compiler cases、24 任務 acyclic DAG、OIRP quote/locator/role/coverage、bundle 成員 exact inventory/digest/content_digest/bundle_digest、provider lock 實際 src tree/schema tree/Edge binary digest、registry 無 overclaim、acceptance ledger 無 formal 冒稱。2026-12-21 本機 pytest 全數通過（含新 guard 與 verifier destructive tests），R1 Node 5、R2 Node 7、Edge CDP fresh baseline 15 張截圖/0 console error；日誌與摘要見 `evidence/ambp-upgrade-r4/` 與 `evidence/browser-r4/browser-report.json`。secret scan 在限定 pattern/UTF-8 掃描範圍 0 findings，仍不足為全 repo/protected secret scan PASS（U-T28 HOLD）。

### 3.3 施工交付

新增/更新：`AMBP/sources.json`、真編譯 bundle、OIRP 三件、upgrade 抽取五件、machine 三件、`contracts/cac/collaboration.json`/schema、`contracts/domain` 五個新 schema、`stack/toolchain.lock.json`、`stack/provider-registry.json`、`profiles/production/godot-hybrid-3d.json`、`profiles/toolchain-profiles.json`、`scripts/cnpgp_domain_guard.py`、`scripts/extract_upgrade_contracts.py`、`scripts/build_ambp_r4.py`、`scripts/verify_ambp_upgrade.py`、`tests/test_domain_guard.py`、`tests/test_ambp_upgrade.py`、`tests/test_preflight.py` 增量、`verification/AMBP-R4-ACCEPTANCE.md`。

歷史基線仍保留：CAC/A00–A15 見 `file:CNPGP_藍圖.md:134-192`；release-quality DEMO 要求見 `file:CNPGP_討論.md:5476-5512`；舊四份來源與 P1–P5 缺口見 `AES × CNPGP_E2E＋DOGFOOD＋雙LOOP 完整工程執行方案.md`、`AES × CNPGP_E2E＋DOGFOOD+雙LOOP_討論.md`，工具歷史矩陣則見 `CNPGP 藍圖外部工具整合_討論.md`。這些舊 scope 的 PASS_LOCAL 不滾動充當 r4 新藍圖通過證據。

## 4. Counterevidence｜反證、反例與衝突

- 主藍圖明示外部 web 研究是 `OPERATOR_FED_NOT_DIRECT_FETCH`、W1–W15 未有逐條 CKRS direct/雙獨立 verified receipts；不能把選型表或 225 工具列當安裝/Qualified/Active 證據。見 `file:CNPGP x AES_全域升級藍圖.md:92-130`。
- SBB/OIRP/AIKD/CEE/RCA/CI 在 AES P8 多為 PLANNED/NOT_CONFIGURED；CEE 僅 DESCRIPTIVE_ONLY、不得回復優越性宣稱。見 `file:CNPGP x AES_全域升級藍圖.md:73-90` 與 `file:CNPGP x AES_全域升級藍圖.md:302-337`。
- 工具清冊自身有 priority/state 漂移（如 §5.6 與附錄 B 的 P0/P1、Godogen scope、Node/Playwright/Edge 類別）；r4 不靜默改分級，provider registry 將全部列為未 Qualified 並要求後續 SBB/授權修正。見 `file:CNPGP x AES_全域升級藍圖.md:274-300`、`file:CNPGP x AES_全域升級藍圖.md:1121-1520`。
- AI 美術評審不能被當人類偏好或購買意願證據；PDQS 85/75/80 是內部候選閾值，不是 Valve 官方標準，需校準與 fresh 獨立 review。見 `file:CNPGP x AES_全域升級藍圖.md:257-273`、`file:CNPGP x AES_全域升級藍圖.md:1522-1666`。
- 自然 game blocked task、第三款 unseen-game holdout、真 GPU/音訊/目標硬體與 Steam demo 帳號/審查皆未取得；不可把本輪 self-hardening/local fixture/headless Edge 冒充 G08/GLOBAL 或 native 3D。見 `file:CNPGP x AES_全域升級藍圖.md:640-666` 與 `AMBP/OIRP-CR-OPEN.md`。

## 5. Limitations

- 直接授權語料仍只有已掛載的 7 份 `source/*.md`；主藍圖 M1/M2/M3 歷史手稿、舊 ZIP/raw receipts、N3–N5 原始 bytes MISSING，CR-01/CR-18 未關閉；不可宣稱 100% 語義完備。
- CKRS 本輪只完成 exact lexical 定向檢索與 JIT 文件覆蓋稽核，未做 QMD hybrid、web direct U1、雙獨立 semantic/challenge formal verification；命中數不是證據強度。
- 本輪未安裝 Godot/Blender/GUT/FFmpeg/glTF Validator 等任何 provider、未實作 Windforge、未跑 native 3D/GPU/audio/PDQS 60 實機案例。U-T09..U-T19、U-T27..U-T31 等維持 NOT_RUN/HOLD；`AMBP/acceptance/cases.tsv` 的 `PASS_LOCAL_STRUCTURAL_R4` 僅指 AMBP/guard 結構檢查。
- 歷史 `CNPGP-AC-01..19` 只保留為 `LEGACY_ONLY_NOT_R4_BASELINE`，不作為 r4 新藍圖通過證據；產品 `v0.1.0` tag/Release 不改寫。
- AES B5 `GOAL_KEY_CONFLICT` strict same-DB 尚未在 v0.6.0 重跑，僅 local limited receipts；host_authenticity_verified=false、formal_qualification=false、PDQS/human preference/Steam/release 均不宣稱。
