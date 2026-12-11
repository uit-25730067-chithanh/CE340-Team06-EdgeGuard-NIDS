#!/usr/bin/env python3
"""Biên dịch báo cáo đồ án CE340 (.docx) trực tiếp từ biểu mẫu của ThS. Phan Đình Duy.

Cách chạy từ thư mục gốc repo đồ án:
    python3 scripts/generate_report_docx.py

Giữ nguyên 100% khung bìa, 10 sections, lề trang, style Heading1..4 tự đánh số,
Mục lục/Danh mục hình/Danh mục bảng động và nhúng IEEE Bibliography XML.
Không tự động chuyển sang PDF (việc của người nộp trên Microsoft Word).
"""

from __future__ import annotations

import argparse
import copy
import re
import sys
from pathlib import Path
import yaml
from docx import Document
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

from report_docx_blocks import HEADING_NUM_PREFIX, collect_toc_metadata, make_styled_paragraph, render_blocks, split_top_sections, verify_docx_coverage
from report_docx_xml import (
    add_bookmark_to_paragraph, collect_footnotes, configure_template_defaults,
    inject_bibliography_xml, inject_footnotes_xml, make_compact_footnote_map,
    make_populated_toc_paragraphs, make_text_run, parse_ieee_references, parse_inline_runs,
)

ROOT = SCRIPT_DIR.parent
DEFAULT_TEMPLATE = ROOT / "docs" / "templates" / "4_mau_bao_cao_do_an.docx"
DEFAULT_MD = ROOT / "docs" / "academic" / "4-bao-cao-do-an.md"
DEFAULT_META = ROOT / "docs" / "academic" / "4-bao-cao-meta.yaml"
DEFAULT_OUT = ROOT / "docs" / "CE340_Bao_cao_do_an.docx"


def _replace_para_text(p_el: OxmlElement, new_text: str, size_pt: float | None = None) -> None:
    runs = p_el.findall(qn("w:r"))
    rpr = copy.deepcopy(runs[0].find(qn("w:rPr"))) if runs and runs[0].find(qn("w:rPr")) is not None else None
    if rpr is not None and size_pt is not None:
        sz_val = str(int(round(size_pt * 2)))
        for tag in ("w:sz", "w:szCs"):
            el = rpr.find(qn(tag))
            if el is None:
                el = OxmlElement(tag)
                rpr.append(el)
            el.set(qn("w:val"), sz_val)
    for c in list(p_el):
        if c.tag != qn("w:pPr"):
            p_el.remove(c)
    for idx, line in enumerate(new_text.split("\n")):
        r = OxmlElement("w:r")
        if rpr is not None:
            r.append(copy.deepcopy(rpr))
        if idx > 0:
            r.append(OxmlElement("w:br"))
        t = OxmlElement("w:t")
        t.set(qn("xml:space"), "preserve")
        t.text = line
        r.append(t)
        p_el.append(r)


def _trim_cover_blanks(sec_paras: list[OxmlElement], body: OxmlElement, target_remove: int) -> None:
    """Drop excess empty paragraphs in cover sections so multi-line titles keep 1 page per cover."""
    blank_runs: list[list[OxmlElement]] = []
    cur: list[OxmlElement] = []
    for p in sec_paras:
        if p.find(f"{qn('w:pPr')}/{qn('w:sectPr')}") is not None:
            continue
        txt = "".join(t.text or "" for t in p.findall(f".//{qn('w:t')}")).strip()
        if not txt:
            cur.append(p)
        else:
            if cur:
                blank_runs.append(cur)
                cur = []
    if cur:
        blank_runs.append(cur)
    removed = 0
    # Trim largest blank gap first (above city_year), preserving at least 1 blank line per gap
    for run in sorted(blank_runs, key=len, reverse=True):
        while len(run) > 1 and removed < target_remove:
            victim = run.pop()
            body.remove(victim)
            removed += 1


def _insert_cover_logo(doc: Document, anchor_p: OxmlElement, logo_path: Path, width_cm: float = 2.6) -> OxmlElement:
    """Create a centered cover logo paragraph right after `anchor_p` without first-line indent."""
    p = doc.add_paragraph()
    p.alignment = 1
    pf = p.paragraph_format
    pf.first_line_indent = Cm(0)
    pf.left_indent = Cm(0)
    pf.right_indent = Cm(0)
    pf.space_before = Cm(0.25)
    pf.space_after = Cm(0.35)
    p.add_run().add_picture(str(logo_path), width=Cm(width_cm))
    el = p._p
    el.getparent().remove(el)
    anchor_p.addnext(el)
    return el


