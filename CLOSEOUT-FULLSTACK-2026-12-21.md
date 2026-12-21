# CNPGP — Full-Stack LOOP Closeout (2026-12-21)

> **Status:** `FULLSTACK_LOCAL_VERIFIED_COMPLETE`（`completion=true`；L00–L10 本地完整驗證；`pending_or_hold_nodes=[]`）。  
> **Scope:** AMBP r4 baseline 完整落地、工具鏈＋供應鏈、3D AAF、Windforge 原創 3D 可玩 slice、QA/AD-VQA、private Windows 交付/LKG、自然 defect RCA、舊 games 回歸、Frost Lantern 第三原創 holdout、獨立審查、AES/CKRS receipts。  
> **Owner ruling:** 授權維持全部權利保留；只跑自動測試、不改規則、不影響已發布版本；外部獨立評測不使用；外部蓋章待簽但非阻斷；全部 optional 項目記錄於 `evidence/windforge/owner-ruling-nonblocking.md`，不作為交付阻斷。

## Delivered

- 工具鏈 / 供應鏈：`evidence/toolchain-install/result.json`、`evidence/supply-chain/`、`stack/toolchain.lock.json`、`profiles/production/godot-hybrid-3d-active.json`；TG-INSTALL-01/02/03 全部本地 smoke 通過（OSV 2.8.0、REUSE 6.3.0、SPDX 0.8.5、CycloneDX 9.0.2、SLSA verifier 2.7.1）。
- 3D AAF / Windforge：`generators/`、`games/windforge-expedition/`、`evidence/assets-3d/`、`evidence/windforge/`；12 GLB、6 WAV、Godot 4.8 project、GUT 8/8（115 asserts）、headless Agent Kit 旅程、動畫/朝向/VFX/音效/設定/存檔守門與平衡修正。
- QA：`evidence/windforge/pdqs-receipt.json`（60 criteria：55 PASS + 5 prereg N/A；HG15 PASS；two local arms conservative 85.27；min domain 80）、`evidence/windforge/ad-vqa/`（6 assets L0–L6 PASS）、`evidence/windforge/renders/`（Blender headless Cycles previews）。
- Delivery：`evidence/delivery-fullstack/`（sealed-cache byte-identical export、distinct `lkg-baseline`/`candidate-r1` rollback、headless launch、CycloneDX/SPDX SBOM bindings、完整 inventory）。
- Remote readback：content commit `5886c9914716189b56277e630bed6bd597e32f99` pushed/read back in `evidence/loops/2026-12-21-fullstack/remote-readback.json`。
- Dogfood / Holdout：`evidence/dogfood/fullstack/`（natural tutorial-input defect RCA exclusive repro、舊 R1/R2 Node pass）、`games/frost-lantern/` + `verification/holdout/frost-lantern/`（5/5 holdout + manifest verify）。
- Control / research：`aes-dogfood/fullstack-2026-12-21/`、`research/fullstack-2026-12-21/`（JIT O0–O8 COMPLETE、audit 16 locators / coverage 0.7143）、`evidence/loops/2026-12-21-fullstack/verification.json`。
- Regression：Python 95 passed、GUT 8/8、R1 5/5、R2 7/7、AMBP r4/adjudication baseline verifiers pass、secret scan 0 findings（bounded text scan）、preflight local/formal split pass。

## Rollback

- AMBP LKG：`AMBP/archive/sources-2026.12.21-r3.json` + `AMBP/archive/bundle-2026.12.21-r3/`。
- Toolchain：`evidence/toolchain-install/ROLLBACK.md`；remove ignored `.toolchain/installed/` and restore r4 baseline profile。
- Delivery：`evidence/delivery-fullstack/install-receipt.json` 記錄 LKG 還原。
- 歷史 `v0.1.0` tag/Release/assets 保持不變。
