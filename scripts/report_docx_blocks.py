"""Markdown section parser, styled table builder, and coverage verifier for CE340 report."""

from __future__ import annotations

import re
from pathlib import Path
from PIL import Image
from docx import Document
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm

from report_docx_xml import make_caption_element, make_text_run, parse_inline_runs

IMG_MARKER_RE = re.compile(r"^\[\[Hình\s+(\d+)\.(\d+):\s*(.+?)\s*\|\s*(.+?)\]\]$")
TBL_CAPTION_RE = re.compile(r"^Bảng\s+(\d+)\.(\d+):\s*(.+)$")
HEADING_NUM_PREFIX = re.compile(r"^(?:Chương\s+\d+\.?\s*|\d+(?:\.\d+)+\.?\s*)")
NUMERIC_RE = re.compile(r"^[\d.,+\-−%µμ\s/:;\[\]()~<>≤≥x×msKBGBMBHzs]+$")


def split_top_sections(md_text: str) -> list[tuple[str, list[str]]]:
    cleaned = re.sub(r"<!--.*?-->", "", md_text, flags=re.S).replace("—", " - ")
    sections: list[tuple[str, list[str]]] = []
    cur_t, cur_l = None, []
    for raw in cleaned.splitlines():
        if raw.startswith("# ") and not raw.startswith("## "):
            if cur_t is not None:
                sections.append((cur_t, cur_l))
            cur_t, cur_l = raw[2:].strip(), []
        elif cur_t is not None:
            cur_l.append(raw)
    if cur_t is not None:
        sections.append((cur_t, cur_l))
    return sections


def make_styled_paragraph(
    text: str, style_id: str | None = None, align: str | None = None,
    first_indent: int | None = None, left_indent: int | None = None, hanging: int | None = None,
    page_break: bool = False, keep_next: bool = False, size_pt: float = 13.0,
    bold: bool = False, italic: bool = False, citation_map: dict[int, str] | None = None,
    raw_runs: list[OxmlElement] | None = None,
) -> OxmlElement:
    p, ppr = OxmlElement("w:p"), OxmlElement("w:pPr")
    if style_id:
        ppr.append(parse_xml(f'<w:pStyle {nsdecls("w")} w:val="{style_id}"/>'))
    if page_break:
        ppr.append(OxmlElement("w:pageBreakBefore"))
    if keep_next:
        ppr.append(OxmlElement("w:keepNext"))
    if align:
        ppr.append(parse_xml(f'<w:jc {nsdecls("w")} w:val="{align}"/>'))
    if any(v is not None for v in (first_indent, left_indent, hanging)):
        ind = OxmlElement("w:ind")
        if first_indent is not None:
            ind.set(qn("w:firstLine"), str(first_indent))
        if left_indent is not None:
            ind.set(qn("w:left"), str(left_indent))
        if hanging is not None:
            ind.set(qn("w:hanging"), str(hanging))
        ppr.append(ind)
    p.append(ppr)
    p.extend(raw_runs if raw_runs is not None else parse_inline_runs(text, size_pt, bold, italic, citation_map))
    return p


