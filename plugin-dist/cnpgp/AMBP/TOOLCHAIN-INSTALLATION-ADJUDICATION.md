# CNPGP AMBP r4 — External Toolchain Installation Adjudication（初步裁定）

> **版本：** 2026.12.21-r4-install-addendum-1  
> **狀態：** `INITIAL_RULING_ACTIVE_FOR_T-U04B`  
> **Owners：** Main（唯一 canonical writer / accountable Owner）；AES 控制面。  
> **本輪實際安裝：** 無（`actual_install_performed_this_turn=false`）。本檔是初步施工裁定與防遺漏閘門，不是安裝完成收據、formal qualification、host attestation 或新產品 release。

## 1. 確認前輪 r4 的既有狀態

前輪 r4 **有**工具選用分類，但**沒有**明確到可防止漏裝的逐工具安裝義務：

- 已有：`AMBP/upgrade/provider-matrix.tsv`（346 列）、`stack/provider-registry.json`（267 個 provider、12 Selected、255 Named、0 Qualified/Active）、`profiles/production/godot-hybrid-3d.json`（`SELECTED_NOT_QUALIFIED`、`lock_digest=null`、`qualification_receipt=null`）、`T-U04` profile/registry 工作、README/HANDOFF 的一般提醒「Selected 不等於已安裝」。
- 缺少：逐工具「什麼時候前必須實際安裝或嘗試」、「哪個 gate 阻擋 T-U05/T-U06/T-U09」、「若無法安裝要留什麼 blocked 例外」、「如何機械檢查 Selected/provider_refs 不得被默默略過」。
- **初步裁定（本檔生效）：** 將安裝義務顯式化為三個施工閘門 `TG-INSTALL-01`、`TG-INSTALL-02`、`TG-INSTALL-03`；在 gate pass 或具名 blocked 例外前，下游任務不得開始。工具的 Selected/Named 狀態永遠不能當成已安裝或 Qualified。

## 2. 初步裁定總表（先決策，後執行）

完整逐工具資料（46 tools）：

- 機器可讀：[AMBP/upgrade/toolchain-installation-adjudication.json](C:/Projects/Agent_Workspace/CNPGP_Workspace/AMBP/upgrade/toolchain-installation-adjudication.json)
- TSV 投影：[AMBP/upgrade/toolchain-installation-adjudication.tsv](C:/Projects/Agent_Workspace/CNPGP_Workspace/AMBP/upgrade/toolchain-installation-adjudication.tsv)
- Schema：[contracts/domain/toolchain-installation-adjudication.schema.json](C:/Projects/Agent_Workspace/CNPGP_Workspace/contracts/domain/toolchain-installation-adjudication.schema.json)
- Coverage：全部 12 個 provider-registry Selected ID 已逐一映射，uncovered=[]。

### TG-INSTALL-01｜T-U05 前必須實際安裝/嘗試（7 個工具）

`T-U04A`（profile/registry/本裁定，已完成）不等於 gate pass。`T-U04B` 必須在 T-U05 Godot adapter/graybox 前完成並留證：

| Tool ID | 工具 | 初步安裝裁定 | 截止 | 安裝驗收重點 |
|---|---|---|---|---|
| CN-TL-GODOT-EDITOR | Godot Editor（含 Godot CLI） | `INSTALL_REQUIRED` | `T-U04B` | 精確版本、官方 checksum、headless import、真實 render/launch、fresh Windows export、wrong-version negative |
| CN-TL-GODOT-EXPORT-TEMPLATES | 匹配版 Godot Export Templates | `INSTALL_REQUIRED` | `T-U04B` | 與 editor 單一版本匹配、clean export、錯版拒絕 |
| CN-TL-BLENDER | Blender（含 CLI / built-in Python API） | `INSTALL_REQUIRED` | `T-U04B` | 精確版本、headless geometry smoke、GLB 匯出/匯入、畸形輸入 negative、rebuild/frozen hash |
| CN-TL-GLTF-VALIDATOR | Khronos glTF Validator | `INSTALL_REQUIRED` | `T-U04B` | valid GLB accept、broken GLB/wrong UV/rig/chunk reject |
| CN-TL-GUT | GUT | `INSTALL_REQUIRED` | `T-U04B` | pass+fail 實跑、exact-case 輸出；GdUnit4 不得雙裝 |
| CN-TL-GODOT-AGENT-KIT | Godot Agent Kit adapter（localhost only） | `INSTALL_ATTEMPT_REQUIRED` | `T-U04B` | 實際安裝嘗試＋loopback/input/screenshot smoke；若失敗，必須記錄 `BLOCKED_INSTALL`＋Owner 核准 CLI/native-input fallback CR，不得默默略過 |
| CN-TL-FFMPEG | FFmpeg | `INSTALL_REQUIRED` | `T-U04B` | 精確 build、encode/decode/audio sync smoke；不得變成遊戲 runtime 依賴 |

> `CN-TL-GLTF-FORMAT`（glTF/GLB）是格式標準，不是安裝物；它的安裝義務由 Blender/Godot 與 glTF Validator 的 smoke 履行。

### TG-INSTALL-02｜T-U06 前必須安裝/裁定（4 個工具）

