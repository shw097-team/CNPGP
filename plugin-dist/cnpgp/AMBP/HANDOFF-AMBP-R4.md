# HANDOFF — CNPGP AMBP r4（Main-Primary Construction Baseline）

## 1. 一眼看懂

- AMBP revision：`2026.12.21-r4`；狀態 `MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`；`scope_state=OPEN`。
- 主藍圖：`AMBP/MASTER-BLUEPRINT.md`；真編譯 bundle：`AMBP/bundle/`，Compiler 0.3.5，bundle digest `e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e`。
- 授權：`AMBP/OWNER-AUTHORIZATION-2026-12-21-AMBP-R4.md`。此授權只升格 AMBP 為可施工基線，**不是**新軟體版本／tag／Release，也不授權安裝、付費、上架或 formal qualification。
- 核心不重寫：舊 `0.1.0`、兩款 Web 參考遊戲、`games/spectrum-harbor`、`games/neon-tactics` 保留；Godot Hybrid profile 是 additive `SELECTED_NOT_QUALIFIED`。
- 舊 AMBP r3 封存在 `AMBP/archive/`；歷史 `v0.1.0` tag/Release 不改寫。

## 2. 已交付

1. `AMBP/sources.json`：R01–R32、7 個授權附件、OIRP/衝突 turns、52 acceptance cases、24 task DAG（歷史 T01–T12＋r4 T-U00–T-U11）。
2. 真編譯 bundle（四 PACK＋DAG＋discovery），由 `PA-ASES Blueprint Compiler 0.3.5` 產生。
3. OIRP：`OIRP-ATOMS.jsonl`（15 atoms）、`OIRP-COVERAGE.json`、`OIRP-CR-OPEN.md`（CR-01..CR-25）。
4. 機器抽取：`upgrade/lifecycle.tsv` 100、`pdqs.tsv` 60、`hard-gates.tsv` 15、`upgrade-cases.tsv` 33、`provider-matrix.tsv` 346（225+72+49）、`requirement-coverage.tsv`、`source-manifest.json`、`machine/*`（summary/change_plan/checkrun）。
5. 契約/Profile：CAC r4＋schema、5 個新 domain schemas、toolchain lock 硬化、provider registry 投影、Godot Hybrid profile、toolchain profiles。
6. 工具與測試：`extract_upgrade_contracts.py`、`build_ambp_r4.py`、`verify_ambp_upgrade.py`、`cnpgp_domain_guard.py`、`run_ambp_r4_aes_dogfood.py`、`tests/test_domain_guard.py`、`tests/test_ambp_upgrade.py`、preflight 增量。
7. 工具鏈安裝初步裁定：`TOOLCHAIN-INSTALLATION-ADJUDICATION.md`、`upgrade/toolchain-installation-adjudication.json/.tsv`、`contracts/domain/toolchain-installation-adjudication.schema.json`、`scripts/build_toolchain_adjudication.py`、`scripts/verify_toolchain_install_adjudication.py`、`tests/test_toolchain_install_adjudication.py`；三 gate `TG-INSTALL-01/02/03` 全 NOT_RUN。
8. 證據：`evidence/ambp-upgrade-r4/`、`evidence/browser-r4/`、`evidence/toolchain-installation-adjudication/`、`research/ambp-upgrade-r4/`、`aes-dogfood/ambp-r4/`、`verification/AMBP-R4-ACCEPTANCE.md`、`docs/AMBP-R4-UPGRADE-NOTES.md`。AES 原始副本同步在 `C:\Projects\Agent_Workspace\AES_Workspace\cnpgp-dogfood\ambp-r4\`（61 files）。

## 3. 已實跑與未跑邊界

- 已跑：87 Python tests（r4 baseline 77＋install-adjudication 10）、R1 5 Node、R2 7 Node、fresh Edge CDP 15 screenshots、strict preflight deny/local allow、verifier `STRUCTURAL_OK_NOT_FORMAL`、adjudication verifier `ADJUDICATION_VERIFIED_LOCAL_NOT_INSTALL`、CKRS strict report-audit（23 locators、source coverage 1.0）、AES 0.6.0 M1 goal/plan/activation/ticket/grant/verify-grant/result receipts、secret scan 限定 scope 0 findings。
- 未跑／HOLD：Godot/Blender/GUT/FFmpeg/glTF provider 安裝與 smoke、Godot adapter/graybox、3D GLB/rig/LOD、Windforge、native GPU/frame/audio/input journey、PDQS 60/HG 15 目標遊戲案例、AD-VQA 原創 golden/獨立 review、unseen-game holdout、Steam/store、protected CI、formal host/J5、secret scan 全 repo 保證。
- AES seam：T-U00 後 `orchestrate next` 回 `waiting=true/ticket=null`（`RESULT_RECORDED` 非 terminal），T-U01..T-U04 只有 workspace 驗證，無第二張 AES ticket；見 `aes-dogfood/ambp-r4/summary.json` 的 B5 finding，未修改 AES。

## 4. 新 session 快速驗證

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "$PWD\src"
python -B -m cnpgp version
python -B scripts\verify_ambp_upgrade.py --out evidence\ambp-upgrade-r4\verification.json
python -B scripts\verify_toolchain_install_adjudication.py --out evidence\toolchain-installation-adjudication\verification.json
python -B -m pytest -q -rs -p no:cacheprovider
python -B scripts\secret_scan.py --root .
```

