# PACK04 · 施工、驗收與交付（CNPGP-E2E-DOGFOOD）

## 切片 DAG（投影原生 tasks.md，不另立清單）

| 任務 | 依賴 | 退出 |
|---|---|---|
| T01 |  | CKRS JIT COMPLETE + baseline receipts |
| T02 | T01 | real PA bundle + HOLD trace |
| T03 | T02 | CAC/domain schemas + fail-closed profile |
| T04 | T03 | engine core + asset tests green |
| T05 | T04 | evolution/checkpoint/recovery tests green |
| T06 | T05 | evidence/CLI/package tests green |
| T07 | T03 | R1 complete browser journey |
| T08 | T03 | R2 original dissimilar browser journey |
| T09 | T06,T07,T08 | real AES controls + reconcile |
| T10 | T07,T08 | real input/screenshot/console raw |
| T11 | T06,T09,T10 | F/NL/G dispositions + regression |
| T12 | T11 | generic manifest + GitHub remote readback |
| T-U00 |  | baseline commit/tree/scans + r3 archive + source hashes; no missing HOLD |
| T-U01 | T-U00 | AES 0.6.0 versioned compatibility + provider registry hard gates |
| T-U02 | T-U01 | R22-R32 + OIRP + real compiler bundle + CKRS audit |
| T-U03 | T-U01,T-U02 | SBB/acquisition/provider/PDQS schemas + deny-unqualified cases |
| T-U04 | T-U03 | Godot hybrid selected-not-qualified profile; no install/production claim |
| T-U05 | T-U04 | Godot adapter + input/state/replay + graybox (local verified per r7 current truth; GUT 10/10) |
| T-U06 | T-U04,T-U05 | 3D AAF recipe/normals/rig/LOD/golden AD-VQA (local verified; 6 GLB x2 LOD, validator 0 error) |
| T-U07 | T-U05,T-U06 | Windforge vertical slice + content + save/tutorial/UX (local verified; 40/40 gameplay cases) |
| T-U08 | T-U07 | PDQS 60+15HG/GPU/audio/fresh review exact set (local verified; conservative 85.20, HG 15/15) |
| T-U09 | T-U08 | reproducible export/install/rollback/SBOM/store kit (local verified; private Windows delivery/LKG) |
| T-U10 | T-U07,T-U08 | natural B2/B3 separation + unseen holdout + old games regression |
| T-U11 | T-U09,T-U10 | protected required checks CR + final owner decision; never self-sign formal |
| T-R5-00 |  | r4 archive preserved; owner authority recorded; no missing baseline |
| T-R5-01 | T-R5-00 | R01-R44 + R33-R44 turns/contracts/cases/DAG; OIRP no orphan |
| T-R5-02 | T-R5-00 | Current Truth exact-set 100/60/15/33 + explicit baseline/current/claim layers |
| T-R5-03 | T-R5-00 | semantic/RCA/control/SBB/render/art/unattended/governance destructive guards |
| T-R5-04 | T-R5-01 | true Compiler 0.4.0 compile; four PACK + DAG + discovery + digest; scope_state OPEN |
| T-R5-05 | T-R5-01,T-R5-02,T-R5-03,T-R5-04 | r5 verifier + r4 archive validation + failing negative mutation tests |
| T-R5-06 | T-R5-04,T-R5-05 | AES 0.9.0/r10 doctor + CKRS tree + compiler/FDE binding; source version r5; lock/profile hash consistent |
| T-R5-07 | T-R5-04,T-R5-05 | current docs consistent; old handoffs marked historical; current pointer single |
| T-R5-08 | T-R5-06,T-R5-07 | full pytest/Node/verifiers/drift/semantic/coverage audit pass local structural |
| T-R5-09 | T-R5-08 | delivery manifest self-consistent; v0.1.0/v0.2.0 release artifacts unchanged |
| T-R5-10 | T-R5-09 | Main commit, safe credential-helper push, remote main readback equals HEAD; tags unchanged |
| T-R6-00 | T-R5-10 | Freeze r5 archive and authorize r6 full landing |
| T-R6-01 | T-R6-00 | Add R45-R57, R6 acceptance, OIRP atoms and r6 metadata; true Compiler compile |
| T-R6-02 | T-R6-01 | Implement SBB/per-WP grant/unattended/QA/RCA runtime gates |
| T-R6-03 | T-R6-01 | Implement full Windforge loop, 40 cases, GUT and real rendered journey |
| T-R6-04 | T-R6-03 | Hidden/offscreen real GPU capture, 24 frames x2 profiles, window audit |
| T-R6-05 | T-R6-03,T-R6-04 | Dual art profiles, Reference Pack, Golden Art Library, AD-VQA |
| T-R6-06 | T-R6-01,T-R6-02 | Per-WP AES 0.9/r10 E2E and SBB decisions |
| T-R6-07 | T-R6-03,T-R6-04,T-R6-05 | Execution-first PDQS60/HG15/AD-VQA receipt and guard |
| T-R6-08 | T-R6-06,T-R6-07 | Full regression, destructive tests, drift/coverage verification |
| T-R6-09 | T-R6-08 | Store kit, full build, manifest, docs and handoff |
| T-R6-10 | T-R6-09 | Commit, safe push, remote readback, tags immutable |
| T-R7-00 | T-R6-10 | Freeze r6 archive and establish r7 audit-gap goal/plan/tasks |
| T-R7-01 | T-R7-00 | Upgrade art/audio/UX and measure WASAPI audio sync + input latency |
| T-R7-02 | T-R7-01 | Real QA execution commands 60+15, 85/75/80 enforcement, reviewer binding |
| T-R7-03 | T-R7-01 | Lifecycle item-specific receipts, audio-sync/target hardware/build-load evidence |
| T-R7-04 | T-R7-02,T-R7-03 | Full regression, fresh reviewers, negative tests, readback evidence |
| T-R7-05 | T-R7-04 | Update r7 sources and compile true Compiler 0.4.0 bundle; current truth exact |
| T-R7-06 | T-R7-05 | Harden verifiers and tests against threshold downgrade/reviewer None/missing command |
| T-R7-07 | T-R7-06 | Archive integrity, drift audit, full verifier acceptance |
| T-R7-08 | T-R7-07 | Rebuild dist/plugin/manifest/docs and release verification |
| T-R7-09 | T-R7-08 | Commit, safe push, remote readback, clean worktree |
| T-R8-00 | T-R7-09 | Archive r7 immutable and establish R8 authorization/truth baseline |
| T-R8-01 | T-R8-00 | Implement procedural capabilities, canonical provider/SBB schema validation and license closure |
| T-R8-02 | T-R8-01 | Build real procedural evidence and 100 item-specific lifecycle receipts |
| T-R8-03 | T-R8-02 | Execute all 33 U-T and all acceptance cases with per-case raw receipts |
| T-R8-04 | T-R8-03 | Build R8 normative sources, traceability tables, current truth and checkrun contract |
| T-R8-05 | T-R8-04 | Compile R8 bundle with real compiler and rerun per-WP AES 0.11.0 receipts |
| T-R8-06 | T-R8-05 | Update fail-closed verifiers/tests and run full regression |
| T-R8-07 | T-R8-06 | Clean docs/skills legacy refs, rebuild manifest, verify release |
| T-R8-08 | T-R8-07 | Commit, safe push, remote readback, loop closeout |

