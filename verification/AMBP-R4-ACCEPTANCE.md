# CNPGP AMBP r4 — 自檢、破壞性缺漏、回歸與驗收

> **結論：** `AMBP_STRUCTURAL_VERIFIED_LOCAL / MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`  
> **AMBP revision：** `2026.12.21-r4`；`scope_state=OPEN`；真 Compiler 0.3.5 bundle `e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e`。  
> **證據上限：** `TEST_ENV_ONLY_LOCAL_STRUCTURAL`；`host_authenticity_verified=false`、`formal_qualification=false`。本驗收只支持 r4 AMBP／契約／guard／local regression；**不支持** Windforge/Godot/native 3D/GPU/audio/PDQS 目標案例、Steam/發布或 host/J5。

## 1. 主要檢查結果

| # | 檢查 | 結果 | 證據 |
|---|---|---|---|
| 1 | 真 PA-ASES Blueprint Compiler 0.3.5 從 r4 sources 編譯 | PASS_LOCAL：4 PACK＋DAG＋discovery，`scope_state=OPEN`，bundle digest 見上 | `AMBP/bundle/bundle.json`、`AMBP/bundle/discovery.json` |
| 2 | r3 LKG 保留與 archive validator | PASS_LOCAL：`AMBP/archive/bundle-2026.12.21-r3/` digest `0432c2db…cddd`，可回滾 | `AMBP/archive/` |
| 3 | 結構驗證器 `scripts/verify_ambp_upgrade.py` | PASS：`STRUCTURAL_OK_NOT_FORMAL`、errors=[]；R01–R32、52 compiler cases、24 acyclic DAG、100 lifecycle、60 PDQS、15 HG、33 U-T、346 provider rows | `evidence/ambp-upgrade-r4/verification.json`、`verifier.txt` |
| 4 | Python 全套回歸 | PASS：**87 passed, 0 failed, 0 skipped**（r4 baseline 77＋install-adjudication 10）；含 domain-guard、AMBP/verifier、toolchain adjudication destructive tests + preflight hardening | `evidence/toolchain-installation-adjudication/pytest.txt`（r4 baseline 記錄於 `evidence/ambp-upgrade-r4/pytest.txt`） |
| 5 | R1/R2 Node baseline | PASS：Spectrum Harbor 5/5、Neon Tactics 7/7 | `evidence/ambp-upgrade-r4/node-r1.txt`、`node-r2.txt` |
| 6 | Edge CDP baseline（新輸出目錄，不覆寫舊證據） | PASS：R1 7 screenshots + R2 8 screenshots = 15；report status=PASS | `evidence/browser-r4/browser-report.json`、`evidence/ambp-upgrade-r4/browser-e2e.txt` |
| 7 | preflight strict/local | PASS：strict exit **2** `FORMAL_LOCK_NOT_ADMITTED`；local exit **0** `LOCAL_CANDIDATE_ONLY / TEST_ENV_ONLY` | `evidence/ambp-upgrade-r4/version-preflight.txt` |
| 8 | Provider lock hardening | PASS：zero digest／目錄字串 schemaDigest／missing controllerRef 被拒；src tree/schema tree/Edge binary/browser driver 皆有實際 sha256；formalAdmission=false | `tests/test_preflight.py`、`tests/test_ambp_upgrade.py`、`stack/toolchain.lock.json` |
| 9 | Provider registry 防降級 | PASS：267 個正規化 provider 名稱（346 matrix rows，重複別名合併），12 Selected、255 Named、**0 Qualified、0 Active**，精確版本/digest/license/smoke/rollback null；Godot Hybrid profile `SELECTED_NOT_QUALIFIED`、lock/receipt=null | `stack/provider-registry.json`、`profiles/production/godot-hybrid-3d.json` |
| 10 | PDQS/AD-VQA structural guard | PASS_LOCAL_STRUCTURAL：60 exact-set、HG15 exact-set、權重/門檻、雙獨立 review 保守取低、分歧>10、N/A 預註冊授權、duplicate JSON、path/symlink/reparse、tamper/missing/stale/NaN/bool/extra/path escape 全數有正向與負向測試 | `evidence/ambp-upgrade-r4/pytest-domain-guard.txt`、`tests/test_domain_guard.py` |
| 11 | OIRP / 來源反向 | PASS_STRUCTURAL：15 atoms（8 explicit prompts、4 inferred、1 conflict、2 rejected）；quotes 在授權來源行號範圍內；R22–R32 皆有 atom/lifecycle/PDQS/U-T/Owner 對應；原問句未被升格 | `AMBP/OIRP-ATOMS.jsonl`、`AMBP/OIRP-COVERAGE.json`、`AMBP/upgrade/requirement-coverage.tsv` |
| 12 | CKRS 研究稽核 | PASS：strict report-audit `ok=true`、missing_dimensions=[]、locator_count=23、source coverage 1.0；僅 exact lexical + report coverage，不是 QMD/formal | `research/ambp-upgrade-r4/report-audit.json`、`research/ambp-upgrade-r4/research-report.md` |
| 13 | AES CLI M1 control receipts | PARTIAL_LOCAL：真實 goal/plan/activation/ticket/grant/verify-grant ALLOW + wrong-scope DENY + result receipt；T-U00 有收據。`record-result` 後 next 出現 waiting seam，T-U01..T-U04 僅 workspace 驗證 | `aes-dogfood/ambp-r4/summary.json`、`aes-dogfood/ambp-r4/raw/` |
| 14 | secret scan | LIMITED：限定 scanner 掃 522 檔、skip 969 檔、0 findings；**不**宣稱全 repo 無秘密，U-T28 保持 HOLD | `evidence/ambp-upgrade-r4/secret-scan.txt` |

