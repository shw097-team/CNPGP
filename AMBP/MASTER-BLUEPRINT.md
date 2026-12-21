# CNPGP Master Blueprint（AMBP r4 · Main-Primary Construction Baseline）

> **狀態：** `MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`  
> **Revision：** `2026.12.21-r4`（前版 `2026.12.21-r3` 封存在 `AMBP/archive/`）  
> **Bundle：** `AMBP/bundle/bundle.json`，真 PA-ASES Blueprint Compiler 0.3.5 產生，`scope_state=OPEN`，`bundle_digest=e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e`  
> **證據上限：** `TEST_ENV_ONLY_LOCAL_STRUCTURAL`；不是 host attestation、PA-ASES J5、formal qualification、人類偏好或新產品 release。  
> **Owner 授權：** 本次用戶明示委託將「研究→比對→修補→自檢→破壞性測試→回歸→驗收」後的新版 AMBP 升格為主用、可執行施工；此授權不等於公開發布新版本、安裝外部工具、付費、上架 Steam 或改寫歷史 `v0.1.0`。

## 1. 定位與不變量

CNPGP 是 game-neutral、code-native 的外部遊戲領域生產層，由 AES 唯一控制面治理；AES-CKRS 是唯一研究專責；PA-ASES 是規格編譯、SBB、施工、Assure、Deliver 責任面。CNPGP 不建立第二 scheduler、task store、第二 canonical writer、第二 manifest／exact-set 控制面，也不把任何單一遊戲規則寫入 core。

- **單一責任 Owner：** Main 是唯一 canonical writer 與全系統問責 Owner；子代理僅唯讀研究/審查；AES/PA/CKRS 保留其原權面。
- **作者權威：** R22–R32 進入 r4 的權威是「本次用戶明示委託＋主藍圖作為主參考」，不是把 8 個歷史 Owner 研究問句或 AI Response 偷升為 Owner 明示；原問句仍保留，見 `AMBP/OIRP-ATOMS.jsonl`、`AMBP/OIRP-COVERAGE.json`。
- **保留既有產品：** CNPGP `0.1.0`、`v0.1.0` tag/Release、`games/spectrum-harbor`、`games/neon-tactics` 及既有 local evidence 不改寫；本輪新增的是 AMBP/契約/guard/驗證施工基線。
- **不提前宣稱：** 工具清冊不等於安裝；Selected 不等於 Qualified/Active；PDQS 不等於 Valve 官方標準或玩家喜歡；本地結構檢查不等於 formal gate。

## 2. 權威堆疊與來源

1. 本次用戶明示委託（2026-12-21 AMBP r4：升級、自檢、破壞性缺漏測試、主用＋可執行施工、推送 repo）。
2. 授權來源 `source/CNPGP x AES_全域升級藍圖.md`（177,259 bytes，SHA-256 `d89dc70643898de5837fd3d785fcdf3bf482bff61b09e40244504bb36195f837`）及 `source/CNPGP_升級_討論.md`（501,868 bytes，SHA-256 `70fa2f527cb7676d61145dce0a0c33b6a2232b8a85846c8c76e11812e9719189`）；來源 hashes/size 見 `AMBP/upgrade/source-manifest.json` 與 `AMBP/sources.json`。
3. 既有 AMBP R01–R21、CAC-01..12、A00–A15、G00–G09、F/NL/T 與既有 `AC-01..19` 只作歷史／legacy 證據，不滾動宣稱新 r4 義務已通過。
4. 實際掛載工具 pin：AES `0.6.0` / AMBP `2026.12.21-r7`、PA Blueprint Compiler `0.3.5`、FDE Stack `0.1.1`、CKRS `0.5.1`（tree `dd09fa9781ac95799029e62146067bb0e8102e2dee8d8f1c565732ac5446c204`）。舊 AES `0.5.0/r6`、Compiler `0.3.4` 僅保留 compatible local cohort，不當正式承載面。
5. 主藍圖 M1/M2/M3 所指歷史手稿、舊 ZIP/raw receipts、N3–N5 原文沒有在本輪補掛；保留 CR-01/CR-18，不推測內容。已掛載來源足以編譯 r4；CR-01 等仍為 formal semantic closure HOLD。

