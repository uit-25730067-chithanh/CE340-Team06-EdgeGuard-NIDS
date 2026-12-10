"""Biên dịch Đề cương chi tiết (.docx) từ docs/academic/1-de-cuong-chi-tiet.md theo biểu mẫu UIT.

Chạy từ thư mục gốc repo:
    python3 scripts/generate_de_cuong_docx.py
"""
import argparse
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
from PIL import Image

from weekly_docx_lib import (
    BASE_PT,
    parse_image_line,
    resolve_image_path,
    runs,
    table_col_widths,
)

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_TEMPLATE = ROOT / "docs" / "templates" / "1_mau_de_cuong_chi_tiet.docx"
DEFAULT_MD = ROOT / "docs" / "academic" / "1-de-cuong-chi-tiet.md"
DEFAULT_OUT = ROOT / "docs" / "academic" / "1_de_cuong_chi_tiet.docx"
CELL_TEXT_CM = 15.5
MAX_IMG_W_CM = 14.5
MAX_IMG_H_CM = 9.5


def _clear_cell(cell) -> None:
    tc = cell._tc
    for child in list(tc):
        if child.tag != qn("w:tcPr"):
            tc.remove(child)


def _add_p(cell, text: str, size: float = 12.0, bold: bool = False,
           italic: bool = False, align=WD_ALIGN_PARAGRAPH.LEFT,
           left_cm: float = 0.0, space_after: float = 3.0):
    p = cell.add_paragraph()
    p.alignment = align
    fmt = p.paragraph_format
    fmt.space_before = Pt(2 if bold else 0)
    fmt.space_after = Pt(space_after)
    if left_cm > 0:
        fmt.left_indent = Cm(left_cm)
    if text:
        p._p.extend(runs(text, size=size, bold=bold, italic=italic))
    return p


def _add_img(cell, img_path: Path, caption: str) -> None:
    with Image.open(img_path) as im:
        w_px, h_px = im.size
    ratio = h_px / max(1, w_px)
    w_cm = min(MAX_IMG_W_CM, CELL_TEXT_CM)
    if w_cm * ratio > MAX_IMG_H_CM:
        w_cm = MAX_IMG_H_CM / max(0.01, ratio)
    p = cell.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(str(img_path), width=Cm(w_cm))
    if caption:
        _add_p(cell, caption, size=11.0, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=5.0)


def _add_table(cell, block: list[list[str]]) -> None:
    rows = [block[0]] + block[2:]
    widths = table_col_widths(rows, CELL_TEXT_CM)
    tbl = cell.add_table(rows=len(rows), cols=len(rows[0]))
    tbl.style = "Table Grid"
    tbl.alignment, tbl.autofit = WD_TABLE_ALIGNMENT.CENTER, False
    for ri, row in enumerate(rows):
        trPr = tbl.rows[ri]._tr.get_or_add_trPr()
        trPr.append(OxmlElement("w:cantSplit"))
        if ri == 0:
            trPr.append(OxmlElement("w:tblHeader"))
        for ci, val in enumerate(row):
            c = tbl.rows[ri].cells[ci]
            c.width = Cm(widths[ci])
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if ri == 0 else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = p.paragraph_format.space_after = Pt(2)
            p._p.extend(runs(val, size=10.5, bold=(ri == 0)))
            if ri == 0:
                shd = OxmlElement("w:shd")
                for k, v in (("val", "clear"), ("color", "auto"), ("fill", "D9D9D9")):
                    shd.set(qn(f"w:{k}"), v)
                c._tc.get_or_add_tcPr().append(shd)
    _add_p(cell, "", size=6.0, space_after=2.0)


