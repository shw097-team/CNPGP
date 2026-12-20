# CNPGP × AES LOOP Report（3 / 5 iterations）

## Iteration 1 — Research → AMBP → engine → games

- CKRS brief/JIT/搜尋/report audit/manifest；修 registry allowed_base 後 6 查詢 442 hits；JIT COMPLETE。
- 真 PA compiler 編 r2 bundle (`354addad…`) scope OPEN；之後 Owner 追加泛用 scope，所有單一遊戲前置移除。
- 實作 11 個 Python 模組、8 Skills、domain contracts、44 個 pytest 起始案例、R1/R2 JS 邏輯與真實瀏覽器 E2E。
- 修 RCA-01（Windows 深路徑）、RCA-02（R2 test selector）；回歸成功。

## Iteration 2 — Real AES dogfood → B5 finding → bounded workaround

- 真 AES plan import、CKRS binding、M1 activation、grant allow/scope deny、record-result、effect UNKNOWN→reconcile、round drill。
- 觸發 RCA-03（CKRS manifest stale）與 RCA-04（AES goal_bindings/RoundGuard seam），以及 RCA-05 M1 lease guard。
- 未改 AES；改用分 DB workaround、重建 CKRS manifest；AES raw 全保留，CR-16 HOLD。
- 結果：MAIN local round ACCEPTED (structural)、drill EXHAUSTED、unknown BLOCKED_UNKNOWN。

## Iteration 3 — Package / negative regression / documentation

- 新增 bundle tamper/unlisted 與 regression failure admission tests；Python 41 pass。
- Wheel/plugin/full ZIP 建置；clean venv 安裝、plugin CLI readback、private install→reinstall→rollback→verify。
- 完整 Gate/F/NL/T 矩陣與 limitations；secret scan；留待 GitHub remote readback。
- Natural B2/B3 未觀察，不造缺陷；final status 保持 `ENGINEERING_CANDIDATE_TEST_ENV_ONLY / FORMAL_HOLD`。

## 停止狀態

3 次全棧迭代 < 5 上限；無 mandatory formal gate 被假裝通過。可繼續工作只剩 remote push/readback 與後續 Owner 對 formal qualification/holdout/human review 的決定。
