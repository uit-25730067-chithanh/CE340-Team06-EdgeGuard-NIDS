"""Styling, layout constants, and rich shape builders for CE340 PPTX slides."""

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List, Optional, Sequence, Tuple

from PIL import Image
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

# Palette inherited from docs/templates/5_mau_slide_bao_cao.pptx theme1.xml
PALETTE = {
    "navy": RGBColor(0x1C, 0x30, 0x5E),       # UIT Deep Navy (headers, table head)
    "slate": RGBColor(0x2A, 0x2F, 0x4F),      # Primary body text
    "muted": RGBColor(0x5A, 0x65, 0x7D),      # Secondary / source captions
    "blue": RGBColor(0x00, 0x71, 0xFF),       # FP32 / Primary accent
    "green": RGBColor(0x41, 0x85, 0x5B),      # SECURE / Achieved
    "amber": RGBColor(0xDE, 0x8F, 0x05),      # INT8 / Trade-off
    "red": RGBColor(0xDC, 0x35, 0x45),        # ALERT / PortScan / Unmet
    "bg_card": RGBColor(0xF4, 0xF8, 0xFC),    # Soft card surface
    "bg_blue": RGBColor(0xED, 0xF4, 0xFF),    # Highlight blue card
    "bg_amber": RGBColor(0xFF, 0xF8, 0xEB),   # Highlight amber card
    "bg_green": RGBColor(0xEE, 0xF7, 0xF1),   # Highlight green card
    "bg_red": RGBColor(0xFD, 0xF0, 0xF1),     # Highlight red card
    "border": RGBColor(0xD0, 0xD7, 0xE2),     # Subtle card/table border
    "row_alt": RGBColor(0xF4, 0xF8, 0xFC),    # Alternating table row
    "white": RGBColor(0xFF, 0xFF, 0xFF),
}

FONT_NAME = "Arial"
SLIDE_W = 13.333
SLIDE_H = 7.500
SAFE_X0 = 0.65
SAFE_X1 = 12.68
SAFE_W = SAFE_X1 - SAFE_X0


@dataclass
class SlideContext:
    slide: object
    slide_num: int
    anim_shapes: List[int]

    def register_anim(self, shape) -> None:
        self.anim_shapes.append(shape.shape_id)


def _set_run_font(run, size_pt: float, bold: bool = False, italic: bool = False,
                  color: RGBColor = PALETTE["slate"]) -> None:
    run.font.name = FONT_NAME
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color


def set_footer(slide, source_text: str = "", slide_num: Optional[int] = None) -> None:
    """Populate template footers or add explicit footer boxes when placeholders are stripped."""
    found_footer = False
    found_source = False
    found_num = False

    for ph in slide.placeholders:
        idx = ph.placeholder_format.idx
        if idx == 11:
            found_footer = True
            tf = ph.text_frame
            tf.clear()
            r = tf.paragraphs[0].add_run()
            r.text = "Trường ĐH Công nghệ Thông tin, ĐHQG-HCM  |  CE340 Nhóm 6"
            _set_run_font(r, 10.5, color=PALETTE["muted"])
        elif idx == 10:
            found_source = True
            tf = ph.text_frame
            tf.clear()
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.RIGHT
            r = p.add_run()
            r.text = source_text or "EdgeGuard NIDS (12/2026)"
            _set_run_font(r, 10.0, italic=bool(source_text), color=PALETTE["muted"])
        elif idx == 12:
            found_num = True

    if not found_footer:
        fb = slide.shapes.add_textbox(Inches(0.65), Inches(7.06), Inches(4.80), Inches(0.28))
        fb.name = "ce340_footer_left"
        ftf = fb.text_frame
        ftf.word_wrap = True
        ftf.margin_left = ftf.margin_right = ftf.margin_top = ftf.margin_bottom = 0
        fr = ftf.paragraphs[0].add_run()
        fr.text = "Trường ĐH Công nghệ Thông tin, ĐHQG-HCM  |  CE340 Nhóm 6"
        _set_run_font(fr, 10.0, color=PALETTE["muted"])

    if not found_source:
        sb = slide.shapes.add_textbox(Inches(5.55), Inches(7.06), Inches(6.65), Inches(0.28))
        sb.name = "ce340_footer_source"
        stf = sb.text_frame
        stf.word_wrap = True
        stf.margin_left = stf.margin_right = stf.margin_top = stf.margin_bottom = 0
        sp = stf.paragraphs[0]
        sp.alignment = PP_ALIGN.RIGHT
        sr = sp.add_run()
        sr.text = source_text or "EdgeGuard NIDS (12/2026)"
        _set_run_font(sr, 10.0, italic=bool(source_text), color=PALETTE["muted"])

    if not found_num and slide_num is not None:
        nb = slide.shapes.add_textbox(Inches(12.25), Inches(7.06), Inches(0.45), Inches(0.28))
        nb.name = "ce340_footer_num"
        ntf = nb.text_frame
        ntf.margin_left = ntf.margin_right = ntf.margin_top = ntf.margin_bottom = 0
        np = ntf.paragraphs[0]
        np.alignment = PP_ALIGN.RIGHT
        nr = np.add_run()
        nr.text = str(slide_num)
        _set_run_font(nr, 10.5, bold=True, color=PALETTE["navy"])


