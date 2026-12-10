"""Cập nhật Đề cương chi tiết (.docx) từ docs/academic/1-de-cuong-chi-tiet.md, bảo toàn định dạng và chữ ký gốc.

Chạy từ thư mục gốc repo:
    python3 scripts/generate_de_cuong_docx.py
"""
import argparse
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

from weekly_docx_lib import BASE_PT, runs, set_cell_shading, set_table_cell_margins

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MD = ROOT / "docs" / "academic" / "1-de-cuong-chi-tiet.md"
DEFAULT_DOCX = ROOT / "docs" / "academic" / "1_de_cuong_chi_tiet.docx"


def _clear_cell_paragraphs(cell) -> None:
    tc = cell._tc
    for child in list(tc):
        if child.tag not in (qn("w:tcPr"), qn("w:tbl")):
            tc.remove(child)


def _set_run_black(r) -> None:
    rpr = r.find(qn("w:rPr"))
    if rpr is not None and rpr.find(qn("w:color")) is None:
        c = OxmlElement("w:color")
        c.set(qn("w:val"), "000000")
        rpr.append(c)


def _add_p(container, text: str, size: float = BASE_PT, bold: bool = False,
           italic: bool = False, align=WD_ALIGN_PARAGRAPH.JUSTIFY,
           sb_pt: float = 0.0, sa_pt: float = 4.0, line_sp: float = 1.25,
           left_cm: float = 0.0, font_mono: bool = False, insert_before=None):
    p = container.add_paragraph()
    if insert_before is not None:
        insert_before._tbl.addprevious(p._p)
    p.alignment = align
    fmt = p.paragraph_format
    fmt.space_before = Pt(sb_pt)
    fmt.space_after = Pt(sa_pt)
    fmt.line_spacing = 1.0 if font_mono else line_sp
    if left_cm > 0:
        fmt.left_indent = Cm(left_cm)
    if text:
        if font_mono:
            r = OxmlElement("w:r")
            rpr = OxmlElement("w:rPr")
            rf = OxmlElement("w:rFonts")
            for k in ("ascii", "hAnsi", "cs", "eastAsia"):
                rf.set(qn(f"w:{k}"), "Courier New")
            rpr.append(rf)
            for tag in ("w:sz", "w:szCs"):
                sz = OxmlElement(tag)
                sz.set(qn("w:val"), str(int(round(size * 2))))
                rpr.append(sz)
            r.append(rpr)
            t = OxmlElement("w:t")
            t.set(qn("xml:space"), "preserve")
            t.text = text
            r.append(t)
            _set_run_black(r)
            p._p.append(r)
        else:
            for r in runs(text, size=size, bold=bold, italic=italic):
                _set_run_black(r)
                p._p.append(r)
    return p


def _strip_heading_prefix(s: str) -> str:
    return re.sub(r"^#{1,6}\s+", "", s).strip()


def _render_md_blocks(cell, md_lines: list[str], insert_before=None) -> None:
    i = 0
    while i < len(md_lines):
        raw = md_lines[i]
        s = raw.strip()
        if not s or s == "---":
            i += 1
            continue
        if s.startswith("```"):
            i += 1
            while i < len(md_lines) and not md_lines[i].strip().startswith("```"):
                _add_p(cell, md_lines[i], size=8.5, align=WD_ALIGN_PARAGRAPH.LEFT,
                       sb_pt=0, sa_pt=0, font_mono=True, insert_before=insert_before)
                i += 1
            i += 1
            continue
        if s.startswith("#### "):
            p = _add_p(cell, _strip_heading_prefix(s), size=BASE_PT, bold=True,
                       sb_pt=8.0, sa_pt=4.0, insert_before=insert_before)
            p.paragraph_format.keep_with_next = True
            i += 1
            continue
        if s.startswith("##### "):
            p = _add_p(cell, _strip_heading_prefix(s), size=BASE_PT, bold=True, italic=True,
                       sb_pt=6.0, sa_pt=3.0, insert_before=insert_before)
            p.paragraph_format.keep_with_next = True
            i += 1
            continue
        if s.startswith("|"):
            while i < len(md_lines) and md_lines[i].strip().startswith("|"):
                i += 1
            continue
        if re.match(r"^\s*- ", raw):
            indent = (len(raw) - len(raw.lstrip())) // 2
            parts = [re.sub(r"^\s*- ", "- ", raw).strip()]
            while i + 1 < len(md_lines):
                nxt = md_lines[i + 1]
                if nxt.startswith("  ") and nxt.strip() and not nxt.strip().startswith(("- ", "#")):
                    parts.append(nxt.strip())
                    i += 1
                else:
                    break
            joined = " ".join(parts)
            p = _add_p(cell, joined, size=BASE_PT, sa_pt=4.0,
                       left_cm=0.35 * indent, insert_before=insert_before)
            if re.fullmatch(r"-\s+\*\*[^*]+:\*\*", joined.strip()):
                p.paragraph_format.keep_with_next = True
            i += 1
            continue
        p = _add_p(cell, s, size=BASE_PT, sa_pt=4.5, insert_before=insert_before)
        if s.endswith(":") or re.fullmatch(r"\*\*[^*]+:\*\*", s):
            p.paragraph_format.keep_with_next = True
        i += 1


