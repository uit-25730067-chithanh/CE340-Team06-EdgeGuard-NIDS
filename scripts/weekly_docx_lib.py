"""Hàm dùng chung cho scripts/generate_weekly_docx.py.

Gồm: tạo run OOXML từ markdown nội tuyến (**đậm**, `mã`, *nghiêng*), đọc cấu trúc file markdown báo cáo tuần,
phân tích dòng ảnh/bảng và kiểm tra file Word có đủ mọi dòng lẫn số hình của markdown.
"""
import re
import sys
from pathlib import Path

try:
    from docx import Document
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
except ImportError:
    sys.exit("[ERROR] Thiếu python-docx: pip install -r draft/edgeguard-app/requirements-dev.txt")

BASE_PT = 13.0
TOKEN = re.compile(r"(\*\*.+?\*\*|`[^`]+`|\*[^*\n]+\*)")
IMG_MD_RE = re.compile(r"^!\[(.*?)\]\((.+?)\)\s*$")
IMG_BRACKET_RE = re.compile(r"^\[\[Hình\s+(\d+(?:\.\d+)?)\s*:\s*(.+?)\s*\|\s*(.+?)\]\]\s*$")
REQUIRED_META = {"Học phần", "Giảng viên hướng dẫn"}
PROJECT_NAME_KEYS = ("Tên đồ án", "Tên đề tài")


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


def _run(text, size, bold, italic, code):
    r, t = OxmlElement("w:r"), OxmlElement("w:t")
    r.append(_rpr(size, bold, italic, code))
    t.set(qn("xml:space"), "preserve")
    t.text = text
    r.append(t)
    return r


def runs(text, size=BASE_PT, bold=False, italic=False):
    """Chuyển một dòng markdown nội tuyến thành danh sách phần tử w:r."""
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


def parse_markdown(lines):
    """Trả về (meta, thành viên, chỉ số dòng bắt đầu mục 1, chỉ số dòng ngày tháng cuối)."""
    meta = {m.group(1): m.group(2).strip().strip('"') for ln in lines
            if (m := re.match(r"\*\*(.+?):\*\*\s*(.*?)\s*$", ln)) and not ln.startswith("- ")}
    members = [m.groups() for ln in lines
               if (m := re.match(r"\|\s*(\d)\s*\|\s*(.+?)\s*\|\s*(\d{8})\s*\|\s*(\S+@\S+)\s*\|", ln))]
    if len(members) != 2 or not REQUIRED_META <= set(meta) or not any(k in meta for k in PROJECT_NAME_KEYS):
        sys.exit(f"[ERROR] Markdown thiếu thông tin đầu trang: {meta} / {members}")
    start = next(i for i, ln in enumerate(lines) if ln.startswith("## 1."))
    end = next(i for i, ln in enumerate(lines) if ln.startswith("*TP."))
    return meta, members, start, end


def parse_image_line(line: str):
    """Trả về (caption, rel_path) nếu dòng là cú pháp chèn ảnh markdown hoặc [[Hình ... | path]]."""
    s = line.strip()
    if m := IMG_MD_RE.match(s):
        return m.group(1).strip(), m.group(2).strip()
    if m := IMG_BRACKET_RE.match(s):
        return f"Hình {m.group(1)}: {m.group(2).strip()}", m.group(3).strip()
    return None


def resolve_image_path(rel_path: str, root: Path, md_dir: Path) -> Path:
    """Tìm tệp ảnh theo đường dẫn tương đối từ repo root, thư mục chứa markdown hoặc app."""
    for base in (root, md_dir, root / "draft" / "edgeguard-app"):
        cand = (base / rel_path).resolve()
        if cand.is_file():
            return cand
    sys.exit(f"[ERROR] Không tìm thấy tệp ảnh: {rel_path}")


def table_col_widths(rows: list[list[str]], total_cm: float) -> list[float]:
    """Tính độ rộng cột (cm) theo số cột và độ dài nội dung thực tế."""
    ncols = len(rows[0])
    if ncols == 1:
        return [total_cm]
    if ncols == 2:
        return [total_cm * 0.46, total_cm * 0.54]
    strip = lambda s: re.sub(r"\*\*|`|(?<!\*)\*(?!\*)", "", s).strip()
    weights = []
    for ci in range(ncols):
        hdr = strip(rows[0][ci]) if ci < len(rows[0]) else ""
        data = [strip(r[ci]) for r in rows[1:] if ci < len(r)]
        data_max = max((len(c) for c in data), default=1)
        all_cells = [hdr] + data
        max_tok = max((len(t) for c in all_cells for t in c.split()), default=1)
        weights.append(min(40, max(9, data_max, min(22, round(len(hdr) * 0.55)))) + max(0, max_tok - 10) * 1.5)
    total_w = sum(weights) or ncols
    min_w = 2.4 if ncols <= 5 else 1.85
    widths = [max(min_w, total_cm * (w / total_w)) for w in weights]
    scale = total_cm / sum(widths)
    return [w * scale for w in widths]


def set_cell_shading(cell, fill_hex: str) -> None:
    """Tô màu nền ô bảng OpenXML an toàn (xóa w:shd cũ nếu có)."""
    tcPr = cell._tc.get_or_add_tcPr()
    for old in tcPr.findall(qn("w:shd")):
        tcPr.remove(old)
    shd = OxmlElement("w:shd")
    for k, v in (("val", "clear"), ("color", "auto"), ("fill", fill_hex)):
        shd.set(qn(f"w:{k}"), v)
    tcPr.append(shd)


def set_table_cell_margins(tbl, top: int = 80, bottom: int = 80, left: int = 110, right: int = 110) -> None:
    """Đặt khoảng đệm bên trong ô bảng (đơn vị dxa, 20 dxa = 1 pt) giúp chữ không dính viền."""
    tblPr = tbl._tbl.tblPr
    for old in tblPr.findall(qn("w:tblCellMar")):
        tblPr.remove(old)
    mar = OxmlElement("w:tblCellMar")
    for side, val in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:w"), str(val))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tblPr.append(mar)


def verify(out_path, md_lines):
    """Danh sách dòng markdown hoặc hình ảnh không có trong file Word (rỗng nếu đầy đủ)."""
    d = Document(str(out_path))
    blob = "\n".join([p.text for p in d.paragraphs] + [c.text for t in d.tables for r in t.rows for c in r.cells])
    strip = lambda s: re.sub(r"\*\*|`|(?<!\*)\*(?!\*)", "", s).strip()
    missing = []
    expected_imgs = 0
    for ln in md_lines:
        s = ln.strip()
        if not s or s == "---":
            continue
        if img := parse_image_line(s):
            expected_imgs += 1
            cap = strip(img[0])
            if cap and cap not in blob:
                missing.append(cap[:70])
            continue
        parts = s.strip("|").split("|") if s.startswith("|") else [re.sub(r"^(#+ |- )", "", s)]
        for c in parts:
            c = re.sub(r"^\d+\.\s+", "", c) if ln.startswith("## ") else c
            c = strip(c)
            if c and not re.fullmatch(r":?-+:?", c) and c not in blob:
                missing.append(c[:70])
    actual_imgs = len(d.inline_shapes)
    if actual_imgs != expected_imgs:
        missing.append(f"[IMAGES] expected={expected_imgs}, actual={actual_imgs}")
    return missing
