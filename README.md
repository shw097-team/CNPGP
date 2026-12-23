# CNPGP — Code-Native Procedural Game Production

**泛用 AI Agent 原創遊戲生產引擎 · Main Primary Release `v0.2.2`**

- Repo：<https://github.com/shw097-team/CNPGP>
- 本版 Release notes：[`RELEASE-v0.2.2.md`](RELEASE-v0.2.2.md)
- 本版 GitHub Release：<https://github.com/shw097-team/CNPGP/releases/tag/v0.2.2>
- 前版歷史 Release（immutable）：`v0.1.0`、`v0.2.0`、`v0.2.1`
- 現行 AMBP r7 驗收入口：[`verification/AMBP-R7-ACCEPTANCE.md`](verification/AMBP-R7-ACCEPTANCE.md)、[`evidence/repair-r7-2026-12-22/verification.json`](evidence/repair-r7-2026-12-22/verification.json)、[`evidence/release-v0.2.2/`](evidence/release-v0.2.2/)

> **版本與證據邊界**
> - Product status：`MAIN_PRIMARY_RELEASED_V0_2_2`；產品版本 `0.2.2`。本版把 2026-12-22「AES 全棧 LOOP」審查修補後的升級內容升格為主用產品發布，並保留 `v0.1.0`、`v0.2.0`、`v0.2.1` 歷史 tag／Release／assets 不改寫。
> - 現行 AMBP construction baseline：`2026.12.22-r7`（`MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`、`scope_state=OPEN`、`CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7`）；真 PA-ASES Compiler 0.4.0 現行 bundle digest `393f3241096759ae797e721c9e51bdd13114408d2cd526632aef7d3344bd5b50`（2026-12-22 post-release truth repair 重編；`v0.2.1` tag/Release 保留發布快照 digest `141aac46…d159` 作歷史）。
> - 證據上限：全部本地結果為 `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`／`TEST_ENV_ONLY_LOCAL_STRUCTURAL`；`host_authenticity_verified=false`、`formal_qualification=false`。
> - 作品授權維持 `LicenseRef-CNPGP-Proprietary-Pending`（全部權利保留），未選定 OSS license。
> - 外部獨立評測、J5／宿主簽章、Steam/store 提交與 protected CI 變更屬外部或 Owner 保留範圍，本版不宣稱完成。

## v0.2.2 核心內容（升級新版）

`0.2.2` 將 v0.2.1 之後的 **AES 全棧 LOOP 稽核、現況真理修補與能力層落地** 升格為主用發布，並完整重建首頁與 Agent 入口：

