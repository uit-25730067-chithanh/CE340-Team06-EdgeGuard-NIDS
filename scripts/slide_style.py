"""Square UIT textbook-style helpers and layout primitives for CE340 PPTX slides."""

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List, Optional, Sequence, Tuple

from PIL import Image
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

# Palette aligned with docs/templates/5_mau_slide_bao_cao.pptx theme1.xml
PALETTE = {
    "navy": RGBColor(0x1C, 0x30, 0x5E),       # UIT Deep Navy
    "slate": RGBColor(0x2A, 0x2F, 0x4F),      # Primary body text
    "muted": RGBColor(0x5A, 0x65, 0x7D),      # Secondary / captions
    "blue": RGBColor(0x00, 0x71, 0xFF),       # Primary accent / FP32
    "green": RGBColor(0x41, 0x85, 0x5B),      # SECURE / Achieved
    "amber": RGBColor(0xDE, 0x8F, 0x05),      # MONITORING / Trade-off
    "red": RGBColor(0xDC, 0x35, 0x45),        # ALERT / PortScan / Unmet
    "bg_card": RGBColor(0xF5, 0xF7, 0xFA),    # Clean flat panel tint
    "bg_blue": RGBColor(0xEE, 0xF4, 0xFF),    # Soft blue panel tint
    "bg_amber": RGBColor(0xFF, 0xF8, 0xEC),   # Soft amber panel tint
    "bg_green": RGBColor(0xEF, 0xF7, 0xF2),   # Soft green panel tint
    "bg_red": RGBColor(0xFD, 0xF1, 0xF2),     # Soft red panel tint
    "border": RGBColor(0xDC, 0xE2, 0xEC),     # Hairline subtle border
    "row_alt": RGBColor(0xF4, 0xF8, 0xFC),    # Zebra table row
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
    """Populate template footers or add clean footer textboxes at y=7.06 in."""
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
        fb = slide.shapes.add_textbox(Inches(0.65), Inches(7.06), Inches(4.50), Inches(0.28))
        fb.name = "ce340_footer_left"
        ftf = fb.text_frame
        ftf.word_wrap = True
        ftf.margin_left = ftf.margin_right = ftf.margin_top = ftf.margin_bottom = 0
        fr = ftf.paragraphs[0].add_run()
        fr.text = "Trường ĐH Công nghệ Thông tin, ĐHQG-HCM  |  CE340 Nhóm 6"
        _set_run_font(fr, 10.0, color=PALETTE["muted"])

    if not found_source:
        sb = slide.shapes.add_textbox(Inches(5.25), Inches(7.06), Inches(6.60), Inches(0.28))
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
        nb = slide.shapes.add_textbox(Inches(11.95), Inches(7.06), Inches(0.45), Inches(0.28))
        nb.name = "ce340_footer_num"
        ntf = nb.text_frame
        ntf.margin_left = ntf.margin_right = ntf.margin_top = ntf.margin_bottom = 0
        np = ntf.paragraphs[0]
        np.alignment = PP_ALIGN.RIGHT
        nr = np.add_run()
        nr.text = str(slide_num)
        _set_run_font(nr, 10.5, bold=True, color=PALETTE["navy"])


def add_slide_title(ctx: SlideContext, title: str, subtitle: str = "") -> None:
    """Add clean single-line academic slide title aligned cleanly with UIT template chrome."""
    tb = ctx.slide.shapes.add_textbox(Inches(0.85), Inches(0.24), Inches(11.65), Inches(0.48))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = title
    _set_run_font(r, 23.0, bold=True, color=PALETTE["navy"])

    if subtitle:
        st = ctx.slide.shapes.add_textbox(Inches(0.85), Inches(0.76), Inches(11.65), Inches(0.32))
        stf = st.text_frame
        stf.word_wrap = True
        stf.margin_left = stf.margin_right = stf.margin_top = stf.margin_bottom = 0
        sp = stf.paragraphs[0]
        sr = sp.add_run()
        sr.text = subtitle
        _set_run_font(sr, 12.5, italic=True, color=PALETTE["muted"])


def add_panel(ctx: SlideContext, x: float, y: float, w: float, h: float,
              title: str, items: Sequence[Tuple[str, str]],
              fill: RGBColor = PALETTE["bg_card"],
              accent: RGBColor = PALETTE["navy"],
              title_color: RGBColor = PALETTE["navy"],
              font_size: float = 13.5, title_size: float = 15.5,
              space_after: float = 6.0, animate: bool = True):
    """Draw a square UIT textbook panel (borderless flat fill + crisp left accent bar)."""
    panel = ctx.slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h)
    )
    panel.fill.solid()
    panel.fill.fore_color.rgb = fill
    panel.line.fill.background()

    tf = panel.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = Inches(0.24)
    tf.margin_right = Inches(0.18)
    tf.margin_top = Inches(0.14)
    tf.margin_bottom = Inches(0.12)

    p0 = tf.paragraphs[0]
    p0.space_after = Pt(7.0)
    r0 = p0.add_run()
    r0.text = title
    _set_run_font(r0, title_size, bold=True, color=title_color)

    for lead, body in items:
        p = tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = 1.18
        if lead:
            rl = p.add_run()
            rl.text = f"▪ {lead}: " if body else f"▪ {lead}"
            _set_run_font(rl, font_size, bold=True, color=PALETTE["navy"])
        if body:
            rb = p.add_run()
            rb.text = body if lead else f"▪ {body}"
            _set_run_font(rb, font_size, bold=False, color=PALETTE["slate"])

    bar = ctx.slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(0.06), Inches(h)
    )
    bar.name = "ce340_accent_bar"
    bar.fill.solid()
    bar.fill.fore_color.rgb = accent
    bar.line.fill.background()

    if animate:
        ctx.register_anim(panel)
        ctx.register_anim(bar)
    return panel


