# CNPGP — HANDOFF FOR NEW SESSION（AMBP r4 + Toolchain Installation Adjudication）

> 先讀本檔，再讀 `CLOSEOUT.md`。本移交取代上一版 v0.1.0 session 的入口；舊 v0.1.0 release 與其歷史證據仍保留。  
> 功能／裁定基線：`main` `32b765f1ce936aebc51ec984d45b76744136236e`（closeout/HANDOFF docs commit 為其後最新 main HEAD，於新 session 用 `git log -1` 確認）。  
> **證據上限：** `TEST_ENV_ONLY_LOCAL_STRUCTURAL`；`formal_qualification=false`、`host_authenticity_verified=false`。

## 1. 一眼看懂目前狀態

- **Repo：** <https://github.com/shw097-team/CNPGP>
- **Product release（歷史、immutable）：** `MAIN_PRIMARY_RELEASED_V0_1_0`；version `0.1.0`；tag `v0.1.0` peeled commit `6b82f2c0a42a95af2a143a286971e9954dca887c`。
- **AMBP construction baseline（本次升格主用）：** `2026.12.21-r4`、`MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`、`scope_state=OPEN`；真 Compiler `0.3.5` bundle digest `e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e`。
- **Toolchain installation adjudication：** `INITIAL_RULING_ACTIVE_FOR_T-U04B`；`TG-INSTALL-01`、`TG-INSTALL-02`、`TG-INSTALL-03` 全部 `NOT_RUN`；**本 SESSION 沒有實際安裝任何外部工具**。
- **Runtime CLI：** `python -B -m cnpgp version` 應顯示 `version 0.1.0`、`releaseStatus MAIN_PRIMARY_RELEASED_V0_1_0`、`ambpRevision 2026.12.21-r4`、`ambpStatus MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`、`formalQualification false`、`hostAuthenticityVerified false`。
- **證據等級：** 87 Python tests（r4 77 + install-adjudication 10）、R1 5 / R2 7 Node tests、fresh Edge 15 screenshots、CKRS JIT COMPLETE、AES M1 local receipts；全部 `TEST_ENV_ONLY`，不是 J5/host attestation/formal qualification。
- **License：** `LicenseRef-CNPGP-Proprietary-Pending`；Owner 已授權 public source 與 v0.1.0 historical release，但未選定 OSS。

## 2. 從哪裡讀起（閱讀順序）

1. `CLOSEOUT.md`（本 SESSION 完整結案、升格稽核、衛生與 HOLD）
2. `AMBP/TOOLCHAIN-INSTALLATION-ADJUDICATION.md`（外部工具鏈安裝初步裁定＋`TG-INSTALL-01/02/03`）
3. `AMBP/HANDOFF-AMBP-R4.md`（AMBP r4 專門施工移交）
4. `AMBP/MASTER-BLUEPRINT.md`、`AMBP/README.md`（r4 主藍圖與真 bundle）
5. `verification/AMBP-R4-ACCEPTANCE.md`
6. `docs/AMBP-R4-UPGRADE-NOTES.md`
7. `evidence/toolchain-installation-adjudication/`（verifier、remote readback、hygiene、secret scan）
8. `research/ambp-upgrade-r4/`（CKRS JIT audit、manifest、source locators）
9. `aes-dogfood/README.md` → `aes-dogfood/ambp-r4/`；原始 copy 在 `AES_Workspace/cnpgp-dogfood/ambp-r4/`
10. 歷史 v0.1.0：`RELEASE-v0.1.0.md`、`docs/SESSION-AUDIT-2026-12-21.md`（舊 release 不被本次改寫）

## 3. 本地資料位置與邊界

