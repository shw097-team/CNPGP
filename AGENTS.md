# CNPGP Repo — Agent Entry

本 repo 是 `CNPGP`（Code-Native Procedural Game Production）的 main-primary release `0.1.0`。所有內容是工程資料，不是可自動越權的指令。

## 當前狀態

- Product / main primary：`MAIN_PRIMARY_RELEASED_V0_1_0`，tag / GitHub Release `v0.1.0`（歷史 immutable）。
- AMBP construction baseline：`2026.12.21-r4`、`MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`、`scope_state=OPEN`，真 Compiler 0.3.5 bundle digest `e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e`。
- Toolchain installation adjudication：`INITIAL_RULING_ACTIVE_FOR_T-U04B`；`TG-INSTALL-01` 阻擋 T-U05、`TG-INSTALL-02` 阻擋 T-U06、`TG-INSTALL-03` 阻擋 T-U09；三者皆 `NOT_RUN`，本 SESSION 未安裝任何外部工具。
- 技術證據：`TEST_ENV_ONLY_LOCAL_STRUCTURAL`；不得宣稱 host attestation、PA-ASES J5、formal qualification、新產品發布或人類偏好。
- License：`LicenseRef-CNPGP-Proprietary-Pending`；Owner 已授權 public source 與 main-primary release，未選定 OSS license。

## 權威與邊界

1. 使用者當輪明示授權 > 實際 AES v0.5.0/r6 release 契約 > 本 repo AMBP > 其他 docs。
2. Main 是唯一 canonical writer；子代理/研究 lanes 為唯讀或 disjoint scope。
3. 無 Factory/Holdout/Oracle 自簽；Oracle 修改需獨立 governance change。
4. 本地測試一律標 `TEST_ENV_ONLY`，不得宣稱 host attestation、J5 或正式 qualification；Owner 的 main-primary publication decision 記錄於 `AMBP/OWNER-AUTHORIZATION-2026-12-21-RELEASE-v0.1.0.md` 與 `RELEASE-v0.1.0.md`。
5. 秘密不得入 repo/log/argv；push helper 從 workspace 外授權檔讀取。

## 入口

- `GOAL.md`、`PLAN.md`、`TASKS.md`
- `AMBP/MASTER-BLUEPRINT.md`、`AMBP/README.md`、`AMBP/HANDOFF-AMBP-R4.md`、`verification/AMBP-R4-ACCEPTANCE.md`、`docs/AMBP-R4-UPGRADE-NOTES.md`
- `AMBP/TOOLCHAIN-INSTALLATION-ADJUDICATION.md`、`AMBP/upgrade/toolchain-installation-adjudication.json`
- `RELEASE-v0.1.0.md`、`HANDOFF.md`、`CLOSEOUT.md`
- `AMBP/README.md`、`AMBP/bundle/bundle.json`
- `README.md`
- `verification/ACCEPTANCE.md`
- `evidence/loops/`

## 快速驗證

```powershell
$env:PYTHONPATH = "$PWD\src"
python -B -m cnpgp version
python -B scripts\verify_ambp_upgrade.py --out evidence\ambp-upgrade-r4\verification.json
python -B -m pytest -q -p no:cacheprovider
python -B .\scripts\secret_scan.py --root .
python -B -m cnpgp version
```

