"""OpenXML and python-docx formatting helpers for academic Word documents.

Enforces UIT standards: Times New Roman, 100% Black typography,
precise paragraph spacing and table cell preservation.
"""

import copy
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor


def set_run_font(
    run,
    font_name: str = "Times New Roman",
    size_pt: float = 13.0,
    bold: bool = False,
    italic: bool = False,
    color_rgb: tuple = (0, 0, 0),
):
    """Set OpenXML font properties on a run to guarantee consistent rendering."""
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = RGBColor(*color_rgb)

    r_pr = run._element.get_or_add_rPr()
    r_fonts = r_pr.find(qn("w:rFonts"))
    if r_fonts is None:
        r_fonts = OxmlElement("w:rFonts")
        r_pr.append(r_fonts)
    r_fonts.set(qn("w:ascii"), font_name)
    r_fonts.set(qn("w:hAnsi"), font_name)
    r_fonts.set(qn("w:cs"), font_name)
    r_fonts.set(qn("w:eastAsia"), font_name)


def format_paragraph(
    p,
    align=WD_ALIGN_PARAGRAPH.JUSTIFY,
    space_before: float = 0.0,
    space_after: float = 2.0,
    line_spacing: float = 1.25,
):
    """Apply standard line spacing, alignment and margins to a paragraph."""
    p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.line_spacing = line_spacing


def add_styled_paragraph(
    cell,
    text: str = "",
    bold: bool = False,
    italic: bool = False,
    size_pt: float = 13.0,
    align=WD_ALIGN_PARAGRAPH.JUSTIFY,
    space_before: float = 0.0,
    space_after: float = 2.0,
    line_spacing: float = 1.25,
    font_name: str = "Times New Roman",
):
    """Add a styled paragraph with a single run into a table cell."""
    p = cell.add_paragraph()
    format_paragraph(p, align=align, space_before=space_before, space_after=space_after, line_spacing=line_spacing)
    if text:
        r = p.add_run(text)
        set_run_font(r, font_name=font_name, size_pt=size_pt, bold=bold, italic=italic)
    return p


def add_rich_paragraph(
    cell,
    runs_data: list,
    align=WD_ALIGN_PARAGRAPH.JUSTIFY,
    space_before: float = 0.0,
    space_after: float = 2.0,
    line_spacing: float = 1.25,
    font_name: str = "Times New Roman",
):
    """Add a paragraph containing multiple runs with distinct formatting.

    runs_data: list of tuples (text, bold, italic, size_pt, optional font_name)
    """
    p = cell.add_paragraph()
    format_paragraph(p, align=align, space_before=space_before, space_after=space_after, line_spacing=line_spacing)
    for item in runs_data:
        text = item[0]
        bold = item[1] if len(item) > 1 else False
        italic = item[2] if len(item) > 2 else False
        size_pt = item[3] if len(item) > 3 else 13.0
        f_name = item[4] if len(item) > 4 else font_name
        r = p.add_run(text)
        set_run_font(r, font_name=f_name, size_pt=size_pt, bold=bold, italic=italic)
    return p


def add_code_block(cell, lines: list, size_pt: float = 8.5):
    """Render plain-text ASCII diagram using Consolas font with tight line height."""
    for line in lines:
        p = cell.add_paragraph()
        format_paragraph(p, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0.0, space_after=0.0, line_spacing=1.0)
        r = p.add_run(line)
        set_run_font(r, font_name="Consolas", size_pt=size_pt, bold=False, italic=False)


def clone_table_row(table, source_row_idx: int = -1):
    """Deep-copy an existing table row in OpenXML to preserve cell widths and borders."""
    source_row = table.rows[source_row_idx]
    new_tr = copy.deepcopy(source_row._tr)
    table._tbl.append(new_tr)
    return table.rows[-1]