- **CNPGP canonical workspace：** `C:\Projects\Agent_Workspace\CNPGP_Workspace\`
  - 源碼：`src/cnpgp/`、`games/`、`generators/`、`scripts/`
  - AMBP r4：`AMBP/`（`bundle/` 真 compiler 產生，禁止手改；`archive/` 是 r3 LKG）
  - 契約：`contracts/cac/`、`contracts/domain/`
  - 證據：`evidence/ambp-upgrade-r4/`、`evidence/browser-r4/`、`evidence/toolchain-installation-adjudication/`、`research/ambp-upgrade-r4/`
  - AES repo 摘要副本：`aes-dogfood/ambp-r4/`
- **AES dogfood 原始資料位置：** `C:\Projects\Agent_Workspace\AES_Workspace\cnpgp-dogfood\ambp-r4\`
  - 61 files：`inputs/`、`raw/`、`results/`、`activation.json`、`goal-binding.json`、`plan-revision-1.json`、`grant-T-U00.json`、`ticket-T-U00.json`、`result-receipt-T-U00.json`、`state.db`、`summary.json`。
  - 最終 closeout push 後的遠端 main/tag 讀回：`final-remote-readback.json`（同目錄；repo 內的 `evidence/toolchain-installation-adjudication/remote-readback.json` 是 push 前基線）。
- **歷史 release assets：** `dist/`、`plugin-dist/`、`DELIVERY-MANIFEST.json`、`RELEASE-v0.1.0.md`。它們是 immutable v0.1.0 assets，**不含**後續 AMBP r4/安裝裁定源碼更新；除非 Owner 授權新版本／新 tag，不要重建或覆寫。
- **不要修改：** `C:\Projects\Agent_Workspace\AES_Workspace\AES`、`AES-PA-ASES`、`AES-CKRS` upstream（只讀）；不要把暫存憑證放進 repo/log/argv。
- **`.tmp`：** 本 SESSION 清理後不存在／保持空；不要把正式交付或 evidence 放回 `.tmp`。

## 4. 新 SESSION 快速驗證命令

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "$PWD\src"
python -B -m cnpgp version
python -B scripts\verify_toolchain_install_adjudication.py --out evidence\toolchain-installation-adjudication\verification.json
python -B scripts\verify_ambp_upgrade.py --out evidence\toolchain-installation-adjudication\ambp-verification.json
python -B -m pytest -q -rs -p no:cacheprovider
Push-Location games\spectrum-harbor; node --test tests/*.test.mjs; Pop-Location
Push-Location games\neon-tactics; node --test tests/*.test.mjs; Pop-Location
python -B scripts\secret_scan.py --root .
```

預期：ADJUDICATION_VERIFIED_LOCAL_NOT_INSTALL（46 tools、3 gates NOT_RUN、12/12 Selected covered）、STRUCTURAL_OK_NOT_FORMAL、87 passed、5/7 Node passed、secret scan 0 findings（限定範圍）。`AMBP/bundle/` 不要手改；重建會改變含 `created_at` 的 bundle digest，需同步更新 README/MASTER/研究報告並重跑 verifier。

Manifest 現況：

- `AMBP/upgrade/AMBP-R4-DELIVERY-MANIFEST.json`：134 entries，r4 + installation adjudication 交付清單（本次已驗 missing=0/mismatch=0）。
- `research/ambp-upgrade-r4/delivery-manifest.json`：CKRS 26 files verified。
- 頂層 `DELIVERY-MANIFEST.json`：v0.1.0 historical release manifest，不要拿來驗目前 main tree。

## 5. 下一步施工佇列（嚴格順序）

### Step 1 — T-U04B / `TG-INSTALL-01`（先做；目前 NOT_RUN）

依 `AMBP/TOOLCHAIN-INSTALLATION-ADJUDICATION.md` 與 `AMBP/upgrade/toolchain-installation-adjudication.json`：

1. 在 repo 外／ignored 的隔離 toolchain root 下載/安裝或嘗試：
   - Godot Editor（含 CLI）
   - 與 editor 精確匹配的 Godot Export Templates
   - Blender（含 CLI / built-in Python API）
   - glTF Validator
   - GUT
   - Godot Agent Kit（localhost-only）
   - FFmpeg
