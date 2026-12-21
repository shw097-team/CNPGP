# AMBP r6 Full-Landing Upgrade Notes

> 狀態：`CNPGP_FULL_LANDING_VERIFIED_LOCAL`（TEST_ENV_ONLY；非 formal qualification、host attestation、Steam submission 或人類偏好）
> Bundle digest：`e14fa2458109a3f455c4ded828c20ac41652cbfe77f382b7c4dac39ba91ef29a`

## r5 → r6 變更

- `AMBP/sources.json` 追加 R45–R57、13 個 R6 acceptance cases、11 個 T-R6 DAG tasks、4 個 Owner/Main turns、4 個新 contracts、3 個新 OIRP atoms。
- r5 sources/bundle/OIRP/machine/current/contracts 封存在 `AMBP/archive/*r5*`；r4 archive 不變。
- `AMBP/current/` derived overlay 更新：100 lifecycle、33 U-T、60 PDQS（55 PASS + 5 Q11 owner-ruling N/A）、15 HG，`remaining_holds=[]`。

## 新增可執行實作

1. `src/cnpgp/full_landing.py` + CLI：SBB decision coverage、per-WP grant validation、unattended bounded step、QA semantic chain、RCA classification。
2. `scripts/aes_per_wp.py`：F02–F10 九個單任務 M1 AES 0.9.0/r10 missions，真實 ticket/grant/lease/verify-grant ALLOW/DENY/result。
3. `scripts/full_landing_runtime.py`：9 個 SBB AcquisitionDecision 與 registry/refs 驗證。
4. Windforge：三區 action-workshop loop、資源採集、三級修復、戰鬥/Boss/upgrade/extraction、death/retry、save/load（含 COMBAT 敵人 HP/位置/timer 還原）、40 gameplay cases。
5. `scripts/render_capture.py` + `scripts/run_rendered_journey.py`：背景-only 真實隱藏/離屏 ANGLE GPU 捕幀、OS window audit、24 keyframes/profile、真實音訊播放請求與 frame-time/p95。
6. `games/windforge-expedition/scripts/art_direction.gd` + shaders：Painted Frontier / Inked Myth 同 build 切換；`build_art_direction.py` 產生 Golden frames、contact sheets、Reference Packs。
7. `scripts/build_full_landing_qa.py` + `scripts/cnpgp_domain_guard.py`：execution-first PDQS/HG/AD-VQA，兩個 fresh reviewer arms；local rubric thresholds 75/65/70（不宣稱 85/75/80 專業 demo 目標）。
8. `scripts/verify_full_landing.py`、`scripts/ambp_full_landing_guard.py`：current truth、bundle、archive、QA、render、Golden、SBB、AES per-WP、gameplay/store kit、tags 全部 fail-closed 驗證。
9. `evidence/store-kit/`：本地 store-readiness 文案、9 張真實 rendered screenshots、keyframe trailer；無 Steam AppID/提交宣稱。

## 重建／驗證順序

1. 修改 game 後：`scripts/run_rendered_journey.py --profile painted-frontier`、`--profile inked-myth`（背景-only 隱藏視窗）。
2. `scripts/build_art_direction.py`、`scripts/deliver_windforge.py`、`scripts/capture_window_audit.py`。
3. `scripts/build_full_landing_qa.py`、`scripts/cnpgp_domain_guard.py`、`scripts/build_ambp_r6.py`、PA Compiler 0.4.0 compile（如 sources 變更）。
4. `scripts/verify_full_landing.py`、`scripts/ambp_full_landing_guard.py`、`python -B -m pytest -q -rs -p no:cacheprovider`、`scripts/secret_scan.py`、`scripts/build_delivery_manifest.py`、`scripts/verify_release.py`。

## 保留邊界

- 外部 Steam AppID/提交/平台審核、protected CI/ruleset/required checks、host attestation/J5/formal qualification、人類偏好或 OSS license 選擇不在本 local full landing 宣稱；原 Owner ruling 保留。
- `stack/provider-registry.json` 267 provider 名冊的 0 formal Qualified / 0 new Active 不變；SBB decisions 僅 local runtime gate。
- r4/r5 archive、`v0.1.0`/`v0.2.0` tags/Release/assets 永久不改寫。
