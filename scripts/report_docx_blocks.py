"""Markdown section parser, styled table builder, and coverage verifier for CE340 report."""

from __future__ import annotations

import os
import re
from pathlib import Path
from PIL import Image
from docx import Document
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm

from report_docx_xml import collect_footnotes, make_caption_element, make_text_run, parse_inline_runs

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
    footnote_state: dict | None = None,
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
    p.extend(raw_runs if raw_runs is not None else parse_inline_runs(text, size_pt, bold, italic, citation_map, footnote_state))
    return p


def _protect_units(text: str) -> str:
    """Chèn NBSP trước đơn vị, ± và trong cặp [a; b] hoặc cụm 2 từ để tránh rớt hàng lẻ."""
    nb = "\u00A0"
    out = re.sub(r"(\d)\s+(±|µs|ms|mW|MB|KB|GB|fps|luồng(?:/s)?|gói/s|lần|seed|B|%)\b", rf"\1{nb}\2", text)
    out = re.sub(r"(\d)\s+s\b", rf"\1{nb}s", out)
    out = re.sub(r"±\s+(\d)", rf"±{nb}\1", out)
    out = re.sub(r"(\d[\d,\.]*)\s+-\s+(\d[\d,\.]*%?)", rf"\1{nb}-{nb}\2", out)
    out = re.sub(r"\[(\d[\d,\.]*);\s+(\d[\d,\.]*)\]", rf"[\1;{nb}\2]", out)
    for a, b in (
        ("mở", "rộng"), ("tỷ", "lệ"), ("đóng", "góp"), ("từ", "viết"), ("viết", "tắt"),
        ("nền", "tảng"), ("phần", "cứng"), ("mục", "tiêu"), ("kích", "thước"), ("bộ", "nhớ"),
    ):
        out = re.sub(
            rf"\b({a})\s+({b})\b",
            lambda m: f"{m.group(1)}{nb}{m.group(2)}",
            out,
            flags=re.IGNORECASE,
        )
    return out


_FONT_CACHE: dict[tuple[float, bool], object] = {}


def _measure_pt(text: str, pt: float, bold: bool = False) -> float:
    clean = text.replace("\u00A0", " ")
    if not clean:
        return 0.0
    key = (round(pt, 1), bold)
    font = _FONT_CACHE.get(key)
    if font is None and key not in _FONT_CACHE:
        try:
            from PIL import ImageFont
            win_fonts = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"
            cands = (
                ["/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf", "/Library/Fonts/Times New Roman Bold.ttf",
                 str(win_fonts / "timesbd.ttf"), "/usr/share/fonts/truetype/msttcorefonts/Times_New_Roman_Bold.ttf"]
                if bold else
                ["/System/Library/Fonts/Supplemental/Times New Roman.ttf", "/Library/Fonts/Times New Roman.ttf",
                 str(win_fonts / "times.ttf"), "/usr/share/fonts/truetype/msttcorefonts/Times_New_Roman.ttf"]
            )
            found = next((p for p in cands if Path(p).is_file()), None)
            font = ImageFont.truetype(found, int(round(pt * 10))) if found else False
        except Exception:
            font = False
        _FONT_CACHE[key] = font
    if font:
        return font.getlength(clean) / 10.0
    return len(clean) * pt * (0.53 if bold else 0.48)


