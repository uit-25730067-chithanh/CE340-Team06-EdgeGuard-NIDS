"""Verification tests for CE340 final academic report Word deliverable."""

from __future__ import annotations

import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[3]
REPORT_DOCX = REPO_ROOT / "docs" / "CE340_Bao_cao_do_an.docx"
TEMPLATE_DOCX = REPO_ROOT / "docs" / "templates" / "4_mau_bao_cao_do_an.docx"
REPORT_MD = REPO_ROOT / "docs" / "academic" / "4-bao-cao-do-an.md"
SCRIPTS_DIR = REPO_ROOT / "scripts"
W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": W_NS}


def _load_xml(docx_path: Path, member: str) -> ET.Element:
    with zipfile.ZipFile(docx_path, "r") as z:
        return ET.fromstring(z.read(member))


def test_final_report_docx_exists_and_preserves_template_structure():
    assert REPORT_DOCX.is_file(), f"Missing compiled report: {REPORT_DOCX}"
    doc_root = _load_xml(REPORT_DOCX, "word/document.xml")
    tpl_root = _load_xml(TEMPLATE_DOCX, "word/document.xml")

    sect_prs = doc_root.findall(".//w:sectPr", NS)
    tpl_sects = tpl_root.findall(".//w:sectPr", NS)
    assert len(sect_prs) == len(tpl_sects) == 10
    assert sect_prs[0].find("w:pgBorders", NS) is not None
    assert sect_prs[1].find("w:pgBorders", NS) is not None

    # Normal style must be justified (both) and settings.xml must trigger updateFields
    styles_root = _load_xml(REPORT_DOCX, "word/styles.xml")
    normal_st = next(
        s for s in styles_root.findall("w:style", NS)
        if s.attrib.get(f"{{{W_NS}}}styleId") == "Normal"
    )
    jc = normal_st.find("w:pPr/w:jc", NS)
    assert jc is not None and jc.attrib.get(f"{{{W_NS}}}val") == "both"

    settings_root = _load_xml(REPORT_DOCX, "word/settings.xml")
    uf = settings_root.find("w:updateFields", NS)
    toc1_texts = [
        "".join(t.text or "" for t in p.findall(".//w:t", NS)).strip()
        for p in doc_root.findall(".//w:body/w:p", NS)
        if (ps := p.find("w:pPr/w:pStyle", NS)) is not None and ps.attrib.get(f"{{{W_NS}}}val") == "TOC1"
    ]
    has_populated_toc = bool(toc1_texts) and all(re.search(r"\d+$", t) for t in toc1_texts)
    assert (uf is not None and uf.attrib.get(f"{{{W_NS}}}val") == "true") or has_populated_toc


def test_final_report_cover_fields_and_no_leaked_placeholders():
    doc_root = _load_xml(REPORT_DOCX, "word/document.xml")
    full_text = "".join(t.text or "" for t in doc_root.findall(".//w:t", NS))

    for required in (
        "KHOA KHOA HỌC MÁY TÍNH",
        "CỬ NHÂN NGÀNH TRÍ TUỆ NHÂN TẠO",
        "ĐẶNG CHÍ THANH",
        "BÙI THỊ MỶ CẨM",
        "25730067",
        "25730013",
        "ThS. PHAN ĐÌNH DUY",
        "Tỷ lệ đóng góp của các thành viên",
        "PHỤ LỤC",
    ):
        assert required in full_text, f"Missing expected content: {required}"

    for forbidden in (
        "<TÊN SINH VIÊN>",
        "<TÊN ĐỒ ÁN",
        "<Tên Tiếng Anh>",
        "<TÊN NGÀNH>",
        "(Bold, size 14)",
        "theo đề cương và tiêu chí nghiệm thu của học phần",
        "LỜI CẢM ƠN",
        "Tại sao smarthome",
        "Chủ đề cấp độ 3",
        "Tên hình 1",
        "Tên bảng 1",
        "chưa lồng tiếng",
        "Nhấn chuột phải -> Update Field",
        "PR #33",
        "45943564450",
        "46699091342",
        "hoàn thiện sau mốc nộp",
    ):
        assert forbidden not in full_text, f"Leaked template/stale/internal text found: {forbidden}"

    # Verify UIT logo image appears on both outer and inner cover pages (before MỤC LỤC)
    A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
    cover_paras = []
    for p in doc_root.findall(".//w:body/w:p", NS):
        txt = "".join(t.text or "" for t in p.findall(".//w:t", NS))
        if "MỤC LỤC" in txt:
            break
        cover_paras.append(p)
    cover_imgs = sum(len(p.findall(f".//{{{A_NS}}}blip")) for p in cover_paras)
    assert cover_imgs == 2, f"Expected UIT logo on both covers (2 images), got {cover_imgs}"

    # Verify numbering uses compact space suffix after heading numbers
    num_root = _load_xml(REPORT_DOCX, "word/numbering.xml")
    lvl_suffs = [
        lvl.find("w:suff", NS).attrib.get(f"{{{W_NS}}}val")
        for lvl in num_root.findall(".//w:abstractNum[@w:abstractNumId='0']/w:lvl", NS)
        if lvl.attrib.get(f"{{{W_NS}}}ilvl") in ("0", "1", "2", "3") and lvl.find("w:suff", NS) is not None
    ]
    assert lvl_suffs == ["space", "space", "space", "space"]

    # Verify headings are not double-numbered (auto numbering handles Chương n / n.m)
    for p in doc_root.findall(".//w:body/w:p", NS):
        ps = p.find("w:pPr/w:pStyle", NS)
        if ps is None:
            continue
        st = ps.attrib.get(f"{{{W_NS}}}val", "")
        txt = "".join(t.text or "" for t in p.findall(".//w:t", NS)).strip()
        if st == "Heading1":
            assert not re.match(r"^Chương\s+\d+", txt), f"Double-numbered H1: {txt}"
        elif st in ("Heading2", "Heading3", "Heading4"):
            assert not re.match(r"^\d+\.\d+", txt), f"Double-numbered {st}: {txt}"


