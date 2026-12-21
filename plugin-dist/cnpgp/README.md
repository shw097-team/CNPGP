# CNPGP — Code-Native Procedural Game Production

**泛用 AI Agent 原創遊戲生產引擎 · Main Primary Release `v0.2.0`**

CNPGP 把授權的原創遊戲構想接成可施工、可驗證、可回滾的工程管線：
**意圖 → GDD → PA-ASES AMBP → AAF-CN 資產 → playable runtime → 真旅程／玩家觀測 → Multi-Oracle／PDQS 證據 → 受管 LOOP B 演化與 LKG 交付**。

- Repo：<https://github.com/shw097-team/CNPGP>
- 本版 Release notes：[`RELEASE-v0.2.0.md`](RELEASE-v0.2.0.md)
- 本版 GitHub Release：<https://github.com/shw097-team/CNPGP/releases/tag/v0.2.0>
- 歷史 immutable Release：`v0.1.0`（tag、Release、assets 不改寫）
- 全棧驗收入口：[`verification/FULLSTACK-2026-12-21.md`](verification/FULLSTACK-2026-12-21.md)、[`evidence/release-v0.2.0/`](evidence/release-v0.2.0/)、[`HANDOFF.md`](HANDOFF.md)
- Session 結案／移交：[`CLOSEOUT-v0.2.0-2026-12-21.md`](CLOSEOUT-v0.2.0-2026-12-21.md)、[`HANDOFF.md`](HANDOFF.md)

> **版本／證據邊界**
> - Product status：`MAIN_PRIMARY_RELEASED_V0_2_0`；`0.2.0` 是把已本地驗證的全棧能力升格為主用產品版本，並保留歷史 `v0.1.0` 發布不變。
> - 證據範圍：`TEST_ENV_ONLY_LOCAL_STRUCTURAL`；`host_authenticity_verified=false`、`formal_qualification=false`。本地證據不是宿主認證、PA-ASES J5 或正式 provider qualification。
> - 作品授權：`LicenseRef-CNPGP-Proprietary-Pending`（全部權利保留）；本次升格不選定 OSS license。
> - Owner ruling：自動測試不改 repo 規則／branch protection／required checks；外部獨立評測不使用；J5／宿主簽章、作品授權與 store 上架屬可選非阻斷待辦，不阻斷本地完整使用。

## v0.2.0 的重點

`0.2.0` 不是重寫通用 core，而是把前序 full-stack LOOP 已落地的能力正式收入主用版本：

> **版本註：** 以下為 v0.2.0 發布時的歷史摘要；目前可執行施工基線已是 **AMBP r6 Full-Landing Local**（見下方「目前狀態向量」與 `AMBP/current/`）。r4/r5 bundle 封存在 `AMBP/archive/`，不可改寫；v0.2.0 發布時記錄的 PDQS/QA 在 r6 已由 execution-first evidence chain 重建（`evidence/windforge/pdqs-receipt.json`），不再以舊 r5 HOLD 作 current。

