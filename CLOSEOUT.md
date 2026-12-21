# CNPGP v0.1.0 — Final Session CLOSEOUT

> 結案範圍：2026-12-21 session（工程建設 → 5/5 loop → 主用升格 → public 發布 → 工程衛生 → 移交）。  
> 發布狀態：`MAIN_PRIMARY_RELEASED_V0_1_0`（Owner authorized）。  
> 技術證據上限：`TEST_ENV_ONLY_LOCAL_STRUCTURAL`（不變）。  
> Release tag commit：`6b82f2c0a42a95af2a143a286971e9954dca887c`（immutable `v0.1.0`）。

## 1. 主用／上推／本地歸位檢查

| 項目 | 狀態 | 證據／位置 |
|---|---|---|
| CNPGP 0.1.0 升格主用 | 已完成 | `MAIN_PRIMARY_RELEASED_V0_1_0`；tag `v0.1.0`；GitHub Release <https://github.com/shw097-team/CNPGP/releases/tag/v0.1.0> |
| 併入 main | 已完成 | release tag commit `6b82f2c…` 曾在 main；後續 main 只新增 post-release closeout/audit/清理文件，不改 release tag/assets |
| GitHub repo visibility | 已完成 public | <https://github.com/shw097-team/CNPGP>；未登入 API 讀回 `private=false`、`visibility=public` |
| Release assets | 已完成 6 個附件 | wheel、plugin ZIP、full ZIP、`SHA256SUMS.txt`、`ARTIFACTS.json`、`DELIVERY-MANIFEST.json`；下載後 SHA-256 全部吻合，見 `AES_Workspace/cnpgp-dogfood/release-v0.1.0-final-readback.json` |
| 本地指定資料夾 | 已完成 | CNPGP 源碼、release artifacts、evidence 在 `CNPGP_Workspace`；AES 原始 dogfood、DB、CKRS audit 在 `AES_Workspace/cnpgp-dogfood` |
| 本地 release 包 | 已完成 | `dist/`、`plugin-dist/cnpgp/`；`DELIVERY-MANIFEST.json` clean-archive verified（531 files at release） |
| 候選／可棄錯放 | 無已過審項目留在候選層 | `stack/toolchain.lock.json` 的 `LOCAL_TESTED_CANDIDATE` 是 **formal provider admission HOLD**，不是產品未升格；`profiles/*.json` 的 `publicRelease:false` 是 local profile safety gate，不是 product release status |

## 2. 功能性與治理面審核

- CKRS 最終研究：`research/dogfood-loop-audit-2026-12-21/research-report.md`；JIT O0–O8 `COMPLETE`、strict audit 無缺維度、manifest verified。
- **主用 release 已正確標示**：README、AGENTS、GOAL、TASKS、ACCEPTANCE、`dist/ARTIFACTS.json`、CLI version、plugin-dist 都已改為主用 release 狀態。
- **功能性硬化**：iteration 4 真正修補了 CNPGP `checkpoint/evolution` 的 resume/rollback journal binding、canonical checkpoint ID、負 counter、路徑逃逸；iteration 5 加入 `evaluate_holdout`／GLOBAL admission gate。54 Python tests、5+7 Node tests、15 Edge screenshots 全綠。
- **治理為主**：後期 `aedb14c..3e94891` 差量 300 files；evidence 229、artifacts 21、docs/AMBP/governance 15、other 28、`src/cnpgp` 3、tests 4；沒有 `games/` 功能變更。
- **DOGFOOD 標籤校正**：iteration 4 是 **CNPGP self-hardening / RCA**，不是嚴格來源定義的完整 game-production DOGFOOD；`NATURAL_GAME_DOGFOOD_NOT_OBSERVED` 仍成立；AES 沒有上游升級，B5 CR-16 仍 HOLD。詳見 `docs/SESSION-AUDIT-2026-12-21.md`。

## 3. 工程衛生（本地）

- 已安全移除 `CNPGP_Workspace/.tmp`：1,801 files / 25,180,549 bytes（約 24.01 MB），內容是重複的 private test install、LKG 副本與 local test venv；皆可由 `dist/`、`plugin-dist/` 與 script 重建。
- 已檢查並確認無殘留 `cnpgp-edge-*` browser temp profiles、`__pycache__`、`.pytest_cache`、`build/`、`src/cnpgp.egg-info`（非 `.git`／ignored）。
- 證據保留：`dist/`、`plugin-dist/`、`evidence/`、`aes-dogfood/`、`research/`；AES 原始 dogfood 在 `C:\Projects\Agent_Workspace\AES_Workspace\cnpgp-dogfood\`；CKRS audit 原始 run 在 `AES_Workspace\cnpgp-dogfood\research\dogfood-loop-audit-2026-12-21\`。
- 清理紀錄：`evidence/delivery/session-cleanup-manifest.json`。
- 未修改任何上游 AES/PA-ASES/CKRS workspace；未把憑證寫入 repo/log/argv/artifact。

## 4. 已關閉

- 四份來源研究、CKRS v0.5 研究與 AES 綁定；真 PA-ASES AMBP r3 (`scope_state=OPEN`)。
- Game-neutral CNPGP engine、8 Skills、plugin/wheel/full ZIP、兩個原創參考遊戲。
- AES M1 控制收據、B5 seam 記錄與分 DB workaround、自然代碼缺陷 self-hardening RCA。
- Owner 授權 main-primary promotion、public repo、GitHub Release `v0.1.0`、main 合併與 release asset 讀回。
- 本地工程衛生清理、final CKRS audit、完整 CLOSEOUT/HANDOFF。

## 5. 未關閉（HOLD／下一 session）

1. AES B5 CR-16 same-DB `GOAL_KEY_CONFLICT`：未修 AES upstream；保留 HOLD 與提案，見 `HANDOFF.md`。
2. 正式 qualification：host attestation、PA-ASES J5、protected verifier／CI、formal provider admission。
3. 真正 game-production 自然 DOGFOOD：目前 `NATURAL_GAME_DOGFOOD_NOT_OBSERVED`；需新版本分支上的真實遊戲 blocked task，不可移動 `v0.1.0`。
4. 獨立 unseen-game holdout、人評、音訊實聽、目標 GPU 與記憶體認證。
5. License 仍 `LicenseRef-CNPGP-Proprietary-Pending`；public source/release 已授權，但未選定 OSS。
6. `v0.1.0` release tag/資產 immutable；任何後續源碼／Release 變更需新版本／新 tag，勿改寫 `v0.1.0`。

## 6. 最終狀態字串

`MAIN_PRIMARY_RELEASED_V0_1_0 / OWNER_AUTHORIZED_PUBLIC_RELEASE / SESSION_ENGINEERING_CLOSED_LOCAL / CNPGP_SELF_HARDENING_RCA_LOCAL / NATURAL_GAME_DOGFOOD_NOT_OBSERVED / QUALIFICATION_NOT_ACHIEVED`