## 2. U-T01..U-T33 disposition（r4 truth）

`AMBP/acceptance/cases.tsv` 中所有 `CNPGP-AC-01..19` 均標 `r4_disposition=LEGACY_ONLY_NOT_R4_BASELINE`；它們只是 v0.1.0 歷史證據，不是 r4 新藍圖通過。U-T 分佈：

- **PASS_LOCAL_STRUCTURAL_R4（4）：** `U-T01`（基線 pytest/Node/Edge）、`U-T02`（strict/local preflight）、`U-T06`（真編譯/source/OIRP/bundle 結構）、`U-T20`（PDQS guard exact 60/HG15/floors）。
- **PARTIAL_LOCAL_STRUCTURAL_R4（4）：** `U-T03`（zero digest/schema/wrong pin 已測；CKRS exact tree 未重跑）、`U-T07`（provider registry/Godot HOLD；未測齊 stale license/expired decision）、`U-T21`（guard 雙 reviewer 結構；無真正獨立外部人評）、`U-T22`（tamper/missing/path/symlink 部分；無 wrong oracle/producer 完整矩陣）。
- **HOLD（4）：** `U-T04`（CR-03 strict same-DB 未跑）、`U-T23`（自然 game incident 未觀察）、`U-T27`（unseen holdout 未取得）、`U-T28`（secret scan/SBOM/rights/provenance 未完整）。
- **NOT_RUN（21）：** `U-T05, U-T08, U-T09–U-T19, U-T24–U-T26, U-T29–U-T33`。其中 Godot/Blender/GLB/Windforge/native GPU/audio/store/required-check 是後續施工；不得從現有 Edge 2D/2.5D 證據推導 PASS。

## 3. PDQS / HG / AD-VQA 目標狀態

- `AMBP/upgrade/pdqs.tsv` Q01.1–Q12.5 = **60/60 NOT_RUN**。
- `AMBP/upgrade/hard-gates.tsv` HG01–HG15 = **15/15 NOT_RUN**。
- `AMBP/upgrade/lifecycle.tsv` 001–100 = **100 PENDING_IMPLEMENTATION**。
- `scripts/cnpgp_domain_guard.py` 只證明 local receipt 結構可被正確驗證/拒絕，不證明目標遊戲已達 PDQS 或有人類喜好。`STRUCTURAL_OK_NOT_FORMAL`、`formal_release=false` 為硬回傳。
- PDQS 是 CNPGP 內部候選協議，非 Valve 官方規格；未校準閾值不得當 formal，缺 fresh 雙 review 或分歧未解仍 HOLD。

## 4. 控制面與整合發現

1. **AES M1 seam：** T-U00 record-result 後 `orchestrate next` 回 `waiting=true, ticket=null`，因 `RESULT_RECORDED` 不在 terminal set `{APPLIED, MERGED, ACCEPTED}`，M1 無 host-event delegation/merge 過渡；未修改 AES upstream，未偽造 host event。見 `aes-dogfood/ambp-r4/raw/06-post-result-next.json` 與 summary B5 finding。若需多 slice 逐張 AES ticket，後續由 AES 權面提供合法 M2/M1 過渡或分 mission plan。
2. **Host probe：** `AVAILABLE` 但 `plan_available=false`、`plan_mode=portable_execplan_fallback`、`host_authenticity_verified=false`；因此只做 M1 local control receipts，不宣稱 native plan M3/J5。
3. **AES B5/CR-03：** 舊 `GOAL_KEY_CONFLICT` 同 DB 問題未因為本次換 pin 就自動關閉；strict same-DB 仍 HOLD（U-T04）。
4. **CKRS tree pin：** 實際 CLI tree 與 AES lock 相符（`dd09fa97…`）；歷史上 60640f48 同 SemVer 不同樹的正式查核仍列 CR-02，不因字串相符而 formal。
5. **CKRS report-audit：** 首輪因維度提示與來源覆蓋不足失敗，補齊後成功；不掩蓋首次失敗，如需要可由執行 raw 再現。

