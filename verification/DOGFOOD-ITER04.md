# Iteration 04 — 自然 B3 DOGFOOD：Resume / Rollback Checkpoint Binding

> 範圍：`TEST_ENV_ONLY_LOCAL_STRUCTURAL`。這是在真實 CNPGP 專案 hardening 任務中由新 Oracle 發現的實際 B3 缺陷，不是人工植入的故障；但仍不是 host-attested 或正式 qualification。

## 1. 基線與實際故障

- 基線 commit：`aedb14cecd056fa46470e62f586f3d693567e091`。
- 新 Oracle v1：`tests/test_resume_integrity.py`（SHA-256 `a7f795f…c5e8c`）。
- 舊版 `resume_from_checkpoint` 的守衛：

```python
if pointer["current"] != checkpoint["old_bundle"] and journal["state"] != "APPLIED":
```

前一分支已確保 `journal["state"] == "APPLIED"`，因此右側恆 false；舊版完全接受：

1. 來自另一個 `old_bundle` 的合法 checkpoint；
2. 同 `old_bundle` 但不同 `checkpoint_id` 的另一顆合法 checkpoint。

兩個新 Oracle tests 在基線 `FF`（exit 1）：`evidence/loops/iter04-rca/old-fail.log`。

## 2. 排他 RCA（E03–E05）

- `evidence/loops/iter04-rca/rca.json`：`CONFIRMED`，root cause = `H1_CHECKPOINT_JOURNAL_MEMBERSHIP`。
- 控制：基線 `FF`（exit 1）。
- H1：同時檢查 `old_bundle` 與 `checkpoint_id` ownership -> `2 passed`（exit 0）。
- H2：只檢查 `old_bundle`，仍可換同 bundle 的另一顆 checkpoint -> `1 passed / 1 failed`（exit 1）。
- 原始 logs：`control.log`, `h1.log`, `h2.log`；摘要 `controlled-experiments.json`。
- Blocker：`BLK-61b5d8d7dc74fbed`、signature `61b5d8d7…523452`、class `B3`。

## 3. 獨立 verifier 推翻了兩個過早修補

### Strategy 1 — 只加 membership 檢查

- Candidate `CND-6d310452251279bf`、bundle `37aa068a…19d271d`。
- 第一次 self demo 已 activation/resume，但 fresh verifier lane（native subagent `Popper`）拒絕：
  - 保留 `checkpoint_id`、修改 save state 並重算 `save_digest`/`checkpoint_digest`，仍可 `RESUMED`；
  - `strategies_used` 可塞負 counter；
  - `resume_id="../../escaped-receipt"` 可寫到 `resumes/` 之外。
- 重現 log：`incomplete-fix-v2-fail.log`（三個新 Oracle tests `FFF`）。
- 立即 `rollback_verifier_reject` 回基線，rollback receipt `rollback-verifier-reject.json`；未承認此 candidate。

### Strategy 2a — full digest + counter/path hardening，但 rollback 仍 fail-open

- Candidate `CND-7fc2c1f0aef8b275`、bundle `07f520b5…1ccc9af`；Oracle v2 新增 `test_resume_integrity_v2.py`。
- 第二個 fresh verifier lane（native subagent `McClintock`）拒絕：
  - rollback 先做 pointer CAS，之後才檢查 checkpoint；錯 checkpoint 使 pointer 回舊版但 journal 尚 `APPLIED`，無 receipt；
  - checkpoint 檔案缺失時 rollback 仍完成；
  - 舊 journal 沒有 `checkpoint_digest` 時 rollback 跳過檢查；
  - 若攻擊者可同時任意重寫 journal+pointer+checkpoint+bundle，未簽章 self-digest 無法抵抗（此為無 host anchor 的信任邊界，保持 HOLD）。
- 重現 log：`v3-against-rejected-strategy2-fail.log`（3 個 rollback tests fail）；立即 rollback 回基線，`strategy2/rollback-verifier-reject.json`。

## 4. Strategy 2 final — fail-closed 修補

Fresh read-only verifier lane（native subagent `Carver`, `01a294da-5d82-7e71-9189-851ed7983f49`）對本版判決 **`VERIFIED_LOCAL`**：9/9 targeted tests、54/54 full tests、獨立反例 harness 全部 fail-closed 且 pointer/journal/receipts 不變；正式 receipt 見 `evidence/dogfood/iter04/verifier-strategy2-final.md`。此判決不覆蓋「同時任意改寫 journal+pointer+checkpoint+bundle 的 root attacker」信任邊界。

Oracle v3 新增 `test_resume_integrity_v3.py`（4 個 rollback/journal fail-closed tests）；Oracle v3 digest `230c9767…0d96a3b`。

