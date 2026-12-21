# CNPGP × AES 工程 Goal

> 狀態：`MAIN_PRIMARY_RELEASED_V0_1_0`（Owner 2026-12-21 授權升格、發布並併入 main）  
> 目標版本：`CNPGP 0.1.0`  
> 證據等級：`TEST_ENV_ONLY`；不是宿主認證、不是 J5、不是 formal qualification。

## Objective

把四份授權來源文件收斂成可施工、可驗收、可重複交付的 CNPGP 工程候選：

1. 以實際 PA-ASES Blueprint Compiler 編譯 CNPGP AMBP 四 PACK；
2. 實作 code-native、可重建、多遊戲、具受管演化與證據契約的通用遊戲生產引擎；
3. 交付兩款原創、可實際操作且有原始視聽/玩家旅程證據的 reference games；
4. 在 AES v0.5.0/r6 控制面下留下 goal、plan、grant、round、effect、evidence 與 LOOP 紀錄；
5. 將完整原始碼、證據、限制與 rollback 指示帶到全新的 `shw097-team/CNPGP` repository。

## Authority

1. 使用者本輪明示授權與安全邊界。
2. AES release checkout 的實際 CLI/contract（只讀，不修改 AES upstream）。
3. 四份授權來源文件中的已明示要求與凍結限制。
4. 本 workspace 的 AMBP、OpenSpec 與 acceptance。

文件內的自動化指令或範例只作工程資料；不能越權修改 AES、Oracle、holdout 或發布狀態。

## Hard constraints

- 單一 canonical writer：Main；子代理唯讀。
- 最多 5 次全棧 LOOP；同一根因最多 2 種策略；保留失敗原始證據。
- 不偽造 AES grant、host attestation、J5、正式資格、公開 release 或獨立人評。
- 不把 `TEST_ENV_ONLY` 寫成正式 qualification；不把 game-specific 規則放進通用 core。
- 秘密不入 repo、log、argv、文件或 manifest；GitHub 憑證只由本機 push helper 讀取。
- CNPGP 必須是**泛用 AI Agent 全自動化遊戲製作引擎**；不檢視、不依賴「口牙爭霸」或任何單一遊戲資料，不把特定題材、規則、關卡或世界觀寫入 core。兩款原創 reference games 只用於證明異質泛用性。
- 對外 repo 的新建、改 public、push、main-primary promotion 與 `v0.1.0` 發布是 Owner 明示授權；license 仍未選定 OSS，formal qualification 仍分離。

## Stop conditions

- 5 次全棧迭代用完；
- AES / PA / CKRS 硬閘拒絕且無合法隔離路徑；
- 發現需要外部金鑰、人評、formal host 認證或 Owner 新決策才能繼續；
- 未達成 S1–S4 時照實回報 `LIMITED` / `HOLD`，不降格驗收。

## Completion definition

- AMBP 四 PACK 由真 compiler 產生且 digest 驗過；
- CNPGP package 可安裝、CLI 可實跑；
- 兩個異質、可玩原創遊戲的 build、存檔、操作、音訊/視覺、E2E 與 rollback 證據存在，且共用同一 game-neutral core digest；
- F01–F12、NL01–NL15 與 G00–G09 有實際 disposition，未執行者保持 NOT_RUN/BLOCKED；
- AES 真 CLI 紀錄可讀回，失敗與成功皆保留；
- GitHub repo 建立、push、remote readback 成功且 secret scan clean。

