# CNPGP Master Blueprint（工程候選 r1）

## 1. 定位

CNPGP 是 game-neutral、code-native 的外部 domain engine，受 AES 單一控制面治理。它把 GDD/意圖編譯成工程義務與 AAF-CN recipe，經 runtime 執行、Observatory 取證、多 Oracle 驗收，並以受管 LOOP B 改善可重用能力。它不建立第二 scheduler、task store 或第二 canonical writer。

## 2. 本輪真實範圍

- 引擎：Python 3.11+ stdlib，`python -m cnpgp`；例：preflight、asset generate/verify、triage、checkpoint、evolve、experience、evidence、package。
- R1：`games/spectrum-harbor/` 完整 2D puzzle DEMO（五關、教學、undo/reset、勝負、存檔、設定、原創視聽）。
- R2：`games/neon-tactics/` 原創異質 2.5D tactical autobattler；只作 game-neutral core 的泛用性驗證，不含任何特定遊戲 IP、規則或素材。
- 真 AES CLI 記錄 goal、plan、activation、round、effect、UNKNOWN reconcile、manifest；host attestation 不偽造。
- 真 Edge CDP 操作與截圖；硬體/人評/正式資格未取得者明列限制。

## 3. 領域到四 PACK 追溯

| 領域 | 主要義務 | 主要落點 | PACK |
|---|---|---|---|
| A00 Authority | 來源 manifest、授權、缺件/衝突 | AMBP/sources、research report | 01 |
| A01 Intent | active/rejected/missing/conflict/delegation | intent-ledger.tsv | 01 |
| A02 Product | 受眾、平台、scope/非目標、候選成熟度 | README、profiles | 01 |
| A03 GDD | 兩款遊戲各自完整 profile；核心只放通用契約 | games profiles | 02 |
| A04 Gameplay | 合法/非法操作、狀態、勝負、復原 | R1/R2 JS modules + tests | 02 |
| A05 Content | 五關、三小隊/決策/三區段內容 | games data + recipes | 02 |
| A06 AI/Sim | R2 seeded autobattle、PRNG、士氣 | `games/neon-tactics/src/sim.js` | 02 |
| A07 Experience | 入口、教學、控制、可及性、設定 | HTML/CSS/JS UI | 02 |
| A08 Art/Audio | 原創 palettes、程序化 SVG/聲景 | generators + assets + audio | 02 |
| A09 Asset | recipe/seed/license/cache/atomic | `cnpgp.assets`, `generators/` | 03 |
| A10 Tech | 本地靜態伺服器、無 runtime WAN/LLM | games + server script | 03 |
| A11 Quality | 視覺、音訊、效能、可及性 rubric | verification/QUALITY.md | 02/04 |
| A12 Verification | exact-set、F/NL/G、negative、tamper | verification/, tests/ | 04 |
| A13 Implementation | 12 WP、DAG、grant/revision | PLAN/TASKS/AES ledger | 04 |
| A14 Release | wheel/zip、save schema、rollback、rights | dist/, docs/ | 04 |
| A15 Evidence/Evolution | raw、experience、RCA、holdout | evidence/, experience/ | 04 |

## 4. 十道 Gate（實際結果見 verification/ACCEPTANCE.md）

- G00 admission：formal HOLD（host attestation/J5/provider formal lock）；local candidate 真實 preflight 可另記。
- G01 intent/AMBP：真 compiler bundle 可讀；泛用 scope OPEN 且 A00–A15 逐項映射；specific game 規則不得進 core。
- G02 AAF：本地 generator/recipe/cache/determinism/negative 可測。
- G03 observation：真 build + Edge 截圖/state/trace 可測；無 GPU 特定預算不宣稱。
- G04 runtime：gameplay/state/negative/save 可測；兩遊戲皆原創且共用同一 core。
- G05 sensory/perf：本地 rubric 自檢 + 截圖/音訊事件/performance raw；非獨立人評。
- G06 journey：真瀏覽器輸入完整 loop；非真玩家盲評。
- G07 assurance：本機 exact-set/raw/manifest；非獨立 protected verifier。
- G08 evolution：自然 B3 resume/rollback binding 已在 hardening 任務 observation→RCA→rejected candidates→rollback→fix→resumed；local holdout regression gate 可測；獨立 unseen-game holdout 與 GLOBAL promotion 仍 HOLD。
- G09 supply/release：local package/SBOM/secret scan；GitHub candidate repo，非公開發布。

## 5. 不可違反

任何 mutation 不得改 Oracle/holdout 讓候選自過；所有 evidence 保留失敗；版本切換 whole-bundle；public release 需另行 Owner grant。

