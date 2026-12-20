# CNPGP Architecture

```text
Owner / authorized intent
        ↓
AES fixed control plane (Goal · PlanRevision · Grant · Lease · Effect · RoundGuard · Evidence)
        ↓
CNPGP game-neutral domain engine (this repo)
  ├─ 8 capability skills (entry, design, AMBP, assets, runtime, experience, observatory, evolution)
  ├─ AMBP domain adapter → real PA-ASES Blueprint Compiler
  ├─ AAF-CN procedural recipes → verified asset cache
  ├─ game profiles/runtimes → playable original games
  └─ observatory/multi-oracle → evidence → delivery candidate
        ↓
Blocker triage B0–B6
  B2/B3 → checkpoint → RCA → isolated candidate → exact regression/holdout
        → scoped admission → whole-bundle CAS switch → fresh-grant resume ↓ or rollback/HOLD
```

## 不變量

- 單一 canonical writer (Main)；AES 是唯一受管控制面，CNPGP 不建立 scheduler/task store。
- Core 與 game 分離；遊戲特定資料只在 profile/game/recipe/evidence。
- Checkpoint 是 AES refs 的不可變快照，不是可重寫的第二 ledger。
- RCA 要有 control fail + 多假說 one-variable 排他結果；不足即 `UNVERIFIED`。
- Candidate 不可改 Oracle/holdout/gate/protected paths。
- 版本切換只換 whole bundle；pointer CAS 前必須先 durable `PREPARED`；crash 後從 pointer readback 對帳，不盲目重送。
- 新 session 必須 fresh grant、同 `goal_key`、round/strategy counters 單調增加；否則 rollback/HOLD。
- 只有已授權、未撤銷且 scope/version 相符的 Experience 才可重用。
- 所有本地輸出為 `TEST_ENV_ONLY`；不自動成為正式 qualification 或 public release。

## 模組

| 模組 | 責任 |
|---|---|
| `canon.py` | canonical JSON、SHA-256、嚴格 JSON、相對路徑、Windows reparse/symlink 拒絕、atomic write |
| `preflight.py` | formal fail-closed / explicit local candidate 分流 |
| `assets.py` | `cnpgp.svg-glyph.v1` recipe、seed、deterministic output、cache verify/repair |
| `triage.py` | B0–B6、canonical failure signature、dedup、provenance required |
| `checkpoint.py` | 不可變 checkpoint、tamper、unknown block、save restore |
| `evolution.py` | RCA、candidate、admission、whole bundle、journal/CAS switch、reconcile、resume、rollback |
| `experience.py` | lifecycle、獨立 approval、scope/version query、撤銷 |
| `evidence.py` | exact-set、raw hash/identity、manifest build/verify |
| `identity.py` | core manifest/digest、git identity |

設計參考：`contracts/`, `PLAN.md`, `AMBP/MASTER-BLUEPRINT.md`。
