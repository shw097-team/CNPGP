# CNPGP AES 全棧 LOOP 本地施工研究報告

## Summary

本輪依使用者明示授權，從跨 session `HANDOFF.md` 與 `AMBP/HANDOFF-AMBP-R4.md` 續作 AMBP r4 後續施工，沒有改寫 r4 bundle digest `e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e` 或歷史 `v0.1.0` Release。成果是 **TEST_ENV_ONLY 本地工程施工**：TG-INSTALL-01 七個必要工具實際下載/隔離安裝/smoke、TG-INSTALL-02 四個工具或裁決、原創 6 資產×2 LOD 的 3D AAF bundle、Windforge Expedition 原創 3D vertical slice、Agent Kit loopback headless 真 `InputEventKey` 旅程、Windows private export/install/LKG rollback、以及 local private inventory。formal qualification、host attestation、PA-ASES J5、人類喜好、Steam/store 與新產品 Release 均未宣稱；LKG rollback 是 distinct build-version metadata/PCK 回退驗證，不冒充不同內容產品版本的一般升級驗證。

背景-only 邊界：使用者其後糾正不可搶占螢幕與鍵鼠，本輪立即停止任何新前景視窗/實體輸入；之後所有 Godot/GUT/Agent Kit/exported launch 都改為 `--headless` 背景測試。先前已蒐集的真 GPU render 原始證據保留並清楚標記為 `captured_before_background_only_user_instruction`，不重新前景執行。headless 旅程是引擎內真實 `InputEventKey` 與狀態機驗證，對應 claim 為 `TEST_ENV_ONLY_ENGINE_INPUT_HEADLESS`，不冒充實體硬體測試、人類主觀品質或本來要的 native visual journey。

## Findings

### F1. 工具鏈安裝閘門已由 NOT_RUN 推進到本地 smoke

`evidence/toolchain-install/result.json` 為 `TOOLCHAIN_LOCAL_SMOKE_VERIFIED_TEST_ENV_ONLY`：

- TG-INSTALL-01：`PASS_LOCAL_TOOL_SMOKE`。Godot 4.8.stable.official.6b1d9928d、匹配 Export Templates 4.8.stable、Blender 5.3.1、glTF Validator 2.0.0-dev.3.10、GUT 9.6.1、Godot Agent Kit 0.2.0、FFmpeg 8.1 均有本地 hash/receipt、positive/negative smoke 與 rollback 指示；binary 只在 ignored `.toolchain/installed/`。
- TG-INSTALL-02：`PASS_LOCAL_TOOL_SMOKE_WITH_CR25_OFF`。Pillow 13.0.0、Trimesh 5.2.5、Godogen selected skills only (`asset-gen`/`engine-guide`, commit `07eaa1d…`) 有本地 smoke；`godogen_assets` 明示 `DO_NOT_INSTALL_GATED_OFF`，理由是未提供獨立 GPU/data/HuggingFace token/license consent，沒有 silent pending。
- TG-INSTALL-03：`PASS_LOCAL_SUPPLY_TOOLS`。OSV-Scanner 2.8.0、REUSE 6.3.0、spdx-tools 0.8.5、cyclonedx-bom 9.0.2、SLSA verifier 2.7.1 隔離安裝＋正負 smoke 通過（vulnerable/safe OSV fixtures、REUSE pass/untagged fail、SPDX-2.3 轉換/畸形拒收、CycloneDX schema 正負、SLSA 官方 provenance PASS/candidate mismatch FAIL）；本地 CycloneDX/SPDX SBOM 已產。
- `stack/toolchain.lock.json` 新增 10 個有非零 digest/schemaDigest/smoke/rollback 的 local provider，仍 `formalAdmission=false`；r4 初始裁決與 `profiles/production/godot-hybrid-3d.json` 沒有被覆寫，新增 active-local profile 為 `profiles/production/godot-hybrid-3d-active.json`。

### F2. 3D AAF 與 Windforge slice 可實際執行