def test_final_report_dynamic_fields_citations_tables_and_coverage():
    doc_root = _load_xml(REPORT_DOCX, "word/document.xml")
    instrs = [el.text.strip() for el in doc_root.findall(".//w:instrText", NS) if el.text]

    assert any('TOC \\o "1-4"' in x for x in instrs)
    assert any('TOC \\h \\z \\c "Hình"' in x for x in instrs)
    assert any('TOC \\h \\z \\c "Bảng"' in x for x in instrs)
    assert sum(1 for x in instrs if "SEQ Hình" in x) == 14
    assert sum(1 for x in instrs if "SEQ Bảng" in x) == 15

    # Verify clickable superscript [n] hyperlinks -> ref_n bookmarks in TÀI LIỆU THAM KHẢO
    bookmarks = {bm.attrib.get(f"{{{W_NS}}}name") for bm in doc_root.findall(".//w:bookmarkStart", NS)}
    ref_links = [
        hl for hl in doc_root.findall(".//w:hyperlink", NS)
        if (hl.attrib.get(f"{{{W_NS}}}anchor") or "").startswith("ref_")
    ]
    assert len(ref_links) >= 15
    for hl in ref_links:
        assert hl.attrib.get(f"{{{W_NS}}}anchor") in bookmarks
        va = hl.find(".//w:vertAlign", NS)
        assert va is not None and va.attrib.get(f"{{{W_NS}}}val") == "superscript"

    # Verify native Word footnotes synchronized with cited references across sections (customMarkFollows avoids [n]^m collisions)
    fn_refs = doc_root.findall(".//w:footnoteReference", NS)
    assert len(fn_refs) >= 30
    assert all(r.attrib.get(f"{{{W_NS}}}customMarkFollows") == "1" for r in fn_refs)
    fn_root = _load_xml(REPORT_DOCX, "word/footnotes.xml")
    fn_entries = [fn for fn in fn_root.findall("w:footnote", NS) if int(fn.attrib.get(f"{{{W_NS}}}id", "0")) > 0]
    assert len(fn_entries) == len(fn_refs)
    assert all(fn.find(".//w:footnoteRef", NS) is None for fn in fn_entries)
    assert all(
        (ind := fn.find("w:p/w:pPr/w:ind", NS)) is not None and ind.attrib.get(f"{{{W_NS}}}hanging") == "420"
        for fn in fn_entries
    )

    # Verify strict sequential IEEE citation order in Markdown body ([1], [2], ..., [15])
    md_body = REPORT_MD.read_text(encoding="utf-8").split("# TÀI LIỆU THAM KHẢO")[0]
    first_order = list(dict.fromkeys(int(x) for x in re.findall(r"\[(\d+)\]", md_body)))
    assert first_order == list(range(1, 16)), f"IEEE citations out of order: {first_order}"

    with zipfile.ZipFile(REPORT_DOCX, "r") as z:
        bib_xml = z.read("customXml/item1.xml").decode("utf-8")
    assert "IEEE" in bib_xml
    assert bib_xml.count("<b:Source>") == 15
    assert "<b:Last>al.</b:Last>" not in bib_xml
    assert "<b:Last>developers</b:Last>" not in bib_xml
    assert "<b:Corporate>ONNX Runtime developers</b:Corporate>" in bib_xml
    assert "Ref8_Eddy2022" in bib_xml
    assert "Ref9_Jacob2018" in bib_xml
    assert "Ref10_Paszke2019" in bib_xml
    assert "Ref12_Biondi2024" in bib_xml

    tables = doc_root.findall(".//w:tbl", NS)
    assert len(tables) == 17  # 1 acronym table + 15 numbered tables + 1 appendix table
    for tbl in tables:
        rows = tbl.findall("w:tr", NS)
        assert rows[0].find("w:trPr/w:tblHeader", NS) is not None
        assert all(r.find("w:trPr/w:cantSplit", NS) is not None for r in rows)
        hdr_fills = {s.attrib.get(f"{{{W_NS}}}fill") for s in rows[0].findall(".//w:shd", NS)}
        assert hdr_fills == {"CCCCCC"}, f"Expected neutral human table header #CCCCCC, got {hdr_fills}"
        all_fills = {s.attrib.get(f"{{{W_NS}}}fill") for s in tbl.findall(".//w:shd", NS)}
        assert "1F3864" not in all_fills and "F4F8FC" not in all_fills

    sys.path.insert(0, str(SCRIPTS_DIR))
    from report_docx_blocks import verify_docx_coverage
    missing = verify_docx_coverage(REPORT_DOCX, REPORT_MD.read_text(encoding="utf-8"))
    assert missing == [], f"Markdown content missing from DOCX: {missing[:5]}"
