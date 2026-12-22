import hashlib
import io
import json
from pathlib import Path

ROOT = Path(r"C:\Projects\Agent_Workspace\CNPGP_Workspace")


def rd(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def wr(rel, text):
    (ROOT / rel).write_text(text, encoding="utf-8", newline="\n")


def bump_simple(rel, extra=()):
    t = rd(rel).replace("0.2.1", "0.2.2").replace("V0_2_1", "V0_2_2")
    for a, b in extra:
        t = t.replace(a, b)
    wr(rel, t)


for rel in (
    "src/cnpgp/__init__.py",
    "pyproject.toml",
    "plugin.json",
    ".codex-plugin/plugin.json",
    "tests/test_preflight.py",
    "scripts/build_dist.py",
    "scripts/verify_release.py",
):
    bump_simple(rel)

# contracts/cac/collaboration.json
p = ROOT / "contracts/cac/collaboration.json"
d = json.loads(p.read_text(encoding="utf-8"))
text = json.dumps(d, ensure_ascii=False)
text = text.replace('"currentProductRelease": "v0.2.1"', '"currentProductRelease": "v0.2.2"')
text = text.replace('"currentProductReleaseStatus": "MAIN_PRIMARY_RELEASED_V0_2_1"', '"currentProductReleaseStatus": "MAIN_PRIMARY_RELEASED_V0_2_2"')
text = text.replace("AMBP/OWNER-AUTHORIZATION-2026-12-22-RELEASE-v0.2.1.md", "AMBP/OWNER-AUTHORIZATION-2026-12-22-RELEASE-v0.2.2.md")
text = text.replace('"version": "0.2.1-r7-release"', '"version": "0.2.2-r7-release"')
p.write_text(text, encoding="utf-8", newline="\n")

# engine digest computed with the repo verifier's own basis
import sys
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from verify_release import source_tree_digest  # noqa: E402

engine_digest = source_tree_digest(ROOT)
print("engine_digest", engine_digest)

lp = ROOT / "stack/toolchain.lock.json"
lock = json.loads(lp.read_text(encoding="utf-8"))
for prov in lock["providers"]:
    if prov.get("id") == "cnpgp-local-engine":
        prov["version"] = "0.2.2"
        prov["digest"] = engine_digest
lock["limitations"] = [
    x.replace("0.2.1", "0.2.2") if isinstance(x, str) else x for x in lock.get("limitations", [])
]
lp.write_text(json.dumps(lock, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
lock_sha = hashlib.sha256(lp.read_bytes()).hexdigest()

pp = ROOT / "profiles/production/godot-hybrid-3d-active.json"
prof = json.loads(pp.read_text(encoding="utf-8"))
prof["lock_digest"] = lock_sha
pp.write_text(json.dumps(prof, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
profile_sha = hashlib.sha256(pp.read_bytes()).hexdigest()

up = ROOT / "evidence/toolchain-install/lock-profile-update.json"
upd = json.loads(up.read_text(encoding="utf-8"))
upd["lock_sha256"] = lock_sha
upd["active_profile_sha256"] = profile_sha
reb = upd.get("version_rebind", {})
reb["to_version"] = "0.2.2"
reb["current_src_tree_digest"] = engine_digest
reb["basis"] = (
    "Release identity (0.2.2) and current AMBP r7 baseline preserve the historical 0.1.0 "
    "toolchain receipt; lock/profile raw SHA-256 bindings and the cnpgp-local-engine "
    "source-tree digest are synchronized to committed UTF-8/LF bytes without rewriting "
    "historical raw receipts."
)
upd["version_rebind"] = reb
up.write_text(json.dumps(upd, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")

print("lock_sha", lock_sha)
print("profile_sha", profile_sha)

# docs
t = rd("docs/PLUGIN-INSTALL.md").replace("0.2.1", "0.2.2")
wr("docs/PLUGIN-INSTALL.md", t)
t = rd("docs/REPOSITORY-VISIBILITY.md")
t = t.replace(
    "and current `v0.2.1` release (see `RELEASE-v0.2.1.md`)",
    "previous `v0.2.1` release (see `RELEASE-v0.2.1.md`), and current `v0.2.2` release (see `RELEASE-v0.2.2.md`)",
)
wr("docs/REPOSITORY-VISIBILITY.md", t)
t = rd("LICENSE-PENDING.md").replace("v0.2.1` main-primary", "v0.2.1`、`v0.2.2` main-primary").replace(
    "本次 `v0.2.1` 只發布", "本次 `v0.2.1`／`v0.2.2` 只發布"
)
wr("LICENSE-PENDING.md", t)

# AMBP current docs product release line
t = rd("AMBP/MASTER-BLUEPRINT.md")
t = t.replace(
    "> **Product release：** v0.2.1 `MAIN_PRIMARY_RELEASED_V0_2_1`（tag/GitHub Release `v0.2.1`；歷史 `v0.1.0`／`v0.2.0` immutable）",
    "> **Product release：** v0.2.2 `MAIN_PRIMARY_RELEASED_V0_2_2`（tag/GitHub Release `v0.2.2`；歷史 `v0.2.1`、`v0.1.0`／`v0.2.0` immutable）",
)
wr("AMBP/MASTER-BLUEPRINT.md", t)
t = rd("AMBP/README.md")
t = t.replace(
    "- **Product release：** `CNPGP 0.2.1` / `MAIN_PRIMARY_RELEASED_V0_2_1`（tag／GitHub Release `v0.2.1`）",
    "- **Product release：** `CNPGP 0.2.2` / `MAIN_PRIMARY_RELEASED_V0_2_2`（tag／GitHub Release `v0.2.2`；`v0.2.1` 歷史 immutable）",
)
wr("AMBP/README.md", t)
m = json.loads(rd("AMBP/machine/machine_summary.json"))
if isinstance(m.get("base"), dict):
    m["base"]["cnpgp"] = "0.2.2"
    m["base"]["cnpgp_previous_release"] = "0.2.1"
wr("AMBP/machine/machine_summary.json", json.dumps(m, ensure_ascii=False, indent=2, sort_keys=True) + "\n")

# root release/state docs: append v0.2.2 promotion section
block = """

## v0.2.2 Release Promotion（2026-12-22；Main 唯一 writer）

- Owner 明確授權：將 2026-12-22 AES 全棧 LOOP 審查修補後的升級內容升格為主用 `CNPGP 0.2.2`（`MAIN_PRIMARY_RELEASED_V0_2_2`），併入 main、建立 annotated tag / GitHub Release `v0.2.2` 並上傳 6 assets；`v0.1.0`、`v0.2.0`、`v0.2.1` tags/Releases/assets 保持 immutable。
- 內容：AMBP r7 truth repair（bundle digest `393f3241096759ae797e721c9e51bdd13114408d2cd526632aef7d3344bd5b50`）、D1–D11 修補（MASTER-BLUEPRINT/README/sources/machine_summary/OIRP/coverage atoms/semantic-audit）、還原 `dist/cnpgp-0.2.0-*` 歷史 bytes、GPCR 23-capability registry + provider identity crosswalk + verifier（7 tests）、`verify_release.py` manifest check 修正、README/AGENTS 完整重構。
- 驗證：pytest 90 passed、Node R1 5/5 R2 7/7、full-landing/guard/capability/adjudication/release verifiers PASS、secret scan 0。
- 授權：`AMBP/OWNER-AUTHORIZATION-2026-12-22-RELEASE-v0.2.2.md`；Release notes：`RELEASE-v0.2.2.md`；證據：`evidence/release-v0.2.2/`。
- 殘留：`research/audit-v021-2026-12-22/findings.json` 的 OPEN_BLOCKING/RECORDED 項維持明列，不冒充全域完成或 formal qualification。
"""
for name in ("GOAL.md", "PLAN.md", "TASKS.md", "HANDOFF.md"):
    t = rd(name)
    if "v0.2.2 Release Promotion" not in t:
        wr(name, t.rstrip() + block)
print("promotion edits done")