def add_slide_title(ctx: SlideContext, title: str, tag: str = "") -> None:
    """Add single-line title and optional right-aligned section pill clear of UIT top-right mark."""
    tb = ctx.slide.shapes.add_textbox(Inches(SAFE_X0), Inches(0.26), Inches(9.25), Inches(0.62))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = title
    _set_run_font(r, 22.5, bold=True, color=PALETTE["navy"])

    if tag:
        pill = ctx.slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE, Inches(10.05), Inches(0.30), Inches(2.45), Inches(0.46)
        )
        pill.fill.solid()
        pill.fill.fore_color.rgb = PALETTE["bg_blue"]
        pill.line.color.rgb = PALETTE["blue"]
        pill.line.width = Pt(1.0)
        ptf = pill.text_frame
        ptf.word_wrap = True
        ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
        pp = ptf.paragraphs[0]
        pp.alignment = PP_ALIGN.CENTER
        pr = pp.add_run()
        pr.text = tag
        _set_run_font(pr, 11.5, bold=True, color=PALETTE["navy"])


def add_card(ctx: SlideContext, x: float, y: float, w: float, h: float,
             title: str, items: Sequence[Tuple[str, str]],
             fill: RGBColor = PALETTE["bg_card"],
             border: RGBColor = PALETTE["border"],
             title_color: RGBColor = PALETTE["navy"],
             font_size: float = 13.0, title_size: float = 15.0,
             space_after: float = 4.0, animate: bool = True):
    """Draw a rounded card container with header + bullet list inside a single shape."""
    card = ctx.slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h)
    )
    card.adjustments[0] = 0.04
    card.fill.solid()
    card.fill.fore_color.rgb = fill
    card.line.color.rgb = border
    card.line.width = Pt(1.2)

    tf = card.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = Inches(0.20)
    tf.margin_right = Inches(0.18)
    tf.margin_top = Inches(0.13)
    tf.margin_bottom = Inches(0.10)

    p0 = tf.paragraphs[0]
    p0.space_after = Pt(5.5)
    r0 = p0.add_run()
    r0.text = title
    _set_run_font(r0, title_size, bold=True, color=title_color)

    for lead, body in items:
        p = tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = 1.14
        if lead:
            rl = p.add_run()
            rl.text = f"• {lead}: " if body else f"• {lead}"
            _set_run_font(rl, font_size, bold=True, color=PALETTE["navy"])
        if body:
            rb = p.add_run()
            rb.text = body if lead else f"• {body}"
            _set_run_font(rb, font_size, bold=False, color=PALETTE["slate"])

    if animate:
        ctx.register_anim(card)
    return card


