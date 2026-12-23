# CNPGP — Session CLOSEOUT（v0.2.2 Main Primary Release + AES 全棧 LOOP 修補）

> **結案日期：** 2026-12-22（Asia/Taipei）
> **Product／main-primary：** `CNPGP 0.2.2` / `MAIN_PRIMARY_RELEASED_V0_2_2`
> **Release commit：** `556dec3a5c22a6a988dc3b4b75423ff95ae80a9a`
> **Annotated tag `v0.2.2` object：** `7b5bfff7503a46999a6fd022cb178517529efece`
> **GitHub Release：** id `492747830`，<https://github.com/shw097-team/CNPGP/releases/tag/v0.2.2>
> **Final main after evidence commit：** `1d4a0e82492f3c6766c1cb66d4ad146f4e02bbcb`（後續 closeout 文件提交只推進 main，不回寫 tag/Release）
> **Claim ceiling：** `TEST_ENV_ONLY_LOCAL_STRUCTURAL` / `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`；`formal_qualification=false`、`host_authenticity_verified=false`。

## 1. 本 SESSION 執行內容與升格稽核

### 1.1 從候選升格為主用、併入 main 並上推的項目（全部確認）

| 項目 | 本地主用位置 / 驗證 | 上推狀態 |
|---|---|---|
| v0.2.1 post-release audit repair（D1–D11） | `abcb3c3`，已含於 v0.2.2 `556dec3` | ✅ push main（`12811fd`、`b355640`、`556dec3`） |
| AMBP r7 truth repair + 真 Compiler 重編 | `AMBP/sources.json` → `AMBP/bundle/bundle.json` digest `393f3241…3bd5b50` | ✅ main + full/plugin zip |
| `AMBP/MASTER-BLUEPRINT.md`、`AMBP/README.md` 重寫 | r7/v0.2.2 真況、無舊 digest/75-65-70/重複 addendum | ✅ main + full/plugin zip |
| 還原 `dist/cnpgp-0.2.0-*` 歷史 bytes | 與 `git show v0.2.0:<path>` 3/3 相同 | ✅ main（tag/Release 未動） |
| `stack/capability-registry.json`（23 capabilities） | REUSE 4 / ADAPT 16 / DEFER 3；7 負向 tests | ✅ main + full zip + plugin zip |
| `stack/provider-identity-crosswalk.json` | 7 mappings + 9 exact + 1 internal，17/17 lock providers | ✅ main + zip |
| `contracts/domain/capability-registry.schema.json`、`scripts/verify_capability_registry.py`、`tests/test_capability_registry.py` | gates 9/10 PASS；license 63.64% 已記 gap | ✅ main + full zip |
| `AMBP/machine/machine_summary.json`、`AMBP/OIRP-ATOMS.jsonl`、`AMBP/r7/requirement-coverage.tsv`、`semantic-audit.json`、r7 metadata | 全部 truth repair（D5–D9） | ✅ main + full/plugin zip |
| README.md / AGENTS.md 完整重構（v0.2.2） | root README/AGENTS；full zip 內 README+AGENTS；plugin zip 內 README | ✅ main + full zip（plugin zip 依原 PLUGIN_FILES 設計只含 README，不含 AGENTS.md） |
| v0.2.2 版本/契約/鎖檔綁定 | `src/cnpgp` 0.2.2、pyproject/plugin manifests、contracts/cac/collaboration.json v0.2.2、lock/profile/lock-profile-update 同步 | ✅ main + dist |
| v0.2.2 release assets（6） | wheel 55,512；plugin 2,278,084；full 69,261,467；SHA256SUMS、ARTIFACTS.json、DELIVERY-MANIFEST.json | ✅ GitHub Release 6 assets uploaded；evidence commit `1d4a0e8` push main |
| release procedure 腳本歸位 | `evidence/release-v0.2.2/procedure/`（promote / create_release / note_remote） | 本 closeout commit 納入 main |

### 1.2 未被錯誤放進可棄層或候選層的確認

- 工作樹於 release 前後檢查：所有過審項目都在 tracked main tree、plugin-dist、full zip、dist 與 GitHub Release；**無任何已驗證成果只存在 `.tmp` 或 ignored 暫存**。
- `.tmp/`（1,553 files / 24,095,239 bytes）全部是本 session 的 scratch/venv/log；歸位有用 procedure 後已刪除。
- `games/windforge-expedition/.godot`、`plugin-dist/cnpgp/games/windforge-expedition/.godot` import cache 已刪除。
- `.toolchain/installed`、`.toolchain/delivery`（含 v0.2.1 acceptance EXE）為 ignored 本地工具/交付資產，依政策保留；未入 repo；`.toolchain/downloads` 不存在。
- 歷史資產：`dist/*0.1.0*`、`dist/*0.2.0*`、`dist/*0.2.1*` 保留且與對應 tags 一致；`v0.1.0`／`v0.2.0`／`v0.2.1` tags objects 未變。
- 依設計留在 DEFER 的能力 3 項（`terrain.generate`、`physics.simulate`、`navigation.solve`）有 `reactivation_condition`，屬明示非當前 scope，不是遺漏候選。
- 已知 OPEN_BLOCKING／RECORDED 殘留（R-A1…R-D2）明列於 `research/audit-v021-2026-12-22/findings.json`，未冒充完成。
- 邊界註記：`dist/ARTIFACTS.json` 的 `source_commit` 為建置當下的 `b355640…`（pre-release snapshot，build 先於 release commit 屬既有流程）；release identity 由 tag `v0.2.2`/commit `556dec3` 綁定。

