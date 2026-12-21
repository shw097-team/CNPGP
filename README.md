# CNPGP — Code-Native Procedural Game Production

**泛用版 AI Agent 全自動化遊戲製作引擎（Main Primary Release `v0.1.0`）**

CNPGP 把任何經授權的原創遊戲構想，接成「意圖 → GDD → 真 PA-ASES AMBP → AAF-CN 資產 recipe → playable runtime → 真瀏覽器/玩家旅程 → Multi-Oracle 證據 → 受管 LOOP B 演化」的工程管線。

GitHub（Owner 2026-12-21 明示授權公開、升格主用並發布 `v0.1.0`）：<https://github.com/shw097-team/CNPGP>  
Release notes：[`RELEASE-v0.1.0.md`](RELEASE-v0.1.0.md)｜GitHub Release：<https://github.com/shw097-team/CNPGP/releases/tag/v0.1.0>

Session closeout：[`CLOSEOUT.md`](CLOSEOUT.md)｜[`HANDOFF.md`](HANDOFF.md)｜[`docs/SESSION-AUDIT-2026-12-21.md`](docs/SESSION-AUDIT-2026-12-21.md)

> **重要邊界：** 本 repo 已由 Owner 授權升格 `MAIN_PRIMARY_RELEASED_V0_1_0` 並發布。技術證據仍為 `TEST_ENV_ONLY_LOCAL_STRUCTURAL`，不是 host attestation、不是 PA-ASES J5、不是 formal qualification；授權來源為 `LicenseRef-CNPGP-Proprietary-Pending`，未選定 OSS license。

> **2026-12-21 AMBP r4 additive update：** 新版 AMBP `2026.12.21-r4` 已由本次用戶授權升格為 `MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`，真 Compiler 0.3.5 bundle digest `e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e`；此為可施工藍圖基線，**不是**新產品版本/Release，`v0.1.0` tag/assets 不改寫。入口：[`AMBP/MASTER-BLUEPRINT.md`](AMBP/MASTER-BLUEPRINT.md)、[`AMBP/HANDOFF-AMBP-R4.md`](AMBP/HANDOFF-AMBP-R4.md)、[`verification/AMBP-R4-ACCEPTANCE.md`](verification/AMBP-R4-ACCEPTANCE.md)、[`docs/AMBP-R4-UPGRADE-NOTES.md`](docs/AMBP-R4-UPGRADE-NOTES.md)。

> **2026-12-21 Full-Stack LOOP additive update：** 已實際隔離安裝/smoke TG-INSTALL-01 七工具、TG-INSTALL-02 資產工具與 CR-25 `DO_NOT_INSTALL_GATED_OFF`、產出 12 個原創 GLB（6 資產 × 2 LOD）、原創 `Windforge Expedition` Godot 4.8 vertical slice、headless Agent Kit `InputEventKey` journey、private Windows export/install/LKG rollback；TG-INSTALL-03 為 `BLOCKED_SHARED_AVAILABILITY`。背景-only 政策下沒有新前景視窗或實體鍵鼠測試；PDQS/HG/AD-VQA 獨立審查、自然 game/holdout、protected CI、Store/formal/J5 仍 HOLD。入口：[`verification/FULLSTACK-2026-12-21.md`](verification/FULLSTACK-2026-12-21.md)、[`docs/FULLSTACK-2026-12-21.md`](docs/FULLSTACK-2026-12-21.md)、[`HANDOFF.md`](HANDOFF.md)、[`research/fullstack-2026-12-21/research-report.md`](research/fullstack-2026-12-21/research-report.md)。

## 為何是泛用引擎，而不是單一遊戲工具

- **Game-neutral core**：`src/cnpgp` 不含任何遊戲的規則、角色、關卡、世界觀或品牌；只有身分/前綴、AMBP、契約、程序化資產、blocker/RCA、checkpoint/evolution、experience、evidence。
- **Game profiles 隔離**：遊戲規格住在 `games/<game>/` 與 `profiles/games/<game>.json`；新增遊戲不需修改 core。
- **兩個異質 reference games** 只用來證明泛用性：
  1. `games/spectrum-harbor`：原創 2D 燈謎（五關、教學、undo/reset、勝負、重試、進度、設定、合成音效）。
  2. `games/neon-tactics`：原創 2.5D 風格戰術自動戰鬥（三小隊、三區段、五種決策、震盪指令、升級、確定性 seed 戰鬥、存檔）。
