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
| T-U04B / TG-INSTALL-01 | NOT_RUN / HOLD | 實際安裝/嘗試 7 個 Godot Hybrid 必需工具、checksum/license/smoke/rollback、更新 lock/profile；未過 **HOLD T-U05**；不得以 Selected/profile 冒充安裝 |
| TG-INSTALL-02 | NOT_RUN / HOLD | T-U06 前 Pillow/Trimesh/Godogen 安裝/嘗試與 godogen_assets CR-25 裁定 |
| TG-INSTALL-03 | NOT_RUN / HOLD | T-U09 前 OSV/REUSE/SPDX/CycloneDX/SLSA 共用供應鏈可用性收據或具名 BLOCKED |
| T-U05–T-U11 | NOT_RUN / HOLD | 後續 Godot adapter/3D AAF/Windforge/native PDQS/delivery/holdout/protected CI；缺 provider qualification、AES/PA grant 或外部授權即 HOLD |
| AES-M1-T-U00 | LOCAL_TEST_ENV_ONLY | 真 AES 0.6.0 goal/plan/activation/ticket/grant/verify-grant/result receipts；wrong-scope DENY；record-result 後 next waiting 為 B5 seam，T-U01..T-U04 無第二張 AES ticket |