def add_stat_tile(ctx: SlideContext, x: float, y: float, w: float, h: float,
                  value: str, label: str, sub: str = "",
                  accent: RGBColor = PALETTE["blue"],
                  fill: RGBColor = PALETTE["bg_card"], animate: bool = True):
    """Draw a square KPI metric block with a top accent stripe (no outer border)."""
    tile = ctx.slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h)
    )
    tile.fill.solid()
    tile.fill.fore_color.rgb = fill
    tile.line.fill.background()

    tf = tile.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.14)
    tf.margin_top = Inches(0.14)
    tf.margin_bottom = Inches(0.08)

    p_val = tf.paragraphs[0]
    p_val.alignment = PP_ALIGN.CENTER
    p_val.space_after = Pt(3)
    rv = p_val.add_run()
    rv.text = value
    _set_run_font(rv, 21.0, bold=True, color=accent)

    p_lbl = tf.add_paragraph()
    p_lbl.alignment = PP_ALIGN.CENTER
    p_lbl.space_after = Pt(2)
    rl = p_lbl.add_run()
    rl.text = label
    _set_run_font(rl, 12.5, bold=True, color=PALETTE["navy"])

    if sub:
        p_sub = tf.add_paragraph()
        p_sub.alignment = PP_ALIGN.CENTER
        rs = p_sub.add_run()
        rs.text = sub
        _set_run_font(rs, 12.0, color=PALETTE["muted"])

    bar = ctx.slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(0.06)
    )
    bar.name = "ce340_accent_bar"
    bar.fill.solid()
    bar.fill.fore_color.rgb = accent
    bar.line.fill.background()

    if animate:
        ctx.register_anim(tile)
        ctx.register_anim(bar)
    return tile


def add_flow_box(ctx: SlideContext, x: float, y: float, w: float, h: float,
                 header: str, body: str,
                 hdr_bg: RGBColor = PALETTE["navy"],
                 fill: RGBColor = PALETTE["bg_card"],
                 font_size: float = 12.0, animate: bool = True,
                 vertical_anchor: MSO_ANCHOR = MSO_ANCHOR.TOP):
    """Draw a square architecture/flowchart block with colored border and crisp header."""
    box = ctx.slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h)
    )
    box.fill.solid()
    box.fill.fore_color.rgb = fill
    box.line.color.rgb = hdr_bg
    box.line.width = Pt(1.0)

    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = vertical_anchor
    tf.margin_left = tf.margin_right = Inches(0.12)
    tf.margin_top = Inches(0.10)
    tf.margin_bottom = Inches(0.08)

    p0 = tf.paragraphs[0]
    p0.alignment = PP_ALIGN.CENTER
    p0.space_after = Pt(5)
    r0 = p0.add_run()
    r0.text = header
    _set_run_font(r0, font_size + 1.0, bold=True, color=hdr_bg)

    if body:
        for idx_line, line in enumerate(body.split("\n")):
            p1 = tf.add_paragraph()
            p1.alignment = PP_ALIGN.CENTER
            p1.line_spacing = 1.12
            if idx_line == 0:
                p1.space_before = Pt(2)
            r1 = p1.add_run()
            r1.text = line
            _set_run_font(r1, font_size, bold=False, color=PALETTE["slate"])

    if animate:
        ctx.register_anim(box)
    return box


def add_arrow(ctx: SlideContext, x: float, y: float, w: float, h: float,
              direction: str = "right", color: RGBColor = PALETTE["blue"],
              animate: bool = True):
    """Draw a crisp flat directional arrow between flow blocks."""
    shape_type = MSO_SHAPE.RIGHT_ARROW if direction == "right" else MSO_SHAPE.DOWN_ARROW
    arr = ctx.slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    arr.fill.solid()
    arr.fill.fore_color.rgb = color
    arr.line.fill.background()
    if animate:
        ctx.register_anim(arr)
    return arr


def add_styled_table(ctx: SlideContext, x: float, y: float, w: float, h: float,
                     headers: Sequence[str], rows: Sequence[Sequence[str]],
                     col_widths: Optional[Sequence[float]] = None,
                     right_align_cols: Iterable[int] = (),
                     font_size: float = 11.5, head_size: float = 12.0,
                     animate: bool = True):
    """Create a square UIT-styled table with Deep Navy header and zebra rows."""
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
        _set_run_font(cr, 12.0, italic=True, color=PALETTE["muted"])
        if animate:
            ctx.register_anim(cap_box)
    return pic


def set_speaker_notes(slide, text: str) -> None:
    notes = slide.notes_slide
    notes.notes_text_frame.text = text