- CNPGP **不檢視、不依賴「口牙爭霸」或任何特定遊戲資料**；見 `docs/SCOPE-GENERIC.md`。

## 目前狀態向量

| 維度 | 狀態 |
|---|---|
| package release | `MAIN_PRIMARY_RELEASED_V0_1_0`（owner-authorized main integration / tag `v0.1.0` / GitHub Release；wheel / plugin ZIP / full ZIP） |
| host authenticity | `NOT_VERIFIED`（`host_authenticity_verified=false`） |
| AES native E2E | `LOCAL_M1_TEST_ENV_ONLY`（真 AES CLI 收據；M3 strict/J5 HOLD） |
| cnpgp engine | `LOCAL_CANDIDATE_IMPLEMENTED_TESTED`（87 Python tests〔r4 77＋install-adjudication 10〕+ 12 Node tests + Edge CDP E2E） |
| AMBP construction baseline | `2026.12.21-r4 / MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`（scope OPEN；r3 legacy archive；不是新 product release） |
| full-stack local extension | `FULLSTACK_LOCAL_SLICE_VERIFIED_WITH_HOLD`：工具鏈/3D AAF/Godot Windforge headless journey/private Windows delivery；TG-INSTALL-03 blocked；PDQS/HG/AD-VQA/natural/holdout/protected CI HOLD |
| game R1 | `PLAYABLE_LOCAL_DEMO`（真瀏覽器 journey PASS；人評 NOT_RUN） |
| game R2 | `PLAYABLE_LOCAL_DEMO`（真瀏覽器 journey PASS；人評 NOT_RUN） |
| nested DOGFOOD | `CNPGP_SELF_HARDENING_RCA_LOCAL / NATURAL_GAME_DOGFOOD_NOT_OBSERVED / GLOBAL_HOLD` |
| global promotion | `MAIN_PRIMARY_RELEASED_V0_1_0`（Owner-authorized release；technical global evidence remains LIMITED） |
| qualification | `NOT_ACHIEVED`（PA-ASES J5 / formal provider lock pending） |
| public release | `PUBLISHED_BY_OWNER_2026_12_21`（GitHub Release `v0.1.0`） |

完整 Gate/NL/F 矩陣見 [`verification/ACCEPTANCE.md`](verification/ACCEPTANCE.md)。

## 八項能力導向 Skills

| Skill | 用途 |
|---|---|
| [`cnpgp`](skills/cnpgp/SKILL.md) | 入口、CAC admission、host/tool 發現、fail-closed 路由 |
| [`cnpgp-game-design`](skills/cnpgp-game-design/SKILL.md) | 授權意圖→GDD、設計缺口、D0–D4 權限 |
| [`cnpgp-ambp-domain`](skills/cnpgp-ambp-domain/SKILL.md) | A00–A15→真 PA compiler 四 PACK AMBP |
| [`cnpgp-procedural-assets`](skills/cnpgp-procedural-assets/SKILL.md) | AAF-CN recipe/seed/license/cache/atomic rebuild |
| [`cnpgp-game-runtime`](skills/cnpgp-game-runtime/SKILL.md) | 規則/狀態機/replay/save/重試/打包 |
| [`cnpgp-experience`](skills/cnpgp-experience/SKILL.md) | 原創視覺/音訊/UX/可及性/回饋 |
| [`cnpgp-observatory-qa`](skills/cnpgp-observatory-qa/SKILL.md) | 真輸入、觀測、exact-set、tamper/stale 拒絕 |
| [`cnpgp-evolution`](skills/cnpgp-evolution/SKILL.md) | B0–B6、checkpoint、RCA、candidate、admission、切換、resume、rollback |

Plugin manifest：根目錄 `plugin.json`、`.codex-plugin/plugin.json`；可安裝 ZIP 在 `dist/`。

## 核心功能

