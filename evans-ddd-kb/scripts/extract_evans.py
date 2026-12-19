#!/usr/bin/env python3
"""
Deterministic, lossless extractor for Eric Evans's 'Domain-Driven Design' (Evans03.pdf).
Uses `pdftohtml -xml` to preserve:
- Exact manuscript page anchors (`<!-- p. XX -->`) for pages 1..359
- Chapter, section, pattern (SMALL CAPS), and subsection Markdown headings
- Bold Alexandrian Problem & Therefore summaries (`**...**`) and italics (`*...*`)
- Alexandrian diamond section dividers (`♦♦♦`)
- Indented monospace Java code blocks (```java ... ```)
- Figure markers (`> **[Figure X.Y — p. N]**`) and `index/figures.json`
"""

from __future__ import annotations
import json
import os
import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

PDF_PATH = Path("/home/user/Pulpit/My/DDD/zadania-kodowe/Evans03.pdf")
KB_ROOT = Path("/home/user/Pulpit/My/DDD/evans-ddd-kb")
SOURCE_DIR = KB_ROOT / "source"
INDEX_DIR = KB_ROOT / "index"

CHAPTER_SLICES = [
    ("00-frontmatter.md", 1, 11, "Front Matter, Table of Contents & Preface", None),
    ("ch01-crunching-knowledge.md", 12, 23, "Chapter 1: Crunching Knowledge", "Part I: Putting the Domain Model to Work"),
    ("ch02-communication-and-language.md", 24, 36, "Chapter 2: Communication and the Use of Language", "Part I: Putting the Domain Model to Work"),
    ("ch03-binding-model-and-implementation.md", 37, 48, "Chapter 3: Binding Model and Implementation", "Part I: Putting the Domain Model to Work"),
    ("ch04-isolating-the-domain.md", 49, 59, "Chapter 4: Isolating the Domain", "Part II: Building Blocks of a Model-Driven Design"),
    ("ch05-model-expressed-in-software.md", 60, 87, "Chapter 5: A Model Expressed in Software", "Part II: Building Blocks of a Model-Driven Design"),
    ("ch06-lifecycle-of-domain-object.md", 88, 114, "Chapter 6: The Lifecycle of a Domain Object", "Part II: Building Blocks of a Model-Driven Design"),
    ("ch07-cargo-shipping-example.md", 115, 132, "Chapter 7: Using the Language in an Example: A Cargo Shipping System", "Part II: Building Blocks of a Model-Driven Design"),
    ("ch08-breakthrough.md", 133, 144, "Chapter 8: Breakthrough", "Part III: Refactoring Toward Deeper Insight"),
    ("ch09-making-implicit-concepts-explicit.md", 145, 169, "Chapter 9: Making Implicit Concepts Explicit", "Part III: Refactoring Toward Deeper Insight"),
    ("ch10-supple-design.md", 170, 206, "Chapter 10: Supple Design", "Part III: Refactoring Toward Deeper Insight"),
    ("ch11-applying-analysis-patterns.md", 207, 217, "Chapter 11: Applying Analysis Patterns", "Part III: Refactoring Toward Deeper Insight"),
    ("ch12-relating-design-patterns.md", 218, 229, "Chapter 12: Relating Design Patterns to the Model", "Part III: Refactoring Toward Deeper Insight"),
    ("ch13-bringing-pieces-together.md", 230, 232, "Chapter 13: Bringing the Pieces Together", "Part III: Refactoring Toward Deeper Insight"),
    ("ch14-maintaining-model-integrity.md", 233, 278, "Chapter 14: Maintaining Model Integrity", "Part IV: Strategic Design"),
    ("ch15-distillation.md", 279, 306, "Chapter 15: Distillation", "Part IV: Strategic Design"),
    ("ch16-large-scale-structure.md", 307, 338, "Chapter 16: Large-Scale Structure", "Part IV: Strategic Design"),
    ("ch17-bringing-strategy-together.md", 339, 348, "Chapter 17: Bringing the Strategy Together", "Part IV: Strategic Design"),
    ("18-conclusions-glossary-appendix.md", 349, 359, "Part V: Conclusions, Glossary, References & Appendix", "Part V: Conclusions"),
]


def slugify(text: str) -> str:
    s = text.lower().strip()
    s = re.sub(r"[^a-z0-9\s-]", "", s)
    s = re.sub(r"[\s-]+", "-", s).strip("-")
    return s


