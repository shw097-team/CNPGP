# HANDOFF — CNPGP AMBP r5（Main-Primary Executable Construction Baseline）

## 一眼看懂

- AMBP：`2026.12.21-r5`；狀態 `MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`；`scope_state=OPEN`。
- Bundle：`AMBP/bundle/bundle.json`，PA Blueprint Compiler `0.4.0`，bundle digest `5869006a377dc216b458322241fc9d7544e7dbf16e532113738beb55df0a3018`。
- Current stack：AES `0.9.0` / AMBP `2026.12.21-r10`；CKRS `0.6.0` tree `6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1`；Compiler `0.4.0`；FDE `0.2.0`。
- 授權：`AMBP/OWNER-AUTHORIZATION-2026-12-21-AMBP-R5.md`；Owner 已授權 r5 升格主用可執行施工與推送，但**不**授權新產品 tag/Release、Steam/store、付費、license 變更、formal qualification 或 J5。
- 歷史：r4 archive 完整保留（digest `e7494047…814e`）；`v0.1.0`／`v0.2.0` tags／assets 不動。

## 已交付（07個核心）

1. `AMBP/sources.json`：R01–R44（新增 R33–R44）、26 turns、8 attachments、64 compiler cases、35-task DAG；r4 前 32 條需求／52 cases／24 DAG 原樣保留。
2. 真 Compiler 0.4.0 bundle：四 PACK＋DAG＋discovery；sources→PACK→DAG→digest 雙向可溯源。
3. OIRP：18 atoms（15 r4＋3 r5）、R22–R44 覆蓋、CR-01..CR-31；原 Owner 問句未升格。
4. Current Truth：`AMBP/current/current-status.json/.tsv`＋100 lifecycle、33 U-T、60 PDQS、15 HG 現行 overlay；歷史 baseline immutable。
5. r5 structural contracts/guard：`AMBP/r5/contracts/*.json`、`scripts/ambp_r5_guard.py`；覆蓋 Current Truth、QA semantics、RCA、per-WP control、SBB/tool anti-downgrade、offscreen render、dual-art、unattended loop、governance budget。
6. 驗證：`scripts/verify_ambp_upgrade.py`、`tests/test_ambp_upgrade.py`、`tests/test_ambp_r5_guard.py`；archive／current 交叉比對；`evidence/ambp-upgrade-r5/`。
7. 工具/流程：`AMBP/r5/tool-coverage.json`（346 matrix rows、267 names、12 Selected、255 Named、0 Qualified、0 Active；16 local tool receipts：15 verified-local + 1 gated-off）；`AMBP/r5/stack-binding.json`；AES doctor/AES-CKRS version receipts。

## 目前不成立的宣稱（保持 HOLD）

- PDQS `LOCAL_QA_VERIFIED` / `HG15 PASS`：**HOLD_SEMANTIC_CHAIN**；receipt 的 55 PASS 與 domain 60 `NOT_RUN` 矛盾；85.27 僅 review arm 算術。
- tutorial RCA：**B0 game-local**，自然首次觀察 **UNVERIFIED**；不是 B3 共用引擎 Loop B。
- AES 全棧 E2E：歷史只有 AES 0.6.0/r7、M1、L01 ticket；r5 綁 0.9.0/r10 是 current baseline，per-WP E2E 須另案 executed。
- 背景 render／雙美術／完整 Windforge 核心循環：**NOT_RUN_TARGET**；headless draw0 與離線 Blender PNG 不可冒充 rendered gameplay。
- protected CI／ruleset／required check 未改（Owner ruling）；J5/host/Steam/license 為 optional/nonblocking，不是已完成。

## 新 session 起手（全部背景）

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "$PWD\src"
python -B scripts\verify_ambp_upgrade.py --out evidence\ambp-upgrade-r5\verification.json
python -B scripts\ambp_r5_guard.py
python -B -m pytest -q -rs -p no:cacheprovider
node --test games\spectrum-harbor\tests\logic.test.mjs
node --test games\neon-tactics\tests\sim.test.mjs
python -B scripts\verify_fullstack.py --out evidence\ambp-upgrade-r5\fullstack-verification.json
python -B scripts\verify_release.py --out evidence\ambp-upgrade-r5\release-verification.json
```

## 後續施工入口

1. 讀 `AMBP/current/current-status.json` 與 `AMBP/r5/semantic-audit.json`；不得用 r4 `AMBP/upgrade/*` 直接當 present status。
2. 依 `AMBP/r5/requirement-coverage.tsv` 與 `AMBP/bundle/dag.tsv` 開新授權 Goal/PlanRevision；每個 WP 先 AcquisitionDecision＋AES ticket/grant，前先 verify-grant。
3. P0 先修 QA semantic chain：builder/guard/verifier 由 Main 在授權 scope 修改，現況 receipt 必須先 fail-closed；重生成 coherent receipts 後才可再評 PDQS。
4. P1 背景離屏 render harness（不開前景、不送實體輸入）→ 雙美術 MVP/Golden → Windforge 完整核心循環；每步用同一 build digest 與 fresh review。
5. 任何 scope/rights/成本/外部/不可逆變更以 `AMBP/r5/owner-decision-request.json` 通知 Owner；缺回覆默認 HOLD，不無限重試。

## 回滾與不可越線

- r4：`AMBP/archive/bundle-2026.12.21-r4/`、`source-...r4.json`、`r4-metadata-2026.12.21/`；不可修改 archive 以迎合新 current。
- 不改 AES/CKRS/PA upstream；不用移動中的 AES `main` source 冒充 0.9.0；需用 `v0.9.0` 固定 tag snapshot。
- 不改 `v0.1.0`／`v0.2.0` tag/Release/assets；不創建新 tag/release；不建立第二 scheduler/task store/DB。
