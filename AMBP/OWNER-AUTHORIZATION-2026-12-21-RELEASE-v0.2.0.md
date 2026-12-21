# Owner Authorization — CNPGP v0.2.0 Main Primary Release

- **Owner:** single Owner of this workspace (this session)
- **Date:** 2026-12-21
- **Subject:** CNPGP `0.2.0` in `shw097-team/CNPGP`
- **Owner instruction:** 使用既有 GitHub 憑證，把升級新版升格為主用並發布、併入 `main`，連帶把相關測試證據上推；再把 repo 首頁 `README.md` 與 `AGENTS.md` 對應重構升級。
- **Decision:** promote `0.2.0` to `MAIN_PRIMARY_RELEASED_V0_2_0`; publish tag and GitHub Release `v0.2.0`; integrate on `main`; upload release assets and test evidence.

## Scope and limits

- Historical `v0.1.0` tag, GitHub Release and assets remain immutable.
- Authorized release content: existing CNPGP engine/core, compiled AMBP r4 baseline, toolchain/supply-chain receipts, original assets and games, full-stack QA/delivery/dogfood/holdout evidence, release artifacts and updated README/AGENTS.
- Workspace-rights status remains `LicenseRef-CNPGP-Proprietary-Pending`; no OSS license selection is made.
- Automated tests only; no branch protection, ruleset or required-check rule changes.
- External independent evaluation is not used; J5/host attestation remains optional and non-blocking; no host-attestation or formal-qualification claim is created by this publication.
- Credential is read by a local helper from the workspace-external authorized credential file; it is never written to repo, logs, argv or release assets.
