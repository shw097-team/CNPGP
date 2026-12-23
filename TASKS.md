# CNPGP Task List

> **Current AMBP r7（2026-12-22）：** audit-gap full remediation 完成：PDQS 85/75/80 強制、75 條真 QA command/raw、reviewer subject/build 綁定、WASAPI/audio sync/input latency/target hardware、100 item-specific lifecycle、R01–R63 traceability、63 req/83 acceptance/56 DAG/24 OIRP atoms、A7/B7 保守加權 85.20 全 HG PASS；正式契約見 `AMBP/sources.json`、`AMBP/bundle/dag.tsv`、`AMBP/r7/requirement-coverage.tsv`、`research/repair-r7-2026-12-22-r2/TASKS.md`。現行產品發布任務為 `v0.2.1`（檔案末段）；以下 T01..、r4/r5/r6 與歷史 release 段落保留作 provenance，r4/r5/r6 archive 不是 current。

狀態用語：`READY`、`RUNNING`、`VERIFIED_LOCAL`、`FAILED`、`OPTIONAL_NONBLOCKING`。本表由 Main 更新。

| ID | 狀態 | 證據 |
|---|---|---|
| T01 CKRS research + generic scope + baseline | VERIFIED_LOCAL | `research/cnpgp-e2e/` JIT COMPLETE、`docs/SCOPE-GENERIC.md`、AES doctor/CKRS binding |
| T02 real AMBP compile | VERIFIED_LOCAL | 歷史 r2/r3 保留；r4 main-primary construction bundle `e7494047…814e`（見 `AMBP/bundle/bundle.json`；舊 r3 `0432c2db…` 存檔） |
| T03 CAC/schema/profile | VERIFIED_LOCAL | `contracts/`、`profiles/`、`stack/`、preflight tests |
| T04 engine core + assets | VERIFIED_LOCAL | 54 pytest、2 asset cache verifies |
| T05 evolution/checkpoint/experience | VERIFIED_LOCAL | crash boundaries/rollback/resume/admission tests |
| T06 evidence/CLI/package | VERIFIED_LOCAL | wheel/plugin/full ZIP、install/readback/rollback |
| T07 R1 Spectrum Harbor | VERIFIED_LOCAL_BROWSER | 5 Node tests + 7 browser screenshots/journey |
| T08 R2 Neon Tactics | VERIFIED_LOCAL_BROWSER | 7 Node tests + 8 browser screenshots/journey |
| T09 AES control-plane dogfood | VERIFIED_LOCAL_M1 | M1 receipts、effect reconcile、round drills；B5 CR-16 HOLD |
| T10 real browser E2E | VERIFIED_LOCAL_BROWSER | 15 screenshots、console/runtime/HTTP error 0 |
| T11 assurance/fault/RCA | VERIFIED_LOCAL | 自然 B3 resume/rollback DOGFOOD（strategy1/2a 被拒並回滾；strategy2-final VERIFIED_LOCAL）；F12 local holdout gate；NL02/06/09 實證 |
| T12 delivery/GitHub | VERIFIED_PUBLIC_SOURCE_VISIBILITY | rebuilt artifacts、final manifest、natural B3 DOGFOOD exports；repo 依 Owner 授權改 public |
| T13 Owner release/promotion | VERIFIED_MAIN_PRIMARY_RELEASED_V0_1_0 | Owner 2026-12-21 升格主用、發布 `v0.1.0`、併入 main、tag/GitHub Release/資產讀回；`RELEASE-v0.1.0.md`、`AMBP/OWNER-AUTHORIZATION-2026-12-21-RELEASE-v0.1.0.md` |
| T14 Session audit/hygiene/closeout | VERIFIED_LOCAL_CLOSEOUT | CKRS audit `research/dogfood-loop-audit-2026-12-21/`；`.tmp` 1,801 files / 24.01 MB 已清理；`CLOSEOUT.md`、`HANDOFF.md`、`docs/SESSION-AUDIT-2026-12-21.md`、`evidence/delivery/session-cleanup-manifest.json` |

## AMBP r4 Upgrade LOOP（2026-12-21 additive；Main 為唯一 canonical writer）

