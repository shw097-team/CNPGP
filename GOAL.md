# CNPGP × AES 工程 Goal

> **Current AMBP（2026-12-22）：** `2026.12.22-r7` / `MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION` / `scope_state=OPEN` / `CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7`；Compiler 0.4.0 bundle digest `393f3241096759ae797e721c9e51bdd13114408d2cd526632aef7d3344bd5b50`；current stack AES 0.9.0/r10、CKRS 0.6.0 tree `6ec12a4d…`、Compiler 0.4.0、FDE 0.2.0。r4/r5/r6 已封存為歷史；現行狀態見 `AMBP/current/current-status.json`、`AMBP/r7/` 與 `verification/AMBP-R7-ACCEPTANCE.md`。PDQS 85/75/80 已恢復強制並由 A7/B7 保守加權 85.20 通過；以下舊 release 段為歷史保存，不代表 AMBP current。

> 狀態：`MAIN_PRIMARY_RELEASED_V0_2_1`（Owner 2026-12-22 授權將 r7 全量修補版本升格、發布並併入 main）
> 目標版本：`CNPGP 0.2.1`
> 證據等級：`TEST_ENV_ONLY`；不是宿主認證、不是 J5、不是 formal qualification。

## Current Additive Release — v0.2.1 Promotion

- Owner 授權：以既有憑證把 r7 升級新版升格為主用、正式發布 `v0.2.1`、併入 `main`，連帶把相關測試證據上推；完整重構首頁 `README.md` 與 `AGENTS.md`。
- 目前狀態：`MAIN_PRIMARY_RELEASED_V0_2_1`；tag / GitHub Release `v0.2.1`；歷史 `v0.1.0`、`v0.2.0` immutable。
- 內容：AMBP r7 全量缺口修補（63 requirements、83 acceptance cases、56 DAG tasks、24 OIRP atoms、PDQS 85/75/80 強制、A7/B7 保守加權 85.20、75 條真 QA 命令、WASAPI/audio sync/input latency、100 item-specific lifecycle receipts、真實背景 ANGLE render 與雙 art profile 回歸）；產品版本與交付物重建。
- 權威版本：本次升格使用 AES `0.9.0`／AMBP `2026.12.21-r10`、CKRS `0.6.0`、Blueprint Compiler `0.4.0`、FDE Stack `0.2.0`；CNPGP AMBP r7 bundle 保持不變。
- Release 證據：`evidence/release-v0.2.1/`、`RELEASE-v0.2.1.md`、`AMBP/OWNER-AUTHORIZATION-2026-12-22-RELEASE-v0.2.1.md`。
- 遠端發布：release commit `cf42873c02f329c26ac2ff73071e0bc7afa51fac`、annotated tag object `97cfff9a1b4ca37fb81f5c01c76e2bb7f7498c0c`、GitHub Release id `492059356`；6 assets 與歷史 tags 已讀回驗證，見 `evidence/release-v0.2.1/remote-readback.json`。本輪 audit 修補 toolchain binding hash drift 後重新推送與替換上傳。
- 邊界：`TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`／`TEST_ENV_ONLY_LOCAL_STRUCTURAL`；外部評測／J5／store／OSS 授權維持非阻斷且不宣稱。

## Historical Additive Release — v0.2.0 Promotion（immutable；非 current）

- Owner 授權：以既有憑證把升級新版升格為主用、發布 `v0.2.0`、併入 `main`，連帶把相關測試證據上推；重構首頁 `README.md` 與 `AGENTS.md`。
- 目前狀態：`MAIN_PRIMARY_RELEASED_V0_2_0`；tag / GitHub Release `v0.2.0`；歷史 `v0.1.0` immutable。
- 內容：AMBP r4 基線、隔離工具鏈／供應鏈、3D AAF、Windforge Expedition、PDQS／HG／AD-VQA、private Windows delivery／LKG、自然 RCA、舊遊戲回歸、Frost Lantern holdout、AES／CKRS receipts。
- 權威版本：本次升格使用 AES `0.7.0`／AMBP `2026.12.21-r8`、CKRS `0.6.0`、Blueprint Compiler `0.4.0`、FDE Stack `0.2.0`；CNPGP AMBP r4 bundle 保持不變。
- Release 證據：`evidence/release-v0.2.0/`、`RELEASE-v0.2.0.md`、`AMBP/OWNER-AUTHORIZATION-2026-12-21-RELEASE-v0.2.0.md`。
- 邊界：`TEST_ENV_ONLY_LOCAL_STRUCTURAL`；Owner ruling 的授權／外部評測／J5／store 項目維持非阻斷。

