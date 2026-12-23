# CNPGP — HANDOFF FOR NEW SESSION（v0.2.2 Main Primary Release 2026-12-22；AMBP r7 current）

## 0.0000 最新產品發布 — v0.2.2（2026-12-22；new session 請先讀）

- **Product release：** `CNPGP 0.2.2`／`MAIN_PRIMARY_RELEASED_V0_2_2`；release commit `556dec3a5c22a6a988dc3b4b75423ff95ae80a9a`；annotated tag `v0.2.2` object `7b5bfff7503a46999a6fd022cb178517529efece`；GitHub Release id `492747830`（<https://github.com/shw097-team/CNPGP/releases/tag/v0.2.2>）；6 assets（wheel 55,512／plugin ZIP 2,278,084／full ZIP 69,261,467／SHA256SUMS／ARTIFACTS／DELIVERY-MANIFEST）已上傳；release evidence commit `1d4a0e8…`；`main` 後續 closeout 文件提交只推進 main，不回寫 tag/Release。
- **v0.2.2 內容：** 把 2026-12-22 AES 全棧 LOOP 稽核修補升格為主用——AMBP r7 truth repair（D1–D11；bundle digest `393f3241096759ae797e721c9e51bdd13114408d2cd526632aef7d3344bd5b50`，真 Compiler 0.4.0 重編）；還原 main 上被覆寫的 `dist/cnpgp-0.2.0-*` 歷史 bytes；GPCR 能力層（`stack/capability-registry.json` 23 capabilities：REUSE 4／ADAPT 16／DEFER 3、`stack/provider-identity-crosswalk.json` 17 providers、`contracts/domain/capability-registry.schema.json`、`scripts/verify_capability_registry.py`、`tests/test_capability_registry.py` 7 tests、RFCC gates 9/10、license coverage 63.64% 已記 gap）；`AMBP/machine/machine_summary.json`、`AMBP/OIRP-ATOMS.jsonl`、`AMBP/r7/requirement-coverage.tsv`、`semantic-audit.json`（latency 0.195）、r7 metadata 全部對齊；`README.md`／`AGENTS.md` 已按 v0.2.2 完整重構；`verify_release.py` delivery_manifest check 由實證結果驅動。
- **版本綁定：** `src/cnpgp/__init__.py`＝`0.2.2`／`MAIN_PRIMARY_RELEASED_V0_2_2`；`pyproject.toml`、`plugin.json`、`.codex-plugin/plugin.json`、`contracts/cac/collaboration.json`（`currentProductRelease=v0.2.2`）、`scripts/build_dist.py`、`scripts/verify_release.py`、`tests/test_preflight.py`；`stack/toolchain.lock.json` engine digest `1bedcc6d…`；active profile lock_sha `0b7105cd…`；`evidence/toolchain-install/lock-profile-update.json` rebind 0.2.2。
- **Current stack：** AES `0.9.0`／AMBP `2026.12.21-r10`；CKRS `0.6.0` tree `6ec12a4d…`；Compiler `0.4.0`；FDE `0.2.0`。
- **v0.2.2 驗證：** pytest **90 passed**（release 快照 83 + capability-registry 7）；Node R1 5/5、R2 7/7；`verify_full_landing` → `CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7 errors=[]`；`verify_capability_registry` → `CAPABILITY_REGISTRY_STRUCTURAL_OK`（gates 9/10）；`verify_release` → `RELEASE_VERIFIED_LOCAL_STRUCTURAL` version 0.2.2；`secret_scan` 0 findings；wheel／plugin CLI 讀回 `0.2.2`。證據：`evidence/release-v0.2.2/`、`evidence/release-v0.2.2/procedure/`。
- **結案文件：** `CLOSEOUT-v0.2.2-2026-12-22.md`、`RELEASE-v0.2.2.md`、`AMBP/OWNER-AUTHORIZATION-2026-12-22-RELEASE-v0.2.2.md`。
- **工程衛生：** 已刪 `.tmp/`（1,553 files／24,095,239 bytes）、`.godot` caches、`__pycache__`、臨時 venv；repo 外憑證 helper 已刪；保留 `.toolchain/installed`／`.toolchain/delivery`（ignored，含 v0.2.1 acceptance EXE）與歷史 dist `0.1.0`/`0.2.0`/`0.2.1`。工作樹 clean。
- **接手注意（歷史 immutable）：** `v0.1.0`／`v0.2.0`／`v0.2.1` tags/Releases/assets 與 `AMBP/archive/` r4/r5/r6 不得改寫；`.toolchain/` 不入 repo。
- **下一個 SESSION 待辦（OPEN_BLOCKING／RECORDED，見 `research/audit-v021-2026-12-22/findings.json`）：** R-A1（33 U-T 無獨立 raw 證據）、R-A2（case/task 級追溯模板化、52/83 acceptance oracle 文字不對齊）、R-A3（64/83 acceptance 為歷史 baseline）、R-B1（9 SBB decisions 不符 domain acquisition-decision schema、provider_state Qualified 衝突）、R-B2（provider-registry/lock 不符 provider.schema.json 模型）、R-B3（capability license coverage 63.64% 缺 aes-pa-ases/blender-python/git/python；3 DEFER 能力有 reactivation_condition）、R-C1（lifecycle 模板化）、R-D1（`AMBP/machine/checkrun_contract.tsv` 舊 HOLD 列）、R-D2（文件/時間戳/skills legacy 引用）。上述不阻擋本地 v0.2.2 使用，但不得宣稱全域 100% 完成或 formal qualification。
- **新 SESSION 起手驗證：** `python -B -m cnpgp version` → 0.2.2；`python -B scripts\verify_full_landing.py`；`python -B scripts\verify_capability_registry.py`；`python -B scripts\verify_release.py`；`python -B -m pytest -o addopts= -q -rs -p no:cacheprovider` → 90 passed；`python -B scripts\secret_scan.py --root .` → 0 findings。

