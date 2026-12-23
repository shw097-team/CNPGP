# PACK03 · 架構、契約與宿主（CNPGP-E2E-DOGFOOD）

## 組件

- **cnpgp.preflight**：formal fail-closed 與 local candidate 模式分離
- **cnpgp.assets**：seeded code-native recipe、cache digest、atomic rebuild
- **cnpgp.triage**：B0-B6 路由與 canonical failure signature
- **cnpgp.evolution**：checkpoint/E01-E12/admission/atomic switch/rollback/resume
- **cnpgp.experience**：verified experience registry 與 scoped query
- **cnpgp.evidence**：exact-set、manifest、tamper/stale/foreign 拒絕
- **games/spectrum-harbor**：R1 原創 2D puzzle，完整玩家旅程
- **games/neon-tactics**：R2 原創異質 2.5D tactical autobattler；泛用性 reference，不引用特定遊戲
- **adapters/aes**：呼叫實際 AES CLI / PA compiler；不自造 grant 或 attestation
- **cnpgp.oirp_projection**：授權來源→原意原子→需求/案例反向追蹤；不建立新 DB 或第二 canonical writer
- **cnpgp.work_package**：lifecycle IDs、capability need、acquisition decision、AES grant 與 domain acceptance 的薄交接投影
- **cnpgp.provider_registry**：profile-scoped Named/Selected/Qualified/Active 與 provider qualification lock 投影
- **cnpgp.ad_vqa_pdqs**：AD-VQA 七層責任分類、PDQS exact-set 與局域 structural guard；不冒充 formal/人類偏好
- **cnpgp.domain_guard**：stdlib 結構閘門，驗 same-subject、60/15 exact-set、weights/floor/path/hash；formal 由 AES/PA 原權面
- **profiles.godot_hybrid_3d**：Godot Hybrid 3D profile：現行 active local-smoke profile（15 工具本地 smoke verified、not formal qualified；lock/qualification receipt 缺失時 fail-closed）
- **profiles.web_code_native**：保留既有 Canvas/Edge/兩參考遊戲之 Profile C，不被迫遷移
- **AMBP Current Truth overlay**：合併不可變 r4 baseline 與當前 receipts，輸出 current-status 與 exact-set 對照
- **AMBP r5 semantic/RCA/control guards**：stdlib local auxiliary：對 QA 狀態、RCA 分類、per-WP grant、SBB/tool、render、art、unattended 與治理做 fail-closed 檢查
- **AMBP r5 archive snapshot**：不可變保留 r4 sources/bundle/OIRP/machine/acceptance 以支援回滾與歷史比對
- **AES 0.9.0 FSC control plane**：doctor/closures/tools/capability/EDL；不新增第四 runtime/scheduler
- **cnpgp.full_landing runtime**：SBB/per-WP grant/unattended/QA/RCA fail-closed runtime + CLI
- **Windforge full action-workshop runtime**：三區探索/採集/修復/戰鬥/Boss/撤返/retry/save-load，40 gameplay cases
- **Background real render capture harness**：隱藏/離屏 Godot ANGLE GPU frame 捕獲 + OS window audit + bridge input
- **Dual-art director and Golden library**：Painted Frontier/Inked Myth shaders + real-frame goldens + reference packs
- **Execution-first QA builder/guard**：PDQS 60/HG15/AD-VQA semantic chain + 2 review arms
- **Per-WP AES 0.9 E2E driver**：9 個 M1 單任務 mission 的真實 ticket/grant/ALLOW/DENY/result
- **R7 QA execution runner**：60 criteria + 15 gates real artifact checks executed by subprocess
- **R7 lifecycle evidence builder**：100 item-specific receipts with hashes
- **R7 WASAPI audio/latency runtime**：real audio driver, audio cue sync, input latency, decor/art enhancements

## 契約

