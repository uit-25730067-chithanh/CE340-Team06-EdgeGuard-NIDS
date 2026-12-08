"""Slidesgo Industrial-Modern primitives + Single-Card SE104 native blurred outer shadows (<a:outerShdw>).
Preserves all Slidesgo marked headers, squircle 01..05 badges, and EdgeGuard Emerald palette while using
clean single-shape rounded cards without stacked double-box artifacts.
"""

from dataclasses import dataclass
from pathlib import Path
import re
from typing import Iterable, List, Optional, Sequence, Tuple

from lxml import etree
from PIL import Image
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"

# EdgeGuard NIDS authentic palette + Slidesgo Industrial-Modern contrast
PALETTE = {
    "charcoal": RGBColor(0x18, 0x18, 0x1B),     # Architectural Black #18181B
    "ink": RGBColor(0x11, 0x18, 0x27),          # Primary dark text #111827
    "body": RGBColor(0x37, 0x41, 0x51),         # Crisp body gray #374151
    "muted": RGBColor(0x64, 0x74, 0x8B),        # Secondary caption #64748B
    "emerald": RGBColor(0x10, 0xB9, 0x81),      # EdgeGuard Primary #10B981 (Highlight Marker!)
    "forest": RGBColor(0x06, 0x5F, 0x46),       # Deep Emerald #065F46
    "mint_soft": RGBColor(0xEC, 0xFD, 0xF5),    # Soft Mint #ECFDF5
    "mint_hl": RGBColor(0xD1, 0xFA, 0xE5),      # Table highlight row #D1FAE5
    "amber": RGBColor(0xF5, 0x9E, 0x0B),        # Monitoring Amber #F59E0B
    "amber_dark": RGBColor(0xB4, 0x53, 0x09),   # Readable Amber text
    "amber_soft": RGBColor(0xFE, 0xF3, 0xC7),   # Soft Amber tint
    "red": RGBColor(0xEF, 0x44, 0x44),          # Alert Red #EF4444
    "red_dark": RGBColor(0xB9, 0x1C, 0x1C),     # Readable Crimson text
    "red_soft": RGBColor(0xFE, 0xE2, 0xE2),     # Soft Coral tint
    "canvas": RGBColor(0xF5, 0xF6, 0xF7),       # Concrete Off-White #F5F6F7
    "border": RGBColor(0x18, 0x18, 0x1B),       # Crisp Charcoal card outline
    "gray_blk": RGBColor(0xD6, 0xDA, 0xDE),     # Architectural Gray #D6DADE
    "row_alt": RGBColor(0xF1, 0xF3, 0xF5),      # Table zebra row
    "white": RGBColor(0xFF, 0xFF, 0xFF),
}

FONT_NAME = "Aptos"
SLIDE_W = 13.333
SLIDE_H = 7.500
SAFE_X0 = 0.72
SAFE_X1 = 12.60
SAFE_W = SAFE_X1 - SAFE_X0


@dataclass
class SlideContext:
    slide: object
    slide_num: int
    anim_shapes: List[int]

    def register_anim(self, shape) -> None:
        self.anim_shapes.append(shape.shape_id)


def _set_run_font(run, size_pt: float, bold: bool = False, italic: bool = False,
                  color: RGBColor = PALETTE["body"]) -> None:
    run.font.name = FONT_NAME
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color


def apply_soft_shadow(shape, alpha_pct: int = 14, blur_pt: float = 5.0, dist_pt: float = 2.0) -> None:
    """Attach native OpenXML subtle bottom-right blurred shadow (<a:outerShdw>) directly to one shape."""
    shape.shadow.inherit = False
    sp_pr = shape._element.spPr
    eff_lst = sp_pr.find(f"{{{A_NS}}}effectLst")
    if eff_lst is None:
        eff_lst = etree.SubElement(sp_pr, f"{{{A_NS}}}effectLst")
    for old in list(eff_lst):
        eff_lst.remove(old)

    outer = etree.SubElement(
        eff_lst,
        f"{{{A_NS}}}outerShdw",
        attrib={
            "blurRad": str(int(blur_pt * 12700)),
            "dist": str(int(dist_pt * 12700)),
            "dir": "2700000",  # 45 deg bottom-right
            "rotWithShape": "0",
        },
    )
    clr = etree.SubElement(outer, f"{{{A_NS}}}srgbClr", attrib={"val": "0F172A"})
    etree.SubElement(clr, f"{{{A_NS}}}alpha", attrib={"val": str(alpha_pct * 1000)})