- **AMBP 施工基線**：目前為 r6 `2026.12.21-r6`（Compiler 0.4.0，bundle digest `e14fa2458109a3f455c4ded828c20ac41652cbfe77f382b7c4dac39ba91ef29a`）；r5（bundle digest `5869006a377dc216b458322241fc9d7544e7dbf16e532113738beb55df0a3018`）與 r4（Compiler 0.3.5，digest `e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e`）已封存 `AMBP/archive/`。
- **隔離工具鏈與供應鏈**：Godot 4.8 + matching templates、Blender 5.3.1、glTF Validator 2.0.0-dev.3.10、GUT 9.6.1、Godot Agent Kit 0.2.0、FFmpeg 8.1、Pillow 13.0.0、Trimesh 5.2.5 + NumPy 2.4.6、Godogen selected skills，以及 OSV-Scanner 2.8.0、REUSE 6.3.0、spdx-tools 0.8.5、cyclonedx-bom 9.0.2、SLSA verifier 2.7.1。工具只在 ignored `.toolchain/`，不隨 repo 散布；`godogen_assets=DO_NOT_INSTALL_GATED_OFF`。
- **原創 3D 資產管線**：`windforge_scout`、`cinder_hound`、`slag_sentry`、`mire_colossus`、`aether_crystal`、`forge_gate` 共 6 資產 × 2 LOD = 12 GLB；glTF Validator 0 error、malformed reject、canonical rebuild 10/12 並以 frozen SHA-256 manifest 約束。
- **Windforge Expedition**：Godot 4.8 原創 3D vertical slice；GUT 8/8（115 asserts）；headless Agent Kit loopback 真 `InputEventKey` 旅程涵蓋 title→tutorial→stage cycles→boss→3 upgrades→END、死亡 retry、死亡 F5 禁止覆寫、F9 還原、壞存檔拒絕、設定持久化與還原。
- **本地 QA**：PDQS 60（55 PASS + Q11.1–Q11.5 preregistered N/A）、HG15 PASS、兩位 fresh local review arms 保守加權 **85.27**（min domain 80）、AD-VQA 6/6 資產 L0–L6 PASS；guard 固定 `STRUCTURAL_OK_NOT_FORMAL`。
- **Private Windows delivery**：sealed import-cache 下候選／重現 EXE、PCK byte-identical；distinct `lkg-baseline`／`candidate-r1` 私人安裝、headless launch、LKG rollback 與 inventory 綁定；本機 binaries 留在 ignored `.toolchain/delivery/`。
- **Dogfood／Holdout／回歸**：自然 tutorial-input defect 單變因 RCA；舊 R1/R2 Web 遊戲回歸 PASS；第三原創 Frost Lantern 5/5 sealed holdout + manifest verify；AES M1 真實收據與 CKRS research audit 保留。
- **供應鏈證據**：CycloneDX / SPDX / OSV / REUSE / SLSA 工具正負 smoke 與本地 SBOM 證據在 `evidence/supply-chain/`；不是自簽 formal provenance。

## 為何是泛用引擎，而不是單一遊戲工具

- **Game-neutral core**：`src/cnpgp/` 只承擔身分、AMBP、契約、程序化資產、triage／RCA、checkpoint／evolution、experience、evidence、preflight；不寫入特定遊戲規則、角色、關卡或品牌。
- **Game profiles 隔離**：遊戲規則住在 `games/<game>/` 與 `profiles/games/<game>.json`；新增遊戲不修改 core。
- **三個原創遊戲 + 一個 holdout 證明異質性**：
  1. `games/spectrum-harbor` — 2D 光譜燈謎（R1，5 Node tests）；
  2. `games/neon-tactics` — 2.5D 戰術自動戰鬥（R2，7 Node tests）；
  3. `games/windforge-expedition` — 3D Godot vertical slice（headless Engine Input journey、GUT 8/8）；
  4. `games/frost-lantern` + `verification/holdout/frost-lantern/` — 第三原創 sealed holdout（5/5 PASS）。
- CNPGP 不檢視、不依賴「口牙爭霸」或任何特定遊戲資料；見 [`docs/SCOPE-GENERIC.md`](docs/SCOPE-GENERIC.md)。

## 目前狀態向量

| 維度 | 狀態 |
|---|---|
| package release | `MAIN_PRIMARY_RELEASED_V0_2_0`（main / tag `v0.2.0` / GitHub Release；wheel + plugin ZIP + full ZIP） |
| 前版發布 | `v0.1.0` immutable 歷史 tag／Release／assets；本版不覆寫 |
| AMBP construction baseline | `2026.12.21-r6 / MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION / CNPGP_FULL_LANDING_VERIFIED_LOCAL`；bundle digest `e14fa245…f29a`；current stack AES 0.9.0/r10 + CKRS 0.6.0 tree `6ec12a4d…`；r4/r5 archive 可回滾 |
| 全棧本地驗證 | `FULLSTACK_LOCAL_VERIFIED_COMPLETE`（`completion=true`；L00–L10；`pending_or_hold_nodes=[]`） |
| engine／測試 | Python 95 passed；GUT 8/8（115 asserts）；R1 Node 5/5；R2 Node 7/7；fullstack／AMBP／adjudication verifiers PASS |
| QA（current r6） | `LOCAL_QA_VERIFIED_SEMANTIC_CHAIN`：60 criteria（55 PASS + 5 Q11 owner-ruling N/A）／HG15 逐條 execution record + 2 fresh local review arms；weighted conservative 80.49（local rubric 75/65/70），AD-VQA 6 資產 L0–L6 真 frame goldens；85/75/80 專業 demo 目標不宣稱 |
| private delivery | `PRIVATE_WINDOWS_DELIVERY_VERIFIED_TEST_ENV_ONLY`；sealed-cache reproducible EXE/PCK；distinct LKG rollback PASS |
| dogfood／holdout | natural tutorial-input defect RCA PASS；R1/R2 regression PASS；Frost Lantern 5/5 holdout PASS |
| control／research | AES M1 真實收據（B5 local seam 保留）；CKRS JIT O0–O8 `COMPLETE`；report-audit ok（16 locators、coverage 0.7143） |
| host authenticity／qualification | `NOT_VERIFIED` / `NOT_ACHIEVED`（非阻斷 optional） |
| license | `LicenseRef-CNPGP-Proprietary-Pending`（全部權利保留） |