## 3. 原意重建（OIRP）與衝突

- `AMBP/OIRP-ATOMS.jsonl` 有 15 個原子：8 個歷史 Owner prompt 原句摘錄（explicit 僅表示「Owner 確實提出該研究問題/要求」，不等於該回合已選定答案）、4 個 inferred、1 個 conflict、2 個 rejected。
- `OWNER-PROMPT-01/03/05/07` 是研究問句；`OWNER-PROMPT-02/04/06/08` 含明確方法偏好/指令；所有對應 R22–R32 的 r4 採納均由 `OWNER-AMBP-R4-DIRECTIVE` 與主藍圖主參考生效，避免原意升格。
- **CR-22（SBB 粒度）：** 歷史 Owner 要求「每次美術資產先做數輪研究」；主藍圖 §5.3 改為 asset family/variant 共享 decision 與 R0–R3 深研。r4 依本次委託採主藍圖施工投影；SBB 正式 enforcement 前需 Owner 明示確認。
- **CR-23（問句 vs 採納）：** AI Response 與主藍圖 finding 不冒充 Owner 明示；原問句保留。
- **CR-24（R31 去重）：** R31 只是 R06/R08/R18/R21 的整合延伸（第三款 unseen-game holdout、自然 game/fixture 分欄），不新增重複 gate、oracle 或 scheduler。
- 所有 25 個 CR（CR-01..CR-25）保留於 `AMBP/OIRP-CR-OPEN.md`；本輪沒有把外部權面、實測或獨立 reviewer 的缺口自行關閉；CR-25 另列工具表 priority/scope/alias 漂移。

## 4. 需求 R22–R32（r4 additive；不覆寫 R01–R21）

| 需求 | 施工義務（摘要） | 主要落點 | Gate |
|---|---|---|---|
| CNPGP-R22 | AES 0.6.0/r7 + Compiler 0.3.5 + FDE 0.1.1 + CKRS 0.5.1 versioned compatibility；strict same-DB probe/CR-03 HOLD | `contracts/cac/collaboration.json`、`stack/toolchain.lock.json`、`AMBP/machine/machine_summary.json` | G00/G07 |
| CNPGP-R23 | OIRP 原意原子、role/locator/hash、Grill Me×OIRP/AI delegated design；缺/衝突 fail-closed | `AMBP/OIRP-ATOMS.jsonl`、`AMBP/OIRP-COVERAGE.json` | G01 |
| CNPGP-R24 | 每個 work package 先有 CKRS+SBB reuse-first acquisition decision；SBB maturity 與 technology state 分離 | `contracts/domain/acquisition-decision.schema.json`、`contracts/domain/work-package.schema.json`、`stack/provider-registry.json` | G00/G02 |
| CNPGP-R25 | Godot Hybrid 3D profile/adapter 為 `SELECTED_NOT_QUALIFIED`；保留 Web Profile 與兩舊遊戲，不重寫 core | `profiles/production/godot-hybrid-3d.json`、`profiles/toolchain-profiles.json` | G02–G06 |
| CNPGP-R26 | 雙核心原創 Hybrid 美術（Painted Frontier/Inked Myth）＋AAF-CN 3D recipe/UV/rig/LOD/collision＋AD-VQA 七層 | `contracts/domain/ad-vqa-review.schema.json`、`AMBP/upgrade/lifecycle.tsv` | G02/G03/G05 |
| CNPGP-R27 | 100 lifecycle 項目逐項 domain/Gate/artifact 映射；不可空白；設計覆蓋率不等於 PASS | `AMBP/upgrade/lifecycle.tsv`、`AMBP/upgrade/requirement-coverage.tsv` | G01/G07 |
| CNPGP-R28 | PDQS 60 criteria＋15 HG、>=85/域>=75/critical>=80、same-build、fresh 雙 review 保守裁決；非 Valve 官方/非人評 | `AMBP/upgrade/pdqs.tsv`、`AMBP/upgrade/hard-gates.tsv`、`scripts/cnpgp_domain_guard.py` | G05–G07/G09 |
| CNPGP-R29 | Provider qualification lock：exact version/commit/digest/origin/license/schemaDigest/smoke/rollback/expiry/TTL；zero hash/目錄字串/自簽拒絕 | `contracts/domain/provider.schema.json`、`stack/provider-registry.json`、`stack/toolchain.lock.json` | G00/G09 |
| CNPGP-R30 | 原創 Windforge Expedition 真 native journey/3D/GPU/audio/performance/store kit；未取得證據 HOLD/NOT_RUN | `profiles/production/godot-hybrid-3d.json`、`AMBP/upgrade/lifecycle.tsv` | G03–G07/G09 |
| CNPGP-R31 | LOOP B 只接 B2/B3；RCA/holdout/journal/CAS/fresh grant/rollback；自然 game、fixture、自硬化分欄；GLOBAL 缺 holdout 拒 | `contracts/cac/nested-evolution.json`、`verification/AMBP-R4-ACCEPTANCE.md` | G08 |
| CNPGP-R32 | fresh 獨立 verifier、protected exact-set/required checks/provenance/rights；P8 未 ready 只 shadow/advisory，不自簽 formal | `AMBP/machine/checkrun_contract.tsv`、`contracts/cac/collaboration.json` | G07/G09 |

