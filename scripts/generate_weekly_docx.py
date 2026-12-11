"""Dựng báo cáo tuần (.docx) từ biểu mẫu của giảng viên và file markdown SSOT trong docs/academic/.

Chạy từ thư mục gốc repo:
    python scripts/generate_weekly_docx.py 4
    python scripts/generate_weekly_docx.py 5 --out "docs/weekly-reports/3.5-bao-cao-tuan-5.docx"

Quy ước của file markdown (xem docs/academic/3.4-bao-cao-tuan-4.md):
    dòng 1 tiêu đề, dòng 2 khoảng ngày, các dòng **Học phần:**, **Giảng viên hướng dẫn:**, **Tên đề tài:**,
    bảng thành viên (STT | Họ và Tên | MSSV | Email), các mục "## n. ..." (n = 1..4) với "### ..." và gạch
    đầu dòng, dòng cuối "*TP. Hồ Chí Minh, ngày ...*" rồi bảng chữ ký 2 cột.
Giữ nguyên đánh số, font Times New Roman 13 và bảng thành viên của biểu mẫu; mọi dòng markdown phải xuất hiện
trong file Word, nếu thiếu script thoát với mã lỗi 1. Không chuyển sang PDF (việc của người nộp).
Hàm dùng chung nằm trong scripts/weekly_docx_lib.py.
"""
import argparse
import copy
import re
import sys
from pathlib import Path

from weekly_docx_lib import (  # kiểm tra python-docx ở đây
    BASE_PT,
    parse_image_line,
    parse_markdown,
    protect_inline_units,
    resolve_image_path,
    runs,
    set_cell_shading,
    set_table_cell_margins,
    table_col_widths,
    verify,
)

from PIL import Image
from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
from docx.table import Table
from docx.text.paragraph import Paragraph

ROOT = Path(__file__).resolve().parents[1]
TEXT_CM = 16.51
TEXT_DXA = 9360
MAX_IMG_W_CM = 14.5
MAX_IMG_H_CM = 10.0


def _table_align(spec: str) -> str:
    if spec.startswith(":") and spec.endswith(":"):
        return "center"
    if spec.endswith(":"):
        return "right"
    return "left"


def _add_image(doc: Document, par_fn, keep_fn, img_path: Path, caption: str) -> None:
    with Image.open(img_path) as im:
        w_px, h_px = im.size
    ratio = h_px / max(1, w_px)
    w_cm = MAX_IMG_W_CM
    h_cm = w_cm * ratio
    if h_cm > MAX_IMG_H_CM:
        h_cm = MAX_IMG_H_CM
        w_cm = h_cm / max(0.01, ratio)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(str(img_path), width=Cm(w_cm))
    if caption:
        cap_el = par_fn("plain", caption, italic=True, size=11.5)
        cap_p = Paragraph(cap_el, None)
        cap_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap_p.paragraph_format.space_before = Pt(0)
        cap_p.paragraph_format.space_after = Pt(6)
    else:
        keep_fn(p._p)