def _build_table(header: list[str], rows: list[list[str]], col_aligns: list[str],
                 total_twips: int = 8788, citation_map: dict[int, str] | None = None) -> OxmlElement:
    ncols = len(header)
    scores = []
    for c in range(ncols):
        lens = [len(header[c])] + [len(r[c]) for r in rows if c < len(r)]
        sc = max(8.0, min(55.0, (sum(lens) / max(1, len(lens))) * 0.65 + max(lens) * 0.35))
        if c == 0 and header[0].strip().upper() in ("STT", "#"):
            sc = 6.0
        scores.append(sc)
    min_w = 1000 if ncols <= 6 else 740
    min_widths = [650 if (c == 0 and header[0].strip().upper() in ("STT", "#")) else min_w for c in range(ncols)]
    if sum(min_widths) > total_twips:
        min_widths = [total_twips // ncols] * ncols
    extra = total_twips - sum(min_widths)
    w_scores = [max(0.0, sc - (4.0 if c == 0 and header[0].strip().upper() in ("STT", "#") else 7.0)) for c, sc in enumerate(scores)]
    s_tot = sum(w_scores) or 1.0
    widths = [min_widths[c] + int(round(extra * w_scores[c] / s_tot)) for c in range(ncols)]
    widest = max(range(ncols), key=widths.__getitem__)
    widths[widest] += total_twips - sum(widths)

    aligns = []
    for c in range(ncols):
        if c < len(col_aligns) and col_aligns[c]:
            aligns.append(col_aligns[c])
        elif c == 0 and header[0].strip().upper() in ("STT", "#"):
            aligns.append("center")
        else:
            vals = [r[c].strip() for r in rows if c < len(r) and r[c].strip()]
            num_ok = vals and sum(1 for v in vals if any(ch.isdigit() for ch in v) and NUMERIC_RE.match(v)) >= max(1, round(0.6 * len(vals)))
            aligns.append("right" if num_ok else "left")

    tbl = OxmlElement("w:tbl")
    tbl.append(parse_xml(
        f'<w:tblPr {nsdecls("w")}><w:tblW w:w="{total_twips}" w:type="dxa"/><w:jc w:val="center"/>'
        f'<w:tblLayout w:type="fixed"/><w:tblBorders>'
        f'<w:top w:val="single" w:sz="8" w:space="0" w:color="4F6D9A"/>'
        f'<w:bottom w:val="single" w:sz="8" w:space="0" w:color="4F6D9A"/>'
        f'<w:left w:val="single" w:sz="4" w:space="0" w:color="D0D7E2"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="D0D7E2"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="D0D7E2"/>'
        f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="D0D7E2"/>'
        f'</w:tblBorders><w:tblCellMar><w:top w:w="65" w:type="dxa"/><w:bottom w:w="65" w:type="dxa"/>'
        f'<w:left w:w="95" w:type="dxa"/><w:right w:w="95" w:type="dxa"/></w:tblCellMar></w:tblPr>'
    ))
    grid = OxmlElement("w:tblGrid")
    for w in widths:
        gc = OxmlElement("w:gridCol")
        gc.set(qn("w:w"), str(w))
        grid.append(gc)
    tbl.append(grid)

    def _cell(txt: str, w: int, al: str, bg: str | None, bld: bool, col: str) -> OxmlElement:
        tc, tcpr = OxmlElement("w:tc"), OxmlElement("w:tcPr")
        tcpr.append(parse_xml(f'<w:tcW {nsdecls("w")} w:w="{w}" w:type="dxa"/>'))
        if bg:
            tcpr.append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{bg}"/>'))
        tcpr.append(parse_xml(f'<w:vAlign {nsdecls("w")} w:val="center"/>'))
        tc.append(tcpr)
        p, ppr = OxmlElement("w:p"), OxmlElement("w:pPr")
        ppr.append(parse_xml(f'<w:jc {nsdecls("w")} w:val="{al}"/>'))
        ppr.append(parse_xml(f'<w:spacing {nsdecls("w")} w:before="40" w:after="40" w:line="264" w:lineRule="auto"/>'))
        ppr.append(parse_xml(f'<w:ind {nsdecls("w")} w:firstLine="0"/>'))
        p.append(ppr)
        runs = parse_inline_runs(txt.strip(), 11.0, bold=bld, citation_map=citation_map)
        if col != "000000":
            for r in runs:
                ce = r.find(qn("w:rPr")).find(qn("w:color"))
                if ce is not None:
                    ce.set(qn("w:val"), col)
        p.extend(runs)
        tc.append(p)
        return tc

    htr = OxmlElement("w:tr")
    htr.append(parse_xml(f'<w:trPr {nsdecls("w")}><w:cantSplit/><w:tblHeader/></w:trPr>'))
    for c, h in enumerate(header):
        htr.append(_cell(h, widths[c], "center", "1F3864", True, "FFFFFF"))
    tbl.append(htr)
    for ri, rd in enumerate(rows):
        tr = OxmlElement("w:tr")
        tr.append(parse_xml(f'<w:trPr {nsdecls("w")}><w:cantSplit/></w:trPr>'))
        bg = "F4F8FC" if ri % 2 == 1 else None
        is_tot = bool(rd) and ("**Tổng" in rd[0] or "Tổng cộng" in rd[0])
        for c in range(ncols):
            tr.append(_cell(rd[c] if c < len(rd) else "", widths[c], aligns[c], bg, is_tot, "000000"))
        tbl.append(tr)
    return tbl


def _image_para(doc, img_path: Path, max_w: float = 14.5, max_h: float = 11.0) -> OxmlElement:
    with Image.open(img_path) as im:
        w_px, h_px = im.size
    ratio = h_px / max(1, w_px)
    w_cm = max_w if max_w * ratio <= max_h else max_h / max(0.01, ratio)
    p = doc.add_paragraph()
    p.alignment = 1
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.space_before = Cm(0.18)
    p.paragraph_format.space_after = Cm(0.08)
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(str(img_path), width=Cm(w_cm))
    el = p._p
    el.getparent().remove(el)
    return el


def collect_toc_metadata(md_text: str) -> tuple[list[tuple[str, str, str]], list[tuple[str, str, str]], list[tuple[str, str, str]]]:
    """Collect TOC, List of Figures, and List of Tables entries directly from Markdown source."""
    toc_entries: list[tuple[str, str, str]] = []
    fig_entries: list[tuple[str, str, str]] = []
    tbl_entries: list[tuple[str, str, str]] = []
    strip_md = lambda s: re.sub(r"\*\*|`|(?<!\*)\*(?!\*)", "", s).strip()
    in_chapter = False
    for title, lines in split_top_sections(md_text):
        if m := re.match(r"^Chương\s+(\d+)\.\s*(.+)$", title, re.I):
            in_chapter = True
            toc_entries.append(("TOC1", f"Chương {m.group(1)}.\t{m.group(2).strip()}", "..."))
        else:
            in_chapter = False
        for raw in lines:
            s = raw.strip()
            if not s:
                continue
            if in_chapter and s.startswith("## "):
                toc_entries.append(("TOC2", strip_md(s[3:]), "..."))
            elif in_chapter and s.startswith("### "):
                toc_entries.append(("TOC3", strip_md(s[4:]), "..."))
            elif m := IMG_MARKER_RE.match(s):
                fig_entries.append(("TableofFigures", f"Hình {m.group(1)}.{m.group(2)}: {strip_md(m.group(3))}", "..."))
            elif m := TBL_CAPTION_RE.match(s):
                tbl_entries.append(("TableofFigures", f"Bảng {m.group(1)}.{m.group(2)}: {strip_md(m.group(3))}", "..."))
    return toc_entries, fig_entries, tbl_entries


def render_blocks(doc, lines: list[str], root: Path, ch_num: int = 0,
                  citation_map: dict[int, str] | None = None,
                  unnumbered_headings: bool = False) -> tuple[list[OxmlElement], int, int]:
    elems, imgs, tbls, i = [], 0, 0, 0
    while i < len(lines):
        s = lines[i].strip()
        if not s or s == "---":
            i += 1; continue
        if unnumbered_headings and (s.startswith("## ") or s.startswith("### ") or s.startswith("#### ")):
            htxt = re.sub(r"^#+\s*", "", s).strip()
            p = make_styled_paragraph(htxt, align="left", first_indent=0, keep_next=True, size_pt=13.0, bold=True)
            p.find(qn("w:pPr")).append(parse_xml(f'<w:spacing {nsdecls("w")} w:before="140" w:after="60"/>'))
            elems.append(p)
            i += 1; continue
        for prefix, st in (("#### ", "Heading4"), ("### ", "Heading3"), ("## ", "Heading2")):
            if s.startswith(prefix):
                elems.append(make_styled_paragraph(HEADING_NUM_PREFIX.sub("", s[len(prefix):].strip()), st, keep_next=True, bold=True))
                i += 1; break
        else:
            if m := IMG_MARKER_RE.match(s):
                ip = root / m.group(4)
                if not ip.is_file():
                    raise FileNotFoundError(f"Missing image: {ip}")
                elems.extend((_image_para(doc, ip), make_caption_element("Hình", int(m.group(1)) or ch_num, int(m.group(2)), m.group(3))))
                imgs += 1; i += 1
            elif m := TBL_CAPTION_RE.match(s):
                elems.append(make_caption_element("Bảng", int(m.group(1)) or ch_num, int(m.group(2)), m.group(3), keep_next=True))
                i += 1
            elif s.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:\-|]+\|$", lines[i + 1].strip()):
                hdr = [c.strip() for c in s.strip("|").split("|")]
                sep = [c.strip() for c in lines[i + 1].strip().strip("|").split("|")]
                al = ["center" if c.startswith(":") and c.endswith(":") else ("right" if c.endswith(":") else "") for c in sep]
                rows, j = [], i + 2
                while j < len(lines) and lines[j].strip().startswith("|"):
                    rows.append([c.strip() for c in lines[j].strip().strip("|").split("|")])
                    j += 1
                elems.append(_build_table(hdr, rows, al, citation_map=citation_map))
                tbls += 1; i = j
            elif s.startswith("- "):
                runs = [make_text_run("•  ", 13.0)] + parse_inline_runs(s[2:].strip(), 13.0, citation_map=citation_map)
                elems.append(make_styled_paragraph("", align="both", first_indent=0, left_indent=567, raw_runs=runs))
                i += 1
            elif m := re.match(r"^(\d+\.)\s+(.+)$", s):
                runs = [make_text_run(f"{m.group(1)}  ", 13.0, bold=True)] + parse_inline_runs(m.group(2), 13.0, citation_map=citation_map)
                elems.append(make_styled_paragraph("", align="both", first_indent=0, left_indent=567, raw_runs=runs))
                i += 1
            else:
                elems.append(make_styled_paragraph(s, align="both", citation_map=citation_map))
                i += 1
    return elems, imgs, tbls