- `python -B -m cnpgp preflight`：formal 模式 fail-closed；`--local-candidate` 只給明示的 `TEST_ENV_ONLY` 工程候選。
- `assets build|verify`：seed 決定性生成原創 SVG glyph，recipe digest 綁 cache，tamper 拒絕、staging 驗證、`--repair` 重建。
- `triage classify|signature|record`：B0–B6 路由；failure signature 由 oracle/subsystem/invariant/input/class 正規化，改名不改 signature。
- `checkpoint seal|verify|restore`：不可變 checkpoint；`unknown_count>0` 禁止 resume。
- `evolve rca|candidate|admit|verify-admission`：排他因果、protected path 拒絕、獨立 verifier/signer、exact testset、scope/TTL。
- `switch stage|activate|reconcile|resume|rollback`：whole-bundle digest、PREPARED journal、pointer CAS、crash 對帳、fresh grant、同 goal resume、LKG rollback。
- `experience register|advance|query`：只有 `AUTHORIZED/PINNED`、未撤銷且 scope/version 適用才可重用。
- `evidence exact-set|manifest-build|manifest-verify`：相對 POSIX 路徑、SHA-256/bytes、缺/多/重複/stale/foreign/tamper 拒絕；本地結果只能是 `STRUCTURAL_OK_NOT_FORMAL`。

## 快速開始

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "$PWD\src"
python -B -m cnpgp version
python -B -m pytest -q -p no:cacheprovider

# 正式模式應 fail-closed；本地候選需明示 flag
python -B -m cnpgp preflight --profile profiles/games/spectrum-harbor.json --lock stack/toolchain.lock.json
python -B -m cnpgp preflight --profile profiles/games/spectrum-harbor.json --lock stack/toolchain.lock.json --local-candidate

