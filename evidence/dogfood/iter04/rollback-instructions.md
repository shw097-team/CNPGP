# Iteration 04 Rollback Instructions

Baseline engine bundle: `61df31f6d3c2546627ff6b739a518eb4689515a9a0e0e387e78de95d911a104f`

Patch bundle: `37aa068a21aff17b507f2a54accf21620a212d40796582ae39b8b9fcd19d271d`

## Rollback triggers

- Canary fail, pointer/bundle digest mismatch, schema mismatch, stale or foreign checkpoint.
- Any Python/Node/browser regression.
- Any change to frozen Oracle/tests beyond the isolated candidate worktree.

## Procedure

1. Quiesce and stop new managed writes.
2. Reconcile any `UNKNOWN` effect before retry; never blind replay.
3. Restore pointer to the baseline bundle using the journal/CAS rollback path.
4. Restore the checkpoint save state and verify its digest.
5. Re-run baseline Python/Node/browser tests and keep the rollback receipt.
6. If the failing invariant still blocks the goal, remain `HOLD`; do not weaken Oracle.

The authoritative executed receipts are under `evidence/dogfood/iter04/`:

- `rollback-canary-fail.json` (expected first rollout rejection)
- `activation.json` (second accepted rollout)
- `resume.json` (same-goal fresh session resume)
