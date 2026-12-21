# PACK02 · 領域與需求索引（CNPGP-E2E-DOGFOOD）

本檔只索引唯一 OpenSpec delta；不另立行為規格。

- CNPGP-R01 — CAC-01..12 身分、啟用、權威、發現、藍圖、執行、研究、保證、證據、演化、Provider、交付全部有可反例的實際契約。
- CNPGP-R02 — AES 為唯一控制面，不得另造 scheduler、task store、第二 canonical writer；CNPGP 狀態只引用 AES。
- CNPGP-R03 — GDD/AMBP 以真 PA-ASES Compiler 產生四 PACK 與 digest；來源、缺件、衝突、撤回需求均保存並可追溯 A00-A15。
- CNPGP-R04 — 引擎核心 game-neutral；同一 core digest 支援至少兩款異質原創遊戲。
- CNPGP-R05 — AAF-CN recipe/seed/generator/license/cache digest/atomic rebuild 與畸形輸入拒絕；禁止未核准外部資產。
- CNPGP-R06 — Blocker B0-B6 路由與穩定 failure signature；只有 B2/B3 有授權與因果證據可進入引擎 evolution。
- CNPGP-R07 — Durable checkpoint 保存 goal/plan/game/save/lock/seed/round/effects 等不可變參照；tamper 必拒絕。
- CNPGP-R08 — E01-E12 狀態機、RCA 排他鑑別、candidate 隔離、獨立 exact-set regression/holdout、admission 範圍與 TTL。
- CNPGP-R09 — whole-bundle CAS pointer + journal + effect reconcile；任何 crash 邊界不得產生混合版本；rollback 可讀回。
- CNPGP-R10 — Resume 保留同一 goal_key、單調 counters、fresh grant、原 blocked task；Unknown 不重送。
- CNPGP-R11 — Verified Experience 生命週期保留失敗/成功、適用域、禁忌、版本、核准與撤銷；未核准不入檢索。
- CNPGP-R12 — evidence bundle 使用相對路徑、SHA-256、producer/scope，exact-set 拒絕缺案、重複、skip、stale、foreign、tamper。
- CNPGP-R13 — R1 原創 2D puzzle 必須有完整入口、教學、可逆操作、五關、勝負、重試、進度、設定、原創視聽。
- CNPGP-R14 — 第二款 reference game 為與 R1 異質的原創 2.5D tactical autobattler；只作泛用性驗證，不引用或模仿特定遊戲。
- CNPGP-R15 — 真瀏覽器使用實際指標/鍵盤輸入完成玩家旅程，保存截圖、console/error、state 與性能 raw。
- CNPGP-R16 — AES 真 CLI 執行 goal/plan/round/grant/effect；保存 grants、UNKNOWN→reconcile、stale deny 與 manifest。
- CNPGP-R17 — F01-F12 與 NL01-NL15 對照；G00-G09 實際 disposition，不得把未跑寫成 PASS。
- CNPGP-R18 — 自然 B2/B3 若未觀察到，明列 NATURAL_DOGFOOD_NOT_OBSERVED；fixture 只證控制，且核心不得含單一遊戲規則。
- CNPGP-R19 — 供應鏈：SBOM、license pending、secret scan 0、無秘密入 repo；公開發布另需 Owner 核准。
- CNPGP-R20 — 交付含 installable candidate、rollback、manifest、完整原始證據與 shw097-team/CNPGP remote readback。
- CNPGP-R21 — Resume 必須把完整 checkpoint_digest、old_bundle、checkpoint_ref 綁回 applied switch journal；拒絕重算 digest 的偽造 ID、負 counter、resume_id 路徑逃逸；GLOBAL admission 必須有無 hard regression 的 holdout evaluation。
- CNPGP-R22 — AES 最新 pin versioned compatibility：AES 0.6.0/AMBP r7、Compiler 0.3.5、FDE 0.1.1、CKRS 0.5.1；strict same-DB 相容需以正向/跨 mission 負向/restart 重跑，舊 0.5.0/r6 只作 local legacy cohort，不得以版本字串冒充。
- CNPGP-R23 — OIRP 原意原子、來源 locator/hash、owner role 與 Grill Me×OIRP / delegated design decision trace；缺失、衝突、未授權不可逆偏好 fail-closed，AI 建議不得升格為 Owner 明示。
- CNPGP-R24 — 每個遊戲生產 work package 先取得 CKRS+SBB reuse-first acquisition decision（Reuse/Adapt/Build Delta/Defer/Reject），分開 maturity Stage0-3 與 Named→Selected→Qualified→Active；缺授權、准入或 grant 不得執行。
- CNPGP-R25 — 新增 Godot Hybrid 3D profile 與 CNPGP adapter/薄契約為 Selected_NOT_QUALIFIED；保留既有 Web Profile、Canvas 及兩款原創參考遊戲，不強迫遷移、不重寫 game-neutral core，host/工具不相容時隔離回退。
- CNPGP-R26 — 雙核心美術採用原創 Stylized Illustrative Hybrid 2D/3D profile 與 AAF-CN 3D recipe/UV/rig/LOD/collision/provenance；AD-VQA 七層 quality review 分開技術量測、風格/美感、場景整合與 fresh review，像素相似度不得冒充美感或人評。
- CNPGP-R27 — 100 個生命週期項目逐項映射 domain、Gate、artifact 與單一責任人；不得空白，NOT_APPLICABLE 需凍結理由與獨立認可；設計覆蓋率不得冒充實測 PASS。
- CNPGP-R28 — PDQS 60 criteria + 15 Hard Gates：整體>=85、各域>=75、Q02/Q03/Q04/Q06>=80、全部適用 HG PASS、無重大未解 gap、same-build evidence、兩獨立 review 取 conservative decision；缺/重複/未授權 N/A 拒絕，且不得稱 Valve 官方標準或人類偏好證明。
- CNPGP-R29 — Provider qualification lock 必含實際 release/version/digest/origin/license/schemaDigest/smoke/rollback/expiry/TTL；zero hash、目錄字串、布林自簽或缺 lock 拒絕；OSV/SPDX/REUSE/CycloneDX/SLSA 經 AES 共用，不重複治理。
- CNPGP-R30 — 原創 E2E 施工樣本 Windforge Expedition 需有原生 vertical slice 與真 journey、3D camera/GPU/frame time/input latency/audio sync/performance/store kit 證據；headless 只證功能，未取得 GPU/音訊/目標硬體/獨立驗收即 HOLD/NOT_RUN。
- CNPGP-R31 — 本條為 R06/R08/R18/R21 的整合延伸，不新增重複 gate/oracle/scheduler：LOOP B 僅接受可重現 B2/B3 並以排他 RCA、protected Oracle、exact regression、獨立 unseen-game holdout、journal/CAS/fresh-grant 續跑與 rollback；自然 game incident、fixture、自硬化分欄，未觀察記 NOT_OBSERVED，GLOBAL 缺 holdout 必拒。
- CNPGP-R32 — 正式 gate 需 fresh 獨立 verifier、protected exact-set、受保護 required check 與 provenance/rights；AES P8 OIRP/AIKD/SBB/CEE/RCA/CI runtime 未落地前僅 Stage0/1 advisory/shadow；AES B5/P8/CI/rights/release 由原權面，CNPGP 不製造第二控制面或自簽 formal。

