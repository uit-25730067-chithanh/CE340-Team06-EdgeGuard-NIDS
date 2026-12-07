"""OpenXML slide cleanup, smooth transitions, entrance animations, and PPTX audit."""

from pathlib import Path
from typing import Dict, List, Sequence, Tuple
import zipfile

from lxml import etree

NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}
EMU_PER_INCH = 914400

_PUSH_UP = '<p:transition xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" spd="slow"><p:push dir="u"/></p:transition>'
_PRISM_2S = (
    '<p:transition xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
    'xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" '
    'xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" '
    'spd="slow" p14:dur="2000"><p14:prism isContent="1"/></p:transition>'
)

TRANSITIONS: Dict[int, str] = {
    1: '<p:transition xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" spd="med"><p:fade/></p:transition>',
    2: _PUSH_UP,
    3: _PRISM_2S,
    4: _PRISM_2S,
    5: _PRISM_2S,
    6: _PRISM_2S,
    7: _PRISM_2S,
    8: _PUSH_UP,
    9: _PUSH_UP,
    10: _PUSH_UP,
    11: _PUSH_UP,
    12: (
        '<p:transition xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
        'xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" '
        'xmlns:p15="http://schemas.microsoft.com/office/powerpoint/2012/main" '
        'xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" '
        'spd="slow" p14:dur="1250"><p15:prstTrans prst="peelOff"/></p:transition>'
    ),
    13: _PUSH_UP,
    14: _PUSH_UP,
    15: (
        '<p:transition xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
        'xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" '
        'xmlns:p15="http://schemas.microsoft.com/office/powerpoint/2012/main" '
        'xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" '
        'spd="slow" p14:dur="1250"><p15:prstTrans prst="airplane"/></p:transition>'
    ),
}
DEFAULT_TRANSITION = '<p:transition xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:wipe dir="r"/></p:transition>'


def clear_starter_slides(prs) -> None:
    """Remove starter slides and their package relationships cleanly."""
    sld_id_lst = prs.slides._sldIdLst
    for sld_id in list(sld_id_lst):
        r_id = sld_id.get(f"{{{NS['r']}}}id")
        if r_id:
            prs.part.drop_rel(r_id)
        sld_id_lst.remove(sld_id)


def _build_timing_xml(shape_ids: Sequence[int]) -> etree._Element:
    """Build valid OOXML staggered entrance fade-in animation (<p:timing> + <p:bldLst>)."""
    p_ns = NS["p"]
    children_xml = []
    bld_xml = []
    node_id = 4
    for idx, spid in enumerate(shape_ids):
        delay = idx * 90
        node_type = "withEffect" if idx == 0 else "afterEffect"
        children_xml.append(
            f'<p:par><p:cTn id="{node_id}" fill="hold">'
            f'<p:stCondLst><p:cond delay="{delay}"/></p:stCondLst>'
            f'<p:childTnLst><p:par><p:cTn id="{node_id+1}" presetID="10" presetClass="entr" '
            f'presetSubtype="0" grpId="0" nodeType="{node_type}" fill="hold">'
            f'<p:stCondLst><p:cond delay="0"/></p:stCondLst>'
            f'<p:childTnLst>'
            f'<p:set><p:cBhvr><p:cTn id="{node_id+2}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>'
            f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>'
            f'<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr>'
            f'<p:to><p:strVal val="visible"/></p:to></p:set>'
            f'<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{node_id+3}" dur="260"/>'
            f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cBhvr></p:animEffect>'
            f'</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>'
        )
        bld_xml.append(f'<p:bldP spid="{spid}" grpId="0"/>')
        node_id += 4

    xml = (
        f'<p:timing xmlns:p="{p_ns}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot">'
        f'<p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq">'
        f'<p:childTnLst><p:par><p:cTn id="3" fill="hold">'
        f'<p:stCondLst><p:cond delay="0"/></p:stCondLst>'
        f'<p:childTnLst>{"".join(children_xml)}</p:childTnLst>'
        f'</p:cTn></p:par></p:childTnLst></p:cTn>'
        f'<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
        f'<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst>'
        f'</p:seq></p:childTnLst></p:cTn></p:par></p:tnLst>'
        f'<p:bldLst>{"".join(bld_xml)}</p:bldLst></p:timing>'
    )
    return etree.fromstring(xml.encode("utf-8"))


def apply_transition_and_animation(slide, slide_num: int, anim_shape_ids: Sequence[int]) -> None:
    """Attach transition and staggered fade-in timing in OOXML schema order."""
    sld_el = slide._element
    for old in sld_el.findall(f"{{{NS['p']}}}transition"):
        sld_el.remove(old)
    # Keep an existing <p:timing> (e.g. the media play command written by add_movie)
    # unless this slide gets its own entrance animations.
    existing_timing = sld_el.find(f"{{{NS['p']}}}timing")
    if anim_shape_ids and existing_timing is not None:
        sld_el.remove(existing_timing)
        existing_timing = None

    trans_xml = TRANSITIONS.get(slide_num, DEFAULT_TRANSITION)
    trans_el = etree.fromstring(trans_xml.encode("utf-8"))

    ext_lst = sld_el.find(f"{{{NS['p']}}}extLst")
    if existing_timing is not None:
        existing_timing.addprevious(trans_el)
    elif ext_lst is not None:
        ext_lst.addprevious(trans_el)
    else:
        sld_el.append(trans_el)

    if anim_shape_ids:
        timing_el = _build_timing_xml(anim_shape_ids)
        if ext_lst is not None:
            ext_lst.addprevious(timing_el)
        else:
            sld_el.append(timing_el)


