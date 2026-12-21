# AMBP r7 Audit-Gap Remediation Notes (2026-12-22)

- Restored strict PDQS thresholds 85/75/80; validator rejects any downgrade.
- Real execution-first QA: 60 criteria + 15 gates run by `qa_execution_runner.py`; each records command/argv/cwd/exit/raw SHA-256.
- Fresh A7/B7 reviewers bind exact subject/build; conservative weighted 85.20, domain min 82, critical min 84, HG 15/15 PASS.
- R30: real background-only WASAPI audio, event-driven animation sync (2/2, skew 0), input latency, declared local target hardware, mean frame 18.2–18.4ms / ~54fps.
- Assets: 6 original GLBs ×2 LOD, LOD0 820–1512 tris, animations Idle/Attack/Walk/Death; two procedural textures, dual shaders, 2-split shadow, zone props, HUD bars/overlay, New Expedition replay.
- 100 lifecycle rows bind item-specific `evidence/lifecycle/<id>.json` receipts.
- Current truth: R01–R63 coverage, 63 requirements / 83 acceptance / 56 DAG tasks / 24 OIRP atoms; OIRP unresolved_cr=[] with historical CR provenance; r6 archive immutable.
- Remaining scope boundary: local `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`; no formal/host/J5/human/Steam/OSS claim; protected CI unchanged.