反向追溯：`AMBP/upgrade/requirement-coverage.tsv` 將每條 R22–R32 連到 atom、lifecycle IDs、PDQS 域、U-T cases、實作面、單一 Owner `Main`、目前狀態；無孤兒 atom 或未映需求。

## 5. 架構落點與八 Skills 最小延伸

不重寫 core、不搬離既有 Web。Profile 矩陣見 `profiles/toolchain-profiles.json`：

- **Profile A `core`：** AES/CKRS/PA/Python/Git/JSON Schema/pytest，為共享控制/研究/建置契約。
- **Profile B `godot-hybrid-3d`：** Godot editor + match export templates + Blender/geometry/rig + glTF Validator + GUT + Godot Agent Kit + FFmpeg；`lock_digest=null`、`qualification_receipt=null`、`allow_publication=false` 即 HOLD。
- **Profile C `web-code-native`：** 保留既有 Canvas/Edge、R1/R2 兩款原創遊戲與 local browser evidence；不強迫遷移到 Godot。
- **Profile D `extended-on-demand`：** LimboAI/GLoot/Dialogic/Ink/GameFactory-3A/GeoMeshy/生成式服務等只在特定 capability need 經 SBB、rights、lock、smoke、grant 後啟用。

**Toolchain installation adjudication（2026-12-21 addendum）：** r4 已有選型/狀態分類，但安裝義務先前只隱含在 T-U04 描述。現以 [`TOOLCHAIN-INSTALLATION-ADJUDICATION.md`](TOOLCHAIN-INSTALLATION-ADJUDICATION.md) 與 `AMBP/upgrade/toolchain-installation-adjudication.json/.tsv` 明文裁定：`TG-INSTALL-01` 阻擋 T-U05，必須在 T-U04B 前實際安裝/嘗試 Godot Editor、匹配 Export Templates、Blender、glTF Validator、GUT、Godot Agent Kit、FFmpeg；`TG-INSTALL-02` 阻擋 T-U06（Pillow、Trimesh、Godogen、godogen_assets CR-25 裁定）；`TG-INSTALL-03` 阻擋 T-U09（AES-shared 供應鏈工具可用性）。任何 `INSTALL_REQUIRED`/`INSTALL_ATTEMPT_REQUIRED` 未完成且無具名 blocked 例外，下游 HOLD；不得以 Selected、工具表或 profile 文件冒充已安裝。本裁定不執行實際安裝，也不改寫 source/bundle digest。