def _fill_schedule_table(tbl, plan_lines: list[str]) -> None:
    set_table_cell_margins(tbl, top=75, bottom=75, left=100, right=100)
    md_rows = []
    for ln in plan_lines:
        if ln.strip().startswith("|"):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                md_rows.append(cells)
    hdr = md_rows[0]
    hdr_vals = [
        (hdr[0], True, WD_ALIGN_PARAGRAPH.CENTER, 11.0),
        (hdr[1], True, WD_ALIGN_PARAGRAPH.LEFT, 10.5),
        (hdr[2], True, WD_ALIGN_PARAGRAPH.LEFT, 10.5),
        (hdr[4], True, WD_ALIGN_PARAGRAPH.CENTER, 10.5),
        (hdr[3], True, WD_ALIGN_PARAGRAPH.LEFT, 10.5),
    ]
    for ci, (txt, bld, align, sz) in enumerate(hdr_vals):
        cell = tbl.rows[0].cells[ci]
        set_cell_shading(cell, "E2E8F0")
        p = cell.paragraphs[0]
        for ch in list(p._p):
            if ch.tag != qn("w:pPr"):
                p._p.remove(ch)
        p.alignment = align
        p.paragraph_format.line_spacing = 1.2
        p.paragraph_format.space_after = Pt(2)
        for r in runs(txt, size=sz, bold=bld):
            _set_run_black(r)
            p._p.append(r)

    data_rows = md_rows[1:]
    for ri, row_vals in enumerate(data_rows, 1):
        if ri >= len(tbl.rows):
            break
        tr = tbl.rows[ri]
        trPr = tr._tr.get_or_add_trPr()
        if trPr.find(qn("w:cantSplit")) is None:
            trPr.append(OxmlElement("w:cantSplit"))
        w_label, period, task, out, owner = row_vals
        col_vals = [
            (w_label.replace("Tuần ", "").strip("* "), True, WD_ALIGN_PARAGRAPH.CENTER, 11.0),
            (f"{period}", False, WD_ALIGN_PARAGRAPH.LEFT, 10.5),
            (task, False, WD_ALIGN_PARAGRAPH.JUSTIFY, 10.5),
            (owner, False, WD_ALIGN_PARAGRAPH.CENTER, 10.5),
            (out, False, WD_ALIGN_PARAGRAPH.JUSTIFY, 10.5),
        ]
        bg = "F8FAFC" if ri % 2 == 1 else "FFFFFF"
        for ci, (txt, bld, align, sz) in enumerate(col_vals):
            cell = tr.cells[ci]
            set_cell_shading(cell, bg)
            p = cell.paragraphs[0]
            for ch in list(p._p):
                if ch.tag != qn("w:pPr"):
                    p._p.remove(ch)
            p.alignment = align
            p.paragraph_format.line_spacing = 1.2
            p.paragraph_format.space_after = Pt(2)
            for r in runs(txt, size=sz, bold=bld):
                _set_run_black(r)
                p._p.append(r)


def _parse_md(lines: list[str]):
    info = {}
    for ln in lines:
        if ln.startswith("| **") and "** |" in ln:
            cols = [c.strip() for c in ln.strip("|").split("|")]
            if len(cols) == 2:
                info[cols[0].strip("* ")] = cols[1]
    s1 = next(i for i, l in enumerate(lines) if l.strip().startswith("#### 1."))
    s7 = next(i for i, l in enumerate(lines) if l.strip().startswith("#### 7."))
    s72 = next(i for i, l in enumerate(lines) if l.strip().startswith("##### 7.2."))
    sig = next(i for i, l in enumerate(lines) if l.strip().startswith("### XÁC NHẬN"))
    return info, lines[s1:s7], lines[s7:s72], lines[s72:sig]


