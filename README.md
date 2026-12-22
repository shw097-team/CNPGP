# CNPGP — Code-Native Procedural Game Production

**泛用 AI Agent 原創遊戲生產引擎 · Main Primary Release `v0.2.1`**

- Repo：<https://github.com/shw097-team/CNPGP>
- 本版 Release notes：[`RELEASE-v0.2.1.md`](RELEASE-v0.2.1.md)
- 本版 GitHub Release：<https://github.com/shw097-team/CNPGP/releases/tag/v0.2.1>
- 前版歷史 Release（immutable）：`v0.1.0`、`v0.2.0`
- 現行 AMBP r7 驗收入口：[`verification/AMBP-R7-ACCEPTANCE.md`](verification/AMBP-R7-ACCEPTANCE.md)、[`evidence/repair-r7-2026-12-22/verification.json`](evidence/repair-r7-2026-12-22/verification.json)、[`evidence/release-v0.2.1/`](evidence/release-v0.2.1/)

> **版本與證據邊界**
> - Product status：`MAIN_PRIMARY_RELEASED_V0_2_1`；產品版本 `0.2.1`。此版本把 r7 audit-gap full remediation 升格為主用產品發布，並保留 `v0.1.0`、`v0.2.0` 歷史 tag／Release／assets 不改寫。
> - 現行 AMBP construction baseline：`2026.12.22-r7`（`MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`、`scope_state=OPEN`、`CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7`）；真 PA-ASES Compiler 0.4.0 bundle digest `393f3241096759ae797e721c9e51bdd13114408d2cd526632aef7d3344bd5b50`。
> - 證據上限：全部本地結果為 `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`／`TEST_ENV_ONLY_LOCAL_STRUCTURAL`；`host_authenticity_verified=false`、`formal_qualification=false`。
> - 作品授權維持 `LicenseRef-CNPGP-Proprietary-Pending`（全部權利保留），未選定 OSS license。
> - 外部獨立評測、J5／宿主簽章、Steam/store 提交與 protected CI 變更屬外部或 Owner 保留範圍，本版不宣稱完成。

## v0.2.1 核心內容

`0.2.1` 是針對已發布 `0.2.0` 實作缺口的正式修補與主用升格版本，包含：

- **AMBP r7 真編譯藍圖**：63 requirements、83 acceptance cases、56 DAG tasks、24 OIRP atoms；`AMBP/sources.json` → 真 PA-ASES Compiler 0.4.0 → `AMBP/bundle/`（6 members）。r4/r5/r6 archive 完整保存於 `AMBP/archive/`，不作 current。
- **PDQS 85/75/80 強制達標**：原藍圖門檻 `overall>=85`、每適用域 `>=75`、Q02/Q03/Q04/Q06 `>=80` 已恢復並由 validator 強制；兩個 fresh independent local reviewers（A7/B7）皆綁定同一 subject/build digest，**Conservative weighted 85.20、最低域 82、關鍵域最低 84、Hard Gates 15/15 PASS**。
- **真實 execution-first QA**：60 criteria + 15 gates 共 75 條實際命令，逐條保存 `command / argv / cwd / exit / raw stdout SHA-256`；Q11.1–11.5 為 Owner ruling 預註冊 N/A。
- **背景-only 真實渲染與音訊**：隱藏／離屏 Godot 4.8 ANGLE GPU、真實 WASAPI；雙 art profile 各 24 張 1280×720 frames；audio/animation cue sync skew 0；input latency mean 約 `0.18–0.21ms`；mean frame `18.2–18.4ms`、p95 `16.666ms`、約 `54fps`、draw calls `271`。
- **原創遊戲與資產升級**：6 原創 GLB 資產 × 2 LOD；角色／敵人 LOD0 820–1512 triangles，具 `Idle / Attack / Walk / Death` 4 動畫；兩張程序貼圖、雙 shader、2-split shadow、三區專屬場景、HUD bars／選單 overlay、New Expedition replay、pickup/gate/boss 音效。
- **100 lifecycle item-specific evidence**：100/100 列各綁 `evidence/lifecycle/<id>.json`，含 item-specific check、唯一 detail 與證據 SHA-256，不再以通用檔重複填充。
- **Current truth 對齊**：R01–R63 requirement coverage、83 acceptance cases、OIRP unresolved_cr=`[]`（CR-01..31 僅歷史 provenance）、machine summary／rubric thresholds 全為 85/75/80。
- **可重現回歸**：pytest 90 passed（v0.2.1 release 快照 83 + post-release capability-registry 7）、GUT 10/10（313 asserts）、gameplay 40/40、R1 Node 5/5、R2 Node 7/7、secret scan 0 findings、release verifier PASS、private Windows delivery/install rollback PASS。

