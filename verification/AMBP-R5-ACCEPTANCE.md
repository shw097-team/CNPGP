# CNPGP AMBP r5 — 自檢、破壞性缺漏、回歸與驗收

> 狀態：`AMBP_R5_STRUCTURAL_VERIFIED_LOCAL`（以 `evidence/ambp-upgrade-r5/verification.json` 與最終 pytest 為準）  
> Revision：`2026.12.21-r5`；bundle digest `5869006a377dc216b458322241fc9d7544e7dbf16e532113738beb55df0a3018`  
> Current stack：AES `0.9.0`／AMBP `2026.12.21-r10`、CKRS `0.6.0` tree `6ec12a4d…`、Compiler `0.4.0`、FDE `0.2.0`  
> 證據上限：`TEST_ENV_ONLY_LOCAL_STRUCTURAL`；`host_authenticity_verified=false`、`formal_qualification=false`。

## 1. 主要檢查

| 檢查 | 結果 | 證據 |
|---|---|---|
| 真 Compiler 0.4.0 從 r5 sources 編譯 | PASS_LOCAL：4 PACK＋DAG＋discovery；scope OPEN；digest `5869006a…3018` 見 bundle | `AMBP/bundle/bundle.json`、`evidence/ambp-upgrade-r5/bundle-info.json` |
| r4 archive 與歷史 baseline 保留 | PASS_LOCAL：r4 bundle digest `e7494047…814e`；sources 32/52/24；舊 100/33/60/15 TSV 未被改寫 | `AMBP/archive/`、`verify_ambp_upgrade.py` |
| sources/OIRP 反向 | PASS_LOCAL_STRUCTURAL：44 requirements、26 turns、8 attachments、64 cases、35 DAG、18 atoms、CR-01..CR-31；無 orphan | `AMBP/sources.json`、`AMBP/OIRP-*`、`AMBP/r5/requirement-coverage.tsv` |
| Current Truth overlay | PASS_LOCAL_STRUCTURAL：current 100/33/60/15 exact-set；PDQS/HG 全 HOLD_SEMANTIC_CHAIN；不把 NOT_RUN 歷史回寫 PASS | `AMBP/current/*`、`AMBP/r5/semantic-audit.json` |
| PDQS/AD-VQA 語義 guard | PASS_LOCAL_STRUCTURAL：現況 55 PASS↔NOT_RUN、15 HG PASS↔NOT_RUN 被偵測為 HOLD；guard 失敗即 fail-closed | `tests/test_ambp_r5_guard.py`、`scripts/ambp_r5_guard.py` |
| RCA/Loop B guard | PASS_LOCAL_STRUCTURAL：tutorial bug 屬 B0 game-local，自然首次觀察 UNVERIFIED；B2/B3 需 shared path＋candidate/admission/activation/resume | `tests/test_ambp_r5_guard.py` |
| Per-WP AES grant/SBB/tool guard | PASS_LOCAL_STRUCTURAL：scope 外/expired/replay/denied ticket、Selected 未 Qualified、zero digest、UNRESOLVED 全拒；346 rows/267 names/12 Selected/255 Named/0 Qualified/0 Active 精確 | `tests/test_ambp_r5_guard.py`、`AMBP/r5/tool-coverage.json` |
| Render/dual-art/unattended/governance guard | PASS_LOCAL_STRUCTURAL：foreground/physical/draw0/offline preview 拒；雙美術 L0–L6 缺層拒；auto_publish/cap 超限/新 scheduler/formal overclaim 拒 | `tests/test_ambp_r5_guard.py` |
| AES 0.9.0/r10 + CKRS matching tree | PASS_LOCAL_STRUCTURAL：固定 `v0.9.0` snapshot doctor ok；CKRS tree `6ec12a4d…`；舊 tree `df2423…` 不符 | `evidence/ambp-upgrade-r5/aes-v090-doctor.json`、`ckrs-v060-version.json` |
| `verify_ambp_upgrade.py` | PASS_LOCAL：`STRUCTURAL_OK_NOT_FORMAL`、errors=[]；source/bundle/OIRP/acceptance/archive/current/guards/stack/tool 全檢 | `evidence/ambp-upgrade-r5/verification.json` |
| Python/Node/existing verifiers | PASS_LOCAL：Python **102 passed**（40.27s，含 r5 guard/verifier destructive 負測）；R1 Node 5/5、R2 Node 7/7；toolchain adjudication verifier、fullstack verifier exit 0；secret scan 980 scanned/0 findings（bounded） | `evidence/ambp-upgrade-r5/pytest.txt`、`node.txt`、`toolchain-adjudication-verification.json`、`fullstack-verification.json`、`secret-scan.json` |
| Tag/release immutability | `v0.1.0` commit `6b82f2c…`、`v0.2.0` commit `c1011d9…` 未移動；不改 tag/assets；r5 content commit `690e846…` 已推送並讀回 | verifier git checks、`evidence/ambp-upgrade-r5/remote-readback.json` |

## 2. 破壞性缺漏測試（R5-NEG-01..12 對應）

- bundle member missing／duplicate／digest／scope HOLD：`tests/test_ambp_upgrade.py::test_sources_attachment_and_bundle_tamper_are_rejected`。
- sources／archive／OIRP／acceptance tamper：`test_archived_r4_and_historical_tsv_tamper_are_rejected`、`test_oirp_orphan_or_bad_quote_is_rejected`、`test_missing_lifecycle_or_r5_case_is_rejected`、`test_acceptance_evidence_or_formal_overclaim_is_rejected`。
- current overlay HOLD→PASS：`test_current_overlay_cannot_turn_hold_into_pass`。
- stack 0.7／舊 CKRS tree：`test_stack_binding_rejects_stale_aes_or_old_ckrs_tree`。
- provider overclaim／zero digest：`test_tool_or_provider_overclaim_and_zero_digest_are_rejected`。
- QA PASS↔NOT_RUN、RCA、per-WP、SBB、render、dual-art、unattended、governance：`tests/test_ambp_r5_guard.py` 各正負測試。

## 3. 仍需保留的 HOLD（不阻斷 r5 AMBP 結構升格）

- QA evidence chain：`HOLD_SEMANTIC_CHAIN`；待重建 execution receipts 與逐條 reviewer verdict。
- AES 0.9.0/r10 per-WP E2E：只有 current binding／contract；需另案 executed Goal/Plan/grant/result。
- 背景離屏真 render、雙美術 Golden/AD-VQA、Windforge 完整 core loop：`NOT_RUN_TARGET`。
- protected CI／ruleset：`NOT_ADOPTED_OWNER_SCOPE`；J5/host、Steam/store、license：optional/nonblocking。
- 所有結果：`TEST_ENV_ONLY_LOCAL_STRUCTURAL`；非 formal qualification。
