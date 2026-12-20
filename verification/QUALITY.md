# CNPGP Quality / 可及性 / 感官檢核

> 本文件是本地 engineering-candidate 檢核紀錄，不是獨立人評或已認證硬體報告。

## 自動化與實機證據（真 Edge CDP）

- 15 張 PNG 截圖：`evidence/browser/screenshots/`，逐檔 SHA-256 記於 `evidence/browser/browser-report.json`。
- 真實 `Input.dispatchMouseEvent` 完成 Click/Undo/Retry/Decision/Upgrade/Pulse/Skip；不是 DOM `.click()`。
- Console error、page exception、HTTP ≥400、network failure 均為 0。
- Desktop 1440×1040 與 mobile 390×844：`horizontalOverflow=false`。
- 本地 headless rAF 75 frames：
  - R1 p50 17.9 ms / p95 18.0 ms / max 18.1 ms
  - R2 p50 17.9 ms / p95 18.1 ms / max 18.5 ms
- 這些數字只屬 advisory local sample，不是 p95 16.7/25ms 的目標硬體認證。

## R1 光譜港

- 完整旅程：主選單→教學提示→5 關→勝負→失敗/重試→進度→設定→重新載入→壞存檔重建。
- 可逆操作：press/undo 回原棋面；五關由獨立 fixture 解的 sequence 實點完成。
- 原創視聽：6 個 code-generated SVG glyph；WebAudio 原創點燈、undo、reset、success、failure、低音量環境音。
- 可及性：button 原生鍵盤焦點、`aria-label`/`aria-pressed`、可見 focus、`U` undo、`R` reset、`Esc` 返回、降低動態設定。
- 響應式：390 px 無水平溢出。

## R2 霓虹戰術：電路前哨

- 完整旅程：選隊→三區段→決策卡→震盪指令→自動戰鬥→戰報→勝利升級二選一→Campaign clear→重載。
- 確定性：同 squad/sector/decision/seed 產生相同事件序列；不同 seed 產生不同攻擊序列（Node tests）。
- 原創視聽：5 個 code-generated SVG glyph；Canvas 等距平台/單元/光束/血條/戰報；WebAudio 原創選取、命中、治療、脈衝、勝利/失敗合成。
- 可及性：決策/指令/跳過演出為 DOM button；鍵盤 `1/2` 選決策、`Enter` 執行、`Esc` 返回；降低動態；兩區段完整演出與 skip 均可操作。
- 響應式：390 px 無水平溢出。

## Rubric 邊界

- 分級 1 broken / 2 obstructive / 3 usable but rough / 4 polished / 5 excellent 只用於獨立評審；本輪**不填造人評分數**。
- 自動證據支持「入口/互動/存檔/失敗重試/視覺資產載入/無 console error/版面不溢出」；**不支持**「好玩已保證」、「音訊已由人耳驗收」、「GPU 效能已達所有目標」。
- 人評 / 盲玩 / 音訊實聽 / 目標 GPU 冷啟動與記憶體：`NOT_RUN`。