def build(base_docx: Path, md_path: Path, out_path: Path) -> None:
    lines = md_path.read_text(encoding="utf-8").splitlines()
    info, sec1_6, sec71, sec72 = _parse_md(lines)
    doc = Document(str(base_docx))
    t1 = doc.tables[1]
    set_table_cell_margins(t1, top=100, bottom=100, left=140, right=140)

    # Cập nhật metadata hàng 0..4, giữ font Times New Roman 13pt
    for ri, txt in (
        (0, f"**TÊN ĐỀ TÀI:** {info['TÊN ĐỀ TÀI']}"),
        (1, f"**TÊN ĐỀ TÀI (Tiếng Anh):** {info['TÊN ĐỀ TÀI (Tiếng Anh)']}"),
        (2, f"**Cán bộ hướng dẫn:** {info['Cán bộ hướng dẫn']}"),
        (3, f"**Thời gian thực hiện:** {info['Thời gian thực hiện']}"),
    ):
        _clear_cell_paragraphs(t1.rows[ri].cells[0])
        _add_p(t1.rows[ri].cells[0], txt, size=BASE_PT, sa_pt=2.5)
    set_cell_shading(t1.rows[0].cells[0], "F1F5F9")

    _clear_cell_paragraphs(t1.rows[4].cells[0])
    _add_p(t1.rows[4].cells[0], "**Sinh viên thực hiện:**", size=BASE_PT, sa_pt=3.0)
    for sv in info["Sinh viên thực hiện"].split("<br>"):
        _add_p(t1.rows[4].cells[0], sv.strip(), size=BASE_PT, sa_pt=3.0)

    # Cập nhật Nội dung đề tài (r5)
    c5 = t1.rows[5].cells[0]
    _clear_cell_paragraphs(c5)
    _add_p(c5, "**Nội dung đề tài:**", size=BASE_PT, sb_pt=2.0, sa_pt=4.0)
    _render_md_blocks(c5, sec1_6)

    # Cập nhật Kế hoạch thực hiện (r6) giữ nguyên bảng 9x5 và chèn 7.2 bên dưới
    c6 = t1.rows[6].cells[0]
    nt = c6.tables[0]
    _clear_cell_paragraphs(c6)
    p_kh = _add_p(c6, "**Kế hoạch thực hiện:**", size=BASE_PT, sb_pt=2.0, sa_pt=2.0, insert_before=nt)
    p_kh.paragraph_format.keep_with_next = True
    _render_md_blocks(c6, [l for l in sec71 if not l.strip().startswith("|")], insert_before=nt)
    _fill_schedule_table(nt, sec71)
    _render_md_blocks(c6, sec72)

    # Hàng 7 (chữ ký anh Thanh, em Cẩm và ThS. Phan Đình Duy) giữ nguyên 100%
    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out_path))


def verify(out_path: Path, md_lines: list[str], require_anchors: int = 3) -> list[str]:
    doc = Document(str(out_path))
    blob = re.sub(r"\s+", " ", "\n".join("".join(p.xpath(".//w:t/text()")) for p in doc.element.xpath(".//w:p")))
    strip = lambda s: re.sub(r"\*\*|`|(?<!\*)\*(?!\*)", "", s).replace("&nbsp;", " ").strip()
    missing = []
    for ln in md_lines:
        s = ln.strip()
        if not s or s == "---" or s.startswith(("### ", "```", "| Mục", "| :")) or re.fullmatch(r"[\|\s:\-]+", s):
            continue
        if s.startswith("|"):
            for col in s.strip("|").split("|"):
                if "TP. Hồ Chí Minh" in col or "CÁN BỘ" in col or "Ký tên" in col or "**Đặng Chí Thanh**" in col:
                    continue
                for sub in col.split("<br>"):
                    txt = re.sub(r"\s+", " ", strip(sub)).strip()
                    if txt and txt not in ("Mục thông tin", "Nội dung chi tiết") and txt not in blob:
                        if not txt.startswith("Tuần "):
                            missing.append(txt[:70])
            continue
        txt = re.sub(r"^(#+ |\s*- )", "- " if s.startswith("- ") else "", s)
        txt = re.sub(r"\s+", " ", strip(txt)).strip()
        if txt and not txt.startswith("ĐỀ CƯƠNG CHI TIẾT") and not txt.startswith("ĐỒ ÁN MÔN HỌC") and txt not in blob:
            if not re.match(r"^\d+\.$", txt):
                missing.append(txt[:70])
    anchors = len(doc.tables[1].rows[7]._tr.xpath('.//*[local-name()="anchor"]'))
    if anchors < require_anchors:
        missing.append(f"[SIGNATURES] expected>={require_anchors}, actual={anchors}")
    return missing


def main() -> None:
    parser = argparse.ArgumentParser(description="Cập nhật Đề cương chi tiết (.docx) từ Markdown SSOT")
    parser.add_argument("--base", type=Path, default=DEFAULT_DOCX)
    parser.add_argument("--md", type=Path, default=DEFAULT_MD)
    parser.add_argument("--out", type=Path, default=DEFAULT_DOCX)
    args = parser.parse_args()
    build(args.base, args.md, args.out)
    missing = verify(args.out, args.md.read_text(encoding="utf-8").splitlines())
    if missing:
        print(f"[ERROR] {args.out.name} thiếu {len(missing)} mục:", *missing[:12], sep="\n  ")
        sys.exit(1)
    print(f"[OK] {args.out.relative_to(ROOT)} ({args.out.stat().st_size/1024:.1f} KB, 3 signatures preserved)")


if __name__ == "__main__":
    main()