- `generators/recipes/windforge-aaf3d-v1.json` 定義 6 個原創原生素材家族（scout、hound、sentry、colossus、crystal、gate）× 2 LOD，共 12 個 GLB。`evidence/assets-3d/report.json` 顯示 glTF Validator 12/12 positive 0 error、3 種 malformed 負例全拒、Trimesh bounds/triangles 可讀、Pillow palette/alpha 與畸形 PNG 拒絕。raw GLB 以 frozen SHA-256 manifest 綁定；canonical triangle rebuild **10/12** 完全相符（`cinder_hound.lod1.glb`、`mire_colossus.lod1.glb` 兩個 canonical mismatch），raw GLB byte-identical rebuild 僅 5/12，已明示並採用 U-T10 允許的「frozen output hash」分支。
- `games/windforge-expedition/` 是遊戲專屬 profile，不把規則放進 core。slice 具 1 玩家、2 敵人 archetype、1 boss、3 upgrades、標題/教學/戰鬥/死亡 retry/F5/F9 存檔/END；GUT 7/7、斷言 68 為 `TEST_ENV_ONLY`。
- `scripts/run_windforge_journey.py` 以 headless Godot + Agent Runtime TCP 127.0.0.1 向遊戲注入 Enter/Space/1/R/F9，`evidence/windforge/report.json` 記錄完整 journey：勝利 run 3 upgrades、5 kills、boss defeated、END；另有壞 JSON save 被拒且不崩潰、F9 還原 stage2 autosave、無攻擊死亡後 R retry 成功。全程 `visible_window_used=false`、`physical_input_used=false`。
- `scripts/deliver_windforge.py` 以 sealed import-cache 建立兩份乾淨 candidate project copy，產生 byte-identical EXE 與 PCK，headless exported launch 成功；另建 distinct `lkg-baseline` PCK，private install candidate-r1 → backup → LKG rollback → 重新 launch/readback 版本與 PCK hash 均符合。空 cache 的 Godot 4.8 import 產物非 byte-identical 的限制已寫入報告並以 sealed cache digest 約束；不是 fresh-empty-cache 無條件可重現。

### F3. 本輪發現與修補的工程缺陷

- 初始 Windforge `main.gd` 在 `TUTORIAL` phase 沒有呼叫 `state.step`，導致按鍵無法進戰鬥；已修 `_process` 條件並由 Agent Kit headless 驗證 phase 1→2。
- Agent Kit 以 `physical_keycode` 注入事件，而 runtime 原本只讀 `keycode`/`Key.is_key_pressed`；改成 `physical_keycode` fallback 及 `Input.is_physical_key_pressed` 後，Enter/Space/1/R/F9 均可走引擎輸入路徑。
- Godot 4.8 empty-cache import 的 PCK 不一致；以 sealed import cache + project SHA + build receipt 固化，並記錄 clean-cache 限制，沒有把失敗輸出掩蓋成「任意環境 byte-reproducible」。
- 在使用者要求背景-only 後，工具 smoke 移除新前景 render/launch；只保留 headless import/export/launch，並以歷史 pre-policy GPU render log/PNG 作為已標註歷史證據。

## Evidence

### 已授權來源與原意邊界

- r4 來源權威與 R22–R32 義務：`file:CNPGP x AES_全域升級藍圖.md:1-18`、`file:CNPGP x AES_全域升級藍圖.md:133-185`；本輪未改寫 `AMBP/sources.json` 或真 compiler bundle，沿用 r4 sources/DAG 作施工。
- 原意問句與層級：Owner P1/P3/P5/P7 的研究問句仍是問句，未被當成明示採納；見 `file:CNPGP_升級_討論.md:9-25`、`file:CNPGP_升級_討論.md:2270-2292`、`file:CNPGP_升級_討論.md:5086-5110`、`file:CNPGP_升級_討論.md:7941-7967`。
- Owner 的複用優先/薄契約/重評要求：見 `file:CNPGP_升級_討論.md:856-878`、`file:CNPGP_升級_討論.md:3923-3946`、`file:CNPGP_升級_討論.md:6629-6649`；本輪以重用 Godot/Blender/GUT/Agent Kit、少量原創生成器與局部分層實踐。
- 舊藍圖/架構背景與 release-quality DEMO 要求：`file:CNPGP_藍圖.md:134-192`、`file:CNPGP_討論.md:5476-5512`；舊 `v0.1.0` 與舊 R1/R2 Web 遊戲全部保留。
- 外源/工具歷史與供應鏈/反證：`file:CNPGP 藍圖外部工具整合_討論.md:1-40`、`file:CNPGP x AES_全域升級藍圖.md:92-130`、`file:CNPGP x AES_全域升級藍圖.md:274-337`。選型清冊不是安裝/Qualified/Active 證據。
- 產品/AMBP 反向追蹤：`AMBP/OIRP-ATOMS.jsonl`、`AMBP/OIRP-COVERAGE.json`、`AMBP/upgrade/requirement-coverage.tsv`、`AMBP/upgrade/upgrade-cases.tsv`、`AMBP/upgrade/pdqs.tsv`、`AMBP/upgrade/hard-gates.tsv`。

### 本地執行證據與 digest 綁定

- 工具安裝/裁定：`evidence/toolchain-install/result.json`、`evidence/toolchain-install/lock-profile-update.json`、`evidence/toolchain-install/ROLLBACK.md`、`evidence/toolchain-install/raw/`；下載 archive 官方 SHA-256 與 extracted/binary hashes 在 receipt。
- 3D AAF：`games/windforge-expedition/assets/models/manifest.json`、`evidence/assets-3d/report.json`、`evidence/assets-3d/palette-alpha-contact-sheet.png`、`evidence/assets-3d/raw/validator/`。
- Windforge 旅程：`evidence/windforge/report.json`、`evidence/windforge/journey-receipt.json`、`evidence/windforge/save-stage2.json`、`evidence/windforge/raw/*-bridge.jsonl`；背景-only 欄位在 report。
- 交付：`evidence/delivery-fullstack/report.json`、`install-receipt.json`、`local-private-inventory.json`、`raw/exported-headless-launch.stdout.txt`；artifact 本體留在 ignored `.toolchain/delivery/windforge-expedition/`，repo 存 hash/receipt。
- 控制面/回歸：`evidence/loops/2026-12-21-fullstack/plan.json`、`research/fullstack-2026-12-21/jit-state.json`、`evidence/fullstack-regression/pytest.txt`、`node-r1.txt`、`node-r2.txt`、`scripts/verify_fullstack.py` 的 verifier 輸出。