## 0.000 歷史產品發布 — v0.2.1（immutable；非 current）

- **Product release：** `CNPGP 0.2.1`／`MAIN_PRIMARY_RELEASED_V0_2_1`／`MAIN_PRIMARY_RELEASED_V0_2_1_TEST_ENV_ONLY`；本次 Owner 明確授權正式升格 `v0.2.1`，建立 annotated tag 與 GitHub Release `v0.2.1`，併入 `main` 並上傳 6 個 release assets。
- **授權與 release 文件：** `AMBP/OWNER-AUTHORIZATION-2026-12-22-RELEASE-v0.2.1.md`、`RELEASE-v0.2.1.md`、`README.md`、`AGENTS.md`、`GOAL.md`、`PLAN.md`、`TASKS.md`、`docs/PLUGIN-INSTALL.md`。
- **內容：** 將已 compile 與本地驗收的 **AMBP r7 audit-gap full remediation** 升格為產品 `0.2.1`：r7 bundle digest `393f3241096759ae797e721c9e51bdd13114408d2cd526632aef7d3344bd5b50`、63 requirements／83 acceptance cases／56 DAG tasks／24 OIRP atoms；PDQS 85/75/80 強制；A7/B7 保守加權 `85.20`、domain min `82`、critical min `84`、HG `15/15 PASS`；75 條真 QA command/raw；WASAPI audio sync skew `0`；input latency mean `0.18–0.21ms`；100 item-specific lifecycle receipts；GUT `10/10`（313 asserts）；gameplay `40/40`；R1 Node `5/5`；R2 Node `7/7`。
- **Release 產物：** `dist/wheel/cnpgp-0.2.1-py3-none-any.whl`、`dist/cnpgp-0.2.1-plugin.zip`、`dist/cnpgp-0.2.1-full.zip`、`dist/SHA256SUMS.txt`、`dist/ARTIFACTS.json`、`DELIVERY-MANIFEST.json`；`plugin-dist/` 已重建為 `0.2.1`。
- **Release commit／tag：** release commit `cf42873c02f329c26ac2ff73071e0bc7afa51fac`；annotated tag `v0.2.1` object `97cfff9a1b4ca37fb81f5c01c76e2bb7f7498c0c`；GitHub Release id `492059356`（<https://github.com/shw097-team/CNPGP/releases/tag/v0.2.1>）；wheel、plugin ZIP、full ZIP、`SHA256SUMS.txt`、`ARTIFACTS.json`、`DELIVERY-MANIFEST.json` 共 6 assets 已上傳且 size／SHA-256 讀回一致（audit 修補後替換上傳）。
- **遠端讀回：** `evidence/release-v0.2.1/remote-readback.json` 確認 release 當時 `main` 與 tag peeled commit 同為 `cf42873…`、6 assets 與歷史 `v0.1.0`／`v0.2.0` tags 未變；後續 readback/closeout 文件提交只推進 `main`，不回寫 tag 或 Release assets。
- **Post-release audit：** 本輪發現並修復 toolchain lock/profile/`lock-profile-update` 雜湊漂移與 `version_rebind` 舊版標示；`verify_release.py` 已新增 fail-closed `toolchain_bindings` 檢查，重跑全部 verifiers 後 `toolchain_bindings=true`、errors=[]；詳見 `evidence/release-v0.2.1/audit-remediation.json` 與 `CLOSEOUT-v0.2.1-2026-12-22.md`。
- **工程衛生：** 已刪除 `.tmp/`（96 entries／13,020 files／約 1,794.99 MB，ignored 暫存）與 `scripts/__pycache__`、`src/cnpgp/__pycache__`（2 目錄、5 `.pyc`）；保留 `.toolchain/installed`（1,983.17 MB）與 `.toolchain/delivery`（703.35 MB），`.toolchain/downloads` 不存在；歷史 dist 保留。
- **Windows 最終驗收 EXE：** `.toolchain/delivery/acceptance-v0.2.1/WindforgeExpedition-v0.2.1-win64.exe`（105,157,232 bytes、SHA-256 `41776b6b…931127aa`，內嵌 PCK、單一 EXE、PE `0.2.1.0`）；說明見 `ACCEPTANCE-v0.2.1-WINDFORGE-EXE.md`，證據見 `evidence/acceptance-v0.2.1/exe-package.json`。背景 headless 單獨 EXE 已讀回 `WINDFORGE_READY phase=TITLE version=0.2.1`；實際視覺／音訊／手感留待使用者最終驗收。
- **證據：** `evidence/release-v0.2.1/`（建置、pytest/Node/verifiers、wheel／plugin readback、private install/rollback、secret scan、GitHub Release、remote readback、closeout）；AMBP r7 既有證據保留於 `evidence/repair-r7-2026-12-22/`。
- **Manifest 快照：** Release 上傳的 `DELIVERY-MANIFEST.json` 綁定 tag commit `cf42873…` 當下快照；main 後續 readback/closeout 文件更新會再次由 manifest 綁定，不回寫已發布 tag／assets。
- **歷史 immutable：** `v0.1.0`、`v0.2.0` tags／GitHub Releases／assets、`dist/*0.1.0*`／`dist/*0.2.0*` 歷史產物、`AMBP/archive/` r4/r5/r6 不改寫。
- **邊界：** 本輪全部是 `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`／`TEST_ENV_ONLY_LOCAL_STRUCTURAL`；`host_authenticity_verified=false`、`formal_qualification=false`；不宣稱 J5、Steam/store、人類偏好、OSS license 或 protected CI。

