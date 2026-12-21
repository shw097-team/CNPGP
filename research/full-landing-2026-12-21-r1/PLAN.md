# CNPGP × AES 全域設計原意全量落地 — LOOP Plan

> **狀態：** `CNPGP_FULL_LANDING_VERIFIED_LOCAL`（JIT / HARNESS / LOOP / 動態 DAG 已完成；F00–F11 全部 PASS_LOCAL，remote readback 見 `evidence/full-landing-2026-12-21/remote-readback.json`）  
> **Goal：** 以 AES 全棧 `0.9.0 / AMBP r10`、CKRS `0.6.0`、PA Blueprint Compiler `0.4.0`、FDE Stack `0.2.0` 與原生多子代理，把 `CNPGP AMBP`、`CNPGP × AES_全域升級藍圖` 及全部相關設計原意完整落成可執行 CNPGP。  
> **Baseline：** `a67c564d484ade49830ead10b7f8fe1f711d43b2`（main）；r5 bundle `5869006a377dc216b458322241fc9d7544e7dbf16e532113738beb55df0a3018`。  
> **授權：** 本輪 Owner 明示全量施工、升級、擴充，使用指定本機 GitHub 憑證安全推送 `shw097-team/CNPGP`。  
> **唯一 writer：** Main；子代理只讀分析或於 Main 指派的 disjoint scope 工作；不新增第二 scheduler/task store/DB/第四 plugin。  
> **證據上限：** 所有本地驗證只能宣稱 `TEST_ENV_ONLY_LOCAL_STRUCTURAL`／對應 local runtime receipt；不冒充 host attestation、J5、formal qualification 或未經授權的新產品 release。

## 1. 完成定義

1. 將 `CNPGP × AES_全域升級藍圖`、`CNPGP_升級_討論`、r5 AMBP、前輪 RCA/研究與《CNPGP v0.2.0 全域升級落地鑑定報告》逐項抽取為可追蹤 requirement／acceptance／DAG，無 orphan。
2. AMBP 升版並由真 PA-ASES Compiler `0.4.0` 重編；r4/r5 歷史 bytes 與 `v0.1.0`／`v0.2.0` tags/Release/assets 保持 immutable。
3. 缺少的 runtime 能力不再停留文件：SBB/provider 決策與准入、per-WP AES 授權控制、有界自主／no-progress/HOLD 對帳、QA evidence semantics、RCA/Loop B 分類均具真實可執行實作與破壞性測試。
4. PDQS 60／HG15／AD-VQA、背景離屏真實 render capture、雙核心美術（Painted Frontier × Inked Myth）、Windforge 完整核心循環、per-WP AES E2E 等全部落成並以同一 build digest 留下 raw／exit／digest／receipt；完成後 current status 不得留下 `HOLD`、`PLANNED`、`NOT_RUN_TARGET` 或候選 runtime 作為本輪目標未完成項。
5. 全量回歸：pytest、Node、Godot/GUT、工具鏈／全棧／release verifiers、secret scan、delivery manifest、doc/version/digest drift 全綠；commit、安全 push、remote readback 與乾淨 worktree。

## 2. JIT / Harness / LOOP 邊界

- **JIT orchestration：** 每次先讀 current truth 與依賴；只有 READY 且 write scope 不衝突的節點可 materialize；來源／契約／build 變更使下游證據 stale，必須重跑下游。
- **HARNESS：** 只用既有 AES/CKRS/PA CLI、Python/pytest、Node、Godot/GUT、Blender/glTF、Git 與本 repo verifiers；所有命令保存 cwd、argv、exit、stdout/stderr／digest 到 `research/full-landing-2026-12-21-r1/evidence/` 與 repo evidence。
- **LOOP：** `研究/抽取 → 施工 → 實跑/檢測 → 破壞性缺漏/漂移/RCA → 最小修補 → 同 Oracle 回歸 → 驗收`；同根因最多 2 策略、全層迭代最多 5；UNKNOWN 先 reconcile 不盲重送。
- **動態 DAG：** 節點依賴寫在下表；若抽取出新缺口，追加節點與 acceptance，不手改歷史 bundle／receipt。
- **多子代理：** 並行執行獨立、唯讀研究／審查（藍圖抽取、QA semantic/RCA、render/art/Godot 能力、工具鏈/SBB/AES 控制面）；Main 唯一寫 canonical files。

## 3. 動態 DAG（初始）

