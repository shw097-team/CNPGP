# Plugin / 私人安裝與回復

## 取得產物

- `dist/wheel/cnpgp-0.2.2-py3-none-any.whl`
- `dist/cnpgp-0.2.2-plugin.zip`（archive root = `cnpgp/`，含 8 skills、CLI、contracts、profiles、games）
- `dist/cnpgp-0.2.2-full.zip`
- 校驗：`dist/SHA256SUMS.txt` / `dist/ARTIFACTS.json`

Owner 已授權 `v0.2.2` 為 main-primary release；同一組檔案亦附於 GitHub Release `v0.2.2`。歷史 `v0.1.0`、`v0.2.0` tag／Release／assets 保持 immutable。安裝仍是本機安裝，不變更 formal qualification 狀態。

## 本地 Codex plugin 目錄

把 `plugin-dist/cnpgp/`（或解壓 `plugin.zip` 後的 `cnpgp/`）接到本地 plugin marketplace / plugin 安裝流程；manifest 在 `plugin.json` 與 `.codex-plugin/plugin.json`，skills 在 `skills/`。

插件 CLI 可在任何目錄直接跑：

```powershell
python -B <plugin-root>\scripts\cnpgp_cli.py version
python -B <plugin-root>\scripts\cnpgp_cli.py doctor  # 目前 version/preflight 命令提供結構檢查
```

## Wheel

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install --no-index --no-deps dist\wheel\cnpgp-0.2.2-py3-none-any.whl
.venv\Scripts\python.exe -m cnpgp version
```

## Private candidate + LKG rollback

```powershell
python -B scripts\install_private.py install --src plugin-dist\cnpgp --dest .tmp\private\cnpgp
python -B scripts\install_private.py verify --dest .tmp\private\cnpgp
python -B scripts\install_private.py install --src plugin-dist\cnpgp --dest .tmp\private\cnpgp
python -B scripts\install_private.py rollback --dest .tmp\private\cnpgp
```

`install` 將前版移至 `<dest>.lkg`，新樹經 digest readback；`rollback` 交換回 LKG 並讀回。此為本地私人候選，不是公開發布或 formal qualification。
