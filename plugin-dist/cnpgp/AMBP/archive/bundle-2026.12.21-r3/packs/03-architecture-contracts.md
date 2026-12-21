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

## 宿主角色

- Codex native (this session)：Main writer + read-only subagents + local shell（LOCAL_RAW_NOT_ATTESTED）
- AES v0.5.0/r6 local CLI：control ledger / plan revision / round / effect / manifest（TEST_ENV_ONLY）
- Microsoft Edge headless CDP：real browser input, console/error, screenshot（LOCAL_TESTED）
- GitHub shw097-team：private candidate repository delivery（AUTHORIZED_BY_USER_NOT_PUBLIC_RELEASE）
