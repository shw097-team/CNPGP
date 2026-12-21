# Owner Authorization — CNPGP AMBP r4 Main-Primary Construction Baseline

日期：2026-12-21（Asia/Taipei）  
Authority：current user explicit directive in this session.

## 授權內容

用戶明示委託進行「AES全棧」LOOP：以《CNPGP x AES_全域升級藍圖》為主參考藍圖、整合《CNPGP_升級_討論》，對 `C:\Projects\Agent_Workspace\CNPGP_Workspace` 現版 AMBP 進行深度研究、分析、比對、抽取、整合、升級、修補、自檢、破壞性缺漏測試、回歸與驗收，並將修補升級後的新版 AMBP 直接升格/宣達為「主用 + 可執行施工」，將過程證據、產物與交付物推送到目標 GitHub repo。

本授權在本次 r4 交付中生效為：

- AMBP revision `2026.12.21-r4`，狀態 `MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION`；
- `scope_state=OPEN` 的目標是「可直接進入後續遊戲生產實作施工的 AMBP 定案」；
- Main 仍為唯一 canonical writer，AES/CKRS/PA 原始權面不被取代。

## 明確不擴張

- 不授予新 CNPGP 軟體版本、tag 或 GitHub Release；`v0.1.0` 歷史 release/tag/assets 保持 immutable。
- 不授予下載/安裝 Godot、Blender、FFmpeg、GUT 或其他 provider、付費、API 金鑰使用或全球 skill 安裝。
- 不授予在 Steam 上架/公開發布、商業授權或變更 license 的權限。
- 不將 local `TEST_ENV_ONLY` 升格為 host attestation、PA-ASES J5、formal qualification、人工評測或人類偏好證明。
- 不改寫 AES upstream；B5/P8/CI/rights 由 AES 原權面另行決議。
- 不把主藍圖中尚未實作/安裝的提案冒充已完成；後續 T-U05–T-U11 實作仍受 provider qualification、AES/PA grant 與硬 gate 約束。

## 回滾

AMBP r3 來源與 bundle 封存於 `AMBP/archive/`；產品 `v0.1.0` tag/Release 不在本次變更範圍。