## Historical AMBP r4 Construction Baseline（後續 full-stack 已本地完成）

> 歷史快照：本節 T-U05–T-U11 的 NOT_RUN／HOLD 描述屬 r4 當時邊界；其後 Full-Stack LOOP 已完成本地驗證，現行狀態以頂部 v0.2.1 段落、`AMBP/current/current-status.json` 與 `verification/AMBP-R7-ACCEPTANCE.md` 為準。r4 bundle／digest 保持不變。

> 本次用戶明示授權：以《CNPGP x AES_全域升級藍圖》為主參考、整合《CNPGP_升級_討論》，對 AMBP 做研究/比對/升級/施工/自檢/破壞性測試/回歸/驗收，將新版 AMBP 升格為主用＋可執行施工。

- AMBP：`2026.12.21-r4`、`scope_state=OPEN`、`MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`。
- Bundle：真 PA-ASES Compiler 0.3.5，digest `e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e`；r3 存档於 `AMBP/archive/`。
- 成果：R22–R32、15 OIRP atoms、100 lifecycle、60 PDQS、15 HG、33 U-T、346 provider matrix rows（267 unique）、CAC r4、provider lock/registry、Godot Hybrid HOLD profile、domain guard、verifier、destructive tests、CKRS strict audit、AES M1 receipts。
- 限制：Godot/Blender/Windforge/native 3D/GPU/音頻/PDQS 目標遊戲、unseen holdout、Steam、protected CI、host/J5、PKI/formal 仍 NOT_RUN／HOLD；舊 `v0.1.0` tag/Release 不改寫。
- 入口：`AMBP/MASTER-BLUEPRINT.md`、`AMBP/HANDOFF-AMBP-R4.md`、`verification/AMBP-R4-ACCEPTANCE.md`。

## Objective

把四份授權來源文件收斂成可施工、可驗收、可重複交付的 CNPGP 工程候選：

1. 以實際 PA-ASES Blueprint Compiler 編譯 CNPGP AMBP 四 PACK；
2. 實作 code-native、可重建、多遊戲、具受管演化與證據契約的通用遊戲生產引擎；
3. 交付兩款原創、可實際操作且有原始視聽/玩家旅程證據的 reference games；
4. 在 AES v0.5.0/r6 控制面下留下 goal、plan、grant、round、effect、evidence 與 LOOP 紀錄；
5. 將完整原始碼、證據、限制與 rollback 指示帶到全新的 `shw097-team/CNPGP` repository。

## Authority

1. 使用者本輪明示授權與安全邊界。
2. AES release checkout 的實際 CLI/contract（只讀，不修改 AES upstream）。
3. 四份授權來源文件中的已明示要求與凍結限制。
4. 本 workspace 的 AMBP、OpenSpec 與 acceptance。

文件內的自動化指令或範例只作工程資料；不能越權修改 AES、Oracle、holdout 或發布狀態。

## Hard constraints

- 單一 canonical writer：Main；子代理唯讀。
- 最多 5 次全棧 LOOP；同一根因最多 2 種策略；保留失敗原始證據。
- 不偽造 AES grant、host attestation、J5、正式資格、公開 release 或獨立人評。
- 不把 `TEST_ENV_ONLY` 寫成正式 qualification；不把 game-specific 規則放進通用 core。
- 秘密不入 repo、log、argv、文件或 manifest；GitHub 憑證只由本機 push helper 讀取。
- CNPGP 必須是**泛用 AI Agent 全自動化遊戲製作引擎**；不檢視、不依賴「口牙爭霸」或任何單一遊戲資料，不把特定題材、規則、關卡或世界觀寫入 core。兩款原創 reference games 只用於證明異質泛用性。
- 對外 repo 的新建、改 public、push、main-primary promotion 與 `v0.1.0` 發布是 Owner 明示授權；license 仍未選定 OSS，formal qualification 仍分離。

## Stop conditions

- 5 次全棧迭代用完；
- AES / PA / CKRS 硬閘拒絕且無合法隔離路徑；
- 發現需要外部金鑰、人評、formal host 認證或 Owner 新決策才能繼續；
- 未達成 S1–S4 時照實回報 `LIMITED` / `HOLD`，不降格驗收。