| ID | 狀態 | 證據／邊界 |
|---|---|---|
| T-U00 | VERIFIED_LOCAL_STRUCTURAL_R4 | `AMBP/archive/` LKG、source hashes、r4 baseline 77→addendum 87 Python tests、12 Node tests、fresh Edge 15 screenshots；`evidence/ambp-upgrade-r4/`、`evidence/toolchain-installation-adjudication/` |
| T-U01 | VERIFIED_LOCAL_STRUCTURAL_R4 | CAC r4 0.6.0/r7、toolchain lock 實際 sha256、provider registry（0 Qualified/Active） |
| T-U02 | VERIFIED_LOCAL_STRUCTURAL_R4 | R22–R32 + OIRP、真 PA Compiler 0.3.5、CKRS strict report-audit（23 locators, coverage 1.0） |
| T-U03 | VERIFIED_LOCAL_STRUCTURAL_R4 | SBB/acquisition/provider/PDQS/AD-VQA schemas、deny-unqualified tests |
| T-U04A | VERIFIED_LOCAL_STRUCTURAL_R4 | Godot Hybrid `SELECTED_NOT_QUALIFIED`（lock/receipt=null）、domain guard 60/HG15/destructive tests、`TOOLCHAIN-INSTALLATION-ADJUDICATION` 初步裁定（46 tools） |
| T-U04B / TG-INSTALL-01 | VERIFIED_LOCAL_TOOL_SMOKE | 7/7 工具隔離安裝＋positive/negative/rollback receipts；`evidence/toolchain-install/result.json`；r4 initial adjudication JSON 保留作歷史基線 |
| TG-INSTALL-02 | VERIFIED_LOCAL_TOOL_SMOKE_WITH_CR25_OFF | Pillow/Trimesh/Godogen selected skills smoke；`godogen_assets=DO_NOT_INSTALL_GATED_OFF`；`evidence/toolchain-install/result.json` |
| TG-INSTALL-03 | VERIFIED_LOCAL_SUPPLY_TOOLS | OSV-Scanner 2.8.0、REUSE 6.3.0、SPDX tools 0.8.5、CycloneDX-bom 9.0.2、SLSA verifier 2.7.1 隔離安裝＋正負 smoke；`evidence/toolchain-install/result.json`、`evidence/supply-chain/` |
| T-U05–T-U11 | VERIFIED_LOCAL_COMPLETE | T-U05/T-U06/T-U07、T-U08 PDQS 60/HG15/AD-VQA 6 資產、T-U09 private Windows delivery/SBOM、T-U10 natural RCA/舊遊戲回歸/Frost Lantern holdout、T-U11 依 Owner ruling 自動測試不改規則；見 `verification/FULLSTACK-2026-12-21.md` |
| AES-M1-T-U00 | LOCAL_TEST_ENV_ONLY | 真 AES 0.6.0 goal/plan/activation/ticket/grant/verify-grant/result receipts；wrong-scope DENY；record-result 後 next waiting 為 B5 seam，T-U01..T-U04 無第二張 AES ticket |

## Active Additive Full-Stack Construction (2026-12-21)

| ID | 狀態 | 證據／退出條件 |
|---|---|---|
| L00 | VERIFIED_LOCAL | `GOAL.md`/`PLAN.md`/`TASKS.md`、`evidence/loops/2026-12-21-fullstack/plan.json`、AES M1 goal/plan/activation receipts |
| L01 / T-U04B / TG-INSTALL-01 | VERIFIED_LOCAL_TOOL_SMOKE | `.toolchain/` ignored 實際安裝/嘗試＋`evidence/toolchain-install/` receipts；7/7 工具 positive/negative/rollback |
| L02 / TG-INSTALL-02 | VERIFIED_LOCAL_CR25_OFF | Pillow/Trimesh/Godogen attempt、CR-25 `DO_NOT_INSTALL_GATED_OFF`、receipts |
| L03 / T-U05 | VERIFIED_LOCAL_HEADLESS | Godot adapter/graybox core、Agent Kit loopback headless 輸入、GUT 8/8 (115 asserts)、舊 games 回歸 |
| L04 / T-U06 | VERIFIED_LOCAL_FROZEN_HASH | 3D AAF recipe/12 GLB/UV/rig/animation/collision/LOD/provenance；GLB valid/invalid 證據 |
| L05 / T-U07 | VERIFIED_LOCAL_HEADLESS | Windforge Expedition slice 完整 state loop/save/retry/end，背景-only |
| L06 / T-U08 | VERIFIED_LOCAL_QA | 2 fresh local review arms：PDQS weighted 85.27、Q07 min 80、Q02–Q04/Q06≥80、60 criteria（55 PASS + 5 preregistered N/A）＋HG15 PASS；AD-VQA 6/6 PASS；`evidence/windforge/pdqs-receipt.json`、`ad-vqa/` |
| L07 / T-U09 | VERIFIED_LOCAL_COMPLETE | TG-INSTALL-03 PASS_LOCAL_SUPPLY_TOOLS；Windows export/private install/distinct LKG rollback、CycloneDX/SPDX/OSV/REUSE/SLSA 證據齊備 |
| L08 / T-U10 | VERIFIED_LOCAL_COMPLETE | 舊兩遊戲回歸 PASS；自然 tutorial-input defect RCA 重現/修補確認；Frost Lantern 第三原創遊戲 5/5 sealed holdout＋manifest verify；`evidence/dogfood/fullstack/`、`evidence/holdout/` |
| L09 / T-U11 | VERIFIED_LOCAL_OWNER_RULING | 依 Owner ruling：只跑自動測試、不改 branch ruleset/required checks、不影響 v0.1.0；外部評測/授權/J5/host 簽章/store 為非阻斷 optional |
| L10 | VERIFIED_LOCAL_FINAL_PUSH_READBACK | verifier 完整 cross-file/raw/QA/holdout/供應鏈檢查完成、fresh review fix 完成、CKRS JIT COMPLETE、pytest/GUT/Node/secret scan 全綠、commit/push/readback 完成 |