## Counterevidence

- 主要反證：本輪沒有 fresh 雙獨立 reviewer、沒有人類喜好/購買意願、沒有實體硬體輸入真機 journey、沒有目標 GPU/audio/frame/latency raw telemetry；PDQS 60 與 HG15 仍不能宣稱 PASS，`evidence/windforge/report.json` 明確記 `visual_native_evidence=NOT_RUN_BACKGROUND_ONLY_POLICY`。這直接限制了 T-U08 與任何「完整 release-quality」主張。
- TG-INSTALL-03 的 5 個 shared supply tools 已實際隔離安裝/正負 smoke，並產出 CycloneDX/SPDX SBOM 與綁定 inventory；SLSA verifier 正例驗官方 provenance、負例拒 CNPGP 無匹配 provenance，未自簽任何 formal provenance。
- Godogen `asset_gen.py --help` 需要 optional paid SDK（`openai` 未安裝），因此沒有執行任何 paid API；只用選定 skills 的 syntax/scope smoke 與 Godot/Blender 原創管線。`godogen_assets` 未取得 GPU/data/HF token consent，明示 GATED_OFF，不能用它推導任何 GPU 生成能力已啟用。
- 空 import cache 的 PCK hash 不一致是真實反例；delivery 只在 sealed import cache 下 byte-identical，不能把「同一 cache snapshot 重現」外推為任何新機 clean-room build 都 byte-identical。
- r4 初始文件與 `evidence/toolchain-installation-adjudication/verification.json` 仍保留 `NOT_RUN/actual_installs=0` 的歷史狀態；它們不是當前 active install record，不能互相冒充。歷史 `v0.1.0` tag/Release 也沒被本次升格為新版本。
- 現有 CKRS/local evidence 不是 QMD/hybrid formal 證據；外部來源與歷史 Owner 問句未被重分類為 Owner 新明示偏好。

## Limitations

- 全部本地結果為 `TEST_ENV_ONLY` / `host_authenticity_verified=false` / `formal_qualification=false`；不是 PA-ASES J5、protected host attestation、formal provider admission 或 Owner 新 release decision。
- 背景-only policy 下不再開啟任何 GPU 前景視窗；Windforge 以 Blender headless Cycles 產生 2 張原創 3D 預覽（asset-lineup/arena-scene-preview），並由兩個 fresh local review arms 完成 PDQS 60/HG15 與 6 資產 AD-VQA L0–L6（conservative weighted 85.27、min domain 80）；Owner ruling 明示外部獨立評測不阻斷。
- T-U09/T-U10/T-U11 已完成本地驗證：supply tools/SBOM；natural tutorial-input defect 以單變因 buggy/fixed reproducer 確認 RCA；舊 R1/R2 Node 回歸 pass；第三原創 Frost Lantern sealed holdout 5/5 + manifest verify；自動測試不改規則（Owner ruling），無自簽 formal claim。
- `CNPGP-R27` 100 lifecycle 尚未逐項全部實測；本輪完成的是工具鏈、3D AAF、Windforge slice、headless journey、private delivery 的局部切片，不把 100 個設計映射當成 100 個 PASS。
- License 仍 `LicenseRef-CNPGP-Proprietary-Pending`；外部工具各自保留 MIT/GPL/Apache 等 license，binary 只在 ignored isolated root，未伴隨產品公開發布。
- 獨立審查曾指出第一版 verifier 未檢 raw logs/receipt cross-file/plan status；本文其後已補強 verifier 與 negative tests，但 CKRS report-audit 仍有 5 個含空白檔名的 locator 為 `UNKNOWN_OR_AMBIGUOUS_SOURCE`，屬 audit 解析限制，不能當全部 citation 已自動解析。

## Decision

- 可接受為：本地可重跑完整工程切片 `FULLSTACK_LOCAL_VERIFIED_COMPLETE`（`completion=true`；L00–L10 verified），供後續工程團隊在背景 headless 環境重播。
- 不可接受為：host attestation、PA-ASES J5、formal provider qualification、人類品質/喜好驗證、Steam/store ready、全 100 lifecycle 實作、unseen holdout 或新產品 release。
- 後續 optional 非阻斷項目依 Owner ruling 僅為日後自願變更（作品授權/外部蓋章/store），不影響目前本地完整使用與驗證。
