# CNPGP Acceptance Matrix（誠實 disposition）

> 狀態用語：`PASS_LOCAL` 只在列出的本地 scope 成立；`PARTIAL_LOCAL` 只完成部分證據；`BLOCKED_FORMAL` 是正式權面不足；`NOT_RUN`/`NOT_OBSERVED` 不計 PASS。所有本地輸出均為 `TEST_ENV_ONLY`、`host_authenticity_verified=false`。

## 1. 十道 Engine Gate（作用域：cnpgp-engine）

| Gate | 狀態 | 實際證據 / 邊界 |
|---|---|---|
| G00 admission | `BLOCKED_FORMAL` / local discriminator pass | formal preflight fail-closed；local candidate explicit flag；AES M1 真 CLI receipts；缺 protected host attestation/J5/formal provider lock |
| G01 intent/AMBP | `PASS_LOCAL_LIMITED` | PA compiler r2 bundle `354addad…5da06` scope OPEN；4 sources、A00–A15 trace、rejected/conflict preserved；無獨立語義逐句 audit |
| G02 AAF | `PASS_LOCAL_LIMITED` | 2 recipes、11 SVG、同 seed deterministic、manifest/cache verify、tamper/unsafe/seed/palette/CN-0 deny；不覆蓋 3D rig/LOD |
| G03 observation | `PASS_LOCAL_BROWSER` | 真 Edge build、15 screenshots + SHA、DOM/HUD/state 對齊；無 camera/tick GPU sync 全面覆蓋 |
| G04 gameplay/runtime | `PASS_LOCAL_SCOPE` | R1 5 關可解/undo/retry；R2 deterministic sim、三小隊、loss branch、save/corrupt recovery；無所有可能遊戲類型 |
| G05 sensory/perf | `PARTIAL_LOCAL` | 原創 SVG/Canvas/WebAudio、p95 advisory 18ms、無 overflow；無獨立人評/實聽/目標 GPU 冷啟動記憶體 |
| G06 player journey | `PASS_LOCAL_BROWSER` | 真 pointer 完成 R1/R2 完整 journey、fail/retry、升級、重載；非人評盲玩 |
| G07 assurance | `STRUCTURAL_LOCAL_ONLY` | pytest/Node/CDP/manifest/exact-set/tamper negative 全綠；非獨立 protected verifier，formal producer 拒 |
| G08 evolution | `PARTIAL_LOCAL` / natural `NOT_OBSERVED` | RCA/checkpoint/candidate/admission/switch/rollback/expiry/dedup tests、真 AES effect reconcile、兩遊戲；自然 B2/B3 未觀察、holdout/F12 未完整 |
| G09 supply/release | `LOCAL_PACKAGE_CANDIDATE_ONLY` | wheel/plugin/full ZIP、hash、clean venv/plugin readback、private LKG rollback、secret scan 0；license pending、無 protected CI/公開發布 |

## 2. F01–F12 Fault Injection / Negative Controls

| ID | 狀態 | 證據 / 說明 |
|---|---|---|
| F01 | `PASS_LOCAL` | bundle tamper/unlisted 與 wrong lock/profile preflight tests；非 host tree |
| F02 | `PASS_LOCAL` | admission expiry/scope/stale、AES M3 no-host deny、verify-grant scope deny |
| F03 | `PASS_LOCAL` | AES `lanes validate` overlapping scope deny raw；engine admission scope tests；非真實 host worktree |
| F04 | `PASS_LOCAL` | Python crash after prepare/pointer + reconcile no duplicate；AES effect UNKNOWN→retry deny→APPLIED |
| F05 | `PARTIAL_LOCAL` | AMBP discovery preserves rejected/conflict/non-goals；無可執行 generic revoked-requirement mutator |
| F06 | `PARTIAL_LOCAL` | 畸形 seed/palette/kind/unsafe path 拒；無 defective rig/visual generator fixture |
| F07 | `PARTIAL_LOCAL` | R2 Execute disabled before decision + real journey；未做 injected broken-menu fixture |
| F08 | `PASS_LOCAL` | R1/R2 corrupt localStorage reload safe；checkpoint tamper/unknown block；Node corrupt save |
| F09 | `PASS_LOCAL` | manifest raw hash mismatch + tamper tests；browser screenshot SHA bound |
| F10 | `PASS_LOCAL` | candidate protected holdout/oracle/gate/workflow mutation rejects |
| F11 | `PASS_LOCAL` | regression test FAIL blocks exact admission；not old natural game defect |
| F12 | `NOT_RUN` | 無 holdout metric runner/退步注入完整流程；不得宣稱 global promotion |

## 3. NL01–NL15 Nested Loop

| ID | 狀態 | 證據 / 說明 |
|---|---|---|
| NL01 | `PASS_LOCAL_STRUCTURAL` | B0 route cannot trigger engine even with confirmed cause |
| NL02 | `NOT_OBSERVED` | 自然 B2/B3 未發生；fixture/triage contract 可測，不作完整 DOGFOOD |
| NL03 | `PASS_LOCAL` | checkpoint seal/verify/restore exact save + tamper |
| NL04 | `PASS_LOCAL` | effect crash before ack → UNKNOWN → reconcile，duplicate pointer writes 0；AES receipt |
| NL05 | `PASS_LOCAL` | insufficient/ambiguous RCA -> UNVERIFIED/patch_authorized false |
| NL06 | `PARTIAL_LOCAL` | old-fail/new-pass exact admission required；無自然引擎缺陷前後實跑 |
| NL07 | `PASS_LOCAL_STRUCTURAL` | regression failure blocks mission-local admission |
| NL08 | `PASS_LOCAL` | protected oracle/holdout mutation rejects + formal attestation denied |
| NL09 | `PASS_LOCAL` | fresh bundle crash reconcile + fresh grant + same goal + counters monotonic |
| NL10 | `PARTIAL_LOCAL` | schema mismatch/old grant rejected；rollback 可讀回；不是自動單一交易救援 |
| NL11 | `PASS_LOCAL` | stable signature/dedup ignores new label/goal |
| NL12 | `PARTIAL_LOCAL` | 兩異質遊戲共享 core digest；無 frozen unseen holdout |
| NL13 | `PASS_LOCAL` | after_prepared / after_pointer crash boundaries never mix bundle；reconcile from readback |
| NL14 | `PASS_LOCAL_OBSERVED_HOLD` | 真 AES plan/RoundGuard `GOAL_KEY_CONFLICT` 重現；AES upstream 未改，B5/CR-16 HOLD + separate DB workaround |
| NL15 | `PARTIAL_LOCAL` | 兩遊戲完整 browser journey + package/venv/plugin readback；無獨立 FDE Deliver/protected sign |

