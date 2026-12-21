# CNPGP — HANDOFF FOR NEW SESSION（v0.2.0 Main Primary Release 2026-12-21）

> **最新版本：** `CNPGP 0.2.0` / `MAIN_PRIMARY_RELEASED_V0_2_0`；tag / GitHub Release `v0.2.0`；Release notes `RELEASE-v0.2.0.md`。  
> **歷史 immutable：** `v0.1.0` tag／Release／assets 不改寫；`AMBP/bundle/` r4 digest `e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e` 不改寫。  
> **Release 證據：** `evidence/release-v0.2.0/`（plan、build、tests、verifiers、install/rollback、secret scan、remote readback）。  
> **遠端發布讀回：** release/tag commit `c1011d9db434d4f435d05bf7bdd2951c48d6bf39`；annotated tag `v0.2.0` object `0dd911cd1e5db19f7c0d9c80e148831db9980089`；GitHub Release id `491169012`；6 個 assets 的 size／digest 全部讀回一致；`evidence/release-v0.2.0/remote-readback.json`。  
> **當前工具鏈權威：** 本次升格使用 AES 0.7.0（AMBP r8）、CKRS 0.6.0、Compiler 0.4.0、FDE 0.2.0；歷史 r4 施工 compatibility pin 保留。  
> **首頁：** `README.md` 與 `AGENTS.md` 已按 v0.2.0 全棧狀態重構。

---

# 歷史 HANDOFF — Full-Stack LOOP Complete 2026-12-21

> 先讀 `verification/FULLSTACK-2026-12-21.md`、`evidence/loops/2026-12-21-fullstack/verification.json`、`TASKS.md`、`research/fullstack-2026-12-21/research-report.md`。  
> **狀態：** `FULLSTACK_LOCAL_VERIFIED_COMPLETE`（`completion=true`；L00–L10 全部本地驗證完成；`pending_or_hold_nodes=[]`）。  
> **證據範圍：** `TEST_ENV_ONLY_LOCAL_STRUCTURAL`；背景-only：新測試只用 `--headless`／背景，不開前景 Godot 視窗、不搶實體鍵鼠。  
> **Owner ruling（2026-12-21）：** 作品授權維持現狀（全部權利保留）；只跑自動測試、不改規則、不影響已發布版本；外部獨立評測不使用；外部蓋章 J5/宿主簽章維持待簽；以上皆非阻斷 optional 待辦（詳見 `evidence/windforge/owner-ruling-nonblocking.md`，勿當阻斷項目重複提醒）。

## 1. 完成狀態

- Repo：<https://github.com/shw097-team/CNPGP>；AMBP baseline 仍 `2026.12.21-r4`、bundle digest `e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e`；歷史 `v0.1.0` tag/Release/assets 未由本 LOOP 改寫。
- TG-INSTALL-01：`PASS_LOCAL_TOOL_SMOKE`（Godot 4.8/templates、Blender 5.3.1、glTF Validator、GUT 9.6.1、Agent Kit 0.2.0、FFmpeg 8.1）。
- TG-INSTALL-02：`PASS_LOCAL_TOOL_SMOKE_WITH_CR25_OFF`（Pillow 13.0.0、Trimesh 5.2.5、Godogen selected skills；`godogen_assets` gated off）。
- TG-INSTALL-03：`PASS_LOCAL_SUPPLY_TOOLS`（OSV-Scanner 2.8.0、REUSE 6.3.0、spdx-tools 0.8.5、cyclonedx-bom 9.0.2、SLSA verifier 2.7.1；正負 smoke + SBOM 產物在 `evidence/supply-chain/`）。
- 3D AAF：6 原創資產 × 2 LOD = 12 GLB，validator 0 error、malformed reject、Pillow/Trimesh smoke；canonical rebuild 10/12、raw hash frozen（manifest 綁定）。
- Windforge Expedition：GUT 8/8（115 asserts）；headless Agent Kit `InputEventKey` 完整旅程、死亡 retry、死亡 F5 禁止覆寫、F9 還原、腐敗存檔拒絕、設定跨 session 還原；動畫 Idle/Attack、朝向、攻擊 VFX、hit 音效、HUD 尺寸修正、水晶實例化、平衡強化。
- QA：PDQS 60（55 PASS + 5 preregistered N/A）、HG15 PASS、兩位 fresh local review arms conservative weighted **85.27**（min domain 80）、6 資產 AD-VQA L0–L6 PASS；`scripts/cnpgp_domain_guard.py` 回 `STRUCTURAL_OK_NOT_FORMAL`。
- Private Windows delivery：sealed import-cache 下 candidate/repro byte-identical EXE/PCK；distinct `lkg-baseline` / `candidate-r1` rollback 成功；CycloneDX/SPDX SBOM、OSV/REUSE/SLSA smoke 齊備。
- T-U10：自然 tutorial-input defect RCA 單變因重現/修補確認；舊 R1 Node 5/5、R2 7/7；第三原創 Frost Lantern holdout 5/5（`verification/holdout/frost-lantern/`、manifest verify）。
- 自動檢查：Python 95 passed、GUT 8/8、Node R1/R2 pass、r4 AMBP/adjudication verifiers pass、secret scan 0 findings（bounded text scan）、local preflight exit0 / formal preflight exit2。
- AES M1：`L01` 真 goal/plan/activation/ticket/grant/verify-grant ALLOW + wrong-scope DENY + result receipt；B5 seam record preserved（`aes-dogfood/fullstack-2026-12-21/`）。
- CKRS：`research/fullstack-2026-12-21/` brief/JIT O0–O8 `COMPLETE`、strict report-audit ok（16 locators、source coverage 0.7143）。
- Remote readback：content commit `5886c9914716189b56277e630bed6bd597e32f99` 已推送 `shw097-team/CNPGP` main 並以 `git ls-remote` 讀回；見 `evidence/loops/2026-12-21-fullstack/remote-readback.json`。

