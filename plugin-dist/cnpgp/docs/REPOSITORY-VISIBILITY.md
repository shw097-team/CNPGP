# Repository Visibility Decision

## Decision

On explicit user authorization in the current session, `shw097-team/CNPGP` was changed from **private** to **public** repository visibility.

- Repository: <https://github.com/shw097-team/CNPGP>
- Change: GitHub repository `private=false` / `visibility=public`.
- Verified through unauthenticated GitHub API readback.

## What this does and does not mean

- **Does:** external AI systems and engineering teams can read the repository, history, artifacts, evidence, AMBP, skills, and candidate games without an account-specific grant.
- **Does not:** constitute formal qualification, host attestation, PA-ASES J5, a qualified product release, or an OSS license grant. Source visibility is separate from release and licensing status; `LicenseRef-CNPGP-Proprietary-Pending` remains recorded.
- **Does not:** alter any prior `TEST_ENV_ONLY` / `FORMAL_HOLD` evidence status or authorize distribution of third-party components (for example local Edge/Chrome binaries are not bundled).

## Safety readback

- Secret scan on the repository/worktree is recorded at `evidence/delivery/secret-scan.json`.
- The GitHub credential remains only in the local authorized credential file and was never written to the repository, logs, command arguments, or evidence.
- Prior remote-readback receipts that say `private=true` describe the historical state before this explicit visibility change; the visibility change receipt is `evidence/delivery/repository-visibility-change.json`.