def add_rounded_rect(slide, x: float, y: float, w: float, h: float, radius_in: float = 0.12):
    """Add a rounded rectangle whose corner radius stays uniform in inches."""
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    min_dim = max(0.05, min(w, h))
    sh.adjustments[0] = min(0.50, max(0.02, radius_in / min_dim))
    return sh


def apply_slide_background(slide, bg_path: Path) -> None:
    """Place the full-bleed Slidesgo architectural frame behind all content."""
    pic = slide.shapes.add_picture(
        str(bg_path), Inches(0), Inches(0), Inches(SLIDE_W), Inches(SLIDE_H)
    )
    pic.name = "ce340_bg_canvas"


def add_rule(ctx: SlideContext, x: float, y: float, w: float, h: float,
             color: RGBColor = PALETTE["charcoal"]) -> None:
    """Draw a thin architectural divider bar."""
    r = add_rounded_rect(ctx.slide, x, y, w, h, radius_in=min(w, h) / 2.0)
    r.name = "ce340_accent_bar"
    r.fill.solid()
    r.fill.fore_color.rgb = color
    r.line.fill.background()


def add_square_badge(ctx: SlideContext, x: float, y: float, w: float, h: float,
                     text: str, bg: RGBColor = PALETTE["emerald"],
                     fg: RGBColor = PALETTE["charcoal"], font_size: float = 16.0):
    """Slidesgo rounded-square badge (01, 02, 3.1, PL-A) with optional native subtle shadow."""
    sq = add_rounded_rect(ctx.slide, x, y, w, h, radius_in=0.10)
    sq.fill.solid()
    sq.fill.fore_color.rgb = bg
    sq.line.fill.background()
    apply_soft_shadow(sq, alpha_pct=10, blur_pt=4.0, dist_pt=1.5)
    tf = sq.text_frame
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    _set_run_font(r, font_size, bold=True, color=fg)
    return sq


def add_marked_header(ctx: SlideContext, prefix: str, highlight: str,
                      badge: str = "", subtitle: str = "",
                      x: float = SAFE_X0, y: float = 0.28,
                      prefix_w: float = 3.20, hl_w: float = 4.00,
                      font_size: float = 22.0,
                      hl_bg: RGBColor = PALETTE["emerald"],
                      hl_fg: RGBColor = PALETTE["charcoal"]) -> None:
    """Signature Slidesgo PPE uppercase bold headline with smooth Emerald marker block behind key phrase."""
    cur_x = x
    if badge:
        bw = 0.64 if len(badge) <= 3 else 0.90
        add_square_badge(ctx, cur_x, y, bw, 0.50, badge, bg=PALETTE["emerald"], fg=PALETTE["charcoal"], font_size=15.0)
        cur_x += bw + 0.16

    if prefix:
        tb = ctx.slide.shapes.add_textbox(Inches(cur_x), Inches(y), Inches(prefix_w), Inches(0.50))
        tf = tb.text_frame
        tf.word_wrap = False
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT
        r = p.add_run()
        r.text = prefix
        _set_run_font(r, font_size, bold=True, color=PALETTE["charcoal"])
        cur_x += prefix_w + 0.08

    if highlight:
        hl = add_rounded_rect(ctx.slide, cur_x, y + 0.02, hl_w, 0.46, radius_in=0.10)
        hl.fill.solid()
        hl.fill.fore_color.rgb = hl_bg
        hl.line.fill.background()
        htf = hl.text_frame
        htf.word_wrap = False
        htf.vertical_anchor = MSO_ANCHOR.MIDDLE
        htf.margin_left = htf.margin_right = Inches(0.10)
        htf.margin_top = htf.margin_bottom = 0
        hp = htf.paragraphs[0]
        hp.alignment = PP_ALIGN.CENTER
        hr = hp.add_run()
        hr.text = highlight
        _set_run_font(hr, font_size - 1.0, bold=True, color=hl_fg)

    if subtitle:
        st = ctx.slide.shapes.add_textbox(Inches(x), Inches(y + 0.56), Inches(SAFE_W - 0.50), Inches(0.28))
        stf = st.text_frame
        stf.word_wrap = True
        stf.margin_left = stf.margin_right = stf.margin_top = stf.margin_bottom = 0
        sp = stf.paragraphs[0]
        sp.alignment = PP_ALIGN.LEFT
        sr = sp.add_run()
        sr.text = subtitle
        _set_run_font(sr, 12.0, color=PALETTE["muted"])


