# CNPGP AMBP r7 Continuation Tasks

| ID | Status | Task | Receipt |
|---|---|---|---|
| C00 | PASS_LOCAL | Rebind goal/PLAN/TASKS and partial-state audit | this folder |
| C01 | PASS_LOCAL | QA runner uses r7 perf budget + command record validation | qa_execution_runner.py, tests |
| C02 | PASS_LOCAL | Game UI/art/content quality upgrade to meet 85/75/80 | code + rerendered frames |
| C03 | PASS_LOCAL | Refresh delivery/art/store/audio/perf/size evidence | evidence/repair-r7-2026-12-22 |
| C04 | PASS_LOCAL | Refresh QA execution-only and all 75 checks | qa/execution-records + raw |
| C05 | PASS_LOCAL | Fix AMBP r7 builder/bundle/refs/lifecycle ordering | AMBP/r7 + bundle digest |
| C06 | PASS_LOCAL | Fresh reviewers A7/B7 meet 85/75/80 (conservative 85.20) | reviewer JSONs |
| C07 | PASS_LOCAL | Final QA receipt + final verifier + lifecycle 100 hashes | verification.json, acceptance doc |
| C08 | PASS_LOCAL | Full regression/build dist/manifest/secret scan (pytest 83, GUT 10/10, gameplay 40/40, Node 5/5+7/7, release verifier, secret scan 0) | final regression logs |
| C09 | PASS_LOCAL | Commit/push/readback; tags/archive immutable; v0.1.0 dist restored; clean worktree | `evidence/repair-r7-2026-12-22/remote-readback.json`, content commit `c994625cd7c7b9a95aa2b1ab410989ea5c9fa0b5` |
