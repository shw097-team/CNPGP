# CNPGP Genericity Check（Two Original Reference Games）

## 判準

1. `src/cnpgp` shared core digest 相同：`60d069a6c87a43a5c8ff4d59e23f8a04875fa242de608c526a5d023f5c71e1c7`。
2. 兩遊戲使用不同 genre、不同 runtime 呈現、不同玩家輸入與不同存檔 schema：

| 項目 | R1 光譜港 | R2 霓虹戰術：電路前哨 |
|---|---|---|
| genre | 2D 回合式燈謎 | 2.5D 風格戰術自動戰鬥 |
| 核心決策 | 點擊翻轉十字鄰域，有限步數解謎 | 小隊/決策/指令構成，確定性 seed 戰鬥 |
| 呈現 | DOM 無障礙燈格 + Canvas 背景波浪 | Canvas 等距戰場 + DOM 戰術面板 |
| 音訊 | 點燈/勝敗 ding + 環境低音 | 戰鬥命中/治療/脈衝/勝敗 synth + 環境低音 |
| 存檔 | unlocked/completed/best/settings | squad/sector/credits/upgrades/best/settings |
| 遊戲邏輯測試 | 5 Node tests | 7 Node tests |
| 實機 journey | 五關＋失敗重試＋存檔 | 三區段＋升級＋Campaign clear |

3. Core package 沒有 import/引用任何 game ID、特定規則、角色或題材（可用 `rg`/Select-String 檢查 `src/cnpgp` 無 game-specific 名稱）。
4. Game profiles 與 game source 隔離在 `profiles/games/`、`games/`。
5. 兩遊戲都經同一 `assets build/verify`、`preflight --local-candidate` 與同一 Edge CDP harness 驗證。

## 裁決

- `LOCAL_STRUCTURAL_GENERICITY_PASS`：兩異質原創遊戲共用同一 core digest，game-specific 規則未進 core。
- `PARTIAL`：尚未有 frozen unseen-game holdout、更多 genre、外部 provider 或 formal qualification。
