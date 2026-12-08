"""Slidesgo-inspired Industrial-Modern architectural slide frames (6 variants A-F)
adapted 100% to EdgeGuard NIDS's authentic palette (#10B981 Emerald, #18181B Charcoal, #F5F6F7 Off-White)
with smooth corner radii harmonizing with flat vector illustrations and clear title/content/footer margins.
"""

from pathlib import Path
from typing import Dict

from PIL import Image, ImageDraw

W, H = 1920, 1080

CANVAS = (245, 246, 247)      # #F5F6F7 architectural off-white (Slidesgo PPE)
EMERALD = (16, 185, 129)      # #10B981 EdgeGuard primary brand accent
CHARCOAL = (24, 24, 27)       # #18181B architectural ink
GRAY_BLK = (214, 218, 222)    # #D6DADE architectural concrete gray
LINE_INK = (45, 50, 56)       # thin architectural rule ink


def _dot_grid(draw: ImageDraw.ImageDraw, x0: int, y0: int, cols: int, rows: int,
              step: int = 24, radius: int = 2, color=CHARCOAL) -> None:
    for r in range(rows):
        for c in range(cols):
            cx = x0 + c * step
            cy = y0 + r * step
            draw.ellipse((cx - radius, cy - radius, cx + radius, cy + radius), fill=color)


def _h_lines(draw: ImageDraw.ImageDraw, x0: int, y0: int, widths, step: int = 22) -> None:
    for idx, lw in enumerate(widths):
        y = y0 + idx * step
        draw.line((x0, y, x0 + lw, y), fill=LINE_INK, width=2)


def _v_lines(draw: ImageDraw.ImageDraw, x0: int, y0: int, heights, step: int = 22) -> None:
    for idx, lh in enumerate(heights):
        x = x0 + idx * step
        draw.line((x, y0, x, y0 + lh), fill=LINE_INK, width=2)


def _new_canvas() -> tuple:
    img = Image.new("RGB", (W, H), CANVAS)
    return img, ImageDraw.Draw(img)


def gen_frame_a_cover(out_path: Path) -> Path:
    """Variant A (Cover - Slidesgo PPE): bottom-left Emerald plinth + staggered lines + dot matrix."""
    img, d = _new_canvas()
    d.rounded_rectangle((-36, 668, 560, H + 36), radius=28, fill=EMERALD)
    d.rounded_rectangle((-24, 636, 360, 668), radius=12, fill=CHARCOAL)
    _dot_grid(d, 26, 804, 11, 10, step=26, radius=2)

    _h_lines(d, 0, 24, [760, 610, 520, 400], step=22)

    d.rounded_rectangle((W - 44, -24, W + 24, 940), radius=16, fill=GRAY_BLK)
    _v_lines(d, W - 132, 0, [340, 410, 480, 390], step=22)

    _dot_grid(d, 1360, 992, 22, 4, step=22, radius=2)

    img.save(out_path, format="PNG", optimize=True)
    return out_path


def gen_frame_b_toc(out_path: Path) -> Path:
    """Variant B (Agenda/TOC - Slidesgo PPE): top-left emerald tab + right emerald pillar."""
    img, d = _new_canvas()
    d.rounded_rectangle((-28, -28, 128, 188), radius=24, fill=EMERALD)
    _dot_grid(d, 24, 18, 13, 4, step=22, radius=2)

    d.rounded_rectangle((W - 58, 300, W + 24, 455), radius=18, fill=CHARCOAL)
    d.rounded_rectangle((W - 88, 458, W + 28, H + 28), radius=24, fill=EMERALD)
    _dot_grid(d, W - 70, 790, 3, 11, step=22, radius=2)

    d.rounded_rectangle((-18, 690, 38, H + 18), radius=14, fill=GRAY_BLK)
    _h_lines(d, 0, 944, [620, 520, 420, 320], step=18)

    d.rectangle((1210, H - 20, W - 88, H), fill=GRAY_BLK)

    img.save(out_path, format="PNG", optimize=True)
    return out_path