## 0.0 現行 AMBP r7 Audit-Gap Remediation（2026-12-22；new session 請先讀）

- **AMBP current：** `2026.12.22-r7`／`MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`／`scope_state=OPEN`／`CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7`；Compiler 0.4.0 bundle digest `393f3241096759ae797e721c9e51bdd13114408d2cd526632aef7d3344bd5b50`。
- **先讀：** `AMBP/MASTER-BLUEPRINT.md` → `AMBP/current/current-status.json` → `AMBP/r7/semantic-audit.json` → `AMBP/HANDOFF-AMBP-R7.md` → `verification/AMBP-R7-ACCEPTANCE.md` → `evidence/repair-r7-2026-12-22/verification.json`。
- **核心證據：** PDQS thresholds 85/75/80 enforced；A7/B7 reviewers both bind current subject/build，conservative weighted **85.20**，domain min **82**，critical min **84**，15/15 HG PASS；75 real QA command records + raw argv/exit/hash；WASAPI audio sync event-driven 0-frame；input latency p95 ~0.12ms；mean frame 18.2–18.4ms/p95 16.666ms/~54fps；100 item-specific lifecycle receipts；OIRP unresolved_cr=[]；r6 archive preserved immutable。
- **邊界：** 全部 local `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`；v0.1.0/v0.2.0 tags/Release/assets 不改；無 host attestation/J5/formal/Steam/human preference/OSS license claim。
- **歷史：** 以下 r6／v0.2.0 段落保留作歷史 provenance，不是 current AMBP 或 current product release。