def _fill_covers(doc: Document, body: OxmlElement, meta: dict, root: Path) -> None:
    students = meta.get("students", [])
    outer = "\n".join(s["name"].upper() for s in students)
    inner = "\n".join(f"{s['name'].upper()} - {s['id']}" for s in students)
    logo_rel = meta.get("logo")
    logo_path = (root / logo_rel) if logo_rel else None
    has_logo = bool(logo_path and logo_path.is_file())
    sect_idx = 0
    sec_paras: list[list[OxmlElement]] = [[], []]
    for child in list(body):
        if child.tag != qn("w:p"):
            continue
        txt = "".join(t.text or "" for t in child.findall(f".//{qn('w:t')}")).strip()
        if sect_idx < 2:
            sec_paras[sect_idx].append(child)
            ppr = child.find(qn("w:pPr"))
            if txt and ppr is not None:
                ind = ppr.find(qn("w:ind"))
                if ind is None:
                    ind = OxmlElement("w:ind")
                    ppr.append(ind)
                ind.set(qn("w:firstLine"), "0")
                ind.set(qn("w:left"), "0")
                ind.set(qn("w:right"), "0")
            if txt.startswith("ĐẠI HỌC QUỐC GIA"):
                _replace_para_text(child, txt)
            elif txt in ("KHOA KHOA HỌC MÁY TÍNH", "TRUNG TÂM PHÁT TRIỂN CÔNG NGHỆ THÔNG TIN"):
                if ppr is not None:
                    tabs = ppr.find(qn("w:tabs"))
                    if tabs is not None:
                        ppr.remove(tabs)
                    jc = ppr.find(qn("w:jc"))
                    if jc is None:
                        jc = OxmlElement("w:jc")
                        ppr.append(jc)
                    jc.set(qn("w:val"), "center")
                _replace_para_text(child, meta["faculty"])
                if has_logo:
                    sec_paras[sect_idx].append(_insert_cover_logo(doc, child, logo_path))
            elif "<TÊN SINH VIÊN>" in txt and "<MÃ SINH VIÊN>" not in txt:
                _replace_para_text(child, outer)
            elif "<TÊN SINH VIÊN>" in txt and "<MÃ SINH VIÊN>" in txt:
                _replace_para_text(child, inner)
            elif "<TÊN ĐỒ ÁN" in txt:
                _replace_para_text(child, meta["title_vi"], size_pt=15.0)
            elif "<Tên Tiếng Anh>" in txt:
                _replace_para_text(child, meta["title_en"], size_pt=15.0)
            elif "CỬ NHÂN NGÀNH" in txt:
                if meta.get("major"):
                    _replace_para_text(child, meta["major"], size_pt=14.0)
                elif child.find(f"{qn('w:pPr')}/{qn('w:sectPr')}") is None:
                    sec_paras[sect_idx].pop()
                    body.remove(child)
            elif txt == "PHAN ĐÌNH DUY":
                _replace_para_text(child, meta["instructor"])
            elif txt.startswith("TP. HỒ CHÍ MINH"):
                _replace_para_text(child, meta["city_year"])
        if child.find(f"{qn('w:pPr')}/{qn('w:sectPr')}") is not None:
            sect_idx += 1
            if sect_idx >= 2:
                break
    _trim_cover_blanks(sec_paras[0], body, target_remove=9 if has_logo else 7)
    _trim_cover_blanks(sec_paras[1], body, target_remove=8 if has_logo else 6)


def _clear_slot(body: OxmlElement, prev_a: OxmlElement, end_a: OxmlElement) -> None:
    kids = list(body)
    for el in kids[kids.index(prev_a) + 1 : kids.index(end_a)]:
        body.remove(el)
    if end_a.tag == qn("w:p"):
        for c in list(end_a):
            if c.tag != qn("w:pPr"):
                end_a.remove(c)