- **現況真理修補（D1–D11）**：重寫 `AMBP/MASTER-BLUEPRINT.md`、`AMBP/README.md`（修正舊 r6 digest、降級門檻 75/65/70、R45–R57 缺漏、重複 addendum ×5、舊授權連結）；修正 `AMBP/sources.json` stale glossary（SBB「PLANNED runtime」、Windforge「只完成契約」）、R22 舊 pin、DAG `(future implementation)`、過時 non_goals/hosts；以真 PA-ASES Compiler 0.4.0 重編 AMBP r7 bundle 為 `393f3241…3bd5b50`。
- **歷史 immutable 修復**：由 `v0.2.0` tag 還原 main 上被覆寫的 `dist/cnpgp-0.2.0-*` 3 個歷史檔案原始 bytes（full 21,870,000 / plugin 1,023,318 / wheel 45,944）；`dist/*0.1.0*`、`dist/*0.2.0*`、`dist/*0.2.1*` 與對應 tags/Releases 全部保持不變。
- **Machine/OIRP/current truth 對齊**：`AMBP/machine/machine_summary.json` 更新（`open_cr=[]`、`cnpgp=0.2.2`、Godot active local-smoke、`pa_product_hold=false`、`public_release_authorized_for_new_version=true`）；`AMBP/OIRP-ATOMS.jsonl` 7 個 OPEN/HOLD/CANDIDATE 狀態改 `RESOLVED_PROVENANCE_R7`（保留 `historical_status`）；`AMBP/r7/requirement-coverage.tsv` atom 映射由 OIRP atoms 真實 `mapped_requirements` 重建（42/63 有映射、21 標 `NO_OIRP_ATOM_PRE_R4_HISTORICAL`）；`semantic-audit` latency 0.28 → 0.195（兩 profile mean 0.178/0.212 平均）；r7 metadata kind/refs 全部 R7。
- **GPCR 能力層落地（外部工具整合討論）**：新增 `stack/capability-registry.json`（23 個 capability：REUSE 4／ADAPT 16／DEFER 3，覆蓋 17 領域與完整 evidence_refs）、`contracts/domain/capability-registry.schema.json`、`scripts/verify_capability_registry.py`、`tests/test_capability_registry.py`（7 tests 含 missing capability／DEFER 無 reactivation／current-scope 降級／假 provider／缺證據／BUILD_DELTA 無理由負測）、`stack/provider-identity-crosswalk.json`（7 mappings + 9 exact + 1 internal，全覆蓋 17 lock providers）。10 個 RFCC gates 9/10 PASS（`license_coverage=false`：63.64%，誠實列缺口）。
- **保留 v0.2.1 全部施工成果**：AMBP r7 真編譯（63 requirements、83 acceptance cases、56 DAG tasks、24 OIRP atoms）；PDQS 85/75/80 強制、A7/B7 保守加權 **85.20**、domain min **82**、critical min **84**、HG **15/15 PASS**；75 條真實 QA 命令與 raw stdout SHA-256；背景-only 真實 ANGLE GPU render + WASAPI 音訊（2 art profiles × 24 frames、sync skew 0、input latency 0.178/0.212ms、draw_calls_max 271、mean frame 18.2–18.4ms、p95 16.666ms、~54fps）；100 lifecycle item-specific receipts；9/9 per-WP AES 0.9.0/r10 E2E；9 WP SBB runtime decisions；Windforge 三區 action-workshop loop；40/40 gameplay cases；GUT 10/10（313 asserts）；R1 Node 5/5、R2 Node 7/7；Frost Lantern sealed holdout。
- **獨立審查修補**：fresh reviewer 首輪 FAIL 的 4 個 blocking（manifest 未重建、HANDOFF 殘留舊 digest、控制字元、machine_summary authority）已全部修正；二輪重驗 PASS。`verify_release.py` 的 `checks.delivery_manifest` 改為由實際驗證結果驅動（不再恆真）。

## 架構與能力

CNPGP 將授權的原創遊戲構想接成可施工、可驗證、可回滾的工程管線：

**意圖／OIRP → GDD → PA-ASES AMBP → AAF-CN 資產 → playable runtime → 真旅程／收益觀測 → Multi-Oracle／PDQS 證據 → 受管 LOOP B 演化與 LKG 交付**

- **Game-neutral core：** `src/cnpgp/` 承擔身分、契約、資產、triage／RCA、checkpoint／evolution、experience、evidence、preflight 與 full-landing runtime gates；不含特定遊戲規則或題材。
- **Profile 隔離：** 遊戲規則與內容住在 `games/<game>/`、`profiles/games/<game>.json`；新增遊戲不污染 core。
- **能力層治理：** `stack/provider-registry.json`（267 providers / 12 Selected / 255 Named / 0 Qualified / 0 Active）＋ `stack/toolchain.lock.json`（17 local providers）＋ `stack/provider-identity-crosswalk.json` ＋ `stack/capability-registry.json`（23 GPCR capabilities）＋ `scripts/verify_capability_registry.py`。
- **原創遊戲組合：**
  - `games/spectrum-harbor` — 2D 光譜燈謎（R1）
  - `games/neon-tactics` — 2.5D 戰術自動戰鬥（R2）
  - `games/windforge-expedition` — 3D 行動工坊探索、採集、修復、戰鬥、Boss、撤返、retry、save/load（r7）
  - `games/frost-lantern` + `verification/holdout/frost-lantern/` — 第三原創 sealed holdout
- **八個能力導向 Skills：** `cnpgp`、`cnpgp-game-design`、`cnpgp-ambp-domain`、`cnpgp-procedural-assets`、`cnpgp-game-runtime`、`cnpgp-experience`、`cnpgp-observatory-qa`、`cnpgp-evolution`。

## 目前狀態向量（v0.2.2）

