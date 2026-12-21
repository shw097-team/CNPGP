# CNPGP Task List

狀態用語：`PENDING`、`READY`、`RUNNING`、`VERIFIED_LOCAL`、`BLOCKED`、`FAILED`、`HOLD_SCOPE`。本表由 Main 更新。

| ID | 狀態 | 證據 |
|---|---|---|
| T01 CKRS research + generic scope + baseline | VERIFIED_LOCAL | `research/cnpgp-e2e/` JIT COMPLETE、`docs/SCOPE-GENERIC.md`、AES doctor/CKRS binding |
| T02 real AMBP compile | VERIFIED_LOCAL | `AMBP/bundle/` r2 OPEN、digest 354addad… |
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

