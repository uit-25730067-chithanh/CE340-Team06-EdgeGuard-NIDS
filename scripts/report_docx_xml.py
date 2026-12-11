"""OOXML helpers for CE340 template-first Word report generation.

Provides Times New Roman / Courier New inline runs, clickable superscript IEEE
hyperlinks (`^[n]` -> `ref_n` bookmark), native Word footnotes (`word/footnotes.xml`),
STYLEREF/SEQ captions, dynamic TOC/LOF/LOT fields, heading numbering spacing,
and IEEE b:Sources XML injection into customXml/item1.xml.
"""

from __future__ import annotations

import re
import shutil
import zipfile
from xml.sax.saxutils import escape

from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
BIB_NS = "http://schemas.openxmlformats.org/officeDocument/2006/bibliography"
INLINE_RE = re.compile(
    r"(\*\*[^*\n]+?\*\*|`[^`\n]+`|(?<!\*)\*[^*\n]+?\*(?!\*)|\[[^\]]+\]\(https?://[^)]+\)|\[\^\d+\]|\[\d+\])"
)
FOOTNOTE_DEF_RE = re.compile(r"^\[\^(\d+)\]:\s*(.+)$")


def make_rpr(size_pt: float = 13.0, bold: bool = False, italic: bool = False,
             code: bool = False, color_hex: str = "000000",
             superscript: bool = False) -> OxmlElement:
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
    if superscript:
        va = OxmlElement("w:vertAlign")
        va.set(qn("w:val"), "superscript")
        rpr.append(va)
    return rpr


def make_text_run(text: str, size_pt: float = 13.0, bold: bool = False,
                  italic: bool = False, code: bool = False, color_hex: str = "000000",
                  superscript: bool = False) -> OxmlElement:
    r, t = OxmlElement("w:r"), OxmlElement("w:t")
    r.append(make_rpr(size_pt, bold, italic, code, color_hex, superscript))
    t.set(qn("xml:space"), "preserve")
    t.text = text
    r.append(t)
    return r


def make_ref_hyperlink(num_str: str, size_pt: float = 13.0,
                       bold: bool = False, italic: bool = False) -> OxmlElement:
    """Create clickable superscript citation [n] linking internally to bookmark ref_n."""
    hl = OxmlElement("w:hyperlink")
    hl.set(qn("w:anchor"), f"ref_{num_str}")
    hl.append(make_text_run(f"[{num_str}]", size_pt, bold, italic, color_hex="000000", superscript=True))
    return hl


def add_bookmark_to_paragraph(p: OxmlElement, name: str, bm_id: int) -> None:
    """Wrap paragraph content inside Word bookmarkStart/bookmarkEnd anchor."""
    bs = OxmlElement("w:bookmarkStart")
    bs.set(qn("w:id"), str(bm_id))
    bs.set(qn("w:name"), name)
    be = OxmlElement("w:bookmarkEnd")
    be.set(qn("w:id"), str(bm_id))
    ppr = p.find(qn("w:pPr"))
    if ppr is not None:
        ppr.addnext(bs)
    else:
        p.insert(0, bs)
    p.append(be)


def collect_footnotes(md_text: str) -> tuple[str, dict[str, str]]:
    """Extract `[^n]: ...` footnote definitions and return body markdown without definition lines."""
    defs: dict[str, str] = {}
    kept: list[str] = []
    for raw in md_text.splitlines():
        if m := FOOTNOTE_DEF_RE.match(raw.strip()):
            defs[m.group(1)] = m.group(2).strip()
        else:
            kept.append(raw)
    return "\n".join(kept), defs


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


def make_footnote_ref_run(fn_id: str, size_pt: float = 11.0, italic: bool = True,
                          custom_mark: str | None = None,
                          bold: bool = False) -> OxmlElement:
    r = OxmlElement("w:r")
    r.append(make_rpr(size_pt, bold=bold, italic=italic, color_hex="000000", superscript=True))
    ref = OxmlElement("w:footnoteReference")
    if custom_mark is not None:
        ref.set(qn("w:customMarkFollows"), "1")
    ref.set(qn("w:id"), fn_id)
    r.append(ref)
    if custom_mark is not None:
        t = OxmlElement("w:t")
        t.set(qn("xml:space"), "preserve")
        t.text = custom_mark
        r.append(t)
    return r