| 維度 | 狀態 |
|---|---|
| package release | `MAIN_PRIMARY_RELEASED_V0_2_2`；tag／GitHub Release `v0.2.2`；wheel + plugin ZIP + full ZIP + 3 metadata assets |
| 前版歷史 | `v0.1.0`、`v0.2.0`、`v0.2.1` tags／Releases／assets immutable；歷史 `dist/*0.1.0*`、`dist/*0.2.0*`、`dist/*0.2.1*` 保留 |
| AMBP current | `2026.12.22-r7`／`MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`／`CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7` |
| AMBP bundle | Compiler 0.4.0，digest `393f3241096759ae797e721c9e51bdd13114408d2cd526632aef7d3344bd5b50` |
| current stack | AES 0.9.0 / AMBP 2026.12.21-r10；CKRS 0.6.0 tree `6ec12a4d…`；Compiler 0.4.0；FDE Stack 0.2.0 |
| PDQS / HG | conservative weighted `85.20`；domain min `82`；critical min `84`；HG `15/15 PASS`；75 real command records |
| 回歸 | Python `90 passed`（release 快照 83 + post-release capability-registry 7）；GUT `10/10`（313 asserts）；gameplay `40/40`；R1 Node `5/5`；R2 Node `7/7` |
| render / audio | hidden ANGLE GPU + WASAPI；每 profile 24 frames；audio sync skew `0`；input latency mean `0.178/0.212ms`；draw_calls_max `271` |
| 能力層 | GPCR 23 capabilities（REUSE 4／ADAPT 16／DEFER 3）；RFCC gates 9/10；license coverage 63.64% 已記錄 gap |
| 交付證據 | `evidence/release-v0.2.2/`、`evidence/repair-r7-2026-12-22/`、`evidence/render-capture/`、`evidence/golden-art/`、`evidence/store-kit/`、`evidence/loops/2026-12-22-aes-fullstack-loop-v021/`、`research/audit-v021-2026-12-22/` |
| 外部資格 | host attestation／J5／formal qualification／人類偏好／Steam 提交：`NOT_CLAIMED` |
| 作品授權 | `LicenseRef-CNPGP-Proprietary-Pending`（全部權利保留） |

## 安裝與使用（本地）

```powershell
# 1) 隔離虛擬環境安裝 wheel（離線、無外部依賴）
python -m venv .venv
.venv\Scripts\python.exe -m pip install --no-index --no-deps dist\wheel\cnpgp-0.2.2-py3-none-any.whl
.venv\Scripts\python.exe -m cnpgp version

# 2) 或直接由源碼執行 CLI
$env:PYTHONPATH = "$PWD\src"
python -B -m cnpgp version
```

交付產物：`dist/wheel/cnpgp-0.2.2-py3-none-any.whl`、`dist/cnpgp-0.2.2-plugin.zip`、`dist/cnpgp-0.2.2-full.zip`、`dist/SHA256SUMS.txt`、`dist/ARTIFACTS.json`、`DELIVERY-MANIFEST.json`。完整安裝說明見 [`docs/PLUGIN-INSTALL.md`](docs/PLUGIN-INSTALL.md)。

