#!/usr/bin/env python3
"""
Comprehensive verification suite for the Evans Blue Book AI-First Knowledge Bank (`evans-ddd-kb`).
Exits with status 0 iff all structural, lossless-text, anchor, Mermaid, and skill-exposure checks pass.
"""

from __future__ import annotations
import json
import re
import subprocess
import sys
from pathlib import Path

KB_ROOT = Path("/home/user/Pulpit/My/DDD/evans-ddd-kb")
DDD_ROOT = Path("/home/user/Pulpit/My/DDD")
PDF_PATH = Path("/home/user/Pulpit/My/DDD/zadania-kodowe/Evans03.pdf")
CARDS_DIR = KB_ROOT / "cards"
SOURCE_DIR = KB_ROOT / "source"
INDEX_DIR = KB_ROOT / "index"
SKILL_MD = KB_ROOT / "SKILL.md"

REQUIRED_PATTERN_IDS = [
    # Part I
    "knowledge-crunching",
    "ubiquitous-language",
    "documents-and-diagrams",
    "model-driven-design",
    "hands-on-modelers",
    # Part II
    "layered-architecture",
    "smart-ui",
    "associations",
    "entity",
    "value-object",
    "service",
    "module",
    "modeling-paradigms",
    "aggregate",
    "factory",
    "repository",
    # Part III
    "breakthrough",
    "listen-to-language",
    "scrutinize-awkwardness",
    "contemplate-contradictions",
    "domain-literature-and-experimentation",
    "explicit-constraints-and-processes",
    "specification",
    "intention-revealing-interfaces",
    "side-effect-free-functions",
    "assertions",
    "conceptual-contours",
    "standalone-classes",
    "closure-of-operations",
    "declarative-design-and-formalisms",
    "analysis-patterns",
    "strategy-policy",
    "composite",
    # Part IV Ch 14
    "bounded-context",
    "continuous-integration",
    "context-map",
    "shared-kernel",
    "customer-supplier",
    "conformist",
    "anticorruption-layer",
    "separate-ways",
    "open-host-service",
    "published-language",
    "context-transformations",
    # Part IV Ch 15-17
    "core-domain",
    "generic-subdomains",
    "domain-vision-statement",
    "highlighted-core",
    "cohesive-mechanisms",
    "segregated-core",
    "abstract-core",
    "evolving-order",
    "system-metaphor",
    "responsibility-layers",
    "knowledge-level",
    "pluggable-component-framework",
    "strategic-design-essentials",
]

SUPPORTED_MERMAID_HEADERS = (
    "flowchart TD",
    "flowchart LR",
    "flowchart TB",
    "flowchart BT",
    "graph TD",
    "graph LR",
    "sequenceDiagram",
    "stateDiagram-v2",
    "stateDiagram",
    "classDiagram",
    "erDiagram",
    "xychart-beta",
)


def github_slug(heading_text: str) -> str:
    s = heading_text.strip().lower()
    s = re.sub(r"[`*_~]", "", s)
    s = re.sub(r"[^\w\s-]", "", s, flags=re.UNICODE)
    s = re.sub(r"\s+", "-", s).strip("-")
    return s