八個既有 Skills 的延伸只是領域投影，不建立第九控制器：`cnpgp`（CAC-11/profile gate）、`cnpgp-game-design`（Grill Me×OIRP/delegated design）、`cnpgp-ambp-domain`（R22–R32/lifecycle/PDQS trace）、`cnpgp-procedural-assets`（3D AAF/rights/GLB）、`cnpgp-game-runtime`（Godot adapter/replay/export）、`cnpgp-experience`（Art Bible/AD-VQA）、`cnpgp-observatory-qa`（PDQS/same-build evidence）、`cnpgp-evolution`（natural game/holdout/experience）。

## 6. 全資產 CKRS×SBB 與 Provider 治理

- 全資產含設計 patterns、玩法/數值、腳本/模組、UI/場景/3D/2D、動畫/VFX/音訊、工具、oracle/case、文案、發布素材、流程、修補、經驗；依 R0（reuse receipt）→ R1（定向外搜）→ R2（discovery→比較→反證）→ R3（引擎/重大架構跨域）分層，不要求每像素三輪或每資產無限深研。
- 每個 work package 必須有有效 acquisition decision ref（Reuse/Adapt/Build Delta/Defer/Reject）；`technology_state`（Named→Selected→Qualified→Active）與 `sbb_maturity`（Stage0..3）分開；Stage3 protected enforcement 未經 AES P8 可只 shadow。
- `AMBP/upgrade/provider-matrix.tsv` 為藍圖附錄 B 抽取：225 個 B.1 工具列、72 個 B.2 舊矩陣列、49 個 B.3 共享補遺列（346 列；267 個正規化唯一 provider 名稱，重複別名不重複安裝）。`stack/provider-registry.json` 中 12 個 Selected、255 個 Named，**0 個新增 Qualified、0 個新增 Active**，全部 `active_allowed=false`、精確 version/digest/license/smoke/rollback 為 `null`。
- 僅既有 local provider 在 `stack/toolchain.lock.json`：`cnpgp-local-engine`（source tree digest、schema tree digest、local smoke summary）與 `edge-cdp-local`（Edge `159.0.4402.72`、實際 binary sha256、browser report digest）為 `LOCAL_TESTED_CANDIDATE`、`formalQualified=false`。Godot/Blender/GUT/FFmpeg 等沒有任何 Qualified/Active 宣稱。
- Provider 無合格 lock/rights/smoke/negative/rollback/TTL 時 fail-closed；P8 未 ready 時 OIRP/SBB/AIKD/CEE/RCA/CI 只作 local structural projection 或 DESCRIPTIVE_ONLY。OSV/SPDX/REUSE/CycloneDX/SLSA 經 AES 共用，不另造 CNPGP 治理 DB。

## 7. 雙核心美術、AD-VQA 與 PDQS 施工契約

- 美術標準命名為 CNPGP 原創 `Stylized Illustrative Hybrid 2D/3D`，不是正式 ISO 名稱；`Painted Frontier`（固定視角手繪混合）與 `Inked Myth`（高對比骨架/動態 VFX）只取公開技術方向，不複製商業遊戲角色、世界觀、關卡、UI、音樂或素材；pixel 保留為可選後端。
- AD-VQA 七層：L0 原意/Reference Pack/Art Bible/原創 Golden；L1 技術（geometry/UV/texture/shader/rig/clip/collision/license）；L2 風格；L3 分項美感/分項 judge；L4 場景/遊戲整合；L5 動態/效能/音訊；L6 fresh review/regression。畫面比較（SSIM/LPIPS/CLIP/DINO）只是輔助，不能當美感或人評。
- PDQS 為 CNPGP 內部候選品質協議，不是 Valve 官方規格、不用訪談/問卷；`AMBP/upgrade/pdqs.tsv` 完整 60 criteria `Q01.1..Q12.5`、`hard-gates.tsv` 完整 15 `HG01..HG15`，目前全部 `NOT_RUN`。權重 8/10/16/12/8/14/7/7/6/7/2/3（合計 100）；候選門檻整體>=85、每域>=75、Q02/Q03/Q04/Q06>=80、所有適用 HG PASS、無重大未解 gap、同 build 證據、fresh 雙 review 保守取低且分歧>10 先查證據。
- `scripts/cnpgp_domain_guard.py` 是標準庫 local structural aux guard（不接受 formal 宣稱，回 `STRUCTURAL_OK_NOT_FORMAL`）：驗 duplicate JSON、relative path/symlink/reparse escape、subject/build/case-set digest、60/HG exact-set、score exact-set/權重/NaN/bool/floor/weighted mean、evidence hash；它不證明 reviewer 真正獨立、證據內容、J5 或 formal release。

