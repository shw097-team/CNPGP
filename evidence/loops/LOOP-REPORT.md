# CNPGP × AES LOOP Report（5 / 5 iterations）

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

至此 3 次全棧迭代 < 5 上限；續跑 iteration 4（自然 B3 DOGFOOD）與 iteration 5（holdout/F12/final package），仍無 mandatory formal gate 被假裝通過。

## Iteration 4 — 自然 B3 resume/rollback binding DOGFOOD

- 新 Oracle v1 在基線 `aedb14c` 發現真實死碼守衛：resume 接受其他 old_bundle / checkpoint_id；old fail `FF` → H1 `2 passed`、H2 `1 failed` → RCA CONFIRMED（same-root 策略 1）。
- Strategy 1 candidate 被 fresh verifier `Popper` 拒絕：同 ID rehash checkpoint、負 counter、resume_id escape；已 rollback 並保留 raw。
- Strategy 2a 加入 full digest/counter/path；fresh verifier `McClintock` 再拒：rollback 先改 pointer 後驗 checkpoint、missing/legacy fail-open。已 rollback。
- Strategy 2 final：rollback 先驗後動 pointer、legacy/missing fail closed、checkpoint_id canonical 推導、counter/resume_id 硬化；fresh verifier `Carver` 判 `VERIFIED_LOCAL`（9 targeted + 54 full + counterexample harness）。
- 真正 rollout：canary-fail rollback/HOLD → 第二 admission APPLIED → stale resume 拒 → 同 Goal fresh-grant resume；experience 前兩版 REVOKED、最終 `EXP-0dbeb7259b8d552b` AUTHORIZED。
- 保存完整被拒/回滾/重驗，詳見 `verification/DOGFOOD-ITER04.md`、`evidence/dogfood/iter04/`。

## Iteration 5 — Holdout / F12 / final package

- 新增 `evaluate_holdout`：primary margin、hard metrics 無退化、leak/contamination 拒絕；GLOBAL admission 強制綁 evaluation；unit tests `test_holdout.py` 與 local fixture。
- Real local holdout fixture primary 0→1 `PROMOTE_ALLOWED`；硬指標退步（old game 1.0→0.8）`HOLDOUT_REGRESSION` `REJECT`。
- AMBP r3 新增 R21/AC-19；Python 54 pass；Node 5+7 pass；Edge CDP 15 shots / console errors 0。
- F12/local holdout 只為結構 gate；獨立 unseen-game holdout、人評、host anchor、formal G08/GLOBAL 仍 HOLD。