def collect_headings(md_file: Path) -> set[str]:
    slugs = set()
    for line in md_file.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(#{1,6})\s+(.+)$", line)
        if m:
            slugs.add(github_slug(m.group(2)))
    return slugs


def check_links(md_file: Path, errors: list[str]):
    text = md_file.read_text(encoding="utf-8")
    # Strip fenced code blocks before scanning markdown links
    stripped = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    for m in re.finditer(r"\[([^\]]+)\]\(([^)]+)\)", stripped):
        target = m.group(2).strip()
        if target.startswith(("http://", "https://", "mailto:", "conversation://")):
            continue
        if target.startswith("file://"):
            fpath_str = target[len("file://"):].split("#")[0]
            if not Path(fpath_str).exists():
                errors.append(f"{md_file.name}: broken file:// link -> {target}")
            continue
        if target.startswith("#"):
            anchor = target[1:]
            if anchor not in collect_headings(md_file):
                errors.append(f"{md_file.name}: broken self-anchor -> #{anchor}")
            continue
        rel_part, _, anchor = target.partition("#")
        resolved = (md_file.parent / rel_part).resolve()
        if not resolved.exists():
            errors.append(f"{md_file.name}: broken relative link -> {target} (resolved {resolved})")
        elif anchor and resolved.suffix == ".md":
            if anchor not in collect_headings(resolved):
                errors.append(f"{md_file.name}: broken heading anchor #{anchor} in {resolved.name}")


def check_mermaid_blocks(md_file: Path, errors: list[str]) -> int:
    lines = md_file.read_text(encoding="utf-8").splitlines()
    in_mermaid = False
    block_lines: list[str] = []
    start_ln = 0
    count = 0

    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if not in_mermaid and stripped == "```mermaid":
            in_mermaid = True
            block_lines = []
            start_ln = idx
            count += 1
        elif in_mermaid and stripped == "```":
            in_mermaid = False
            if not block_lines:
                errors.append(f"{md_file.name}:{start_ln}: empty mermaid block")
                continue
            first_non_empty = next((b.strip() for b in block_lines if b.strip() and not b.strip().startswith("%%")), "")
            if not any(first_non_empty.startswith(h) for h in SUPPORTED_MERMAID_HEADERS):
                errors.append(f"{md_file.name}:{start_ln}: unsupported mermaid header '{first_non_empty}'")
            body = "\n".join(block_lines)
            if re.search(r"<br\s*/?>", body, flags=re.IGNORECASE):
                errors.append(f"{md_file.name}:{start_ln}: HTML <br> tag found inside mermaid block")
            # Check unquoted parentheses inside square-bracket flowchart labels like id[Foo (Bar)]
            if first_non_empty.startswith(("flowchart", "graph")):
                for bl_idx, bl in enumerate(block_lines, start=start_ln + 1):
                    # Remove quoted strings first
                    no_quotes = re.sub(r'"[^"]*"', '""', bl)
                    if re.search(r"\w+\[[^\]\"]*[()][^\]\"]*\]", no_quotes):
                        errors.append(f"{md_file.name}:{bl_idx}: unquoted parentheses inside [...] node label: {bl.strip()}")
        elif in_mermaid:
            block_lines.append(line)

    if in_mermaid:
        errors.append(f"{md_file.name}:{start_ln}: unclosed ```mermaid block")
    return count


def main():
    errors: list[str] = []

    # 1. Check SKILL.md existence, frontmatter, and line budget
    if not SKILL_MD.exists():
        errors.append("Missing SKILL.md at root of evans-ddd-kb")
    else:
        skill_text = SKILL_MD.read_text(encoding="utf-8")
        skill_lines = skill_text.splitlines()
        if not (skill_text.startswith("---\n") and "name:" in skill_text[:300] and "description:" in skill_text[:1200]):
            errors.append("SKILL.md missing valid YAML frontmatter (name, description)")
        if len(skill_lines) > 500:
            errors.append(f"SKILL.md exceeds 500-line AI token router budget ({len(skill_lines)} lines)")
        print(f"[OK] SKILL.md line budget: {len(skill_lines)} lines (<= 500)")

    # 2. Check L3 lossless page coverage (pages 1..359) and word count parity
    found_pages = set()
    source_files = sorted(SOURCE_DIR.glob("*.md"))
    if len(source_files) != 19:
        errors.append(f"Expected 19 source/*.md files, found {len(source_files)}")

    l3_words_without_mermaid = 0
    total_mermaid_source = 0
    for sf in source_files:
        txt = sf.read_text(encoding="utf-8")
        for pm in re.finditer(r"<!--\s*p\.\s*(\d+)\s*-->", txt):
            found_pages.add(int(pm.group(1)))
        txt_no_mermaid = re.sub(r"```mermaid.*?```", "", txt, flags=re.DOTALL)
        txt_no_comments = re.sub(r"<!--.*?-->", "", txt_no_mermaid, flags=re.DOTALL)
        txt_no_diag_tag = txt_no_comments.replace("*[Diagram text:", "").replace("]*", "")
        l3_words_without_mermaid += len(txt_no_diag_tag.split())
        total_mermaid_source += check_mermaid_blocks(sf, errors)
        check_links(sf, errors)

    missing_pages = set(range(1, 360)) - found_pages
    if missing_pages:
        errors.append(f"Missing PDF page anchors in source/*.md: {sorted(missing_pages)[:15]}")
    else:
        print("[OK] All 359 manuscript page anchors (<!-- p. 1 --> .. <!-- p. 359 -->) verified in source/*.md")

    raw_pdf_text = subprocess.check_output(["pdftotext", str(PDF_PATH), "-"]).decode("utf-8", errors="replace")
    # Subtract running footers: "(Final Manuscript, April 15, 2003) © Eric Evans, 2003 <page>" = 10 words * 358 pages
    expected_body_words = len(raw_pdf_text.split()) - (358 * 10)
    drift_pct = abs(l3_words_without_mermaid - expected_body_words) / expected_body_words * 100.0
    print(f"[INFO] Word parity: L3 body={l3_words_without_mermaid} vs PDF body≈{expected_body_words} (diff={drift_pct:.2f}%)")
    if drift_pct > 3.0:
        errors.append(f"Word count drift too high: {drift_pct:.2f}% (> 3.0%)")

    # 3. Check L2 card files, links, mermaid blocks, and catalog coverage
    card_files = sorted(CARDS_DIR.glob("*.md"))
    if len(card_files) != 7:
        errors.append(f"Expected 7 files in cards/, found {len(card_files)}")

    total_mermaid_cards = 0
    for cf in card_files:
        check_links(cf, errors)
        total_mermaid_cards += check_mermaid_blocks(cf, errors)

    if SKILL_MD.exists():
        check_links(SKILL_MD, errors)
        total_mermaid_skill = check_mermaid_blocks(SKILL_MD, errors)
    else:
        total_mermaid_skill = 0

    catalog_path = INDEX_DIR / "catalog.json"
    if not catalog_path.exists():
        errors.append("Missing index/catalog.json")
    else:
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
        entries = catalog.get("entries", [])
        found_ids = {e["id"] for e in entries}
        missing_ids = [rid for rid in REQUIRED_PATTERN_IDS if rid not in found_ids]
        if missing_ids:
            errors.append(f"Missing required pattern/heuristic IDs in catalog.json: {missing_ids}")
        else:
            print(f"[OK] All {len(REQUIRED_PATTERN_IDS)} required patterns & heuristics present (total catalog entries: {len(entries)})")

        for e in entries:
            if not e.get("fit_question"):
                errors.append(f"Card '{e['id']}' missing Fit question")
            if not e.get("source_file"):
                errors.append(f"Card '{e['id']}' missing Source link to L3")

    # 4. Check skill symlinks & AGENTS.md registration
    for rel_skill in [".agents/skills/evans-blue-book/SKILL.md", ".claude/skills/evans-blue-book/SKILL.md"]:
        sp = DDD_ROOT / rel_skill
        if not sp.exists():
            errors.append(f"Skill exposure missing: {sp}")
        else:
            print(f"[OK] Skill active at {sp}")

    agents_md = DDD_ROOT / "AGENTS.md"
    if "evans-ddd-kb" not in agents_md.read_text(encoding="utf-8"):
        errors.append("AGENTS.md does not mention evans-ddd-kb")
    else:
        print("[OK] AGENTS.md references evans-ddd-kb")

    print(f"[OK] Mermaid blocks validated: SKILL={total_mermaid_skill}, cards={total_mermaid_cards}, source={total_mermaid_source}")

    if errors:
        print("\n=== VERIFICATION FAILED ===")
        for err in errors:
            print(f"  [ERROR] {err}")
        sys.exit(1)

    print("\n=== ALL VERIFICATION CHECKS PASSED (EXIT 0) ===")


if __name__ == "__main__":
    main()