## 8. 100 生命週期與施工 DAG

`AMBP/upgrade/lifecycle.tsv` 從主藍圖附錄 A 逐項抽取 D01–D20 / 001–100 的 item、artifact、Gate、source locator；所有 `execution_status=PENDING_IMPLEMENTATION`，不把設計覆蓋率寫成實測 PASS。缺失的審美/趣味與發布外權面維持 HOLD，見 CR-10/14。

施工 DAG（`AMBP/sources.json` / `AMBP/bundle/dag.tsv` 新增；保留 T01–T12 歷史）：`T-U00 → T-U01 → T-U02/T-U03 → T-U04 → T-U05/T-U06 → T-U07 → T-U08 → T-U09/T-U10 → T-U11`。其中 T-U04 明分 **T-U04A**（profile/registry/installation adjudication，已完成）與 **T-U04B**（`TG-INSTALL-01` 實際安裝/嘗試與 smoke，尚未執行並阻擋 T-U05）；`TG-INSTALL-02` 阻擋 T-U06、`TG-INSTALL-03` 阻擋 T-U09。T-U00–T-U04A 的 AMBP/契約/profile/registry/guard/驗證工作在本輪交付；T-U05–T-U11 的 Godot adapter、3D 資產、Windforge、native GPU/音訊/PDQS、delivery、holdout 與 protected CI 是**已排定但尚未實作/NOT_RUN**的後續施工。

後續施工入口：

1. `T-U04B / TG-INSTALL-01`：依 [`TOOLCHAIN-INSTALLATION-ADJUDICATION.md`](TOOLCHAIN-INSTALLATION-ADJUDICATION.md) 在獨立 tool dir/venv 下載 staged provider，核 official release/bytes/license/checksum；Godot 與 export templates 版本匹配；實際安裝/嘗試 7 個必需工具，填入 `lock_digest`/`qualification_receipt` 並跑 positive/negative smoke；失敗必須留 `BLOCKED_INSTALL` 例外或回舊 profile，不得默默略過而直接進入 T-U05。
2. `T-U05/T-U06`：Godot adapter + Blender GLB/UV/rig/LOD/collision + AAF provenance；不修改舊兩款 Web 遊戲，先 graybox 核心 loop。
3. `T-U07`：原創 `Windforge Expedition` vertical slice（1 玩家角色、2 敵人、1 boss/終章、2–3 升級、完整 start/tutorial/death/retry/save/end），先 slice 合格再批量內容。
4. `T-U08`：PDQS 60/HG 15、AD-VQA、real GPU/audio/perf/input journey 與 fresh independent reviewer；缺任何一項 HOLD。
5. `T-U09–T-U11`：reproducible Windows export/install/LKG、SBOM/rights/store kit、自然 game blocker/unseen holdout frame 分欄、protected CI/required check CR。任何外部安裝、付費、發布仍需另行授權。

## 9. 驗收、破壞性自檢與目前證據

