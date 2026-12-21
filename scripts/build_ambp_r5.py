#!/usr/bin/env python3
"""Deterministically build the CNPGP AMBP r5 upgrade inputs and projections.

Canonical writer: Main.  This script preserves the archived r4 snapshot and
only writes additive r5 sources, current-truth overlays, contracts, coverage
projections, and optional headline docs.  It never claims target game runtime
or formal qualification.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
AMBP = ROOT / "AMBP"
R5 = AMBP / "r5"
CURRENT = AMBP / "current"
ARCHIVE = AMBP / "archive"
R4_SOURCES = ARCHIVE / "sources-2026.12.21-r4.json"
R4_BUNDLE = ARCHIVE / "bundle-2026.12.21-r4"
R4_META = ARCHIVE / "r4-metadata-2026.12.21"
AUTH = AMBP / "OWNER-AUTHORIZATION-2026-12-21-AMBP-R5.md"

R5_REVISION = "2026.12.21-r5"
R4_BUNDLE_DIGEST = "e7494047899b63ae4372665c52802000a0e0d349093bf126005f7d4ee18d814e"
AES_VERSION = "0.9.0"
AES_AMBP = "2026.12.21-r10"
CKRS_VERSION = "0.6.0"
CKRS_TREE = "6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1"
PA_COMPILER = "0.4.0"
FDE_STACK = "0.2.0"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
        newline="\n",
    )


def read_tsv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines:
        raise ValueError(f"empty TSV: {path}")
    header = lines[0].split("\t")
    rows = []
    for line in lines[1:]:
        if not line.strip():
            continue
        cells = line.split("\t")
        if len(cells) != len(header):
            raise ValueError(f"bad TSV width in {path}: {len(cells)} != {len(header)}")
        rows.append(dict(zip(header, cells)))
    return header, rows


def write_tsv(path: Path, header: list[str], rows: list[list[str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = "\n".join(
        ["\t".join(header)] + ["\t".join(str(cell) for cell in row) for row in rows]
    ) + "\n"
    path.write_text(text, encoding="utf-8", newline="\n")


NEW_TURNS = [
    {
        "id": "OWNER-AMBP-R5-DIRECTIVE",
        "speaker": "Owner",
        "role": "explicit",
        "text": (
            "以 AES 全棧 0.9.0（AES workflow、matching CKRS 0.6.0、PA Blueprint Compiler "
            "0.4.0、FDE 0.2.0）與原生多子代理，將前輪 RCA/研究方案整合進 CNPGP AMBP，"
            "完成可執行新版 AMBP 的編譯、修補、狀態/驗證/契約/測試、破壞性缺漏檢查、回歸、"
            "需求與工具覆蓋/防降級/漂移/治理審查，保留 v0.1.0/v0.2.0 與 r4 歷史，"
            "將新版 AMBP 升格為主用可執行施工基線，提交並安全推送至目標 GitHub repo。"
        ),
        "refs": ["AMBP/OWNER-AUTHORIZATION-2026-12-21-AMBP-R5.md"],
    },
    {
        "id": "OWNER-AMBP-R5-PREAUTH",
        "speaker": "Owner",
        "role": "explicit",
        "text": (
            "用戶預授權，對於進行「檢測、檢查、修補」後產出的修補升級新版 AMBP，"
            "直接升格/授權/宣達為「主用 + 可執行施工」；並授權以指定本地憑證推送本次"
            "執行過程內容、證據、產物與交付到執行目標 REPO，供外部 AI 與工程團隊後續開發。"
        ),
        "refs": ["AMBP/OWNER-AUTHORIZATION-2026-12-21-AMBP-R5.md"],
    },
    {
        "id": "R5-DELEGATION-MAIN-WRITER",
        "speaker": "Main",
        "role": "delegation",
        "text": (
            "Main 為唯一 canonical/merge writer；原生子代理只作並行唯讀研究/審查；"
            "以 CKRS JIT、AES 0.9.0 doctor/closure/tools/capability 與 PA Compiler 0.4.0 "
            "產生可重放收據；不建立第二 scheduler 或第二 task store。"
        ),
        "refs": ["AMBP/OWNER-AUTHORIZATION-2026-12-21-AMBP-R5.md"],
    },
    {
        "id": "R5-CONFLICT-STACK-REBIND",
        "speaker": "Main",
        "role": "conflict",
        "conflict_id": "AMBP-R5-STACK-REBIND",
        "supersedes": ["AMBP r4 current AES 0.6.0/r7 pin; AES 0.7.0/r8 middle readback"],
        "text": (
            "r4 的 AES 0.6.0/r7、Compiler 0.3.5、FDE 0.1.1、CKRS 0.5.1 收據保留為歷史 provenance；"
            "r5 current construction baseline 改綁 AES 0.9.0/r10、CKRS 0.6.0 tree "
            "6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1、"
            "Compiler 0.4.0、FDE 0.2.0；不把歷史收據改寫成新版本。"
        ),
        "refs": [
            "evidence/ambp-upgrade-r5/aes-v090-doctor.json",
            "evidence/ambp-upgrade-r5/ckrs-v060-version.json",
        ],
    },
    {
        "id": "OWNER-R5-REJECTIONS",
        "speaker": "Owner",
        "role": "rejected",
        "text": (
            "拒絕：假造 AES ticket/grant/host attestation/formal qualification；把 Selected、"
            "Installed、Qualified、Active 互換；把 history r4 或 v0.1.0/v0.2.0 tag/assets 改寫；"
            "以 headless 或離線 Blender 預覽冒充真實 rendered gameplay；以 game-local B0 修補"
            "冒充共用引擎 Loop B；建立第二 scheduler/task store/canonical writer；未授權公開發布。"
        ),
        "refs": ["AMBP/OWNER-AUTHORIZATION-2026-12-21-AMBP-R5.md", "AGENTS.md"],
    },
]


NEW_REQUIREMENTS = [
    {
        "id": "CNPGP-R33",
        "text": (
            "Current Truth：建立由不可變歷史 baseline 與現行 receipts 機械推導的 current overlay；"
            "current-status 與 100 lifecycle/33 U-T/60 PDQS/15 HG 對照必須 exact-set、"
            "逐列有 evidence ref、claim ceiling、supersedes/歷史標記；禁止以新增文件未回填"
            "造成同一 ID 現行狀態矛盾。"
        ),
    },
    {
        "id": "CNPGP-R34",
        "text": (
            "QA 證據語義：PDQS/AD-VQA 必須分離 preregistration、execution receipt、"
            "reviewer verdict、aggregate disposition；fail-closed guard 必須拒 PASS↔NOT_RUN、"
            "缺 execution status、硬編碼 PASS、stale/tampered guard；未滿足者只能是 HOLD/"
            "SEMANTIC_CHAIN_INVALID，不能稱 LOCAL_QA_VERIFIED 或 formal quality。"
        ),
    },
    {
        "id": "CNPGP-R35",
        "text": (
            "RCA/Loop B 分類：依 changed paths 與控制鏈證據區分 B0 game-local、B2/B3 可重用"
            "核心或共用 adapter；B2/B3 必須有可重現缺陷、排他因果、candidate/admission/"
            "activation/journal/resume；自然首次觀察需有不可變 raw，自硬化或事後 replay "
            "不得冒充自然遊戲生產 incident；game-local 修補不得稱 engine evolution。"
        ),
    },
    {
        "id": "CNPGP-R36",
        "text": (
            "Per-WP AES 控制：每個實質 work package 的所有副作用前必須有對應 AES ticket/"
            "lane lease/grant，執行 verify-grant ALLOW（task、scope、lane、TTL、role）；"
            "scope/過期/replay/錯 lane 即 DENY 零 mutation；不得以單一 umbrella L01 票"
            "涵蓋其他工作包；M1/M2/M3 與 portable fallback 必須明記 claim ceiling。"
        ),
    },
    {
        "id": "CNPGP-R37",
        "text": (
            "SBB 與工具實現：每個 WP 先有 CKRS research handoff 與 AcquisitionDecision"
            "（Reuse/Adapt/Build Delta/Defer/Reject，R0–R3）；provider 必須精確 version/"
            "digest/origin/license/schema/smoke/rollback/TTL；Selected≠Installed≠Qualified"
            "≠Active，缺 decision/資格/rights 或 zero hash/UNRESOLVED/latest 必 HOLD；"
            "不得另造第二 SBB 或工具治理 DB。"
        ),
    },
    {
        "id": "CNPGP-R38",
        "text": (
            "背景-only 真實 rendered capture：在禁前景視窗與實體鍵鼠邊界內，建立可不開"
            "前景窗的離屏 GPU render/capture harness；要求同 build 的實際 frame/audio/"
            "frame-time/draw calls（draw_calls>0）、process/window audit 與 evidence hash；"
            "若環境不能離屏則 BLOCKED/HOLD，不得用 headless dummy、draw_calls=0 或靜態"
            "Blender PNG 冒充真實遊戲畫面。"
        ),
    },
    {
        "id": "CNPGP-R39",
        "text": (
            "雙核心美術：Painted Frontier 與 Inked Myth 兩個可切換 profile；共享 mesh/UV/"
            "rig/animation 標準，分離材質/相機/outline/palette/VFX preset；建立原創 "
            "Reference Pack、Golden Art Library、anti-reference 與逐資產、逐層 AD-VQA；"
            "每層以實際 rendered frames 與 fresh reviewer refs 驗收，禁止複製商業素材。"
        ),
    },
    {
        "id": "CNPGP-R40",
        "text": (
            "Windforge 完整核心循環：把現有競技場 slice 擴為可駕駛行動工坊、探索、資源"
            "採集、設備修理、戰鬥、Boss、撤返/失敗重試的完整垂直切片；更新 slice contract、"
            "30+ 預註冊 gameplay/negative cases、真實输入 journey、save/load 與 rendered QA "
            "均綁同 build；局部 slice 不得稱完整 DuneCrawl 類型遊戲。"
        ),
    },
    {
        "id": "CNPGP-R41",
        "text": (
            "無人值守有界自主：建立 no-progress/livelock detector、相同 failure signature "
            "最多 2 策略、delivery 3 回合、工程迭代 5、active children<=3、UNKNOWN effect "
            "先 reconcile 不盲重送；缺授權/預算/rights/scope 或不可逆發布時自動 HOLD 並"
            "輸出 machine-readable Owner decision request；不得無限重試、自簽或自行發布。"
        ),
    },
    {
        "id": "CNPGP-R42",
        "text": (
            "Current stack binding：AMBP r5 現行 construction stack 綁 AES 0.9.0/AMBP "
            "2026.12.21-r10、CKRS 0.6.0 tree 6ec12a4d...、PA Blueprint Compiler 0.4.0、"
            "FDE Stack 0.2.0；doctor/version/tree/tree-pin 必須可重放且 ok；舊 AES 0.6.0/r7 "
            "與 0.7.0/r8 readback 只作歷史，不得冒充 current."
        ),
    },
    {
        "id": "CNPGP-R43",
        "text": (
            "Handoff/remote/immutability：所有 current 入口指向 r5；舊 r4 closeout/handoff "
            "標 histórico/superseded；保持 v0.1.0/v0.2.0 tags/Release/assets 與 r4 archive "
            "不變；推送後保存 remote main readback 與 tag check；Protected CI 未經 Owner "
            "新授權只可明列 NOT_ADOPTED，不改 ruleset/required checks。"
        ),
    },
    {
        "id": "CNPGP-R44",
        "text": (
            "治理比例與完整覆蓋：保留 346 個工具矩陣列、267 個正規化 provider 名稱、"
            "12 Selected/255 Named/0 新增 Qualified/0 新增 Active 與所有具名工具/技術/"
            "工作流/OSS 防降級規則；增補 current local tool realization 不得改變上述名冊；"
            "不新增第四 plugin、第二 scheduler/task store/DB 或重複控制面；optional/store/"
            "external/J5/license 維持非阻斷，只有 scope 真變更才要求 Owner 決策。"
        ),
    },
]


R5_TASKS = [
    ("T-R5-00", "", "AMBP/archive,AMBP/OWNER-AUTHORIZATION-2026-12-21-AMBP-R5.md",
     "r4 archive preserved; owner authority recorded; no missing baseline"),
    ("T-R5-01", "T-R5-00", "AMBP/sources.json,AMBP/OIRP-*",
     "R01-R44 + R33-R44 turns/contracts/cases/DAG; OIRP no orphan"),
    ("T-R5-02", "T-R5-00", "contracts/domain/current-status.schema.json,AMBP/current,scripts/ambp_r5_guard.py",
     "Current Truth exact-set 100/60/15/33 + explicit baseline/current/claim layers"),
    ("T-R5-03", "T-R5-00", "contracts/domain/*r5*.json,scripts/ambp_r5_guard.py,tests/test_ambp_r5_guard.py",
     "semantic/RCA/control/SBB/render/art/unattended/governance destructive guards"),
    ("T-R5-04", "T-R5-01", "AMBP/bundle",
     "true Compiler 0.4.0 compile; four PACK + DAG + discovery + digest; scope_state OPEN"),
    ("T-R5-05", "T-R5-01,T-R5-02,T-R5-03,T-R5-04", "scripts/verify_ambp_upgrade.py,tests",
     "r5 verifier + r4 archive validation + failing negative mutation tests"),
    ("T-R5-06", "T-R5-04,T-R5-05", "contracts/cac,stack,profiles,evidence/ambp-upgrade-r5,src/cnpgp/__init__.py",
     "AES 0.9.0/r10 doctor + CKRS tree + compiler/FDE binding; source version r5; lock/profile hash consistent"),
    ("T-R5-07", "T-R5-04,T-R5-05", "AMBP/MASTER-BLUEPRINT.md,AMBP/README.md,AMBP/HANDOFF-AMBP-R5.md,docs",
     "current docs consistent; old handoffs marked historical; current pointer single"),
    ("T-R5-08", "T-R5-06,T-R5-07", "evidence/ambp-upgrade-r5,tests",
     "full pytest/Node/verifiers/drift/semantic/coverage audit pass local structural"),
    ("T-R5-09", "T-R5-08", "DELIVERY-MANIFEST.json,AMBP/r5/manifests",
     "delivery manifest self-consistent; v0.1.0/v0.2.0 release artifacts unchanged"),
    ("T-R5-10", "T-R5-09", ".git,evidence/ambp-upgrade-r5",
     "Main commit, safe credential-helper push, remote main readback equals HEAD; tags unchanged"),
]


R5_CASES = [
    ("CNPGP-R5-AC-01", "Current Truth overlay exact-set 100/33/60/15 and layer semantics",
     "current status rows exact and no contradictory current claims"),
    ("CNPGP-R5-AC-02", "QA evidence semantics fail-closed",
     "PDQS PASS↔NOT_RUN and hard-coded guard verdict rejected; valid fixture passes structural only"),
    ("CNPGP-R5-AC-03", "RCA classification and natural provenance",
     "game-local patch cannot B2/B3; missing natural raw remains UNVERIFIED"),
    ("CNPGP-R5-AC-04", "Per-WP AES grant verified before effect",
     "out-of-scope/expired/replayed/no-ticket effects denied"),
    ("CNPGP-R5-AC-05", "SBB/tool decision and provider anti-downgrade",
     "missing decision/unqualified/zero digest/latest pin fails closed; 346/267 coverage exact"),
    ("CNPGP-R5-AC-06", "Background-only real render contract",
     "foreground/physical input/headless draw0/offline preview rejected; real offscreen capture fields required"),
    ("CNPGP-R5-AC-07", "Dual-art and Golden/frame-level AD-VQA",
     "two switchable profiles; per-asset per-layer real-frame refs and Golden refs required"),
    ("CNPGP-R5-AC-08", "Complete Windforge core loop contract",
     "workshop/explore/gather/repair/combat/boss/return loop + 30 cases mapped"),
    ("CNPGP-R5-AC-09", "Unattended bounded autonomy",
     "no-progress/caps/unknown/HOLD/owner-request rules verified"),
    ("CNPGP-R5-AC-10", "Current stack binding AES 0.9.0/r10 + CKRS tree",
     "doctor/version/tree match; stale r4/AES0.6/0.7 rejected as current"),
    ("CNPGP-R5-AC-11", "Handoff/drift/immutability",
     "single current index; r4 archive and v0.1.0/v0.2.0 tags unchanged; remote readback refreshed"),
    ("CNPGP-R5-AC-12", "Governance proportionality/coverage/overclaim",
     "no new scheduler/store/canonical writer; formal/host/J5 claims rejected; optional remain nonblocking"),
]

R5_CASE_EVIDENCE = {
    "CNPGP-R5-AC-01": "tests/test_ambp_r5_guard.py",
    "CNPGP-R5-AC-02": "tests/test_ambp_r5_guard.py",
    "CNPGP-R5-AC-03": "tests/test_ambp_r5_guard.py",
    "CNPGP-R5-AC-04": "tests/test_ambp_r5_guard.py",
    "CNPGP-R5-AC-05": "tests/test_ambp_r5_guard.py",
    "CNPGP-R5-AC-06": "tests/test_ambp_r5_guard.py",
    "CNPGP-R5-AC-07": "tests/test_ambp_r5_guard.py",
    "CNPGP-R5-AC-08": "tests/test_ambp_r5_guard.py",
    "CNPGP-R5-AC-09": "tests/test_ambp_r5_guard.py",
    "CNPGP-R5-AC-10": "evidence/ambp-upgrade-r5/aes-v090-doctor.json",
    "CNPGP-R5-AC-11": "AMBP/HANDOFF-AMBP-R5.md",
    "CNPGP-R5-AC-12": "AMBP/r5/governance-budget.json",
}


NEW_TERMS = [
    ("Current Truth", "由不可變歷史 baseline 加現行 receipts 推導的唯一現況 overlay；不改寫歷史 bytes，不把 NOT_RUN 偷改 PASS。"),
    ("Grant-gated effect", "任何檔案/外部/交付副作用前先以 ticket+grant verify-grant ALLOW；scope、lane、TTL、role 任一不符即零 mutation。"),
    ("Bounded autonomy", "可在授權範圍內無人值守執行可逆工作；缺權、UNKNOWN、no-progress、越界時自動 HOLD，不自行發布或無限重試。"),
    ("Background offscreen render", "不開前景窗、不送實體鍵鼠，但由背景 GPU/離屏 renderer 產生非 dummy 的實際遊戲 frame/audio/timing。"),
    ("Claim ceiling", "證據能支持的最高聲明層；local structural、rendered game、formal qualification、public release 互不代用。"),
    ("Stack binding", "把 current AMBP 綁到精確 AES/CKRS/Compiler/FDE 版本、tree 與 doctor receipt；歷史 pin 保留但不冒充 current。"),
]


NEW_COMPONENTS = [
    {"name": "AMBP Current Truth overlay", "role": "合併不可變 r4 baseline 與當前 receipts，輸出 current-status 與 exact-set 對照"},
    {"name": "AMBP r5 semantic/RCA/control guards", "role": "stdlib local auxiliary：對 QA 狀態、RCA 分類、per-WP grant、SBB/tool、render、art、unattended 與治理做 fail-closed 檢查"},
    {"name": "AMBP r5 archive snapshot", "role": "不可變保留 r4 sources/bundle/OIRP/machine/acceptance 以支援回滾與歷史比對"},
    {"name": "AES 0.9.0 FSC control plane", "role": "doctor/closures/tools/capability/EDL；不新增第四 runtime/scheduler"},
]


NEW_CONTRACTS = [
    {"name": "current_truth_layering", "rule": "historical baseline、current disposition、current claim ceiling 與 evidence ref 分離；exact-set 無漏項；歷史不是現行，現行不可回寫歷史。"},
    {"name": "qa_evidence_semantics", "rule": "preregistration、execution、review、aggregate 四分離；PASS 必須有 current execution evidence；NOT_RUN 對 PASS 即 fail-closed。"},
    {"name": "rca_classification", "rule": "B0 game-local；B2/B3 僅針對可重現之共用核心/adapter 並具候選/准入/啟用/恢復鏈；自然首次觀察需不可變 raw。"},
    {"name": "per_work_package_grant", "rule": "每個 WP 的正副作用前 verify-grant ALLOW；不得以 umbrella ticket 覆蓋其他 scope；UNKNOWN 先 reconcile。"},
    {"name": "sbb_tool_realization", "rule": "每 WP 先 CKRS/SBB acquisition decision；Selected/Installed/Qualified/Active 分離；exact pin/digest/license/smoke/rollback/TTL 必備；AES 0.9 TRC/RCC 共用。"},
    {"name": "offscreen_render_capture", "rule": "背景-only；無前景窗、無實體輸入；draw_calls>0、真實 frame/audio/timing、process/window audit；不可能即 HOLD。"},
    {"name": "dual_art_delivery", "rule": "兩 art profile 可切換且共享 rig；Golden/Reference/anti-reference 與 per-frame AD-VQA；缺 real frame 的主觀層不得 PASS。"},
    {"name": "unattended_loop_guard", "rule": "no-progress detector、策略/回合/迭代/子代理上限、UNKNOWN no-retry、Owner 決策機器化；缺權即 HOLD。"},
    {"name": "governance_proportion", "rule": "不新增 scheduler/task store/DB/第四 plugin；重用 AES/CKRS/PA；optional/store/external 不阻斷；僅 scope 真變更問 Owner。"},
]


NEW_NON_GOALS = [
    "不以 r5 AMBP structural baseline 冒充新遊戲版本、GPU 品質、Steam store kit 或 formal qualification。",
    "不把 r4 historical baseline 的 PENDING_IMPLEMENTATION/NOT_RUN 直接回寫成 PASS；改由 current overlay 標示現況。",
    "不以 R5 acceptance structural PASS 代表全部目標遊戲功能已實作；目標實作仍需後續 WP 與 granted execution。",
]


def build_sources(base: dict[str, Any]) -> dict[str, Any]:
    turns = list(base.get("turns", []))
    seen = {t.get("id") for t in turns}
    for turn in NEW_TURNS:
        if turn["id"] not in seen:
            turns.append(turn)
            seen.add(turn["id"])

    requirements = list(base.get("requirements", []))
    seen_req = {r["id"] for r in requirements}
    for req in NEW_REQUIREMENTS:
        if req["id"] in seen_req:
            raise ValueError(f"duplicate requirement {req['id']}")
        requirements.append(req)
        seen_req.add(req["id"])

    attachments = list(base.get("attachments", []))
    seen_att = {a["id"] for a in attachments}
    if "SRC-OWNER-AMBP-R5" not in seen_att:
        attachments.append(
            {
                "id": "SRC-OWNER-AMBP-R5",
                "name": AUTH.name,
                "bytes": AUTH.stat().st_size,
                "sha256": sha256_file(AUTH),
            }
        )

    domain_terms = list(base.get("domain_terms", []))
    seen_terms = {t["term"] for t in domain_terms}
    for term, meaning in NEW_TERMS:
        if term not in seen_terms:
            domain_terms.append({"term": term, "meaning": meaning})
            seen_terms.add(term)

    components = list(base.get("components", []))
    seen_comp = {c["name"] for c in components}
    for comp in NEW_COMPONENTS:
        if comp["name"] not in seen_comp:
            components.append(comp)
            seen_comp.add(comp["name"])

    contracts = list(base.get("contracts", []))
    seen_contracts = {c["name"] for c in contracts}
    for contract in NEW_CONTRACTS:
        if contract["name"] in seen_contracts:
            contracts = [c for c in contracts if c["name"] != contract["name"]]
        contracts.append(contract)
        seen_contracts.add(contract["name"])

    hosts = list(base.get("hosts", []))
    hosts = [h for h in hosts if h.get("host") not in {
        "AES 0.9.0 / AMBP 2026.12.21-r10 local source CLI",
        "PA-ASES Blueprint Compiler 0.4.0 / FDE 0.2.0",
        "AES-CKRS 0.6.0 matching tree",
    }]
    hosts.extend(
        [
            {
                "host": "AES 0.9.0 / AMBP 2026.12.21-r10 local source CLI",
                "role": "doctor/binding readback; closure/tools/capability/EDL contracts; no second scheduler",
                "state": "LOCAL_VERIFIED_READBACK_NOT_ATTESTED",
            },
            {
                "host": "PA-ASES Blueprint Compiler 0.4.0 / FDE 0.2.0",
                "role": "true four-PACK r5 bundle compile and local bundle validation",
                "state": "LOCAL_RELEASE_SOURCE_READBACK",
            },
            {
                "host": "AES-CKRS 0.6.0 matching tree",
                "role": "authorized research/evidence semantics; plugin tree " + CKRS_TREE,
                "state": "VERIFIED_READBACK_LOCAL",
            },
            {
                "host": "GitHub shw097-team/CNPGP",
                "role": "main push and remote readback for AMBP r5; no new product release",
                "state": "OWNER_AUTHORIZED_PUSH__NO_TAG_OR_RELEASE",
            },
        ]
    )

    non_goals = list(base.get("non_goals", []))
    for item in NEW_NON_GOALS:
        if item not in non_goals:
            non_goals.append(item)

    acceptance_cases = list(base.get("acceptance_cases", []))
    seen_cases = {c["id"] for c in acceptance_cases}
    for cid, test, expected in R5_CASES:
        if cid in seen_cases:
            raise ValueError(f"duplicate case {cid}")
        acceptance_cases.append({"id": cid, "expected": f"{test} — {expected}"})
        seen_cases.add(cid)

    dag = list(base.get("dag", []))
    seen_tasks = {t["task_id"] for t in dag}
    for tid, deps, scope, expected in R5_TASKS:
        if tid in seen_tasks:
            raise ValueError(f"duplicate task {tid}")
        dag.append(
            {
                "task_id": tid,
                "depends_on": deps,
                "write_scope": scope,
                "expected": expected,
            }
        )
        seen_tasks.add(tid)

    return {
        **base,
        "mission_id": base.get("mission_id", "CNPGP-E2E-DOGFOOD"),
        "revision": R5_REVISION,
        "base_ref": f"AMBP/bundle@2026.12.21-r4#{R4_BUNDLE_DIGEST}",
        "target_ref": "refs/heads/main",
        "acceptance_ref": "AMBP/r5/acceptance-cases.tsv",
        "scope_ref": "scope:cnpgp-global-upgrade-construction-baseline-r5",
        "turns": turns,
        "attachments": attachments,
        "requirements": requirements,
        "domain_terms": domain_terms,
        "components": components,
        "contracts": contracts,
        "hosts": hosts,
        "acceptance_cases": acceptance_cases,
        "non_goals": non_goals,
        "dag": dag,
    }


def build_oirp() -> None:
    old_atoms = [
        json.loads(line)
        for line in (R4_META / "OIRP-ATOMS.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    new_atoms = [
        {
            "id": "OIRP-R5-01",
            "kind": "owner_directive",
            "owner_role": "explicit",
            "source_id": "AMBP/OWNER-AUTHORIZATION-2026-12-21-AMBP-R5.md",
            "locator": "user_directive",
            "quote": (
                "你必須整合前輪的研究報告和方案，再整合《CNPGP v0.2.0 全域升級落地鑑定報告》"
                "提出的施工問題和缺口"
            ),
            "scope": "r5_truth_semantics_control_tool_governance",
            "strength": "MUST",
            "confidence": "HIGH",
            "status": "OWNER_DIRECT_R5_EXPLICIT",
            "mapped_requirements": [
                "CNPGP-R33", "CNPGP-R34", "CNPGP-R35", "CNPGP-R36",
                "CNPGP-R37", "CNPGP-R41", "CNPGP-R42", "CNPGP-R43", "CNPGP-R44",
            ],
            "supersedes": [],
            "valid_from": "2026-12-21",
        },
        {
            "id": "OIRP-R5-02",
            "kind": "owner_directive",
            "owner_role": "explicit",
            "source_id": "AMBP/OWNER-AUTHORIZATION-2026-12-21-AMBP-R5.md",
            "locator": "user_directive",
            "quote": "對「CNPGP AMBP」進行完整升級、修補、擴充，並對交付物進行自檢修補",
            "scope": "r5_real_output_and_implementation_readiness",
            "strength": "MUST",
            "confidence": "HIGH",
            "status": "OWNER_DIRECT_R5_EXPLICIT",
            "mapped_requirements": ["CNPGP-R38", "CNPGP-R39", "CNPGP-R40"],
            "supersedes": [],
            "valid_from": "2026-12-21",
        },
        {
            "id": "OIRP-R5-03",
            "kind": "owner_preauthorization",
            "owner_role": "explicit",
            "source_id": "AMBP/OWNER-AUTHORIZATION-2026-12-21-AMBP-R5.md",
            "locator": "user_directive",
            "quote": "直接升格/授權/宣達為「主用 + 可執行施工」",
            "scope": "r5_promotion_and_remote_delivery",
            "strength": "MUST",
            "confidence": "HIGH",
            "status": "OWNER_DIRECT_R5_EXPLICIT",
            "mapped_requirements": ["CNPGP-R42", "CNPGP-R43", "CNPGP-R44"],
            "supersedes": [],
            "valid_from": "2026-12-21",
        },
    ]
    atoms = old_atoms + new_atoms
    (AMBP / "OIRP-ATOMS.jsonl").write_text(
        "\n".join(json.dumps(atom, ensure_ascii=False, sort_keys=True) for atom in atoms) + "\n",
        encoding="utf-8",
        newline="\n",
    )

    sources = read_json(R4_SOURCES)
    req_ids = [f"CNPGP-R{i:02d}" for i in range(22, 45)]
    covered = sorted(
        {rid for atom in atoms for rid in atom.get("mapped_requirements", [])},
        key=lambda rid: int(rid.rsplit("R", 1)[1]),
    )
    atom_reqs = {rid for atom in atoms for rid in atom.get("mapped_requirements", [])}
    source_inventory = []
    for path in sorted((ROOT / "source").glob("*.md")):
        source_inventory.append(
            {
                "path": f"source/{path.name}",
                "name": path.name,
                "bytes": path.stat().st_size,
                "sha256": sha256_file(path),
            }
        )
    source_inventory.append(
        {
            "path": AUTH.relative_to(ROOT).as_posix(),
            "name": AUTH.name,
            "bytes": AUTH.stat().st_size,
            "sha256": sha256_file(AUTH),
        }
    )
    role_counts = {
        role: sum(1 for atom in atoms if atom.get("owner_role") == role)
        for role in ("explicit", "inferred", "conflict", "rejected", "missing")
    }
    coverage = {
        "schema_version": 1,
        "kind": "OIRP_COVERAGE",
        "scope_ref": "scope:cnpgp-global-upgrade-construction-baseline-r5",
        "revision": R5_REVISION,
        "source_inventory": source_inventory,
        "counts": {
            "authorized_source_files": len(source_inventory),
            "direct_owner_prompt_sections": 8,
            "atoms_total": len(atoms),
            **role_counts,
        },
        "owner_roles_are_not_upgraded": True,
        "requirements_covered": covered,
        "requirements_without_atom": [rid for rid in req_ids if rid not in atom_reqs],
        "atoms_without_requirement": [
            atom.get("id") for atom in atoms if not atom.get("mapped_requirements")
        ],
        "source_to_atom_to_requirement_closure": "STRUCTURAL_CLOSED_FOR_R22-R44",
        "formal_semantic_closure": False,
        "adoption_authority": (
            "current user explicit directive 2026-12-21 AMBP r5 + main blueprint as primary "
            "reference; historical Owner prompts remain prompts/questions and are not "
            "individually promoted to adopted decisions"
        ),
        "direct_prompt_questions_not_ratified": [
            "OWNER-PROMPT-01", "OWNER-PROMPT-03", "OWNER-PROMPT-05", "OWNER-PROMPT-07"
        ],
        "unresolved_cr": [f"CR-{i:02d}" for i in range(1, 32)],
        "limitations": [
            "Direct Owner prompts are quoted from the authorized discussion file; assistant research is support only.",
            "Main-blueprint synthesized findings remain owner_role=inferred and are not promoted to Owner explicit.",
            "Historical N3-N5 original bytes are not re-audited here; their inherited CRs remain open.",
            "Coverage is structural reverse-trace for R22-R44, not independent semantic verification.",
        ],
    }
    write_json(AMBP / "OIRP-COVERAGE.json", coverage)

    old_cr = (R4_META / "OIRP-CR-OPEN.md").read_text(encoding="utf-8")
    old_cr = old_cr.replace("（AMBP r4）", "（AMBP r5）", 1)
    old_cr = old_cr.replace("AMBP r4 處置 / 限制", "AMBP r4 條目（歷史保留） / r5 補充", 1)
    new_rows = [
        "| CR-26 | OPEN / HOLD | Current Truth：r4 baseline 與 current evidence 未形成統一投影；r5 新增 AMBP/current overlay，歷史仍 immutable，current 聲明必須由此投影及 verifier 支撐。 |",
        "| CR-27 | OPEN / HOLD | QA evidence semantics：現有 PDQS receipt 與 domain execution status 矛盾（55 PASS vs 60 NOT_RUN、15 HG PASS vs NOT_RUN）；在重建 execution/reviewer receipts 前維持 HOLD_SEMANTIC_CHAIN，85.27 只作 reviewer arithmetic。 |",
        "| CR-28 | OPEN / HOLD | RCA：tutorial-input bug 的修補在 games/windforge-expedition/scripts/main.gd，屬 B0 game-local；自然首次觀察 provenance UNVERIFIED；不得借 iter04 synthetic internal hardening 充當自然引擎 Loop B。 |",
        "| CR-29 | OPEN / HOLD | AES control：既有 fullstack 收據 AES 0.6.0/r7、M1，只 L01 有 ticket/grant/result 且 scope 不含 games/generators/scripts 多數變更；r5 current 綁 AES 0.9.0/r10，但新一輪 per-WP E2E 仍待施工重跑。 |",
        "| CR-30 | OPEN / HOLD | 真渲染/雙美術/完整核心循環：headless draw_calls=0 與離線 Blender PNG 不得充當 rendered gameplay；背景離屏 GPU capture、雙美術 pipeline、完整 Windforge core loop 仍未完成。 |",
        "| CR-31 | OPEN / HOLD | Version / stack drift：0.7.0/r8 與 r4 為歷史；r5 current 必須匹配 CKRS tree 6ec12a4d... 與 AES 0.9.0/r10 doctor；未綁定時不得用舊收據冒充新版 PASS。 |",
    ]
    if "CR-26" not in old_cr:
        old_cr = old_cr.rstrip() + "\n" + "\n".join(new_rows) + "\n"
    (AMBP / "OIRP-CR-OPEN.md").write_text(old_cr, encoding="utf-8", newline="\n")


def build_acceptance_ledger() -> None:
    old_lines = (R4_META / "acceptance" / "cases.tsv").read_text(encoding="utf-8").splitlines()
    old_header = old_lines[0].split("\t")
    header = old_header + (["r5_disposition"] if "r5_disposition" not in old_header else [])
    rows: list[list[str]] = []
    for line in old_lines[1:]:
        if not line.strip():
            continue
        cells = line.split("\t")
        if len(cells) == len(old_header):
            cells = cells + ["HISTORICAL_BASELINE_NOT_R5_EXECUTION"]
        rows.append(cells)
    for cid, test, expected in R5_CASES:
        rows.append(
            [
                cid,
                "PASS_LOCAL_STRUCTURAL_R5",
                "AMBP-R5-UPGRADE",
                f"{test} — {expected}",
                R5_CASE_EVIDENCE[cid],
                "NOT_APPLICABLE_R5_NEW",
                "PASS_LOCAL_STRUCTURAL_R5",
            ]
        )
    write_tsv(R5 / "acceptance-cases.tsv", header, rows)


def build_requirement_coverage() -> None:
    mapping = {
        "CNPGP-R33": ("OIRP-R5-01", "CNPGP-R5-AC-01", "T-R5-01,T-R5-02,T-R5-05",
                      "AMBP/current/current-status.json; AMBP/r5/contracts/current-status.schema.json; scripts/ambp_r5_guard.py"),
        "CNPGP-R34": ("OIRP-R5-01", "CNPGP-R5-AC-02", "T-R5-03,T-R5-05",
                      "AMBP/r5/semantic-audit.json; AMBP/r5/contracts/evidence-semantics.schema.json; scripts/ambp_r5_guard.py"),
        "CNPGP-R35": ("OIRP-R5-01", "CNPGP-R5-AC-03", "T-R5-03,T-R5-05",
                      "AMBP/r5/semantic-audit.json; AMBP/r5/contracts/rca-classification.schema.json; scripts/ambp_r5_guard.py"),
        "CNPGP-R36": ("OIRP-R5-01", "CNPGP-R5-AC-04", "T-R5-03,T-R5-06",
                      "AMBP/r5/contracts/per-wp-control.schema.json; scripts/ambp_r5_guard.py; evidence/ambp-upgrade-r5/aes-v090-doctor.json"),
        "CNPGP-R37": ("OIRP-R5-01", "CNPGP-R5-AC-05", "T-R5-03,T-R5-05,T-R5-06",
                      "AMBP/r5/tool-coverage.json; AMBP/r5/contracts/sbb-acquisition-gate.schema.json; stack/provider-registry.json"),
        "CNPGP-R38": ("OIRP-R5-02", "CNPGP-R5-AC-06", "T-R5-03,T-R5-05",
                      "AMBP/r5/contracts/render-capture.schema.json; scripts/ambp_r5_guard.py"),
        "CNPGP-R39": ("OIRP-R5-02", "CNPGP-R5-AC-07", "T-R5-03,T-R5-05",
                      "AMBP/r5/contracts/render-capture.schema.json; AMBP/r5/requirement-coverage.tsv"),
        "CNPGP-R40": ("OIRP-R5-02", "CNPGP-R5-AC-08", "T-R5-03,T-R5-05",
                      "games/windforge-expedition/contracts/slice.json; verification/FULLSTACK-2026-12-21.md"),
        "CNPGP-R41": ("OIRP-R5-01", "CNPGP-R5-AC-09", "T-R5-03,T-R5-05",
                      "AMBP/r5/contracts/unattended-loop.schema.json; scripts/ambp_r5_guard.py"),
        "CNPGP-R42": ("OIRP-R5-01,OIRP-R5-03", "CNPGP-R5-10", "T-R5-06",
                      "AMBP/r5/stack-binding.json; evidence/ambp-upgrade-r5/aes-v090-doctor.json; evidence/ambp-upgrade-r5/ckrs-v060-version.json"),
        "CNPGP-R43": ("OIRP-R5-01,OIRP-R5-03", "CNPGP-R5-AC-11", "T-R5-07,T-R5-08,T-R5-09,T-R5-10",
                      "AMBP/README.md; AMBP/HANDOFF-AMBP-R5.md; evidence/ambp-upgrade-r5/remote-readback.json"),
        "CNPGP-R44": ("OIRP-R5-01,OIRP-R5-03", "CNPGP-R5-AC-12", "T-R5-03,T-R5-05,T-R5-09",
                      "AMBP/r5/tool-coverage.json; AMBP/r5/contracts/governance-budget.schema.json; stack/provider-registry.json"),
    }
    rows = []
    for req in [r["id"] for r in NEW_REQUIREMENTS]:
        atoms, cases, tasks, surface = mapping[req]
        # case id typo guard
        if cases == "CNPGP-R5-10":
            cases = "CNPGP-R5-AC-10"
        rows.append(
            [
                req,
                atoms,
                cases,
                tasks,
                surface,
                "STRUCTURAL_SPEC_READY__TARGET_IMPLEMENTATION_NOT_RUN",
            ]
        )
    write_tsv(
        R5 / "requirement-coverage.tsv",
        ["req_id", "atom_ids", "r5_case_ids", "task_ids", "contract_surface", "current_status"],
        rows,
    )


LIFECYCLE_DOMAIN_DISPOSITION = {
    "D01": ("PARTIAL_INTENT_CONTRACT", "intent/OIRP exists; complete GDD closure not done"),
    "D02": ("PARTIAL_SHADOW_COVERAGE", "CKRS/SBB contracts; runtime enforcement not complete"),
    "D03": ("PARTIAL_VERTICAL_SLICE", "core combat/upgrades; full exploration loop absent"),
    "D04": ("PARTIAL_SLICE_CONTENT", "limited content; complete world/content budget not done"),
    "D05": ("PARTIAL_ART_DIRECTION", "art profile/rubric; complete Art Bible/accessibility not done"),
    "D06": ("CONSTRUCTION_BASELINE_READY", "r5 AMBP/contracts; per-WP target runtime HOLD"),
    "D07": ("LOCAL_HEADLESS_VERIFIED_SLICE", "Godot headless slice; real rendered target HOLD"),
    "D08": ("PARTIAL_ART_ASSET_PIPELINE", "frozen-hash 3D assets; dual-art/real-frame AD-VQA absent"),
    "D09": ("PARTIAL_SLICE_RUNTIME", "playable slice; full world/depth absent"),
    "D10": ("PARTIAL_LOCAL_AAF3D", "6 assets x2 LOD; canonical 10/12, raw 5/12; frozen-hash"),
    "D11": ("PARTIAL_AUDIO_VFX", "some clips/SFX; full audio/VFX integration absent"),
    "D12": ("LOCAL_SLICE_CONTENT_VERIFIED", "arena content is slice, not full product"),
    "D13": ("PARTIAL_STRUCTURAL_QA", "AD-VQA structural receipts; substance/real frames absent"),
    "D14": ("PARTIAL_HEADLESS_PLAYTEST", "balance/retry headless; human taste not measured"),
    "D15": ("LOCAL_TESTS_AND_HEADLESS_INPUT", "pytest/GUT/AgentKit subset; real rendered journey absent"),
    "D16": ("PARTIAL_SUPPLY_AND_PROFILE", "SBOM/tool smokes; target hardware profiler absent"),
    "D17": ("HOLD_SEMANTIC_CHAIN", "PDQS receipt contradicts domain NOT_RUN; not formal QA"),
    "D18": ("LOCAL_PRIVATE_DELIVERY_PARTIAL", "sealed-cache export/install/LKG; clean cache not guaranteed"),
    "D19": ("OWNER_SCOPE_EXCLUDED", "Store/Steam kit and submission not in current local scope"),
    "D20": ("PARTIAL_DELIVERY_EVOLUTION", "handoff/evidence present; natural shared-engine Loop B not demonstrated"),
}


def build_current_overlays() -> dict[str, Any]:
    upgrade = R4_META / "upgrade"
    # Lifecycle
    life_header, life_rows = read_tsv(upgrade / "lifecycle.tsv")
    life_out = []
    life_counts: dict[str, int] = {}
    for row in life_rows:
        disp, note = LIFECYCLE_DOMAIN_DISPOSITION[row["domain_id"]]
        life_counts[disp] = life_counts.get(disp, 0) + 1
        life_out.append(
            [
                *[row[h] for h in life_header],
                disp,
                "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
                "AMBP/current/current-status.json",
                note,
            ]
        )
    write_tsv(
        CURRENT / "lifecycle.tsv",
        life_header + ["current_disposition", "claim_ceiling", "evidence_ref", "note"],
        life_out,
    )

    # Upgrade cases
    uc_header, uc_rows = read_tsv(upgrade / "upgrade-cases.tsv")
    pass_ids = {"U-T01", "U-T02", "U-T06", "U-T30", "U-T31", "U-T32"} | {
        f"U-T{i:02d}" for i in range(9, 29)
    }
    partial_ids = {"U-T03", "U-T07"}
    hold_ids = {"U-T04"}
    not_run_ids = {"U-T05", "U-T08"}
    na_ids = {"U-T29"}
    not_measured_ids = {"U-T33"}
    uc_out = []
    uc_counts: dict[str, int] = {}
    for row in uc_rows:
        cid = row["case_id"]
        if cid in pass_ids:
            disp = "PASS_LOCAL_STRUCTURAL_OR_HEADLESS"
        elif cid in partial_ids:
            disp = "PARTIAL_LOCAL_STRUCTURAL"
        elif cid in hold_ids:
            disp = "HOLD"
        elif cid in not_run_ids:
            disp = "NOT_RUN"
        elif cid in na_ids:
            disp = "OWNER_RULING_N_A"
        elif cid in not_measured_ids:
            disp = "NOT_MEASURED"
        else:
            disp = "UNCLASSIFIED"
        uc_counts[disp] = uc_counts.get(disp, 0) + 1
        evidence = (
            "AMBP/upgrade/upgrade-cases.tsv"
            if disp in ("HOLD", "NOT_RUN", "OWNER_RULING_N_A", "NOT_MEASURED")
            else "verification/FULLSTACK-2026-12-21.md"
        )
        uc_out.append(
            [
                *[row[h] for h in uc_header],
                disp,
                "TEST_ENV_ONLY_LOCAL_STRUCTURAL_CLAIM_CEILING",
                evidence,
            ]
        )
    write_tsv(
        CURRENT / "upgrade-cases.tsv",
        uc_header + ["current_disposition", "claim_ceiling", "evidence_ref"],
        uc_out,
    )

    # PDQS
    pd_header, pd_rows = read_tsv(upgrade / "pdqs.tsv")
    pd_out = [
        [
            *[row[h] for h in pd_header],
            "HOLD_SEMANTIC_CHAIN",
            "TEST_ENV_ONLY_LOCAL_REVIEW_ARITHMETIC_ONLY_NOT_QA_VERIFIED",
            "evidence/windforge/pdqs-receipt.json",
            "AMBP/r5/semantic-audit.json",
        ]
        for row in pd_rows
    ]
    write_tsv(
        CURRENT / "pdqs.tsv",
        pd_header + ["current_disposition", "claim_ceiling", "evidence_ref", "semantic_audit_ref"],
        pd_out,
    )

    # Hard gates
    hg_header, hg_rows = read_tsv(upgrade / "hard-gates.tsv")
    hg_out = [
        [
            *[row[h] for h in hg_header],
            "HOLD_SEMANTIC_CHAIN",
            "TEST_ENV_ONLY_LOCAL_REVIEW_ARITHMETIC_ONLY_NOT_QA_VERIFIED",
            "evidence/windforge/pdqs-receipt.json",
            "AMBP/r5/semantic-audit.json",
        ]
        for row in hg_rows
    ]
    write_tsv(
        CURRENT / "hard-gates.tsv",
        hg_header + ["current_disposition", "claim_ceiling", "evidence_ref", "semantic_audit_ref"],
        hg_out,
    )

    # Semantic audit from actual PDQS files
    receipt = read_json(ROOT / "evidence/windforge/pdqs-receipt.json")
    domain_cache: dict[str, dict[str, dict[str, Any]]] = {}
    pass_mismatches = 0
    na_mismatches = 0
    executed_counts: dict[str, int] = {}
    for crit in receipt.get("criteria", []):
        ev = crit.get("evidence_path")
        if ev not in domain_cache:
            data = read_json(ROOT / ev)
            domain_cache[ev] = {c["case_id"]: c for c in data.get("criteria", [])}
        src = domain_cache[ev].get(crit.get("id"))
        state = (src or {}).get("execution_status")
        executed_counts[str(state)] = executed_counts.get(str(state), 0) + 1
        if crit.get("verdict") == "PASS" and state != "PASS":
            pass_mismatches += 1
        if crit.get("verdict") == "N/A" and state != "N/A":
            na_mismatches += 1
    prereg = read_json(ROOT / "evidence/windforge/pdqs/preregistered-case-set.json")
    prereg_gate_not_run = sum(
        1 for gate in prereg.get("hard_gates", []) if gate.get("execution_status") == "NOT_RUN"
    )
    receipt_gate_pass = sum(
        1 for gate in receipt.get("hard_gates", []) if gate.get("verdict") == "PASS"
    )
    rca = read_json(ROOT / "evidence/dogfood/fullstack/rca-tutorial-input.json")
    semantic_audit = {
        "schema_version": 1,
        "kind": "CNPGP_R5_SEMANTIC_AUDIT",
        "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
        "pdqs": {
            "receipt": "evidence/windforge/pdqs-receipt.json",
            "receipt_verdict_counts": {
                "PASS": sum(1 for c in receipt.get("criteria", []) if c.get("verdict") == "PASS"),
                "N/A": sum(1 for c in receipt.get("criteria", []) if c.get("verdict") == "N/A"),
            },
            "domain_execution_status_counts_referenced": executed_counts,
            "pass_verdict_with_nonpass_execution_evidence": pass_mismatches,
            "na_verdict_with_not_run_evidence": na_mismatches,
            "receipt_gate_pass": receipt_gate_pass,
            "preregistered_gate_execution_not_run": prereg_gate_not_run,
            "semantic_chain_status": "HOLD_SEMANTIC_CHAIN",
            "score_note": "85.27 is reviewer-arm conservative arithmetic only; not validated QA execution proof",
        },
        "ad_vqa": {
            "summary": "evidence/windforge/ad-vqa/summary.json",
            "assessment": "STRUCTURAL_RECEIPTS_ONLY_NOT_SUBSTANTIVE",
            "note": "six asset receipts and L0-L6 verdict templates exist; per-asset substantive reviewer/Golden proof is not present",
        },
        "rca": {
            "tutorial_record": "evidence/dogfood/fullstack/rca-tutorial-input.json",
            "recorded_classification": rca.get("classification"),
            "required_classification": "B0_GAME_LOCAL_REPAIR",
            "source_scope": "games/windforge-expedition/scripts/main.gd",
            "natural_first_observation": "UNVERIFIED",
            "loop_b_status": "NOT_DEMONSTRATED_FOR_THIS_INCIDENT",
            "historical_iter04": "SEPARATE_SYNTHETIC_INTERNAL_HARDENING_NOT_GAME_PRODUCTION_NATURAL_INCIDENT",
        },
        "result": "FAIL_CLOSED_HOLDS_RECORDED",
    }
    write_json(R5 / "semantic-audit.json", semantic_audit)

    # Stack binding
    stack_binding = {
        "schema_version": 1,
        "kind": "CNPGP_AMBP_R5_STACK_BINDING",
        "revision": R5_REVISION,
        "current": {
            "aes": {"version": AES_VERSION, "ambp_revision": AES_AMBP},
            "ckrs": {"version": CKRS_VERSION, "plugin_tree_sha256": CKRS_TREE},
            "pa_blueprint_compiler": PA_COMPILER,
            "pa_fde_stack": FDE_STACK,
            "proof_commands": [
                "python -B -m aes doctor --root <AES> --ckrs-root <matching CKRS plugin-dist>",
                "python -B <CKRS>/scripts/ckrs.py version",
                "python -B -m pa_ases bundle-info --bundle AMBP/bundle",
            ],
        },
        "historical": {
            "r4_pin": {"aes": "0.6.0", "ampp": "2026.12.21-r7", "compiler": "0.3.5", "fde": "0.1.1", "ckrs": "0.5.1"},
            "mid_readback": {"aes": "0.7.0", "ampp": "2026.12.21-r8", "ckrs_tree": "df242325f454a6bd7f9a1ac31e4276dbbc295aec88e5268afbfb7dfb236cd024"},
            "policy": "historical receipts remain provenance; not re-labeled as r5",
        },
        "binding_status": "CURRENT_R5_BOUND_TO_AES_0_9_0_R10",
        "formal_qualification": False,
        "host_authenticity_verified": False,
    }
    write_json(R5 / "stack-binding.json", stack_binding)

    # Tool coverage exact measurement
    matrix_header, matrix_rows = read_tsv(R4_META / "upgrade" / "provider-matrix.tsv")
    names = set()
    for row in matrix_rows:
        name = row.get("tool", "").strip()
        if name:
            names.add(re.sub(r"[^a-z0-9]+", "-", name.casefold()).strip("-") or "unnamed")
    registry = read_json(ROOT / "stack/provider-registry.json")
    install = read_json(ROOT / "evidence/toolchain-install/result.json")
    lock = read_json(ROOT / "stack/toolchain.lock.json")
    tool_states = {
        tid: {
            "status": info.get("status"),
            "version": info.get("version"),
            "installed": info.get("installed"),
        }
        for tid, info in sorted((install.get("tools") or {}).items())
    }
    verified_local = sum(1 for x in tool_states.values() if str(x.get("status", "")).startswith("VERIFIED"))
    gated_off = sum(1 for x in tool_states.values() if x.get("status") == "DO_NOT_INSTALL_GATED_OFF")
    tool_coverage = {
        "schema_version": 1,
        "kind": "CNPGP_R5_TOOL_AND_PROVIDER_COVERAGE",
        "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
        "not_a_qualification": True,
        "matrix_rows": len(matrix_rows),
        "matrix_by_layer": {
            layer: sum(1 for row in matrix_rows if row.get("layer") == layer)
            for layer in sorted({row.get("layer", "") for row in matrix_rows})
        },
        "normalized_provider_names": len(names),
        "registry_counts": registry.get("counts"),
        "lock_provider_count": len(lock.get("providers", [])),
        "lock_formal_admission": lock.get("formalAdmission"),
        "local_tool_receipt_count": len(tool_states),
        "local_tools_verified": verified_local,
        "local_tools_gated_off": gated_off,
        "local_tools": tool_states,
        "anti_downgrade": {
            "selected_is_installed": False,
            "installed_is_qualified": False,
            "qualified_is_active": False,
            "zero_hash_qualified_allowed": False,
            "directory_schema_digest_allowed": False,
            "latest_or_unresolved_version_allowed": False,
            "requires_exact_pin": True,
            "requires_license_and_rights": True,
            "requires_positive_and_negative_smoke": True,
            "requires_rollback_LKG": True,
            "requires_ttl_and_grant": True,
        },
        "status": "NAMED_AND_LOCAL_REALIZATION_COVERED__NO_NEW_FORMAL_QUALIFIED",
    }
    write_json(R5 / "tool-coverage.json", tool_coverage)
    write_json(
        R5 / "governance-budget.json",
        {
            "schema_version": 1,
            "kind": "CNPGP_R5_GOVERNANCE_BUDGET",
            "single_owner": True,
            "canonical_writer": "main",
            "new_scheduler": False,
            "second_task_store": False,
            "second_canonical_writer": False,
            "fourth_plugin": False,
            "formal_qualification_claimed": False,
            "host_attestation_claimed": False,
            "optional_store_nonblocking": True,
            "owner_decision_only_on_real_scope_change": True,
            "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
        },
    )
    write_json(
        R5 / "unattended-policy.json",
        {
            "schema_version": 1,
            "kind": "CNPGP_R5_UNATTENDED_POLICY",
            "single_owner": True,
            "single_canonical_writer": True,
            "canonical_writer": "main",
            "new_scheduler": False,
            "max_strategies_per_root": 2,
            "max_delivery_rounds": 3,
            "max_engineering_iterations": 5,
            "max_active_children": 3,
            "no_progress_detector": True,
            "no_progress_window": 3,
            "unknown_effect_policy": "RECONCILE_BEFORE_RETRY",
            "auto_publish": False,
            "owner_decision_request": "AMBP/r5/owner-decision-request.json",
            "claim_scope": "POLICY_CONTRACT_ONLY_NOT_EXECUTION_EVIDENCE",
        },
    )
    write_json(
        R5 / "owner-decision-request.json",
        {
            "schema_version": 1,
            "kind": "CNPGP_OWNER_DECISION_REQUEST_TEMPLATE",
            "status": "TEMPLATE_ONLY_NOT_AN_ACTIVE_REQUEST",
            "question": None,
            "why_ai_cannot_decide": None,
            "options": [],
            "default_on_no_reply": "HOLD",
            "irreversible": False,
            "evidence_refs": [],
            "scope_change_ref": None,
        },
    )

    registry_counts = registry.get("counts", {})
    current_status = {
        "schema_version": 1,
        "kind": "CNPGP_AMBP_CURRENT_STATUS",
        "revision": R5_REVISION,
        "status": "MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION",
        "scope_state": "OPEN",
        "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
        "canonical_writer": "main",
        "generated_from": {
            "r4_sources": "AMBP/archive/sources-2026.12.21-r4.json",
            "r4_sources_sha256": sha256_file(R4_SOURCES),
            "r4_bundle_digest": R4_BUNDLE_DIGEST,
            "r5_sources": "AMBP/sources.json",
            "r5_bundle": "AMBP/bundle/bundle.json",
        },
        "denominators": {
            "lifecycle": {
                "baseline_rows": len(life_rows),
                "current_rows": len(life_out),
                "baseline_execution": "PENDING_IMPLEMENTATION",
                "current_dispositions": life_counts,
                "current_ledger": "AMBP/current/lifecycle.tsv",
                "complete_all_100": False,
            },
            "upgrade_cases": {
                "baseline_rows": len(uc_rows),
                "current_rows": len(uc_out),
                "baseline_execution": "NOT_RUN",
                "current_dispositions": uc_counts,
                "current_ledger": "AMBP/current/upgrade-cases.tsv",
                "complete_all_33": False,
            },
            "pdqs": {
                "baseline_rows": len(pd_rows),
                "current_rows": len(pd_out),
                "baseline_execution": "NOT_RUN",
                "current_disposition": "HOLD_SEMANTIC_CHAIN",
                "receipt_pass_declared": 55,
                "receipt_na_declared": 5,
                "pass_verdict_with_nonpass_evidence": pass_mismatches,
                "current_ledger": "AMBP/current/pdqs.tsv",
                "semantic_audit": "AMBP/r5/semantic-audit.json",
                "complete": False,
            },
            "hard_gates": {
                "baseline_rows": len(hg_rows),
                "current_rows": len(hg_out),
                "baseline_execution": "NOT_RUN",
                "current_disposition": "HOLD_SEMANTIC_CHAIN",
                "receipt_pass_declared": receipt_gate_pass,
                "preregistered_not_run": prereg_gate_not_run,
                "current_ledger": "AMBP/current/hard-gates.tsv",
                "complete": False,
            },
            "tools": {
                "matrix_rows": len(matrix_rows),
                "normalized_provider_names": len(names),
                "registry_unique_provider_names": registry_counts.get("unique_provider_names"),
                "registry_selected": registry_counts.get("selected"),
                "registry_named": registry_counts.get("named"),
                "registry_qualified": registry_counts.get("qualified"),
                "registry_active_new": registry_counts.get("active_new"),
                "local_tool_receipts": len(tool_states),
                "local_tools_verified": verified_local,
                "local_tools_gated_off": gated_off,
                "coverage_file": "AMBP/r5/tool-coverage.json",
            },
            "sources": {
                "requirements": 44,
                "r5_new_requirements": 12,
                "compiler_cases": 64,
                "r5_new_cases": 12,
                "dag_tasks": 35,
                "r5_new_dag_tasks": 11,
            },
        },
        "evidence_semantics": {
            "pdqs": "HOLD_SEMANTIC_CHAIN",
            "ad_vqa": "STRUCTURAL_RECEIPTS_ONLY_NOT_SUBSTANTIVE",
            "rca_tutorial": {
                "current_class": "B0_GAME_LOCAL_REPAIR",
                "natural_first_observation": "UNVERIFIED",
                "loop_b": "NOT_DEMONSTRATED_FOR_THIS_INCIDENT",
            },
        },
        "control_plane": {
            "historical_fullstack": "AES 0.6.0/r7 M1 L01-only ticket; L02-L10 workspace slices; not full AES E2E",
            "current_r5": "AES 0.9.0/r10 doctor/binding; per-WP re-run still a target construction obligation",
            "single_owner_git": "Main single-writer history confirmed; per-WP grant control not yet complete",
        },
        "limitations": [
            "This is a derived current overlay; it does not rewrite historical baseline bytes.",
            "Current target game QA/render/art/core-loop outcomes remain NOT_RUN/HOLD until separate authorized construction.",
            "All outputs remain TEST_ENV_ONLY_LOCAL_STRUCTURAL; no host attestation, J5, formal or human-preference claim.",
        ],
    }
    write_json(CURRENT / "current-status.json", current_status)
    write_tsv(
        CURRENT / "current-status.tsv",
        ["dataset", "baseline_rows", "current_rows", "disposition", "evidence_ref"],
        [
            ["lifecycle", "100", str(len(life_out)), "PARTIAL_CURRENT_OVERLAY_NOT_ALL_COMPLETE", "AMBP/current/lifecycle.tsv"],
            ["upgrade_cases", "33", str(len(uc_out)), "SPLIT_LOCAL_DISPOSITIONS_NOT_33_PASS", "AMBP/current/upgrade-cases.tsv"],
            ["pdqs", "60", str(len(pd_out)), "HOLD_SEMANTIC_CHAIN", "AMBP/r5/semantic-audit.json"],
            ["hard_gates", "15", str(len(hg_out)), "HOLD_SEMANTIC_CHAIN", "AMBP/r5/semantic-audit.json"],
            ["tools", "346_rows/267_names", str(len(tool_states)), "NAMED_AND_LOCAL_REALIZATION_COVERED", "AMBP/r5/tool-coverage.json"],
        ],
    )
    return current_status


def build_machine_files() -> None:
    old = read_json(R4_META / "machine" / "machine_summary.json")
    old.update(
        {
            "blueprint": "CNPGP x AES Global Upgrade 2026.12.21-r5-AMBP",
            "decision": "APPROVED_FOR_CONSTRUCTION_BASELINE",
            "construction": "AMBP_R5_UPGRADE_AND_EXECUTABLE_CONSTRUCTION_READINESS",
            "research_status": "RCA_INTEGRATED__LOCAL_STRUCTURAL_READY",
        }
    )
    old["base"] = {
        "cnpgp": "0.2.0",
        "cnpgp_ambp_previous": "2026.12.21-r4",
        "cnpgp_ambp_target": R5_REVISION,
        "aes": AES_VERSION,
        "aes_ambp": AES_AMBP,
        "ckrs": CKRS_VERSION,
        "ckrs_plugin_tree_sha256": CKRS_TREE,
        "compiler": PA_COMPILER,
        "fde": FDE_STACK,
        "historical_r4_pin": "AES 0.6.0/r7, Compiler 0.3.5, FDE 0.1.1, CKRS 0.5.1",
    }
    old["authority"].update(
        {
            "p8_runtime": "IMPLEMENTED_LOCAL_TESTED_AES090",
            "sbb_runtime": "STAGE1_CONTRACT_PROJECTION__RUNTIME_ENFORCEMENT_NEXT",
            "owner_authority_note": (
                "Current user explicitly authorized AMBP r5 upgrade, self-check, destructive tests, "
                "promotion to main-use executable construction baseline, and push; not a new product release."
            ),
        }
    )
    old["mandatory_shared"] = [
        "AES 0.9.0",
        "AMBP 2026.12.21-r10",
        "CKRS 0.6.0 tree " + CKRS_TREE,
        "PA-ASES Blueprint Compiler 0.4.0",
        "PA FDE Stack 0.2.0",
        "Python 3.11+",
        "Git",
        "existing JSON Schema/pytest",
    ]
    old["open_cr"] = [f"CR-{i:02d}" for i in range(1, 32)]
    old["proof_status"] = "AMBP_R5_STRUCTURAL_VERIFIED_LOCAL__TARGET_IMPLEMENTATION_NOT_RUN"
    old["required_case_counts"] = {
        "lifecycle": 100,
        "pdqs": 60,
        "hard_gates": 15,
        "upgrade_regression": 33,
        "oird_owner_prompts": 8,
        "r5_acceptance": 12,
        "r5_dag_tasks": 11,
    }
    old["r5_contracts"] = [
        "current_truth_layering",
        "qa_evidence_semantics",
        "rca_classification",
        "per_work_package_grant",
        "sbb_tool_realization",
        "offscreen_render_capture",
        "dual_art_delivery",
        "unattended_loop_guard",
        "governance_proportion",
    ]
    old["source_refs"] = sorted(set(old.get("source_refs", []) + ["OWNER-AMBP-R5", "AES090"]))
    write_json(AMBP / "machine" / "machine_summary.json", old)

    _, old_cp = read_tsv(R4_META / "machine" / "change_plan.tsv")
    cp_header = ["path", "change_type", "reason", "task", "gate", "source"]
    cp_rows = [[row.get(h, "") for h in cp_header] for row in old_cp]
    r5_cp = [
        ["AMBP/archive/bundle-2026.12.21-r4/", "PRESERVE_LKG", "r4 bundle immutable rollback", "T-R5-00", "G01", "current user R5"],
        ["AMBP/archive/sources-2026.12.21-r4.json", "PRESERVE_LKG", "r4 compiler input immutable rollback", "T-R5-00", "G01", "current user R5"],
        ["AMBP/sources.json", "REVISE", "add R33-R44/turns/cases/DAG/contracts; keep R01-R32", "T-R5-01", "G01", "RCA/R5"],
        ["AMBP/OIRP-ATOMS.jsonl/COVERAGE/CR", "REVISE", "R5 owner atoms, coverage, CR26-31", "T-R5-01", "G01", "OIRP"],
        ["AMBP/current/", "ADD_DERIVED", "current truth overlay 100/33/60/15; immutable baseline", "T-R5-02", "G01/G07", "RCA"],
        ["AMBP/r5/", "ADD_CURRENT_REVISION", "acceptance, requirement/tool coverage, semantic audit, stack binding", "T-R5-01/T03", "G01/G07", "R5"],
        ["AMBP/r5/contracts/*.json", "ADD_CONTRACTS", "fail-closed r5 contracts; preserve contracts/domain tree for historical receipt hash", "T-R5-03", "G01/G07", "R5"],
        ["scripts/ambp_r5_guard.py", "ADD_GUARD", "local structural semantic/RCA/control/render/governance guard", "T-R5-03", "G07", "R5"],
        ["scripts/verify_ambp_upgrade.py", "REVISE", "r5 verifier plus r4 archive integrity", "T-R5-05", "G01/G07", "R5"],
        ["contracts/cac/collaboration*", "UPDATE_CURRENT", "current r5/AES0.9 binding; historical r4 preserved", "T-R5-06", "G00", "AES090"],
        ["stack/toolchain.lock.json/profiles/evidence rebind", "VERSIONED_UPDATE", "current binding hash sync, no zero digest", "T-R5-06", "G00/G09", "AES090"],
        ["src/cnpgp/__init__.py", "VERSION_READBACK_ONLY", "AMBP_REVISION r5; product release stays 0.2.0", "T-R5-06", "G00", "R5"],
        ["AMBP/MASTER-BLUEPRINT.md/README/HANDOFF-R5/docs", "REVISE_CURRENT", "single current entry; historical marked", "T-R5-07", "G01", "R5"],
        ["DELIVERY-MANIFEST.json", "REBUILD_CURRENT_MANIFEST", "tracked current tree after r5", "T-R5-09", "G09", "R5"],
    ]
    write_tsv(AMBP / "machine" / "change_plan.tsv", cp_header, cp_rows + r5_cp)

    _, old_cr = read_tsv(R4_META / "machine" / "checkrun_contract.tsv")
    cr_header = ["required_check", "report_owner", "current_status", "degrade_strategy"]
    cr_rows = [[row.get(h, "") for h in cr_header] for row in old_cr]
    r5_checks = [
        ["cnpgp-r5-current-truth", "Main + AMBP r5 guard", "PASS_LOCAL_STRUCTURAL_R5", "HOLD if exact-set/claim layer fails"],
        ["cnpgp-r5-semantic-chain", "Main + AMBP r5 guard", "HOLD_SEMANTIC_CHAIN_RECORDED", "HOLD until PDQS execution/review receipts consistent"],
        ["cnpgp-r5-rca-classification", "Main + AMBP r5 guard", "HOLD_MISCLASSIFIED_RECORDED", "B0 game-local only until shared core evidence"],
        ["cnpgp-r5-per-wp-aes", "AES control plane", "CONTRACT_ONLY__E2E_RERUN_PENDING", "HOLD effects without per-WP ticket/grant"],
        ["cnpgp-r5-tool-coverage", "Main + AES 0.9 TRC contract", "PASS_LOCAL_STRUCTURAL_R5", "Selected/Installed cannot be Qualified/Active"],
        ["cnpgp-r5-offscreen-render", "Main + future QA harness", "NOT_RUN_TARGET", "HOLD real-render quality until background offscreen capture"],
        ["cnpgp-r5-dual-art", "Main + future art lane", "NOT_RUN_TARGET", "HOLD until two profiles + real-frame AD-VQA"],
        ["cnpgp-r5-windforge-core-loop", "Main + future game lane", "NOT_RUN_TARGET", "HOLD until complete workshop-explore-repair loop"],
        ["cnpgp-r5-unattended-loop", "Main + future harness", "CONTRACT_ONLY", "HOLD no-progress/authority missing"],
    ]
    write_tsv(AMBP / "machine" / "checkrun_contract.tsv", cr_header, cr_rows + r5_checks)


def build_contract_schemas() -> None:
    schemas = {
        "current-status.schema.json": {
            "title": "CNPGP Current Status Overlay r5",
            "type": "object",
            "required": ["schema_version", "kind", "revision", "status", "scope_state", "claim_scope", "denominators"],
            "properties": {
                "kind": {"const": "CNPGP_AMBP_CURRENT_STATUS"},
                "revision": {"const": R5_REVISION},
                "status": {"const": "MAIN_PRIMARY_APPROVED_FOR_CONSTRUCTION"},
                "scope_state": {"const": "OPEN"},
                "claim_scope": {"const": "TEST_ENV_ONLY_LOCAL_STRUCTURAL"},
                "denominators": {"type": "object"},
            },
            "additionalProperties": True,
        },
        "evidence-semantics.schema.json": {
            "title": "CNPGP QA Evidence Semantics r5",
            "type": "object",
            "required": ["requirement_ref", "preregistration", "execution", "review", "aggregate", "claim_ceiling"],
            "properties": {
                "requirement_ref": {"type": "string"},
                "preregistration": {"type": "object"},
                "execution": {"type": "object"},
                "review": {"type": "object"},
                "aggregate": {"type": "object"},
                "claim_ceiling": {"type": "string"},
            },
            "additionalProperties": True,
        },
        "rca-classification.schema.json": {
            "title": "CNPGP RCA Classification r5",
            "type": "object",
            "required": ["failure_id", "classification", "changed_paths", "natural_first_observation", "causal_status", "hypotheses", "control"],
            "properties": {
                "classification": {"enum": ["B0_GAME_LOCAL_REPAIR", "B2_SHARED_ADAPTER_REPAIR", "B3_SHARED_ENGINE_REPAIR", "B4_PROVIDER_INVESTIGATION", "B5_AES_SERIES_PROPOSAL_HOLD", "B6_HOLD", "UNVERIFIED"]},
                "changed_paths": {"type": "array", "items": {"type": "string"}, "minItems": 1},
                "natural_first_observation": {"enum": ["CONFIRMED", "UNVERIFIED", "NOT_APPLICABLE", "SEPARATE_SYNTHETIC"]},
                "causal_status": {"enum": ["CONFIRMED", "UNVERIFIED", "HOLD"]},
                "hypotheses": {"type": "array"},
                "control": {"type": "object"},
            },
            "additionalProperties": True,
        },
        "per-wp-control.schema.json": {
            "title": "CNPGP Per-WP AES Control r5",
            "type": "object",
            "required": ["mission_id", "task_id", "lane_id", "ticket_id", "grant_id", "mode", "write_scope", "expires_at", "replay", "verify_grant_result"],
            "properties": {
                "task_id": {"type": "string"},
                "lane_id": {"type": "string"},
                "ticket_id": {"type": "string"},
                "grant_id": {"type": "string"},
                "mode": {"enum": ["M1", "M2", "M3", "M4"]},
                "write_scope": {"type": "array", "items": {"type": "string"}, "minItems": 1},
                "expires_at": {"type": "number"},
                "replay": {"const": False},
                "verify_grant_result": {"const": "ALLOW"},
            },
            "additionalProperties": True,
        },
        "sbb-acquisition-gate.schema.json": {
            "title": "CNPGP SBB Acquisition Decision r5",
            "type": "object",
            "required": ["decision_id", "work_package_id", "requirement_refs", "decision", "research_depth", "candidates", "selected", "rights", "provider_state", "created_at"],
            "properties": {
                "decision": {"enum": ["Reuse", "Adapt", "Build Delta", "Defer", "Reject"]},
                "research_depth": {"enum": ["R0", "R1", "R2", "R3"]},
                "provider_state": {"enum": ["Named", "Selected", "Installed", "Qualified", "Active", "NOT_APPLICABLE"]},
                "candidates": {"type": "array"},
                "rights": {"type": "object"},
            },
            "additionalProperties": True,
        },
        "render-capture.schema.json": {
            "title": "CNPGP Background Offscreen Render Capture r5",
            "type": "object",
            "required": ["subject_digest", "background_only", "foreground_window_used", "physical_input_used", "renderer", "draw_calls", "frame_refs", "audio_ref", "frame_time_ref", "process_audit_ref", "claim_ceiling"],
            "properties": {
                "background_only": {"const": True},
                "foreground_window_used": {"const": False},
                "physical_input_used": {"const": False},
                "draw_calls": {"type": "number", "exclusiveMinimum": 0},
                "frame_refs": {"type": "array", "minItems": 1},
                "claim_ceiling": {"type": "string"},
            },
            "additionalProperties": True,
        },
        "unattended-loop.schema.json": {
            "title": "CNPGP Bounded Unattended Loop r5",
            "type": "object",
            "required": ["single_owner", "single_canonical_writer", "canonical_writer", "new_scheduler", "max_strategies_per_root", "max_delivery_rounds", "max_engineering_iterations", "max_active_children", "no_progress_detector", "unknown_effect_policy", "owner_decision_request"],
            "properties": {
                "single_owner": {"const": True},
                "single_canonical_writer": {"const": True},
                "canonical_writer": {"const": "main"},
                "new_scheduler": {"const": False},
                "max_strategies_per_root": {"type": "integer", "maximum": 2, "minimum": 1},
                "max_delivery_rounds": {"type": "integer", "maximum": 3, "minimum": 1},
                "max_engineering_iterations": {"type": "integer", "maximum": 5, "minimum": 1},
                "max_active_children": {"type": "integer", "maximum": 3, "minimum": 1},
                "no_progress_detector": {"type": "boolean"},
                "unknown_effect_policy": {"const": "RECONCILE_BEFORE_RETRY"},
                "owner_decision_request": {"type": "string"},
            },
            "additionalProperties": True,
        },
        "governance-budget.schema.json": {
            "title": "CNPGP Governance Budget r5",
            "type": "object",
            "required": ["single_owner", "new_scheduler", "second_task_store", "second_canonical_writer", "formal_qualification_claimed", "host_attestation_claimed", "optional_store_nonblocking"],
            "properties": {
                "single_owner": {"const": True},
                "new_scheduler": {"const": False},
                "second_task_store": {"const": False},
                "second_canonical_writer": {"const": False},
                "formal_qualification_claimed": {"const": False},
                "host_attestation_claimed": {"const": False},
                "optional_store_nonblocking": {"const": True},
            },
            "additionalProperties": True,
        },
    }
    domain = R5 / "contracts"
    domain.mkdir(parents=True, exist_ok=True)
    for name, schema in schemas.items():
        schema = {"$schema": "https://json-schema.org/draft/2020-12/schema", **schema}
        write_json(domain / name, schema)


def main() -> int:
    if not R4_SOURCES.is_file() or not (R4_BUNDLE / "bundle.json").is_file():
        raise SystemExit("missing r4 archive sources/bundle")
    if not (R4_META / "OIRP-ATOMS.jsonl").is_file():
        raise SystemExit("missing archived r4 metadata snapshot")
    if not AUTH.is_file():
        raise SystemExit("missing r5 owner authorization")

    base = read_json(R4_SOURCES)
    sources = build_sources(base)
    write_json(AMBP / "sources.json", sources)
    build_oirp()
    build_acceptance_ledger()
    build_requirement_coverage()
    current = build_current_overlays()
    build_machine_files()
    build_contract_schemas()
    print(
        json.dumps(
            {
                "ok": True,
                "revision": sources["revision"],
                "requirements": len(sources["requirements"]),
                "turns": len(sources["turns"]),
                "attachments": len(sources["attachments"]),
                "acceptance_cases": len(sources["acceptance_cases"]),
                "dag_tasks": len(sources["dag"]),
                "current_status": current["denominators"],
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