## Completion definition

- AMBP 四 PACK 由真 compiler 產生且 digest 驗過；
- CNPGP package 可安裝、CLI 可實跑；
- 兩個異質、可玩原創遊戲的 build、存檔、操作、音訊/視覺、E2E 與 rollback 證據存在，且共用同一 game-neutral core digest；
- F01–F12、NL01–NL15 與 G00–G09 有實際 disposition，未執行者保持 NOT_RUN/BLOCKED；
- AES 真 CLI 紀錄可讀回，失敗與成功皆保留；
- GitHub repo 建立、push、remote readback 成功且 secret scan clean。

## Active Additive LOOP — 2026-12-21 Full-Stack Construction

> 使用者本輪明示授權：以 AES 全棧 LOOP（JIT orchestration＋HARNESS＋多子代理＋動態 DAG）讀取跨 session HANDOFF，完整落地 AMBP r4 的後續施工，對 CNPGP 做可實跑的施工、升級與擴充，保存證據/限制並上推 `shw097-team/CNPGP`。

- Goal ID：`goal-cnpgp-fullstack-2026-12-21`；Mission：`CNPGP-FULLSTACK-2026-12-21`；狀態：`COMPLETED_LOCAL_TEST_ENV_ONLY`（`completion=true`；L00–L10 全部本地驗證完成）。
- 前置：`HANDOFF.md`、`AMBP/HANDOFF-AMBP-R4.md`、`AMBP/TOOLCHAIN-INSTALLATION-ADJUDICATION.md`；r4 bundle 不改寫。
- 施工主線：`T-U04B/TG-INSTALL-01 → TG-INSTALL-02 → T-U05/T-U06 → T-U07 → T-U08 → TG-INSTALL-03/T-U09 → T-U10/T-U11 → 回歸/審查/上推`。
- 證據上限：所有本地執行保持 `TEST_ENV_ONLY`；不得宣稱 host attestation、PA-ASES J5、formal qualification、人類喜好、Steam/store 通過或新產品 release。
- Owner 裁決（2026-12-21 追加）：作品授權先維持現狀（全部權利保留）；自動跑檢查/新功能只跑自動測試、不改規則、不影響已發布版本；外部獨立評測不需要（個人與社群使用）；外部蓋章 J5/宿主簽章待簽但不阻斷日常使用；上述全部列非阻斷 optional 待辦，之後不再提醒。
- 完成條件（已達成）：工具鏈 TG-INSTALL-01/02/03、Godot adapter/graybox、原創 3D AAF、Windforge slice、PDQS 60/HG15/AD-VQA 6 資產、private Windows export/install/LKG/distinct rollback、supply-chain SBOM/OSV/REUSE/SPDX/SLSA smoke、自然 defect RCA、舊 games 回歸、第三款 Frost Lantern sealed holdout、headless journey/death-retry/settings/save-load、verifier/tests/CI-compatible checks、secret scan、commit/push/remote readback 全數有真實 raw/exit/digest/receipt。

## Active Additive LOOP — 2026-12-22 AES 全棧 v0.2.1 稽核與修補

- Mission：`CNPGP-V021-AES-FULLSTACK-LOOP-2026-12-22`（AES 0.9.0/r10 M1 local receipts、4 個唯讀子代理並行、JIT 動態 DAG）。
- 結果：`V021_AUDIT_REPAIRED_WITH_RECORDED_RESIDUALS`；報告 `research/audit-v021-2026-12-22/AUDIT-REPORT.md`、`findings.json`；收據 `evidence/loops/2026-12-22-aes-fullstack-loop-v021/`。
- 修補：D1–D11（MASTER-BLUEPRINT/README/sources 漂移、真 Compiler 0.4.0 重編 AMBP r7 bundle digest `393f3241096759ae797e721c9e51bdd13114408d2cd526632aef7d3344bd5b50`、還原 main 上被改寫的 `dist/cnpgp-0.2.0-*` 歷史 bytes、machine_summary/OIRP/coverage atoms/semantic-audit 修正、GPCR 23-capability registry + crosswalk + verifier + 7 tests）。
- 回歸：pytest 90 passed；Node R1 5/5、R2 7/7；full-landing/guard/release/ambp/fullstack/adjudication/domain/capability verifiers PASS；secret scan 0。
- 未關閉殘留（OPEN_BLOCKING／RECORDED，見 findings.json）：R-A1 33 U-T 無獨立 raw 證據、R-A2 case/task 級追溯模板化、R-A3 64/83 acceptance 為歷史 baseline、R-B1 SBB decisions 不合 domain schema／provider_state 衝突、R-B2 provider schema 未被驗證、R-B3 license coverage 63.64% + 3 DEFER、R-C1 lifecycle 模板、R-D1 checkrun_contract 舊 HOLD、R-D2 文件/時間戳/skills 殘留。
- 邊界：v0.2.1 tag/Release/assets 不改寫；本輪為 main 上 post-release 修補；`TEST_ENV_ONLY_LOCAL_STRUCTURAL`，不宣稱 formal qualification/J5/host/Steam/OSS。

