from pathlib import Path

ROOT = Path(r"C:\Projects\Agent_Workspace\CNPGP_Workspace")
OLD = "- 授權：`AMBP/OWNER-AUTHORIZATION-2026-12-22-RELEASE-v0.2.2.md`；Release notes：`RELEASE-v0.2.2.md`；證據：`evidence/release-v0.2.2/`。"
NEW = OLD + (
    "\n- 遠端發布（2026-12-22）：release commit `556dec3a5c22a6a988dc3b4b75423ff95ae80a9a`；"
    "annotated tag `v0.2.2` object `7b5bfff7503a46999a6fd022cb178517529efece`；"
    "GitHub Release id `492747830` <https://github.com/shw097-team/CNPGP/releases/tag/v0.2.2>；"
    "wheel/plugin ZIP/full ZIP/SHA256SUMS/ARTIFACTS/DELIVERY-MANIFEST 共 6 assets 已上傳；"
    "`git ls-remote` 讀回 main `556dec3…`、歷史 v0.1.0/v0.2.0/v0.2.1 tags 未變；見 `evidence/release-v0.2.2/remote-readback.json`。"
)
for name in ("GOAL.md", "PLAN.md", "TASKS.md", "HANDOFF.md"):
    p = ROOT / name
    t = p.read_text(encoding="utf-8")
    if "GitHub Release id `492747830`" not in t:
        t = t.replace(OLD, NEW)
        p.write_text(t, encoding="utf-8", newline="\n")
        print("noted", name)