| Tool ID | 工具 | 初步裁定 | 截止 | 驗收／防遺漏 |
|---|---|---|---|---|
| CN-TL-PILLOW | Pillow | `INSTALL_REQUIRED` | `T-U06` | malformed image reject、palette/alpha/silhouette smoke |
| CN-TL-TRIMESH | Trimesh | `INSTALL_REQUIRED` | `T-U06` | malformed mesh reject、bounds/units/pivot smoke |
| CN-TL-GODOGEN | Godogen 選定 Skills（engine-guide/asset-gen only） | `INSTALL_ATTEMPT_REQUIRED` | `T-U06` | 實際嘗試 pin/license/原創 sample export；不得載入整套 workflow/scheduler；失敗留 `BLOCKED_INSTALL` |
| CN-TL-GODOGEN-ASSETS | godogen_assets（gated GPU asset generator） | `HOLD_CR25_DECIDE_BEFORE_GATE` | `T-U06` | T-U06 前必須解 CR-25：選擇 pin/install（需 GPU/data/license consent）或 `DO_NOT_INSTALL_GATED_OFF`；禁止 silent pending |

### TG-INSTALL-03｜T-U09 前確認共用供應鏈（5 個工具）

OSV-Scanner、REUSE Tool、SPDX、CycloneDX、SLSA/attestation：初步裁定為 `VERIFY_SHARED_AVAILABILITY`，經 AES 共用工具鏈確認可用或留下 `BLOCKED` 記錄；CNPGP 不自建第二供應鏈控制面，也不自簽 formal provenance。

### 條件式、不安裝與既有重用

- **D_CONDITIONAL_ON_DEMAND（7 個，不批量安裝）：** LimboAI、GLoot、Dialogic、Ink、GameFactory-3A、GeoMeshy、Godot AI MCP/satellite MCP。只有 T-U05/T-U06/T-U07 真的出現對應 capability gap 且完成 SBB/權利/兼容裁定時，才可 install；本裁定已建立觸發器，避免遺忘。
- **E_DO_NOT_INSTALL（14 個）：** GdUnit4 為替代測試框架 HOLD（不得與 GUT 雙裝）；ComfyUI、Meshy、Tripo、Replicate、ElevenLabs、Mixamo 屬 gated/付費/資料同意服務，預設 OFF；Unity/Unreal、Babylon.js、Bevy、WASD Engine、Draum、ThreeDog.js、ThreeNative 為 reference-only。
- **F_EXISTING_REUSE（8 個）：** AES 0.6.0、CKRS 0.5.1、PA-ASES Compiler 0.3.5/FDE 0.1.1、Python 3.11.9、Git 2.53.0、Node.js/npm、Edge 159.0.4402.72、pytest 已在 local baseline 驗證；無需重新安裝，但仍不是新 provider qualification。

## 3. 安裝完成定義（防止 Selected 冒充 Installed）

任何 `INSTALL_REQUIRED` / `INSTALL_ATTEMPT_REQUIRED` 工具要讓 gate pass，至少需：

1. 實際 upstream/source URL、精確 version/commit、官方 checksum 或 archive/build sha256；
2. license、rights、第三方內容來源記錄；
3. 安裝於 repo 外或 ignored isolated toolchain root，不提交 binary；記錄實際安裝路徑與 binary/archive digest；
4. 真正的 positive smoke、negative control、stdout/stderr/exit/raw；
5. `stack/toolchain.lock.json` / profile 更新實際 digest、schemaDigest、smoke receipt、rollback；
6. rollback/uninstall 與舊 profile 讀回；
7. `TG-INSTALL-*` gate 與 `AMBP/machine/checkrun_contract.tsv` 對應列讀回。

任何一項欠缺即 `BLOCKED_INSTALL` → 下游 T-U05/T-U06/T-U09 HOLD；不得用「Selected」「已列在工具表」或「已經下載但未 smoke」取代。Godot Agent Kit 或 Godogen 若安裝/驗證失敗，必須有具名 reason、可重現 raw、Owner 核准的 fallback/exception CR；「忘記嘗試」不是合法 fallback。

## 4. 防遺漏與檢查閘門

- Checkrun 新增：
  - `cnpgp-tg-install-01-toolchain-install`：NOT_RUN → HOLD T-U05
  - `cnpgp-tg-install-02-asset-toolchain`：NOT_RUN → HOLD T-U06
  - `cnpgp-tg-install-03-shared-supply`：NOT_RUN → HOLD T-U09
- `profiles/production/godot-hybrid-3d.json` 新增 `install_gate=TG-INSTALL-01`、`install_gate_status=NOT_RUN`、`install_receipts=[]`、`mandatory_install_tools=[7 tools]`；在實際安裝前不得移除 null lock/receipt 或改 `allow_publication`。
- 獨立 verifier：`python -B scripts/verify_toolchain_install_adjudication.py --out evidence/toolchain-installation-adjudication/verification.json`，檢查 12/12 Selected provider IDs 已覆蓋、7 個 profile provider_refs 全部必須 install/attempt、三個 gate 存在且 NOT_RUN、不能宣稱 installed_in_r4、TSV/JSON 一致、checkrun/docs 引用齊全。
- 新測試 `tests/test_toolchain_install_adjudication.py` 對「漏掉 Selected provider、降級 Godot 為 conditional、移除 profile ref、假裝 installed、gate 提前 PASS、移除 checkrun 列、清除 Agent Kit fallback、把 godogen_assets 降級、重複映射、移除 PLAN 引用」全部做 negative 拒絕。

## 5. 邊界

- 這是初步裁定與施工閘門，**不是**下載/安裝授權本身；實際 T-U04B 下載/安裝仍需獨立 execution grant、隔離路徑、來源/license/資料同意與 provider qualification receipt。
- 任何工具安裝後仍需 AES/PA grant 才能執行 candidate work；安裝不等於 Qualified/Active，Qualified 不等於 Active。
- 本檔不改寫 `AMBP/sources.json`、`AMBP/bundle/` digest、舊 `AMBP-R4-DELIVERY` 證據或產品 `v0.1.0` tag/Release；它是 r4 AMBP 的 additive construction adjudication。