`cnpgp version` 應顯示 `version 0.1.0`、`releaseStatus MAIN_PRIMARY_RELEASED_V0_1_0`、`ambpRevision 2026.12.21-r4`、`ambpStatus MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`、`formalQualification false`。`AMBP/bundle/` 不要手改；若要重建，用 `python -B -m pa_ases compile --sources AMBP\sources.json --out AMBP\bundle`，注意 bundle digest 含 created_at 會更新，同步更新 README/MASTER/研究報告並重跑 verifier。

## 5. 後續施工順序

1. **T-U04B / TG-INSTALL-01 provider qualification（先做）：** 依 `AMBP/TOOLCHAIN-INSTALLATION-ADJUDICATION.md` 在隔離路徑實際安裝/嘗試官方 pinned Godot editor + matching export templates、Blender、glTF Validator、GUT、Godot Agent Kit、FFmpeg；填 actual version/commit/digest/origin/license/schemaDigest/smoke+negative/rollback/expiry，更新 lock/profile。任何缺件或無法安裝必須留 `BLOCKED_INSTALL`／具名例外並 HOLD T-U05，不得只停在 T-U04A profile 後直接進 T-U05。`TG-INSTALL-02` 阻擋 T-U06，`TG-INSTALL-03` 阻擋 T-U09。
2. **T-U05/T-U06：** 只在合格 provider + AES/PA grant 下實作 Godot adapter、真輸入/state/replay/export、灰盒；3D AAF GLB/UV/rig/animation/collision/LOD + provenance；不修改舊兩款 Web 遊戲。
3. **T-U07：** 原創 Windforge Expedition vertical slice（1 玩家/2 敵人/1 boss 或終章/2–3 升級/start-tutorial-death-retry-save-end），真 3D 遊玩後才批量內容。
4. **T-U08：** 目標 same-build PDQS 60/HG15、AD-VQA L0–L6、原創 golden/anti-reference、fresh independent reviewer 保守取低；GPU/audio/frame/input 真機 raw；缺任一即 HOLD。
5. **T-U09–T-U11：** reproducible Windows export/install/LKG、SBOM/rights/store kit、自然 game B2/B3 vs fixture/自硬化分欄、第三款 unseen-game sealed holdout、protected required check/AES P8/CI CR；任何外部安裝/付費/發布另行授權。

## 6. 不可越過的紅線

- 不把工具清單/Selected 當安裝、Qualified、Active；Provider 未過 exact lock/smoke/rights/rollback 不得使用。
- 不把 PDQS/AD-VQA guard 當正式遊戲品質或人類偏好；不把 local receipt 當 host attestation/J5。
- 不建立第二 scheduler/task store/canonical writer；不改 AES upstream；不繞過 AES B5 seam。
- 不改寫 `v0.1.0` tag/Release；不把 AMBP r4 升格偷渡為新 product release。
- 失敗 raw、CR、被拒策略保留；同根因最多 2 策略、delivery 3 rounds、engineering loop 5、active children≤3。
