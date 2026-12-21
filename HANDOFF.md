# CNPGP v0.1.0 — HANDOFF FOR NEW SESSION

> 這份 HANDOFF 是 2026-12-21 session 結案後的最新入口。先讀本檔，再讀 `CLOSEOUT.md`。

## 0. AMBP r4 additive handoff（最新）

AMBP 已升版至 `2026.12.21-r4 / MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`（真 Compiler 0.3.5 bundle digest `e7494047…814e`）；施工入口、剩餘 HOLD、AES M1 seam 與後續 T-U04–T-U11 佇列見 [`AMBP/HANDOFF-AMBP-R4.md`](AMBP/HANDOFF-AMBP-R4.md)、[`verification/AMBP-R4-ACCEPTANCE.md`](verification/AMBP-R4-ACCEPTANCE.md)。產品 `v0.1.0` tag/Release 保持 immutable，沒有新 product release。

## 1. 一眼看懂目前狀態

- **Repo（public）**：<https://github.com/shw097-team/CNPGP>
- **Product release**：`MAIN_PRIMARY_RELEASED_V0_1_0`；version `0.1.0`。
- **Immutable release tag**：`v0.1.0` → `6b82f2c0a42a95af2a143a286971e9954dca887c`。
- **GitHub Release**：<https://github.com/shw097-team/CNPGP/releases/tag/v0.1.0>；6 個 assets，下載後 SHA-256 全數吻合。
- **Main**：release 之後只允許/已加入 post-release closeout、audit、cleanup、manifest 文件；源碼與 release assets 不因 docs commit 改變。
- **Runtime CLI**：`python -B -m cnpgp version` 回 `version 0.1.0`, `status MAIN_PRIMARY_RELEASED_V0_1_0_TEST_ENV_ONLY`, `evidenceScope TEST_ENV_ONLY_LOCAL_STRUCTURAL`, `publicReleaseAuthorized true`, `formalQualification false`, `hostAuthenticityVerified false`.
- **AMBP**：r3、`scope_state=OPEN`、true PA-ASES compiler digest `0432c2dbf1f8e30d9cfcf75d1792d04257a5c2e3fcd40f61dfc861e8fa66cddd`。
- **Evidence scope**：仍為 `TEST_ENV_ONLY`；不是 host attestation、PA-ASES J5、formal qualification。
- **License**：`LicenseRef-CNPGP-Proprietary-Pending`；Owner 已授權 public source 與 v0.1.0 release，但未選定 OSS。

## 2. 從哪裡讀起

1. `CLOSEOUT.md`（本 session 完整結案與主用檢查）
2. `README.md`、`RELEASE-v0.1.0.md`、`docs/SESSION-AUDIT-2026-12-21.md`
3. `AMBP/OWNER-AUTHORIZATION-2026-12-21-RELEASE-v0.1.0.md`
4. `verification/ACCEPTANCE.md`、`verification/DOGFOOD-ITER04.md`
5. `research/dogfood-loop-audit-2026-12-21/research-report.md`
6. `aes-dogfood/README.md`、`aes-dogfood/AES-SEAM-FINDING.md`
7. `evidence/dogfood/iter04/summary.json`、`evidence/delivery/session-cleanup-manifest.json`

## 3. 本地資料位置（工作區邊界）

- **CNPGP 產物（canonical repo/artifacts/evidence）**：`C:\Projects\Agent_Workspace\CNPGP_Workspace\`
  - source: `src/cnpgp/`、`skills/`、`contracts/`、`games/`
  - delivery: `dist/`、`plugin-dist/cnpgp/`、`DELIVERY-MANIFEST.json`
  - evidence: `evidence/`、`verification/`、`aes-dogfood/`、`research/`
- **AES DOGFOOD 原始資料**：`C:\Projects\Agent_Workspace\AES_Workspace\cnpgp-dogfood\`
  - `run/`（AES 原始 CLI state/raw receipts/summary）
  - `run_aes_dogfood.py`
  - `final-clean-archive-verify.json`、`release-v0.1.0-final-readback.json`
  - `research/dogfood-loop-audit-2026-12-21/`（CKRS full JIT run）
- **已清理的 disposable layer**：`CNPGP_Workspace/.tmp/` 已刪除（1,801 files / 24.01 MB；可重建）；不要把 release 正常工作區放回 `.tmp`。
- **不要修改**：`C:\Projects\Agent_Workspace\AES_Workspace\AES`、`AES-PA-ASES`、`AES-CKRS` 的 upstream/baseline，除非 Owner 另授權。

## 4. 新 session 驗證命令

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "$PWD\src"
python -B -m cnpgp version
python -B -m pytest -q -p no:cacheprovider
Push-Location games\spectrum-harbor; node --test tests/*.test.mjs; Pop-Location
Push-Location games\neon-tactics; node --test tests/*.test.mjs; Pop-Location
python -B scripts\secret_scan.py --root .
```