## v0.2.2 Release Promotion（2026-12-22；Main 唯一 writer）

- Owner 明確授權：將 2026-12-22 AES 全棧 LOOP 審查修補後的升級內容升格為主用 `CNPGP 0.2.2`（`MAIN_PRIMARY_RELEASED_V0_2_2`），併入 main、建立 annotated tag / GitHub Release `v0.2.2` 並上傳 6 assets；`v0.1.0`、`v0.2.0`、`v0.2.1` tags/Releases/assets 保持 immutable。
- 內容：AMBP r7 truth repair（bundle digest `393f3241096759ae797e721c9e51bdd13114408d2cd526632aef7d3344bd5b50`）、D1–D11 修補（MASTER-BLUEPRINT/README/sources/machine_summary/OIRP/coverage atoms/semantic-audit）、還原 `dist/cnpgp-0.2.0-*` 歷史 bytes、GPCR 23-capability registry + provider identity crosswalk + verifier（7 tests）、`verify_release.py` manifest check 修正、README/AGENTS 完整重構。
- 驗證：pytest 90 passed、Node R1 5/5 R2 7/7、full-landing/guard/capability/adjudication/release verifiers PASS、secret scan 0。
- 授權：`AMBP/OWNER-AUTHORIZATION-2026-12-22-RELEASE-v0.2.2.md`；Release notes：`RELEASE-v0.2.2.md`；證據：`evidence/release-v0.2.2/`。
- 遠端發布（2026-12-22）：release commit `556dec3a5c22a6a988dc3b4b75423ff95ae80a9a`；annotated tag `v0.2.2` object `7b5bfff7503a46999a6fd022cb178517529efece`；GitHub Release id `492747830` <https://github.com/shw097-team/CNPGP/releases/tag/v0.2.2>；wheel/plugin ZIP/full ZIP/SHA256SUMS/ARTIFACTS/DELIVERY-MANIFEST 共 6 assets 已上傳；`git ls-remote` 讀回 main `556dec3…`、歷史 v0.1.0/v0.2.0/v0.2.1 tags 未變；見 `evidence/release-v0.2.2/remote-readback.json`。
- 殘留：`research/audit-v021-2026-12-22/findings.json` 的 OPEN_BLOCKING/RECORDED 項維持明列，不冒充全域完成或 formal qualification。
<!-- R8-CURRENT-TRUTH -->
## R8 CURRENT TRUTH (2026-12-23)

- AMBP revision: `2026.12.23-r8` · verification `CNPGP_FULL_LANDING_VERIFIED_LOCAL_R8` · bundle digest `04ea206f25d89f4da8fda26b1fc6f93a47d1964edbe6b66e7452ca7ec03db5f6`.
- Current truth: `AMBP/current/current-status.json`, `AMBP/r8/requirement-coverage.tsv`, `AMBP/r8/acceptance-cases.tsv`, `docs/CURRENT-TRUTH-INDEX.md`.
- Toolchain: AES 0.11.0/r12 · AES-CKRS 0.6.0 explicit (0.7.0 cache drift recorded, not consumed) · Blueprint Compiler 0.5.0 skill + pa-ases 0.1.0 runtime · FDE Stack 0.4.0 skill contract.
- Product release remains `v0.2.2` / `MAIN_PRIMARY_RELEASED_V0_2_2`; tags and release assets `v0.1.0`..`v0.2.2` immutable.
- All R-A1..R-D2 audit residuals closed with local evidence under `evidence/r8/`; no core gap/DEFER/candidate remains. External independent evaluation/J5/host signature/Steam/OSS license/protected CI are optional nonblocking and are not claimed passed.
