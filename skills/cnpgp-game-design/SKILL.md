---
name: cnpgp-game-design
description: Use to turn authorized user intent into a playable, genre-appropriate GDD and design-gap ledger for any original game. Covers product pillars, core loop, failure/retry, economy, AI, content, UX, accessibility, and measurable constraints without hard-coding a single game.
---

# CNPGP Game Design

## Preconditions

- An authorized intent corpus and the destination game profile are known.
- Do not copy unlicensed characters, levels, audio, or rules from reference games.

## Authorized capabilities

- Classify intent as `explicit`, `inferred`, `missing`, `conflict`, `rejected`, or `delegation`.
- Propose genre-appropriate player actions, world/content rules, camera/input, feedback, save model, and quality contracts.
- Resolve engineering details within granted scope; raise core-experience or irreversible decisions as `OWNER_DECISION_REQUIRED`.

## Inputs

- Authorized turns/attachments, platform targets, audience, session length, quality bar, asset rights.

## Outputs

- `decision-ledger`: stable IDs, source locators, precedence, status, supersedes.
- `GDD`: pillars, core loop, state/action contracts, content inventory, failure/retry, persistence, UXR/accessibility, art/audio direction, performance budgets.
- `design-gaps`: class (coverage/rule/state/interaction/experience/technical/acceptance), resolution, authority level D0–D4.
- Each action has precondition, legal/illegal behavior, feedback, and save consequence.

## Scope

- This skill defines product semantics; it does not invent engine grants, hidden test authority, or edit frozen requirements.

## Evidence

- Preserve source span + short quote + decision + acceptance ID for every active or revoked requirement; unverifiable intent stays `UNKNOWN`.

## Negative / stop / rollback

- Stop at unresolved mandatory conflict, missing authority, or unlicensed asset plan.
- Revoke a decision only by appending a revision with `supersedes`; never erase history.
- Roll back to the previous active GDD revision and invalidate dependent evidence.

## Acceptance refs

- G01, CNPGP-R02/R03/R04, `AMBP/intent-ledger.tsv`.


## R8 Current Entry
- Current AMBP R8: `AMBP/r8/acceptance-cases.tsv`, `AMBP/r8/requirement-coverage.tsv`, `evidence/r8/acceptance/<id>.json`; legacy `AMBP/current/upgrade-cases.tsv` points to per-case `evidence/r8/upgrade/U-Txx.json`.
