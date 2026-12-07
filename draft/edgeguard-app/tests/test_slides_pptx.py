"""Empirical verification tests for CE340 presentation slides (.pptx)."""

from pathlib import Path
import sys
import zipfile

from lxml import etree
from pptx import Presentation

REPO_ROOT = Path(__file__).resolve().parents[3]
SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from generate_slides_pptx import DEFAULT_OUTPUT, DEFAULT_TEMPLATE, build_deck  # noqa: E402
from slide_xml_fx import NS, verify_pptx  # noqa: E402


def test_committed_slide_deck_passes_xml_and_layout_audit():
    """Verify draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx exists and passes all layout/OOXML checks."""
    assert DEFAULT_OUTPUT.is_file(), f"Missing {DEFAULT_OUTPUT}"
    errors = verify_pptx(DEFAULT_OUTPUT, expected_slides=18)
    assert not errors, "Slide audit errors:\n" + "\n".join(errors)


def test_slide_deck_transitions_timings_and_demo_link():
    """Verify OOXML transitions, valid animation spid targets, and Slide 12 video link."""
    prs = Presentation(str(DEFAULT_OUTPUT))
    assert len(prs.slides) == 18

    # Slide 12 must either embed the demo video or expose a clickable link to it,
    # and the Drive link must stay reachable from the deck (Slide 15 contact panel).
    demo_url = "https://aceteam-uit.vercel.app/l/u4a0B4"

    def slide_links(slide):
        links = []
        for sh in slide.shapes:
            if sh.click_action.hyperlink.address:
                links.append(sh.click_action.hyperlink.address)
            if sh.has_text_frame:
                for p in sh.text_frame.paragraphs:
                    for r in p.runs:
                        if r.hyperlink and r.hyperlink.address:
                            links.append(r.hyperlink.address)
        return links

    with zipfile.ZipFile(DEFAULT_OUTPUT, "r") as zf:
        slide_12_rels = zf.read("ppt/slides/_rels/slide12.xml.rels").decode("utf-8")
    slide_12_has_video = ".mp4" in slide_12_rels
    assert slide_12_has_video or demo_url in slide_links(prs.slides[11])
    assert demo_url in slide_links(prs.slides[14])

    # Main slides 1..15 must have speaker notes
    for idx in range(15):
        notes_txt = prs.slides[idx].notes_slide.notes_text_frame.text.strip()
        assert notes_txt, f"Slide {idx + 1} is missing speaker notes"

    # Every spTgt spid in <p:timing> must resolve to a shape on the same slide
    with zipfile.ZipFile(DEFAULT_OUTPUT, "r") as zf:
        for idx in range(1, 19):
            root = etree.fromstring(zf.read(f"ppt/slides/slide{idx}.xml"))
            valid_ids = {
                cnv.get("id")
                for cnv in root.xpath(".//p:spTree//p:cNvPr", namespaces=NS)
                if cnv.get("id")
            }
            targets = [
                tgt.get("spid")
                for tgt in root.xpath(".//p:timing//p:spTgt", namespaces=NS)
            ]
            for spid in targets:
                assert spid in valid_ids, f"Slide {idx}: animation targets missing spid={spid}"


def test_slide_generator_reproduces_clean_deck(tmp_path: Path):
    """Verify generate_slides_pptx.build_deck reproduces an audit-clean deck."""
    out = tmp_path / "reproduced.pptx"
    build_deck(DEFAULT_TEMPLATE, out)
    assert out.is_file()
    assert not verify_pptx(out, expected_slides=18)
