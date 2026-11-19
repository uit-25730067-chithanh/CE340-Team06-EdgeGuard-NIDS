#!/usr/bin/env python3
"""Asset generation and rasterization engine for EdgeGuard NIDS.

Generates Retina-ready PNG icon assets from SVG vector masters for system tray
and desktop GUI (Lucide/Apple HIG style).
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

import argparse
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from PySide6.QtCore import QByteArray, QRectF
from PySide6.QtGui import QImage, QPainter
from PySide6.QtSvg import QSvgRenderer

TRAY_THEMES = ["secure", "monitoring", "alert"]
TRAY_SIZES = [16, 22, 32, 64, 128]

UI_ICONS = [
    "forensics", "forensics_dark", "close", "close_dark",
    "export", "export_dark", "trash", "trash_dark",
    "settings", "settings_dark", "shield", "shield_dark",
    "pause", "pause_dark", "dot_secure", "dot_monitoring", "dot_alert"
]
UI_SIZES = [16, 24, 32]

SVG_TEMPLATES = {
    "icon_forensics.svg": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" '
        'fill="none" stroke="#334155" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">\n'
        '  <path d="M3 3v16a2 2 0 0 0 2 2h16"/>\n'
        '  <path d="M18 17V9"/>\n'
        '  <path d="M13 17V5"/>\n'
        '  <path d="M8 17v-3"/>\n'
        '</svg>\n'
    ),
    "icon_forensics_dark.svg": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" '
        'fill="none" stroke="#E2E8F0" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">\n'
        '  <path d="M3 3v16a2 2 0 0 0 2 2h16"/>\n'
        '  <path d="M18 17V9"/>\n'
        '  <path d="M13 17V5"/>\n'
        '  <path d="M8 17v-3"/>\n'
        '</svg>\n'
    ),
    "icon_close.svg": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" '
        'fill="none" stroke="#64748B" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">\n'
        '  <line x1="18" y1="6" x2="6" y2="18"/>\n'
        '  <line x1="6" y1="6" x2="18" y2="18"/>\n'
        '</svg>\n'
    ),
    "icon_close_dark.svg": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" '
        'fill="none" stroke="#E2E8F0" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">\n'
        '  <line x1="18" y1="6" x2="6" y2="18"/>\n'
        '  <line x1="6" y1="6" x2="18" y2="18"/>\n'
        '</svg>\n'
    ),
    "icon_export.svg": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" '
        'fill="none" stroke="#334155" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">\n'
        '  <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/>\n'
        '  <polyline points="7 10 12 15 17 10"/>\n'
        '  <line x1="12" y1="15" x2="12" y2="3"/>\n'
        '</svg>\n'
    ),
    "icon_export_dark.svg": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" '
        'fill="none" stroke="#E2E8F0" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">\n'
        '  <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/>\n'
        '  <polyline points="7 10 12 15 17 10"/>\n'
        '  <line x1="12" y1="15" x2="12" y2="3"/>\n'
        '</svg>\n'
    ),
    "icon_trash.svg": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" '
        'fill="none" stroke="#334155" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">\n'
        '  <path d="M3 6h18"/>\n'
        '  <path d="M19 6v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6"/>\n'
        '  <path d="M8 6V4c0-1 1-2 2-2h4c1 0 2 1 2 2v2"/>\n'
        '  <line x1="10" y1="11" x2="10" y2="17"/>\n'
        '  <line x1="14" y1="11" x2="14" y2="17"/>\n'
        '</svg>\n'
    ),
    "icon_trash_dark.svg": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" '
        'fill="none" stroke="#E2E8F0" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">\n'
        '  <path d="M3 6h18"/>\n'
        '  <path d="M19 6v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6"/>\n'
        '  <path d="M8 6V4c0-1 1-2 2-2h4c1 0 2 1 2 2v2"/>\n'
        '  <line x1="10" y1="11" x2="10" y2="17"/>\n'
        '  <line x1="14" y1="11" x2="14" y2="17"/>\n'
        '</svg>\n'
    ),
    "icon_dot_secure.svg": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" fill="none">\n'
        '  <circle cx="12" cy="12" r="9" fill="#10B981" fill-opacity="0.15" stroke="#10B981" stroke-width="1.5" stroke-opacity="0.35"/>\n'
        '  <circle cx="12" cy="12" r="5" fill="#10B981"/>\n'
        '</svg>\n'
    ),
    "icon_dot_monitoring.svg": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" fill="none">\n'
        '  <circle cx="12" cy="12" r="9" fill="#F59E0B" fill-opacity="0.15" stroke="#F59E0B" stroke-width="1.5" stroke-opacity="0.35"/>\n'
        '  <circle cx="12" cy="12" r="5" fill="#F59E0B"/>\n'
        '</svg>\n'
    ),
    "icon_dot_alert.svg": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" fill="none">\n'
        '  <circle cx="12" cy="12" r="9" fill="#EF4444" fill-opacity="0.15" stroke="#EF4444" stroke-width="1.5" stroke-opacity="0.35"/>\n'
        '  <circle cx="12" cy="12" r="5" fill="#EF4444"/>\n'
        '</svg>\n'
    ),
}


def validate_svg(svg_path: Path) -> bool:
    """Validate SVG file using XML parser and QSvgRenderer."""
    try:
        content = svg_path.read_text(encoding="utf-8")
        ET.fromstring(content)
        renderer = QSvgRenderer(QByteArray(content.encode("utf-8")))
        return renderer.isValid()
    except Exception as e:
        print(f"Validation error in {svg_path.name}: {e}")
        return False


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
    if not img.save(str(out_path), "PNG"):
        raise IOError(f"Failed to save PNG: {out_path}")


def ensure_svg_templates(assets_dir: Path, force: bool = False) -> None:
    """Create or overwrite SVG masters from built-in templates."""
    for filename, content in SVG_TEMPLATES.items():
        svg_path = assets_dir / filename
        if force or not svg_path.exists():
            svg_path.write_text(content, encoding="utf-8")
            print(f"Generated SVG: {filename}")


def main() -> None:
    """Batch generate and validate all PNG variants from SVG assets."""
    parser = argparse.ArgumentParser(description="EdgeGuard NIDS Asset Engine")
    parser.add_argument("--regenerate-svg", action="store_true", help="Force regenerate SVG master files")
    parser.add_argument("--validate-only", action="store_true", help="Validate SVGs without rendering PNGs")
    args = parser.parse_args()

    assets_dir = Path(__file__).resolve().parent.parent / "assets"
    print(f"Checking assets in {assets_dir}...")
    ensure_svg_templates(assets_dir, force=args.regenerate_svg)

    all_svgs = sorted(assets_dir.glob("*.svg"))
    print(f"Validating {len(all_svgs)} SVG masters...")
    all_valid = True
    for p in all_svgs:
        valid = validate_svg(p)
        status = "OK" if valid else "FAIL"
        print(f"  [{status}] {p.name:<25} ({p.stat().st_size} bytes)")
        if not valid:
            all_valid = False

    if not all_valid:
        print("ERROR: One or more SVG files failed validation!")
        sys.exit(1)

    if args.validate_only:
        print("All SVG assets successfully validated.")
        return

    # Render Tray PNGs
    total_pngs = 0
    for theme in TRAY_THEMES:
        svg_file = assets_dir / f"icon_{theme}.svg"
        if not svg_file.exists():
            continue
        for sz in TRAY_SIZES:
            render_svg_to_png(svg_file, assets_dir / f"icon_{theme}_{sz}.png", sz)
            total_pngs += 1
        render_svg_to_png(svg_file, assets_dir / f"icon_{theme}.png", 32)
        total_pngs += 1

    # Render UI PNGs
    for icon_name in UI_ICONS:
        svg_file = assets_dir / f"icon_{icon_name}.svg"
        if not svg_file.exists():
            continue
        for sz in UI_SIZES:
            render_svg_to_png(svg_file, assets_dir / f"icon_{icon_name}_{sz}.png", sz)
            total_pngs += 1
        render_svg_to_png(svg_file, assets_dir / f"icon_{icon_name}.png", 24)
        total_pngs += 1

    print(f"Successfully generated {total_pngs} PNG assets.")


if __name__ == "__main__":
    main()