def add_stat_tile(ctx: SlideContext, x: float, y: float, w: float, h: float,
                  value: str, label: str, sub: str = "",
                  accent: RGBColor = PALETTE["blue"],
                  fill: RGBColor = PALETTE["bg_card"], animate: bool = True):
    """Draw a high-contrast KPI metric tile."""
    tile = ctx.slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h)
    )
    tile.adjustments[0] = 0.06
    tile.fill.solid()
    tile.fill.fore_color.rgb = fill
    tile.line.color.rgb = accent
    tile.line.width = Pt(1.5)

    tf = tile.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.14)
    tf.margin_top = tf.margin_bottom = Inches(0.08)

    p_val = tf.paragraphs[0]
    p_val.alignment = PP_ALIGN.CENTER
    p_val.space_after = Pt(2)
    rv = p_val.add_run()
    rv.text = value
    _set_run_font(rv, 19.5, bold=True, color=accent)

    p_lbl = tf.add_paragraph()
    p_lbl.alignment = PP_ALIGN.CENTER
    p_lbl.space_after = Pt(1)
    rl = p_lbl.add_run()
    rl.text = label
    _set_run_font(rl, 12.0, bold=True, color=PALETTE["navy"])

    if sub:
        p_sub = tf.add_paragraph()
        p_sub.alignment = PP_ALIGN.CENTER
        rs = p_sub.add_run()
        rs.text = sub
        _set_run_font(rs, 10.5, color=PALETTE["muted"])

    if animate:
        ctx.register_anim(tile)
    return tile


def add_styled_table(ctx: SlideContext, x: float, y: float, w: float, h: float,
                     headers: Sequence[str], rows: Sequence[Sequence[str]],
                     col_widths: Optional[Sequence[float]] = None,
                     right_align_cols: Iterable[int] = (),
                     font_size: float = 11.2, head_size: float = 11.8,
                     animate: bool = True):
    """Create a UIT-styled table with Deep Navy header and striped rows."""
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
        cell.fill.fore_color.rgb = PALETTE["navy"]
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.RIGHT if c_idx in right_cols else PP_ALIGN.LEFT
        r = p.add_run()
        r.text = h_text
        _set_run_font(r, head_size, bold=True, color=PALETTE["white"])

    for r_idx, row in enumerate(rows, start=1):
        bg = PALETTE["white"] if r_idx % 2 == 1 else PALETTE["row_alt"]
        for c_idx, val in enumerate(row):
            cell = tbl.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.RIGHT if c_idx in right_cols else PP_ALIGN.LEFT
            r = p.add_run()
            r.text = str(val)
            is_bold = (c_idx == 0 and ("EdgeGuard" in str(val) or "Tổng" in str(val) or "INT8" in str(val)))
            _set_run_font(r, font_size, bold=is_bold, color=PALETTE["slate"])

    if animate:
        ctx.register_anim(tbl_shape)
    return tbl_shape


def add_image_fit(ctx: SlideContext, img_path: Path, x: float, y: float,
                  max_w: float, max_h: float, caption: str = "",
                  animate: bool = True):
    """Insert an image centered within (x, y, max_w, max_h) preserving exact aspect ratio."""
    with Image.open(img_path) as im:
        iw, ih = im.size
    ratio = iw / ih
    cap_h = 0.28 if caption else 0.0
    avail_h = max(0.4, max_h - cap_h)

    if max_w / avail_h > ratio:
        draw_h = avail_h
        draw_w = draw_h * ratio
    else:
        draw_w = max_w
        draw_h = draw_w / ratio

    dx = x + (max_w - draw_w) / 2.0
    dy = y + (avail_h - draw_h) / 2.0
    pic = ctx.slide.shapes.add_picture(str(img_path), Inches(dx), Inches(dy), Inches(draw_w), Inches(draw_h))
    if animate:
        ctx.register_anim(pic)

    if caption:
        cap_box = ctx.slide.shapes.add_textbox(
            Inches(x), Inches(dy + draw_h + 0.03), Inches(max_w), Inches(0.25)
        )
        ctf = cap_box.text_frame
        ctf.word_wrap = True
        ctf.margin_left = ctf.margin_right = ctf.margin_top = ctf.margin_bottom = 0
        cp = ctf.paragraphs[0]
        cp.alignment = PP_ALIGN.CENTER
        cr = cp.add_run()
        cr.text = caption
        _set_run_font(cr, 10.5, italic=True, color=PALETTE["muted"])
        if animate:
            ctx.register_anim(cap_box)
    return pic


def set_speaker_notes(slide, text: str) -> None:
    notes = slide.notes_slide
    notes.notes_text_frame.text = text