> **歷史 v0.2.0 狀態（immutable；非 current）：** `MAIN_PRIMARY_RELEASED_V0_2_0`；已發布 GitHub Release `v0.2.0`；本 session 已結案（`CLOSEOUT-v0.2.0-2026-12-21.md`），本地無阻斷未完成節點。
> **建議閱讀順序：** `CLOSEOUT-v0.2.0-2026-12-21.md` → `RELEASE-v0.2.0.md` → `evidence/release-v0.2.0/remote-readback.json` → `verification/FULLSTACK-2026-12-21.md` → `TASKS.md` → 本檔。  
> **歷史 immutable：** `v0.1.0` tag／Release／assets（tag object `8905ccc6fa647c8ae6bdb734a821bc99b037fe51`，commit `6b82f2c0a42a95af2a143a286971e9954dca887c`）不改寫；`AMBP` r4 bundle digest `e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e` 不改寫。  
> **證據上限：** 全部本地結果 `TEST_ENV_ONLY_LOCAL_STRUCTURAL`；`host_authenticity_verified=false`、`formal_qualification=false`。

## 0. 最新 AMBP r6 Full-Landing Local（2026-12-21；new session 請先讀）

- **AMBP current：** `2026.12.21-r6`／`MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`／`scope_state=OPEN`／`CNPGP_FULL_LANDING_VERIFIED_LOCAL`；Compiler `0.4.0` bundle digest `e14fa2458109a3f455c4ded828c20ac41652cbfe77f382b7c4dac39ba91ef29a`。
- **Current stack：** AES `0.9.0` / AMBP `2026.12.21-r10`；CKRS `0.6.0` tree `6ec12a4d…`；Compiler `0.4.0`；FDE `0.2.0`。
- **先讀：** `AMBP/MASTER-BLUEPRINT.md` → `AMBP/current/current-status.json` → `AMBP/r6/semantic-audit.json` → `AMBP/HANDOFF-AMBP-R6.md` → `verification/AMBP-R6-ACCEPTANCE.md` → `evidence/full-landing-2026-12-21/`。
- **現況：** 100 lifecycle／33 U-T／60 PDQS（55 PASS+5 owner-ruling N/A）／15 HG 全部 exact-set current verified，`remaining_holds=[]`；真實隱藏/離屏 ANGLE GPU 旅程 24 keyframes × 2 art profiles、draw_calls 199/208、window audit background_only；雙美術、Golden Library、Windforge complete loop、40/40 cases、GUT 10/10、AES per-WP E2E 9/9、SBB 9 decisions。
- **歷史：** v0.1.0／v0.2.0 tags/assets 不改；r4/r5 bundle/sources/metadata 完整封存在 `AMBP/archive/`，不是 current。