## 架構與能力

CNPGP 將授權的原創遊戲構想接成可施工、可驗證、可回滾的工程管線：

**意圖／OIRP → GDD → PA-ASES AMBP → AAF-CN 資產 → playable runtime → 真旅程／收益觀測 → Multi-Oracle／PDQS 證據 → 受管 LOOP B 演化與 LKG 交付**

- **Game-neutral core：** `src/cnpgp/` 承擔身分、契約、資產、triage／RCA、checkpoint／evolution、experience、evidence、preflight 與 full-landing runtime gates；不含特定遊戲規則或題材。
- **Profile 隔離：** 遊戲規則與內容住在 `games/<game>/`、`profiles/games/<game>.json`；新增遊戲不污染 core。
- **原創遊戲組合：**
  - `games/spectrum-harbor` — 2D 光譜燈謎（R1）
  - `games/neon-tactics` — 2.5D 戰術自動戰鬥（R2）
  - `games/windforge-expedition` — 3D 行動工坊探索、採集、修復、戰鬥、Boss、撤返、retry、save/load（r7）
  - `games/frost-lantern` + `verification/holdout/frost-lantern/` — 第三原創 sealed holdout
- **八個能力導向 Skills：** `cnpgp`、`cnpgp-game-design`、`cnpgp-ambp-domain`、`cnpgp-procedural-assets`、`cnpgp-game-runtime`、`cnpgp-experience`、`cnpgp-observatory-qa`、`cnpgp-evolution`。

## 目前狀態向量（v0.2.1）

| 維度 | 狀態 |
|---|---|
| package release | `MAIN_PRIMARY_RELEASED_V0_2_1`；tag／GitHub Release `v0.2.1`；wheel + plugin ZIP + full ZIP |
| 前版歷史 | `v0.1.0`、`v0.2.0` tags／Releases／assets immutable；`dist/*0.1.0*` 歷史 dist 保留 |
| AMBP current | `2026.12.22-r7`／`MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`／`CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7` |
| AMBP bundle | Compiler 0.4.0，digest `393f3241096759ae797e721c9e51bdd13114408d2cd526632aef7d3344bd5b50` |
| current stack | AES 0.9.0 / AMBP 2026.12.21-r10；CKRS 0.6.0 tree `6ec12a4d…`；Compiler 0.4.0；FDE Stack 0.2.0 |
| PDQS / HG | conservative weighted `85.20`；domain min `82`；critical min `84`；HG `15/15 PASS` |
| 回歸 | Python `90 passed`（release 快照 83 + post-release 7）；GUT `10/10`（313 asserts）；gameplay `40/40`；R1 Node `5/5`；R2 Node `7/7` |
| render / audio | hidden ANGLE GPU + WASAPI；每 profile 24 frames；audio sync skew `0`；input latency mean `<0.25ms` |
| 交付證據 | `evidence/release-v0.2.1/`、`evidence/repair-r7-2026-12-22/`、`evidence/store-kit/`、`evidence/golden-art/` |
| 外部資格 | host attestation／J5／formal qualification／人類偏好／Steam 提交：`NOT_CLAIMED` |
| 作品授權 | `LicenseRef-CNPGP-Proprietary-Pending`（全部權利保留） |

## 快速開始

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "$PWD\src"

