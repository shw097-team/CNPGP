# Toolchain Installation Rollback (TEST_ENV_ONLY)

All external binaries live only under ignored `.toolchain/installed/`; no
package was installed globally and no game runtime depends on FFmpeg or GUT.

## Rollback sequence

1. Restore `profiles/production/godot-hybrid-3d-active.json` consumers to the
   r4 `profiles/production/godot-hybrid-3d.json` `SELECTED_NOT_QUALIFIED` HOLD
   profile (null lock/receipt).
2. Remove `.toolchain/installed/` (or specific pinned subdirectories) and the
   temporary AppData copies under `.tmp/`; no PATH/registry entries were added.
3. Keep `evidence/toolchain-install/` immutable as failed/success historical
   evidence; do not delete receipts.
4. Re-run `python -B scripts/verify_toolchain_install_adjudication.py` to
   confirm the r4 initial HOLD baseline remains intact.

## Per-tool rollback

- Godot editor/templates: remove isolated directories and temp AppData
  `Godot/export_templates/4.8.stable`; block `T-U05/T-U09` exports.
- Blender/glTF Validator/Trimesh/Pillow: remove isolated directories; freeze
  existing original GLBs by manifest SHA-256 and mark rebuild HOLD.
- GUT: remove addon copy from temporary projects; never installed GdUnit4.
- Godot Agent Kit: remove isolated directory/addon; native headless input or
  manual smoke fallback requires explicit limitation note, never fake PASS.
- FFmpeg: remove isolated directory; runtime has no FFmpeg dependency.
- Godogen: remove isolated selected-skill archive; no scheduler was installed.
- godogen_assets: `DO_NOT_INSTALL_GATED_OFF`; nothing to roll back.

All post-rollback claims remain `TEST_ENV_ONLY`; formal host attestation,
PA-ASES J5, formal provider qualification and publication are not created by
these local tool receipts.