def collapse_spaced_title(s: str) -> str:
    """Fix spaced Part titles like 'P a r t  I.   P u t t in g  t h e  Do m a in  Mo d e l t o  Wo r k'."""
    if "P a r t" not in s and "B u ild" not in s and "De s ig n" not in s and "Re fa c" not in s and "S t r a t" not in s and "C o n c" not in s:
        return s
    # Split on 2+ spaces as word boundaries, collapse single spaces inside words
    words = re.split(r"\s{2,}", s.strip())
    fixed = []
    for w in words:
        # Handle cases where two short words had single space like 'Mo d e l t o'
        tokens = w.split(" ")
        merged = "".join(tokens)
        fixed.append(merged)
    res = " ".join(fixed)
    # Clean known Part titles explicitly for perfection
    replacements = {
        "Part I. Putting the Domain Modelto Work": "Part I. Putting the Domain Model to Work",
        "Part II. Building Blocks of a Model-Driven": "Part II. Building Blocks of a Model-Driven Design",
        "Part III. Refactoring Toward Deeper Insight": "Part III. Refactoring Toward Deeper Insight",
        "Part IV. Strategic Design": "Part IV. Strategic Design",
        "Part V. Conclusions": "Part V. Conclusions",
    }
    for k, v in replacements.items():
        if k in res:
            res = res.replace(k, v)
    return res


def extract_xml_pages(pdf_path: Path):
    xml_bytes = subprocess.check_output(["pdftohtml", "-xml", "-i", "-stdout", str(pdf_path)])
    xml_str = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", xml_bytes.decode("utf-8", errors="replace"))
    root = ET.fromstring(xml_str)
    fmap: dict[str, tuple[str, int]] = {}
    for fs in root.iter("fontspec"):
        fmap[fs.attrib["id"]] = (fs.attrib.get("family", "Times"), int(fs.attrib.get("size", 15)))
    return root.findall("page"), fmap


def parse_page_lines(page_el: ET.Element, fmap: dict[str, tuple[str, int]], pnum: int):
    raw_spans = []
    for t in page_el.findall("text"):
        top = int(t.attrib["top"])
        left = int(t.attrib["left"])
        width = int(t.attrib["width"])
        # Skip running footer at bottom of manuscript page
        if top >= 1080:
            txt_check = "".join(t.itertext()).strip()
            if "Final Manuscript, April 15, 2003" in txt_check or txt_check == str(pnum) or not txt_check:
                continue
        fam, sz = fmap.get(t.attrib.get("font", ""), ("Times", 15))
        has_b = t.find("b") is not None
        has_i = t.find("i") is not None
        txt = "".join(t.itertext())
        if not txt.strip():
            continue
        raw_spans.append({
            "top": top,
            "left": left,
            "right": left + width,
            "width": width,
            "fam": fam,
            "sz": sz,
            "b": has_b,
            "i": has_i,
            "txt": txt,
        })

    if not raw_spans:
        return []

    # Sort primarily by top (grouping within 4px), then by left
    raw_spans.sort(key=lambda s: (s["top"], s["left"]))
    grouped_lines: list[list[dict]] = []
    for sp in raw_spans:
        if not grouped_lines:
            grouped_lines.append([sp])
            continue
        prev_line = grouped_lines[-1]
        avg_top = sum(x["top"] for x in prev_line) / len(prev_line)
        # Same visual line if within 4px vertical tolerance
        if abs(sp["top"] - avg_top) <= 4:
            prev_line.append(sp)
        else:
            grouped_lines.append([sp])

    parsed_lines = []
    for spans in grouped_lines:
        spans.sort(key=lambda s: s["left"])
        all_bold = all(s["b"] for s in spans if s["txt"].strip())
        any_bold = any(s["b"] for s in spans if s["txt"].strip())
        all_italic = all(s["i"] for s in spans if s["txt"].strip())
        is_code = all(s["fam"] == "Courier" for s in spans)

        pieces = []
        inline_pieces = []
        for idx, sp in enumerate(spans):
            t = sp["txt"]
            if idx > 0:
                gap = sp["left"] - spans[idx - 1]["right"]
                prev_t = pieces[-1]
                if not prev_t.endswith(" ") and not t.startswith(" "):
                    if gap > 5:
                        pieces.append(" ")
                        inline_pieces.append(" ")
            pieces.append(t)
            if not all_bold and not is_code and sp["b"] and t.strip():
                lead = " " if t.startswith(" ") else ""
                trail = " " if t.endswith(" ") else ""
                inline_pieces.append(f"{lead}**{t.strip()}**{trail}")
            else:
                inline_pieces.append(t)
        full_txt = "".join(pieces).strip()
        inline_txt = re.sub(r"\*\*\s+\*\*", " ", "".join(inline_pieces).strip())
        inline_txt = re.sub(r"\*\*\*\*", "", inline_txt)
        if not full_txt:
            continue

        # Determine dominant typography of the line
        fams = [s["fam"] for s in spans]
        max_sz = max(s["sz"] for s in spans)
        min_sz = min(s["sz"] for s in spans)
        left0 = spans[0]["left"]
        top0 = min(s["top"] for s in spans)
        is_symbol_diamond = "♦♦♦" in full_txt or all(s["fam"] == "Symbol" for s in spans)

        # Detect SMALL CAPS pattern heading: centered Helvetica 18+14, non-bold, uppercase
        is_pattern_heading = (
            pnum >= 12
            and not is_code
            and all(s["fam"] == "Helvetica" for s in spans)
            and max_sz in (18, 19)
            and not any_bold
            and left0 >= 180
            and full_txt == full_txt.upper()
            and any(c.isalpha() for c in full_txt)
            and len(full_txt) >= 5
        )

        parsed_lines.append({
            "pnum": pnum,
            "top": top0,
            "left": left0,
            "txt": full_txt,
            "inline_txt": inline_txt,
            "fams": fams,
            "dom_fam": spans[0]["fam"],
            "max_sz": max_sz,
            "min_sz": min_sz,
            "all_bold": all_bold,
            "any_bold": any_bold,
            "all_italic": all_italic,
            "is_code": is_code,
            "is_diamond": is_symbol_diamond,
            "is_pattern_heading": is_pattern_heading,
        })
    return parsed_lines