def build(template, md_path, out_path):
    lines = md_path.read_text(encoding="utf-8").splitlines()
    meta, members, start, end = parse_markdown(lines)
    doc = Document(str(template))
    body = doc.element.body
    sect = body[-1]
    tpl = {k: copy.deepcopy(body[i]) for k, i in
           (("title", 0), ("empty", 4), ("head", 5), ("plain", 6), ("bullet", 8))}
    mtable = Table(body[3], doc._body)
    for el in list(body)[:-1]:
        body.remove(el)

    def par(kind, text, bold=False, italic=False, size=BASE_PT, sb=None, sa=None, line_sp=1.28):
        el = copy.deepcopy(tpl[kind])
        for child in [c for c in el if c.tag != qn("w:pPr")]:
            el.remove(child)
        el.extend(runs(text, size, bold, italic))
        sect.addprevious(el)
        if text:
            fmt = Paragraph(el, None).paragraph_format
            fmt.line_spacing = line_sp
            if sb is not None:
                fmt.space_before = Pt(sb)
            if sa is not None:
                fmt.space_after = Pt(sa)
            elif kind in ("plain", "bullet"):
                fmt.space_after = Pt(4)
        return el

    def keep(el):
        Paragraph(el, None).paragraph_format.keep_with_next = True

    def cell(c, text, align="left", bold=False, size=11.5, line_sp=1.18, keep_next=False):
        c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = c.paragraphs[0]
        for child in [x for x in p._p if x.tag != qn("w:pPr")]:
            p._p.remove(child)
        p._p.extend(runs(protect_inline_units(text), size, bold))
        if align == "center":
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif align == "right":
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        else:
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        fmt = p.paragraph_format
        fmt.line_spacing = line_sp
        fmt.space_before = fmt.space_after = Pt(2)
        fmt.first_line_indent = fmt.left_indent = fmt.right_indent = Pt(0)
        if keep_next:
            fmt.keep_with_next = True

    def row_flags(row, header=False):
        pr = row._tr.get_or_add_trPr()
        pr.append(OxmlElement("w:cantSplit"))
        if header:
            pr.append(OxmlElement("w:tblHeader"))

    def set_fixed_widths(tbl, col_dxa):
        tbl.alignment, tbl.autofit = WD_TABLE_ALIGNMENT.CENTER, False
        tbl_pr = tbl._tbl.tblPr
        for tag, attrs in (("w:tblW", {"w:w": str(sum(col_dxa)), "w:type": "dxa"}),
                           ("w:tblLayout", {"w:type": "fixed"})):
            el = tbl_pr.find(qn(tag))
            if el is None:
                el = OxmlElement(tag)
                tbl_pr.append(el)
            for k, v in attrs.items():
                el.set(qn(k), v)
        for col_el, w_dxa in zip(tbl._tbl.tblGrid.findall(qn("w:gridCol")), col_dxa):
            col_el.set(qn("w:w"), str(w_dxa))
        for row in tbl.rows:
            for ci, w_dxa in enumerate(col_dxa):
                tc_pr = row.cells[ci]._tc.get_or_add_tcPr()
                tc_w = tc_pr.find(qn("w:tcW"))
                if tc_w is None:
                    tc_w = OxmlElement("w:tcW")
                    tc_pr.append(tc_w)
                tc_w.set(qn("w:w"), str(w_dxa))
                tc_w.set(qn("w:type"), "dxa")

    par("title", lines[0].lstrip("# ").strip(), bold=True, line_sp=1.2, sb=0, sa=3)
    par("title", lines[1].lstrip("# ").strip(), bold=True, line_sp=1.2, sb=0, sa=6)
    par("plain", f"Học phần: {meta['Học phần']}", sa=3)
    par("plain", f"Giảng viên hướng dẫn: {meta['Giảng viên hướng dẫn']}", sa=3)
    project_name = meta.get("Tên đồ án") or meta["Tên đề tài"]
    par("plain", f"Tên đồ án: {project_name}", sa=4)
    keep(par("plain", "Thành viên thực hiện:", sb=2, sa=3))
    sect.addprevious(mtable._tbl)
    set_table_cell_margins(mtable, top=75, bottom=75, left=100, right=100)
    set_fixed_widths(mtable, [632, 2598, 1310, 1958, 2862])
    row_flags(mtable.rows[0], header=True)
    for ci, text in enumerate(("STT", "HỌ VÀ TÊN", "MSSV", "ĐIỆN THOẠI", "EMAIL")):
        c = mtable.rows[0].cells[ci]
        cell(c, text, "center", True, BASE_PT)
        set_cell_shading(c, "E2E8F0")
    for ri, (stt, name, mssv, email) in enumerate(members, 1):
        row_flags(mtable.rows[ri])
        bg = "F8FAFC" if ri % 2 == 1 else "FFFFFF"
        for ci, text in enumerate((stt, name, mssv, "", email)):
            c = mtable.rows[ri].cells[ci]
            cell(c, text, "center", False, BASE_PT)
            set_cell_shading(c, bg)
    sect.addprevious(copy.deepcopy(tpl["empty"]))

    i, last = start, None
    while i < end:
        ln, s = lines[i], lines[i].strip()
        if not s or s == "---":
            i += 1
            continue
        if ln.startswith("## "):
            keep(last := par("head", re.sub(r"^\d+\.\s*", "", ln[3:].strip()), bold=True, sb=10, sa=4, line_sp=1.25))
        elif ln.startswith("### "):
            keep(last := par("plain", ln[4:].strip(), bold=True, sb=7, sa=3, line_sp=1.25))
        elif re.match(r"^\s*- ", ln):
            last = par("bullet", re.sub(r"^\s*- ", "", ln), sa=3.5, line_sp=1.28)
            if (len(ln) - len(ln.lstrip())) // 2 >= 1:
                ppr = last.find(qn("w:pPr"))
                ppr.find(qn("w:numPr")).find(qn("w:ilvl")).set(qn("w:val"), "1")
                ppr.find(qn("w:ind")).set(qn("w:left"), "1701")
        elif img := parse_image_line(s):
            caption, rel_path = img
            img_path = resolve_image_path(rel_path, ROOT, md_path.parent)
            _add_image(doc, par, keep, img_path, caption)
            last = None
        elif s.startswith("|"):
            block = []
            while i < end and lines[i].strip().startswith("|"):
                block.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            aligns = [_table_align(c) for c in block[1]]
            rows = [block[0]] + block[2:]
            table_pt = 10.5 if len(rows[0]) >= 5 else 11.5
            col_widths = table_col_widths(rows, TEXT_CM, table_pt)
            if last is not None:
                keep(last)
            tbl = doc.add_table(rows=len(rows), cols=len(rows[0]), style="Table Grid")
            set_table_cell_margins(tbl, top=65, bottom=65, left=95, right=95)
            col_dxa = [int(round(w / TEXT_CM * TEXT_DXA)) for w in col_widths]
            widest = max(range(len(col_dxa)), key=col_dxa.__getitem__)
            col_dxa[widest] += TEXT_DXA - sum(col_dxa)
            set_fixed_widths(tbl, col_dxa)
            for ri, row in enumerate(rows):
                row_flags(tbl.rows[ri], ri == 0)
                bg = "E2E8F0" if ri == 0 else ("F8FAFC" if ri % 2 == 1 else "FFFFFF")
                for ci, text in enumerate(row):
                    c = tbl.rows[ri].cells[ci]
                    cell(c, text, "center" if ri == 0 else aligns[ci], ri == 0, size=table_pt)
                    set_cell_shading(c, bg)
            par("plain", "", size=4, sb=0, sa=2, line_sp=1.0)
            last = None
            continue
        else:
            last = par("plain", s)
        i += 1

    date = par("plain", lines[end].strip("*").strip(), italic=True)
    Paragraph(date, None).alignment = WD_ALIGN_PARAGRAPH.RIGHT
    keep(date)
    sig = [[c.strip() for c in lines[j].strip().strip("|").split("|")]
           for j in range(end + 2, end + 5) if "---" not in lines[j]]
    stbl = doc.add_table(rows=len(sig), cols=2)
    set_table_cell_margins(stbl, top=40, bottom=40, left=80, right=80)
    half_dxa = TEXT_DXA // 2
    set_fixed_widths(stbl, [half_dxa, TEXT_DXA - half_dxa])
    for ri, row in enumerate(sig):
        row_flags(stbl.rows[ri])
        for ci, text in enumerate(row):
            sig_text = text.replace(" & ", "\n")
            cell(stbl.rows[ri].cells[ci], sig_text, "center", ri == 0, BASE_PT,
                 line_sp=1.18, keep_next=(ri < len(sig) - 1))
    doc.core_properties.title = lines[0].lstrip("# ").strip()
    doc.core_properties.author = doc.core_properties.last_modified_by = "Nhóm 6 - CE340"
    doc.core_properties.comments = ""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out_path))
    return lines[start:end]


def main():
    ap = argparse.ArgumentParser(description="Dựng báo cáo tuần .docx từ markdown + biểu mẫu của giảng viên")
    ap.add_argument("week", type=int, help="số tuần (1..7)")
    ap.add_argument("--template", default=str(ROOT / "docs/templates/3_mau_bao_cao_tuan.docx"))
    ap.add_argument("--md", help="mặc định docs/academic/3.<tuần>-bao-cao-tuan-<tuần>.md")
    ap.add_argument("--out", help="mặc định docs/weekly-reports/3.<tuần>-bao-cao-tuan-<tuần>.docx")
    a = ap.parse_args()
    name = f"3.{a.week}-bao-cao-tuan-{a.week}"
    md = Path(a.md) if a.md else ROOT / "docs/academic" / f"{name}.md"
    out = Path(a.out) if a.out else ROOT / "docs/weekly-reports" / f"{name}.docx"
    md_lines = build(Path(a.template), md, out)
    missing = verify(out, md_lines)
    if missing:
        sys.exit(f"[ERROR] {len(missing)} dòng markdown không có trong file Word: {missing[:5]}")
    print(f"[OK] {out.name} ({out.stat().st_size / 1024:.1f} KB) khớp {md.name}")


if __name__ == "__main__":
    main()
