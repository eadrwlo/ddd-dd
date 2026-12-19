#!/usr/bin/env python3
"""
Builds `index/catalog.json` by indexing all L2 operational cards (`cards/*.md`)
and cross-linking them to exact lines and pages in L3 (`source/*.md`) plus `figures.json`.
"""

from __future__ import annotations
import json
import re
from pathlib import Path

KB_ROOT = Path("/home/user/Pulpit/My/DDD/evans-ddd-kb")
CARDS_DIR = KB_ROOT / "cards"
SOURCE_DIR = KB_ROOT / "source"
INDEX_DIR = KB_ROOT / "index"


def github_slug(heading_text: str) -> str:
    """Standard GitHub Markdown heading anchor slug."""
    s = heading_text.strip().lower()
    # Strip markdown formatting like backticks/asterisks
    s = re.sub(r"[`*_~]", "", s)
    # Keep alphanumeric, spaces, hyphens
    s = re.sub(r"[^\w\s-]", "", s, flags=re.UNICODE)
    s = re.sub(r"\s+", "-", s).strip("-")
    return s


def index_source_headings():
    source_map = {}
    for md_path in sorted(SOURCE_DIR.glob("*.md")):
        lines = md_path.read_text(encoding="utf-8").splitlines()
        headings = {}
        cur_page = 1
        for idx, line in enumerate(lines, start=1):
            pm = re.match(r"^<!--\s*p\.\s*(\d+)\s*-->$", line.strip())
            if pm:
                cur_page = int(pm.group(1))
                continue
            hm = re.match(r"^(#{1,4})\s+(.+)$", line)
            if hm:
                slug = github_slug(hm.group(2))
                if slug not in headings:
                    headings[slug] = {
                        "title": hm.group(2).strip(),
                        "level": len(hm.group(1)),
                        "line": idx,
                        "page": cur_page,
                    }
        source_map[md_path.name] = {
            "total_lines": len(lines),
            "headings": headings,
        }
    return source_map


def parse_cards(source_map: dict):
    entries = []
    header_re = re.compile(
        r"^#{2,3}\s+(.+?)\s*\(`id:\s*([a-z0-9-]+)`\)\s*(?:—|--|-)\s*\[p\.\s*([0-9,\s–-]+)\]",
        re.IGNORECASE,
    )
    source_link_re = re.compile(r"\[([^\]]+)\]\(\.\./source/([^)#\s]+)(?:#([^)\s]+))?\)")

    for card_path in sorted(CARDS_DIR.glob("*.md")):
        lines = card_path.read_text(encoding="utf-8").splitlines()
        cur = None
        for idx, line in enumerate(lines, start=1):
            m = header_re.match(line.strip())
            if m:
                if cur:
                    cur["card_end_line"] = idx - 1
                    entries.append(cur)
                raw_name = m.group(1).strip()
                entry_id = m.group(2).strip()
                pages_str = m.group(3).replace("–", "-").strip()
                p_parts = [int(x) for x in re.findall(r"\d+", pages_str)]
                cur = {
                    "id": entry_id,
                    "name": raw_name,
                    "card_file": f"cards/{card_path.name}",
                    "card_start_line": idx,
                    "card_end_line": len(lines),
                    "pdf_pages": pages_str,
                    "start_page": p_parts[0] if p_parts else None,
                    "end_page": p_parts[-1] if p_parts else None,
                    "fit_question": None,
                    "bridge_words": None,
                    "source_file": None,
                    "source_anchor": None,
                    "source_line": None,
                }
                continue

            if cur:
                # Stop card span if a top-level ## section starts that isn't a card
                if line.startswith("## ") and not header_re.match(line.strip()):
                    cur["card_end_line"] = idx - 1
                    entries.append(cur)
                    cur = None
                    continue
                if "**Fit" in line and ":" in line:
                    cur["fit_question"] = line.split(":", 1)[1].strip()
                elif "**Bridge words" in line and ":" in line:
                    cur["bridge_words"] = line.split(":", 1)[1].strip()
                elif "**Source**" in line:
                    sm = source_link_re.search(line)
                    if sm:
                        sfile = sm.group(2)
                        sanchor = sm.group(3)
                        cur["source_file"] = f"source/{sfile}"
                        cur["source_anchor"] = sanchor
                        if sfile in source_map and sanchor and sanchor in source_map[sfile]["headings"]:
                            cur["source_line"] = source_map[sfile]["headings"][sanchor]["line"]

        if cur:
            cur["card_end_line"] = len(lines)
            entries.append(cur)

    return entries


def main():
    source_map = index_source_headings()
    entries = parse_cards(source_map)
    figures = json.loads((INDEX_DIR / "figures.json").read_text(encoding="utf-8"))

    # Check which figures have an embedded mermaid block right below them in source/*.md
    mermaid_figs = set()
    for md_path in sorted(SOURCE_DIR.glob("*.md")):
        txt = md_path.read_text(encoding="utf-8")
        for m in re.finditer(r"`\((fig-\d+-\d+)\)`\s*\n+```mermaid", txt):
            mermaid_figs.add(m.group(1))
    for f in figures:
        f["has_mermaid"] = f["id"] in mermaid_figs

    (INDEX_DIR / "figures.json").write_text(
        json.dumps(figures, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    catalog = {
        "book": {
            "title": "Domain-Driven Design: Tackling Complexity in the Heart of Software",
            "author": "Eric Evans",
            "edition": "Final Manuscript, April 15, 2003",
            "pdf_source": "/home/user/Pulpit/My/DDD/zadania-kodowe/Evans03.pdf",
            "total_pages": 359,
        },
        "stats": {
            "total_cards": len(entries),
            "total_source_files": len(source_map),
            "total_figures": len(figures),
            "figures_with_mermaid": len(mermaid_figs),
        },
        "entries": entries,
    }
    out_path = INDEX_DIR / "catalog.json"
    out_path.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Built catalog.json with {len(entries)} entries and {len(mermaid_figs)}/{len(figures)} figure mermaid diagrams.")


if __name__ == "__main__":
    main()
