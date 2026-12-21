# AMBP r5 升級筆記：RCA → 修補 → 驗證

本檔是 r4 → r5 的工程變更索引。正式施工契約以 `AMBP/MASTER-BLUEPRINT.md`、`AMBP/sources.json`、`AMBP/bundle/`、`AMBP/current/` 與 `evidence/ambp-upgrade-r5/` 為準。

## 1. 變更摘要

| 領域 | r4 gap（前輪 RCA） | r5 修補 |
|---|---|---|
| 狀態 | baseline 與後續 receipts 無統一 current | `AMBP/current/` 衍生 overlay：100/33/60/15 exact-set，baseline immutable，claim ceiling 明列 |
| PDQS | receipt PASS 與 domain NOT_RUN 矛盾 | `semantic-audit.json` 記 55/15 mismatch；current 全部 `HOLD_SEMANTIC_CHAIN`；guard 拒絕 PASS↔NOT_RUN；85.27 只算 review arithmetic |
| RCA | tutorial fix 被當 B3 | guard 以 changed_paths＋control chain 分 B0/B2/B3；自然觀察缺 raw 為 UNVERIFIED |
| AES 控制 | L01 umbrella ticket，L02–L10 無票；AES 0.6/r7 | `stack-binding` current AES 0.9.0/r10；r4 與中途 pin 保留歷史；per-WP contract 明定 mutation 前 verify-grant，不再借 umbrella ticket |
| SBB／工具 | schema only；no acquisition decisions | 新增 acquisition gate contract、346/267 coverage、Selected/Installed/Qualified/Active anti-downgrade、TRC/RCC/JIT 保留 |
| Render／美術／玩法 | headless draw0；雙美術/完整 loop 不足 | 新 R38–R40＋schemas/guard；背景離屏 GPU capture、雙 profile/Golden/逐 frame AD-VQA、windforge 完整 core loop 列為 target construction |
| 無人值守/治理 | 無 no-progress/loop cap 機器化 | `unattended-policy.json`、`governance-budget.json` 與 guard；缺權/UNKNOWN/no-progress HOLD，不自動發布 |
| Stack drift | r4 AES 0.6/r7 vs 中途 0.7/r8、0.8/r9 | 依後續 Owner 明示，r5 current 升綁 0.9.0/r10（固定 `v0.9.0` tag snapshot）；舊版與中途讀回不冒充 current |

## 2. 未改寫

- `AMBP/archive/bundle-2026.12.21-r3/`、`bundle-2026.12.21-r4/`、`sources-...r3/r4.json`、`r4-metadata-2026.12.21/`。
- root `AMBP/upgrade/*` 歷史 baseline（100/33/60/15/346）與 `AMBP/acceptance/cases.tsv` 舊 52 rows（已複製到 r5 ledger 的歷史列中）。
- `v0.1.0`／`v0.2.0` tags／Release/assets。
- AES/CKRS/PA upstream（工作區 AES 0.9.0/r10 依後續 Owner 明示列為 current binding；歷史 tags／bytes 不改寫，亦不修改 upstream）。

## 3. 破壞性／負向測試

以 `tests/test_ambp_upgrade.py` 與 `tests/test_ambp_r5_guard.py` 覆蓋：bundle tamper、archive tamper、historical tsv 改寫、OIRP orphan/quote、current HOLD→PASS、stale stack/old CKRS tree、provider overclaim/zero digest、acceptance fake evidence/formal claim、QA semantic mismatch、game-local B2/B3、scope/expired/replay/denied per-WP, Selected-as-Qualified/latest/zero digest, foreground/physical/draw0/offline preview render, dual-art missing layer, auto-publish/new scheduler/formal overclaim。

## 4. 實作前仍需

1. 以 r5 current stack 開新 Goal/PlanRevision 與 per-WP AES grants；先修 PDQS execution/reviewer evidence chain（r5 只是揭露並禁止假 PASS，沒有為使用者重建 60 條證據）。
2. 背景離屏 render harness 可行性 probe；若宿主不能合規離屏 GPU，保留 `BLOCKED_UNATTENDED_GPU_CAPTURE`。
3. 雙美術與 Windforge 核心循環實作按 R38–R40 施工；不改舊兩款 Web 遊戲。
4. license/Steam/external/J5 仍非阻斷；只有 scope 真變更才請 Owner 決策。