實際變更（`evidence/dogfood/iter04/patch-v3.diff`）：

1. `verify_checkpoint()` 驗 `checkpoint_id == CKP-<canonical digest prefix>`，拒同 ID 重算。
2. Switch journal 保存完整 `checkpoint_digest`；`resume_from_checkpoint()` 比對 `checkpoint_digest`、`old_bundle`、`checkpoint_ref`、goal/grant/schema/counters；缺 digest fail closed。
3. `rollback` 在 **任何 pointer mutation 之前** 驗完整 checkpoint binding、存在性、digest、ID、`old_bundle`；缺 journal digest/檔案/不匹配一律拒，pointer 與 journal 不變。
4. 拒絕負 strategy counter；`resume_id` 只能是安全 basename。
5. `evaluate_holdout` / GLOBAL admission gate：主指標需達 margin、hard metrics 不得退化、洩漏/污染拒絕。

實際舊→新同 Oracle：

- v1：`old-fail.log` `FF` → `new-pass-strategy2.log` `2 passed`。
- v2：`incomplete-fix-v2-fail.log` `FFF` → `v2-pass.log` `3 passed`。
- v3：`v3-against-rejected-strategy2-fail.log` 3 failed → `v3-pass.log` `4 passed`。
- 全量：`iter04-python-tests-final.log` **54 passed**；R1 Node **5 passed**；R2 Node **7 passed**；Edge CDP **PASS** 15 screenshots / console errors 0。

## 5. E01–E12 對照

| E | 實際交付 |
|---|---|
| E01 | B3 blocker record + stable signature + raw evidence |
| E02 | 真實 checkpoint CKP-ef10c14dde1c2266（r1/r2；`unknown_count=0`；rollback/策略歷史保留） |
| E03 | 實際 code/oracle/experiment refs；CKRS evidence 原則，無 web RCA 冒充 |
| E04 | 基線 `aedb14c` 隔離重現 old fail |
| E05 | control/H1/H2 排他實驗 -> `CONFIRMED` |
| E06 | AMBP r3 新增 R21/AC-19；Plan/Grant 概念 scope 對照 |
| E07 | 隔離 candidate + minimal patch，未改 Oracle 讓候選自過 |
| E08 | 同 Oracle old fail → new pass；兩次 verifier reject 被保存 |
| E09 | 全 Python/R1/R2/Edge regression |
| E10 | 本地 holdout fixture：primary 0→1、hard regression 拒收；非獨立 qualification |
| E11 | Mission-local admission、scope、expiry、verifier/signer refs；canary-fail rollback 後再核准 |
| E12 | fresh grant + 同 goal_key + rounds=2/strategies=2 + pointer 新 bundle；stale resume `RESUME_CHECKPOINT_MISMATCH` |

## 6. 真實收據

- `evidence/dogfood/iter04/strategy2-final/rollback-canary-fail.json`：第一次 rollout `ROLLED_BACK_CANARY_FAILED/HOLD`。
- `evidence/dogfood/iter04/strategy2-final/activation.json`：`ACT-3f8b0931ff21a0e6`、`APPLIED`。
- `evidence/dogfood/iter04/strategy2-final/resume-stale-denied.json`：stale checkpoint 被拒。
- `evidence/dogfood/iter04/strategy2-final/resume.json`：`RES-52680c332db824eb`、`RESUMED`、同 goal `0f2f85b7…5dcff7e`、rounds 2、strategies 2。
- `evidence/dogfood/iter04/strategy2-final/pointer-final.json`：新 bundle `0d2dadf4…e24d951`、generation 12。
- `evidence/dogfood/iter04/holdout-allowed.json`：`PROMOTE_ALLOWED`，primary delta 1.0。
- `evidence/loops/iter05-holdout-regression-rejected.json`：`HOLDOUT_REGRESSION`，候選退步硬指標被拒。
- Experience：`EXP-0dbeb7259b8d552b`（AUTHORIZED、query hit 1）；前兩個被拒 experience 已 REVOKED。

## 7. 信任邊界 / 不足

- 此 dogfood goal 是實際 CNPGP hardening 任務，不是玩家端遊戲任務；可證 B3 可重用引擎能力修補與同一 Goal 續跑，但不冒稱玩家 incident。
- 本地 state 是未簽章檔案；可抵抗 stale/偽造 checkpoint、單邊 journal/checkpoint 改寫、rollback partial mutation；不能抵抗同時任意重寫 journal+pointer+checkpoint+bundle 的 root attacker；這需要 protected host anchor，維持 G00 HOLD。
- 本地 holdout fixture 不是獨立 unseen game holdout；GLOBAL/formal promotion 仍 NOT_AUTHORIZED。