def gen_frame_c_split_right_visual(out_path: Path) -> Path:
    """Variant C (Left text / Right visual - Slidesgo PPE): left gray pillar + right emerald block."""
    img, d = _new_canvas()
    d.rounded_rectangle((-22, -22, 66, 580), radius=20, fill=GRAY_BLK)
    d.rounded_rectangle((-16, 582, 44, 658), radius=12, fill=CHARCOAL)
    _dot_grid(d, 16, 690, 3, 9, step=22, radius=2)

    _h_lines(d, 0, 962, [88, 72, 58, 44], step=18)

    d.rounded_rectangle((W - 80, 560, W + 28, H + 28), radius=24, fill=EMERALD)
    d.rounded_rectangle((W - 48, 438, W + 18, 556), radius=14, fill=GRAY_BLK)
    _dot_grid(d, W - 64, 24, 3, 16, step=22, radius=2)

    d.rectangle((1260, H - 20, W, H), fill=EMERALD)

    img.save(out_path, format="PNG", optimize=True)
    return out_path


def gen_frame_d_split_left_visual(out_path: Path) -> Path:
    """Variant D (Balanced visual/data - Slidesgo PPE): top-right emerald corner + bottom-left corner cap."""
    img, d = _new_canvas()
    _v_lines(d, 20, 0, [520, 450, 380, 310], step=18)

    d.rounded_rectangle((18, H - 94, 90, H - 22), radius=14, fill=CHARCOAL)
    d.rounded_rectangle((-16, H - 72, 72, H + 16), radius=16, fill=EMERALD)

    d.rounded_rectangle((1520, -24, W + 24, 112), radius=24, fill=EMERALD)
    _dot_grid(d, W - 66, 146, 3, 15, step=22, radius=2)
    _dot_grid(d, W - 66, 760, 3, 12, step=22, radius=2)

    d.rectangle((1460, H - 20, W, H), fill=GRAY_BLK)

    img.save(out_path, format="PNG", optimize=True)
    return out_path


def gen_frame_e_wide_data(out_path: Path) -> Path:
    """Variant E (Wide tables/charts/screenshots - Slidesgo PPE): left emerald L-bracket + right lines."""
    img, d = _new_canvas()
    d.rounded_rectangle((-14, 110, 34, 340), radius=12, fill=GRAY_BLK)

    d.rounded_rectangle((-20, 360, 56, H + 20), radius=18, fill=EMERALD)
    d.rectangle((0, H - 20, 620, H), fill=EMERALD)
    _dot_grid(d, 14, 460, 2, 22, step=22, radius=2)

    _v_lines(d, W - 76, 0, [300, 370, 440, 350], step=18)

    d.rounded_rectangle((W - 64, 760, W + 20, H + 20), radius=18, fill=GRAY_BLK)
    _dot_grid(d, W - 52, 780, 2, 11, step=22, radius=2)

    img.save(out_path, format="PNG", optimize=True)
    return out_path


def gen_frame_f_impact(out_path: Path) -> Path:
    """Variant F (Impact / Demo / Closing - Slidesgo PPE): bold left & top-right blocks."""
    img, d = _new_canvas()
    d.rounded_rectangle((-20, -20, 60, 740), radius=20, fill=EMERALD)
    d.rounded_rectangle((-14, 742, 38, 875), radius=12, fill=CHARCOAL)
    _dot_grid(d, 14, 28, 2, 16, step=22, radius=2)

    d.rounded_rectangle((1440, -24, W + 24, 86), radius=24, fill=EMERALD)
    d.rounded_rectangle((W - 60, -20, W + 20, 680), radius=20, fill=EMERALD)
    d.rounded_rectangle((W - 36, 682, W + 14, 940), radius=12, fill=GRAY_BLK)
    _dot_grid(d, W - 48, 120, 2, 20, step=22, radius=2)

    d.rectangle((0, H - 20, 820, H), fill=GRAY_BLK)
    _h_lines(d, 0, 944, [88, 74, 60, 46], step=18)

    img.save(out_path, format="PNG", optimize=True)
    return out_path


def generate_all_backgrounds(out_dir: Path, repo_root: Path) -> Dict[str, Path]:
    """Generate all 6 Slidesgo-inspired EdgeGuard Emerald architectural frame variants."""
    _ = repo_root
    out_dir.mkdir(parents=True, exist_ok=True)
    return {
        "A": gen_frame_a_cover(out_dir / "bg_frame_a.png"),
        "B": gen_frame_b_toc(out_dir / "bg_frame_b.png"),
        "C": gen_frame_c_split_right_visual(out_dir / "bg_frame_c.png"),
        "D": gen_frame_d_split_left_visual(out_dir / "bg_frame_d.png"),
        "E": gen_frame_e_wide_data(out_dir / "bg_frame_e.png"),
        "F": gen_frame_f_impact(out_dir / "bg_frame_f.png"),
    }