## 領域概念

- **CNPGP**：Code-Native Procedural Game Production：代碼與可重建 recipe 為正式資產來源的遊戲生產引擎。
- **LOOP A**：Game Production Loop：設計→AMBP→資產→runtime→多 oracle→玩家旅程→交付。
- **LOOP B**：Engine Evolution Loop：blocker→checkpoint→RCA→candidate→獨立驗收→受控切換→同一 Goal 續跑。
- **CAC**：CNPGP × AES Collaboration And Control 契約；十二條 fail-closed 條款。
- **TEST_ENV_ONLY**：本地結構證據，不是 host attestation、J5、formal qualification 或 public release。
- **OIRP**：Owner Intent Reconstruction & Preservation；來源→原子→裁決→接受規格；AI 建議不得升為 Owner 明示。
- **SBB**：Search Before Build；reuse-first acquisition decision 與 Named→Selected→Qualified→Active 技術狀態，PLANNED runtime。
- **AD-VQA**：Art Direction & Visual Quality Assurance；L0 原意/參考到 L6 fresh review 的七層責任分類，不是七個 agent。
- **PDQS**：Professional Demo Quality Specification；12 域 60 criteria + 15 Hard Gates 的 CNPGP 內部候選品質協議。
- **AAF-CN**：Agent Asset Factory — Code-Native；recipe/seed/provider/rights/cache/atomic rebuild 與可追溯輸出的資產工廠契約。
- **Painted Frontier**：CNPGP 原創固定視角手繪混合 3D profile；只取技術方向，不複製 DuneCrawl 資產、世界觀或 UI。
- **Inked Myth**：CNPGP 原創高對比/動態骨架與 VFX 美術 profile；只取 Hades 類風格語法，不複製其表達。
- **Windforge Expedition**：候選《風爐遠征》原創 E2E 施工樣本；本輪只完成 profile/藍圖/契約，不宣稱遊戲已實作或驗收。
- **Provider Qualification**：實際 version/commit/digest/origin/license/schemaDigest/smoke/rollback/expiry/TTL 證據通過後方可 Qualified/Active。
