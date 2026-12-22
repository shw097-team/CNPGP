# CNPGP v0.2.1 — Windforge Expedition Windows 驗收 EXE

## 一鍵啟動檔案

- 路徑：[`WindforgeExpedition-v0.2.1-win64.exe`](.toolchain/delivery/acceptance-v0.2.1/WindforgeExpedition-v0.2.1-win64.exe)
- 絕對路徑：`C:\Projects\Agent_Workspace\CNPGP_Workspace\.toolchain\delivery\acceptance-v0.2.1\WindforgeExpedition-v0.2.1-win64.exe`
- 大小：`105,157,232` bytes
- SHA-256：`41776b6be3714e0269090e105af0e0cc52aa8261b7a6baf6d09634ab931127aa`
- 平台：Windows x64
- 引擎：Godot `4.8.stable`，單一 EXE（PCK 已內嵌，無需另外的 `.pck`）
- PE metadata：`FileVersion 0.2.1.0`、`ProductVersion 0.2.1`、`ProductName Windforge Expedition`

## 使用方式

直接雙擊 `WindforgeExpedition-v0.2.1-win64.exe`。不需要安裝，也不需要網路。

操作提示：

- `ENTER`：開始／完成後新遠征
- `WASD`：移動；`E`：互動、採集、修復、進門
- `SPACE` 或 `J`：攻擊
- `1 / 2 / 3`：選擇強化
- 死亡後 `R`：重試；`F5 / F9`：存檔／讀檔
- `F2`：切換美術 profile；`P`：暫停；`M`：音訊；`+/-`：音量；`F11`：全螢幕；`Q`：離開

## 已完成的自動驗證

- 建置腳本：`scripts/package_windforge_exe.py`（背景／headless 匯出，不開啟前景視窗）
- 驗收證據：`evidence/acceptance-v0.2.1/exe-package.json`
- 匯出模板：隔離的 Godot 4.8 export template；`binary_format/embed_pck=true`
- 單檔驗證：將 EXE 單獨複製到只含該檔案的乾淨目錄後，執行 `--headless --quit-after 6`，退出碼 0，讀回 `WINDFORGE_READY phase=TITLE version=0.2.1`
- 交付附件：同目錄的 `README-ACCEPTANCE.txt`、`SHA256SUMS.txt`、`BUILD-INFO.json`

## 邊界

- 自動驗證為 `TEST_ENV_ONLY_LOCAL_RUNTIME`；實際視窗畫面、音訊、手感與完整人工遊玩由使用者進行最終驗收。
- 打包時只在臨時副本把 `project.godot` 的 `config/version` 設為 `0.2.1`；原始 `games/windforge-expedition` 專案未被修改。
- 作品授權維持 `LicenseRef-CNPGP-Proprietary-Pending`；本 EXE 不是 host attestation、PA-ASES J5、formal qualification、OSS 授權或 Steam/store 上架版本。

## 重建

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
python -B scripts\package_windforge_exe.py
```