def verify_docx_coverage(docx_path: Path, md_text: str) -> list[str]:
    """Return list of Markdown lines/cells missing from compiled Word document."""
    doc = Document(str(docx_path))
    blob = "\n".join([p.text for p in doc.paragraphs] + [c.text for t in doc.tables for r in t.rows for c in r.cells])
    strip = lambda s: re.sub(r"\*\*|`|(?<!\*)\*(?!\*)", "", re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1 (\2)", s)).strip()
    missing: list[str] = []
    for raw in re.sub(r"<!--.*?-->", "", md_text, flags=re.S).splitlines():
        s = raw.strip()
        if not s or s == "---":
            continue
        if m := IMG_MARKER_RE.match(s):
            chk = strip(m.group(3))
            if chk not in blob:
                missing.append(chk[:70])
            continue
        if m := TBL_CAPTION_RE.match(s):
            chk = strip(m.group(3))
            if chk not in blob:
                missing.append(chk[:70])
            continue
        parts = s.strip("|").split("|") if s.startswith("|") else [HEADING_NUM_PREFIX.sub("", re.sub(r"^(#+ |- |\d+\.\s+)", "", s))]
        for p in parts:
            c = strip(p)
            if c and not re.fullmatch(r":?-+:?", c) and c not in blob:
                missing.append(c[:70])
    return missing
