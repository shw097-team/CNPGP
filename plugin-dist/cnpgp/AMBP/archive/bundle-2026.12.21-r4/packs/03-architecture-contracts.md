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
- **profiles.godot_hybrid_3d**：首個 3D Selected_NOT_QUALIFIED profile；lock/qualification receipt 為 null 時 fail-closed
- **profiles.web_code_native**：保留既有 Canvas/Edge/兩參考遊戲之 Profile C，不被迫遷移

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

## 宿主角色

- Codex native (this session)：Main canonical writer + 3 read-only subagents + local shell；無 protected attestation（LOCAL_RAW_NOT_ATTESTED）
- AES 0.6.0 / AMBP r7 local CLI：GoalBinding / PlanRevision / lane / grant / result / evidence 控制收據；M1 local limited（TEST_ENV_ONLY__NOT_HOST_ATTESTED）
- PA-ASES Blueprint Compiler 0.3.5 / FDE 0.1.1：真四 PACK AMBP 編譯、bundle validate 與 FDE Assure/Deliver 工具鏈（LOCAL_RELEASE_LOCK_READBACK）
- CKRS 0.5.1：OutcomeContract JIT 動態研究、exact lexical search、report audit 與 manifest（TREE_HASH_READBACK__EXACT_LEXICAL_ONLY）
- Microsoft Edge 159.0.4402.72 CDP (local)：既有兩款參考遊戲的真輸入/截圖/console 證據；非 3D/GPU/音訊認證（LOCAL_TESTED_CANDIDATE）
- Godot 4.x / Blender / GUT / glTF Validator / FFmpeg：Godot Hybrid 3D profile 候選 provider 與最小 smoke/rollback 對象（SELECTED_NOT_INSTALLED_NOT_QUALIFIED）
- GitHub shw097-team/CNPGP：既有 public repo；Owner 已授權 v0.1.0 發布歷史，本輪授權推送 AMBP r4 施工基線但不建立新 Release/tag（AUTHORIZED_DELIVERY__NO_NEW_PRODUCT_RELEASE）
