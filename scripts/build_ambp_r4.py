#!/usr/bin/env python3
"""Deterministically build the AMBP r4 compiler input and domain projections.

Canonical writer: Main.  This script only transforms authorized source facts
and extracted obligations into additive r4 artifacts; it does not install
providers, modify AES, or upgrade a NOT_RUN case to PASS.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
AMBP = ROOT / "AMBP"
BASE_SOURCES = AMBP / "archive" / "sources-2026.12.21-r3.json"
UPGRADE = AMBP / "upgrade"
SOURCE_DIR = ROOT / "source"

UPGRADE_BLUEPRINT = "CNPGP x AES_全域升級藍圖.md"
UPGRADE_DISCUSSION = "CNPGP_升級_討論.md"
TOOL_DISCUSSION = "CNPGP 藍圖外部工具整合_討論.md"


OWNER_PROMPTS = [
    {
        "turn_id": "OWNER-PROMPT-01",
        "lines": (9, 25),
        "summary": "Owner 提出研究問題（非該回合的直接產品裁決）：以 CKRS 重新鑑定 AI CODE NATIVE 與 2.5D 像素/DuneCrawl 式 2D 手繪投影+3D 場景混合的技術適配，不得預設立場；r4 以本次明示委託與主藍圖作成施工投影。",
        "prompt_type": "question",
        "quote": "DuneCrawl式2D手繪投影與3D場景的混合型製作引擎",
        "category": "art_architecture",
        "mapped_requirements": ["CNPGP-R25", "CNPGP-R26"],
    },
    {
        "turn_id": "OWNER-PROMPT-02",
        "lines": (856, 878),
        "summary": "Owner 明確要求研究可學習的 DuneCrawl 類畫面遊戲與近兩個月高熱度開源工具/技術/方法論，避免重造輪子並支援 Agent E2E 原創可玩 DEMO（工具清單非安裝授權）。",
        "prompt_type": "directive",
        "quote": "不自己重複造外部現有可用輪子",
        "category": "reuse_toolchain",
        "mapped_requirements": ["CNPGP-R24", "CNPGP-R29"],
    },
    {
        "turn_id": "OWNER-PROMPT-03",
        "lines": (2270, 2292),
        "summary": "Owner 提出美術命名、是否重構及雙核心混合美術的評估問題（非已選定答案），並明確要求建立真正的 AI Code-Native 美術/美感檢查能力與專業級審查方向；r4 以本次委託採納主藍圖的 additive profile 路線。",
        "prompt_type": "question_plus_directive",
        "quote": "如何建立真正的AI Code-Native美術資產",
        "category": "art_quality",
        "mapped_requirements": ["CNPGP-R26"],
    },
    {
        "turn_id": "OWNER-PROMPT-04",
        "lines": (3923, 3946),
        "summary": "Owner 明確要求 CNPGP 與 AES/CKRS/PA-ASES 以薄契約最大化複用、不重造控制面，並用 FDE-SBB 在美術資產製作前做研究/資源複用裁定；原句『每次資產多輪』與主藍圖 family/R0–R3 的粒度差保留為 CR-22。",
        "prompt_type": "directive_with_conflict",
        "quote": "薄契約達成協作",
        "category": "authority_boundary",
        "mapped_requirements": ["CNPGP-R22", "CNPGP-R24", "CNPGP-R32"],
    },
    {
        "turn_id": "OWNER-PROMPT-05",
        "lines": (5086, 5110),
        "summary": "Owner 提出研究問題（非該回合的採納裁決）：reuse-first 是否應擴展到全遊戲生命週期玩法、設計、開發與製作資產，並要求評估落地性與價值；r4 以本次明示委託採納主藍圖的 R0–R3 分層投影。",
        "prompt_type": "question",
        "quote": '對整個遊戲"從頭到腳"的全部',
        "category": "full_lifecycle_reuse",
        "mapped_requirements": ["CNPGP-R24"],
    },
    {
        "turn_id": "OWNER-PROMPT-06",
        "lines": (6629, 6649),
        "summary": "Owner 明確要求整理新版完整工具鏈總表並重評舊版工具價值/必要性；此為研究清單，不構成安裝、Qualified 或 Active 授權。",
        "prompt_type": "directive",
        "quote": "預計要導入、使用、安裝的外界現有可用",
        "category": "toolchain_inventory",
        "mapped_requirements": ["CNPGP-R24", "CNPGP-R27", "CNPGP-R29"],
    },
    {
        "turn_id": "OWNER-PROMPT-07",
        "lines": (7941, 7967),
        "summary": "Owner 明確目標是從一句話構想到完整可發布試玩級 DEMO 的全 AI 全自動生命週期，並提出覆蓋/可行性問題；8 階段/20 域/100 項/7 gate 與 Windforge 是主藍圖方法投影，non-goal 不得當成 Owner 指定固定 steps。",
        "prompt_type": "directive_plus_question",
        "quote": "從最初的「一句話遊戲構想」",
        "category": "lifecycle_demo",
        "mapped_requirements": ["CNPGP-R23", "CNPGP-R27", "CNPGP-R30"],
    },
    {
        "turn_id": "OWNER-PROMPT-08",
        "lines": (9289, 9310),
        "summary": "Owner 明確要求採用 Grill Me/非專業用戶前提與 AI 自行補足設計缺口，並建立排除訪談的專業 DEMO 品質 SPEC；是否導入其他方法論仍為開放問題，PDQS 60/15HG/分數是主藍圖提案而非 Valve 官方或 Owner 字面數字。",
        "prompt_type": "directive_plus_question",
        "quote": "排除「訪談」",
        "category": "methodology_quality",
        "mapped_requirements": ["CNPGP-R23", "CNPGP-R28"],
    },
]


REQUIREMENTS = [
    {
        "id": "CNPGP-R22",
        "text": "AES 最新 pin versioned compatibility：AES 0.6.0/AMBP r7、Compiler 0.3.5、FDE 0.1.1、CKRS 0.5.1；strict same-DB 相容需以正向/跨 mission 負向/restart 重跑，舊 0.5.0/r6 只作 local legacy cohort，不得以版本字串冒充。",
    },
    {
        "id": "CNPGP-R23",
        "text": "OIRP 原意原子、來源 locator/hash、owner role 與 Grill Me×OIRP / delegated design decision trace；缺失、衝突、未授權不可逆偏好 fail-closed，AI 建議不得升格為 Owner 明示。",
    },
    {
        "id": "CNPGP-R24",
        "text": "每個遊戲生產 work package 先取得 CKRS+SBB reuse-first acquisition decision（Reuse/Adapt/Build Delta/Defer/Reject），分開 maturity Stage0-3 與 Named→Selected→Qualified→Active；缺授權、准入或 grant 不得執行。",
    },
    {
        "id": "CNPGP-R25",
        "text": "新增 Godot Hybrid 3D profile 與 CNPGP adapter/薄契約為 Selected_NOT_QUALIFIED；保留既有 Web Profile、Canvas 及兩款原創參考遊戲，不強迫遷移、不重寫 game-neutral core，host/工具不相容時隔離回退。",
    },
    {
        "id": "CNPGP-R26",
        "text": "雙核心美術採用原創 Stylized Illustrative Hybrid 2D/3D profile 與 AAF-CN 3D recipe/UV/rig/LOD/collision/provenance；AD-VQA 七層 quality review 分開技術量測、風格/美感、場景整合與 fresh review，像素相似度不得冒充美感或人評。",
    },
    {
        "id": "CNPGP-R27",
        "text": "100 個生命週期項目逐項映射 domain、Gate、artifact 與單一責任人；不得空白，NOT_APPLICABLE 需凍結理由與獨立認可；設計覆蓋率不得冒充實測 PASS。",
    },
    {
        "id": "CNPGP-R28",
        "text": "PDQS 60 criteria + 15 Hard Gates：整體>=85、各域>=75、Q02/Q03/Q04/Q06>=80、全部適用 HG PASS、無重大未解 gap、same-build evidence、兩獨立 review 取 conservative decision；缺/重複/未授權 N/A 拒絕，且不得稱 Valve 官方標準或人類偏好證明。",
    },
    {
        "id": "CNPGP-R29",
        "text": "Provider qualification lock 必含實際 release/version/digest/origin/license/schemaDigest/smoke/rollback/expiry/TTL；zero hash、目錄字串、布林自簽或缺 lock 拒絕；OSV/SPDX/REUSE/CycloneDX/SLSA 經 AES 共用，不重複治理。",
    },
    {
        "id": "CNPGP-R30",
        "text": "原創 E2E 施工樣本 Windforge Expedition 需有原生 vertical slice 與真 journey、3D camera/GPU/frame time/input latency/audio sync/performance/store kit 證據；headless 只證功能，未取得 GPU/音訊/目標硬體/獨立驗收即 HOLD/NOT_RUN。",
    },
    {
        "id": "CNPGP-R31",
        "text": "本條為 R06/R08/R18/R21 的整合延伸，不新增重複 gate/oracle/scheduler：LOOP B 僅接受可重現 B2/B3 並以排他 RCA、protected Oracle、exact regression、獨立 unseen-game holdout、journal/CAS/fresh-grant 續跑與 rollback；自然 game incident、fixture、自硬化分欄，未觀察記 NOT_OBSERVED，GLOBAL 缺 holdout 必拒。",
    },
    {
        "id": "CNPGP-R32",
        "text": "正式 gate 需 fresh 獨立 verifier、protected exact-set、受保護 required check 與 provenance/rights；AES P8 OIRP/AIKD/SBB/CEE/RCA/CI runtime 未落地前僅 Stage0/1 advisory/shadow；AES B5/P8/CI/rights/release 由原權面，CNPGP 不製造第二控制面或自簽 formal。",
    },
]


OIRP_ATOMS = [
    {
        "id": "OIRP-OWN-01",
        "source_id": "CNPGP_升級_討論.md",
        "locator": "L9-L25",
        "quote": "DuneCrawl式2D手繪投影與3D場景的混合型製作引擎",
        "owner_role": "explicit",
        "kind": "owner_question_and_direction",
        "strength": "MUST",
        "scope": "art_architecture",
        "valid_from": "2026-12-21",
        "supersedes": [],
        "status": "OWNER_PROMPT_OPEN__R4_ADOPTED_BY_CURRENT_DIRECTIVE",
        "confidence": "HIGH",
        "mapped_requirements": ["CNPGP-R25", "CNPGP-R26"],
    },
    {
        "id": "OIRP-OWN-02",
        "source_id": "CNPGP_升級_討論.md",
        "locator": "L856-L878",
        "quote": "不自己重複造外部現有可用輪子",
        "owner_role": "explicit",
        "kind": "reuse_first_directive",
        "strength": "MUST",
        "scope": "tool_workflow_research",
        "valid_from": "2026-12-21",
        "supersedes": [],
        "status": "ACTIVE_OWNER_DIRECTIVE",
        "confidence": "HIGH",
        "mapped_requirements": ["CNPGP-R24", "CNPGP-R29"],
    },
    {
        "id": "OIRP-OWN-03",
        "source_id": "CNPGP_升級_討論.md",
        "locator": "L2270-L2292",
        "quote": "如何建立真正的AI Code-Native美術資產",
        "owner_role": "explicit",
        "kind": "art_quality_directive",
        "strength": "MUST",
        "scope": "art_direction_ad_vqa",
        "valid_from": "2026-12-21",
        "supersedes": [],
        "status": "OWNER_PROMPT_OPEN__R4_ADOPTED_BY_CURRENT_DIRECTIVE",
        "confidence": "HIGH",
        "mapped_requirements": ["CNPGP-R26"],
    },
    {
        "id": "OIRP-OWN-04",
        "source_id": "CNPGP_升級_討論.md",
        "locator": "L3923-L3946",
        "quote": "薄契約達成協作",
        "owner_role": "explicit",
        "kind": "authority_boundary",
        "strength": "MUST",
        "scope": "aes_ckrs_pa_integration",
        "valid_from": "2026-12-21",
        "supersedes": [],
        "status": "ACTIVE_OWNER_DIRECTIVE__GRANULARITY_CR22_OPEN",
        "confidence": "HIGH",
        "mapped_requirements": ["CNPGP-R22", "CNPGP-R24", "CNPGP-R32"],
    },
    {
        "id": "OIRP-OWN-05",
        "source_id": "CNPGP_升級_討論.md",
        "locator": "L5086-L5110",
        "quote": '對整個遊戲"從頭到腳"的全部',
        "owner_role": "explicit",
        "kind": "full_lifecycle_scope",
        "strength": "MUST",
        "scope": "all_game_production_assets",
        "valid_from": "2026-12-21",
        "supersedes": [],
        "status": "OWNER_PROMPT_OPEN__R4_ADOPTED_BY_CURRENT_DIRECTIVE",
        "confidence": "HIGH",
        "mapped_requirements": ["CNPGP-R24"],
    },
    {
        "id": "OIRP-OWN-06",
        "source_id": "CNPGP_升級_討論.md",
        "locator": "L6629-L6649",
        "quote": "預計要導入、使用、安裝的外界現有可用",
        "owner_role": "explicit",
        "kind": "toolchain_inventory_directive",
        "strength": "MUST",
        "scope": "toolchain_matrix",
        "valid_from": "2026-12-21",
        "supersedes": [],
        "status": "ACTIVE_OWNER_DIRECTIVE",
        "confidence": "HIGH",
        "mapped_requirements": ["CNPGP-R24", "CNPGP-R27", "CNPGP-R29"],
    },
    {
        "id": "OIRP-OWN-07",
        "source_id": "CNPGP_升級_討論.md",
        "locator": "L7941-L7967",
        "quote": "從最初的「一句話遊戲構想」",
        "owner_role": "explicit",
        "kind": "lifecycle_demo_goal",
        "strength": "MUST",
        "scope": "one_line_to_release_ready_demo",
        "valid_from": "2026-12-21",
        "supersedes": [],
        "status": "OWNER_PROMPT_OPEN__R4_ADOPTED_BY_CURRENT_DIRECTIVE",
        "confidence": "HIGH",
        "mapped_requirements": ["CNPGP-R23", "CNPGP-R27", "CNPGP-R30"],
    },
    {
        "id": "OIRP-OWN-08",
        "source_id": "CNPGP_升級_討論.md",
        "locator": "L9289-L9310",
        "quote": "排除「訪談」",
        "owner_role": "explicit",
        "kind": "methodology_and_quality_spec",
        "strength": "MUST",
        "scope": "grill_me_oirp_pdqs",
        "valid_from": "2026-12-21",
        "supersedes": [],
        "status": "ACTIVE_OWNER_DIRECTIVE__THRESHOLDS_CANDIDATE",
        "confidence": "HIGH",
        "mapped_requirements": ["CNPGP-R23", "CNPGP-R28"],
    },
    {
        "id": "OIRP-INF-01",
        "source_id": UPGRADE_BLUEPRINT,
        "locator": "L57-L60",
        "quote": "3D code-native 混合",
        "owner_role": "inferred",
        "kind": "synthesized_architecture_finding",
        "strength": "SHOULD",
        "scope": "art_architecture",
        "valid_from": "2026-12-21",
        "supersedes": ["2.5D pixel only first route (prior assistant proposal)"],
        "status": "ADOPTED_AS_INFERRED_PROJECTION",
        "confidence": "MEDIUM",
        "mapped_requirements": ["CNPGP-R25", "CNPGP-R26"],
    },
    {
        "id": "OIRP-INF-02",
        "source_id": UPGRADE_BLUEPRINT,
        "locator": "L60-L60",
        "quote": "AES×CNPGP 薄契約",
        "owner_role": "inferred",
        "kind": "synthesized_integration_finding",
        "strength": "SHOULD",
        "scope": "aes_integration",
        "valid_from": "2026-12-21",
        "supersedes": [],
        "status": "ADOPTED_AS_INFERRED_PROJECTION",
        "confidence": "MEDIUM",
        "mapped_requirements": ["CNPGP-R22", "CNPGP-R32"],
    },
    {
        "id": "OIRP-INF-03",
        "source_id": UPGRADE_BLUEPRINT,
        "locator": "L66-L66",
        "quote": "CNPGP eight skills / AAF / OBS / dual LOOP",
        "owner_role": "inferred",
        "kind": "synthesized_preservation_finding",
        "strength": "SHOULD",
        "scope": "core_preservation_and_loop_b",
        "valid_from": "2026-12-21",
        "supersedes": [],
        "status": "ADOPTED_AS_INFERRED_PROJECTION",
        "confidence": "MEDIUM",
        "mapped_requirements": ["CNPGP-R31"],
    },
    {
        "id": "OIRP-INF-04",
        "source_id": UPGRADE_BLUEPRINT,
        "locator": "L68-L68",
        "quote": "過早選型或只收錄不安裝",
        "owner_role": "inferred",
        "kind": "synthesized_toolchain_gap",
        "strength": "SHOULD",
        "scope": "provider_qualification",
        "valid_from": "2026-12-21",
        "supersedes": [],
        "status": "ADOPTED_AS_INFERRED_PROJECTION",
        "confidence": "MEDIUM",
        "mapped_requirements": ["CNPGP-R24", "CNPGP-R29"],
    },
    {
        "id": "OIRP-CONF-01",
        "source_id": UPGRADE_BLUEPRINT,
        "locator": "L8-L8",
        "quote": "AES v0.6.0（AMBP r7）",
        "owner_role": "conflict",
        "kind": "pin_conflict_resolution",
        "strength": "MUST",
        "scope": "aes_compatibility",
        "valid_from": "2026-12-21",
        "supersedes": [
            "contracts/cac/collaboration.json@0.1.0-candidate AES 0.5.0/r6",
            "AMBP r3 host pin AES 0.5.0/r6",
        ],
        "status": "RESOLVED_FOR_AMBP_PIN__RUNTIME_STRICT_COMPAT_HOLD",
        "confidence": "HIGH",
        "mapped_requirements": ["CNPGP-R22"],
    },
    {
        "id": "OIRP-REJ-01",
        "source_id": UPGRADE_BLUEPRINT,
        "locator": "L16-L18",
        "quote": "PASS 規則是將來的驗收條件",
        "owner_role": "rejected",
        "kind": "prohibited_claim_projection",
        "strength": "MUST",
        "scope": "claim_ceiling",
        "valid_from": "2026-12-21",
        "supersedes": [],
        "status": "REJECTED",
        "confidence": "HIGH",
        "mapped_requirements": ["CNPGP-R32"],
    },
    {
        "id": "OIRP-REJ-02",
        "source_id": "current_user_turn_2026-12-21_AMBP_R4",
        "locator": "user_message",
        "quote": "不得降級驗收",
        "owner_role": "rejected",
        "kind": "prohibited_degradation",
        "strength": "MUST",
        "scope": "acceptance_integrity",
        "valid_from": "2026-12-21",
        "supersedes": [],
        "status": "REJECTED",
        "confidence": "HIGH",
        "mapped_requirements": ["CNPGP-R29", "CNPGP-R31", "CNPGP-R32"],
    },
]


COVERAGE_ROWS = [
    # req, owner, gate, atom_ids, lifecycle_ids, pdqs, case_ids, surface, status
    [
        "CNPGP-R22",
        "Main",
        "G00/G07",
        "OIRP-OWN-04,OIRP-INF-02,OIRP-CONF-01",
        "026,027,028,030,031",
        "-",
        "U-T03,U-T04,U-T06,U-T26",
        "contracts/cac/collaboration.json; stack/toolchain.lock.json; AMBP/machine/machine_summary.json",
        "STRUCTURAL_PROJECTION_COMPLETE__STRICT_RUNTIME_HOLD",
    ],
    [
        "CNPGP-R23",
        "Main",
        "G01",
        "OIRP-OWN-07,OIRP-OWN-08",
        "001,002,003,004,005",
        "Q01",
        "U-T06",
        "AMBP/OIRP-ATOMS.jsonl; AMBP/OIRP-COVERAGE.json; AMBP/upgrade/requirement-coverage.tsv",
        "STRUCTURAL_PROJECTION_COMPLETE__RUNTIME_NOT_RUN",
    ],
    [
        "CNPGP-R24",
        "Main",
        "G00/G02",
        "OIRP-OWN-02,OIRP-OWN-05,OIRP-OWN-06,OIRP-INF-04",
        "006,007,010,027,031",
        "-",
        "U-T07,U-T08,U-T28",
        "contracts/domain/acquisition-decision.schema.json; contracts/domain/work-package.schema.json; stack/provider-registry.json",
        "STRUCTURAL_PROJECTION_COMPLETE__SBB_RUNTIME_PLANNED",
    ],
    [
        "CNPGP-R25",
        "Main",
        "G02/G03/G04/G05/G06",
        "OIRP-OWN-01,OIRP-INF-01",
        "027,028,031,032,033,034,035",
        "Q02,Q03,Q04",
        "U-T09,U-T10,U-T11,U-T12,U-T31",
        "profiles/production/godot-hybrid-3d.json; profiles/toolchain-profiles.json",
        "SELECTED_NOT_QUALIFIED__IMPLEMENTATION_NOT_RUN",
    ],
    [
        "CNPGP-R26",
        "Main",
        "G02/G03/G05",
        "OIRP-OWN-01,OIRP-OWN-03",
        "021,022,023,036,037,038,039,040",
        "Q06,Q07",
        "U-T09,U-T10,U-T11,U-T13,U-T14",
        "contracts/domain/ad-vqa-review.schema.json; AMBP/machine/machine_summary.json",
        "CONTRACT_ADDED__3D_ART_NOT_RUN",
    ],
    [
        "CNPGP-R27",
        "Main",
        "G01/G07",
        "OIRP-OWN-06,OIRP-OWN-07",
        "001-100",
        "-",
        "U-T06,U-T20",
        "AMBP/upgrade/lifecycle.tsv; AMBP/upgrade/requirement-coverage.tsv",
        "EXACT_100_ROWS_EXTRACTED__IMPLEMENTATION_PENDING",
    ],
    [
        "CNPGP-R28",
        "Main",
        "G05/G06/G07/G09",
        "OIRP-OWN-08",
        "036,037,038,039,040,061,076,081,085,090,097",
        "Q01-Q12",
        "U-T14,U-T20,U-T21",
        "AMBP/upgrade/pdqs.tsv; AMBP/upgrade/hard-gates.tsv; scripts/cnpgp_domain_guard.py",
        "GUARD_IMPLEMENTED_TESTED_LOCAL__GAME_PDQS_NOT_RUN",
    ],
    [
        "CNPGP-R29",
        "Main",
        "G00/G09",
        "OIRP-OWN-02,OIRP-OWN-06,OIRP-INF-04",
        "027,031,086,087,088,089,090,094,095",
        "Q11",
        "U-T03,U-T09,U-T28",
        "contracts/domain/provider.schema.json; stack/provider-registry.json; stack/toolchain.lock.json",
        "REGISTRY_STRUCTURAL_PROJECTION__NO_NEW_PROVIDER_QUALIFIED",
    ],
    [
        "CNPGP-R30",
        "Main",
        "G03/G04/G05/G06/G07/G09",
        "OIRP-OWN-07",
        "032,033,035,040,055,056,061,076,086,087,088,089,090,091,092,093,094,095",
        "Q02,Q03,Q04,Q05,Q07,Q08,Q09,Q10,Q11,Q12",
        "U-T09,U-T12,U-T13,U-T15,U-T16,U-T17,U-T18,U-T19,U-T29",
        "profiles/production/godot-hybrid-3d.json; AMBP/upgrade/lifecycle.tsv",
        "CONTRACT_AND_PROFILE_ONLY__WIND_FORGE_NOT_RUN",
    ],
    [
        "CNPGP-R31",
        "Main",
        "G08",
        "OIRP-INF-03",
        "096,097,098,099,100",
        "-",
        "U-T23,U-T24,U-T25,U-T26,U-T27,U-T32",
        "contracts/cac/nested-evolution.json; verification/AMBP-R4-ACCEPTANCE.md",
        "EXISTING_CORE_TESTS_GREEN__NATURAL_GAME_AND_UNSEEN_HOLDOUT_HOLD",
    ],
    [
        "CNPGP-R32",
        "Main",
        "G07/G09",
        "OIRP-OWN-04,OIRP-REJ-01,OIRP-REJ-02",
        "081,082,083,084,085,090,095,097,098",
        "Q12",
        "U-T04,U-T05,U-T20,U-T21,U-T22,U-T27,U-T28,U-T30,U-T31",
        "AMBP/machine/checkrun_contract.tsv; contracts/cac/collaboration.json",
        "FAIL_CLOSED_PROJECTION__PROTECTED_AUTHORITY_HOLD",
    ],
]


NEW_TURNS = [
    {
        "id": "OWNER-AMBP-R4-DIRECTIVE",
        "speaker": "Owner",
        "role": "explicit",
        "text": "完成「AES全棧」LOOP：以《CNPGP x AES_全域升級藍圖》為主藍圖並整合《CNPGP_升級_討論》，對 CNPGP 現版 AMBP 進行研究、比對、升級、施工、自檢、破壞性缺漏測試、回歸與驗收，產出可直接進入實作施工的新版定案 AMBP，並依授權將過程證據、產物與交付物推送至目標 REPO；修補升級新版 AMBP 升格為主用＋可執行施工。",
        "refs": ["current user message 2026-12-21"],
    },
    *[
        {
            "id": prompt["turn_id"],
            "speaker": "Owner",
            "role": "explicit",
            "text": prompt["summary"],
            "refs": [
                f"source/{UPGRADE_DISCUSSION}:L{prompt['lines'][0]}-L{prompt['lines'][1]}"
            ],
        }
        for prompt in OWNER_PROMPTS
    ],
    {
        "id": "CONFLICT-AES-PIN-R4",
        "speaker": "Main",
        "role": "conflict",
        "conflict_id": "AES-0.5-R6-TO-0.6-R7",
        "supersedes": [
            "contracts/cac/collaboration.json@0.1.0-candidate AES 0.5.0/r6",
            "AMBP r3 host pin AES 0.5.0/r6 / Compiler 0.3.4",
        ],
        "text": "r3 與舊 CAC 綁 AES 0.5.0/r6、Compiler 0.3.4；本輪實際掛載為 AES 0.6.0/AMBP r7、Compiler 0.3.5、FDE 0.1.1、CKRS 0.5.1。r4 以實際 pin 編譯並保留 0.5.0/r6 僅作 local legacy cohort，strict same-DB 正向/跨 mission 負向/restart 仍為 CR-03 HOLD。",
        "refs": [
            "actual aes_cli.py version/doctor 0.6.0/r7",
            "actual PA plugin manifest 0.3.5 / FDE 0.1.1",
            "actual CKRS version tree dd09fa9781ac95799029e62146067bb0e8102e2dee8d8f1c565732ac5446c204",
            "source/CNPGP x AES_全域升級藍圖.md:L8,L48-L50,L73-L84",
        ],
    },
    {
        "id": "OWNER-UPGRADE-REJECTIONS",
        "speaker": "Owner",
        "role": "rejected",
        "text": "拒絕：把工具清冊或 Selected 當成已安裝/Qualified/Active；把 PDQS 冒稱 Valve 官方規格或人類偏好證明；新增第二 scheduler/task store 或 CNPGP 替代 SBB/OIRP/RCA；修改 AES upstream 或自簽 formal/host attestation；擷取商業遊戲資產或逆向重作關卡；將 AMBP r4 升格偷渡為新產品 release/tag；未經授權安裝 Godot/Blender、付費或發布。",
        "refs": [
            "source/CNPGP x AES_全域升級藍圖.md:L16-L18,L73-L90,L131-L146,L274-L300,L640-L666",
            "current user safety and acceptance boundaries",
        ],
    },
    {
        "id": "CONFLICT-SBB-GRANULARITY",
        "speaker": "Main",
        "role": "conflict",
        "conflict_id": "SBB-PER-ASSET-VS-FAMILY",
        "supersedes": [],
        "text": "歷史 Owner 要求每次美術資產先做數輪研究；主藍圖 §5.3 改為 asset family/variant 共享 decision 並按 R0–R3 分層。r4 依本次明示委託採主藍圖作為施工投影，但該粒度差保留 CR-22，SBB 正式 enforcement 前需 Owner 確認。",
        "refs": [
            "source/CNPGP_升級_討論.md:L3932",
            "source/CNPGP x AES_全域升級藍圖.md:L203-L207",
        ],
    },
    {
        "id": "CONFLICT-PROMPT-QUESTION-ADOPTION",
        "speaker": "Main",
        "role": "conflict",
        "conflict_id": "OWNER-QUESTION-VS-AMBP-ADOPTION",
        "supersedes": [],
        "text": "8 個歷史 Owner 段落含研究問句，不能被主藍圖 AI Response 偷升為該回合 Owner 決策。r4 採納 R22–R32 的權威是本次用戶明示委託與主藍圖主參考；歷史問句保留 OPEN 並列 CR-23。",
        "refs": [
            "source/CNPGP_升級_討論.md:L9-L25,L2270-L2292,L5086-L5110,L7941-L7967,L9289-L9310",
            "current user message 2026-12-21",
        ],
    },
    {
        "id": "DELEGATION-WORKER-LANES-READONLY",
        "speaker": "Main",
        "role": "delegation",
        "text": "Main 為唯一 canonical writer；3 條子代理僅唯讀研究/審查 lane；CKRS 0.5.1 使用 brief/JIT/search/report-audit 動態研究；AES 0.6.0 M1/E1 或明確 local-limited control receipts；PA Compiler 0.3.5 真編譯；所有結果限 TEST_ENV_ONLY。",
        "refs": [
            "native multi_agent_v1 read-only subagents this session",
            "research/ambp-upgrade-r4/jit-state.json",
            "aes-dogfood/ambp-r4/summary.json",
        ],
    },
]


NEW_NON_GOALS = [
    "不在本輪安裝 Godot、Blender、FFmpeg、GUT、Godot Agent Kit 或任何外部套件；工具只能維持 Named/Selected 並帶 null lock 或 NOT_INSTALLED。",
    "不在本輪製作或宣稱完成 Windforge Expedition 遊戲、3D 資產、GPU/音訊/目標硬體或 PDQS 正式品質驗收。",
    "不把 AMBP r4 升格偷渡為 CNPGP 0.2.0 或新 GitHub Release/tag；v0.1.0 tag 與 release assets 保持 immutable。",
    "PDQS 是 CNPGP 內部候選品質協議，不是 Valve 官方規格、不證明人類偏好、玩家喜好或購買意願，也不執行問卷/訪談。",
    "不建立新的 OIRP/AIKD/SBB/CEE/RCA/CI runtime；P8 未落地前只記 advisory/shadow 契約投影，正式啟用須 AES 原權面。",
    "不把測試清單、研究報告、bundle digest 或工具的 Selected 狀態冒充目標遊戲/目標硬體的 runtime PASS。",
]


NEW_COMPONENTS = [
    {
        "name": "cnpgp.oirp_projection",
        "role": "授權來源→原意原子→需求/案例反向追蹤；不建立新 DB 或第二 canonical writer",
    },
    {
        "name": "cnpgp.work_package",
        "role": "lifecycle IDs、capability need、acquisition decision、AES grant 與 domain acceptance 的薄交接投影",
    },
    {
        "name": "cnpgp.provider_registry",
        "role": "profile-scoped Named/Selected/Qualified/Active 與 provider qualification lock 投影",
    },
    {
        "name": "cnpgp.ad_vqa_pdqs",
        "role": "AD-VQA 七層責任分類、PDQS exact-set 與局域 structural guard；不冒充 formal/人類偏好",
    },
    {
        "name": "cnpgp.domain_guard",
        "role": "stdlib 結構閘門，驗 same-subject、60/15 exact-set、weights/floor/path/hash；formal 由 AES/PA 原權面",
    },
    {
        "name": "profiles.godot_hybrid_3d",
        "role": "首個 3D Selected_NOT_QUALIFIED profile；lock/qualification receipt 為 null 時 fail-closed",
    },
    {
        "name": "profiles.web_code_native",
        "role": "保留既有 Canvas/Edge/兩參考遊戲之 Profile C，不被迫遷移",
    },
]


NEW_DOMAIN_TERMS = [
    ("OIRP", "Owner Intent Reconstruction & Preservation；來源→原子→裁決→接受規格；AI 建議不得升為 Owner 明示。"),
    ("SBB", "Search Before Build；reuse-first acquisition decision 與 Named→Selected→Qualified→Active 技術狀態，PLANNED runtime。"),
    ("AD-VQA", "Art Direction & Visual Quality Assurance；L0 原意/參考到 L6 fresh review 的七層責任分類，不是七個 agent。"),
    ("PDQS", "Professional Demo Quality Specification；12 域 60 criteria + 15 Hard Gates 的 CNPGP 內部候選品質協議。"),
    ("AAF-CN", "Agent Asset Factory — Code-Native；recipe/seed/provider/rights/cache/atomic rebuild 與可追溯輸出的資產工廠契約。"),
    ("Painted Frontier", "CNPGP 原創固定視角手繪混合 3D profile；只取技術方向，不複製 DuneCrawl 資產、世界觀或 UI。"),
    ("Inked Myth", "CNPGP 原創高對比/動態骨架與 VFX 美術 profile；只取 Hades 類風格語法，不複製其表達。"),
    ("Windforge Expedition", "候選《風爐遠征》原創 E2E 施工樣本；本輪只完成 profile/藍圖/契約，不宣稱遊戲已實作或驗收。"),
    ("Provider Qualification", "實際 version/commit/digest/origin/license/schemaDigest/smoke/rollback/expiry/TTL 證據通過後方可 Qualified/Active。"),
    ("TEST_ENV_ONLY", "本地結構證據，不是 host attestation、J5、formal qualification、公開發布或人類偏好證據。"),
]


NEW_CONTRACTS = [
    {"name": "compatibility", "rule": "AES 0.6.0/r7 + Compiler 0.3.5 + FDE 0.1.1 + CKRS 0.5.1 為 r4 pin；舊 0.5.0/r6 僅 local legacy cohort，strict same-DB 未重跑前 CR-03 HOLD。"},
    {"name": "oirp", "rule": "每個文義原子需 source/hash/locator/quote/owner_role/status/supersedes；缺 source/role fail-closed，AI inferred 不得升為 explicit。"},
    {"name": "sbb_acquisition", "rule": "work package 需有效 acquisition decision ref；Named≠選定、Selected≠合格、Qualified≠已核准使用，缺 grant/lock 不得執行。"},
    {"name": "provider", "rule": "provider 狀態必綁 exact version/digest/origin/license/schemaDigest/smoke/rollback/expiry；zero hash、目錄字串與布林自簽拒絕。"},
    {"name": "ad_vqa_pdqs", "rule": "PDQS 60+15HG exact-set、same build/subject、權重 8/10/16/12/8/14/7/7/6/7/2/3、>=85 且域>=75/critical>=80、HG 全 PASS；缺/重複/stale/tamper/路徑逃逸拒絕。"},
    {"name": "lifecycle_mapping", "rule": "100 IDs 必須各有 EXISTS/NOT_APPLICABLE+reason/FAIL 處置；不可空白，設計覆蓋率不得充當 PASS。"},
    {"name": "release_separation", "rule": "AMBP 主用可施工 approval 與 CNPGP product release tag/publication/formal qualification 分離；v0.1.0 不可被改寫。"},
]


HOSTS = [
    {
        "host": "Codex native (this session)",
        "role": "Main canonical writer + 3 read-only subagents + local shell；無 protected attestation",
        "state": "LOCAL_RAW_NOT_ATTESTED",
    },
    {
        "host": "AES 0.6.0 / AMBP r7 local CLI",
        "role": "GoalBinding / PlanRevision / lane / grant / result / evidence 控制收據；M1 local limited",
        "state": "TEST_ENV_ONLY__NOT_HOST_ATTESTED",
    },
    {
        "host": "PA-ASES Blueprint Compiler 0.3.5 / FDE 0.1.1",
        "role": "真四 PACK AMBP 編譯、bundle validate 與 FDE Assure/Deliver 工具鏈",
        "state": "LOCAL_RELEASE_LOCK_READBACK",
    },
    {
        "host": "CKRS 0.5.1",
        "role": "OutcomeContract JIT 動態研究、exact lexical search、report audit 與 manifest",
        "state": "TREE_HASH_READBACK__EXACT_LEXICAL_ONLY",
    },
    {
        "host": "Microsoft Edge 159.0.4402.72 CDP (local)",
        "role": "既有兩款參考遊戲的真輸入/截圖/console 證據；非 3D/GPU/音訊認證",
        "state": "LOCAL_TESTED_CANDIDATE",
    },
    {
        "host": "Godot 4.x / Blender / GUT / glTF Validator / FFmpeg",
        "role": "Godot Hybrid 3D profile 候選 provider 與最小 smoke/rollback 對象",
        "state": "SELECTED_NOT_INSTALLED_NOT_QUALIFIED",
    },
    {
        "host": "GitHub shw097-team/CNPGP",
        "role": "既有 public repo；Owner 已授權 v0.1.0 發布歷史，本輪授權推送 AMBP r4 施工基線但不建立新 Release/tag",
        "state": "AUTHORIZED_DELIVERY__NO_NEW_PRODUCT_RELEASE",
    },
]


UPGRADE_DAG = [
    ("T-U00", "", "README.md,AMBP/archive,evidence/ambp-upgrade-r4", "baseline commit/tree/scans + r3 archive + source hashes; no missing HOLD"),
    ("T-U01", "T-U00", "contracts/cac,stack", "AES 0.6.0 versioned compatibility + provider registry hard gates"),
    ("T-U02", "T-U01", "AMBP,research/ambp-upgrade-r4", "R22-R32 + OIRP + real compiler bundle + CKRS audit"),
    ("T-U03", "T-U01,T-U02", "contracts/domain,stack", "SBB/acquisition/provider/PDQS schemas + deny-unqualified cases"),
    ("T-U04", "T-U03", "profiles/production,scripts", "Godot hybrid selected-not-qualified profile; no install/production claim"),
    ("T-U05", "T-U04", "src/cnpgp,games/original-demo", "Godot adapter + input/state/replay + graybox (future implementation)"),
    ("T-U06", "T-U04,T-U05", "generators,profiles", "3D AAF recipe/normals/rig/LOD/golden AD-VQA (future implementation)"),
    ("T-U07", "T-U05,T-U06", "games/original-demo", "Windforge vertical slice + content + save/tutorial/UX (future implementation)"),
    ("T-U08", "T-U07", "verification,evidence", "PDQS 60+15HG/GPU/audio/fresh review exact set (future implementation)"),
    ("T-U09", "T-U08", "dist,evidence,scripts", "reproducible export/install/rollback/SBOM/store kit (future implementation)"),
    ("T-U10", "T-U07,T-U08", "evidence/loops,contracts", "natural B2/B3 separation + unseen holdout + old games regression"),
    ("T-U11", "T-U09,T-U10", ".github,docs,verification", "protected required checks CR + final owner decision; never self-sign formal"),
]


MACHINE_SUMMARY = {
    "schema_version": 1,
    "kind": "CNPGP_AMBP_UPGRADE_MACHINE_SUMMARY",
    "blueprint": "CNPGP x AES Global Upgrade 2026.12.21-r4-AMBP",
    "decision": "APPROVED_FOR_CONSTRUCTION_BASELINE",
    "construction": "AMBP_UPGRADE_AND_REVERSIBLE_FUTURE_IMPLEMENTATION",
    "research_status": "LIMITED",
    "recommendation": "ADD_DOMAIN_ADAPTERS_NO_CORE_REWRITE",
    "base": {
        "cnpgp": "0.1.0",
        "cnpgp_ambp_previous": "2026.12.21-r3",
        "cnpgp_ambp_target": "2026.12.21-r4",
        "aes": "0.6.0",
        "aes_ambp": "2026.12.21-r7",
        "ckrs": "0.5.1",
        "compiler": "0.3.5",
        "fde": "0.1.1",
    },
    "authority": {
        "controller": "AES",
        "canonical_writer": "Main",
        "single_accountable_owner": "Main",
        "new_scheduler": False,
        "game_neutral": True,
        "amBp_main_primary_approved_for_construction": True,
        "formal_qualification": False,
        "public_release_authorized_for_new_version": False,
        "host_authenticity_verified": False,
        "pa_product_hold": True,
        "p8_runtime": "PLANNED",
        "sbb_runtime": "PLANNED_SHADOW_ONLY",
        "cee": "DESCRIPTIVE_ONLY",
        "owner_authority_note": "User explicitly promoted the repaired AMBP r4 to main-use executable construction baseline; this is not a new product release or formal qualification.",
    },
    "profiles": [
        {
            "id": "core",
            "state": "ACTIVE_SHARED_CONTROL",
            "note": "AES/CKRS/PA/Python/Git/JSON/pytest; no new runtime controller",
        },
        {
            "id": "web-code-native",
            "state": "PRESERVED_LOCAL_TESTED_CANDIDATE",
            "note": "existing Canvas/Edge/two games; no forced migration",
        },
        {
            "id": "godot-hybrid-3d",
            "state": "SELECTED_NOT_QUALIFIED",
            "note": "Godot+Blender+export templates+GLB/GUT/FFmpeg; lock=null, qualification=null",
        },
        {
            "id": "extended-on-demand",
            "state": "NAMED_ON_DEMAND",
            "note": "no bulk install; per-need SBB/rights/grant required",
        },
    ],
    "selected_candidates": [
        "Godot editor",
        "Godot matching export templates",
        "Blender",
        "Godogen selected Skills",
        "Godot Agent Kit",
        "GUT",
        "FFmpeg",
        "glTF Validator",
        "Pillow",
        "Trimesh",
    ],
    "mandatory_shared": [
        "AES 0.6.0",
        "CKRS 0.5.1",
        "PA-ASES Compiler 0.3.5",
        "FDE Stack 0.1.1",
        "Python 3.11+",
        "Git",
        "existing JSON Schema/pytest",
    ],
    "artifact_gates": [f"G{i:02d}" for i in range(10)],
    "quality_hard_gates": [f"HG{i:02d}" for i in range(1, 16)],
    "upgrade_tests": [f"U-T{i:02d}" for i in range(1, 34)],
        "open_cr": [f"CR-{i:02d}" for i in range(1, 26)],
    "proof_status": "AMBP_STRUCTURAL_VERIFIED_LOCAL__TARGET_IMPLEMENTATION_NOT_RUN",
    "required_case_counts": {
        "lifecycle": 100,
        "pdqs": 60,
        "hard_gates": 15,
        "upgrade_regression": 33,
        "oird_owner_prompts": 8,
    },
    "caps": {
        "max_delivery_rounds": 3,
        "max_same_root_cause_strategies": 2,
        "max_engineering_loop_iterations": 5,
        "max_active_children": 3,
    },
    "pdqs_candidate": {
        "overall_min": 85,
        "domain_min": 75,
        "critical_min": 80,
        "critical_domains": ["Q02", "Q03", "Q04", "Q06"],
        "requires_all_applicable_hard_gates": True,
        "no_human_preference_claim": True,
        "not_valve_official": True,
    },
    "truthfulness_constraints": {
        "tool_list_is_not_installation": True,
        "selected_is_not_qualified": True,
        "amPP_approval_is_not_product_release": True,
        "scaffold_tests_are_not_game_pdqs": True,
        "runtime_claims_require_same_build_evidence": True,
    },
    "source_refs": [
        "U",
        "N1",
        "N2",
        "N3",
        "N4",
        "N5",
        "G1",
        "G2",
        "G4",
        "G5",
        "G6",
        "G7",
        "G8",
        "G10",
        "W1",
        "W2",
        "W3",
        "W11",
    ],
}


CHANGE_PLAN_HEADER = ["path", "change_type", "reason", "task", "gate", "source"]
CHANGE_PLAN_ROWS = [
    ["AMBP/sources.json", "REVISE", "R22-R32/OIRP/source trace; compiler input", "T-U02", "G01", "G4/N1"],
    ["AMBP/bundle/", "GENERATE_ONLY", "true PA Compiler output; no hand edits", "T-U02", "G01", "G13"],
    ["AMBP/archive/", "PRESERVE_LKG", "r3 sources and bundle immutable rollback", "T-U00", "G01", "G3"],
    ["AMBP/upgrade/", "ADD_EXTRACTION", "100 lifecycle + 60 PDQS + 15 HG + 33 U-T + provider matrix", "T-U02", "G01/G07", "N1/N2"],
    ["contracts/cac/collaboration.json", "ADDITIVE_MIGRATION", "AES 0.6.0/r7 versioned compatibility; strict same-DB HOLD", "T-U01", "G00", "G6/G8"],
    ["stack/toolchain.lock.json", "VERSIONED_UPDATE", "actual local digests/origin/rights/qualification fields; no zero hash", "T-U01", "G00/G09", "G7/N2"],
    ["stack/provider-registry.json", "ADD_PROJECTION", "Named/Selected/Qualified/Active per named provider", "T-U03", "G00/G02", "G7/N2"],
    ["contracts/domain/", "ADDITIVE", "work package/acquisition/provider/AD-VQA/PDQS schema projections", "T-U02/T-U03", "G01/G02", "G4/N1"],
    ["profiles/production/godot-hybrid-3d.json", "ADD_CANDIDATE", "selected-not-qualified; null lock must hold", "T-U04", "G02", "N1/W7"],
    ["profiles/toolchain-profiles.json", "ADD_PROJECTION", "four profiles without second runtime", "T-U04", "G00", "N1"],
    ["scripts/cnpgp_domain_guard.py", "ADD_CANDIDATE", "stdlib auxiliary exact-domain guard; structural only", "T-U08", "G07", "N1"],
    ["skills/cnpgp-*/SKILL.md", "EXTEND_FUTURE", "minimal domain projections of the eight existing skills", "T-U02-T-U10", "G01-G08", "G1/N1"],
    ["src/cnpgp/adapters/", "IMPLEMENT_FUTURE", "provider call only under qualified lock + AES grant", "T-U04/T-U05", "G00/G03", "G4/G6"],
    ["generators/", "IMPLEMENT_FUTURE", "3D AAF GLB/UV/rig/LOD/collision recipes + provenance", "T-U06", "G02", "N1"],
    ["games/original-demo/", "IMPLEMENT_FUTURE", "Windforge vertical slice; do not alter two old games", "T-U07", "G04/G06", "N1"],
    ["verification/", "EXTEND_FUTURE", "PDQS/HG/GPU/audio/fresh reviewer exact set", "T-U08", "G07", "G5/N1"],
    ["evidence/ambp-upgrade-r4/", "APPEND_ONLY", "baseline/compile/CKRS/AES/AES receipts and failures", "T-U00-T-U02", "G07/G09", "G4"],
    ["dist/", "DEFER_NEW_VERSION", "no new product release; v0.1.0 assets immutable", "T-U09", "G09", "G4"],
    [".github/workflows/", "PROPOSED_ONLY", "candidate CI; protected required check via separate CR", "T-U11", "G07/G09", "G2/W13"],
    ["AES repo", "NO_DIRECT_CHANGE", "handoff B5/P8/CI CRs to AES authority", "T-U01", "G00", "G2/G10"],
    ["games/spectrum-harbor;games/neon-tactics", "PRESERVE_REGRESS", "no forced conversion", "T-U00", "G04", "G1/G5"],
]


CHECKRUN_ROWS = [
    ["cnpgp-g00-admission", "AES protected verifier", "BLOCKED_FORMAL", "local explicitly TEST_ENV_ONLY"],
    ["cnpgp-g01-intent-ambp", "PA compiler + independent Assure", "LOCAL_STRUCTURAL_ONLY", "HOLD missing source/formal independent closure"],
    ["cnpgp-g02-assets-provider", "CNPGP evidence + Assure", "NOT_RUN", "graybox only; no production"],
    ["cnpgp-g03-observatory", "native runtime telemetry + Assure", "NOT_RUN", "headless only LIMITED"],
    ["cnpgp-g04-runtime", "game runtime tests + Assure", "PRESERVED_LOCAL_REFERENCE", "fix game then rerun"],
    ["cnpgp-g05-ad-vqa-pdqs", "fresh domain reviewer + Assure", "NOT_RUN", "HOLD visual/perf"],
    ["cnpgp-g06-player-journey", "independent physical-input driver + Assure", "PRESERVED_LOCAL_WEB_ONLY", "no journey no pass"],
    ["cnpgp-g07-exact-assure", "PA Assure + AES", "BLOCKED_FORMAL", "structural only"],
    ["cnpgp-g08-evolution", "CNPGP RCA + independent holdout + AES", "LOCAL_SELF_HARDENING_ONLY", "MISSION_LOCAL/NOT_OBSERVED"],
    ["cnpgp-g09-delivery", "PA Deliver + protected signer + Owner", "BLOCKED_FORMAL", "private/local package only"],
    ["cnpgp-candidate-local", "GitHub read-only candidate workflow", "NOT_RUN", "candidate only not required"],
    ["cnpgp-formal-readiness", "protected checks aggregate + Owner", "BLOCKED_FORMAL", "deliberately fail closed"],
]


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def write_tsv(path: Path, header: list[str], rows: list[list[str]]) -> None:
    lines = ["\t".join(header)]
    for row in rows:
        if len(row) != len(header):
            raise ValueError(f"{path.name}: bad row width {len(row)} != {len(header)}")
        lines.append("\t".join(str(cell).replace("\t", " ").strip() for cell in row))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def assert_quotes() -> None:
    discussion = (SOURCE_DIR / UPGRADE_DISCUSSION).read_text(encoding="utf-8").splitlines()
    for prompt in OWNER_PROMPTS:
        start, end = prompt["lines"]
        segment = "\n".join(discussion[start - 1 : end])
        if prompt["quote"] not in segment:
            raise ValueError(
                f"{prompt['turn_id']}: verbatim quote not found at L{start}-L{end}"
            )
    blueprint_text = (SOURCE_DIR / UPGRADE_BLUEPRINT).read_text(encoding="utf-8")
    for atom in OIRP_ATOMS:
        if atom["source_id"] == UPGRADE_DISCUSSION:
            start, end = next(
                p["lines"] for p in OWNER_PROMPTS if p["quote"] == atom["quote"]
            )
            segment = "\n".join(discussion[start - 1 : end])
        elif atom["source_id"] == UPGRADE_BLUEPRINT:
            segment = blueprint_text
        else:
            segment = atom["quote"]
        if atom["quote"] not in segment:
            raise ValueError(f"{atom['id']}: quote not found in {atom['source_id']}")


def build_sources(base: dict) -> dict:
    # Preserve all r1-r3 turns, requirements and contracts; append r4 additions.
    turns = list(base.get("turns", []))
    seen_turns = {turn.get("id") for turn in turns}
    for turn in NEW_TURNS:
        if turn["id"] not in seen_turns:
            turns.append(turn)
            seen_turns.add(turn["id"])

    requirements = list(base.get("requirements", []))
    seen_reqs = {req["id"] for req in requirements}
    for req in REQUIREMENTS:
        if req["id"] not in seen_reqs:
            requirements.append(req)
            seen_reqs.add(req["id"])

    attachments = list(base.get("attachments", []))
    seen_atts = {att["id"] for att in attachments}
    for att_id, name in [
        ("SRC-UPGRADE-BLUEPRINT", UPGRADE_BLUEPRINT),
        ("SRC-UPGRADE-DISCUSSION", UPGRADE_DISCUSSION),
        ("SRC-TOOL-DISCUSSION", TOOL_DISCUSSION),
    ]:
        path = SOURCE_DIR / name
        if not path.is_file():
            raise FileNotFoundError(path)
        if att_id not in seen_atts:
            attachments.append(
                {
                    "id": att_id,
                    "name": name,
                    "bytes": path.stat().st_size,
                    "sha256": sha256_file(path),
                }
            )
            seen_atts.add(att_id)

    domain_terms = list(base.get("domain_terms", []))
    seen_terms = {term["term"] for term in domain_terms}
    for term, meaning in NEW_DOMAIN_TERMS:
        if term not in seen_terms:
            domain_terms.append({"term": term, "meaning": meaning})
            seen_terms.add(term)

    components = list(base.get("components", []))
    seen_components = {comp["name"] for comp in components}
    for comp in NEW_COMPONENTS:
        if comp["name"] not in seen_components:
            components.append(comp)
            seen_components.add(comp["name"])

    contracts = list(base.get("contracts", []))
    seen_contracts = {contract["name"] for contract in contracts}
    for contract in NEW_CONTRACTS:
        if contract["name"] not in seen_contracts:
            contracts.append(contract)
            seen_contracts.add(contract["name"])

    non_goals = list(base.get("non_goals", []))
    for item in NEW_NON_GOALS:
        if item not in non_goals:
            non_goals.append(item)

    acceptance_cases = list(base.get("acceptance_cases", []))
    seen_cases = {case["id"] for case in acceptance_cases}
    upgrade_case_rows = (UPGRADE / "upgrade-cases.tsv").read_text(encoding="utf-8").splitlines()[1:]
    for row in upgrade_case_rows:
        case_id, test, expected, _, _ = row.split("\t")
        if case_id not in seen_cases:
            acceptance_cases.append(
                {
                    "id": case_id,
                    "expected": f"{test} — {expected}",
                }
            )
            seen_cases.add(case_id)

    dag = list(base.get("dag", []))
    seen_tasks = {task["task_id"] for task in dag}
    for task_id, depends_on, scope, expected in UPGRADE_DAG:
        if task_id not in seen_tasks:
            dag.append(
                {
                    "task_id": task_id,
                    "depends_on": depends_on,
                    "write_scope": scope,
                    "expected": expected,
                }
            )
            seen_tasks.add(task_id)

    new_sources = dict(base)
    new_sources.update(
        {
            "revision": "2026.12.21-r4",
            "base_ref": "AMBP/bundle@2026.12.21-r3#0432c2dbf1f8e30d9cfcf75d1792d04257a5c2e3fcd40f61dfc861e8fa66cddd",
            "target_ref": "refs/heads/main",
            "acceptance_ref": "AMBP/acceptance/cases.tsv",
            "scope_ref": "scope:cnpgp-global-upgrade-construction-baseline",
            "turns": turns,
            "attachments": attachments,
            "requirements": requirements,
            "domain_terms": domain_terms,
            "components": components,
            "contracts": contracts,
            "hosts": HOSTS,
            "acceptance_cases": acceptance_cases,
            "non_goals": non_goals,
            "dag": dag,
        }
    )
    return new_sources


def build_oirp(sources: dict) -> None:
    (AMBP / "OIRP-ATOMS.jsonl").write_text(
        "\n".join(json.dumps(atom, ensure_ascii=False, sort_keys=True) for atom in OIRP_ATOMS)
        + "\n",
        encoding="utf-8",
        newline="\n",
    )
    source_files = sorted(
        path for path in SOURCE_DIR.glob("*.md")
    )
    coverage = {
        "schema_version": 1,
        "kind": "OIRP_COVERAGE",
        "scope_ref": sources["scope_ref"],
        "revision": "2026.12.21-r4",
        "source_inventory": [
            {
                "name": path.name,
                "bytes": path.stat().st_size,
                "sha256": sha256_file(path),
            }
            for path in source_files
        ],
        "counts": {
            "authorized_source_files": len(source_files),
            "direct_owner_prompt_sections": len(OWNER_PROMPTS),
            "atoms_total": len(OIRP_ATOMS),
            "explicit": sum(1 for atom in OIRP_ATOMS if atom["owner_role"] == "explicit"),
            "inferred": sum(1 for atom in OIRP_ATOMS if atom["owner_role"] == "inferred"),
            "conflict": sum(1 for atom in OIRP_ATOMS if atom["owner_role"] == "conflict"),
            "rejected": sum(1 for atom in OIRP_ATOMS if atom["owner_role"] == "rejected"),
            "missing": 0,
        },
        "owner_roles_are_not_upgraded": True,
        "requirements_covered": [row[0] for row in COVERAGE_ROWS],
        "requirements_without_atom": [],
        "atoms_without_requirement": [
            atom["id"] for atom in OIRP_ATOMS if not atom.get("mapped_requirements")
        ],
        "source_to_atom_to_requirement_closure": "STRUCTURAL_CLOSED_FOR_R22-R32",
        "formal_semantic_closure": False,
        "adoption_authority": "current user explicit directive 2026-12-21 + main blueprint as primary reference; historical Owner prompts remain prompts/questions and are not individually promoted to adopted decisions",
        "direct_prompt_questions_not_ratified": [
            "OWNER-PROMPT-01",
            "OWNER-PROMPT-03",
            "OWNER-PROMPT-05",
            "OWNER-PROMPT-07",
        ],
        "unresolved_cr": [f"CR-{i:02d}" for i in range(1, 26)],
        "limitations": [
            "Direct Owner prompts are quoted from the authorized discussion file; assistant research is support only.",
            "Main-blueprint synthesized findings remain owner_role=inferred and are not promoted to Owner explicit.",
            "Historical N3-N5 original bytes are not re-audited here; their inherited CRs remain open.",
            "Coverage is structural reverse-trace for R22-R32, not independent semantic verification.",
        ],
    }
    write_json(AMBP / "OIRP-COVERAGE.json", coverage)
    cr_lines = [
        "# OIRP Open Conflicts / CR Register（AMBP r4）",
        "",
        "本表保留主藍圖 CR-01..CR-21，並追加 OIRP/工具鏈審查發現的 CR-22..CR-25；本輪不關閉任何需要外部權面或實測的項目。",
        "",
        "| CR | 狀態 | AMBP r4 處置 / 限制 |",
        "|---|---|---|",
    ]
    cr_note = {
        "CR-01": "歷史原始手稿 bytes 未齊；保留來源候選與 CR，不宣稱 100% 語義完備。",
        "CR-02": "r4 已採用實際 AES 0.6.0/r7、Compiler 0.3.5、FDE 0.1.1、CKRS 0.5.1；正式獨立身份仍待權面。",
        "CR-03": "GOAL_KEY_CONFLICT strict same-DB 需另案重跑；本次以 local control receipts，HOLD。",
        "CR-04": "OIRP/AIKD/SBB/CEE/RCA/CI P8 runtime 仍 PLANNED；只做 Stage0/1 投影。",
        "CR-05": "host_authenticity_verified=false、PA J5 pending；全部 local TEST_ENV_ONLY。",
        "CR-06": "provider 未下載/未 smoke；Godot/Blender 等為 Selected/Named，非 Qualified/Active。",
        "CR-07": "external web direct U1/雙獨立證據未取得；外部 claim 只作 SUPPORT。",
        "CR-08": "參考遊戲內部技術/權利未確認；只用公開方法與原創表達。",
        "CR-09": "3D rig/LOD/camera/tick/GPU/audio 未實測；Windforge 未實作。",
        "CR-10": "PDQS/AD-VQA 閾值未經獨立校準；不得宣稱正式品質或人類偏好。",
        "CR-11": "自然 game DOGFOOD 與 unseen-game holdout 未取得；GLOBAL HOLD。",
        "CR-12": "license pending；不可宣稱 OSS 或再授權。",
        "CR-13": "protected CI/required check/signing 無 host 證據；checkrun 只投影。",
        "CR-14": "Steam AppID/depot/帳號/審查未取得；只可 private/store kit。",
        "CR-15": "完整 repo tree/source freeze 以本輪 git commit 讀回為準；未取得前不稱 formal。",
        "CR-16": "舊 release 授權與本輪 AMBP 施工授權分離；v0.1.0 tag/release 不改寫。",
        "CR-17": "budget/hardware/token/cost 無 host telemetry；缺值 null，不作優越性宣稱。",
        "CR-18": "N3-N5 原文 bytes 未重審；只繼承定位指標。",
        "CR-19": "CKRS QMD exact lexical only；無 QMD model/真正 independent reviewer。",
        "CR-20": "藍圖 code/workflow 為候選，已局部套用的是 stdlib guard/structure checks，非 formal。",
        "CR-21": "任何安裝/付費/第三方權利/公開發布仍需另行授權；本輪未執行。",
        "CR-22": "SBB 粒度：歷史 Owner 要求『每次美術資產多輪研究』；主藍圖改為 asset family/variant 共享 decision 與 R0–R3 深度。r4 依本次委託採主藍圖作施工投影，但正式 SBB enforcement 前需 Owner 明確確認。",
        "CR-23": "歷史 Owner 段落含研究問句（P01/P03/P05/P07）；不得把 AI Response 或主藍圖 finding 冒充該回合 Owner 明示。r4 的採納權威是本次明示委託＋主藍圖主參考，原問句原樣保留。",
        "CR-24": "R31 與既有 R06/R08/R18/R21 高度重疊；r4 明定 R31 只作整合延伸（unseen-game holdout/natural classification），不新增重複 gate、oracle 或第二 scheduler。",
        "CR-25": "工具矩陣 priority/scope/alias 漂移：§5.6 與附錄 B 對 Godot/Blender、GameFactory-3A、LimboAI、Godogen、Node/Edge 等 P0–P2 與範圍不一致；r4 保留完整具名列與 appendix B 最小狀態、全部 NOT_QUALIFIED，後續 SBB/CR 必須正規化/裁決，不可直接導入。",
    }
    for i in range(1, 26):
        cr_id = f"CR-{i:02d}"
        cr_lines.append(f"| {cr_id} | OPEN / HOLD | {cr_note[cr_id]} |")
    (AMBP / "OIRP-CR-OPEN.md").write_text(
        "\n".join(cr_lines) + "\n", encoding="utf-8", newline="\n"
    )


def build_machine_files() -> None:
    write_tsv(AMBP / "upgrade" / "requirement-coverage.tsv", [
        "req_id",
        "accountable_owner",
        "gate",
        "atom_ids",
        "lifecycle_ids",
        "pdqs_domains",
        "case_ids",
        "implementation_surface",
        "current_status",
    ], COVERAGE_ROWS)
    write_json(AMBP / "machine" / "machine_summary.json", MACHINE_SUMMARY)
    write_tsv(AMBP / "machine" / "change_plan.tsv", CHANGE_PLAN_HEADER, CHANGE_PLAN_ROWS)
    write_tsv(
        AMBP / "machine" / "checkrun_contract.tsv",
        ["required_check", "report_owner", "current_status", "degrade_strategy"],
        CHECKRUN_ROWS,
    )


def build_provider_registry() -> None:
    lines = (UPGRADE / "provider-matrix.tsv").read_text(encoding="utf-8").splitlines()
    header = lines[0].split("\t")
    index = {name: pos for pos, name in enumerate(header)}
    providers = {}
    for line in lines[1:]:
        cells = line.split("\t")
        name = cells[index["tool"]].strip()
        if not name:
            continue
        key = re.sub(r"[^a-z0-9]+", "-", name.casefold()).strip("-") or "unnamed"
        # Keep the first (B1) authoritative disposition; legacy/supplement rows
        # only add provenance rather than silently upgrading a state.
        if key not in providers:
            providers[key] = {
                "provider_id": key,
                "display_name": name,
                "layer": cells[index["layer"]],
                "section": cells[index["section"]],
                "disposition": cells[index["disposition"]],
                "minimum_state": cells[index["minimum_state"]],
                "qualification_status": "NOT_QUALIFIED",
                "profile_hint": cells[index["profile_hint"]],
                "source_locator": cells[index["source_locator"]],
                "version": None,
                "digest": None,
                "origin": None,
                "license": None,
                "schema_digest": None,
                "smoke_receipt_ref": None,
                "rollback_ref": None,
                "expires_at": None,
                "active_allowed": False,
                "evidence_refs": [],
            }
        providers[key]["evidence_refs"].append(cells[index["source_locator"]])

    registry = {
        "schema_version": 1,
        "kind": "CNPGP_PROVIDER_REGISTRY_PROJECTION",
        "status": "NAMED_SELECTED_ONLY__NO_NEW_PROVIDER_QUALIFIED",
        "source_matrix": "AMBP/upgrade/provider-matrix.tsv",
        "counts": {
            "unique_provider_names": len(providers),
            "qualified": 0,
            "active_new": 0,
            "selected": sum(1 for p in providers.values() if p["minimum_state"] == "Selected"),
            "named": sum(1 for p in providers.values() if p["minimum_state"] == "Named"),
        },
        "state_definition": {
            "Named": "mentioned/reference only; no acquisition or execution",
            "Selected": "candidate for a specific capability/profile; no install or smoke claim",
            "Qualified": "hard gates passed with exact version/digest/license/smoke/rollback/TTL",
            "Active": "qualified + scoped AES/PA grant; absent here",
        },
        "hard_gates": [
            "rights_and_license_known",
            "exact_version_commit_or_bytes",
            "content_digest_nonzero",
            "scope_and_profile_fit",
            "security_and_compatibility",
            "actual_smoke_positive_and_negative",
            "rollback_and_LKG",
            "expiry_or_TTL_review",
            "AES_or_PA_grant",
        ],
        "qualification_rule": "Any missing hard gate or any null required field => NOT_QUALIFIED / HOLD.",
        "providers": sorted(providers.values(), key=lambda item: item["provider_id"]),
        "local_runtime_overlay": [
            {
                "provider_id": "cnpgp-local-engine",
                "state": "LOCAL_TESTED_CANDIDATE",
                "formal_active": False,
                "source": "stack/toolchain.lock.json",
            },
            {
                "provider_id": "edge-cdp-local",
                "state": "LOCAL_TESTED_CANDIDATE",
                "formal_active": False,
                "source": "stack/toolchain.lock.json",
            },
        ],
        "limitations": [
            "Projection from the authorized blueprint; it is not installation evidence.",
            "All version/digest/license/smoke fields remain null until a separate authorized acquisition work package fills receipts.",
            "Godot/Blender profile remains SELECTED_NOT_QUALIFIED.",
        ],
    }
    write_json(ROOT / "stack" / "provider-registry.json", registry)


def build_cases_ledger() -> None:
    ledger = AMBP / "acceptance" / "cases.tsv"
    if not ledger.is_file():
        raise FileNotFoundError(ledger)
    lines = ledger.read_text(encoding="utf-8").splitlines()
    header = lines[0].split("\t")
    if "r4_disposition" not in header:
        migrated = ["\t".join(header + ["r4_disposition"])]
        for line in lines[1:]:
            if not line.strip():
                continue
            case_id = line.split("\t")[0]
            disposition = (
                "LEGACY_ONLY_NOT_R4_BASELINE"
                if case_id.startswith("CNPGP-AC-")
                else "NOT_RUN"
            )
            migrated.append(line + "\t" + disposition)
        lines = migrated
    existing = {line.split("\t")[0] for line in lines[1:] if line.strip()}
    upgrade_lines = (UPGRADE / "upgrade-cases.tsv").read_text(encoding="utf-8").splitlines()[1:]
    for line in upgrade_lines:
        case_id, test, expected, _, _ = line.split("\t")
        if case_id in existing:
            continue
        # Start as NOT_RUN; the verification/acceptance step can only assign a
        # scoped local disposition with an actual evidence reference.
        lines.append(
            f"{case_id}\tNOT_RUN\tAMBP-R4-UPGRADE\t{test}\tAMBP/upgrade/upgrade-cases.tsv\tNOT_RUN"
        )
        existing.add(case_id)
    ledger.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def build_source_manifest() -> None:
    manifest = {
        "schema_version": 1,
        "kind": "AMBP_R4_SOURCE_MANIFEST",
        "authorized_corpus": [
            {
                "path": path.relative_to(ROOT).as_posix(),
                "bytes": path.stat().st_size,
                "sha256": sha256_file(path),
                "role": "authorized_source_bytes",
            }
            for path in sorted(SOURCE_DIR.glob("*.md"))
        ],
        "primary_references": [
            {
                "path": f"source/{UPGRADE_BLUEPRINT}",
                "sha256": sha256_file(SOURCE_DIR / UPGRADE_BLUEPRINT),
                "role": "primary_upgrade_blueprint",
            },
            {
                "path": f"source/{UPGRADE_DISCUSSION}",
                "sha256": sha256_file(SOURCE_DIR / UPGRADE_DISCUSSION),
                "role": "owner_prompt_and_research_corpus",
            },
            {
                "path": f"source/{TOOL_DISCUSSION}",
                "sha256": sha256_file(SOURCE_DIR / TOOL_DISCUSSION),
                "role": "legacy_tool_matrix_support",
            },
        ],
        "missing_original_bytes": [
            "M1 original CNPGP hand-written blueprint",
            "M2 prior SRC-MAIN/SRC-TALK/SRC-DISCUSS original bytes",
            "M3 N3-N5 historical ZIP/raw receipts",
        ],
        "truth": "Missing sources remain MISSING; no inferred content is substituted.",
    }
    write_json(UPGRADE / "source-manifest.json", manifest)


def main() -> int:
    assert_quotes()
    base = read_json(BASE_SOURCES)
    sources = build_sources(base)
    write_json(AMBP / "sources.json", sources)
    build_oirp(sources)
    build_machine_files()
    build_provider_registry()
    build_cases_ledger()
    build_source_manifest()
    print(
        json.dumps(
            {
                "ok": True,
                "revision": sources["revision"],
                "requirements": len(sources["requirements"]),
                "turns": len(sources["turns"]),
                "attachments": len(sources["attachments"]),
                "acceptance_cases": len(sources["acceptance_cases"]),
                "dag": len(sources["dag"]),
                "oirp_atoms": len(OIRP_ATOMS),
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