python -B -m cnpgp version
python -B -m pytest -q -rs -p no:cacheprovider -o addopts=
```

閱讀現行狀態：

- [`AMBP/MASTER-BLUEPRINT.md`](AMBP/MASTER-BLUEPRINT.md)
- [`AMBP/current/current-status.json`](AMBP/current/current-status.json)
- [`verification/AMBP-R7-ACCEPTANCE.md`](verification/AMBP-R7-ACCEPTANCE.md)
- [`RELEASE-v0.2.1.md`](RELEASE-v0.2.1.md)
- [`HANDOFF.md`](HANDOFF.md)

## 安裝 v0.2.1

```powershell
# 乾淨 venv 安裝 wheel
python -m venv .venv
.venv\Scripts\python.exe -m pip install --no-index --no-deps dist\wheel\cnpgp-0.2.1-py3-none-any.whl
.venv\Scripts\python.exe -m cnpgp version

# 解壓 plugin ZIP
Expand-Archive dist\cnpgp-0.2.1-plugin.zip -DestinationPath .\plugin-install
python -B .\plugin-install\cnpgp\scripts\cnpgp_cli.py version

# repo plugin tree
python -B .\plugin-dist\cnpgp\scripts\cnpgp_cli.py version
```

詳細 plugin 安裝與 rollback 見 [`docs/PLUGIN-INSTALL.md`](docs/PLUGIN-INSTALL.md)。

## 驗證與背景執行

所有新測試維持背景／headless；不開前景 Godot 視窗、不送實體鍵鼠輸入：

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "$PWD\src"

python -B -m pytest -q -rs -p no:cacheprovider -o addopts=
node --test games\spectrum-harbor\tests\logic.test.mjs
node --test games\neon-tactics\tests\sim.test.mjs
python -B scripts\verify_full_landing.py
python -B scripts\ambp_full_landing_guard.py
python -B scripts\verify_fullstack.py
python -B scripts\verify_toolchain_install_adjudication.py
python -B scripts\verify_release.py
python -B scripts\secret_scan.py --root .
```

Release 證據與 readback 位於 [`evidence/release-v0.2.1/`](evidence/release-v0.2.1/)。

## 建置與交付

```powershell
python -B scripts\build_dist.py
python -B scripts\build_delivery_manifest.py
python -B scripts\verify_release.py --out evidence\release-v0.2.1\release-verification.json
```

當前版本交付物：

- `dist/wheel/cnpgp-0.2.1-py3-none-any.whl`
- `dist/cnpgp-0.2.1-plugin.zip`（archive root = `cnpgp/`）
- `dist/cnpgp-0.2.1-full.zip`
- `dist/SHA256SUMS.txt`
- `dist/ARTIFACTS.json`
- `DELIVERY-MANIFEST.json`

`build_dist.py` 只替換當前 `0.2.1` 產物，保留 `dist/*0.1.0*` 與 `dist/*0.2.0*` 歷史檔。

## AMBP r7 與證據邊界

- AMBP current：`2026.12.22-r7`；`scope_state=OPEN`；bundle 由真 Compiler 0.4.0 從 `AMBP/sources.json` 編譯，不可手改。
- 現行 stack：AES 0.9.0／AMBP 2026.12.21-r10、AES-CKRS 0.6.0 tree `6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1`、Compiler 0.4.0、FDE Stack 0.2.0。
- `stack/toolchain.lock.json` 的 `cnpgp-local-engine` 已綁 `0.2.1` 實際 source-tree digest；`profiles/production/godot-hybrid-3d-active.json` 與 `evidence/toolchain-install/lock-profile-update.json` 同步。
- 所有本地收據為 `TEST_ENV_ONLY`；不是 host attestation、PA-ASES J5、formal qualification、人類偏好或 Steam/store 上架證明。
- 歷史 immutable：`v0.1.0`／`v0.2.0` tags、Releases、assets；`AMBP/archive/` r4/r5/r6 archive；這些歷史不得回寫。
- Secret 不得入 repo、log、argv 或 manifest；推送憑證只由 workspace 外 helper 讀取。

## License

`LicenseRef-CNPGP-Proprietary-Pending` — 見 [`LICENSE-PENDING.md`](LICENSE-PENDING.md)。全部權利保留；本版發布不變更作品授權，亦未選定 OSS license。
