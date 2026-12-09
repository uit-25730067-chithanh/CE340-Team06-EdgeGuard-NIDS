"""OOXML helpers for CE340 template-first Word report generation.

Provides Times New Roman / Courier New inline runs, native Word CITATION,
STYLEREF/SEQ captions, dynamic TOC/LOF/LOT fields, Normal-Justify &
updateFields settings, and IEEE b:Sources XML injection into customXml/item1.xml.
"""

from __future__ import annotations

import re
import shutil
import zipfile
from xml.sax.saxutils import escape

from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

BIB_NS = "http://schemas.openxmlformats.org/officeDocument/2006/bibliography"
INLINE_RE = re.compile(
    r"(\*\*[^*\n]+?\*\*|`[^`\n]+`|(?<!\*)\*[^*\n]+?\*(?!\*)|\[[^\]]+\]\(https?://[^)]+\)|\[\d+\])"
)


def make_rpr(size_pt: float = 13.0, bold: bool = False, italic: bool = False,
             code: bool = False, color_hex: str = "000000") -> OxmlElement:
    rpr, fonts = OxmlElement("w:rPr"), OxmlElement("w:rFonts")
    fname = "Courier New" if code else "Times New Roman"
    for attr in ("ascii", "hAnsi", "cs", "eastAsia"):
        fonts.set(qn(f"w:{attr}"), fname)
    rpr.append(fonts)
    if bold:
        rpr.extend((OxmlElement("w:b"), OxmlElement("w:bCs")))
    if italic:
        rpr.extend((OxmlElement("w:i"), OxmlElement("w:iCs")))
    col = OxmlElement("w:color")
    col.set(qn("w:val"), color_hex)
    rpr.append(col)
    hpt = str(int(round((size_pt - 1.5 if code else size_pt) * 2)))
    for tag in ("w:sz", "w:szCs"):
        el = OxmlElement(tag)
        el.set(qn("w:val"), hpt)
        rpr.append(el)
    return rpr


def make_text_run(text: str, size_pt: float = 13.0, bold: bool = False,
                  italic: bool = False, code: bool = False, color_hex: str = "000000") -> OxmlElement:
    r, t = OxmlElement("w:r"), OxmlElement("w:t")
    r.append(make_rpr(size_pt, bold, italic, code, color_hex))
    t.set(qn("xml:space"), "preserve")
    t.text = text
    r.append(t)
    return r


def make_field_runs(instr: str, cached_text: str, size_pt: float = 13.0,
                    bold: bool = False, italic: bool = False, dirty: bool = False) -> list[OxmlElement]:
    def _fc(ftype: str, is_dirty: bool = False) -> OxmlElement:
        r, fc = OxmlElement("w:r"), OxmlElement("w:fldChar")
        r.append(make_rpr(size_pt, bold, italic))
        fc.set(qn("w:fldCharType"), ftype)
        if is_dirty:
            fc.set(qn("w:dirty"), "true")
        r.append(fc)
        return r

    r_ins, it = OxmlElement("w:r"), OxmlElement("w:instrText")
    r_ins.append(make_rpr(size_pt, bold, italic))
    it.set(qn("xml:space"), "preserve")
    it.text = f" {instr.strip()} "
    r_ins.append(it)
    return [_fc("begin", dirty), r_ins, _fc("separate"), make_text_run(cached_text, size_pt, bold, italic), _fc("end")]


