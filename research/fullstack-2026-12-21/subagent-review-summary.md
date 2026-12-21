# Independent Read-Only Review Summary

Reviewer context: fresh sub-agent `Carver` (not maker; no edits, no foreground
GUI/mouse/keyboard use). Verdict on the first cut: **LIMITED**, with material
claims verified on disk but verifier depth and status wording too weak.

## Findings Accepted and Fixed

1. **Verifier depth (high):** first `verify_fullstack.py` accepted summary-only
   mutations. Rewritten to require:
   - raw log files and exit/ok/rejected consistency recursively;
   - pinned download hashes and `src/cnpgp` / `contracts/domain` tree digests;
   - lock provider digests vs tool receipts, schema digest, smoke receipt
     digest, rollback binding, profile lock digest and update receipt;
   - manifest/report equality, raw validator report `numErrors==0`,
     malformed-negative report/GLB presence, contact sheet hash, canonical/raw
     rebuild count truthfulness;
   - journey receipt vs report/save fields, raw bridge JSONL presence and
     required Enter/Space/1/F9/R keys;
   - install candidate/rollback PCK/EXE hashes, distinct-version metadata,
     launch stdout version evidence, exported launch stdout and full local
     project inventory vs actual files;
   - optional `require_local_artifacts=True` default checks actual ignored
     delivery binaries in the real repo.
   Added negative tests for raw-log deletion, formal/download tamper, validator
   report tamper, lock digest, bridge log deletion, receipt/save tamper,
   inventory mismatch, plan status missing/cycle and missing local artifacts.
2. **3D rebuild numbers (medium):** corrected to canonical match **10/12** with
   two mismatches (`cinder_hound.lod1.glb`, `mire_colossus.lod1.glb`) and raw
   byte-identical rebuild **5/12**; frozen-hash disposition remains explicit.
3. **Status inconsistency (medium):** plan/TASKS/verifier aligned; aggregate
   status renamed `FULLSTACK_LOCAL_SLICE_VERIFIED_WITH_HOLD` with
   `completion=false`, pending/HOLD nodes listed (`L06`, `L08`, `L09`, and
   `L10` until final push/readback).
4. **Rollback proof depth (low-medium):** delivery now builds distinct
   `lkg-baseline` and `candidate-r1` PCK versions plus two byte-identical
   `candidate-r1` exports; install/backup/rollback launch stdout and PCK hashes
   prove distinct-version rollback, not just same-digest metadata.
5. **TG-INSTALL-03 raw evidence (low):** `where.exe` availability logs saved per
   command under `evidence/toolchain-install/raw/supply-availability-*`.
6. **CKRS/JIT and temp hygiene (low):** JIT advanced to `O8 DONE` /
   `status=COMPLETE`; report-audit re-run (18 locators, source coverage 0.7143);
   `.tmp` cleaned; `test_fullstack.py` clones clean up in `finally`; test
   assertions updated.

## Residual Limits Kept Explicit

- CKRS report-audit still lists 5 whitelisted/ambiguous locator forms due
  whitespace filenames; report Limitations discloses this parser limit.
- `TG-INSTALL-03` remains `BLOCKED_SHARED_AVAILABILITY`; only `where.exe`
  availability logs exist, no formal SBOM/SLSA.
- PDQS/HG/AD-VQA independent review, native visual capture, target GPU/audio
  telemetry, natural incidents, unseen holdout and protected CI remain HOLD.
- Background-only policy means no new foreground window/physical input tests.
