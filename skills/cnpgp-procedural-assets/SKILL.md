---
name: cnpgp-procedural-assets
description: Use for AAF-CN code-native game asset production: recipe/seed/generator/license provenance, deterministic build cache, malformed/tamper rejection, atomic rebuild, domain validation, and asset manifest evidence.
---

# CNPGP Procedural Assets

## Preconditions

- Approved asset policy/profile, license refs, bounded seed and output budgets.
- External CN-0/CN-1 assets require explicit approval and provenance; never smuggle external media as code-generated.

## Authorized capabilities

- Define schema-validated recipes and deterministic generators.
- Build into staging, verify bounds/hash/domain checks, publish atomically, and reject unsafe/tampered cache.
- Expose asset manifest refs for runtime and observatory.

## Inputs

- Recipe JSON (`recipe_id`, generator, license, source_refs, assets[]), output directory, optional repair flag.

## Outputs

- Generated code-native artifacts + `manifest.json` containing recipe digest, per-file hash/bytes, dimensions, bounds, provenance.

## Scope

- Generators are reusable domain primitives, not game content hard-coded into the core.

## Evidence

- Run `python -B -m cnpgp assets build --recipe ... --out ...` and `assets verify ...`.
- Keep failing/tampered cache raw; do not mask with a green manifest.

## Negative / stop / rollback

- Reject invalid seed/palette/kind, unknown license, duplicate IDs, unsafe paths, non-finite geometry, or tampered cache.
- Use `--repair` only for a rebuildable cache after preserving tamper evidence; rollback is the previous verified manifest/cache.

## Acceptance refs

- G02, CNPGP-AC-03, `generators/svg-glyph-v1.md`.


## R8 Current Entry
- Current AMBP R8: `AMBP/r8/acceptance-cases.tsv`, `AMBP/r8/requirement-coverage.tsv`, `evidence/r8/acceptance/<id>.json`; legacy `AMBP/current/upgrade-cases.tsv` points to per-case `evidence/r8/upgrade/U-Txx.json`.
