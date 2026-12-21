# CNPGP Task List

狀態用語：`PENDING`、`READY`、`RUNNING`、`VERIFIED_LOCAL`、`BLOCKED`、`FAILED`、`HOLD_SCOPE`。本表由 Main 更新。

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
| TG-INSTALL-03 | BLOCKED_SHARED_AVAILABILITY | 5 個 shared supply CLI 未取得；具名 blocked；private local inventory 非 formal SBOM；`evidence/toolchain-install/result.json` |
| T-U05–T-U11 | PARTIAL_LOCAL_WITH_EXPLICIT_HOLD | T-U05/T-U06/T-U07 有本地實作/headless 證據；T-U08 PDQS/HG/AD-VQA、T-U10 natural/holdout、T-U11 protected CI 維持 HOLD；詳見 `verification/FULLSTACK-2026-12-21.md` |
| AES-M1-T-U00 | LOCAL_TEST_ENV_ONLY | 真 AES 0.6.0 goal/plan/activation/ticket/grant/verify-grant/result receipts；wrong-scope DENY；record-result 後 next waiting 為 B5 seam，T-U01..T-U04 無第二張 AES ticket |

## Active Additive Full-Stack Construction (2026-12-21)

| ID | 狀態 | 證據／退出條件 |
|---|---|---|
| L00 | VERIFIED_LOCAL | `GOAL.md`/`PLAN.md`/`TASKS.md`、`evidence/loops/2026-12-21-fullstack/plan.json`、AES M1 goal/plan/activation receipts |
| L01 / T-U04B / TG-INSTALL-01 | VERIFIED_LOCAL_TOOL_SMOKE | `.toolchain/` ignored 實際安裝/嘗試＋`evidence/toolchain-install/` receipts；7/7 工具 positive/negative/rollback |
| L02 / TG-INSTALL-02 | VERIFIED_LOCAL_CR25_OFF | Pillow/Trimesh/Godogen attempt、CR-25 `DO_NOT_INSTALL_GATED_OFF`、receipts |
| L03 / T-U05 | VERIFIED_LOCAL_HEADLESS | Godot adapter/graybox core、Agent Kit loopback headless 輸入、GUT 7/7、舊 games 回歸 |
| L04 / T-U06 | VERIFIED_LOCAL_FROZEN_HASH | 3D AAF recipe/12 GLB/UV/rig/animation/collision/LOD/provenance；GLB valid/invalid 證據 |
| L05 / T-U07 | VERIFIED_LOCAL_HEADLESS | Windforge Expedition slice 完整 state loop/save/retry/end，背景-only |
| L06 / T-U08 | PARTIAL_LOCAL_HOLD | 本地 GUT/headless journey receipt；PDQS/HG/AD-VQA 獨立 reviewer、native visual/GPU/audio 真機 HOLD |
| L07 / T-U09 | VERIFIED_LOCAL_PRIVATE_SUPPLY_BLOCKED | TG-INSTALL-03 BLOCKED；Windows export/private install/LKG/local inventory 通過，非 formal SBOM/release |
| L08 / T-U10 | PARTIAL_LOCAL_HOLD | 舊兩遊戲回歸 PASS_LOCAL；自然 incident/unseen holdout 未觀察/HOLD |
| L09 / T-U11 | HOLD_PROTECTED_AUTHORITY | protected CI/required-check/formal 權限缺口；不自簽 |
| L10 | VERIFIED_LOCAL_FINAL_PUSH_READBACK | fresh independent review LIMITED→已修 verifier/狀態/rollback；CKRS JIT COMPLETE；95 pytest；secret scan 0 findings；commit `46427a2` push readback 證據在 `evidence/loops/2026-12-21-fullstack/remote-readback.json` |