歷史 v0.1.0-only 的 Gate／NL／F 矩陣仍在 [`verification/ACCEPTANCE.md`](verification/ACCEPTANCE.md)；全棧新增證據以 [`verification/FULLSTACK-2026-12-21.md`](verification/FULLSTACK-2026-12-21.md) 為準。

## 八項能力導向 Skills

| Skill | 用途 |
|---|---|
| [`cnpgp`](skills/cnpgp/SKILL.md) | 入口、CAC admission、host/tool 發現、fail-closed 路由 |
| [`cnpgp-game-design`](skills/cnpgp-game-design/SKILL.md) | 授權意圖→GDD、設計缺口、D0–D4 權限 |
| [`cnpgp-ambp-domain`](skills/cnpgp-ambp-domain/SKILL.md) | A00–A15→PA-ASES 四 PACK AMBP |
| [`cnpgp-procedural-assets`](skills/cnpgp-procedural-assets/SKILL.md) | AAF-CN recipe／seed／license／cache／atomic rebuild（含 3D GLB/LOD） |
| [`cnpgp-game-runtime`](skills/cnpgp-game-runtime/SKILL.md) | 規則／狀態機／replay／save／重試／打包（含 headless Godot） |
| [`cnpgp-experience`](skills/cnpgp-experience/SKILL.md) | 原創視覺／音訊／UX／可及性／回饋 |
| [`cnpgp-observatory-qa`](skills/cnpgp-observatory-qa/SKILL.md) | 真輸入、觀測、exact-set、PDQS／HG／AD-VQA、tamper／stale 拒絕 |
| [`cnpgp-evolution`](skills/cnpgp-evolution/SKILL.md) | B0–B6、checkpoint、RCA、candidate、admission、切換、resume、rollback |

Plugin manifest：根目錄 `plugin.json`、`.codex-plugin/plugin.json`；可安裝 plugin tree 在 `plugin-dist/cnpgp/`，產物在 `dist/`。

## 核心功能

- `python -B -m cnpgp version`：讀回 `0.2.0`、`MAIN_PRIMARY_RELEASED_V0_2_0`、AMBP r6 與 evidence ceiling。
- `preflight`：formal 模式 fail-closed；`--local-candidate` 才允許明示 `TEST_ENV_ONLY` 本地候選。
- `assets build|verify`：seed 決定性生成 SVG glyph，recipe/cache digest、tamper 拒絕、staging 驗證、`--repair`；3D AAF 另有 `scripts/build_aaf3d.py`、`generators/blender/`、GLB manifest。
- `triage classify|signature|record`：B0–B6 路由與正規化 failure signature。
- `checkpoint seal|verify|restore`：不可變 checkpoint；`unknown_count>0` 禁止 resume。
- `evolve rca|holdout|candidate|admit|verify-admission`：排他因果、protected path 拒絕、獨立 verifier、exact testset、scope/TTL。
- `switch stage|verify-bundle|pointer-init|activate|reconcile|resume|rollback`：whole-bundle digest、PREPARED journal、pointer CAS、crash 對帳、fresh grant、同 goal resume、LKG rollback。
- `experience register|advance|query`：只有 `AUTHORIZED/PINNED`、未撤銷且 scope/version 適用才可重用。
- `evidence exact-set|manifest-build|manifest-verify`：相對 POSIX 路徑、SHA-256/bytes、缺／多／重複／stale／foreign／tamper 拒絕；本地結果只能是 `STRUCTURAL_OK_NOT_FORMAL`。

