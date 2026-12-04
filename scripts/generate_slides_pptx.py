#!/usr/bin/env python3
"""Generate draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx from the lecturer's template.

Usage (from assignments/final_exam/):
    python3 scripts/generate_slides_pptx.py
    python3 scripts/generate_slides_pptx.py --verify-only
"""

import argparse
from pathlib import Path
import sys
from typing import List

from pptx import Presentation

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from slide_style import SlideContext
from slide_xml_fx import apply_transition_and_animation, clear_starter_slides, verify_pptx
from slides_part_a import build_slides_part_a
from slides_part_b import build_slides_part_b

ROOT = SCRIPTS_DIR.parent
DEFAULT_TEMPLATE = ROOT / "docs" / "templates" / "5_mau_slide_bao_cao.pptx"
DEFAULT_OUTPUT = ROOT / "draft" / "edgeguard-app" / "slides" / "CE340_Slide_bao_cao.pptx"


def build_deck(template_path: Path = DEFAULT_TEMPLATE, output_path: Path = DEFAULT_OUTPUT) -> Path:
    """Build the 18-slide defense deck and apply OpenXML transitions & animations."""
    prs = Presentation(str(template_path))
    clear_starter_slides(prs)

    contexts: List[SlideContext] = []
    build_slides_part_a(prs, ROOT, contexts.append)
    build_slides_part_b(prs, ROOT, contexts.append)

    for ctx in contexts:
        apply_transition_and_animation(ctx.slide, ctx.slide_num, ctx.anim_shapes)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(output_path))
    return output_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Build and verify CE340 defense slides (.pptx)")
    parser.add_argument("--template", type=Path, default=DEFAULT_TEMPLATE)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--verify-only", action="store_true")
    args = parser.parse_args()

    if not args.verify_only:
        out = build_deck(args.template, args.output)
        size_mb = out.stat().st_size / (1024 * 1024)
        print(f"Generated: {out} ({size_mb:.2f} MB)")

    errors = verify_pptx(args.output, expected_slides=18)
    if errors:
        print(f"Verification FAILED ({len(errors)} issues):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"Verification PASSED: 18 slides clean in {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