def add_arch_box(ctx: SlideContext, x: float, y: float, w: float, h: float,
                 title: str, items: Sequence[Tuple[str, str]],
                 fill: RGBColor = PALETTE["white"],
                 border: Optional[RGBColor] = PALETTE["charcoal"],
                 shadow: bool = True,
                 dot_color: Optional[RGBColor] = PALETTE["emerald"],
                 title_color: RGBColor = PALETTE["charcoal"],
                 body_color: RGBColor = PALETTE["body"],
                 font_size: float = 12.8, title_size: float = 14.0,
                 space_after: float = 6.0, border_pt: float = 1.25):
    """Single clean rounded card (ZERO overlapping stacked shapes) with native blurred outer shadow."""
    box = add_rounded_rect(ctx.slide, x, y, w, h, radius_in=0.14)
    box.fill.solid()
    box.fill.fore_color.rgb = fill
    if border is not None:
        box.line.color.rgb = border
        box.line.width = Pt(border_pt)
    else:
        box.line.fill.background()
    if shadow:
        apply_soft_shadow(box, alpha_pct=14, blur_pt=5.0, dist_pt=2.0)

    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE if (not items or len(items) <= 4) else MSO_ANCHOR.TOP
    tf.margin_left = Inches(0.24)
    tf.margin_right = Inches(0.22)
    tf.margin_top = Inches(0.16 if items else 0.08)
    tf.margin_bottom = Inches(0.16 if items else 0.08)

    if title:
        p0 = tf.paragraphs[0]
        p0.alignment = PP_ALIGN.LEFT if items else PP_ALIGN.CENTER
        p0.space_after = Pt(7.5 if items else 0.0)
        if dot_color is not None and items:
            rd = p0.add_run()
            rd.text = "●  "
            _set_run_font(rd, title_size - 0.5, bold=True, color=dot_color)
        r0 = p0.add_run()
        r0.text = title
        _set_run_font(r0, title_size, bold=True, color=title_color)

    for idx_i, (lead, body) in enumerate(items):
        p = tf.paragraphs[0] if (not title and idx_i == 0) else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        p.space_after = Pt(space_after)
        p.line_spacing = 1.20
        if lead:
            rl = p.add_run()
            rl.text = f"• {lead}: " if body else f"• {lead}"
            _set_run_font(
                rl, font_size, bold=True,
                color=title_color if fill == PALETTE["charcoal"] else PALETTE["charcoal"],
            )
        if body:
            rb = p.add_run()
            rb.text = body if lead else f"• {body}"
            _set_run_font(rb, font_size, bold=False, color=body_color)
    return box


def add_arch_kpi(ctx: SlideContext, x: float, y: float, w: float, h: float,
                 value: str, label: str, sub: str = "",
                 bg: RGBColor = PALETTE["white"],
                 val_color: RGBColor = PALETTE["charcoal"],
                 lbl_color: RGBColor = PALETTE["charcoal"],
                 sub_color: RGBColor = PALETTE["muted"],
                 border: RGBColor = PALETTE["charcoal"],
                 shadow: bool = True,
                 val_size: float = 22.0):
    """Single clean rounded KPI tile with 1.25pt Charcoal outline and native soft blurred shadow."""
    tile = add_rounded_rect(ctx.slide, x, y, w, h, radius_in=0.14)
    tile.fill.solid()
    tile.fill.fore_color.rgb = bg
    tile.line.color.rgb = border
    tile.line.width = Pt(1.25)
    if shadow:
        apply_soft_shadow(tile, alpha_pct=14, blur_pt=5.0, dist_pt=2.0)

    tf = tile.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.12)
    tf.margin_top = Inches(0.10)
    tf.margin_bottom = Inches(0.10)

    p0 = tf.paragraphs[0]
    p0.alignment = PP_ALIGN.CENTER
    p0.space_after = Pt(3)
    r0 = p0.add_run()
    r0.text = value
    _set_run_font(r0, val_size, bold=True, color=val_color)

    p1 = tf.add_paragraph()
    p1.alignment = PP_ALIGN.CENTER
    p1.space_after = Pt(2)
    r1 = p1.add_run()
    r1.text = label
    _set_run_font(r1, 12.2, bold=True, color=lbl_color)

    if sub:
        p2 = tf.add_paragraph()
        p2.alignment = PP_ALIGN.CENTER
        r2 = p2.add_run()
        r2.text = sub
        _set_run_font(r2, 10.8, color=sub_color)
    return tile


