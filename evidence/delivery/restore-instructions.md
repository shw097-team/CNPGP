# CNPGP Candidate Restore / Rollback Instructions

## 1. 事實來源

- 建置產物與 hashes：`dist/ARTIFACTS.json`、`dist/SHA256SUMS.txt`。
- 目前安裝：`.tmp/private/cnpgp/install-receipt.json`。
- LKG 備份：`.tmp/private/cnpgp.lkg/`（最後一次 install 前版本）。
- Plugin 來源：`plugin-dist/cnpgp/`；wheel 來源：`dist/wheel/`。

## 2. 重建 / 驗證

```powershell
python -B scripts\build_dist.py
python -B scripts\install_private.py verify --dest .tmp\private\cnpgp
python -B .tmp\private\cnpgp\scripts\cnpgp_cli.py version
```

檢查 `dist/ARTIFACTS.json` 的 `core.core_digest` 與 `stack/toolchain.lock.json` 的 provider digest 一致；不一致不得當成同一版本。

## 3. 原子/可回復私人安裝

```powershell
python -B scripts\install_private.py install --src plugin-dist\cnpgp --dest .tmp\private\cnpgp
python -B scripts\install_private.py verify --dest .tmp\private\cnpgp
python -B scripts\install_private.py rollback --dest .tmp\private\cnpgp
```

- 前版會移到 `.lkg`；新樹以 tree digest 讀回。
- `rollback` 將失敗版移到 `.failed`，恢復 `.lkg` 並重驗 digest。
- **不要在沒有讀回 `.lkg` digest 與版本的情況下刪除備份。**

## 4. Wheel 乾淨回復

```powershell
Remove-Item -Recurse -Force .tmp\venv-cnpgp
python -m venv .tmp\venv-cnpgp
.tmp\venv-cnpgp\Scripts\python.exe -m pip install --no-index --no-deps dist\wheel\cnpgp-0.1.0-py3-none-any.whl
.tmp\venv-cnpgp\Scripts\python.exe -m cnpgp version
```

## 5. 停止 / HOLD

若 core digest、plugin tree digest、artifact SHA、ADS/install receipt 任一不符，或 formal preflight 未通過，保持 `HOLD`；不得手動放寬 lock/profile、修改 Oracle/holdout、重簽 receipt 或公開發布。

本候選不含 secrets；若在任何 artifact/log 發現憑證，停止使用、撤銷憑證、保留 hash 證據並重新打包。
