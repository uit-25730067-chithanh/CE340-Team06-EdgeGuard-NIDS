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
"""
import argparse
import copy
import re
import sys
from pathlib import Path

try:
    from docx import Document
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Pt
    from docx.table import Table
    from docx.text.paragraph import Paragraph
except ImportError:
    sys.exit("[ERROR] Thiếu python-docx: pip install -r draft/edgeguard-app/requirements-dev.txt")

ROOT = Path(__file__).resolve().parents[1]
BASE_PT, TEXT_CM = 13.0, 16.5
TOKEN = re.compile(r"(\*\*.+?\*\*|`[^`]+`|\*[^*\n]+\*)")


def _rpr(size, bold, italic, code):
    rpr, fonts = OxmlElement("w:rPr"), OxmlElement("w:rFonts")
    for attr in ("ascii", "hAnsi", "cs", "eastAsia"):
        fonts.set(qn(f"w:{attr}"), "Courier New" if code else "Times New Roman")
    rpr.append(fonts)
    for flag, tags in ((bold, ("w:b", "w:bCs")), (italic, ("w:i", "w:iCs"))):
        if flag:
            rpr.extend(OxmlElement(t) for t in tags)
    for tag in ("w:sz", "w:szCs"):
        el = OxmlElement(tag)
        el.set(qn("w:val"), str(int(round((size - 2 if code else size) * 2))))
        rpr.append(el)
    return rpr


def runs(text, size=BASE_PT, bold=False, italic=False):
    out = []
    for part in TOKEN.split(text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**") and len(part) > 4:
            out += runs(part[2:-2], size, True, italic)
        elif part.startswith("`") and part.endswith("`"):
            out.append(_run(part[1:-1], size, bold, italic, True))
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            out += runs(part[1:-1], size, bold, True)
        else:
            out.append(_run(part, size, bold, italic, False))
    return out


def _run(text, size, bold, italic, code):
    r, t = OxmlElement("w:r"), OxmlElement("w:t")
    r.append(_rpr(size, bold, italic, code))
    t.set(qn("xml:space"), "preserve")
    t.text = text
    r.append(t)
    return r


def parse_markdown(lines):
    meta = {m.group(1): m.group(2).strip().strip('"') for ln in lines
            if (m := re.match(r"\*\*(.+?):\*\*\s*(.*?)\s*$", ln)) and not ln.startswith("- ")}
    members = [m.groups() for ln in lines
               if (m := re.match(r"\|\s*(\d)\s*\|\s*(.+?)\s*\|\s*(\d{8})\s*\|\s*(\S+@\S+)\s*\|", ln))]
    if len(members) != 2 or not {"Học phần", "Giảng viên hướng dẫn", "Tên đề tài"} <= set(meta):
        sys.exit(f"[ERROR] Markdown thiếu thông tin đầu trang: {meta} / {members}")
    start = next(i for i, ln in enumerate(lines) if ln.startswith("## 1."))
    end = next(i for i, ln in enumerate(lines) if ln.startswith("*TP."))
    return meta, members, start, end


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

    def par(kind, text, bold=False, italic=False, size=BASE_PT):
        el = copy.deepcopy(tpl[kind])
        for child in [c for c in el if c.tag != qn("w:pPr")]:
            el.remove(child)
        el.extend(runs(text, size, bold, italic))
        sect.addprevious(el)
        return el

    def keep(el):
        Paragraph(el, None).paragraph_format.keep_with_next = True

    def cell(c, text, align="left", bold=False, size=12.0):
        p = c.paragraphs[0]
        for child in [x for x in p._p if x.tag != qn("w:pPr")]:
            p._p.remove(child)
        p._p.extend(runs(text, size, bold))
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if align == "center" else WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = p.paragraph_format.space_after = Pt(2)

    def row_flags(row, header=False):
        pr = row._tr.get_or_add_trPr()
        pr.append(OxmlElement("w:cantSplit"))
        if header:
            pr.append(OxmlElement("w:tblHeader"))

    par("title", md_path.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip(), bold=True)
    par("title", lines[1].lstrip("# ").strip(), bold=True)
    par("plain", f"Học phần: {meta['Học phần']}")
    par("plain", f"Giảng viên hướng dẫn: {meta['Giảng viên hướng dẫn']}")
    par("plain", f"Tên đồ án: {meta['Tên đề tài']}")
    keep(par("plain", "Thành viên thực hiện:"))
    sect.addprevious(mtable._tbl)
    for ci, text in enumerate(("STT", "HỌ VÀ TÊN", "MSSV", "ĐIỆN THOẠI", "EMAIL")):
        cell(mtable.rows[0].cells[ci], text, "center", True, BASE_PT)
    for ri, (stt, name, mssv, email) in enumerate(members, 1):
        for ci, text in enumerate((stt, name, mssv, "", email)):
            cell(mtable.rows[ri].cells[ci], text, "center", False, BASE_PT)
    sect.addprevious(copy.deepcopy(tpl["empty"]))

    i, last = start, None
    while i < end:
        ln, s = lines[i], lines[i].strip()
        if not s or s == "---":
            i += 1
            continue
        if ln.startswith("## "):
            keep(last := par("head", re.sub(r"^\d+\.\s*", "", ln[3:].strip()), bold=True))
        elif ln.startswith("### "):
            keep(last := par("plain", ln[4:].strip(), bold=True))
        elif re.match(r"^\s*- ", ln):
            last = par("bullet", re.sub(r"^\s*- ", "", ln))
            if (len(ln) - len(ln.lstrip())) // 2 >= 1:
                ppr = last.find(qn("w:pPr"))
                ppr.find(qn("w:numPr")).find(qn("w:ilvl")).set(qn("w:val"), "1")
                ppr.find(qn("w:ind")).set(qn("w:left"), "1701")
        elif s.startswith("|"):
            block = []
            while i < end and lines[i].strip().startswith("|"):
                block.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            aligns = ["center" if c.startswith(":") and c.endswith(":") else "left" for c in block[1]]
            rows = [block[0]] + block[2:]
            if last is not None:
                keep(last)
            tbl = doc.add_table(rows=len(rows), cols=len(rows[0]), style="Table Grid")
            tbl.alignment, tbl.autofit = WD_TABLE_ALIGNMENT.CENTER, False
            for ri, row in enumerate(rows):
                row_flags(tbl.rows[ri], ri == 0)
                for ci, text in enumerate(row):
                    c = tbl.rows[ri].cells[ci]
                    c.width = Cm(TEXT_CM * (0.46 if ci == 0 else 0.54 / (len(row) - 1)))
                    cell(c, text, "center" if ri == 0 else aligns[ci], ri == 0)
                    if ri == 0:
                        shd = OxmlElement("w:shd")
                        for k, v in (("val", "clear"), ("color", "auto"), ("fill", "D9D9D9")):
                            shd.set(qn(f"w:{k}"), v)
                        c._tc.get_or_add_tcPr().append(shd)
            par("plain", "", size=6)
            last = None
            continue
        else:
            sys.exit(f"[ERROR] Dòng markdown chưa hỗ trợ (dòng {i + 1}): {ln!r}")
        i += 1

    date = par("plain", lines[end].strip("*").strip(), italic=True)
    Paragraph(date, None).alignment = WD_ALIGN_PARAGRAPH.RIGHT
    keep(date)
    sig = [[c.strip() for c in lines[j].strip().strip("|").split("|")]
           for j in range(end + 2, end + 5) if "---" not in lines[j]]
    stbl = doc.add_table(rows=len(sig), cols=2)
    stbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    for ri, row in enumerate(sig):
        row_flags(stbl.rows[ri])
        for ci, text in enumerate(row):
            stbl.rows[ri].cells[ci].width = Cm(TEXT_CM / 2)
            cell(stbl.rows[ri].cells[ci], text, "center", ri == 0, BASE_PT)
    doc.core_properties.title = lines[0].lstrip("# ").strip()
    doc.core_properties.author = doc.core_properties.last_modified_by = "Nhóm 6 - CE340"
    doc.core_properties.comments = ""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out_path))
    return lines[start:end]


def verify(out_path, md_lines):
    d = Document(str(out_path))
    blob = "\n".join([p.text for p in d.paragraphs] + [c.text for t in d.tables for r in t.rows for c in r.cells])
    strip = lambda s: re.sub(r"\*\*|`|(?<!\*)\*(?!\*)", "", s).strip()
    missing = []
    for ln in md_lines:
        s = ln.strip()
        if not s or s == "---":
            continue
        parts = s.strip("|").split("|") if s.startswith("|") else [re.sub(r"^(#+ |- )", "", s)]
        for c in parts:
            c = re.sub(r"^\d+\.\s+", "", c) if ln.startswith("## ") else c
            c = strip(c)
            if c and not re.fullmatch(r":?-+:?", c) and c not in blob:
                missing.append(c[:70])
    return missing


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
