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
    r = OxmlElement("w:r")
    r.append(_rpr(size, bold, italic, code))
    lines = text.split("\n")
    for idx, seg in enumerate(lines):
        if idx > 0:
            r.append(OxmlElement("w:br"))
        t = OxmlElement("w:t")
        t.set(qn("xml:space"), "preserve")
        t.text = seg
        r.append(t)
    return r


def protect_inline_units(text: str) -> str:
    """Chèn khoảng trắng không ngắt dòng trước đơn vị, dấu ±, cặp [a; b] và cụm 2 từ ngắn."""
    nb = "\u00A0"
    out = re.sub(r"(\d)\s+(±|µs|ms|mW|MB|KB|GB|fps|luồng(?:/s)?|lần|seed|B|%)\b", rf"\1{nb}\2", text)
    out = re.sub(r"(\d)\s+s\b", rf"\1{nb}s", out)
    out = re.sub(r"±\s+(\d)", rf"±{nb}\1", out)
    out = re.sub(r"\[(\d[\d,\.]*);\s+(\d[\d,\.]*)\]", rf"[\1;{nb}\2]", out)
    out = re.sub(r"\b(Phase|Tuần|Milestone|PR)\s+([A-Z0-9#]+)\b", rf"\1{nb}\2", out)
    for a, b in (
        ("mở", "rộng"), ("làm", "sớm"), ("một", "phần"), ("cao", "hơn"),
        ("phần", "trăm"), ("tỷ", "lệ"), ("đầu", "vào"), ("tổng", "thể"),
        ("công", "bố"), ("dò", "cổng"), ("cảnh", "báo"),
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
    """Đo độ rộng chuỗi theo Times New Roman (fallback xấp xỉ khi thiếu font trên Linux)."""
    clean = text.replace("\u00A0", " ")
    if not clean:
        return 0.0
    key = (round(pt, 1), bold)
    font = _FONT_CACHE.get(key)
    if font is None and key not in _FONT_CACHE:
        try:
            from PIL import ImageFont
            candidates = (
                [
                    "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf",
                    "/Library/Fonts/Times New Roman Bold.ttf",
                ]
                if bold
                else [
                    "/System/Library/Fonts/Supplemental/Times New Roman.ttf",
                    "/Library/Fonts/Times New Roman.ttf",
                ]
            )
            found = next((p for p in candidates if Path(p).is_file()), None)
            font = ImageFont.truetype(found, int(round(pt * 10))) if found else False
        except Exception:
            font = False
        _FONT_CACHE[key] = font
    if font:
        return font.getlength(clean) / 10.0
    factor = 0.53 if bold else 0.48
    return len(clean) * pt * factor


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


def table_col_widths(rows: list[list[str]], total_cm: float, font_pt: float = 11.5) -> list[float]:
    """Tính độ rộng cột (cm) theo đo đạc pixel thực tế, tránh rớt chữ lẻ ở tiêu đề và cột số."""
    ncols = len(rows[0])
    if ncols == 1:
        return [total_cm]
    if ncols == 2:
        return [total_cm * 0.44, total_cm * 0.56]
    total_pt = total_cm * 28.3465
    pad_pt = 13.0  # 200 dxa cell margin (~10pt) + 3pt an toàn
    strip = lambda s: re.sub(r"\*\*|`|(?<!\*)\*(?!\*)", "", s).strip()

    min_pts, desired_pts = [], []
    for ci in range(ncols):
        hdr = strip(rows[0][ci]) if ci < len(rows[0]) else ""
        data = [strip(r[ci]) for r in rows[1:] if ci < len(r)]
        all_cells = [hdr] + data
        # Token không thể ngắt dòng (bảo toàn đơn vị & khoảng tin cậy)
        max_tok = max((_measure_pt(t, font_pt, ci == 0 or c == hdr)
                       for c in all_cells for t in protect_inline_units(c).split()), default=12.0)
        hdr_w = _measure_pt(hdr, font_pt, True)
        # Giữ nguyên 1 dòng cho header ngắn (<= 3 từ) và ô dữ liệu ngắn (<= 20 ký tự)
        short_data_w = max((_measure_pt(c, font_pt, False) for c in data if len(c) <= 22), default=0.0)
        atomic_hdr = hdr_w if len(hdr.split()) <= 3 and hdr_w <= total_pt * 0.28 else 0.0
        hdr_two = min(total_pt * 0.30, hdr_w * 0.56) if len(hdr.split()) >= 4 else 0.0
        data_widths = sorted(_measure_pt(c, font_pt, False) + pad_pt for c in data if c) or [pad_pt]
        avg_w = sum(data_widths) / len(data_widths)
        p85_w = data_widths[min(len(data_widths) - 1, int(len(data_widths) * 0.85))]
        min_pt = max(
            max_tok + pad_pt,
            atomic_hdr + pad_pt,
            hdr_two + pad_pt,
            (short_data_w + pad_pt) if short_data_w <= total_pt * 0.24 else 0.0,
            min(85.0, avg_w * 0.52),
        )
        des_pt = max(min_pt, hdr_w + pad_pt, min(total_pt * 0.52, avg_w * 0.65 + p85_w * 0.35))
        min_pts.append(min_pt)
        desired_pts.append(des_pt)

    if sum(min_pts) > total_pt:
        # Thu gọn tỷ lệ từ các cột rộng nhất khi bảng nhiều cột bị chật
        scale = total_pt / sum(min_pts)
        return [total_cm * (w * scale / total_pt) for w in min_pts]

    rem = total_pt - sum(min_pts)
    excess = [max(0.0, d - m) for d, m in zip(desired_pts, min_pts)]
    ex_sum = sum(excess) or 1.0
    pts = [m + rem * (e / ex_sum) for m, e in zip(min_pts, excess)]
    return [total_cm * (w / total_pt) for w in pts]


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
    raw_blob = "\n".join([p.text for p in d.paragraphs] + [c.text for t in d.tables for r in t.rows for c in r.cells])
    blob = raw_blob.replace("\u00A0", " ")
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