- 編譯：真 PA-ASES Compiler 0.3.5 從 `AMBP/sources.json` 產生四 PACK＋DAG＋discovery，bundle `2026.12.21-r4`、`scope_state=OPEN`、digest `e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e`；舊 r3 bundle/來源封存在 `AMBP/archive/`，可回滾。
- 結構驗證：`python -B scripts/verify_ambp_upgrade.py --out evidence/ambp-upgrade-r4/verification.json` 檢查來源 hash/size、R01–R32 連續唯一、52 個 compiler cases、24 task acyclic DAG、OIRP quote/locator/coverage、100/60/15/33/225/72 抽取 counts、bundle member exact inventory/digests/content_digest/bundle_digest、provider lock 非零 digest/schema digest、registry 0 Qualified/Active、Godot profile HOLD、acceptance ledger 無 formal 冒稱。
- Guard 自檢：`tests/test_domain_guard.py` 覆蓋正向與 destructive negative（缺 gate、重複 gate、gate fail、域/critical/overall floor、stale subject、tamper/missing evidence、path traversal、duplicate JSON、NaN、extra score、wrong scope、build mismatch）；`tests/test_ambp_upgrade.py` 覆蓋 source hash drift、bundle tamper、缺 lifecycle、缺/重複 case、zero digest、provider overclaim、acceptance overclaim。所有測試執行結果及 raw exit/log 位於 `evidence/ambp-upgrade-r4/` 與 `verification/AMBP-R4-ACCEPTANCE.md`。
- **目前仍不宣稱：** `U-T01..U-T33` 全部是 r4 新 regression obligations；除本輪標 `PASS_LOCAL_STRUCTURAL_R4` 的 AMBP/guard 結構案例外，其餘保持 `NOT_RUN`／`HOLD`（尤其 U-T09..U-T19、U-T21、U-T27..U-T31）。PDQS 60/HG 15、100 lifecycle 實作、Windforge、native GPU/音訊、unseen holdout、Steam/store、formal host/J5 均 `NOT_RUN`／HOLD。
- **現有 `CNPGP-AC-01..19`：** 只在 `r4_disposition=LEGACY_ONLY_NOT_R4_BASELINE` 作歷史 v0.1.0 證據，不能當 r4 新藍圖 PASS；舊 `v0.1.0` tag/Release assets/manifest 不改寫。

## 10. CR、阻斷與降級

`AMBP/OIRP-CR-OPEN.md` 保留 CR-01..CR-25。最關鍵阻斷：CR-02（CKRS/AES exact identity/獨立授權）、CR-03（strict same-DB `GOAL_KEY_CONFLICT`）、CR-04（P8 runtime PLANNED）、CR-05（host/J5 false）、CR-06（provider 未下載/未 smoke）、CR-09（3D/GPU/音訊未測）、CR-11（natural game/holdout 未觀測）、CR-13（protected CI 無讀回）、CR-22/23/24（OIRP 粒度/問句/去重）、CR-25（工具優先級/別名漂移）。不得以分數、文件、工具清冊或 local receipt 抵銷硬缺失。

降級沿用 DG01–DG12：DG01 AES/CKRS mismatch 只 local compat；DG02 P8 未 ready 只 shadow；DG03 無 host/J5 只 `TEST_ENV_ONLY`；DG04 provider 不可用只 graybox；DG05 無 GPU/audio 只 headless functional；DG07 reviewer/holdout 缺保持 NOT_RUN；DG08 UNKNOWN 不盲重送；DG11 無 store 權限只 private package；DG12 無自然障礙不製造 fake incident。

## 11. 治理與回滾

- 只新增遊戲領域薄投影與契約，不重造 AES/PA/CKRS 的通用 OIRP/AIKD/SBB/CEE/RCA/CI 能力；`cnpgp_domain_guard.py` 只是 aux，不能當 protected verifier/trust root。
- 所有變更在同一 Main writer 下成批提交；`AMBP/bundle/` 只由真 compiler 產生，禁止手改；任何來源/需求/DAG 變更重新編譯並保留舊 bundle。
- **回滾：** `AMBP/archive/sources-2026.12.21-r3.json` + `AMBP/archive/bundle-2026.12.21-r3/`（digest `0432c2db…cddd`，已由 PA validator 驗證）可完整回舊 AMBP；產品 `v0.1.0` tag/Release 保持 immutable；新 provider/profile/guard 可用性失敗時停用新 profile，回舊 Web profile，不刪失敗 raw。
