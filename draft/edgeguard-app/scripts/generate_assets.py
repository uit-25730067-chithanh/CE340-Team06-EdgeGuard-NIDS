#!/usr/bin/env python3
"""Script to generate high-resolution PNG icon assets from SVG vector masters for EdgeGuard NIDS.

Generates Retina-ready icons across standard system tray sizes (16, 22, 32, 64, 128)
using PySide6 QtSvg rendering pipeline.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from pathlib import Path
from PySide6.QtCore import QRectF
from PySide6.QtGui import QImage, QPainter
from PySide6.QtSvg import QSvgRenderer

SIZES = [16, 22, 32, 64, 128]
THEMES = ["secure", "monitoring", "alert"]


def render_svg_to_png(svg_path: Path, out_path: Path, size: int) -> None:
    """Render single SVG file to square PNG with antialiasing."""
    renderer = QSvgRenderer(str(svg_path))
    if not renderer.isValid():
        raise ValueError(f"Invalid SVG file: {svg_path}")

    img = QImage(size, size, QImage.Format_ARGB32_Premultiplied)
    img.fill(0)

    painter = QPainter(img)
    painter.setRenderHint(QPainter.Antialiasing, True)
    painter.setRenderHint(QPainter.SmoothPixmapTransform, True)
    renderer.render(painter, QRectF(0, 0, size, size))
    painter.end()

    out_path.parent.mkdir(parents=True, exist_ok=True)
    success = img.save(str(out_path), "PNG")
    if not success:
        raise IOError(f"Failed to save PNG: {out_path}")


def main() -> None:
    """Batch generate all PNG variants from SVG assets."""
    assets_dir = Path(__file__).resolve().parent.parent / "assets"
    print(f"Generating icon assets in {assets_dir}...")

    total_generated = 0
    for theme in THEMES:
        svg_file = assets_dir / f"icon_{theme}.svg"
        if not svg_file.exists():
            print(f"Warning: SVG master not found: {svg_file}")
            continue

        # Generate sized variants
        for sz in SIZES:
            target_png = assets_dir / f"icon_{theme}_{sz}.png"
            render_svg_to_png(svg_file, target_png, sz)
            total_generated += 1

        # Default size (32x32)
        default_png = assets_dir / f"icon_{theme}.png"
        render_svg_to_png(svg_file, default_png, 32)
        total_generated += 1

    print(f"Successfully generated {total_generated} PNG assets.")


if __name__ == "__main__":
    main()
