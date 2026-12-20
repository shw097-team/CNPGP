# `cnpgp.svg-glyph.v1` 生成器規格

- 類型：原創、純代碼向量字標；CN-2 建置期生成 cache。
- 輸入：`kind`、32-bit `seed`、2–6 個 `#RRGGBB` palette、label。
- 輸出：256×256 SVG，所有幾何由 seed/palette 決定，無外部圖像、字型、網路或嵌入 base64。
- 邊界：座標固定於 viewBox 0..256；不接受 NaN/Inf、越界 seed、未知 kind 或未授權外部資產。
- 驗證：manifest + 每檔 SHA-256/bytes；cache key 綁 recipe digest；tamper 拒絕；`repair` 以 staging 校驗後替換。
- 權利：`LicenseRef-CNPGP-Original`，只供本 repo 的原創 reference games 使用。
- 限制：這是視覺字標/圖章原語，不是完整 3D rig 或商業級角色生成器；不得冒充 G03/G05 全通過。

