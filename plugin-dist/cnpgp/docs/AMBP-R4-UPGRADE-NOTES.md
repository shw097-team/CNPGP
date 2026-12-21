# AMBP r4 升級研究筆記：Gap → Fix → HOLD

本檔是所有部門審查（來源/OIRP、SBB/工具鏈、Assurance/破壞性）對 AMBP r3 → r4 的缺口處置索引。正式施工契約以 `AMBP/MASTER-BLUEPRINT.md`、`AMBP/bundle/`、`AMBP/sources.json` 與 `verification/AMBP-R4-ACCEPTANCE.md` 為準；本檔是工程說明，不另立第二規格。

## 1. 來源與原意（OIRP）

| Gap | r4 修補 | 仍 HOLD／限制 |
|---|---|---|
| r3 只有 4 個 attachments，未收錄升級藍圖/討論 | `sources.json` 附件增至 7（含新藍圖、升級討論、工具討論），verifier 重算 bytes/sha256 | 主藍圖 M1/M2/M3 歷史手稿、N3–N5 原文 bytes 未掛載；CR-01/18 |
| 8 個 Owner Prompt 是問句，不得冒充決策 | OIRP 15 atoms 區分 explicit/inferred/conflict/rejected；P01/P03/P05/P07 保留 `OWNER_PROMPT_OPEN`；採納權威註明本次 directive＋主藍圖 | CR-23；需獨立 semantic reviewer 才能談 formal 100% closure |
| SBB 粒度衝突 | 採主藍圖 family/variant＋R0–R3 作 r4 施工投影，並列 CR-22 | 正式 SBB enforcement 前需 Owner 確認 |
| R31 與既有 R06/R08/R18/R21 重複 | R31 改寫明定「整合延伸，不新增重複 gate/oracle/scheduler」 | CR-24 保留 |
| 舊 intent-ledger I01–I15 與主藍圖 I01–I13 命名碰撞 | 新 OIRP atom 用 `OIRP-OWN/INF/CONF/REJ` 命名空間，不覆寫舊 ledger | 舊 `AMBP/intent-ledger.tsv` 保留歷史；新 canonical 追蹤看 OIRP 與 coverage |

## 2. 需求、DAG、編譯與 100/60/15/33 Exact Sets

| Gap | r4 修補 | 仍 HOLD／限制 |
|---|---|---|
| r3 只有 R01–R21 | 新增 R22–R32；R01–R21 原樣保留；verifier 要求 R01–R32 連續唯一 | R22–R32 的目標實作大多仍未開始 |
| 缺 U-T/PDQS/HG/lifecycle 分母 | 機械抽取 100 lifecycle、60 PDQS、15 HG、33 U-T、225 B1+72 B2+49 B3 provider 列，來源行號保存；`acceptance/cases.tsv` 擴為 AC01–19（legacy-only）＋U-T01–33 | 目標實作對應歸屬與 raw 證據需 T-U05+；目前多數 `NOT_RUN/HOLD` |
| bundle 未重編 | 真 Compiler 0.3.5 產物：`2026.12.21-r4`、scope OPEN、bundle digest `e7494047…814e`；舊 r3 封存 archive，並由 PA validator 驗證 | bundle digest 含 created_at，重建會變；以本次 digest 為準，不任意重建以免漂移 |
| AMBP docs 狀態漂移 | README/MASTER 指向 r4、真 digest、0.3.5、Main-Primary Construction；acceptance 新增 r4_disposition | `v0.1.0` release 歷史保留；不得改 tag/Release |
| TASKS/ACCEPTANCE 舊 r2 引用 | root docs 新增 r4 addendum/pointer；舊 historical r2/r3 引用不作新 r4 證據 | 完整歷史回收需另一次 doc cleanup，不重寫 release artifact |

## 3. SBB、Provider、相容性與防降級