def parse_inline_runs(text: str, size_pt: float = 13.0, bold: bool = False,
                      italic: bool = False, citation_map: dict[int, str] | None = None) -> list[OxmlElement]:
    out: list[OxmlElement] = []
    for part in INLINE_RE.split(text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**") and len(part) > 4:
            out.extend(parse_inline_runs(part[2:-2], size_pt, True, italic, citation_map))
        elif part.startswith("`") and part.endswith("`") and len(part) > 2:
            out.append(make_text_run(part[1:-1], size_pt, bold, italic, code=True))
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            out.extend(parse_inline_runs(part[1:-1], size_pt, bold, True, citation_map))
        elif part.startswith("[") and "](" in part and part.endswith(")"):
            m = re.match(r"^\[([^\]]+)\]\((https?://[^)]+)\)$", part)
            out.append(make_text_run(f"{m.group(1)} ({m.group(2)})" if m else part, size_pt, bold, italic))
        elif citation_map and re.fullmatch(r"\[\d+\]", part):
            tag = citation_map.get(int(part[1:-1]))
            if tag:
                out.extend(make_field_runs(f"CITATION {tag} \\l 1033", part, size_pt, bold, italic))
            else:
                out.append(make_text_run(part, size_pt, bold, italic))
        else:
            out.append(make_text_run(part, size_pt, bold, italic))
    return out


def make_caption_element(label: str, ch_num: int, seq_num: int, text: str, keep_next: bool = False) -> OxmlElement:
    p, ppr = OxmlElement("w:p"), OxmlElement("w:pPr")
    ppr.append(parse_xml(f'<w:pStyle {nsdecls("w")} w:val="Caption"/>'))
    ppr.append(parse_xml(f'<w:jc {nsdecls("w")} w:val="center"/>'))
    ppr.append(parse_xml(f'<w:ind {nsdecls("w")} w:firstLine="0"/>'))
    bef, aft = ("120", "60") if label == "Bảng" else ("60", "160")
    ppr.append(parse_xml(f'<w:spacing {nsdecls("w")} w:before="{bef}" w:after="{aft}"/>'))
    if keep_next:
        ppr.append(OxmlElement("w:keepNext"))
    p.append(ppr)
    p.append(make_text_run(f"{label} ", 12.0, bold=True, italic=True))
    p.extend(make_field_runs("STYLEREF 1 \\s", str(ch_num), 12.0, bold=True, italic=True))
    p.append(make_text_run(".", 12.0, bold=True, italic=True))
    p.extend(make_field_runs(f"SEQ {label} \\* ARABIC \\s 1", str(seq_num), 12.0, bold=True, italic=True))
    p.append(make_text_run(": ", 12.0, bold=True, italic=True))
    p.extend(parse_inline_runs(text, 12.0, italic=True))
    return p


def make_toc_field(instr: str, style_id: str, hint: str) -> OxmlElement:
    p, ppr = OxmlElement("w:p"), OxmlElement("w:pPr")
    ppr.append(parse_xml(f'<w:pStyle {nsdecls("w")} w:val="{style_id}"/>'))
    ppr.append(parse_xml(f'<w:ind {nsdecls("w")} w:firstLine="0"/>'))
    p.append(ppr)
    p.extend(make_field_runs(instr, hint, 13.0, italic=True, dirty=True))
    return p


def configure_template_defaults(doc) -> None:
    ppr = doc.styles["Normal"]._element.get_or_add_pPr()
    jc = ppr.find(qn("w:jc")) or OxmlElement("w:jc")
    jc.set(qn("w:val"), "both")
    if jc.getparent() is None:
        ppr.append(jc)
    settings = doc.settings._element
    uf = settings.find(qn("w:updateFields"))
    if uf is None:
        settings.append(parse_xml(f'<w:updateFields {nsdecls("w")} w:val="true"/>'))
    else:
        uf.set(qn("w:val"), "true")


def _split_authors(authors_raw: str) -> list[str]:
    s = re.sub(r",?\s*\bet\s+al\b\.?", "", authors_raw, flags=re.I)
    s = re.sub(r",?\s*\bEd\b\.?", "", s)
    s = re.sub(r"\band\b", ",", s)
    return [n.strip() for n in s.split(",") if n.strip()] or ["Anonymous"]


def parse_ieee_references(lines: list[str]) -> list[dict]:
    refs: list[dict] = []
    for raw in lines:
        m = re.match(r"^\[(\d+)\]\s+(.+)$", raw.strip())
        if not m:
            continue
        num, body = int(m.group(1)), m.group(2).strip()
        year = (re.search(r"\b(19\d{2}|20\d{2})\b", body) or [None, "2026"])[1]
        tm = re.search(r'"([^"]+)"', body)
        clean = lambda s: re.sub(r"\*|`", "", s).strip()
        if tm:
            authors, title, rest = clean(body[:tm.start()].rstrip(", ")), clean(tm.group(1).rstrip(",.")), clean(body[tm.end():].lstrip(", "))
        else:
            parts = body.split(",", 1)
            authors, title, rest = clean(parts[0]), clean(parts[1] if len(parts) > 1 else body), ""
        um = re.search(r"(https?://\S+)", body)
        url = um.group(1).rstrip(".,)") if um else ""
        first_author = _split_authors(authors)[0]
        key = re.sub(r"[^A-Za-z0-9]", "", first_author.split()[-1]) or f"Src{num}"
        stype = "InternetSite" if url and not any(k in rest.lower() for k in ("proc.", "vol.", "ieee")) else (
            "ConferenceProceedings" if "proc." in rest.lower() else "JournalArticle"
        )
        refs.append({"num": num, "tag": f"Ref{num}_{key}{year}", "authors": authors, "title": title,
                     "venue": rest, "year": year, "url": url, "source_type": stype, "raw_text": body})
    return refs


def inject_bibliography_xml(docx_path: str, refs: list[dict]) -> bool:
    if not refs:
        return False
    items = []
    for r in refs:
        names = _split_authors(r["authors"])
        persons = "".join(
            f"<b:Person><b:Last>{escape(n.split()[-1])}</b:Last>"
            + (f"<b:First>{escape(' '.join(n.split()[:-1]))}</b:First>" if len(n.split()) > 1 else "")
            + "</b:Person>" for n in names
        )
        vtag = "ConferenceName" if r["source_type"] == "ConferenceProceedings" else (
            "InternetSiteTitle" if r["source_type"] == "InternetSite" else "JournalName"
        )
        vxml = f"<b:{vtag}>{escape(r['venue'][:180])}</b:{vtag}>" if r["venue"] else ""
        uxml = f"<b:URL>{escape(r['url'])}</b:URL>" if r["url"] else ""
        items.append(
            f"<b:Source><b:Tag>{escape(r['tag'])}</b:Tag><b:SourceType>{r['source_type']}</b:SourceType>"
            f"<b:Guid>{{CE340-REF-{r['num']:04d}-0000-000000000000}}</b:Guid>"
            f"<b:Author><b:Author><b:NameList>{persons}</b:NameList></b:Author></b:Author>"
            f"<b:Title>{escape(r['title'])}</b:Title><b:Year>{escape(r['year'])}</b:Year>{vxml}{uxml}</b:Source>"
        )
    xml_bytes = (
        '<?xml version="1.0" encoding="UTF-8" standalone="no"?>'
        f'<b:Sources SelectedStyle="\\IEEE2006OfficeOnline.xsl" StyleName="IEEE" '
        f'xmlns:b="{BIB_NS}" xmlns="{BIB_NS}">{"".join(items)}</b:Sources>'
    ).encode("utf-8")
    tmp = docx_path + ".bibtmp"
    replaced = False
    with zipfile.ZipFile(docx_path, "r") as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            if item.filename == "customXml/item1.xml":
                zout.writestr(item, xml_bytes)
                replaced = True
            else:
                zout.writestr(item, zin.read(item.filename))
    shutil.move(tmp, docx_path)
    return replaced