def _render_md_into_cell(cell, md_lines: list[str], md_dir: Path) -> int:
    _clear_cell(cell)
    i, img_count = 0, 0
    while i < len(md_lines):
        ln = md_lines[i]
        s = ln.strip()
        if not s or s == "---":
            i += 1
            continue
        if s.startswith("#### "):
            _add_p(cell, s[5:].strip(), size=12.5, bold=True, space_after=4.0).paragraph_format.keep_with_next = True
        elif s.startswith("##### "):
            _add_p(cell, s[6:].strip(), size=12.0, bold=True, space_after=3.0).paragraph_format.keep_with_next = True
        elif img := parse_image_line(s):
            cap, rel = img
            _add_img(cell, resolve_image_path(rel, ROOT, md_dir), cap)
            img_count += 1
        elif s.startswith("|"):
            block = []
            while i < len(md_lines) and md_lines[i].strip().startswith("|"):
                block.append([c.strip() for c in md_lines[i].strip().strip("|").split("|")])
                i += 1
            _add_table(cell, block)
            continue
        elif re.match(r"^\s*- ", ln):
            lvl = (len(ln) - len(ln.lstrip())) // 2
            bullet_txt = re.sub(r"^\s*- ", "", ln)
            _add_p(cell, f"• {bullet_txt}", size=12.0, left_cm=0.5 + 0.5 * lvl)
        elif re.match(r"^\d+\.\s+", s):
            _add_p(cell, s, size=12.0, left_cm=0.35)
        else:
            _add_p(cell, s, size=12.0, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
        i += 1
    return img_count


def _parse_de_cuong(lines: list[str]) -> dict:
    info = {}
    for ln in lines:
        if ln.startswith("| **") and "** |" in ln:
            parts = [c.strip() for c in ln.strip("|").split("|")]
            if len(parts) == 2:
                info[parts[0].strip("* ")] = parts[1]
    sec_content_start = next(i for i, l in enumerate(lines) if l.strip().startswith("#### 1."))
    sec_plan_start = next(i for i, l in enumerate(lines) if l.strip().startswith("#### 7."))
    sig_start = next(i for i, l in enumerate(lines) if l.strip().startswith("### XÁC NHẬN"))
    return {
        "info": info,
        "content_lines": lines[sec_content_start:sec_plan_start],
        "plan_lines": lines[sec_plan_start:sig_start],
        "sig_lines": lines[sig_start:],
    }


def build(template: Path, md_path: Path, out_path: Path) -> int:
    lines = md_path.read_text(encoding="utf-8").splitlines()
    parsed = _parse_de_cuong(lines)
    doc = Document(str(template))

    # Tiêu đề trên cùng
    doc.paragraphs[1]._p.clear_content()
    doc.paragraphs[1]._p.extend(runs("ĐỀ CƯƠNG CHI TIẾT", size=14.0, bold=True))
    doc.paragraphs[2]._p.clear_content()
    doc.paragraphs[2]._p.extend(runs("ĐỒ ÁN MÔN HỌC CE340 - TRÍ TUỆ NHÂN TẠO CHO HỆ THỐNG NHÚNG", size=13.0, bold=True))

    # T0: Header trường/khoa
    t0 = doc.tables[0]
    _clear_cell(t0.rows[0].cells[0])
    for txt, bld in (
        ("ĐẠI HỌC QUỐC GIA TP. HỒ CHÍ MINH", False),
        ("TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN", True),
        ("KHOA KỸ THUẬT MÁY TÍNH", True),
    ):
        _add_p(t0.rows[0].cells[0], txt, size=11.0, bold=bld, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=1.0)

    # T1: Bảng 8 hàng biểu mẫu đề cương
    t1, info = doc.tables[1], parsed["info"]
    simple_rows = [
        (0, f"**TÊN ĐỀ TÀI:** {info['TÊN ĐỀ TÀI']}"),
        (1, f"**TÊN ĐỀ TÀI (Tiếng Anh):** {info['TÊN ĐỀ TÀI (Tiếng Anh)']}"),
        (2, f"**Cán bộ hướng dẫn:** {info['Cán bộ hướng dẫn']}"),
        (3, f"**Thời gian thực hiện:** {info['Thời gian thực hiện']}"),
    ]
    for ri, txt in simple_rows:
        _clear_cell(t1.rows[ri].cells[0])
        _add_p(t1.rows[ri].cells[0], txt, size=BASE_PT)

    _clear_cell(t1.rows[4].cells[0])
    _add_p(t1.rows[4].cells[0], "**Sinh viên thực hiện:**", size=BASE_PT, space_after=2.0)
    for sv in info["Sinh viên thực hiện"].split("<br>"):
        _add_p(t1.rows[4].cells[0], sv.strip(), size=12.0, left_cm=0.4, space_after=2.0)

    imgs = _render_md_into_cell(t1.rows[5].cells[0], parsed["content_lines"], md_path.parent)
    imgs += _render_md_into_cell(t1.rows[6].cells[0], parsed["plan_lines"], md_path.parent)

    sig_row_line = next(l for l in parsed["sig_lines"] if "TP. Hồ Chí Minh" in l)
    date_part = sig_row_line.strip("|").split("|")[1].split("<br>")[0].strip()
    _clear_cell(t1.rows[7].cells[0])
    _add_p(t1.rows[7].cells[0], "XÁC NHẬN CỦA CÁN BỘ HƯỚNG DẪN", size=12.0, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    _add_p(t1.rows[7].cells[0], "(Ký tên và ghi rõ họ tên)", size=11.0, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=36.0)
    _add_p(t1.rows[7].cells[0], "ThS. Phan Đình Duy", size=12.0, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

    _clear_cell(t1.rows[7].cells[1])
    _add_p(t1.rows[7].cells[1], date_part, size=11.0, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    _add_p(t1.rows[7].cells[1], "ĐẠI DIỆN SINH VIÊN THỰC HIỆN", size=12.0, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    _add_p(t1.rows[7].cells[1], "(Ký tên và ghi rõ họ tên)", size=11.0, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=26.0)
    _add_p(t1.rows[7].cells[1], "Đặng Chí Thanh          Bùi Thị Mỷ Cẩm", size=12.0, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out_path))
    return imgs


def verify(out_path: Path, md_lines: list[str], expected_imgs: int) -> list[str]:
    doc = Document(str(out_path))
    blob = "\n".join("".join(p.xpath(".//w:t/text()")) for p in doc.element.xpath(".//w:p"))
    strip = lambda s: re.sub(r"\*\*|`|(?<!\*)\*(?!\*)", "", s).replace("&nbsp;", " ").strip()
    missing = []
    for ln in md_lines:
        s = ln.strip()
        if not s or s == "---" or s.startswith(("### ", "**|", "| :")) or re.fullmatch(r"[\|\s:\-]+", s):
            continue
        if img := parse_image_line(s):
            cap = strip(img[0])
            if cap and cap not in blob:
                missing.append(cap[:70])
            continue
        if s.startswith("|"):
            for cell_txt in s.strip("|").split("|"):
                for sub in cell_txt.split("<br>"):
                    cleaned = re.sub(r"\s+", " ", strip(sub)).strip()
                    if (
                        cleaned
                        and cleaned not in ("Mục thông tin", "Nội dung chi tiết")
                        and not any(k in cleaned for k in ("TP. Hồ Chí Minh", "CÁN BỘ HƯỚNG DẪN", "Ký tên", "Đặng Chí Thanh          Bùi"))
                        and not re.fullmatch(r"ThS\. Phan Đình Duy|\*\*Đặng Chí Thanh\*\*.*", sub.strip())
                    ):
                        if cleaned not in blob:
                            missing.append(cleaned[:70])
            continue
        cleaned = re.sub(r"^(#+ |- )", "", s)
        cleaned = re.sub(r"\s+", " ", strip(cleaned)).strip()
        if cleaned and not re.match(r"^\d+\.\s*$", cleaned) and cleaned not in blob:
            missing.append(cleaned[:70])
    if len(doc.inline_shapes) != expected_imgs:
        missing.append(f"[IMAGES] expected={expected_imgs}, actual={len(doc.inline_shapes)}")
    return missing


def main() -> None:
    parser = argparse.ArgumentParser(description="Biên dịch Đề cương chi tiết (.docx) từ Markdown SSOT")
    parser.add_argument("--template", type=Path, default=DEFAULT_TEMPLATE)
    parser.add_argument("--md", type=Path, default=DEFAULT_MD)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()
    imgs = build(args.template, args.md, args.out)
    missing = verify(args.out, args.md.read_text(encoding="utf-8").splitlines(), imgs)
    if missing:
        print(f"[ERROR] {args.out.name} thiếu {len(missing)} mục:", *missing[:10], sep="\n  ")
        sys.exit(1)
    size_kb = args.out.stat().st_size / 1024
    print(f"[OK] {args.out.relative_to(ROOT)} ({size_kb:.1f} KB, images={imgs})")


if __name__ == "__main__":
    main()
