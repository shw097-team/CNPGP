#!/usr/bin/env python3
"""Post-release truth repair for the v0.2.1 AMBP r7 compilation.

Fixes current-truth drift found by the 2026-12-22 AES-fullstack audit loop:
- stale domain terms / requirement text / DAG "(future implementation)" / old hosts
- recompiles AMBP/bundle with the real PA-ASES Compiler (never hand-edit bundle)
- updates current docs citing the old r7 bundle digest
- fixes semantic-audit latency, unattended-policy kind/ref and machine_summary
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
AMBP = ROOT / "AMBP"
OLD_DIGEST = "141aac460e89c3ba45fa622554c76d894f41233f4d7849c01ee20f025a1dd159"
PA_SRC = Path(r"C:\Projects\Agent_Workspace\AES_Workspace\AES-PA-ASES\src")


def wjson(path: Path, obj) -> None:
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def patch_sources() -> None:
    p = AMBP / "sources.json"
    s = json.loads(p.read_text(encoding="utf-8"))

    # 1) domain terms stale in r7 compilation
    terms = []
    for t in s.get("domain_terms", []):
        if t.get("term") == "SBB":
            t["meaning"] = (
                "Search Before Build；reuse-first acquisition decision（Reuse/Adapt/Build Delta/Defer/Reject）"
                "與 Named→Selected→Qualified→Active 技術狀態；r7 local SBB acquisition runtime 已有 9 WP decisions "
                "與 fail-closed gate（evidence/sbb-runtime/），不宣稱 formal qualification。"
            )
        elif t.get("term") == "Windforge Expedition":
            t["meaning"] = (
                "原創 E2E 施工樣本《風爐遠征》：已實作可玩 Godot 3D action-workshop loop（三區探索/採集/三級修復/"
                "戰鬥/Boss/撤返/retry/save-load）、40 gameplay cases、GUT 10/10、背景-only 真實 ANGLE render 與 "
                "WASAPI 音訊；claim ceiling TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME。"
            )
        terms.append(t)
    s["domain_terms"] = terms

    # 2) R22 stale "latest pin" wording -> explicit historical provenance (R42 is current)
    for r in s.get("requirements", []):
        if r.get("id") == "CNPGP-R22":
            r["text"] = (
                "歷史 r4 versioned compatibility pin（現行 stack binding 已由 CNPGP-R42 取代為 AES 0.9.0/r10、"
                "Compiler 0.4.0、FDE 0.2.0、CKRS 0.6.0）：AES 0.6.0/AMBP r7、Compiler 0.3.5、FDE 0.1.1、CKRS 0.5.1；"
                "strict same-DB 相容需以正向/跨 mission 負向/restart 重跑，舊 0.5.0/r6 只作 local legacy cohort，"
                "不得以版本字串冒充。"
            )

    # 3) DAG tasks that were already implemented in r6/r7 still said "(future implementation)"
    replacements = {
        "T-U05": "Godot adapter + input/state/replay + graybox (local verified per r7 current truth; GUT 10/10)",
        "T-U06": "3D AAF recipe/normals/rig/LOD/golden AD-VQA (local verified; 6 GLB x2 LOD, validator 0 error)",
        "T-U07": "Windforge vertical slice + content + save/tutorial/UX (local verified; 40/40 gameplay cases)",
        "T-U08": "PDQS 60+15HG/GPU/audio/fresh review exact set (local verified; conservative 85.20, HG 15/15)",
        "T-U09": "reproducible export/install/rollback/SBOM/store kit (local verified; private Windows delivery/LKG)",
    }
    for d in s.get("dag", []):
        tid = d.get("task_id")
        if tid in replacements:
            d["expected"] = replacements[tid]

    # 4) non-goals that contradicted the v0.2.x releases / local managed runtimes
    ng = []
    for x in s.get("non_goals", []):
        if x.startswith("不把 AMBP r4 升格偷渡"):
            x = "v0.1.0/v0.2.0 歷史 tag、Release、assets 保持 immutable；新版本發布只依 Owner 明確授權，歷史 archive 不改寫。"
        elif x.startswith("不建立新的 OIRP/AIKD/SBB/CEE/RCA/CI runtime"):
            x = (
                "不建立第二套 OIRP/AIKD/SBB/CEE/RCA/CI runtime 或第二 scheduler/task store；"
                "本地受管 runtime 與契約投影不得冒充 AES 原權面或 formal qualification。"
            )
        ng.append(x)
    s["non_goals"] = ng

    # 5) component role for Godot profile was still pre-install wording
    for c in s.get("components", []):
        if c.get("name") == "profiles.godot_hybrid_3d":
            c["role"] = (
                "Godot Hybrid 3D profile：現行 active local-smoke profile（15 工具本地 smoke verified、not formal "
                "qualified；lock/qualification receipt 缺失時 fail-closed）"
            )

    # 6) old host entries still cited AES 0.6.0 / Compiler 0.3.5 / CKRS 0.5.1 / pre-install Godot
    for h in s.get("hosts", []):
        host = h.get("host", "")
        if host == "AES 0.6.0 / AMBP r7 local CLI":
            h["host"] = "AES 0.9.0 / AMBP 2026.12.21-r10 local CLI"
            h["state"] = "TEST_ENV_ONLY__NOT_HOST_ATTESTED"
        elif host == "PA-ASES Blueprint Compiler 0.3.5 / FDE 0.1.1":
            h["host"] = "PA-ASES Blueprint Compiler 0.4.0 / FDE 0.2.0"
        elif host == "CKRS 0.5.1":
            h["host"] = "AES-CKRS 0.6.0 matching tree"
            h["state"] = "TREE_HASH_READBACK__EXACT_LEXICAL_ONLY"
        elif host == "Godot 4.x / Blender / GUT / glTF Validator / FFmpeg":
            h["role"] = "Godot Hybrid 3D active local-smoke toolchain (15 tools local verified, not formal qualified)"
            h["state"] = "LOCAL_TOOL_SMOKE_VERIFIED_NOT_FORMAL"

    wjson(p, s)


def recompile() -> str:
    tmp = ROOT / ".tmp" / "r7_repair_recompile"
    if tmp.exists():
        shutil.rmtree(tmp)
    tmp.mkdir(parents=True)
    env = dict(os.environ)
    env["PYTHONPATH"] = str(PA_SRC)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    proc = subprocess.run(
        [sys.executable, "-B", "-m", "pa_ases", "compile", "--sources", str(AMBP / "sources.json"), "--out", str(tmp)],
        cwd=ROOT, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    if proc.returncode != 0:
        raise SystemExit(f"compiler failed: {proc.stderr}\n{proc.stdout}")
    bundle = json.loads((tmp / "bundle.json").read_text(encoding="utf-8"))
    new_digest = bundle["bundle_digest"]
    target = AMBP / "bundle"
    for rel in ("bundle.json", "dag.tsv", "discovery.json"):
        shutil.copy2(tmp / rel, target / rel)
    packs = target / "packs"
    if packs.exists():
        shutil.rmtree(packs)
    shutil.copytree(tmp / "packs", packs)
    shutil.rmtree(tmp)
    return new_digest


def update_digest_in_docs(new_digest: str) -> None:
    for rel in ("README.md", "AGENTS.md", "HANDOFF.md", "GOAL.md", "verification/AMBP-R7-ACCEPTANCE.md"):
        p = ROOT / rel
        if not p.is_file():
            continue
        t = p.read_text(encoding="utf-8")
        if OLD_DIGEST in t:
            p.write_text(t.replace(OLD_DIGEST, new_digest), encoding="utf-8")
    rel_p = ROOT / "RELEASE-v0.2.1.md"
    t = rel_p.read_text(encoding="utf-8")
    note = (
        f"\n\n## Post-release amendment (2026-12-22 main)\n\n"
        f"The v0.2.1 tag/Release assets remain immutable at the published snapshot (pre-amendment r7 "
        f"bundle digest `{OLD_DIGEST}`).  A post-release audit-loop repair fixed stale glossary/host/"
        f"non-goal text in `AMBP/sources.json`, recompiled with the real Compiler 0.4.0, and current "
        f"main now carries AMBP r7 bundle digest `{new_digest}`.  See "
        f"`research/audit-v021-2026-12-22/AUDIT-REPORT.md` and "
        f"`evidence/loops/2026-12-22-aes-fullstack-loop-v021/`.\n"
    )
    if "Post-release amendment (2026-12-22 main)" not in t:
        rel_p.write_text(t.rstrip() + note, encoding="utf-8")


def patch_r7_metadata() -> None:
    p = AMBP / "r7" / "semantic-audit.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    if d.get("r30_audio_latency", {}).get("input_latency_ms_mean") == 0.28:
        d["r30_audio_latency"]["input_latency_ms_mean"] = 0.195
        d["r30_audio_latency"]["input_latency_ms_mean_basis"] = (
            "mean of two profile means from evidence/repair-r7-2026-12-22/audio-cue-sync.json (0.178, 0.212)"
        )
    wjson(p, d)

    p = AMBP / "r7" / "unattended-policy.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    d["kind"] = "CNPGP_R7_UNATTENDED_POLICY"
    d["owner_decision_request"] = "AMBP/r7/owner-decision-request.json"
    wjson(p, d)

    for rel, old, new in (
        ("AMBP/r7/governance-budget.json", "CNPGP_R6_GOVERNANCE_BUDGET", "CNPGP_R7_GOVERNANCE_BUDGET"),
        ("AMBP/r7/tool-coverage.json", "CNPGP_R6_TOOL_COVERAGE", "CNPGP_R7_TOOL_COVERAGE"),
    ):
        p = ROOT / rel
        d = json.loads(p.read_text(encoding="utf-8"))
        if d.get("kind") == old:
            d["kind"] = new
            wjson(p, d)

    # machine summary: stale open_cr / product hold / pre-install Godot profile
    p = AMBP / "machine" / "machine_summary.json"
    m = json.loads(p.read_text(encoding="utf-8"))
    m["open_cr"] = []
    m["historical_open_cr_provenance"] = [f"CR-{i:02d}" for i in range(1, 32)]
    auth = m.get("authority") or {}
    auth["owner_authority_note"] = (
        "Owner explicitly authorized r7 audit-gap full remediation (2026-12-22 AMBP-R7) and the "
        "v0.2.1 Main Primary Release promotion (2026-12-22 RELEASE-v0.2.1); historical r4/r5/r6 "
        "bytes and v0.1.0/v0.2.0 tags/Releases remain immutable."
    )
    m["authority"] = auth
    if "base" in m and isinstance(m["base"], dict):
        m["base"]["cnpgp"] = "0.2.1"
    for prof in m.get("profiles", []):
        if prof.get("id") == "godot-hybrid-3d":
            prof["note"] = (
                "Godot 4.8 + Blender 5.3.1 + export templates + GLB/glTF Validator/GUT/FFmpeg; "
                "active local tool smoke verified (15 tools), NOT formal qualified; lock_digest bound"
            )
            prof["state"] = "LOCAL_TOOL_SMOKE_VERIFIED_NOT_FORMAL"
    wjson(p, m)


def main() -> int:
    patch_sources()
    new_digest = recompile()
    update_digest_in_docs(new_digest)
    patch_r7_metadata()
    print(json.dumps({"old_digest": OLD_DIGEST, "new_digest": new_digest}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
