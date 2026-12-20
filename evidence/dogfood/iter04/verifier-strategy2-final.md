# Fresh Independent Verifier Receipt — Strategy 2 Final

- Native read-only subagent: `Carver` (`01a294da-5d82-7e71-9189-851ed7983f49`)
- `canonical_writer=false`; verifier made no canonical edits.
- Verdict: **`VERIFIED_LOCAL`** under `TEST_ENV_ONLY` and the declared local trust model.

## Actual checks

- `git diff aedb14c -- src/cnpgp/evolution.py src/cnpgp/checkpoint.py src/cnpgp/cli.py` reviewed; `patch-v3.diff` matches normalized diff.
- Targeted tests `tests/test_resume_integrity*.py`: **9 passed**, exit 0.
- Full Python suite: **54 passed**, exit 0 (run in an isolated temp copy to keep verifier read-only).
- Independent counterexample harness: `ALL_COUNTEREXAMPLES_AND_CONTROLS=PASS`, exit 0.

## Fail-closed counterexamples

| Probe | Result | State after rejection |
|---|---|---|
| rollback wrong checkpoint | `ROLLBACK_CHECKPOINT_MISMATCH` | pointer/journal/receipts unchanged |
| rollback missing checkpoint | `ROLLBACK_CHECKPOINT_MISSING` | unchanged |
| journal missing `checkpoint_digest` → rollback | `ROLLBACK_CHECKPOINT_BINDING_MISSING` | unchanged |
| journal missing `checkpoint_digest` → resume | `RESUME_CHECKPOINT_MISMATCH` | unchanged |
| rehashed checkpoint preserving old ID | `CHECKPOINT_ID_MISMATCH` | unchanged |
| different valid checkpoint ID | `RESUME_CHECKPOINT_MISMATCH` | unchanged |
| negative new strategy counter | `COUNTERS_INVALID` | no resume receipt |
| negative existing strategy / rounds | `COUNTERS_RESET_REJECTED` | no resume receipt |
| `resume_id` traversal/absolute/slash/hidden | `RESUME_ID_INVALID` | no file/receipt |
| valid rollback / valid resume positive controls | success | expected state/receipt |

## Receipt consistency

- `pointer-final.json` = live pointer; current = journal `new_bundle`; generation `12 = 11 + 1`; plan revision 3.
- Live journal `APPLIED`, digest self-consistent; `checkpoint_ref=CKP-ef10c14dde1c2266`, `checkpoint_digest=87df3c...` match bound checkpoint.
- Candidate, admissions, canary rollback, activation, resume, stale-resume denial, bundles, and events are internally consistent.
- Event order: canary-fail rollback → final activation → final resume.

## Declared trust boundary

The local state files are unsigned self-digest records. This verification does not claim resistance to an attacker with simultaneous arbitrary write access to journal + pointer + checkpoint + bundle; that requires an external host-attested/signed anchor and remains `G00 HOLD`. No host attestation, PA-ASES J5, public release, or formal qualification is claimed.
