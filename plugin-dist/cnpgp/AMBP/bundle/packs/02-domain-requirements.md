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

## 領域概念

- **CNPGP**：Code-Native Procedural Game Production：代碼與可重建 recipe 為正式資產來源的遊戲生產引擎。
- **LOOP A**：Game Production Loop：設計→AMBP→資產→runtime→多 oracle→玩家旅程→交付。
- **LOOP B**：Engine Evolution Loop：blocker→checkpoint→RCA→candidate→獨立驗收→受控切換→同一 Goal 續跑。
- **CAC**：CNPGP × AES Collaboration And Control 契約；十二條 fail-closed 條款。
- **TEST_ENV_ONLY**：本地結構證據，不是 host attestation、J5、formal qualification 或 public release。