## 快速開始

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "$PWD\src"

python -B -m cnpgp version

# Formal preflight 應 fail-closed；本地候選需明示 flag
python -B -m cnpgp preflight --profile profiles/games/spectrum-harbor.json --lock stack/toolchain.lock.json
python -B -m cnpgp preflight --profile profiles/games/spectrum-harbor.json --lock stack/toolchain.lock.json --local-candidate

# Web reference games（靜態 HTTP server；不要用 file://）
python -m http.server 8080
# http://127.0.0.1:8080/games/spectrum-harbor/
# http://127.0.0.1:8080/games/neon-tactics/
```

`Windforge Expedition` 是 Godot 專案；不啟動前景視窗，使用已隔離安裝的工具鏈跑背景旅程：

```powershell
# 需先有 ignored .toolchain/installed/ 的 pinned Godot/Agent Kit；不提交 binaries
python -B scripts\run_windforge_journey.py
python -B scripts\deliver_windforge.py
```

## 安裝 v0.2.0

```powershell
# 乾淨 venv 安裝 wheel
python -m venv .venv
.venv\Scripts\python.exe -m pip install --no-index --no-deps dist\wheel\cnpgp-0.2.0-py3-none-any.whl
.venv\Scripts\python.exe -m cnpgp version

# 解壓 plugin ZIP 後跑 bundled CLI
Expand-Archive dist\cnpgp-0.2.0-plugin.zip -DestinationPath .\plugin-install
python -B .\plugin-install\cnpgp\scripts\cnpgp_cli.py version

# 直接跑 repo 的 plugin tree
python -B .\plugin-dist\cnpgp\scripts\cnpgp_cli.py version
```

Plugin 安裝、private install、LKG rollback 與完整說明見 [`docs/PLUGIN-INSTALL.md`](docs/PLUGIN-INSTALL.md)。

## 背景驗證

所有新測試維持背景／headless；不開啟前景 Godot 視窗、不使用實體鍵鼠：

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "$PWD\src"

python -B -m pytest -q -rs -p no:cacheprovider
node --test games\spectrum-harbor\tests\logic.test.mjs
node --test games\neon-tactics\tests\sim.test.mjs

python -B scripts\verify_fullstack.py --out evidence\release-v0.2.0\fullstack-verification.json
python -B scripts\verify_ambp_upgrade.py --out evidence\release-v0.2.0\ambp-verification.json
python -B scripts\verify_toolchain_install_adjudication.py --out evidence\release-v0.2.0\toolchain-adjudication-verification.json
python -B scripts\verify_release.py --out evidence\release-v0.2.0\release-verification.json
python -B scripts\secret_scan.py --root . --out evidence\release-v0.2.0\secret-scan.json

# 第三原創 holdout
python -B verification\holdout\frost-lantern\run_holdout.py
```

最新一次 release 的實際命令、exit code、stdout/stderr、hash 與 readback 在 [`evidence/release-v0.2.0/`](evidence/release-v0.2.0/)。

## 建置與交付

```powershell
python -B scripts\build_dist.py
python -B scripts\build_delivery_manifest.py
python -B scripts\verify_release.py

# Private candidate 安裝、驗證與 LKG rollback
python -B scripts\install_private.py install --src plugin-dist\cnpgp --dest .tmp\private\cnpgp
python -B scripts\install_private.py verify --dest .tmp\private\cnpgp
python -B scripts\install_private.py rollback --dest .tmp\private\cnpgp
```

- `dist/wheel/cnpgp-0.2.0-py3-none-any.whl`
- `dist/cnpgp-0.2.0-plugin.zip`（archive root = `cnpgp/`）
- `dist/cnpgp-0.2.0-full.zip`（排除 `.git`、`.toolchain`、`.tmp`、`.godot`、`dist`、`plugin-dist`、caches/build 等）
- `dist/SHA256SUMS.txt`、`dist/ARTIFACTS.json`
- `DELIVERY-MANIFEST.json`（當前 release payload 清單，含 dist/plugin-dist；tag `v0.2.0` 綁定其 release commit）

## AMBP、工具鏈與權威版本

