# OIRP Open Conflicts / CR Register（AMBP r5）

本表保留主藍圖 CR-01..CR-21，並追加 OIRP/工具鏈審查發現的 CR-22..CR-25；本輪不關閉任何需要外部權面或實測的項目。

| CR | 狀態 | AMBP r4 條目（歷史保留） / r5 補充 |
|---|---|---|
| CR-01 | OPEN / HOLD | 歷史原始手稿 bytes 未齊；保留來源候選與 CR，不宣稱 100% 語義完備。 |
| CR-02 | OPEN / HOLD | r4 已採用實際 AES 0.6.0/r7、Compiler 0.3.5、FDE 0.1.1、CKRS 0.5.1；正式獨立身份仍待權面。 |
| CR-03 | OPEN / HOLD | GOAL_KEY_CONFLICT strict same-DB 需另案重跑；本次以 local control receipts，HOLD。 |
| CR-04 | OPEN / HOLD | OIRP/AIKD/SBB/CEE/RCA/CI P8 runtime 仍 PLANNED；只做 Stage0/1 投影。 |
| CR-05 | OPEN / HOLD | host_authenticity_verified=false、PA J5 pending；全部 local TEST_ENV_ONLY。 |
| CR-06 | OPEN / HOLD | provider 未下載/未 smoke；Godot/Blender 等為 Selected/Named，非 Qualified/Active。 |
| CR-07 | OPEN / HOLD | external web direct U1/雙獨立證據未取得；外部 claim 只作 SUPPORT。 |
| CR-08 | OPEN / HOLD | 參考遊戲內部技術/權利未確認；只用公開方法與原創表達。 |
| CR-09 | OPEN / HOLD | 3D rig/LOD/camera/tick/GPU/audio 未實測；Windforge 未實作。 |
| CR-10 | OPEN / HOLD | PDQS/AD-VQA 閾值未經獨立校準；不得宣稱正式品質或人類偏好。 |
| CR-11 | OPEN / HOLD | 自然 game DOGFOOD 與 unseen-game holdout 未取得；GLOBAL HOLD。 |
| CR-12 | OPEN / HOLD | license pending；不可宣稱 OSS 或再授權。 |
| CR-13 | OPEN / HOLD | protected CI/required check/signing 無 host 證據；checkrun 只投影。 |
| CR-14 | OPEN / HOLD | Steam AppID/depot/帳號/審查未取得；只可 private/store kit。 |
| CR-15 | OPEN / HOLD | 完整 repo tree/source freeze 以本輪 git commit 讀回為準；未取得前不稱 formal。 |
| CR-16 | OPEN / HOLD | 舊 release 授權與本輪 AMBP 施工授權分離；v0.1.0 tag/release 不改寫。 |
| CR-17 | OPEN / HOLD | budget/hardware/token/cost 無 host telemetry；缺值 null，不作優越性宣稱。 |
| CR-18 | OPEN / HOLD | N3-N5 原文 bytes 未重審；只繼承定位指標。 |
| CR-19 | OPEN / HOLD | CKRS QMD exact lexical only；無 QMD model/真正 independent reviewer。 |
| CR-20 | OPEN / HOLD | 藍圖 code/workflow 為候選，已局部套用的是 stdlib guard/structure checks，非 formal。 |
| CR-21 | OPEN / HOLD | 任何安裝/付費/第三方權利/公開發布仍需另行授權；本輪未執行。 |
| CR-22 | OPEN / HOLD | SBB 粒度：歷史 Owner 要求『每次美術資產多輪研究』；主藍圖改為 asset family/variant 共享 decision 與 R0–R3 深度。r4 依本次委託採主藍圖作施工投影，但正式 SBB enforcement 前需 Owner 明確確認。 |
| CR-23 | OPEN / HOLD | 歷史 Owner 段落含研究問句（P01/P03/P05/P07）；不得把 AI Response 或主藍圖 finding 冒充該回合 Owner 明示。r4 的採納權威是本次明示委託＋主藍圖主參考，原問句原樣保留。 |
| CR-24 | OPEN / HOLD | R31 與既有 R06/R08/R18/R21 高度重疊；r4 明定 R31 只作整合延伸（unseen-game holdout/natural classification），不新增重複 gate、oracle 或第二 scheduler。 |
| CR-25 | OPEN / HOLD | 工具矩陣 priority/scope/alias 漂移：§5.6 與附錄 B 對 Godot/Blender、GameFactory-3A、LimboAI、Godogen、Node/Edge 等 P0–P2 與範圍不一致；r4 保留完整具名列與 appendix B 最小狀態、全部 NOT_QUALIFIED，後續 SBB/CR 必須正規化/裁決，不可直接導入。 |
| CR-26 | OPEN / HOLD | Current Truth：r4 baseline 與 current evidence 未形成統一投影；r5 新增 AMBP/current overlay，歷史仍 immutable，current 聲明必須由此投影及 verifier 支撐。 |
| CR-27 | OPEN / HOLD | QA evidence semantics：現有 PDQS receipt 與 domain execution status 矛盾（55 PASS vs 60 NOT_RUN、15 HG PASS vs NOT_RUN）；在重建 execution/reviewer receipts 前維持 HOLD_SEMANTIC_CHAIN，85.27 只作 reviewer arithmetic。 |
| CR-28 | OPEN / HOLD | RCA：tutorial-input bug 的修補在 games/windforge-expedition/scripts/main.gd，屬 B0 game-local；自然首次觀察 provenance UNVERIFIED；不得借 iter04 synthetic internal hardening 充當自然引擎 Loop B。 |
| CR-29 | OPEN / HOLD | AES control：既有 fullstack 收據 AES 0.6.0/r7、M1，只 L01 有 ticket/grant/result 且 scope 不含 games/generators/scripts 多數變更；r5 current 綁 AES 0.9.0/r10，但新一輪 per-WP E2E 仍待施工重跑。 |
| CR-30 | OPEN / HOLD | 真渲染/雙美術/完整核心循環：headless draw_calls=0 與離線 Blender PNG 不得充當 rendered gameplay；背景離屏 GPU capture、雙美術 pipeline、完整 Windforge core loop 仍未完成。 |
| CR-31 | OPEN / HOLD | Version / stack drift：0.7.0/r8 與 r4 為歷史；r5 current 必須匹配 CKRS tree 6ec12a4d... 與 AES 0.9.0/r10 doctor；未綁定時不得用舊收據冒充新版 PASS。 |