def render_slice(filename: str, p_start: int, p_end: int, title: str, part_label: str | None, all_page_lines: dict[int, list[dict]]):
    md_lines: list[str] = []
    md_lines.append(f"<!-- source_file: {filename} | pages: {p_start}-{p_end} -->")
    if part_label:
        md_lines.append(f"<!-- part: {part_label} -->")
    md_lines.append("")

    figures_found = []
    alexandrian_bolds = []
    headings_found = []

    in_code = False
    para_buf: list[str] = []
    para_bold = False

    def flush_para():
        nonlocal para_buf, para_bold
        if not para_buf:
            return
        joined = " ".join(para_buf)
        joined = re.sub(r"\s+", " ", joined).strip()
        if para_bold:
            md_lines.append(f"**{joined}**")
            alexandrian_bolds.append({"file": filename, "page": current_pnum, "text": joined})
        else:
            md_lines.append(joined)
        md_lines.append("")
        para_buf = []
        para_bold = False

    def close_code():
        nonlocal in_code
        if in_code:
            md_lines.append("```")
            md_lines.append("")
            in_code = False

    current_pnum = p_start
    prev_top = 0

    for pnum in range(p_start, p_end + 1):
        current_pnum = pnum
        flush_para()
        close_code()
        md_lines.append(f"<!-- p. {pnum} -->")
        md_lines.append("")

        lines = all_page_lines.get(pnum, [])
        idx = 0
        while idx < len(lines):
            ln = lines[idx]
            txt = ln["txt"]

            # Merge wrapped 2-line Chapter or Part headings (Helvetica:27 or Times:30)
            if ln["max_sz"] >= 27 and idx + 1 < len(lines) and lines[idx + 1]["max_sz"] == ln["max_sz"] and abs(lines[idx + 1]["top"] - ln["top"]) <= 55:
                if pnum > 1:
                    txt = txt + " " + lines[idx + 1]["txt"]
                    idx += 1

            # 1. Code lines (Courier)
            if ln["is_code"]:
                flush_para()
                if not in_code:
                    md_lines.append("```java")
                    in_code = True
                indent_spaces = max(0, (ln["left"] - 180) // 10)
                md_lines.append(("  " * (indent_spaces // 2)) + txt)
                prev_top = ln["top"]
                idx += 1
                continue
            else:
                close_code()

            # 2. Alexandrian diamond divider ♦♦♦
            if ln["is_diamond"]:
                flush_para()
                md_lines.append("♦♦♦")
                md_lines.append("")
                prev_top = ln["top"]
                idx += 1
                continue

            # 3. Figure caption: Figure X. Y ...
            fig_m = re.match(r"^Figure\s+(\d+)\.\s*(\d+)(.*)$", txt)
            if fig_m:
                flush_para()
                ch_no, fig_no, rest_cap = fig_m.group(1), fig_m.group(2), fig_m.group(3).strip()
                # Check if next line is immediate continuation of caption
                if idx + 1 < len(lines) and abs(lines[idx + 1]["top"] - ln["top"]) <= 22 and lines[idx + 1]["dom_fam"] == ln["dom_fam"] and lines[idx + 1]["max_sz"] <= 15:
                    rest_cap = (rest_cap + " " + lines[idx + 1]["txt"]).strip()
                    idx += 1
                fig_id = f"fig-{ch_no}-{fig_no}"
                cap_display = f"Figure {ch_no}.{fig_no}" + (f": {rest_cap}" if rest_cap else "")
                md_lines.append(f"> **[{cap_display} — p. {pnum}]** `({fig_id})`")
                md_lines.append("")
                figures_found.append({
                    "id": fig_id,
                    "label": f"Figure {ch_no}.{fig_no}",
                    "caption": rest_cap,
                    "page": pnum,
                    "file": filename,
                })
                prev_top = ln["top"]
                idx += 1
                continue

            # 4. Part title (Times:30 on p >= 12)
            if pnum >= 12 and ln["dom_fam"] == "Times" and ln["max_sz"] == 30:
                flush_para()
                clean_part = collapse_spaced_title(txt)
                if clean_part != "Design":  # residual wrapped word guard
                    md_lines.append(f"# {clean_part}")
                    md_lines.append("")
                    headings_found.append({"level": 1, "title": clean_part, "slug": slugify(clean_part), "page": pnum, "file": filename})
                prev_top = ln["top"]
                idx += 1
                continue

            # 5. Chapter heading (Helvetica:27)
            if ln["dom_fam"] == "Helvetica" and ln["max_sz"] >= 26:
                flush_para()
                md_lines.append(f"# {txt}")
                md_lines.append("")
                headings_found.append({"level": 1, "title": txt, "slug": slugify(txt), "page": pnum, "file": filename})
                prev_top = ln["top"]
                idx += 1
                continue

            # 6. Pattern SMALL CAPS heading or Section heading (Helvetica:20..22)
            if ln["is_pattern_heading"] or (ln["dom_fam"] == "Helvetica" and 20 <= ln["max_sz"] <= 25 and len(txt) > 2 and set(txt) != {"*", " "}):
                flush_para()
                # Merge wrapped L2 heading on next line
                while (
                    idx + 1 < len(lines)
                    and abs(lines[idx + 1]["top"] - lines[idx]["top"]) <= 30
                    and (lines[idx + 1]["is_pattern_heading"] or (lines[idx + 1]["dom_fam"] == "Helvetica" and 20 <= lines[idx + 1]["max_sz"] <= 25))
                ):
                    idx += 1
                    txt = txt + " " + lines[idx]["txt"]
                md_lines.append(f"## {txt}")
                md_lines.append("")
                headings_found.append({"level": 2, "title": txt, "slug": slugify(txt), "page": pnum, "file": filename})
                prev_top = ln["top"]
                idx += 1
                continue

            # 7. Subsection heading (Helvetica 14..19 bold, short single-line title starting at left margin ~135)
            is_short_heading = (
                ln["dom_fam"] == "Helvetica"
                and 14 <= ln["max_sz"] <= 19
                and ln["all_bold"]
                and 125 <= ln["left"] <= 165
                and 3 <= len(txt) <= 68
                and not txt.endswith((" a", " the", " of", " to", " in", " for", " and", " with", " that", ","))
                and not (idx + 1 < len(lines) and abs(lines[idx + 1]["top"] - ln["top"]) <= 22 and lines[idx + 1]["dom_fam"] == "Helvetica" and lines[idx + 1]["all_bold"])
            )
            if is_short_heading:
                flush_para()
                md_lines.append(f"### {txt}")
                md_lines.append("")
                headings_found.append({"level": 3, "title": txt, "slug": slugify(txt), "page": pnum, "file": filename})
                prev_top = ln["top"]
                idx += 1
                continue

            # 8. Table of Contents pages (p. 3-5) — keep one line per entry
            if 3 <= pnum <= 5:
                flush_para()
                md_lines.append(f"- {collapse_spaced_title(txt)}")
                prev_top = ln["top"]
                idx += 1
                continue

            # 9. Glossary pages (p. 353-355) — flush on each bold-starting definition
            if 353 <= pnum <= 355:
                starts_new_term = ln["inline_txt"].startswith("**") and ln["left"] <= 150
                if starts_new_term:
                    flush_para()
                para_bold = False
                para_buf.append(ln["inline_txt"])
                prev_top = ln["top"]
                idx += 1
                continue

            # 10. Diagram labels (Helvetica non-bold small text or scattered x-coords)
            if ln["dom_fam"] == "Helvetica" and ln["max_sz"] <= 13 and not (130 <= ln["left"] <= 145):
                flush_para()
                md_lines.append(f"  *[Diagram text: {txt}]*")
                prev_top = ln["top"]
                idx += 1
                continue

            # 11. Normal prose & bold Alexandrian summary paragraphs
            is_bold_prose = ln["dom_fam"] == "Times" and ln["all_bold"] and ln["max_sz"] in (14, 15, 16)
            v_gap = ln["top"] - prev_top if prev_top else 999

            # Detect dialog speaker lines (DEV:, EXP:, etc.) or bullet items
            is_dialog_or_bullet = bool(re.match(r"^([A-Z]{2,6}:|•|-|\d+\.)", txt))

            if para_buf and (is_bold_prose != para_bold or v_gap > 22 or is_dialog_or_bullet):
                flush_para()

            para_bold = is_bold_prose
            para_buf.append(txt if is_bold_prose else ln["inline_txt"])
            prev_top = ln["top"]
            idx += 1

        flush_para()
        close_code()

    # Record line numbers of headings in final markdown
    for h in headings_found:
        needle = ("#" * h["level"]) + " " + h["title"]
        for line_no, ml in enumerate(md_lines, start=1):
            if ml == needle and line_no >= 1:
                h["line"] = line_no
                break

    content = "\n".join(md_lines).rstrip() + "\n"
    return content, figures_found, alexandrian_bolds, headings_found


def main():
    SOURCE_DIR.mkdir(parents=True, exist_ok=True)
    INDEX_DIR.mkdir(parents=True, exist_ok=True)

    pages, fmap = extract_xml_pages(PDF_PATH)
    all_page_lines = {}
    for p in pages:
        pnum = int(p.attrib["number"])
        all_page_lines[pnum] = parse_page_lines(p, fmap, pnum)

    all_figures = []
    all_bolds = []
    all_headings = []
    chapter_manifest = []

    for filename, p_start, p_end, title, part_label in CHAPTER_SLICES:
        content, figs, bolds, headings = render_slice(filename, p_start, p_end, title, part_label, all_page_lines)
        out_path = SOURCE_DIR / filename
        out_path.write_text(content, encoding="utf-8")
        line_count = content.count("\n")
        word_count = len(content.split())
        all_figures.extend(figs)
        all_bolds.extend(bolds)
        all_headings.extend(headings)
        chapter_manifest.append({
            "file": filename,
            "title": title,
            "part": part_label,
            "start_page": p_start,
            "end_page": p_end,
            "lines": line_count,
            "words": word_count,
            "figures_count": len(figs),
            "headings": headings,
        })
        print(f"Wrote {filename:42s} | pp. {p_start:3d}-{p_end:3d} | {line_count:5d} lines | {word_count:6d} words | {len(figs):2d} figs")

    (INDEX_DIR / "figures.json").write_text(json.dumps(all_figures, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (INDEX_DIR / "alexandrian_bolds.json").write_text(json.dumps(all_bolds, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (INDEX_DIR / "raw_chapters.json").write_text(json.dumps(chapter_manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"\nTotal figures indexed: {len(all_figures)}")
    print(f"Total Alexandrian bold summaries extracted: {len(all_bolds)}")
    print(f"Total headings indexed: {len(all_headings)}")


if __name__ == "__main__":
    main()