## 驗證命令（背景／headless）

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "$PWD\src"
python -B -m cnpgp version
python -B -m pytest -o addopts= -q -rs -p no:cacheprovider
node --test games\spectrum-harbor\tests\logic.test.mjs
node --test games\neon-tactics\tests\sim.test.mjs
python -B scripts\verify_full_landing.py
python -B scripts\ambp_full_landing_guard.py
python -B scripts\cnpgp_domain_guard.py
python -B scripts\verify_capability_registry.py
python -B scripts\verify_toolchain_install_adjudication.py
python -B scripts\verify_release.py
python -B scripts\secret_scan.py --root .
```

## 已知殘留（OPEN_BLOCKING／RECORDED，不冒充完成）

2026-12-22 AES 全棧稽核（`research/audit-v021-2026-12-22/AUDIT-REPORT.md`、`findings.json`）如實記錄未關閉項：

- **R-A1（P0）**：`AMBP/current/upgrade-cases.tsv` 33 個 U-T 的 evidence_ref 指向 `evidence/windforge/qa/execution-records.json`，但該檔僅含 60 Q + 15 HG、無 U-T raw。
- **R-A2（P0）**：requirement-coverage 的 r7_case_ids/task_ids 仍高度模板化（僅引用 9/56 DAG task）；52/83 acceptance oracle 文字與 sources expected 不同。
- **R-A3（P1）**：83 列 acceptance 中 64 列為 `HISTORICAL_BASELINE_NOT_R7_EXECUTION`（19 列 r7 重驗）。
- **R-B1（P1）**：9 個 SBB decisions 只符合寬鬆 AMBP gate schema、不符合 `contracts/domain/acquisition-decision.schema.json`；`provider_state="Qualified"` 與 registry 0 Qualified 衝突。
- **R-B2（P1）**：`provider-registry.json`（267）與 `toolchain.lock.json`（17）不符合 `provider.schema.json` 的 snake_case/capability_ids 模型。
- **R-B3（P1）**：capability registry license coverage 63.64%（缺 `aes-pa-ases`、`blender-python`、`git`、`python` 的明確 license 欄位）；3 個 DEFER capabilities（`terrain.generate`、`physics.simulate`、`navigation.solve`）。
- **R-C1（P2）**：100 lifecycle receipts hash 可驗但內容模板化。
- **R-D1（P1）**：`AMBP/machine/checkrun_contract.tsv` 仍有舊 NOT_RUN/HOLD 列未標歷史。
- **R-D2（P2）**：文件/時間戳/skills legacy 引用等非阻塞殘留。

這些殘留不影響 v0.2.2 本地交付與本版已修補項目之驗證，但不得據此宣稱全域需求 100% 完成或 formal qualification。

## 建置與版本流程

1. 更新 `src/cnpgp/__init__.py`、`pyproject.toml`、`plugin.json`、`.codex-plugin/plugin.json`、`scripts/build_dist.py`、`scripts/verify_release.py`、`tests/test_preflight.py`、version 相關 records。
2. 重綁 `stack/toolchain.lock.json` engine digest 與 `profiles/production/godot-hybrid-3d-active.json`、`evidence/toolchain-install/lock-profile-update.json` hashes。
3. `python -B scripts\build_dist.py` → 重建 wheel、plugin ZIP、full ZIP 與 `plugin-dist/`；保留舊版 dist 檔。
4. 跑 wheel／plugin CLI version readback、pytest／Node／verifiers／secret scan、`build_delivery_manifest.py`、`verify_release.py`。
5. 儲存證據到 `evidence/release-v0.2.2/`，寫 release readback 收據。
6. commit main、建立 annotated tag `v0.2.2`、push main 與 tag、建立 GitHub Release 並上傳 6 資產，最後 `git ls-remote` readback。
7. 不得改寫 `v0.1.0`／`v0.2.0`／`v0.2.1` tags、Releases、assets 或歷史 archive。

## 歷史與回滾

- 產品回滾：歷史 tag／Release `v0.2.1`、`v0.2.0`、`v0.1.0`（immutable）。
- AMBP 回滾：`AMBP/archive/sources-2026.12.21-r6.json` + `AMBP/archive/bundle-2026.12.21-r6/`（或更早 archive）。
- Toolchain 回滾：`evidence/toolchain-install/ROLLBACK.md`；private delivery 回滾：`evidence/release-v0.2.1/lkg-rollback.json`。
<!-- R8-CURRENT-TRUTH -->
## R8 CURRENT TRUTH (2026-12-23)

- AMBP revision: `2026.12.23-r8` · verification `CNPGP_FULL_LANDING_VERIFIED_LOCAL_R8` · bundle digest `04ea206f25d89f4da8fda26b1fc6f93a47d1964edbe6b66e7452ca7ec03db5f6`.
- Current truth: `AMBP/current/current-status.json`, `AMBP/r8/requirement-coverage.tsv`, `AMBP/r8/acceptance-cases.tsv`, `docs/CURRENT-TRUTH-INDEX.md`.
- Toolchain: AES 0.11.0/r12 · AES-CKRS 0.6.0 explicit (0.7.0 cache drift recorded, not consumed) · Blueprint Compiler 0.5.0 skill + pa-ases 0.1.0 runtime · FDE Stack 0.4.0 skill contract.
- Product release remains `v0.2.2` / `MAIN_PRIMARY_RELEASED_V0_2_2`; tags and release assets `v0.1.0`..`v0.2.2` immutable.
- All R-A1..R-D2 audit residuals closed with local evidence under `evidence/r8/`; no core gap/DEFER/candidate remains. External independent evaluation/J5/host signature/Steam/OSS license/protected CI are optional nonblocking and are not claimed passed.
