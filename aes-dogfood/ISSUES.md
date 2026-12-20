# AES Dogfood Open Issues / Limitations

1. **CR-16 / B5**：同 DB `plan import-native` → `round init` 的 `GOAL_KEY_CONFLICT`；未改 AES，分 DB workaround，strict single-DB HOLD。
2. M1 單 lane lease 為 fail-closed 行為；同時只能一個 active ticket。本輪以單一複合 T01 evidence task 記錄，不繞過 lease。
3. AES local round ACCEPTED 只是 structural control close，不是獨立 protected acceptance。
4. AES effect UNKNOWN drill 是 local fault fixture，不是自然遊戲生產 incident。
5. 無 protected host attestation/J5/formal provider lock/public release。
6. 本目錄 `EXPORT-MANIFEST.json` 鎖定 26 個匯出檔案的 SHA-256；AES 原始 manifest 另存 `manifest.json`。