## Historical v0.2.0 Release Promotion（2026-12-21；immutable；非 current）

| ID | 狀態 | 證據／邊界 |
|---|---|---|
| R00 Owner authorization / goal / plan | VERIFIED_LOCAL | `AMBP/OWNER-AUTHORIZATION-2026-12-21-RELEASE-v0.2.0.md`、`evidence/release-v0.2.0/plan.json`、`GOAL.md`、`PLAN.md` |
| R01 Version/status bump + metadata rebind | VERIFIED_LOCAL | `src/cnpgp/__init__.py`、`pyproject.toml`、plugin manifests、lock/profile/receipt |
| R02 Rebuild artifacts | VERIFIED_LOCAL | `dist/wheel/cnpgp-0.2.0-py3-none-any.whl`、plugin/full ZIP、hashes |
| R03 Clean install／plugin readback／LKG rollback | VERIFIED_LOCAL | `evidence/release-v0.2.0/` receipts |
| R04 Background tests／verifiers | VERIFIED_LOCAL | pytest 95 passed、R1/R2 Node、holdout 5/5、fullstack/AMBP/adjudication verifiers |
| R05 README／AGENTS／release docs | VERIFIED_LOCAL | `README.md`、`AGENTS.md`、`RELEASE-v0.2.0.md`、`docs/PLUGIN-INSTALL.md` |
| R06 Delivery manifest／release verifier／secret scan | VERIFIED_LOCAL | `DELIVERY-MANIFEST.json`、`evidence/release-v0.2.0/release-verification.json`、`secret-scan.json` |
| R07 main commit／tag `v0.2.0`／GitHub Release | VERIFIED_REMOTE | release commit `c1011d9`；tag object `0dd911c`；GitHub Release id `491169012`；6 assets 上傳成功 |
| R08 Remote readback／evidence push | VERIFIED_REMOTE | `evidence/release-v0.2.0/remote-readback.json`：main/tag/release/assets digest 全讀回；`v0.1.0` tag 未變 |
| R09 Session audit／local hygiene／closeout／handoff | VERIFIED_LOCAL | `CLOSEOUT-v0.2.0-2026-12-21.md`、`HANDOFF.md`、`evidence/release-v0.2.0/closeout-audit.json`；刪除 `.tmp_closeout` 與 `.toolchain/downloads/`，保留 installed/delivery |

## v0.2.1 Release Promotion（2026-12-22；Main 唯一 writer）