def add_arch_table(ctx: SlideContext, x: float, y: float, w: float, h: float,
                   headers: Sequence[str], rows: Sequence[Sequence[str]],
                   col_widths: Optional[Sequence[float]] = None,
                   right_align_cols: Iterable[int] = (),
                   font_size: float = 11.6, head_size: float = 12.0):
    """High-contrast Charcoal header table with Emerald-mint highlight rows."""
    right_cols = set(right_align_cols)
    tbl_shape = ctx.slide.shapes.add_table(
        len(rows) + 1, len(headers), Inches(x), Inches(y), Inches(w), Inches(h)
    )
    tbl = tbl_shape.table
    if col_widths:
        for idx, cw in enumerate(col_widths):
            tbl.columns[idx].width = Inches(cw)

    for c_idx, h_text in enumerate(headers):
        cell = tbl.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = PALETTE["charcoal"]
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.RIGHT if c_idx in right_cols else PP_ALIGN.LEFT
        r = p.add_run()
        r.text = h_text
        _set_run_font(r, head_size, bold=True, color=PALETTE["white"])

    for r_idx, row in enumerate(rows, start=1):
        lead_str = str(row[0]) if row else ""
        is_hl = any(k in lead_str for k in ("EdgeGuard", "1D-CNN INT8", "Tổng toàn mô hình", "Edge-13D"))
        bg = PALETTE["mint_hl"] if is_hl else (PALETTE["white"] if r_idx % 2 == 1 else PALETTE["row_alt"])
        for c_idx, val in enumerate(row):
            cell = tbl.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.RIGHT if c_idx in right_cols else PP_ALIGN.LEFT
            r = p.add_run()
            r.text = str(val)
            is_bold = is_hl or (c_idx == 0 and ("Tổng" in lead_str or "INT8" in lead_str))
            _set_run_font(r, font_size, bold=is_bold, color=PALETTE["charcoal"] if is_hl else PALETTE["body"])
    return tbl_shape


def add_arch_img(ctx: SlideContext, img_path: Path, x: float, y: float,
                 max_w: float, max_h: float, caption: str = "",
                 framed: bool = True, shadow: bool = True):
    """Place a chart/screenshot inside a single clean rounded Charcoal frame with native soft shadow."""
    pad = 0.10 if framed else 0.0
    cap_h = 0.28 if caption else 0.0

    if framed:
        frame = add_rounded_rect(ctx.slide, x, y, max_w, max_h, radius_in=0.14)
        frame.name = "ce340_card_frame"
        frame.fill.solid()
        frame.fill.fore_color.rgb = PALETTE["white"]
        frame.line.color.rgb = PALETTE["charcoal"]
        frame.line.width = Pt(1.25)
        if shadow:
            apply_soft_shadow(frame, alpha_pct=14, blur_pt=5.0, dist_pt=2.0)

    with Image.open(img_path) as im:
        iw, ih = im.size
    ratio = iw / ih
    inner_w = max(0.4, max_w - 2 * pad)
    avail_h = max(0.4, max_h - cap_h - 2 * pad)

    if inner_w / avail_h > ratio:
        draw_h = avail_h
        draw_w = draw_h * ratio
    else:
        draw_w = inner_w
        draw_h = draw_w / ratio

    dx = x + (max_w - draw_w) / 2.0
    dy = y + pad + (avail_h - draw_h) / 2.0
    pic = ctx.slide.shapes.add_picture(str(img_path), Inches(dx), Inches(dy), Inches(draw_w), Inches(draw_h))
    pic.name = "ce340_framed_img" if framed else "ce340_clean_img"

    if caption:
        cap_y = y + max_h - cap_h - 0.03 if framed else dy + draw_h + 0.03
        cap_box = ctx.slide.shapes.add_textbox(
            Inches(x + 0.08), Inches(cap_y), Inches(max_w - 0.16), Inches(0.25)
        )
        cap_box.name = "ce340_img_caption"
        ctf = cap_box.text_frame
        ctf.word_wrap = True
        ctf.margin_left = ctf.margin_right = ctf.margin_top = ctf.margin_bottom = 0
        cp = ctf.paragraphs[0]
        cp.alignment = PP_ALIGN.CENTER
        cr = cp.add_run()
        cr.text = caption
        _set_run_font(cr, 10.6, italic=True, color=PALETTE["muted"])
    return pic


