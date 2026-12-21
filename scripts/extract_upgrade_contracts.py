#!/usr/bin/env python3
"""Extract machine-readable upgrade obligations from the authorized blueprint.

This script is a deterministic projection of the Markdown source.  It never
upgrades a proposal to an executed result: every extracted requirement starts
as PENDING / NOT_RUN and the owning acceptance ledger decides its disposition.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
BLUEPRINT = ROOT / "source" / "CNPGP x AES_全域升級藍圖.md"
OUT = ROOT / "AMBP" / "upgrade"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def write_tsv(name: str, header: list[str], rows: list[list[str]]) -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    lines = ["\t".join(header)]
    for row in rows:
        if len(row) != len(header):
            raise ValueError(f"{name}: row width {len(row)} != {len(header)}")
        lines.append("\t".join(cell.replace("\t", " ").strip() for cell in row))
    (OUT / name).write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return len(rows)


def parse_lifecycle(lines: list[str]) -> list[list[str]]:
    start = next(i for i, line in enumerate(lines) if line.startswith("## 附錄 A"))
    end = next(i for i, line in enumerate(lines) if line.startswith("## 附錄 B"))
    rows: list[list[str]] = []
    domain_id = domain = gate = ""
    row_re = re.compile(
        r"^\|\s*(\d{3})\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|$"
    )
    head_re = re.compile(r"^###\s+(D\d+)｜(.+?)\s+—\s+(.+?)\s*$")
    for line in lines[start:end]:
        head = head_re.match(line.strip())
        if head:
            domain_id, domain, gate = head.groups()
            continue
        match = row_re.match(line.strip())
        if not match:
            continue
        number, item, artifact, trace = match.groups()
        source_ref, _, status = trace.partition(" / ")
        rows.append(
            [
                number,
                domain_id,
                domain,
                gate,
                item,
                artifact,
                source_ref.strip(),
                status.strip() or "PENDING",
                "PENDING_IMPLEMENTATION",
            ]
        )
    if [row[0] for row in rows] != [f"{i:03d}" for i in range(1, 101)]:
        raise ValueError("lifecycle extraction is not exactly 001..100")
    return rows


def parse_pdqs(lines: list[str]) -> tuple[list[list[str]], list[list[str]]]:
    start = next(i for i, line in enumerate(lines) if line.startswith("## 附錄 C"))
    hg_start = next(
        i for i, line in enumerate(lines) if line.startswith("### Mandatory Hard Gates")
    )
    end = next(i for i, line in enumerate(lines) if line.startswith("## 附錄 D"))
    domain = ""
    domain_re = re.compile(r"^###\s+(Q\d+)\s+—\s+(.+?)\s*$")
    row_re = re.compile(r"^\|\s*(Q\d+\.\d)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|$")
    hg_re = re.compile(r"^\|\s*(HG\d+)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|$")
    criteria: list[list[str]] = []
    gates: list[list[str]] = []
    for line in lines[start:hg_start]:
        head = domain_re.match(line.strip())
        if head:
            domain = head.group(1)
            continue
        match = row_re.match(line.strip())
        if not match:
            continue
        case_id, requirement, source = match.groups()
        # Keep the source locator and status separate; the blueprint marks all
        # rows NOT_RUN and this projection does not change that claim ceiling.
        source_ref, _, status = source.partition("/")
        criteria.append(
            [case_id, domain, requirement, source_ref.strip(), status.strip() or "NOT_RUN", "NOT_RUN"]
        )
    for line in lines[hg_start:end]:
        match = hg_re.match(line.strip())
        if not match:
            continue
        gate_id, rule, source = match.groups()
        source_ref, _, status = source.partition("/")
        gates.append([gate_id, rule, source_ref.strip(), status.strip() or "NOT_RUN", "NOT_RUN"])
    if [row[0] for row in criteria] != [
        f"Q{domain:02d}.{index}"
        for domain in range(1, 13)
        for index in range(1, 6)
    ]:
        raise ValueError("PDQS extraction is not exactly Q01.1..Q12.5")
    if [row[0] for row in gates] != [f"HG{i:02d}" for i in range(1, 16)]:
        raise ValueError("hard-gate extraction is not exactly HG01..HG15")
    return criteria, gates


def parse_upgrade_cases(lines: list[str]) -> list[list[str]]:
    header_index = next(
        i for i, line in enumerate(lines) if line.startswith("| Regression ID |")
    )
    row_re = re.compile(r"^\|\s*(U-T\d{2})\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|$")
    rows: list[list[str]] = []
    for line in lines[header_index + 2 :]:
        if not line.strip():
            if rows:
                break
            continue
        if line.startswith("#"):
            break
        match = row_re.match(line.strip())
        if not match:
            continue
        case_id, test, expected = match.groups()
        rows.append([case_id, test, expected, "NOT_RUN", "NOT_RUN"])
    if [row[0] for row in rows] != [f"U-T{i:02d}" for i in range(1, 34)]:
        raise ValueError("upgrade case extraction is not exactly U-T01..U-T33")
    return rows


def disposition_to_state(disposition: str) -> str:
    upper = disposition.upper()
    if "SELECT" in upper:
        return "Selected"
    return "Named"


def profile_hint(section: str, disposition: str) -> str:
    upper = disposition.upper()
    if "WEB PROFILE" in upper:
        return "web-code-native"
    if section.startswith("5.3") or section.startswith("5.4") or section.startswith("5.5"):
        return "godot-hybrid-3d"
    if section.startswith("5.1") or section.startswith("5.15"):
        return "core"
    return "extended-on-demand"


def normalize_tool_name(value: str) -> str:
    """Turn Markdown link cells into stable provider display names.

    The blueprint uses ``[github.com](https://github.com/org/repo)`` for many
    tools.  Keeping only the repeated link text would collapse distinct tools
    or leak long tracking URLs into machine contracts.
    """
    match = re.match(r"^\[(.+?)\]\((.+?)\)$", value.strip())
    if not match:
        return value.strip()
    text, raw_url = match.groups()
    url = raw_url.split("?", 1)[0].rstrip("/")
    parsed = urlparse(url)
    host = parsed.netloc.lower()
    parts = [part for part in parsed.path.split("/") if part]
    if host.endswith("github.com") and len(parts) >= 2:
        return parts[-1].removesuffix(".git")
    if text.strip().lower() in {"github.com", host, host.removeprefix("www.")}:
        return host.removeprefix("www.") or text.strip()
    return text.strip()


def parse_providers(
    lines: list[str],
) -> tuple[list[list[str]], list[list[str]], list[list[str]], list[list[str]]]:
    start = next(i for i, line in enumerate(lines) if line.startswith("## 附錄 B"))
    b2 = next(i for i, line in enumerate(lines) if line.startswith("### B.2"))
    b3 = next(i for i, line in enumerate(lines) if line.startswith("### B.3"))
    end = next(i for i, line in enumerate(lines) if line.startswith("## 附錄 C"))
    section = ""
    current: list[list[str]] = []
    legacy: list[list[str]] = []
    supplemental: list[list[str]] = []
    heading_re = re.compile(r"^###\s+([0-9]+\.[0-9]+)\s+(.+?)\s*$")
    row5_re = re.compile(
        r"^\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|$"
    )
    for line in lines[start:b2]:
        head = heading_re.match(line.strip())
        if head:
            section = f"{head.group(1)} {head.group(2)}"
            continue
        match = row5_re.match(line.strip())
        if not match:
            continue
        tool, purpose, old_priority, disposition, locator = match.groups()
        if tool in ("工具／技術", "工具/技術") or set(tool) <= {"-", ":"}:
            continue
        tool = normalize_tool_name(tool)
        current.append(
            [
                "B1",
                section,
                tool,
                purpose,
                old_priority,
                disposition,
                locator,
                disposition_to_state(disposition),
                "NOT_QUALIFIED",
                profile_hint(section, disposition),
                "true" if "SELECT" in disposition.upper() else "false",
            ]
        )
    for line in lines[b2:b3]:
        match = row5_re.match(line.strip())
        if not match:
            continue
        tool, old_priority, old_integration, disposition, locator = match.groups()
        if tool == "舊工具" or set(tool) <= {"-", ":"}:
            continue
        tool = normalize_tool_name(tool)
        legacy.append(
            [
                "B2_LEGACY",
                "B.2 legacy matrix",
                tool,
                old_integration,
                old_priority,
                disposition,
                locator,
                disposition_to_state(disposition),
                "NOT_QUALIFIED",
                profile_hint("", disposition),
                "true" if "SELECT" in disposition.upper() else "false",
            ]
        )
    # B.3 uses a four-column table whose tool cell can contain several names.
    row4_re = re.compile(r"^\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|$")
    for line in lines[b3:end]:
        match = row4_re.match(line.strip())
        if not match:
            continue
        family, tools, disposition, source = match.groups()
        if family == "族群" or set(family) <= {"-", ":"}:
            continue
        for tool in re.split(r"[、,，]", tools):
            tool = normalize_tool_name(tool)
            if not tool:
                continue
            supplemental.append(
                [
                    "B3_SHARED_SUPPLEMENT",
                    family,
                    tool,
                    "shared/research/art/supply supplement",
                    "-",
                    disposition,
                    source,
                    disposition_to_state(disposition),
                    "NOT_QUALIFIED",
                    "extended-on-demand",
                    "false",
                ]
            )
    return current, legacy, supplemental, [current + legacy + supplemental]


def main() -> int:
    if not BLUEPRINT.is_file():
        print(json.dumps({"ok": False, "error": "missing_blueprint"}, ensure_ascii=False))
        return 1
    lines = BLUEPRINT.read_text(encoding="utf-8").splitlines()
    lifecycle = parse_lifecycle(lines)
    pdqs, hard_gates = parse_pdqs(lines)
    upgrade_cases = parse_upgrade_cases(lines)
    current, legacy, supplemental, _ = parse_providers(lines)

    counts = {
        "lifecycle": write_tsv(
            "lifecycle.tsv",
            [
                "lifecycle_id",
                "domain_id",
                "domain",
                "gate",
                "item",
                "artifact",
                "source_ref",
                "source_status",
                "execution_status",
            ],
            lifecycle,
        ),
        "pdqs": write_tsv(
            "pdqs.tsv",
            ["case_id", "domain", "criterion", "source_ref", "source_status", "execution_status"],
            pdqs,
        ),
        "hard_gates": write_tsv(
            "hard-gates.tsv",
            ["gate_id", "rule", "source_ref", "source_status", "execution_status"],
            hard_gates,
        ),
        "upgrade_cases": write_tsv(
            "upgrade-cases.tsv",
            ["case_id", "test", "expected", "source_status", "execution_status"],
            upgrade_cases,
        ),
        "provider_rows_b1": write_tsv(
            "provider-matrix.tsv",
            [
                "layer",
                "section",
                "tool",
                "purpose_or_legacy_integration",
                "old_priority",
                "disposition",
                "source_locator",
                "minimum_state",
                "qualification_status",
                "profile_hint",
                "named_or_selected",
            ],
            current + legacy + supplemental,
        ),
    }
    summary = {
        "schema_version": 1,
        "kind": "AMBP_UPGRADE_EXTRACTION",
        "source": BLUEPRINT.relative_to(ROOT).as_posix(),
        "source_sha256": sha256_file(BLUEPRINT),
        "counts": {
            "lifecycle": len(lifecycle),
            "pdqs": len(pdqs),
            "hard_gates": len(hard_gates),
            "upgrade_cases": len(upgrade_cases),
            "provider_b1": len(current),
            "provider_b2_legacy": len(legacy),
            "provider_b3_supplement": len(supplemental),
            "provider_total": len(current) + len(legacy) + len(supplemental),
        },
        "truth": {
            "all_new_rows_not_run": True,
            "tool_list_is_not_install_evidence": True,
            "selected_is_not_qualified": True,
            "pdqs_is_internal_proposal_not_valve_spec": True,
            "human_preference_not_claimed": True,
        },
    }
    (OUT / "extraction-summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    print(json.dumps({"ok": True, **summary["counts"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