## 4. T01–T40 Minimum Regression（摘要對照）

| T | 狀態 | T | 狀態 |
|---|---|---|---|
| T01 | `PASS_LOCAL` wrong provider/lock deny | T21 | `PARTIAL_LOCAL` advisory rAF only |
| T02 | `PASS_LOCAL` formal deny / local explicit | T22 | `PARTIAL_LOCAL` controls/settings; no audio measurement |
| T03 | `PASS_LOCAL` expiry/scope/replay | T23 | `PASS_LOCAL_BROWSER` |
| T04 | `PASS_LOCAL_DECLARED` SBB/AIKD/OIRP NOT_CONFIGURED | T24 | `NOT_RUN` human blind play |
| T05 | `PARTIAL_LOCAL` provider/path checks; no external providers | T25 | `PARTIAL_LOCAL` no debug hook used; no hidden-state attack tool |
| T06 | `PARTIAL_LOCAL` 20 req mapped; no semantic 100% proof | T26 | `PASS_LOCAL_STRUCTURAL` tamper tests |
| T07 | `PARTIAL_LOCAL` rejected source preserved; no solver | T27 | `PARTIAL_LOCAL` structural parser denies formal claim |
| T08 | `PASS_LOCAL_STRUCTURAL` source conflict recorded | T28 | `PASS_LOCAL_STRUCTURAL` raw hash/PASS test |
| T09 | `PASS_LOCAL` real compiler bundle; duplicate scheduler contract | T29 | `PASS_LOCAL` logs/raw preserved |
| T10 | `PASS_LOCAL` deterministic asset rebuild | T30 | `NOT_RUN` holdout runner |
| T11 | `PASS_LOCAL_LIMITED` seed/bounds; no rig/LOD | T31 | `PARTIAL_LOCAL` private LKG rollback; no provider swap |
| T12 | `PASS_LOCAL_LIMITED` original license ref/no external | T32 | `PASS_LOCAL` AES EXHAUSTED/BLOCKED_UNKNOWN + cap tests |
| T13 | `PASS_LOCAL` tamper + atomic repair | T33 | `NOT_RUN` remote branch/PR protections |
| T14 | `PARTIAL_LOCAL` screenshot build-bound; no tick/camera trace | T34 | `PARTIAL_LOCAL` secret scan/template; not protected CI |
| T15 | `PARTIAL_LOCAL` stale manifest denial; no GPU gate | T35 | `PARTIAL_LOCAL` artifact manifest; no full SBOM/license clearance |
| T16 | `PASS_LOCAL` legal/invalid/repeated input tests | T36 | `PASS_LOCAL_DECLARED` no public release authorized |
| T17 | `PASS_LOCAL_LIMITED` deterministic sim; no render-cadence replay | T37 | `PASS_LOCAL` two dissimilar games shared core |
| T18 | `PASS_LOCAL` save corrupt/reload; no multi-version migration corpus | T38 | `PARTIAL_LOCAL` polished candidate, human review NOT_RUN |
| T19 | `PASS_LOCAL` missing/extra/dup/skip exact-set | T39 | `PARTIAL_LOCAL` manifest/invalid dependencies; no full impact graph |
| T20 | `PARTIAL_LOCAL` original visuals/audio code; no human rubric | T40 | `PASS_LOCAL` protected path mutation reject |

## 5. 測試實跑

- Python：`41 passed`，log `evidence/loops/iter01-python-tests.log`。
- R1 Node：`5 passed`，log `evidence/loops/iter01-r1-node-tests.log`。
- R2 Node：`7 passed`，log `evidence/loops/iter01-r2-node-tests.log`。
- Edge CDP：`PASS`，R1 7 shots + R2 8 shots，console errors 0，`evidence/browser/browser-report.json`。
- AES CLI：M1 activation、grant allow/scope deny、record-result、effect UNKNOWN→reconcile、round cap EXHAUSTED、unknown BLOCKED_UNKNOWN；M1 `ACCEPTED` 是 local structural close，不是獨立 acceptance。原始收據在 `C:/Projects/Agent_Workspace/AES_Workspace/cnpgp-dogfood/run/`。

## 6. 最終裁決

`ENGINEERING_CANDIDATE_TEST_ENV_ONLY / FULL_NATURAL_DOGFOOD_NOT_OBSERVED / FORMAL_HOLD`

- 已交付：泛用 engine candidate、8 skills、真 AMBP、兩款可玩原創遊戲、原始測試/截圖/打包/安裝/rollback/AES receipts。
- 未達成：S5 資格（host/J5/license）、S6 公開發布、自然 B2/B3 修補續跑、完整 F12/holdout、獨立人評/音訊/GPU。不得把本候選陳述成 formal qualification 或 public release。