def build_report(template: Path = DEFAULT_TEMPLATE, md_path: Path = DEFAULT_MD,
                 meta_path: Path = DEFAULT_META, out_path: Path = DEFAULT_OUT,
                 native_citations: bool = True) -> dict:
    meta = yaml.safe_load(meta_path.read_text(encoding="utf-8"))
    raw_md_text = md_path.read_text(encoding="utf-8")
    md_text, fn_defs = collect_footnotes(raw_md_text)
    doc = Document(str(template))
    configure_template_defaults(doc)
    body = doc.element.body
    _fill_covers(doc, body, meta, ROOT)

    by_key, chapters = {}, {}
    for title, lines in split_top_sections(md_text):
        if m := re.match(r"^Chương\s+(\d+)\.\s*(.+)$", title, re.I):
            chapters[int(m.group(1))] = (m.group(2).strip(), lines)
        else:
            by_key[title.upper()] = (title, lines)

    refs = parse_ieee_references(by_key.get("TÀI LIỆU THAM KHẢO", ("", []))[1])
    fn_state = {"defs": fn_defs, "ref_notes": make_compact_footnote_map(refs), "seen_in_subsec": set(), "active": []}
    cmap = {r["num"]: r["tag"] for r in refs} if native_citations else None
    anchors = [c for c in body if c.tag == qn("w:p") and c.find(f"{qn('w:pPr')}/{qn('w:sectPr')}") is not None] + [body[-1]]
    if len(anchors) != 10:
        raise RuntimeError(f"Expected 10 sections in template, found {len(anchors)}")

    def _put(slot_end: OxmlElement, elems: list[OxmlElement]) -> None:
        for el in elems:
            slot_end.addprevious(el)

    toc_entries, fig_entries, tbl_entries = collect_toc_metadata(md_text)

    _clear_slot(body, anchors[1], anchors[2])
    sec3 = [make_styled_paragraph("MỤC LỤC", "Title", align="center", first_indent=0, bold=True, size_pt=14.0)]
    sec3.extend(make_populated_toc_paragraphs(
        'TOC \\o "1-4" \\h \\z \\u', toc_entries, "TOC1",
        "Nhấn chuột phải -> Update Field -> Update entire table để cập nhật Mục lục tự động.",
    ))
    _put(anchors[2], sec3)

    _clear_slot(body, anchors[2], anchors[3])
    sec4 = [make_styled_paragraph("DANH MỤC HÌNH VẼ", "Title", align="center", first_indent=0, bold=True, size_pt=14.0)]
    sec4.extend(make_populated_toc_paragraphs(
        'TOC \\h \\z \\c "Hình"', fig_entries, "TableofFigures",
        "Nhấn chuột phải -> Update Field để cập nhật Danh mục hình vẽ tự động.",
    ))
    _put(anchors[3], sec4)

    _clear_slot(body, anchors[3], anchors[4])
    sec5 = [make_styled_paragraph("DANH MỤC BẢNG", "Title", align="center", first_indent=0, bold=True, size_pt=14.0)]
    sec5.extend(make_populated_toc_paragraphs(
        'TOC \\h \\z \\c "Bảng"', tbl_entries, "TableofFigures",
        "Nhấn chuột phải -> Update Field để cập nhật Danh mục bảng tự động.",
    ))
    _put(anchors[4], sec5)

    imgs = tbls = 0
    _clear_slot(body, anchors[4], anchors[5])
    sec6 = [make_styled_paragraph("DANH MỤC TỪ VIẾT TẮT", "Title", align="center", first_indent=0, bold=True, size_pt=14.0)]
    el, ni, nt = render_blocks(doc, by_key["DANH MỤC TỪ VIẾT TẮT"][1], ROOT)
    sec6.extend(el); imgs += ni; tbls += nt
    _put(anchors[5], sec6)

    _clear_slot(body, anchors[5], anchors[6])
    sec7 = []
    for k_idx, k in enumerate(("TÓM TẮT ĐỒ ÁN", "MỞ ĐẦU")):
        sec7.append(make_styled_paragraph(k, "Title", align="center", first_indent=0, page_break=(k_idx > 0), bold=True, size_pt=14.0))
        el, ni, nt = render_blocks(doc, by_key[k][1], ROOT, citation_map=cmap, footnote_state=fn_state)
        sec7.extend(el); imgs += ni; tbls += nt
    sec7.append(make_styled_paragraph(HEADING_NUM_PREFIX.sub("", chapters[1][0]), "Heading1", align="center", first_indent=0, left_indent=0, hanging=0, page_break=True, keep_next=True, bold=True, size_pt=14.0))
    el, ni, nt = render_blocks(doc, chapters[1][1], ROOT, 1, cmap, footnote_state=fn_state)
    sec7.extend(el); imgs += ni; tbls += nt
    _put(anchors[6], sec7)

    _clear_slot(body, anchors[6], anchors[7])
    sec8 = [make_styled_paragraph(HEADING_NUM_PREFIX.sub("", chapters[2][0]), "Heading1", align="center", first_indent=0, left_indent=0, hanging=0, keep_next=True, bold=True, size_pt=14.0)]
    el, ni, nt = render_blocks(doc, chapters[2][1], ROOT, 2, cmap, footnote_state=fn_state)
    sec8.extend(el); imgs += ni; tbls += nt
    _put(anchors[7], sec8)

    _clear_slot(body, anchors[7], anchors[8])
    sec9 = []
    for pos, ch in enumerate((3, 4, 5)):
        sec9.append(make_styled_paragraph(HEADING_NUM_PREFIX.sub("", chapters[ch][0]), "Heading1", align="center", first_indent=0, left_indent=0, hanging=0, page_break=(pos > 0), keep_next=True, bold=True, size_pt=14.0))
        el, ni, nt = render_blocks(doc, chapters[ch][1], ROOT, ch, cmap, footnote_state=fn_state)
        sec9.extend(el); imgs += ni; tbls += nt
    _put(anchors[8], sec9)

    _clear_slot(body, anchors[8], anchors[9])
    sec10 = [make_styled_paragraph("TÀI LIỆU THAM KHẢO", "Title", align="center", first_indent=0, bold=True, size_pt=14.0)]
    for ref in refs:
        runs = [make_text_run(f"[{ref['num']}] ", 13.0, bold=True)] + parse_inline_runs(ref["raw_text"], 13.0, link_citations=False)
        ref_p = make_styled_paragraph("", align="both", left_indent=420, hanging=420, raw_runs=runs)
        add_bookmark_to_paragraph(ref_p, f"ref_{ref['num']}", 1000 + ref["num"])
        sec10.append(ref_p)
    if "PHỤ LỤC" in by_key:
        sec10.append(make_styled_paragraph("PHỤ LỤC", "Title", align="center", first_indent=0, page_break=True, bold=True, size_pt=14.0))
        el, ni, nt = render_blocks(doc, by_key["PHỤ LỤC"][1], ROOT, unnumbered_headings=True, footnote_state=fn_state)
        sec10.extend(el); imgs += ni; tbls += nt
    _put(anchors[9], sec10)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out_path))
    bib_ok = inject_bibliography_xml(str(out_path), refs) if native_citations else False
    fn_ok = inject_footnotes_xml(str(out_path), fn_state["active"])
    missing = verify_docx_coverage(out_path, raw_md_text)
    if missing:
        raise RuntimeError(f"Missing {len(missing)} Markdown items in DOCX: {missing[:5]}")
    return {"output": str(out_path), "images": imgs, "tables": tbls, "references": len(refs), "footnotes": len(fn_state["active"]), "bib_xml": bib_ok, "footnotes_xml": fn_ok}


def main() -> int:
    ap = argparse.ArgumentParser(description="Generate CE340 final report .docx from instructor template.")
    ap.add_argument("--template", type=Path, default=DEFAULT_TEMPLATE)
    ap.add_argument("--input", type=Path, default=DEFAULT_MD)
    ap.add_argument("--meta", type=Path, default=DEFAULT_META)
    ap.add_argument("--output", type=Path, default=DEFAULT_OUT)
    ap.add_argument("--no-native-citations", action="store_true")
    args = ap.parse_args()
    stats = build_report(args.template, args.input, args.meta, args.output, not args.no_native_citations)
    print(f"[OK] Generated {stats['output']} | images={stats['images']} tables={stats['tables']} refs={stats['references']} footnotes={stats['footnotes']} bib_xml={stats['bib_xml']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