## 1. 歷史 v0.2.0 已完成、已升格、已上推（immutable；非 current）

- Product identity：`CNPGP 0.2.0`、`MAIN_PRIMARY_RELEASED_V0_2_0`、`MAIN_PRIMARY_RELEASED_V0_2_0_TEST_ENV_ONLY`。
- Release commit／tag commit：`c1011d9db434d4f435d05bf7bdd2951c48d6bf39`；annotated tag `v0.2.0` object：`0dd911cd1e5db19f7c0d9c80e148831db9980089`。
- GitHub Release：id `491169012`，<https://github.com/shw097-team/CNPGP/releases/tag/v0.2.0>；已上傳 wheel、plugin ZIP、full ZIP、`SHA256SUMS.txt`、`ARTIFACTS.json`、`DELIVERY-MANIFEST.json` 共 6 assets，remote size／digest 全部讀回一致。
- 結案前 `main` 基線：`41f69ecee93cf51bc5740f51ad1d0843fe8e44c2`；本次結案文件提交後以實際 push 讀回的 `main` 為準（`git log -1 -- CLOSEOUT-v0.2.0-2026-12-21.md`）。
- 核心發布物：`dist/wheel/cnpgp-0.2.0-py3-none-any.whl`、`dist/cnpgp-0.2.0-plugin.zip`、`dist/cnpgp-0.2.0-full.zip`；plugin tree digest `13ffee80a650a89f932f450aa5ea2f74afb39da92784f900471c44423ce81608`。
- `README.md`、`AGENTS.md`、`docs/PLUGIN-INSTALL.md`、`LICENSE-PENDING.md`、`RELEASE-v0.2.0.md` 已按 v0.2.0 全棧、權威順序、Owner ruling 與版本 provenance 重構／更新。
- `contracts/cac/collaboration.json` 已記錄 `currentProductRelease=v0.2.0`、`newProductReleaseAuthorized=true`、`publicReleaseAuthorized=true`；歷史 r4 compatibility pins 仍保留。
- `stack/toolchain.lock.json` 的 `cnpgp-local-engine` 為 `0.2.0` 實際 source-tree digest；歷史 `evidence/toolchain-install/result.json` 保留，`lock-profile-update.json` 以 `version_rebind` 綁定新舊 source-tree digest，沒有偽造重新安裝收據。

## 2. 歷史 v0.2.0 驗證與證據索引

- 最新 release 證據：`evidence/release-v0.2.0/`（`release-verification.json`、`fullstack-verification.json`、`ambp-verification.json`、`toolchain-adjudication-verification.json`、`remote-readback.json`、`closeout-audit.json`、安裝／rollback、secret scan、readback logs）。
- 本輪結果：Python **95 passed**；R1 Node **5/5**；R2 Node **7/7**；Frost Lantern 隔離重跑 **5/5 + manifest verify**；`verify_fullstack.py` → `FULLSTACK_LOCAL_VERIFIED_COMPLETE`、`completion=true`、`pending_or_hold_nodes=[]`；`verify_release.py` → `RELEASE_VERIFIED_LOCAL_STRUCTURAL`；secret scan 0 findings。
- 既有 full-stack 證據（由 verifier 交叉驗證，未改寫）：GUT 8/8（115 asserts）、PDQS 60／HG15／AD-VQA 6 資產、private Windows delivery + distinct LKG rollback、natural tutorial-input RCA、舊 games regression、Frost Lantern holdout；入口 `verification/FULLSTACK-2026-12-21.md`、`evidence/loops/2026-12-21-fullstack/verification.json`。
- Wheel／plugin ZIP／plugin tree CLI 均已讀回 `0.2.0` 與 `MAIN_PRIMARY_RELEASED_V0_2_0`；私人安裝以真實歷史 v0.1.0 plugin tree 作 baseline，完成 `v0.1.0 → v0.2.0 → rollback v0.1.0`。
- 所有新驗證均背景／headless；無前景 Godot 視窗、無實體鍵鼠、無規則／branch protection／required checks 改動。