## 2. 快速驗證（背景）

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "$PWD\src"
python -B -m cnpgp version
python -B scripts\verify_fullstack.py --out evidence\loops\2026-12-21-fullstack\verification.json
python -B -m pytest -q -rs -p no:cacheprovider
python -B scripts\secret_scan.py --root .
python -B scripts\run_dogfood_audit.py
python -B verification\holdout\frost-lantern\run_holdout.py
```

Headless 重建（勿移除 `--headless`）：

```powershell
python -B scripts\toolchain_smoke.py
python -B scripts\apply_toolchain_install_result.py
python -B scripts\build_aaf3d.py
python -B scripts\run_windforge_journey.py
python -B scripts\deliver_windforge.py
python -B scripts\build_windforge_qa.py
```

## 3. 重要檔案

- 主要狀態：`GOAL.md`、`PLAN.md`、`TASKS.md`、`evidence/loops/2026-12-21-fullstack/plan.json`、`verification/FULLSTACK-2026-12-21.md`
- 工具鏈：`evidence/toolchain-install/result.json`、`stack/toolchain.lock.json`、`profiles/production/godot-hybrid-3d-active.json`
- QA：`evidence/windforge/pdqs-receipt.json`、`evidence/windforge/ad-vqa/`、`evidence/windforge/renders/`、`evidence/windforge/owner-ruling-nonblocking.md`
- Dogfood/Holdout：`evidence/dogfood/fullstack/`、`verification/holdout/frost-lantern/`、`games/frost-lantern/`
- Delivery/Supply：`evidence/delivery-fullstack/`、`evidence/supply-chain/`
- AES/CKRS：`aes-dogfood/fullstack-2026-12-21/`、`research/fullstack-2026-12-21/`
- 建置：`generators/recipes/windforge-aaf3d-v1.json`、`generators/blender/aaf3d_generator.py`、`generators/blender/render_previews.py`、`generators/windforge/audio_generator.py`、`games/windforge-expedition/`

## 4. 本地與 ignored 邊界

- Ignored：`.toolchain/`（isolated tools/downloads/private delivery binaries）、`.tmp/`、`.godot/`、`__pycache__/`；不可提交 binary。
- 保留：`AMBP/` r4 bundle/archive、歷史 `v0.1.0` 資產、舊 `games/spectrum-harbor` / `games/neon-tactics`。
- 回滾：`evidence/toolchain-install/ROLLBACK.md`、`AMBP/archive/` r3 LKG、`evidence/delivery-fullstack/install-receipt.json`。

## 5. 目前狀態字串

`AMBP_R4_HISTORICAL_BASELINE / FULLSTACK_LOCAL_VERIFIED_COMPLETE / TG_INSTALL_01_PASS_LOCAL / TG_INSTALL_02_PASS_LOCAL_CR25_OFF / TG_INSTALL_03_PASS_LOCAL_SUPPLY_TOOLS / WINDFORGE_HEADLESS_ENGINE_INPUT_JOURNEY_PASS / PDQS_HG_ADVQA_LOCAL_QA_PASS / PRIVATE_WINDOWS_DELIVERY_DISTINCT_LKG_ROLLBACK_PASS / FROST_LANTERN_THIRD_GAME_HOLDOUT_PASS / AUTOMATED_TESTS_PASS_RULES_UNCHANGED / PRODUCT_V0_1_0_IMMUTABLE / BACKGROUND_ONLY`
