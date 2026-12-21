# Multi-Agent Read-Only Review Summary（AMBP r4）

Main 為唯一 canonical writer；以下 3 條 native 子代理 lane 只讀，不寫檔、不執行 git、不充當 independent hosted verifier。其回報作為 CKRS counterevidence / destructive review 的來源，經 Main 逐項處置後才進入 r4。

## Lane A — 來源 / OIRP（Dewey）

- 確認 8 個 Owner Prompt 多為研究問句，不能由 AI Response 升格為該回合 Owner 明示決策；I01–I13 與既有 I01–I15 命名空間碰撞。
- 指出 SBB「每次美術資產多輪研究」與主藍圖 family/variant 共享 decision、R0–R3 分層有實質粒度衝突；P5 全生命週期 reuse 也是問句。
- 指出 R31 與既有 R06/R08/R18/R21 高度重疊，應去重而非新增重複 gate/oracle。
- 建議保留歷史問句、AI 建議只能 inferred/delegated；新來源/新需求應以 authorized directive 版本化接入，不能覆寫原 R01–R21/AC01–19。
- **r4 處置：** OIRP 原子明分 explicit/inferred/conflict/rejected；P01/P03/P05/P07 保留 OPEN prompt 並註記由本次 directive＋主藍圖採納；新增 CR-22（SBB 粒度）、CR-23（問句 vs 採納）、CR-24（R31 去重）；R31 明定為既有 requirements 的整合延伸。

## Lane B — SBB / Toolchain（Confucius）

- 確認舊 CAC 仍 pin AES 0.5.0/r6、AMBP README 仍寫 Compiler 0.3.4、TASKS 仍列 r2 digest，與實際 0.6.0/r7、0.3.5、r3/r4 漂移。
- 抽取 B.1 225 列、B.2 72 列；指出 B.3 共享工具未分層、工具附表與 §5.6 對 Godot/Blender、GameFactory-3A、LimboAI、Godogen、Node/Edge、GUT/GdUnit4 等 priority/scope/alias 有矛盾；B.1/B.2/B.3 共 346 列、正規化唯一 provider 267 個。
- 指出舊 lock 的 Edge digest 全 0、`schemaDigest` 是目錄字串、`smokeReceiptRef` 是目錄、preflight 只驗 hex 長度，會接受零 digest；profile 的 controllerRef 只驗相對路徑未驗檔案存在。
- **r4 處置：** 新增 CAC r4 compatibility/legacy cohort/strict same-DB HOLD、provider registry 356→346 列投影（0 新增 Qualified/Active、所有外部 exact fields=null）、Godot profile SELECTED_NOT_QUALIFIED；lock 改為實際 source tree/schema tree/Edge binary/browser driver digests 與檔案級 smoke/rollback；preflight 拒 zero digest、非 sha256 schemaDigest、目錄 refs 與 missing controllerRef；工具表衝突新增 CR-25，不靜默改優先級或假裝安裝。

## Lane C — Assurance / Destructive Review（Tesla）

- 確認 AMBP r3 缺 R22–R32、U-T01..33、PDQS 60/HG15、100 lifecycle exact mapping、domain guard 與新 pin；所有新 target gate 正確狀態應為 NOT_RUN/HOLD。
- 指出藍圖候選 guard 未驗 PDQS 60 exact-set、N/A pre-registration、兩獨立 reviewer 保守取低/分歧>10、case-set digest；舊 contracts/domain 多個 schema 無 runtime round-trip/引用。
- 指出歷史 `AC-01..19` 不可直接當 r4 PASS；secret scan 有大量 skip/限定 pattern，不能稱為全 repo 無秘密；protected prefix 未覆蓋新 acceptance/contracts/guard/lock；rollback/readback/browser exact manifest 等歷史證據仍有邊界。
- **r4 處置：** domain guard 增驗 60 criteria exact-set、N/A 規則、雙 reviewer 身分/保守較低分/分歧>10、HG15 exact-set、路徑/重複 JSON/非有限分數拒絕；acceptance/cases.tsv 新增 `r4_disposition`，AC-01..19 固定 `LEGACY_ONLY_NOT_R4_BASELINE`，U-T01..33 逐項 local disposition；protected prefixes 擴充 AMBP/acceptance/bundle/machine/sources、contracts/cac/domain、guard/verifier/secret scanner、lock、Godot profile、R4 acceptance；secret scan 降級為限定 scope 0 findings（U-T28 HOLD）；新增 destructive tests 覆蓋 source tamper、bundle tamper、缺 lifecycle/PDQS、duplicate/missing requirement、OIRP bad quote、zero digest、provider overclaim、acceptance overclaim。
- **仍保留 HOLD：** 舊 contracts/domain 與 runtime record 的 round-trip 未完整闭合；unseen holdout/native GPU/audio/Steam/formal protected verifier/browser exact manifest 無新正向證據；PDQS 是候選協議，不宣稱人類偏好或 formal。

## Main 追加發現

- 實際執行 AES 0.6.0 M1 控制鏈時，T-U00 `record-result` 後 `orchestrate next` 回 `ok=true, waiting=true, ticket=null`：`RESULT_RECORDED` 不在 terminal `{APPLIED, MERGED, ACCEPTED}`，而 M1 無 host-event delegation/merge 過渡；原始收據保存於 `aes-dogfood/ambp-r4/raw/06-post-result-next.json`，分類為 `B5_AES_LOCAL_SEAM / M1_RESULT_RECORDED_NON_TERMINAL_WAITING`，未修改 AES upstream，不以偽造 host events 繞過。
- CKRS report-audit 首輪因 `counterevidence` 提示字（需反證/反例/質疑）與來源覆蓋 2/7 小於 3 被拒；補入歷史 source 定位與反證標題後重跑 strict audit 通過（23 locators、source coverage 1.0）。失敗與成功收據均保留於 `research/ambp-upgrade-r4/report-audit.json` 所在執行歷史／最終版本。