## 3. 本地資料夾、ignored 邊界與衛生（v0.2.0 發布時；仍適用）

- 本地指定根：`C:\Projects\Agent_Workspace\CNPGP_Workspace`；所有源碼、AMBP、契約、profiles、games、generators、scripts、research、evidence、`dist/`、`plugin-dist/` 均在此 workspace。
- **已清理：** `.tmp_closeout`（審計暫存）；`.toolchain/downloads/`（已完成安裝的下載 archive cache，64 files／約 1.90 GB；pinned origin/hash 仍記錄於證據，strict verifiers 不依賴 archive）。
- **保留（ignored，不提交）：** `.toolchain/installed/`（15 個 isolated tools、約 1.98 GB）供本地 headless／GUT／Blender／供應鏈 smoke 重跑；`.toolchain/delivery/`（private install／sealed import cache／LKG，約 700 MB）供 `verify_fullstack.py` 嚴格模式驗證。
- 無 `.tmp`、`.venv`、`__pycache__`、`.pytest_cache`、`build/`、`*.egg-info`、暫存 credential helper 或未追蹤垃圾；secret 不得入 repo／log／argv。
- `dist/cnpgp-0.1.0-*`、`dist/wheel/cnpgp-0.1.0-*` 為刻意保留的歷史產物，不是候選殘留；v0.1.0 真正發布來源是 tag／GitHub Release。
- `DELIVERY-MANIFEST.json` 是 main 當前 tracked 樹 manifest（排除 `.git`、`.toolchain`、`.tmp`、`.venv`、caches、build、`DELIVERY-MANIFEST.json` 自身，含 `dist`／`plugin-dist`）；Release 上傳的 manifest 是 tag commit `c1011d9…` 時的發布快照，其後 closeout 文件更新只更新 main 的 manifest／evidence，不回寫 tag／Release assets。

## 4. 權威、Owner ruling 與回滾

- 現行權威：Owner 2026-12-22 `v0.2.1` 明確發布授權（`AMBP/OWNER-AUTHORIZATION-2026-12-22-RELEASE-v0.2.1.md`）與 current r7 授權 > AES 0.9.0（AMBP `2026.12.21-r10`）／CKRS 0.6.0 matching tree／Compiler 0.4.0／FDE Stack 0.2.0 > CNPGP AMBP r7 current baseline > 歷史 r4/r5/r6 與一般 docs。
- CNPGP 主藍圖目前是 **AMBP r7**（`2026.12.22-r7`、`scope_state=OPEN`、bundle digest `393f3241096759ae797e721c9e51bdd13114408d2cd526632aef7d3344bd5b50`）；由真 Compiler 0.4.0 編譯。r4/r5/r6 封存在 `AMBP/archive/`，只作歷史，不得冒充 current；`AMBP/bundle/` 不手改。
- 作品授權維持現狀（全部權利保留、`LicenseRef-CNPGP-Proprietary-Pending`）；外部獨立評測不使用；J5／宿主簽章維持可選待簽；store／Steam 不在 local scope；以上皆非阻斷、無須重複提醒。`godogen_assets=DO_NOT_INSTALL_GATED_OFF`。
- 回滾入口：產品歷史 tag／Release `v0.2.0`／`v0.1.0`；AMBP r6 `AMBP/archive/sources-2026.12.21-r6.json` + `AMBP/archive/bundle-2026.12.21-r6/`；工具鏈 `evidence/toolchain-install/ROLLBACK.md`；private delivery `evidence/release-v0.2.1/lkg-rollback.json`；release artifacts 用 `dist/ARTIFACTS.json` + `dist/SHA256SUMS.txt` 驗證。

