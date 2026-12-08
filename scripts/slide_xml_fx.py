"""OpenXML slide cleanup, fast 300ms transitions (zero click-lock animations), and PPTX audit."""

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

_FAST_FADE = (
    '<p:transition xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
    'xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" '
    'spd="fast" p14:dur="300"><p:fade/></p:transition>'
)

TRANSITIONS: Dict[int, str] = {i: _FAST_FADE for i in range(1, 19)}
DEFAULT_TRANSITION = _FAST_FADE


def clear_starter_slides(prs) -> None:
    """Remove starter slides and their package relationships cleanly."""
    sld_id_lst = prs.slides._sldIdLst
    for sld_id in list(sld_id_lst):
        r_id = sld_id.get(f"{{{NS['r']}}}id")
        if r_id:
            prs.part.drop_rel(r_id)
        sld_id_lst.remove(sld_id)


def apply_transition_and_animation(slide, slide_num: int, anim_shape_ids: Sequence[int]) -> None:
    """Attach fast 300ms fade transition and strip any click-trapping <p:timing> elements."""
    _ = anim_shape_ids
    sld_el = slide._element
    for old in sld_el.findall(f"{{{NS['p']}}}transition"):
        sld_el.remove(old)
    for old_timing in sld_el.findall(f"{{{NS['p']}}}timing"):
        sld_el.remove(old_timing)

    trans_xml = TRANSITIONS.get(slide_num, DEFAULT_TRANSITION)
    trans_el = etree.fromstring(trans_xml.encode("utf-8"))

    ext_lst = sld_el.find(f"{{{NS['p']}}}extLst")
    if ext_lst is not None:
        ext_lst.addprevious(trans_el)
    else:
        sld_el.append(trans_el)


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
            if "timing" in tags:
                errors.append(f"Slide {idx}: unexpected <p:timing> click-animation element found")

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

                if is_ph or sp_name == "ce340_bg_canvas" or sp_name.startswith("ce340_chrome"):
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
                max_bottom = 7.42 if is_footer_box else 6.98
                if x < 0.35 or y < 0.15 or x + w > 12.98 or y + h > max_bottom:
                    errors.append(
                        f"Slide {idx}: out-of-bounds box ({x:.2f},{y:.2f},{w:.2f}x{h:.2f}) '{full_txt[:25]}'"
                    )

                # Ignore purely decorative offset shadows, thin accent caps/rules, and inner framed images
                if sp_name in (
                    "ce340_accent_bar",
                    "ce340_shadow",
                    "ce340_framed_img",
                    "ce340_img_caption",
                ):
                    continue
                label = full_txt[:25] or sp_name or sp.tag.split("}")[-1]
                boxes.append((x, y, x + w, y + h, label))

            for i in range(len(boxes)):
                x1, y1, r1, b1, l1 = boxes[i]
                for j in range(i + 1, len(boxes)):
                    x2, y2, r2, b2, l2 = boxes[j]
                    ox = min(r1, r2) - max(x1, x2)
                    oy = min(b1, b2) - max(y1, y2)
                    if ox > 0.03 and oy > 0.03 and ox * oy > 0.02:
                        errors.append(f"Slide {idx}: overlap ({ox*oy:.2f} sq in) between '{l1}' and '{l2}'")

    return errors