- `collaboration`：AES controller required；managed grant 缺失 fail-closed；local candidate 不得升格 formal。
- `asset`：recipe/seed/generator/license/source refs 完整；CN-0/1 需外部核准；cache tamper 拒絕。
- `blocker`：failure signature 由 oracle/subsystem/invariant/minimized input/failure class 決定，不由 label/goal 改寫。
- `checkpoint`：不可變快照並驗 digest；unknown_count > 0 禁止 resume。
- `rca`：控制 + 一次一變量 interventions；恰一個排他支持才 CONFIRMED，否則 UNVERIFIED。
- `candidate`：隔離 immutable bundle；禁止修改 Oracle/holdout/gate/protected 路徑。
- `admission`：獨立 verifier、exact testset、scope/TTL、rollback 必要；MISSION_LOCAL 不變 GLOBAL。
- `activation`：journal PREPARED→CAS replace→readback→effect complete；crash→reconcile，不盲重送。
- `experience`：僅 AUTHORIZED/PINNED 且未撤銷、版本/scope 適用者可檢索。
- `evidence`：manifest 僅相對 POSIX 路徑；hash/bytes 不符、缺件、多檔、stale identity 拒絕。
- `compatibility`：AES 0.6.0/r7 + Compiler 0.3.5 + FDE 0.1.1 + CKRS 0.5.1 為 r4 pin；舊 0.5.0/r6 僅 local legacy cohort，strict same-DB 未重跑前 CR-03 HOLD。
- `oirp`：每個文義原子需 source/hash/locator/quote/owner_role/status/supersedes；缺 source/role fail-closed，AI inferred 不得升為 explicit。
- `sbb_acquisition`：work package 需有效 acquisition decision ref；Named≠選定、Selected≠合格、Qualified≠已核准使用，缺 grant/lock 不得執行。
- `provider`：provider 狀態必綁 exact version/digest/origin/license/schemaDigest/smoke/rollback/expiry；zero hash、目錄字串與布林自簽拒絕。
- `ad_vqa_pdqs`：PDQS 60+15HG exact-set、same build/subject、權重 8/10/16/12/8/14/7/7/6/7/2/3、>=85 且域>=75/critical>=80、HG 全 PASS；缺/重複/stale/tamper/路徑逃逸拒絕。
- `lifecycle_mapping`：100 IDs 必須各有 EXISTS/NOT_APPLICABLE+reason/FAIL 處置；不可空白，設計覆蓋率不得充當 PASS。
- `release_separation`：AMBP 主用可施工 approval 與 CNPGP product release tag/publication/formal qualification 分離；v0.1.0 不可被改寫。
- `current_truth_layering`：historical baseline、current disposition、current claim ceiling 與 evidence ref 分離；exact-set 無漏項；歷史不是現行，現行不可回寫歷史。
- `qa_evidence_semantics`：preregistration、execution、review、aggregate 四分離；PASS 必須有 current execution evidence；NOT_RUN 對 PASS 即 fail-closed。
- `rca_classification`：B0 game-local；B2/B3 僅針對可重現之共用核心/adapter 並具候選/准入/啟用/恢復鏈；自然首次觀察需不可變 raw。
- `per_work_package_grant`：每個 WP 的正副作用前 verify-grant ALLOW；不得以 umbrella ticket 覆蓋其他 scope；UNKNOWN 先 reconcile。
- `sbb_tool_realization`：每 WP 先 CKRS/SBB acquisition decision；Selected/Installed/Qualified/Active 分離；exact pin/digest/license/smoke/rollback/TTL 必備；AES 0.9 TRC/RCC 共用。
- `offscreen_render_capture`：背景-only；無前景窗、無實體輸入；draw_calls>0、真實 frame/audio/timing、process/window audit；不可能即 HOLD。
- `dual_art_delivery`：兩 art profile 可切換且共享 rig；Golden/Reference/anti-reference 與 per-frame AD-VQA；缺 real frame 的主觀層不得 PASS。
- `unattended_loop_guard`：no-progress detector、策略/回合/迭代/子代理上限、UNKNOWN no-retry、Owner 決策機器化；缺權即 HOLD。
- `governance_proportion`：不新增 scheduler/task store/DB/第四 plugin；重用 AES/CKRS/PA；optional/store/external 不阻斷；僅 scope 真變更問 Owner。
- `full_landing_runtime`：src/cnpgp/full_landing.py 執行期 fail-closed SBB/per-WP grant/unattended/QA/RCA；CLI 與 negative tests 必須真跑。
- `real_render_capture`：hidden/offscreen 真實 GPU frame；OS window audit background_only、draw_calls>0、24 frames/profile；headless/Blender preview 拒絕。
- `golden_art_delivery`：Reference Pack + Golden Art Library + L0-L6 逐資產真 frame/rights/reviewer；profiles 同 build F2 可切換且影像 hash 不同。
- `qa_execution_first`：PDQS 60/HG15 每條 execution status/raw/build digest 一致；PASS≠NOT_RUN；N/A 需 prereg authority；兩 fresh review arms 取保守最小值。
- `aes_per_wp_e2e`：F02-F10 各自 mission/ticket/grant/lease/verify ALLOW/DENY/result；不以傘狀票覆蓋；Main 單一 writer。
- `sbb_runtime_gate`：每 WP AcquisitionDecision exact provider pin/digest/license/rights/smoke/rollback/TTL；Selected/Installed/Qualified/Active 分離。
- `local_store_kit_boundary`：真實 rendered screenshots/local copy/trailer 可作 store readiness；不得虛構 AppID、提交或宣稱平台審核。
- `pdqs_blueprint_threshold_enforcement`：overall>=85/domain>=75/critical>=80；validator 拒自訂降門檻；reviewer 必綁 exact subject/build。
- `qa_real_command_evidence`：每條 criterion/gate 有 command/argv/cwd/exit/raw stdout sha；builder 不硬寫 PASS；validator 驗 raw argv/exit。
- `lifecycle_item_evidence`：100 lifecycle 每列指向 evidence/lifecycle/<id>.json，item-specific check + refs hashes。
- `wasapi_audio_sync_input_latency`：WASAPI audio driver、audio/animation cue sync skew<=1、input latency samples mean/p95、local target hardware budget。
- `r7_immutable_history`：r4/r5/r6 archive、v0.1.0/v0.2.0 tags/Release/assets 不改寫。