## 5. 新 SESSION 起手檢查（背景）

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "$PWD\src"

git status --short --branch
git log --oneline -4
python -B -m cnpgp version
python -B -m pytest -o addopts= -q -rs -p no:cacheprovider
node --test games\spectrum-harbor\tests\logic.test.mjs
node --test games\neon-tactics\tests\sim.test.mjs
python -B scripts\verify_ambp_upgrade.py
python -B scripts\verify_toolchain_install_adjudication.py
python -B scripts\verify_fullstack.py
python -B scripts\verify_release.py
python -B scripts\secret_scan.py --root .
```

> `verify_fullstack.py` 預設嚴格模式需要 `.toolchain/delivery/` 與 `.toolchain/installed/`；本機已保留。若要重跑 `scripts\toolchain_smoke.py`，`.toolchain/downloads/` archive cache 已刪除，腳本需要重新下載 pinned archives；不要在未告知 Owner 下執行前景 GUI。

## 6. 未完成／可選後續（不阻斷；v0.2.1 已結案）

- 沒有阻斷本地使用的未完成節點；R00–R10 v0.2.1 release promotion／audit／hygiene 全部完成，`pending_or_hold_nodes=[]`；closeout 見 `CLOSEOUT-v0.2.1-2026-12-22.md`、`evidence/release-v0.2.1/closeout-audit.json`、`audit-remediation.json`。
- 可選且需 Owner 日後主動提出：作品授權／OSS 授權選擇、外部獨立評測、J5／host 簽章、Steam／store 上架。
- 已知非阻斷限制：空 Godot import cache 非 byte-identical（交付以 sealed cache digest 綁定）；3D canonical rebuild 10/12 以 frozen hash 補足；background-only 政策下無新前景 GPU／native screenshot；本次 v0.2.1 release 的 toolchain readback 為 AES 0.9.0/r10，歷史 full-stack receipts 仍標 AES 0.6.0/r7，不冒充 recompile/reinstall。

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

## Active Additive LOOP — 2026-12-22 AES 全棧 v0.2.1 稽核與修補

- Mission：`CNPGP-V021-AES-FULLSTACK-LOOP-2026-12-22`（AES 0.9.0/r10 M1 local receipts、4 個唯讀子代理並行、JIT 動態 DAG）。
- 結果：`V021_AUDIT_REPAIRED_WITH_RECORDED_RESIDUALS`；報告 `research/audit-v021-2026-12-22/AUDIT-REPORT.md`、`findings.json`；收據 `evidence/loops/2026-12-22-aes-fullstack-loop-v021/`。
- 修補：D1–D11（MASTER-BLUEPRINT/README/sources 漂移、真 Compiler 0.4.0 重編 AMBP r7 bundle digest `393f3241096759ae797e721c9e51bdd13114408d2cd526632aef7d3344bd5b50`、還原 main 上被改寫的 `dist/cnpgp-0.2.0-*` 歷史 bytes、machine_summary/OIRP/coverage atoms/semantic-audit 修正、GPCR 23-capability registry + crosswalk + verifier + 7 tests）。
- 回歸：pytest 90 passed；Node R1 5/5、R2 7/7；full-landing/guard/release/ambp/fullstack/adjudication/domain/capability verifiers PASS；secret scan 0。
- 未關閉殘留（OPEN_BLOCKING／RECORDED，見 findings.json）：R-A1 33 U-T 無獨立 raw 證據、R-A2 case/task 級追溯模板化、R-A3 64/83 acceptance 為歷史 baseline、R-B1 SBB decisions 不合 domain schema／provider_state 衝突、R-B2 provider schema 未被驗證、R-B3 license coverage 63.64% + 3 DEFER、R-C1 lifecycle 模板、R-D1 checkrun_contract 舊 HOLD、R-D2 文件/時間戳/skills 殘留。
- 邊界：v0.2.1 tag/Release/assets 不改寫；本輪為 main 上 post-release 修補；已於使用者明確核准後 push 至 origin/main 並讀回（main `12811fd8…`；tags 未變）；`TEST_ENV_ONLY_LOCAL_STRUCTURAL`，不宣稱 formal qualification/J5/host/Steam/OSS。

## v0.2.2 Release Promotion（2026-12-22；Main 唯一 writer）

- Owner 明確授權：將 2026-12-22 AES 全棧 LOOP 審查修補後的升級內容升格為主用 `CNPGP 0.2.2`（`MAIN_PRIMARY_RELEASED_V0_2_2`），併入 main、建立 annotated tag / GitHub Release `v0.2.2` 並上傳 6 assets；`v0.1.0`、`v0.2.0`、`v0.2.1` tags/Releases/assets 保持 immutable。
- 內容：AMBP r7 truth repair（bundle digest `393f3241096759ae797e721c9e51bdd13114408d2cd526632aef7d3344bd5b50`）、D1–D11 修補（MASTER-BLUEPRINT/README/sources/machine_summary/OIRP/coverage atoms/semantic-audit）、還原 `dist/cnpgp-0.2.0-*` 歷史 bytes、GPCR 23-capability registry + provider identity crosswalk + verifier（7 tests）、`verify_release.py` manifest check 修正、README/AGENTS 完整重構。
- 驗證：pytest 90 passed、Node R1 5/5 R2 7/7、full-landing/guard/capability/adjudication/release verifiers PASS、secret scan 0。
- 授權：`AMBP/OWNER-AUTHORIZATION-2026-12-22-RELEASE-v0.2.2.md`；Release notes：`RELEASE-v0.2.2.md`；證據：`evidence/release-v0.2.2/`。
- 遠端發布（2026-12-22）：release commit `556dec3a5c22a6a988dc3b4b75423ff95ae80a9a`；annotated tag `v0.2.2` object `7b5bfff7503a46999a6fd022cb178517529efece`；GitHub Release id `492747830` <https://github.com/shw097-team/CNPGP/releases/tag/v0.2.2>；wheel/plugin ZIP/full ZIP/SHA256SUMS/ARTIFACTS/DELIVERY-MANIFEST 共 6 assets 已上傳；`git ls-remote` 讀回 main `556dec3…`、歷史 v0.1.0/v0.2.0/v0.2.1 tags 未變；見 `evidence/release-v0.2.2/remote-readback.json`。
- 殘留：`research/audit-v021-2026-12-22/findings.json` 的 OPEN_BLOCKING/RECORDED 項維持明列，不冒充全域完成或 formal qualification。
<!-- R8-CURRENT-TRUTH -->
## R8 CURRENT TRUTH (2026-12-23)

- AMBP revision: `2026.12.23-r8` · verification `CNPGP_FULL_LANDING_VERIFIED_LOCAL_R8` · bundle digest `04ea206f25d89f4da8fda26b1fc6f93a47d1964edbe6b66e7452ca7ec03db5f6`.
- Current truth: `AMBP/current/current-status.json`, `AMBP/r8/requirement-coverage.tsv`, `AMBP/r8/acceptance-cases.tsv`, `docs/CURRENT-TRUTH-INDEX.md`.
- Toolchain: AES 0.11.0/r12 · AES-CKRS 0.6.0 explicit (0.7.0 cache drift recorded, not consumed) · Blueprint Compiler 0.5.0 skill + pa-ases 0.1.0 runtime · FDE Stack 0.4.0 skill contract.
- Product release remains `v0.2.2` / `MAIN_PRIMARY_RELEASED_V0_2_2`; tags and release assets `v0.1.0`..`v0.2.2` immutable.
- All R-A1..R-D2 audit residuals closed with local evidence under `evidence/r8/`; no core gap/DEFER/candidate remains. External independent evaluation/J5/host signature/Steam/OSS license/protected CI are optional nonblocking and are not claimed passed.