def _build_table(header: list[str], rows: list[list[str]], col_aligns: list[str],
                 total_twips: int = 8788, citation_map: dict[int, str] | None = None,
                 footnote_state: dict | None = None) -> OxmlElement:
    ncols = len(header)
    table_pt = 10.0 if ncols >= 7 else (10.5 if ncols >= 5 else 11.0)
    total_pt = total_twips / 20.0
    pad_pt = 9.5  # 150 dxa left+right margins (7.5pt) + ~2pt safety
    strip = lambda s: re.sub(r"\*\*|`|(?<!\*)\*(?!\*)", "", re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", s)).strip()

    hard_mins, soft_mins, desired_pts = [], [], []
    for c in range(ncols):
        hdr = strip(header[c])
        vals = [strip(r[c]) for r in rows if c < len(r)]
        is_stt = c == 0 and hdr.upper() in ("STT", "#")
        if is_stt:
            stt_w = max(_measure_pt(hdr, table_pt, True), *(_measure_pt(v, table_pt, False) for v in vals if v)) + pad_pt
            w_s = max(26.0, stt_w)
            hard_mins.append(w_s)
            soft_mins.append(w_s)
            desired_pts.append(w_s + 1.5)
            continue
        toks = [(t, i == 0) for i, cell in enumerate([hdr] + vals) for part in _protect_units(cell).split()
                for t in (re.split(r"(?<=/)|_", part) if ("/" in part or len(part) > 22) else [part]) if t]
        max_tok = min(total_pt * 0.26, max((_measure_pt(tok, table_pt, is_h) for tok, is_h in toks), default=14.0))
        hdr_w = _measure_pt(hdr, table_pt, True)
        short_w = max((_measure_pt(_protect_units(v), table_pt, False) for v in vals if len(v) <= 18), default=0.0)
        atomic_hdr = hdr_w if len(hdr.split()) <= 3 and hdr_w <= total_pt * 0.24 else 0.0
        hdr_two = min(total_pt * 0.28, hdr_w * 0.62) if len(hdr.split()) >= 4 else 0.0
        v_widths = sorted(_measure_pt(v, table_pt, False) + pad_pt for v in vals if v) or [pad_pt]
        avg_w = sum(v_widths) / len(v_widths)
        p85_w = v_widths[min(len(v_widths) - 1, int(len(v_widths) * 0.85))]
        label_floor = min(total_pt * 0.27, p85_w * 0.64) if (c == 0 and ncols <= 5) else min(100.0, avg_w * 0.56)
        hard_min = max(max_tok + pad_pt, (short_w + pad_pt) if short_w <= total_pt * 0.20 else 0.0)
        soft_min = max(hard_min, atomic_hdr + pad_pt, hdr_two + pad_pt, label_floor)
        des_pt = max(soft_min, hdr_w + pad_pt, avg_w * 0.65 + p85_w * 0.35)
        hard_mins.append(hard_min)
        soft_mins.append(soft_min)
        desired_pts.append(des_pt)

    if sum(hard_mins) >= total_pt:
        scale = total_pt / sum(hard_mins)
        pts = [h * scale for h in hard_mins]
    elif sum(soft_mins) >= total_pt:
        rem = total_pt - sum(hard_mins)
        need = [max(0.0, s - h) for s, h in zip(soft_mins, hard_mins)]
        n_sum = sum(need) or 1.0
        pts = [h + rem * (n / n_sum) for h, n in zip(hard_mins, need)]
    else:
        rem = total_pt - sum(soft_mins)
        excess = [max(0.0, d - s) for d, s in zip(desired_pts, soft_mins)]
        ex_sum = sum(excess) or 1.0
        pts = [s + rem * (e / ex_sum) for s, e in zip(soft_mins, excess)]

    widths = [int(round(w * 20.0)) for w in pts]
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
        f'<w:top w:val="single" w:sz="6" w:space="0" w:color="595959"/>'
        f'<w:bottom w:val="single" w:sz="6" w:space="0" w:color="595959"/>'
        f'<w:left w:val="single" w:sz="4" w:space="0" w:color="BFBFBF"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="BFBFBF"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="BFBFBF"/>'
        f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="BFBFBF"/>'
        f'</w:tblBorders><w:tblCellMar><w:top w:w="65" w:type="dxa"/><w:bottom w:w="65" w:type="dxa"/>'
        f'<w:left w:w="75" w:type="dxa"/><w:right w:w="75" w:type="dxa"/></w:tblCellMar></w:tblPr>'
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
        runs = parse_inline_runs(_protect_units(txt.strip()), table_pt, bold=bld, citation_map=citation_map, footnote_state=footnote_state)
        if col != "000000":
            for r in runs:
                rpr = r.find(qn("w:rPr"))
                ce = rpr.find(qn("w:color")) if rpr is not None else None
                if ce is not None:
                    ce.set(qn("w:val"), col)
        p.extend(runs)
        tc.append(p)
        return tc

    htr = OxmlElement("w:tr")
    htr.append(parse_xml(f'<w:trPr {nsdecls("w")}><w:cantSplit/><w:tblHeader/></w:trPr>'))
    for c, h in enumerate(header):
        htr.append(_cell(h, widths[c], "center", "CCCCCC", True, "000000"))
    tbl.append(htr)
    for rd in rows:
        tr = OxmlElement("w:tr")
        tr.append(parse_xml(f'<w:trPr {nsdecls("w")}><w:cantSplit/></w:trPr>'))
        is_tot = bool(rd) and ("**Tổng" in rd[0] or "Tổng cộng" in rd[0])
        for c in range(ncols):
            tr.append(_cell(rd[c] if c < len(rd) else "", widths[c], aligns[c], None, is_tot, "000000"))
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
                  unnumbered_headings: bool = False,
                  footnote_state: dict | None = None) -> tuple[list[OxmlElement], int, int]:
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
                if prefix in ("## ", "### ") and footnote_state is not None:
                    footnote_state["seen_in_subsec"] = set()
                elems.append(make_styled_paragraph(
                    HEADING_NUM_PREFIX.sub("", s[len(prefix):].strip()),
                    st, first_indent=0, left_indent=0, hanging=0, keep_next=True, bold=True,
                ))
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
                elems.append(_build_table(hdr, rows, al, citation_map=citation_map, footnote_state=footnote_state))
                if footnote_state is not None:
                    footnote_state["seen_in_subsec"] = set()
                tbls += 1; i = j
            elif s.startswith("- "):
                runs = [make_text_run("•  ", 13.0)] + parse_inline_runs(s[2:].strip(), 13.0, citation_map=citation_map, footnote_state=footnote_state)
                bp = make_styled_paragraph("", align="both", first_indent=0, left_indent=567, raw_runs=runs)
                bp.find(qn("w:pPr")).append(parse_xml(f'<w:spacing {nsdecls("w")} w:after="60" w:line="320" w:lineRule="auto"/>'))
                elems.append(bp)
                i += 1
            elif m := re.match(r"^(\d+\.)\s+(.+)$", s):
                runs = [make_text_run(f"{m.group(1)}  ", 13.0, bold=True)] + parse_inline_runs(m.group(2), 13.0, citation_map=citation_map, footnote_state=footnote_state)
                bp = make_styled_paragraph("", align="both", first_indent=0, left_indent=567, raw_runs=runs)
                bp.find(qn("w:pPr")).append(parse_xml(f'<w:spacing {nsdecls("w")} w:after="60" w:line="320" w:lineRule="auto"/>'))
                elems.append(bp)
                i += 1
            else:
                nxt_line = lines[i + 1].strip() if i + 1 < len(lines) else ""
                kn = s.endswith(":") and (nxt_line.startswith(("- ", "|", "1.")) or not nxt_line)
                elems.append(make_styled_paragraph(s, align="both", keep_next=kn, citation_map=citation_map, footnote_state=footnote_state))
                i += 1
    return elems, imgs, tbls