- CNPGP 主藍圖目前為 **AMBP r6 Full-Landing Local**：`2026.12.21-r6`、`scope_state=OPEN`、bundle digest `e14fa2458109a3f455c4ded828c20ac41652cbfe77f382b7c4dac39ba91ef29a`；真 PA-ASES Blueprint Compiler `0.4.0` 編譯。入口：[`AMBP/MASTER-BLUEPRINT.md`](AMBP/MASTER-BLUEPRINT.md)、[`AMBP/HANDOFF-AMBP-R6.md`](AMBP/HANDOFF-AMBP-R6.md)、[`verification/AMBP-R6-ACCEPTANCE.md`](verification/AMBP-R6-ACCEPTANCE.md)、[`AMBP/current/current-status.json`](AMBP/current/current-status.json)。歷史 r4/r5 文件與 archive 只作 provenance。
- **r6 current stack binding**：AES `0.9.0`（AMBP `2026.12.21-r10`）、AES-CKRS `0.6.0` tree `6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1`、PA-ASES Blueprint Compiler `0.4.0`、PA-ASES FDE Stack `0.2.0`；doctor readback 在 `evidence/ambp-upgrade-r5/aes-v090-doctor.json`，per-WP AES E2E 在 `evidence/full-landing-2026-12-21/aes/`。
- `stack/toolchain.lock.json` current compatibility 已綁 AES 0.9.0/r10、Compiler 0.4.0、FDE 0.2.0、CKRS 0.6.0/tree；r4 pin（AES 0.6.0/r7、Compiler 0.3.5、FDE 0.1.1、CKRS 0.5.1）與 r5 階段保留在 historical/archive，不冒充 current；中途 0.7.0/r8、0.8.0/r9 同樣只作歷史。
- `cnpgp-local-engine` 已更新為 r6 實際 source-tree/schema-tree digest；歷史 `evidence/toolchain-install/result.json` 與工具 smoke 原始結果不改寫；`evidence/toolchain-install/lock-profile-update.json` 以 `version_rebind` 綁定原始 v0.1.0 receipt 與 current r6 source tree。歷史 `v0.1.0`／`v0.2.0` 文件、tag/Release/assets 與 r4/r5 archive 不得手改。`godogen_assets` 維持 `DO_NOT_INSTALL_GATED_OFF`；工具 binaries 不進 repo。

## 目錄

```text
src/cnpgp/             game-neutral engine core
skills/                8 capability skills
contracts/             CAC + domain JSON schemas
profiles/              production + per-game profiles + active-local tool profile
stack/                 provider lock / registry / toolchain profiles
generators/            SVG + original 3D AAF (Blender recipes) + audio
games/                 spectrum-harbor, neon-tactics, windforge-expedition, frost-lantern
AMBP/                  real compiled blueprint package (r6 current) + current/r6 + immutable r3/r4/r5 archive
verification/          acceptance matrices + fullstack/holdout verification
evidence/              toolchain, 3D assets, Windforge, QA, delivery, dogfood, holdout, release
aes-dogfood/           exported AES control receipts
research/              CKRS research / audit artifacts
scripts/               CLI, E2E, build, delivery, verifiers, secret scan
plugin-dist/           built canonical plugin tree
dist/                  wheel + plugin ZIP + full ZIP + hashes
```

## Scope Notes

- 全部本地結果為 `TEST_ENV_ONLY_LOCAL_STRUCTURAL`；不是 host attestation、PA-ASES J5、formal qualification、人類喜好或 Steam/store ready。
- Full-stack 本地結果綁定本 workspace 的隔離工具鏈快照；空 import cache 的 Godot byte-reproducibility 限制與 sealed-cache digest 見 `evidence/delivery-fullstack/report.json`。
- 依 Owner ruling，作品授權先維持現狀、自動測試不改規則、外部獨立評測不使用、J5／宿主簽章待簽且不阻斷日常使用；這些可選項目不需重複提醒。記錄見 [`evidence/windforge/owner-ruling-nonblocking.md`](evidence/windforge/owner-ruling-nonblocking.md)。

## License

`LicenseRef-CNPGP-Proprietary-Pending` — 見 [`LICENSE-PENDING.md`](LICENSE-PENDING.md)。Owner 已授權 public GitHub source 與 `v0.1.0`、`v0.2.0` main-primary release；未選定 OSS license，亦未授予超出授權的商業再授權或散布權利。