| ID | 狀態 | 證據／邊界 |
|---|---|---|
| R00 Owner authorization / goal / plan | VERIFIED_LOCAL | `AMBP/OWNER-AUTHORIZATION-2026-12-22-RELEASE-v0.2.1.md`、`evidence/release-v0.2.1/plan.json`、`GOAL.md`、`PLAN.md` |
| R01 Version/status bump + metadata rebind | VERIFIED_LOCAL | `src/cnpgp/__init__.py`、`pyproject.toml`、plugin manifests、contracts、lock/profile/receipt |
| R02 Rebuild artifacts | VERIFIED_LOCAL | `dist/wheel/cnpgp-0.2.1-py3-none-any.whl`、plugin/full ZIP、hashes；保留舊版 dist；plugin tree digest 見 `dist/ARTIFACTS.json` 與 `plugin-dist/cnpgp/PLUGIN-MANIFEST.json` |
| R03 Clean install／plugin readback／LKG rollback | VERIFIED_LOCAL | `evidence/release-v0.2.1/` wheel／plugin readback、v0.1.0→v0.2.1→v0.1.0 private install/LKG rollback receipts |
| R04 Background tests／verifiers | VERIFIED_LOCAL | pytest 83 passed、R1 Node 5/5、R2 Node 7/7、full-landing/ambp/fullstack/guard/adjudication verifiers PASS |
| R05 README／AGENTS／release docs | VERIFIED_LOCAL | `README.md`、`AGENTS.md`、`RELEASE-v0.2.1.md`、`docs/PLUGIN-INSTALL.md` |
| R06 Delivery manifest／release verifier／secret scan | VERIFIED_LOCAL | `DELIVERY-MANIFEST.json`、`evidence/release-v0.2.1/release-verification.json`、`secret-scan.json`（0 findings） |
| R07 main commit／tag `v0.2.1`／GitHub Release | VERIFIED_REMOTE | release commit `cf42873c02f329c26ac2ff73071e0bc7afa51fac`；annotated tag object `97cfff9a1b4ca37fb81f5c01c76e2bb7f7498c0c`；GitHub Release id `492059356`；6 assets 替換上傳且 size／SHA-256 讀回一致 |
| R08 Remote readback／evidence push | VERIFIED_REMOTE | `evidence/release-v0.2.1/remote-readback.json`：main/tag peeled commit `cf42873…`、Release/assets 全讀回；`v0.1.0`、`v0.2.0` tags 未變 |
| R09 Session closeout／hygiene／handoff | VERIFIED_LOCAL | `CLOSEOUT-v0.2.1-2026-12-22.md`、`HANDOFF.md`、`evidence/release-v0.2.1/closeout-audit.json`；`.tmp` 與 `__pycache__` 清理、helper 移除、worktree clean |
| R10 Post-release audit／toolchain binding repair／hygiene | VERIFIED_LOCAL | 修復 `stack/toolchain.lock.json` engine digest basis `abd48c59…`、`profiles` lock_digest／`lock-profile-update` SHA-256 `ebaf51fe…`／`bd32610a…`／version_rebind `0.2.1`；`verify_release.py` 強制 `toolchain_bindings=true`；證據見 `evidence/release-v0.2.1/audit-remediation.json` |
| A01 Windows final-acceptance EXE（Windforge Expedition） | VERIFIED_LOCAL_HEADLESS | `scripts/package_windforge_exe.py`、`.toolchain/delivery/acceptance-v0.2.1/WindforgeExpedition-v0.2.1-win64.exe`、`ACCEPTANCE-v0.2.1-WINDFORGE-EXE.md`、`evidence/acceptance-v0.2.1/exe-package.json`；單檔 clean-dir headless 啟動 PASS、PE 0.2.1.0 |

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
- Closeout／hygiene（2026-12-22）：`CLOSEOUT-v0.2.2-2026-12-22.md`；已刪 `.tmp`（1,553 files／24,095,239 bytes）、`.godot` caches；procedure 腳本歸位 `evidence/release-v0.2.2/procedure/`；工作樹 clean。
<!-- R8-CURRENT-TRUTH -->
## R8 CURRENT TRUTH (2026-12-23)

- AMBP revision: `2026.12.23-r8` · verification `CNPGP_FULL_LANDING_VERIFIED_LOCAL_R8` · bundle digest `04ea206f25d89f4da8fda26b1fc6f93a47d1964edbe6b66e7452ca7ec03db5f6`.
- Current truth: `AMBP/current/current-status.json`, `AMBP/r8/requirement-coverage.tsv`, `AMBP/r8/acceptance-cases.tsv`, `docs/CURRENT-TRUTH-INDEX.md`.
- Toolchain: AES 0.11.0/r12 · AES-CKRS 0.6.0 explicit (0.7.0 cache drift recorded, not consumed) · Blueprint Compiler 0.5.0 skill + pa-ases 0.1.0 runtime · FDE Stack 0.4.0 skill contract.
- Product release remains `v0.2.2` / `MAIN_PRIMARY_RELEASED_V0_2_2`; tags and release assets `v0.1.0`..`v0.2.2` immutable.
- All R-A1..R-D2 audit residuals closed with local evidence under `evidence/r8/`; no core gap/DEFER/candidate remains. External independent evaluation/J5/host signature/Steam/OSS license/protected CI are optional nonblocking and are not claimed passed.