def verify_docx_coverage(docx_path: Path, md_text: str) -> list[str]:
    """Return list of Markdown lines/cells missing from compiled Word document."""
    import xml.etree.ElementTree as ET
    import zipfile
    doc = Document(str(docx_path))
    raw_blob = "\n".join([p.text for p in doc.paragraphs] + [c.text for t in doc.tables for r in t.rows for c in r.cells])
    fn_text_blob = ""
    with zipfile.ZipFile(docx_path, "r") as z:
        if "word/footnotes.xml" in z.namelist():
            fn_root = ET.fromstring(z.read("word/footnotes.xml"))
            fn_text_blob = re.sub(r"\s+", " ", "".join(
                t.text or "" for t in fn_root.findall(".//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t")
            ).replace("\u00A0", " "))
    _norm = lambda x: re.sub(r"\s+", " ", x.replace("\u00A0", " ")).replace("< 3 s", "< 3s")
    blob = _norm(raw_blob)
    def _strip(s: str) -> str:
        s = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1 (\2)", s)
        s = re.sub(r"\[\^\d+\]", "", s)
        s = re.sub(r"\*\*([^*]+)\*\*", r"\1", s)
        s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"\1", s)
        return _norm(s.replace("`", "")).strip()
    body_md, fn_defs = collect_footnotes(re.sub(r"<!--.*?-->", "", md_text, flags=re.S))
    missing: list[str] = []
    for key, ftxt in fn_defs.items():
        chk = _strip(ftxt)
        if chk and chk not in fn_text_blob:
            missing.append(f"[^{key}]: {chk[:60]}")
    for raw in body_md.splitlines():
        s = raw.strip()
        if not s or s == "---":
            continue
        if m := IMG_MARKER_RE.match(s):
            chk = _strip(m.group(3))
            if chk not in blob:
                missing.append(chk[:70])
            continue
        if m := TBL_CAPTION_RE.match(s):
            chk = _strip(m.group(3))
            if chk not in blob:
                missing.append(chk[:70])
            continue
        parts = s.strip("|").split("|") if s.startswith("|") else [HEADING_NUM_PREFIX.sub("", re.sub(r"^(#+ |- |\d+\.\s+)", "", s))]
        for p in parts:
            c = _strip(p)
            if c and not re.fullmatch(r":?-+:?", c) and c not in blob:
                missing.append(c[:70])
    return missing