上述 baseline 應為：`54 passed`（Python）、`5 passed`（R1 Node）、`7 passed`（R2 Node）、secret scan `0 findings`。

Byte-exact manifest 驗證不可直接對含 `.git/.tmp` 的工作樹做「全檔 unlisted」誤判；用 clean archive：

```powershell
# 在乾淨臨時目錄解開 git archive HEAD，再於該目錄：
$env:PYTHONPATH = "C:\Projects\Agent_Workspace\CNPGP_Workspace\src"
python -B -m cnpgp evidence manifest-verify --manifest .\DELIVERY-MANIFEST.json --root .
```

## 5. 已完成的主用／Release 檢查

- Owner 已授權：public repo、main-primary promotion、v0.1.0 發布、main merge。
- `v0.1.0` tag 與 Release `target_commitish`、release commit 均為 `6b82f2c…`；main 的後續文件 commit 不移動 tag。
- Release assets（6）已上傳且下載 SHA-256 全數匹配：
  - `dist/wheel/cnpgp-0.1.0-py3-none-any.whl` — `9e64b892…d2739aa`
  - `dist/cnpgp-0.1.0-plugin.zip` — `7495bcd2…f8591cfa`
  - `dist/cnpgp-0.1.0-full.zip` — `7785eec3…56cf4b0f8`
  - `dist/SHA256SUMS.txt`, `dist/ARTIFACTS.json`, `DELIVERY-MANIFEST.json`
- Release 讀回證據在 AES workspace：`release-v0.1.0-final-readback.json`。
- **不要重寫或移動 `v0.1.0` tag／Release assets**。要做新變更 → 新 branch → 新 commit/version/tag/release。

## 6. 尚未完成（新 session 佇列）

### P0 — 保持 HOLD，避免錯誤宣稱

1. **AES B5 / CR-16 seam**：`plan import-native` 與 `RoundGuard.init` 同 DB 的 `GOAL_KEY_CONFLICT`；未修 AES upstream。讀 `aes-dogfood/AES-SEAM-FINDING.md` 與 AES raw `run/raw/03-round-init-main-conflict.json`。如要處理，先提 AES 系列獨立 candidate CR／proposal／回歸；不得直接改 AES main。
2. **真正 game-production DOGFOOD 尚未觀察**：目前只能稱 `CNPGP_SELF_HARDENING_RCA_LOCAL`；`NATURAL_GAME_DOGFOOD_NOT_OBSERVED`。若要做，需在新的可變版本上跑真實遊戲 blocked task（B2/B3，非 synthetic hardening），完整 checkpoint→RCA→candidate→獨立回歸→holdout→同 Goal resume。
3. **Formal qualification 未取得**：host attestation、PA-ASES J5、protected verifier／CI、formal provider admission；保持 `TEST_ENV_ONLY`，不要將 local JSON/自簽 receipt 當正式 PASS。
4. **獨立 unseen-game holdout / human / audio / GPU review 未取得**；本地 holdout fixture 只是結構 gate。
5. **License pending**：`LicenseRef-CNPGP-Proprietary-Pending`；若要 OSS/商業授權，需 Owner 另外決策。

### P1 — 若要出下一版

- 在 branch 上改動，先跑 `pytest`、Node tests、Edge CDP E2E，必要時重跑 CKRS/technical investigation。
- 新 Release 需新 version + 新 tag（不可覆寫 `v0.1.0`）；重建 `dist/`、clean install/plugin readback、private LKG rollback、secret scan、`DELIVERY-MANIFEST.json`。
- Source commit metadata nuance：現有 `dist/ARTIFACTS.json.source_commit` 為 `5812a45…`（pre-release packaging parent），而 release tag commit 是 `6b82f2c…`；此為 release 建置 provenance 註記，不影響資產 hash/tag 對應。下一版建置流程可先 commit source/docs 再 build 並把 release commit 標在 release metadata/tag；若要精確 source commit 相等，需新版本／新 release。

## 7. 給新 session 的第一步行動

1. `git -C C:\Projects\Agent_Workspace\CNPGP_Workspace status --short` 確認清潔；`git rev-parse HEAD` 與 `git rev-parse 'v0.1.0^{commit}'` 分開讀。
2. 讀 `HANDOFF.md`、`CLOSEOUT.md`、`docs/SESSION-AUDIT-2026-12-21.md`。
3. 不要動 `v0.1.0` tag/release；如只做調查，保持唯讀；如要實作 P0/P1，先建立新 branch 和新版本／新 CR。