## 宿主角色

- Codex native (this session)：Main canonical writer + 3 read-only subagents + local shell；無 protected attestation（LOCAL_RAW_NOT_ATTESTED）
- AES 0.9.0 / AMBP 2026.12.21-r10 local CLI：GoalBinding / PlanRevision / lane / grant / result / evidence 控制收據；M1 local limited（TEST_ENV_ONLY__NOT_HOST_ATTESTED）
- PA-ASES Blueprint Compiler 0.4.0 / FDE 0.2.0：真四 PACK AMBP 編譯、bundle validate 與 FDE Assure/Deliver 工具鏈（LOCAL_RELEASE_LOCK_READBACK）
- AES-CKRS 0.6.0 matching tree：OutcomeContract JIT 動態研究、exact lexical search、report audit 與 manifest（TREE_HASH_READBACK__EXACT_LEXICAL_ONLY）
- Microsoft Edge 159.0.4402.72 CDP (local)：既有兩款參考遊戲的真輸入/截圖/console 證據；非 3D/GPU/音訊認證（LOCAL_TESTED_CANDIDATE）
- Godot 4.x / Blender / GUT / glTF Validator / FFmpeg：Godot Hybrid 3D active local-smoke toolchain (15 tools local verified, not formal qualified)（LOCAL_TOOL_SMOKE_VERIFIED_NOT_FORMAL）
- GitHub shw097-team/CNPGP：既有 public repo；Owner 已授權 v0.1.0 發布歷史，本輪授權推送 AMBP r4 施工基線但不建立新 Release/tag（AUTHORIZED_DELIVERY__NO_NEW_PRODUCT_RELEASE）
- AES 0.9.0 / AMBP 2026.12.21-r10 local source CLI：doctor/binding readback; closure/tools/capability/EDL contracts; no second scheduler（LOCAL_VERIFIED_READBACK_NOT_ATTESTED）
- PA-ASES Blueprint Compiler 0.4.0 / FDE 0.2.0：true four-PACK r5 bundle compile and local bundle validation（LOCAL_RELEASE_SOURCE_READBACK）
- AES-CKRS 0.6.0 matching tree：authorized research/evidence semantics; plugin tree 6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1（VERIFIED_READBACK_LOCAL）
- GitHub shw097-team/CNPGP：main push and remote readback for AMBP r5; no new product release（OWNER_AUTHORIZED_PUSH__NO_TAG_OR_RELEASE）
- Windows hidden/offscreen Godot 4.8 ANGLE OpenGL3 (NVIDIA GeForce GTX 1080)：real rendered frame capture for Painted Frontier and Inked Myth（VERIFIED_LOCAL_RENDER）
- GitHub shw097-team/CNPGP：AMBP r6 full-landing push/readback; no new tag/release（OWNER_AUTHORIZED_PUSH__NO_TAG_OR_RELEASE）
- Windows hidden/offscreen Godot 4.8 ANGLE + WASAPI：real rendered/audio/input-latency capture for r7（VERIFIED_LOCAL_RENDER_AUDIO_LATENCY）
- GitHub shw097-team/CNPGP：r7 audit remediation push/readback; no new tag/release（OWNER_AUTHORIZED_PUSH__NO_TAG_OR_RELEASE）