| ID | 依賴 | 工作包 | 主要寫入範圍 | 退出條件 |
|---|---|---|---|---|
| F00 | — | Goal/Plan/TASKS、AES stack binding、baseline guard | `research/full-landing-2026-12-21-r1/` | goal/plan/tasks 可讀；stack/doctor/immutable tags 確認 |
| F01 | F00 | 全量來源抽取與差距矩陣：藍圖／討論／v0.2.0 鑑定／r5 AMBP／前輪研究 | `research/full-landing-2026-12-21-r1/analysis/` | 每項 requirement 有來源、原意、現況、缺口、acceptor、對應 task |
| F02 | F01 | AMBP 完整升級（r6+）與真 Compiler 編譯 | `AMBP/`（additive/current） | 真 compiler bundle／OIRP／sources／coverage／verifier 全綠；歷史不改寫 |
| F03 | F01,F02 | 核心 runtime：SBB／provider 准入、per-WP AES grant、自主 loop guard、QA evidence semantics、RCA 控制 | `src/`, `contracts/`, `scripts/`, `tests/` | 正負測試、tamper／stale／replay／deny，真 CLI receipt |
| F04 | F01,F02 | Windforge 完整核心循環（探索／採集／修補／戰鬥／Boss／撤返重試／save-load） | `games/windforge-expedition/`, `generators/`, `scripts/`, `tests/` | 可駕駛完整 journey＋30+ prereg cases＋same-build raw |
| F05 | F01,F02 | 背景-only 真實 rendered capture harness（無前景窗／無實體輸入、draw_calls>0） | `scripts/`, `games/`, `evidence/`, `tests/` | 實際 frame/audio/timing/process audit 與 hash；tamper/foreground/dummy 負測 |
| F06 | F02,F04,F05 | 雙核心美術 Painted Frontier × Inked Myth、Golden Art Library、逐層逐 frame AD-VQA | `games/`, `generators/`, `evidence/`, `verification/` | 兩 profile 可切換；真實 rendered frames；Golden/Reference/anti-ref/rights；L0–L6 receipts |
| F07 | F02,F03 | 工具鏈／SBB runtime／AES 0.9 control-plane 全量落地與真实 per-WP E2E | `stack/`, `profiles/`, `contracts/`, `scripts/`, `evidence/` | 每個 WP 有 ticket/lease/grant/verify-grant/effect/result；負測 DENY 零 mutation |
| F08 | F03,F04,F05,F06,F07 | 全量 QA 重建：PDQS 60／HG15／AD-VQA／reviewer arms／raw execution 對齊 | `evidence/windforge/`, `verification/`, `AMBP/current/`, `AMBP/r6/` | 無語義矛盾；每條 verdict 有真實 current execution/raw；fresh independent review；85.27 只作實算 |
| F09 | F02–F08 | 破壞性缺漏／漂移／覆蓋度／防降級／整合一體回歸 | `tests/`, `scripts/`, `evidence/`, `research/` | 所有負向 mutation 必紅；真實 verifiers、pytest、Node、Godot/GUT 全綠 |
| F10 | F09 | 交付：build_dist／manifest／release verifier／secret scan／docs／handoff | `dist/`, `plugin-dist/`, `DELIVERY-MANIFEST.json`, docs | 交付物 digest 一致；secret scan 0；worktree clean |
| F11 | F10 | commit／安全 push／remote readback／goal complete | git metadata、`research/.../evidence/` | remote main == HEAD；tags unchanged；readback 保存 |

## 4. 每節點必須留下的證據

`command.json`（cwd/argv/exit/digest）、stdout/stderr（或可定位 log）、輸入／輸出 digest、對應 acceptance case IDs、RCA（若 FAIL）、修補 diff、回歸結果。不得以文件、摘要、截圖或 mock 冒充 runtime receipt。

## 5. 完成狀態字串（最後才更新）

`CNPGP_FULL_LANDING_LOOP_ACTIVE` → 全部 F00–F11 PASS 且 current truth 無本輪未完成 HOLD 後，升級為 `CNPGP_FULL_LANDING_VERIFIED_LOCAL`。

**已達成：** `CNPGP_FULL_LANDING_VERIFIED_LOCAL`；`evidence/full-landing-2026-12-21/verification.json` 中 `ok=true`、`errors=[]`，`AMBP/current/current-status.json` 中 `remaining_holds=[]`。本地驗證範圍維持 `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`；外部平台、host/J5/formal、人類偏好、OSS 授權與 protected CI 屬於 Owner 明示外部邊界，未冒充完成。