## 2. 驗證結果

| 檢查 | 結果 | 證據 |
|---|---|---|
| pytest | **90 passed** | `evidence/release-v0.2.2/pytest.txt` |
| Node R1 / R2 | 5/5、7/7 | `evidence/release-v0.2.2/node-r1.txt`、`node-r2.txt` |
| full-landing verifier | `CNPGP_FULL_LANDING_VERIFIED_LOCAL_R7` errors=[] | `evidence/release-v0.2.2/full-landing-verification.json` |
| capability registry | `CAPABILITY_REGISTRY_STRUCTURAL_OK`、RFCC gates 9/10 | `evidence/release-v0.2.2/capability-registry.json` |
| toolchain adjudication / AMBP / fullstack / domain guard | PASS | `evidence/release-v0.2.2/*` |
| release verifier | `RELEASE_VERIFIED_LOCAL_STRUCTURAL` version 0.2.2 errors=[] | `evidence/release-v0.2.2/release-verification.json` |
| wheel / plugin CLI readback | version `0.2.2` / status `MAIN_PRIMARY_RELEASED_V0_2_2` | `wheel-version-readback.json`、`plugin-version-readback.json` |
| secret scan | 0 findings | `evidence/release-v0.2.2/secret-scan.json` |
| remote readback | main、tag、Release、6 assets 已讀回 | `evidence/release-v0.2.2/remote-readback.json`、`github-release.json` |

## 3. 工程衛生整理（本 session）

- 刪除 `.tmp/`：1,553 files、24,095,239 bytes（scratch scripts、venv、recompiled test、logs）。
- 保留並歸位：`evidence/release-v0.2.2/procedure/`（3 個 release 流程腳本 + README；不含任何密鑰）。
- 刪除 `.godot` import caches（遊戲目錄與 plugin-dist 各 1）。
- 無殘留 `__pycache__`／`.pytest_cache`／`build`／`*.egg-info`／`.venv`（`.toolchain` 除外）。
- 憑證 helper 位於 repo 外 `AES_Workspace\research\cnpgp-v021-audit-push-tmp`，已於 push 後移除。
- `DELIVERY-MANIFEST.json` 重建並通過 `verify_release` 自檢；secret scan 0。

## 4. 未關閉殘留（HANDOFF 續作項目，不阻擋本地 v0.2.2 使用）

- R-A1（P0）：33 U-T 的 evidence_ref 指向 `execution-records.json`（無 U-T raw）。
- R-A2（P0）：requirement-coverage case/task 級追溯模板化；52/83 acceptance oracle 文字與 sources expected 不同。
- R-A3（P1）：64/83 acceptance 為 `HISTORICAL_BASELINE_NOT_R7_EXECUTION`。
- R-B1（P1）：9 SBB decisions 不符合 domain acquisition-decision schema；`provider_state="Qualified"` 與 registry 0 Qualified 衝突。
- R-B2（P1）：provider-registry/lock 不符合 `provider.schema.json` 資料模型。
- R-B3（P1）：capability registry license coverage 63.64%（缺 aes-pa-ases/blender-python/git/python 明確 license）；3 個 DEFER 能力。
- R-C1（P2）：lifecycle receipts hash 可驗但內容模板化。
- R-D1（P1）：`AMBP/machine/checkrun_contract.tsv` 舊 NOT_RUN/HOLD 列。
- R-D2（P2）：文件/時間戳/skills legacy 引用。

## 5. 回滾

- 產品回滾：歷史 tag／Release `v0.2.1`、`v0.2.0`、`v0.1.0`（immutable）。
- AMBP 回滾：`AMBP/archive/sources-2026.12.21-r6.json` + `AMBP/archive/bundle-2026.12.21-r6/`。
- Toolchain 回滾：`evidence/toolchain-install/ROLLBACK.md`；private delivery：`evidence/release-v0.2.1/lkg-rollback.json`。

**最終狀態：** `MAIN_PRIMARY_RELEASED_V0_2_2 / RELEASE_VERIFIED_LOCAL_STRUCTURAL / CAPABILITY_REGISTRY_STRUCTURAL_OK / REMOTE_READBACK_VERIFIED / HISTORY_V0_1_0_V0_2_0_V0_2_1_IMMUTABLE / LOCAL_HYGIENE_CLEAN / BACKGROUND_ONLY / SESSION_CLOSED`


## R8 Amendment Note

After this v0.2.2 snapshot, main advanced to AMBP `2026.12.23-r8` closing audit residuals R-A1..R-D2 with per-case real evidence under `evidence/r8/`; `v0.2.2` tag and release assets are unchanged.