## 驗收

- `CNPGP-AC-01`：真 PA compiler 產四 PACK、bundle digest 與 HOLD 缺件記錄
- `CNPGP-AC-02`：formal preflight fail-closed；local candidate 明確標示
- `CNPGP-AC-03`：asset 同 seed 重建 deterministic；畸形/tamper/unsafe 拒絕
- `CNPGP-AC-04`：B0-B6 路由；相同 failure 改 label/goal 仍去重
- `CNPGP-AC-05`：RCA 無排他因果回 UNVERIFIED；不得盲升格
- `CNPGP-AC-06`：Oracle/holdout/gate mutation 候選被拒
- `CNPGP-AC-07`：crash 邊界不混合 bundle；UNKNOWN reconcile 不重送
- `CNPGP-AC-08`：canary fail rollback 舊 pointer/game 且 HOLD
- `CNPGP-AC-09`：resume 同 goal key、counters 單調、fresh grant
- `CNPGP-AC-10`：experience 僅已核准、scope/version 適用可查
- `CNPGP-AC-11`：evidence 拒缺案/重複/skip/stale/foreign/tamper
- `CNPGP-AC-12`：R1 光譜港真瀏覽器完成入口→教學→五關/失敗重試→存檔
- `CNPGP-AC-13`：R2 牙衛前哨真瀏覽器完成選隊→決策→自動戰→結算→保存
- `CNPGP-AC-14`：兩遊戲 console/page error 0、截圖 SHA 寫入 manifest
- `CNPGP-AC-15`：AES 真 CLI receipts、UNKNOWN reconcile、stale grant DENY
- `CNPGP-AC-16`：兩異質遊戲共用同一 core digest；profile/game code 隔離，core 無單一遊戲規則
- `CNPGP-AC-17`：installable wheel/zip + clean install/readback + rollback
- `CNPGP-AC-18`：secret scan 0、GitHub remote readback、不是 public release
- `CNPGP-AC-19`：B3 resume 綁定 DOGFOOD：old fail/new pass、第一策略被 verifier 拒絕並回滾、第二策略 applied/resumed、holdout regression 拒 GLOBAL
- `U-T01`：actual repo baseline current version, 54 Python / 12 Node / Edge E2E — same locked core no regressions; count exact baseline cases (not merely count green)
- `U-T02`：strict preflight missing host/J5, local candidate flag — strict DENY, explicit local ceiling; both raw exits
- `U-T03`：CKRS same SemVer different hash, provider hash zero, wrong AES revision — BLOCK; raw version/doctor and expected lock
- `U-T04`：actual same DB import-native→round init→effect, repeated idempotent import — no GOAL_KEY_CONFLICT same mission; different mission same key DENY; restart state readback
- `U-T05`：scope overlap/lease expiry/old PlanRevision/grant replay — DENY no mutation; real disjoint git worktree receipts
- `U-T06`：missing source/retired Owner atom/canonical mismatch; valid OIRP/AMBP — reject missing; true compiler exact four PACK & case map
- `U-T07`：reuse stale license/expired decision / selected but inactive / valid cached R0 — first three HOLD, valid decision readback, no duplicate search/install
- `U-T08`：R2 research 3 rounds; contradictory sources/internal no match — uncertainty & explicit candidate exclusion; no false Verified
- `U-T09`：Godot/Blender/GLB good & malformed; wrong export templates — good import/export, invalid reject; actual logs, signed origin
- `U-T10`：GLB units/pivot/UV/rig/clip/collision/LOD and dependency — invalid asset rejected, deterministic rebuild or frozen output hash
- `U-T11`：generator same recipe/seed and changed seed/inputs — stable output within declared deterministic constraints, cache invalidation; stale digest reject
- `U-T12`：graybox player movement/interact/core loop, win/loss/retry — true inputs and event stream, not test cheat
- `U-T13`：native camera/scene render screenshots/depth & VFX/animation audio sync — real build-bound captures, wrong view/build negative
- `U-T14`：independent AD-VQA with approved original golden/anti-reference — technical/semantic rubric and raw; swapped/ambiguous order hold; hard fail despite high score
- `U-T15`：UI FTUE/menu/pause/settings/keyboard/resize/controller as claimed — no overflow/unreadable, focus navigation, input map correct
- `U-T16`：difficulty/economy/property tests across seed sets — no negative balance/softlock/unfair unavoidable hit; replays
- `U-T17`：save/corrupt save/old schema/restart/retry — backup/recovery/migration proof; malformed reject
- `U-T18`：target machine CPU/GPU/VRAM/frames/loading/audio capture — actual budgets, no headless substitution; raw traces
- `U-T19`：end-to-end clean export Windows full journey — install from exact artifact, stdout/errors/screens/video, exit gracefully
- `U-T20`：PDQS exact 60 + HG15; score 90 but HG failure, domain < floor — deny despite mean; omitted/duplicate/stale/NA unapproved deny
- `U-T21`：fresh independent reviewer/no-repair vs maker or same context — deny self/nonfresh/protected diff; raw verifier receipt
- `U-T22`：tamper/missing/extra/duplicate evidence, wrong subject/oracle, path traverse/symlink — fail closed manifest & local guard
- `U-T23`：B0/B1 vs B2/B3; failure injection and real blocked task classification — only eligible routed evolution; NATURAL status correct
- `U-T24`：controlled RCA two hypotheses with both/no interventions, exactly one cause — ambiguous deny, exclusive repair candidate only
- `U-T25`：crash at prepare/CAS before ack/after readback; UNKNOWN retries — reconcile, no duplicate effect, no mixed pointer, exact rollback
- `U-T26`：checkpoint_digest/ref/old bundle mismatch, rehashed forged ID/bad resume path/negative counter — deny before mutation; fresh grant same goal resumes only
- `U-T27`：frozen unseen game holdout/protected oracle tamper/regression — GLOBAL deny no holdout or leak/regression; old games unchanged
- `U-T28`：supply-chain scan/license/binary tamper/SBOM/external provenance — deny unknown vulnerabilities/rights/manifest mismatch per policy
- `U-T29`：Steam demo page metadata/store survey/content match, package hash — release-ready private only until account/app/review authority
- `U-T30`：workflow fork PR least privilege/no secrets/required-check wrong app or SHA/merge_group — protected readback actual trusted check, nonzero on missing; release disabled
- `U-T31`：delivery manifest/clean install/LKG rollback and no new provider — old release preserved, raw extraction/install/version/readback
- `U-T32`：experience candidate unauthorized/revoked/foreign vs authorized compatible — deny/valid scoped retrieval; record rejected candidates
- `U-T33`：cost/effectiveness measured with no host token telemetry — null NOT_MEASURED; CEE DESCRIPTIVE_ONLY, no claim superiority
- `CNPGP-R5-AC-01`：Current Truth overlay exact-set 100/33/60/15 and layer semantics — current status rows exact and no contradictory current claims
- `CNPGP-R5-AC-02`：QA evidence semantics fail-closed — PDQS PASS↔NOT_RUN and hard-coded guard verdict rejected; valid fixture passes structural only
- `CNPGP-R5-AC-03`：RCA classification and natural provenance — game-local patch cannot B2/B3; missing natural raw remains UNVERIFIED
- `CNPGP-R5-AC-04`：Per-WP AES grant verified before effect — out-of-scope/expired/replayed/no-ticket effects denied
- `CNPGP-R5-AC-05`：SBB/tool decision and provider anti-downgrade — missing decision/unqualified/zero digest/latest pin fails closed; 346/267 coverage exact
- `CNPGP-R5-AC-06`：Background-only real render contract — foreground/physical input/headless draw0/offline preview rejected; real offscreen capture fields required
- `CNPGP-R5-AC-07`：Dual-art and Golden/frame-level AD-VQA — two switchable profiles; per-asset per-layer real-frame refs and Golden refs required
- `CNPGP-R5-AC-08`：Complete Windforge core loop contract — workshop/explore/gather/repair/combat/boss/return loop + 30 cases mapped
- `CNPGP-R5-AC-09`：Unattended bounded autonomy — no-progress/caps/unknown/HOLD/owner-request rules verified
- `CNPGP-R5-AC-10`：Current R8 stack binding AES 0.11.0/r12 + CKRS 0.6.0 explicit tree — doctor/version/tree match; stale 0.9.0 or 0.7.0 rejected as current
- `CNPGP-R5-AC-11`：Handoff/drift/immutability — single current index; r4 archive and v0.1.0/v0.2.0 tags unchanged; remote readback refreshed
- `CNPGP-R5-AC-12`：Governance proportionality/coverage/overclaim — no new scheduler/store/canonical writer; formal/host/J5 claims rejected; optional remain nonblocking
- `CNPGP-R6-AC-01`：F2 switches Painted Frontier/Inked Myth in same build; golden frames differ
- `CNPGP-R6-AC-02`：hidden/offscreen audit background_only; draw_calls>0; 24 captures per profile
- `CNPGP-R6-AC-03`：40/40 gameplay cases + GUT 10/10; real rendered journey reaches END
- `CNPGP-R6-AC-04`：60 criteria + 15 gates + 2 reviewers coherent; no PASS vs NOT_RUN
- `CNPGP-R6-AC-05`：9 WP tickets/grants/ALLOW/DENY/result receipts
- `CNPGP-R6-AC-06`：9 decisions valid; zero digest/latest/state confusion rejected
- `CNPGP-R6-AC-07`：golden frames/hash/metrics + original reference packs + L0-L6 AD-VQA
- `CNPGP-R6-AC-08`：100/33/60/15 exact-set local verified; r4/r5 history immutable
- `CNPGP-R6-AC-09`：no-progress/caps/unknown/publish negative tests fail closed
- `CNPGP-R6-AC-10`：game-local cannot be engine evolution; natural raw/control refs enforced
- `CNPGP-R6-AC-11`：9 real screenshots + keyframe trailer; no Steam claim
- `CNPGP-R6-AC-12`：pytest/Node/GUT/Oracle verifiers/secret scan/release pass
- `CNPGP-R6-AC-13`：commit/push/readback; tags and historical archive unchanged
- `CNPGP-R7-AC-01`：rubric thresholds exactly 85/75/80; two bound reviewers conservative >=85/75/80
- `CNPGP-R7-AC-02`：60 criteria + 15 gates each have command/argv/cwd/exit/raw SHA and validate
- `CNPGP-R7-AC-03`：real WASAPI driver, audio sync skew<=1, >=20 latency samples, target hardware declared
- `CNPGP-R7-AC-04`：100 lifecycle rows each point to evidence/lifecycle/<id>.json with per-item checks
- `CNPGP-R7-AC-05`：R01-R63 coverage; acceptance evidence exists; OIRP unresolved=[]; thresholds aligned
- `CNPGP-R7-AC-06`：R8 regression and immutable delivery — compiler bundle, tests, renders, verifiers, manifest, push/readback, tags and r4..r7 archives unchanged
- `CNPGP-R8-AC-01`：33 U-T upgrade receipts each record real argv/cwd/exit/raw stdout+stderr SHA-256 under evidence/r8/upgrade
- `CNPGP-R8-AC-02`：coverage exact req ids; oracle equals sources expected; all cases/tasks valid and every DAG task referenced
- `CNPGP-R8-AC-03`：all core and R8 acceptance cases executed in R8 with per-case evidence/r8/acceptance receipts; no historical placeholder
- `CNPGP-R8-AC-04`：9 SBB decisions pass acquisition-decision.schema.json via jsonschema; honest Selected state; no Qualified overclaim
- `CNPGP-R8-AC-05`：versioned registry/lock schemas validate; canonical provider records validate provider.schema.json; referenced license coverage 100%
- `CNPGP-R8-AC-06`：terrain/physics/navigation implemented code-native with tests and evidence; 0 DEFER; verify_capability_registry 10/10 gates
- `CNPGP-R8-AC-07`：100 lifecycle receipts hash valid, unique details/ref tuples, broad real file refs
- `CNPGP-R8-AC-08`：old NOT_RUN/HOLD rows classed HISTORICAL_SUPERSEDED; current R8 rows contain no HOLD/NOT_RUN
- `CNPGP-R8-AC-09`：current docs and skills reference R8 entry points and evidence; legacy verifier-state wording corrected
- `CNPGP-R8-AC-10`：AES 0.11.0/r12 readback; CKRS 0.6.0 explicit tree; Compiler 0.5.0 skill+pa-ases runtime; FDE 0.4.0 skill; drift recorded
- `CNPGP-R8-AC-11`：external evaluation/J5/host signature/Steam/OSS license/protected CI listed optional nonblocking; no HOLD; no claim passed
- `CNPGP-R8-AC-12`：r4..r7 archives and tags immutable; R8 bundle compiled; all verifiers/tests green; commit/push/readback