| Gap | r4 修補 | 仍 HOLD／限制 |
|---|---|---|
| 舊 CAC AES 0.5.0/r6、Compiler 0.3.4 | `contracts/cac/collaboration.json` 升至 0.2.0-candidate，pin AES 0.6.0/r7、Compiler 0.3.5、FDE 0.1.1、CKRS 0.5.1；舊 cohort 僅 local compat | strict same-DB GOAL_KEY_CONFLICT CR-03 未重跑，U-T04 HOLD |
| Edge digest 全 0、schemaDigest 是目錄字串、smoke ref 是目錄 | lock 用實際 src tree/schema tree/Edge binary/browser driver sha256；schemaDigest/smoke/rollback 皆具體；preflight 拒 zero digest、非 sha schemaDigest、目錄 refs、missing controllerRef | Edge 是本機 binary，不 redistributed；formal admission=false 不變 |
| 工具表多但無狀態/防降級 | 346 列完整抽取；`provider-registry.json` 267 唯一 provider、12 Selected/255 Named、0 Qualified/0 Active；所有 exact fields=null；Godot profile `SELECTED_NOT_QUALIFIED` with null lock/receipt | 工具表 §5.6 vs 附錄 B 的 priority/scope/alias 矛盾列 CR-25；未安裝任何新工具 |
| Godot Hybrid 升級 | additive profile + toolchain profile 投影；保留 Web Profile C 與兩舊遊戲 | T-U04 只是 profile/契約；Godot/Blender/GUT/GLB/FFmpeg 的實際 pin/smoke/rollback 未取得 |
| `profiles` controllerRef 只驗相對路徑 | preflight 加驗 controllerRef 檔案存在；missing 回 `PROFILE_CONTROLLER_MISSING` | 更完整 controller/profile digest 綁定仍需後續 schema/施工 |
| 保護路徑集合不足 | `PROTECTED_PREFIXES` 擴充 AMBP acceptance/bundle/machine/sources/OIRP、contracts/cac+domain、guard/verifier/secret scanner、lock、Godot profile、R4 acceptance | 新 protected 效果只有 local 單元測試；不是 host/protected repo admin evidence |

## 4. PDQS、AD-VQA、Guard 與破壞性測試

| Gap | r4 修補 | 仍 HOLD／限制 |
|---|---|---|
| r3 無 domain guard | 新增 stdlib `scripts/cnpgp_domain_guard.py`；只回 `STRUCTURAL_OK_NOT_FORMAL` | 不是 protected verifier/信任根；TOCTOU/內容真偽需隔離唯讀環境 |
| 藍圖 snapshot guard 未驗 60 criteria/雙 review/N/A | guard 增驗 60 exact-set、15 HG、雙 reviewer 獨立/非 maker/保守較低分/分歧>10、N/A 需預註冊理由與 authority（critical domain 不可 N/A）、weights/floors/weighted mean、same-build/case digest/evidence hash/path/symlink/reparse/duplicate JSON/NaN/bool | 目標遊戲 PDQS 60/HG15 全 NOT_RUN；無目標 golden/anti-reference/獨立校準 |
| 缺破壞性測試 | `tests/test_domain_guard.py` 10 tests + `tests/test_ambp_upgrade.py` 10 tests + preflight 3 tests；覆蓋缺失/重複/超集合/tamper/stale/path escape/overclaim/zero digest/OIRP bad quote 等 | 舊 contracts/domain 與 runtime emitters 的全量 round-trip 尚未閉合 |

## 5. 驗收與未關閉風險

- **本地驗收：** 87 Python tests（r4 baseline 77＋install-adjudication 10）、12 Node tests、fresh Edge 15 screenshots、strict/local preflight、verifier、CKRS strict report-audit；詳見 `verification/AMBP-R4-ACCEPTANCE.md`。
- **AES M1 seam：** record-result 後 waiting，T-U00 有 receipt，T-U01..T-U04 僅 workspace 驗證；不偽造 host events。
- **無法在本輪宣稱：** 新產品 release、host attestation、PA-ASES J5、formal qualification、Godot/Blender install/Qualified/Active、Windforge 實作、native 3D/GPU/audio、自然 game DOGFOOD、unseen holdout、Steam 上架、人類喜好/購買意願、secret scan 全 repo 保證。
- **後續最短路線：** 先做 T-U04 provider qualification（鎖 exact release/license/digest/smoke/rollback）→ T-U05/T-U06 可玩 graybox+GLB/rig/LOD→ T-U07 Windforge vertical slice → T-U08 PDQS/HG/AD-VQA/GPU/audio/fresh review → T-U09–T-U11 delivery/holdout/protected CI CR。任何一項缺證都 HOLD，不用分數或文件覆蓋。

## 6. Toolchain installation adjudication addendum（2026-12-21）

- 確認：r4 有選型/狀態但缺乏逐工具安裝截止與阻擋閘門；已新增 `TOOLCHAIN-INSTALLATION-ADJUDICATION.md`、46-tool JSON/TSV、checkrun 三列 `TG-INSTALL-01/02/03`、Godot profile 的 install gate/receipts 欄位與獨立 verifier/tests。
- 初步裁定：T-U04A（profile/裁定）已完成但不等於安裝；T-U04B/TG-INSTALL-01 必須實際安裝/嘗試 7 個 Godot Hybrid 核心工具並留 checksum/license/smoke/rollback，否則 **HOLD T-U05**；T-U06/T-U09 各自有 gate；Agent Kit/Godogen attempt failure 必須留 blocked/fallback CR，不能默默略過。
- 本輪仍**沒有**執行任何外部工具下載/安裝；gate 全部 NOT_RUN，不影響 `AMBP/bundle` digest 或 `v0.1.0`。