def make_compact_footnote_map(refs: list[dict]) -> dict[int, str]:
    """Build compact 1-line IEEE footnote text for each reference [1..N]."""
    out: dict[int, str] = {}
    for r in refs:
        persons, corp = _split_authors(r["authors"])
        if persons:
            auth = f"{persons[0]} et al." if (len(persons) > 2 or "et al" in r["authors"].lower()) else r["authors"]
        else:
            auth = corp
        title = r["title"]
        if len(title) > 62:
            title = title[:59].rstrip() + "..."
        tail = f", {r['year']}" if r.get("year") else ""
        dm = re.search(r"(doi:\s*\S+|https?://\S+)", r["raw_text"], re.I)
        if dm:
            tail += f", {dm.group(1).rstrip('.,)')}"
        out[r["num"]] = f"[{r['num']}] {auth}, \"{title}\"{tail}."
    return out


def parse_inline_runs(text: str, size_pt: float = 13.0, bold: bool = False,
                      italic: bool = False, citation_map: dict[int, str] | None = None,
                      footnote_state: dict | None = None,
                      link_citations: bool = True) -> list[OxmlElement]:
    out: list[OxmlElement] = []
    for part in INLINE_RE.split(text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**") and len(part) > 4:
            out.extend(parse_inline_runs(part[2:-2], size_pt, True, italic, citation_map, footnote_state, link_citations))
        elif part.startswith("`") and part.endswith("`") and len(part) > 2:
            out.append(make_text_run(part[1:-1], size_pt, bold, italic, code=True))
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            out.extend(parse_inline_runs(part[1:-1], size_pt, bold, True, citation_map, footnote_state, link_citations))
        elif part.startswith("[") and "](" in part and part.endswith(")"):
            m = re.match(r"^\[([^\]]+)\]\((https?://[^)]+)\)$", part)
            out.append(make_text_run(f"{m.group(1)} ({m.group(2)})" if m else part, size_pt, bold, italic))
        elif footnote_state is not None and re.fullmatch(r"\[\^\d+\]", part):
            key = part[2:-1]
            fn_text = footnote_state["defs"].get(key)
            if fn_text is None:
                raise KeyError(f"Undefined footnote key: [^{key}]")
            active = footnote_state["active"]
            fn_id = str(len(active) + 1)
            active.append((fn_id, fn_text))
            out.append(make_footnote_ref_run(fn_id, size_pt=11.0, italic=True))
        elif re.fullmatch(r"\[\d+\]", part):
            num_str = part[1:-1]
            num_int = int(num_str)
            if link_citations and (not citation_map or num_int in citation_map):
                emit_fn = False
                if footnote_state is not None and (ref_notes := footnote_state.get("ref_notes")) and num_int in ref_notes:
                    occ_idx = footnote_state.get("occ_counter", 0)
                    footnote_state["occ_counter"] = occ_idx + 1
                    skip_occs = footnote_state.get("skip_occs")
                    if skip_occs is not None:
                        emit_fn = occ_idx not in skip_occs
                    else:
                        seen = footnote_state.setdefault("seen_in_subsec", set())
                        if num_int not in seen:
                            seen.add(num_int)
                            emit_fn = True
                if emit_fn:
                    active = footnote_state["active"]
                    fn_id = str(len(active) + 1)
                    active.append((fn_id, ref_notes[num_int]))
                    hl = OxmlElement("w:hyperlink")
                    hl.set(qn("w:anchor"), f"ref_{num_str}")
                    hl.append(make_footnote_ref_run(fn_id, size_pt=size_pt, bold=bold, italic=italic, custom_mark=f"[{num_str}]"))
                    out.append(hl)
                else:
                    out.append(make_ref_hyperlink(num_str, size_pt, bold, italic))
            elif citation_map and num_int in citation_map:
                out.extend(make_field_runs(f"CITATION {citation_map[num_int]} \\l 1033", part, size_pt, bold, italic))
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


def make_populated_toc_paragraphs(
    instr: str,
    entries: list[tuple[str, str, str]],
    fallback_style: str,
    fallback_hint: str,
    size_pt: float = 12.0,
) -> list[OxmlElement]:
    """Create a multi-paragraph native Word TOC/LOF/LOT field pre-populated with cached entries."""
    if not entries:
        return [make_toc_field(instr, fallback_style, fallback_hint)]
    out: list[OxmlElement] = []
    indent_map = {"TOC1": 0, "TOC2": 360, "TOC3": 720, "TableofFigures": 0}
    for idx, (style_id, left_text, right_text) in enumerate(entries):
        p, ppr = OxmlElement("w:p"), OxmlElement("w:pPr")
        ppr.append(parse_xml(f'<w:pStyle {nsdecls("w")} w:val="{style_id}"/>'))
        left_ind = indent_map.get(style_id, 0)
        ppr.append(parse_xml(f'<w:ind {nsdecls("w")} w:left="{left_ind}" w:firstLine="0"/>'))
        ppr.append(parse_xml(f'<w:tabs {nsdecls("w")}><w:tab w:val="right" w:leader="dot" w:pos="8777"/></w:tabs>'))
        p.append(ppr)
        if idx == 0:
            for fc_type, is_dirty in (("begin", True),):
                r, fc = OxmlElement("w:r"), OxmlElement("w:fldChar")
                r.append(make_rpr(size_pt))
                fc.set(qn("w:fldCharType"), fc_type)
                if is_dirty:
                    fc.set(qn("w:dirty"), "true")
                r.append(fc)
                p.append(r)
            r_ins, it = OxmlElement("w:r"), OxmlElement("w:instrText")
            r_ins.append(make_rpr(size_pt))
            it.set(qn("xml:space"), "preserve")
            it.text = f" {instr.strip()} "
            r_ins.append(it)
            p.append(r_ins)
            r_sep, fc_sep = OxmlElement("w:r"), OxmlElement("w:fldChar")
            r_sep.append(make_rpr(size_pt))
            fc_sep.set(qn("w:fldCharType"), "separate")
            r_sep.append(fc_sep)
            p.append(r_sep)
        is_bold = style_id == "TOC1"
        p.append(make_text_run(left_text, size_pt, bold=is_bold))
        r_tab = OxmlElement("w:r")
        r_tab.append(make_rpr(size_pt))
        r_tab.append(OxmlElement("w:tab"))
        p.append(r_tab)
        p.append(make_text_run(right_text, size_pt, bold=is_bold))
        if idx == len(entries) - 1:
            r_end, fc_end = OxmlElement("w:r"), OxmlElement("w:fldChar")
            r_end.append(make_rpr(size_pt))
            fc_end.set(qn("w:fldCharType"), "end")
            r_end.append(fc_end)
            p.append(r_end)
        out.append(p)
    return out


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
    # Compact space after heading numbers (e.g. "1.1. Đặt vấn đề...") instead of wide tab jump
    num_root = doc.part.numbering_part.numbering_definitions._numbering
    for lvl in num_root.findall(f".//{qn('w:abstractNum')}[@{qn('w:abstractNumId')}='0']/{qn('w:lvl')}"):
        if lvl.get(qn("w:ilvl")) not in ("0", "1", "2", "3"):
            continue
        suff = lvl.find(qn("w:suff"))
        if suff is None:
            suff = OxmlElement("w:suff")
            pstyle = lvl.find(qn("w:pStyle"))
            if pstyle is not None:
                pstyle.addnext(suff)
            else:
                lvl.insert(0, suff)
        suff.set(qn("w:val"), "space")
        lppr = lvl.find(qn("w:pPr"))
        if lppr is not None and (ind := lppr.find(qn("w:ind"))) is not None:
            ind.set(qn("w:left"), "0")
            ind.set(qn("w:hanging"), "0")


_CORP_HINT_RE = re.compile(r"\b(?:developers|community|project|team|consortium|foundation|group)\b", re.I)


def _split_authors(authors_raw: str) -> tuple[list[str], str]:
    s = re.sub(r",?\s*\bet\s+al\b\.?", "", authors_raw, flags=re.I)
    s = re.sub(r",?\s*\bEd\b\.?", "", s)
    s = re.sub(r"\band\b", ",", s)
    persons, corps = [], []
    for part in (p.strip() for p in s.split(",") if p.strip()):
        cleaned = re.sub(r"^the\s+", "", part, flags=re.I).strip()
        if _CORP_HINT_RE.search(cleaned):
            corps.append(cleaned)
        else:
            persons.append(part)
    corp = ", ".join(corps)
    if not persons and not corp:
        corp = "Anonymous"
    return persons, corp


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
        persons, corp = _split_authors(authors)
        lead = persons[0].split()[-1] if persons else corp.replace(" ", "")[:14]
        key = re.sub(r"[^A-Za-z0-9]", "", lead) or f"Src{num}"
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
        persons, corp = _split_authors(r["authors"])
        if persons:
            plist = "".join(
                f"<b:Person><b:Last>{escape(n.split()[-1])}</b:Last>"
                + (f"<b:First>{escape(' '.join(n.split()[:-1]))}</b:First>" if len(n.split()) > 1 else "")
                + "</b:Person>" for n in persons
            )
            author_inner = f"<b:NameList>{plist}</b:NameList>"
        else:
            author_inner = f"<b:Corporate>{escape(corp)}</b:Corporate>"
        vtag = "ConferenceName" if r["source_type"] == "ConferenceProceedings" else (
            "InternetSiteTitle" if r["source_type"] == "InternetSite" else "JournalName"
        )
        vxml = f"<b:{vtag}>{escape(r['venue'][:180])}</b:{vtag}>" if r["venue"] else ""
        uxml = f"<b:URL>{escape(r['url'])}</b:URL>" if r["url"] else ""
        items.append(
            f"<b:Source><b:Tag>{escape(r['tag'])}</b:Tag><b:SourceType>{r['source_type']}</b:SourceType>"
            f"<b:Guid>{{CE340-REF-{r['num']:04d}-0000-000000000000}}</b:Guid>"
            f"<b:Author><b:Author>{author_inner}</b:Author></b:Author>"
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


def _build_footnote_xml_str(fn_id: str, fn_text: str) -> str:
    def _run_xml(txt: str, bold: bool = False, italic: bool = False, code: bool = False, sup: bool = False, ref: bool = False) -> str:
        fname = "Courier New" if code else "Times New Roman"
        hpt = "18" if code else "20"
        b = "<w:b/>" if bold else ""
        i = "<w:i/>" if italic else ""
        va = '<w:vertAlign w:val="superscript"/>' if sup else ""
        inner = "<w:footnoteRef/>" if ref else f'<w:t xml:space="preserve">{escape(txt)}</w:t>'
        return (
            f'<w:r><w:rPr><w:rFonts w:ascii="{fname}" w:hAnsi="{fname}" w:cs="{fname}"/>'
            f'{b}{i}<w:color w:val="000000"/><w:sz w:val="{hpt}"/><w:szCs w:val="{hpt}"/>{va}</w:rPr>{inner}</w:r>'
        )

    m_ieee = re.match(r"^(\[\d+\])\s+(.+)$", fn_text.strip())
    if m_ieee:
        runs = [_run_xml(m_ieee.group(1), bold=True), _run_xml(" ")]
        body_text = m_ieee.group(2)
        ind_xml = '<w:ind w:left="420" w:hanging="420"/>'
    else:
        runs = [_run_xml("", bold=True, sup=True, ref=True), _run_xml(" ")]
        body_text = fn_text
        ind_xml = '<w:ind w:left="0" w:firstLine="0"/>'
    for tok in re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)").split(body_text.replace("—", " - ")):
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**") and len(tok) > 4:
            runs.append(_run_xml(tok[2:-2], bold=True))
        elif tok.startswith("*") and tok.endswith("*") and len(tok) > 2:
            runs.append(_run_xml(tok[1:-1], italic=True))
        elif tok.startswith("`") and tok.endswith("`") and len(tok) > 2:
            runs.append(_run_xml(tok[1:-1], code=True))
        else:
            runs.append(_run_xml(tok))
    return (
        f'<w:footnote w:id="{fn_id}"><w:p><w:pPr>'
        f'{ind_xml}<w:spacing w:after="40" w:line="240" w:lineRule="auto"/><w:jc w:val="both"/>'
        f'</w:pPr>{"".join(runs)}</w:p></w:footnote>'
    )


def inject_footnotes_xml(docx_path: str, active_footnotes: list[tuple[str, str]]) -> bool:
    """Write native Word footnotes into word/footnotes.xml preserving template namespaces & separators."""
    if not active_footnotes:
        return False
    tmp = docx_path + ".fntmp"
    with zipfile.ZipFile(docx_path, "r") as zin:
        items = {item.filename: zin.read(item.filename) for item in zin.infolist()}
    body_xml = "".join(_build_footnote_xml_str(fid, ftxt) for fid, ftxt in active_footnotes)
    if "word/footnotes.xml" in items:
        orig = items["word/footnotes.xml"].decode("utf-8")
        # Keep existing separator (-1) and continuationSeparator (0), strip any positive id footnotes, append ours
        cleaned = re.sub(r'<w:footnote\b(?![^>]*w:id="(?:-1|0)")[^>]*>.*?</w:footnote>', "", orig, flags=re.S)
        new_xml = cleaned.replace("</w:footnotes>", body_xml + "</w:footnotes>")
    else:
        new_xml = (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<w:footnotes xmlns:w="{W_NS}">'
            '<w:footnote w:type="separator" w:id="-1"><w:p><w:r><w:separator/></w:r></w:p></w:footnote>'
            '<w:footnote w:type="continuationSeparator" w:id="0"><w:p><w:r><w:continuationSeparator/></w:r></w:p></w:footnote>'
            f"{body_xml}</w:footnotes>"
        )
    items["word/footnotes.xml"] = new_xml.encode("utf-8")
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for fname, data in items.items():
            zout.writestr(fname, data)
    shutil.move(tmp, docx_path)
    return True