2. 每個工具留：official source/version/commit/checksum、license/rights、install path、binary/archive sha256、positive/negative smoke、lock/profile digest、rollback。
3. Godot Agent Kit 若安裝/loopback smoke 失敗：必須留 `BLOCKED_INSTALL` 具名原因與 Owner 核准 CLI/native-input fallback CR；不可默默略過。Godogen/godogen_assets 依 `TG-INSTALL-02`（Pillow/Trimesh、CR-25 裁定）處理。
4. 只有 gate pass 或具名 blocked/fallback 例外後，才可進 T-U05。**不要因為 r4 已寫 Godot profile 就當已安裝。**

### Step 2–4 — T-U05 → T-U06 → T-U07

- **T-U05：** Godot adapter、真輸入/state/replay/export、灰盒核心 loop；不修改舊兩款 Web 遊戲。
- **T-U06：** 3D AAF recipe/GLB/UV/rig/animation/collision/LOD/provenance；原創 art profile（Painted Frontier/Inked Myth）；`TG-INSTALL-02` 通過。
- **T-U07：** 原創 Windforge Expedition vertical slice（1 玩家/2 敵人/1 boss 或終章/2–3 升級/start-tutorial-death-retry-save-end），先 slice 合格再內容。

### Step 5–8 — T-U08–T-U11

- **T-U08：** same-build PDQS 60 criteria + HG15、AD-VQA L0–L6、原創 golden/anti-reference、fresh independent reviewer 保守取低；GPU/frame/input/audio 真機 raw。
- **T-U09：** reproducible Windows export/install/LKG/SBOM/rights/store kit；先過 `TG-INSTALL-03`（AES shared supply tool availability）。
- **T-U10：** natural game B2/B3 vs fixture/自硬化分欄、第三款 unseen-game sealed holdout（若授權）、舊兩遊戲回歸；沒有自然 incident 就記 `NATURAL_GAME_DOGFOOD_NOT_OBSERVED`。
- **T-U11：** protected required checks/provenance/CI CR、最終 Owner decision；不自簽。

### 其他必須續追的 HOLD

- AES M1 seam：`record-result` 後 `orchestrate next` 回 waiting（`RESULT_RECORDED` 非 terminal）；T-U01..T-U04 沒有第二張 AES ticket；見 `aes-dogfood/ambp-r4/summary.json` 與 `raw/06-post-result-next.json`。
- AES B5/CR-03 `GOAL_KEY_CONFLICT` strict same-DB 未關；AES P8 runtime `PLANNED`；AES/PA J5、host attestation、protected verifier/CI 未取得。
- PDQS/AD-VQA 尚未校準、無人類喜好/購買意願證據；目標 3D/GPU/audio 未測；unseen holdout、Steam/store、LicenseRef pending。
- CR-01..CR-25 全部保留（尤其 CR-22 SBB 粒度、CR-23 Owner 問句、CR-24 R31 去重、CR-25 工具優先級/別名漂移）。

## 6. 已升格、已清理與不可重做

- `7a25dfb`（AMBP r4）與 `32b765f`（install adjudication）都在 `main` 歷史；暫存候選分支已刪除（remote+local）。
- 本 SESSION 無任何外部工具安裝；`TG-INSTALL-01/02/03 = NOT_RUN` 是正確 HOLD，不是漏做證據。
- `.tmp`、測試 clone、askpass、credential store、`__pycache__`、`.pytest_cache` 均無殘留；`AES_Workspace\scripts` 空目錄已移除。
- **不可改寫**：`v0.1.0` tag/Release/assets、頂層 `DELIVERY-MANIFEST.json`、`AMBP/archive/` r3 LKG、歷史 `AC-01..19` 的 legacy scope。
- **不可偷渡**：AMBP r4 升格 ≠ 新產品版本/Release；Selected ≠ Installed；Qualified ≠ Active；local receipt ≠ host/J5/formal。
- 若需外部安裝/付費/API/公開發布/發新版本：另取 Owner 明示授權，並保留 raw 與 rollback。

## 7. 目前狀態字串

`AMBP_R4_MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION / INSTALL_ADJUDICATION_VERIFIED_LOCAL_NOT_INSTALL / PRODUCT_V0_1_0_IMMUTABLE / EVIDENCE_TEST_ENV_ONLY / NEXT_T-U04B_INSTALL_GATE_HOLD`