def verify_pptx(pptx_path: Path, expected_slides: int = 18) -> List[str]:
    """Audit generated PPTX directly from XML for overlaps, bounds, fonts, footers, and schema."""
    errors: List[str] = []
    if not pptx_path.is_file():
        return [f"Missing file: {pptx_path}"]

    size_mb = pptx_path.stat().st_size / (1024 * 1024)
    if size_mb > 25.0:
        errors.append(f"PPTX too large ({size_mb:.2f} MB > 25 MB)")

    with zipfile.ZipFile(pptx_path, "r") as zf:
        slide_names = sorted(
            [n for n in zf.namelist() if n.startswith("ppt/slides/slide") and n.endswith(".xml")],
            key=lambda s: int(s.replace("ppt/slides/slide", "").replace(".xml", "")),
        )
        if len(slide_names) != expected_slides:
            errors.append(f"Expected {expected_slides} slides, got {len(slide_names)}")

        for idx, sname in enumerate(slide_names, start=1):
            root = etree.fromstring(zf.read(sname))
            tags = [c.tag.split("}")[-1] for c in root]
            if "transition" not in tags:
                errors.append(f"Slide {idx}: missing <p:transition>")
            if "timing" in tags and "transition" in tags and tags.index("transition") > tags.index("timing"):
                errors.append(f"Slide {idx}: invalid OOXML order (<p:timing> before <p:transition>)")

            # Verify footer presence on slides 2..18
            all_text = "".join(t.text or "" for t in root.iterfind(".//a:t", NS))
            if idx >= 2 and "CE340" not in all_text:
                errors.append(f"Slide {idx}: missing CE340 footer")

            boxes: List[Tuple[float, float, float, float, str]] = []
            for sp in root.xpath(".//p:spTree/p:sp | .//p:spTree/p:pic | .//p:spTree/p:graphicFrame", namespaces=NS):
                is_ph = sp.find(".//p:nvSpPr/p:nvPr/p:ph", NS) is not None
                cnv = sp.find(".//p:cNvPr", NS)
                sp_name = cnv.get("name", "") if cnv is not None else ""
                full_txt = "".join(t.text or "" for t in sp.iterfind(".//a:t", NS))

                if "\u2014" in full_txt:
                    errors.append(f"Slide {idx}: em-dash found in '{full_txt[:40]}'")
                if "\n" in full_txt:
                    errors.append(f"Slide {idx}: raw newline found inside <a:t> '{full_txt[:40]}'")
                if "{{" in full_txt or "}}" in full_txt:
                    errors.append(f"Slide {idx}: residual placeholder in '{full_txt[:40]}'")

                for rpr in sp.iterfind(".//a:rPr", NS):
                    sz = rpr.get("sz")
                    if sz and int(sz) < 1000:
                        errors.append(f"Slide {idx}: font < 10pt ({int(sz)/100:.1f}pt) in '{full_txt[:30]}'")

                if is_ph:
                    continue
                xfrm = sp.find("./p:spPr/a:xfrm", NS)
                if xfrm is None:
                    xfrm = sp.find("./p:xfrm", NS)
                if xfrm is None:
                    continue
                off = xfrm.find("a:off", NS)
                ext = xfrm.find("a:ext", NS)
                if off is None or ext is None:
                    continue
                x = int(off.get("x", "0")) / EMU_PER_INCH
                y = int(off.get("y", "0")) / EMU_PER_INCH
                w = int(ext.get("cx", "0")) / EMU_PER_INCH
                h = int(ext.get("cy", "0")) / EMU_PER_INCH

                is_footer_box = sp_name.startswith("ce340_footer_")
                max_bottom = 7.42 if is_footer_box else 7.05
                if x < 0.35 or y < 0.15 or x + w > 12.98 or y + h > max_bottom:
                    errors.append(
                        f"Slide {idx}: out-of-bounds box ({x:.2f},{y:.2f},{w:.2f}x{h:.2f}) '{full_txt[:25]}'"
                    )
                if sp_name != "ce340_accent_bar":
                    boxes.append((x, y, x + w, y + h, full_txt[:25] or sp.tag.split("}")[-1]))

            for i in range(len(boxes)):
                x1, y1, r1, b1, l1 = boxes[i]
                for j in range(i + 1, len(boxes)):
                    x2, y2, r2, b2, l2 = boxes[j]
                    ox = min(r1, r2) - max(x1, x2)
                    oy = min(b1, b2) - max(y1, y2)
                    if ox > 0.03 and oy > 0.03 and ox * oy > 0.02:
                        errors.append(f"Slide {idx}: overlap ({ox*oy:.2f} sq in) between '{l1}' and '{l2}'")

    return errors