# 遊戲（任一靜態 HTTP server；不要用 file://）
python -m http.server 8080
# http://127.0.0.1:8080/games/spectrum-harbor/
# http://127.0.0.1:8080/games/neon-tactics/
```

### 測試

```powershell
$env:PYTHONPATH = "$PWD\src"
python -B -m pytest -q -p no:cacheprovider
Push-Location games\spectrum-harbor; node --test tests/*.test.mjs; Pop-Location
Push-Location games\neon-tactics;   node --test tests/*.test.mjs; Pop-Location
node .\scripts\browser-e2e.mjs --out evidence/browser
python -B .\scripts\secret_scan.py --root .
```

Edge CDP E2E 使用真實 `Input.dispatchMouseEvent`，不是 `element.click()` 或遊戲 debug hook；結果在 `evidence/browser/browser-report.json`，15 張截圖在 `evidence/browser/screenshots/`。

## 安裝

```powershell
# Wheel（乾淨 venv 已實測）
python -m venv .venv
.venv\Scripts\python.exe -m pip install --no-index --no-deps dist\wheel\cnpgp-0.1.0-py3-none-any.whl
.venv\Scripts\python.exe -m cnpgp version

# 解壓 plugin ZIP 後直接跑 bundled CLI
Expand-Archive dist\cnpgp-0.1.0-plugin.zip -DestinationPath .\plugin-install
python -B .\plugin-install\cnpgp\scripts\cnpgp_cli.py version
```

Plugin 安裝、private install 與 rollback 詳見 [`docs/PLUGIN-INSTALL.md`](docs/PLUGIN-INSTALL.md)。

## AMBP 與真編譯

`AMBP/sources.json` 由真正的 PA-ASES Blueprint Compiler 0.3.4 編譯：

```powershell
$env:PYTHONPATH = "C:\Projects\Agent_Workspace\AES_Workspace\AES-PA-ASES\src"
python -B -m pa_ases compile --sources AMBP\sources.json --out AMBP\bundle
```

目前 bundle：`2026.12.21-r4`、`scope_state=OPEN`、digest `e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e`；r3 digest `0432c2db…cddd` 已封存於 `AMBP/archive/` 可回滾。不得手改 `AMBP/bundle/`。

## AES DOGFOOD 與雙 LOOP

- **LOOP A**：遊戲生產、真輸入、結果/重試/存檔、觀測證據。
- **LOOP B**：B2/B3 blocker → checkpoint → RCA → candidate → exact regression → admission → whole-bundle switch → fresh-grant resume → rollback；B0 只修遊戲、B5 只提案不碰 AES。
- **Iteration 04 的 CNPGP self-hardening / RCA（不是完整 game-production DOGFOOD）**：新 Oracle 在 hardening 任務中發現 resume 接受不屬於 switch journal 的 checkpoint；兩個過早修補被 fresh verifier lanes 拒絕並回滾；最終版鎖定 full `checkpoint_digest`/`old_bundle`/`checkpoint_ref`、canonical `checkpoint_id`、負 counter 與安全 `resume_id`，且 rollback 在 pointer mutation 前 fail closed。Fresh verifier `Carver` 判 `VERIFIED_LOCAL`；同 Goal fresh grant resume、canary-fail rollback、被拒候選、experience 與 holdout regression gate 見 `evidence/dogfood/iter04/`。依 CKRS 最終 audit，嚴格來源定義的 `NATURAL_GAME_DOGFOOD_NOT_OBSERVED` 仍成立；詳見 [`docs/SESSION-AUDIT-2026-12-21.md`](docs/SESSION-AUDIT-2026-12-21.md)。
- 真 AES v0.5.0/r6 CLI 收據（M1）與原始 logs 在 `C:\Projects\Agent_Workspace\AES_Workspace\cnpgp-dogfood\`；repo 匯出摘要見 [`aes-dogfood/README.md`](aes-dogfood/README.md)。
- 實際觀察到 AES `plan import-native` 與 `RoundGuard.init` 在同一 state DB 的 goal_bindings seam 有 `GOAL_KEY_CONFLICT`；本輪不改 AES，分 DB workaround 並以 B5 / CR-16 保留 HOLD，詳見 `aes-dogfood/AES-SEAM-FINDING.md`。
- 自然 B3 發生於實際 CNPGP hardening 任務（非人工植入）；它證明可重用引擎能力修補與 same-goal 續跑，但不是玩家端 incident。另保留 F04/AES UNKNOWN 作明確故障注入，兩者不混稱。

## 目錄

```text
src/cnpgp/             game-neutral engine
skills/                8 capability skills
contracts/             CAC + domain JSON schemas
profiles/              production + per-game profiles
stack/                 local candidate toolchain lock
generators/            original AAF-CN generator contract
games/                 2 heterogeneous original reference games + tests + evidence
AMBP/                  real compiled blueprint package
verification/          gate/quality/genericity/acceptance matrices
evidence/              tests, browser screenshots, delivery, loops
aes-dogfood/           exported AES dogfood summary & references
research/cnpgp-e2e/    sealed CKRS research run (JIT, audit, manifest)
scripts/               browser E2E, packaging, install, secret scan
dist/                  wheel + plugin ZIP + full source ZIP + hashes
```

## 已知限制 / HOLD

- `host_authenticity_verified=false`；無 protected host attestation、PA-ASES J5、formal verifier、protected CI required check。
- `LicenseRef-CNPGP-Proprietary-Pending`；不可視為 OSS；Owner 已授權 source/release publication，但未授予 OSS 或再授權條款。
- CNPGP 的 B3 self-hardening / RCA 已在本地結構範圍完成；嚴格 game-production 自然 DOGFOOD 尚未觀察到，且仍無獨立 unseen-game holdout，G08/GLOBAL formal promotion 保持 HOLD。
- 本地 journal/pointer/checkpoint/bundle 是未簽章 self-digest；可抵抗 stale/偽造 checkpoint、單邊改寫與 partial rollback，但不能抵抗同一 root attacker 同時任意重寫全部狀態；外部 host anchor 仍缺。
- 視覺/音訊/「好玩」無獨立人評；headless frame sample 只作本地 advisory。
- 第三方遊戲引擎（Three.js/Blender）與外部 provider 未安裝/未准入；本候選用零依賴 Python + Canvas + Edge CDP。
- Full-Stack extension 已在本機 ignored `.toolchain/` 隔離安裝/驗證 Godot 4.8、Blender 5.3.1、glTF Validator、GUT、Agent Kit、FFmpeg、Pillow、Trimesh、Godogen 選定 skills；formal provider admission/J5 仍 false，TG-INSTALL-03 shared supply CLI 不可用且維持 blocked。Windforge 的 headless 旅程與 private Windows 交付可用，但沒有背景-only政策後的新 native 視覺截圖、真機 GPU/audio telemetry 或 fresh 獨立 reviewer，詳見 `verification/FULLSTACK-2026-12-21.md`。
- PA-ASES J5、formal provider admission、formal qualification 仍由原權面決定；本 repo 不放寬任何正式資格 HOLD。

## License

`LicenseRef-CNPGP-Proprietary-Pending` — 見 [`LICENSE-PENDING.md`](LICENSE-PENDING.md)。Owner 已授權 public GitHub source 與 `v0.1.0` main-primary release；仍未選定 OSS 或授予商業再授權，權利狀態保持 PENDING。