## 5. 整合／回歸／需求覆蓋／衝突／鏈路／治理檢查

- **整合回歸：** core 未重寫；舊 54 Python tests 與 12 Node tests 保持並新增測試全綠；Edge fresh baseline 不覆寫歷史 browser evidence；舊 R1/R2 Web profiles 未強轉 Godot。
- **來源反向：** sources → OIRP → R22–R32 → PACK → U-T/lifecycle/PDQS → verifier/test → evidence 可雙向定位；缺歷史來源記錄在 CR-01/18，不以推測補寫。
- **需求覆蓋：** R22–R32 全部有 atom/lifecycle/U-T/owner/surface；100/60/15/33/225/72/49 counts 由 extraction-summary 與 verifier 交叉檢查。
- **工具選型與防降級：** 346 matrix rows/267 unique provider names 全列；appendix B 最小狀態與 appendix §5.6 衝突列 CR-25；未偷偷把任何候選設 Qualified/Active；external fields null，Godot null lock HOLD。
- **內部衝突：** CR-22 SBB 粒度、CR-23 問句 vs 採納、CR-24 R31 重複、CR-25 工具分級漂移；另有 AES pin、legacy release、B5 seam、CKRS tree、P8 planned 等原 CR-01..CR-21。
- **阻斷/降級：** 缺 host/J5、provider、3D/GPU/audio、reviewer/holdout、store 權限均不偷偷降級成 PASS，保留 DG01–DG12 claim ceiling。
- **治理過重：** 沒有新 scheduler/task store/第二 canonical writer；新增的 schema/guard/verifier 是領域薄投影；PDQS guard 只 aux；AES/PA/CKRS 通用能力未複製。主藍圖工具/文件為 projection，不膨脹成新 runtime。
- **單一 Owner：** Main 是唯一 canonical writer 與 accountable Owner；子代理唯讀；AES/CKRS/PA 保持原權面；release/formal/J5 分離。

## 6. 未關閉／後續施工入口

- **P0 前進條件：** 在獨立 tool dir 核准並 pin Godot/Blender/export templates/glTF Validator/GUT/FFmpeg；填 actual digest/license/smoke/rollback；解除 `godot-hybrid-3d` null lock；取得 AES/PA grant 後執行 T-U05–T-U08。
- **T-U07 Windforge：** 先 graybox → vertical slice 真 journey/win-loss/retry/save/exit → 才批量內容；不得以既有 R1/R2 代替。
- **T-U08 PDQS：** 目標 build 60 criteria、HG15、AD-VQA L0–L6、原創 golden/anti-reference、fresh 雙 reviewer、target GPU/audio/frame timing 全具備才可談 ≥85/75/80；本文件不提供任何目標 PDQS PASS。
- **T-U09–T-U11：** Windows clean export/install/LKG、SBOM/rights/store kit、自然 B2/B3 + unseen-game holdout、protected CI required-check CR 尚待另案；v0.1.0 tag/Release 保持 immutable。
- **正式資格：** host attestation、PA-ASES J5、protected verifier、OSV/SPDX/REUSE/CycloneDX/SLSA 由 AES/原權面或後續授權 CR 決定。

## 7. 回滾

`AMBP/archive/sources-2026.12.21-r3.json` + `AMBP/archive/bundle-2026.12.21-r3/` 為 AMBP LKG；產品 `v0.1.0` tag/Release 不在本次變更範圍。任何重建/回滾以不可變 digest 驗證，保留失敗 raw，不覆寫歷史 release。

## 8. Toolchain Installation Adjudication addendum

前輪 r4 有選型分類與 Selected/Installed 分離，但缺少「逐工具何時前必須實際安裝或嘗試」的明示閘門；已補 `AMBP/TOOLCHAIN-INSTALLATION-ADJUDICATION.md` 與 `AMBP/upgrade/toolchain-installation-adjudication.json/.tsv`（46 tools、12/12 Selected providers 覆蓋）：`TG-INSTALL-01` 於 T-U04B 後、T-U05 前必須實際安裝/嘗試 Godot Editor/Export Templates/Blender/glTF Validator/GUT/Godot Agent Kit/FFmpeg；`TG-INSTALL-02` 於 T-U06 前處置 Pillow/Trimesh/Godogen/godogen_assets CR-25；`TG-INSTALL-03` 於 T-U09 前確認共用供應鏈工具。三個 gate 目前皆 **NOT_RUN**、不宣稱任何新安裝；`scripts/verify_toolchain_install_adjudication.py` 與 `tests/test_toolchain_install_adjudication.py` 專責防漏裝/防降級驗證。