def set_footer(slide, source_text: str = "", slide_num: Optional[int] = None) -> None:
    """Crisp Slidesgo-style bottom metadata with smooth Charcoal squircle page badge."""
    fb = slide.shapes.add_textbox(Inches(0.72), Inches(7.06), Inches(4.10), Inches(0.26))
    fb.name = "ce340_footer_left"
    ftf = fb.text_frame
    ftf.margin_left = ftf.margin_right = ftf.margin_top = ftf.margin_bottom = 0
    fr = ftf.paragraphs[0].add_run()
    fr.text = "EDGEGUARD NIDS  |  UIT CE340 NHÓM 6"
    _set_run_font(fr, 10.0, bold=True, color=PALETTE["charcoal"])

    sb = slide.shapes.add_textbox(Inches(4.90), Inches(7.06), Inches(6.95), Inches(0.26))
    sb.name = "ce340_footer_source"
    stf = sb.text_frame
    stf.margin_left = stf.margin_right = stf.margin_top = stf.margin_bottom = 0
    sp = stf.paragraphs[0]
    sp.alignment = PP_ALIGN.RIGHT
    sr = sp.add_run()
    sr.text = source_text or "CE340.G12.LT.TTNT (12/2026)"
    _set_run_font(sr, 10.0, italic=bool(source_text), color=PALETTE["muted"])

    if slide_num is not None:
        nb = add_rounded_rect(slide, 12.02, 7.03, 0.58, 0.30, radius_in=0.07)
        nb.name = "ce340_footer_num"
        nb.fill.solid()
        nb.fill.fore_color.rgb = PALETTE["charcoal"]
        nb.line.fill.background()
        ntf = nb.text_frame
        ntf.vertical_anchor = MSO_ANCHOR.MIDDLE
        ntf.margin_left = ntf.margin_right = ntf.margin_top = ntf.margin_bottom = 0
        np = ntf.paragraphs[0]
        np.alignment = PP_ALIGN.CENTER
        nr = np.add_run()
        nr.text = f"{slide_num:02d}" if slide_num <= 15 else f"A{slide_num - 15}"
        _set_run_font(nr, 10.2, bold=True, color=PALETTE["emerald"])


def set_speaker_notes(slide, text: str) -> None:
    notes = slide.notes_slide
    notes.notes_text_frame.text = text


def load_speaker_notes_from_script(root: Path) -> dict:
    """Parse per-slide spoken scripts from draft/edgeguard-app/slides/script.md as SSOT."""
    script_path = root / "draft" / "edgeguard-app" / "slides" / "script.md"
    notes: dict = {}
    if not script_path.is_file():
        return notes

    text = script_path.read_text(encoding="utf-8")
    pattern = re.compile(r"^###\s+SLIDE\s+(\d+)\b[^\n]*\n(.*?)(?=^###\s+SLIDE\s+\d+|^##\s+|\Z)", re.M | re.S)
    for m in pattern.finditer(text):
        num = int(m.group(1))
        body = m.group(2).strip()
        lines = []
        for raw in body.splitlines():
            s = raw.strip()
            if not s or s == "---":
                continue
            s = re.sub(r"^>\s*", "", s)
            s = re.sub(r"\*\*(.*?)\*\*", r"\1", s)
            s = re.sub(r"`([^`]*)`", r"\1", s)
            lines.append(s)
        if lines:
            notes[num] = "\n".join(lines)

    for b_num in (16, 17, 18):
        bm = re.search(rf"^\s*-\s+\*\*Slide\s+{b_num}\b[^*]*\*\*\s*(.+)$", text, re.M)
        if bm and b_num not in notes:
            clean = re.sub(r"\*\*(.*?)\*\*", r"\1", bm.group(1)).replace("`", "").strip()
            notes[b_num] = f"Slide {b_num}: {clean}"
    return notes
