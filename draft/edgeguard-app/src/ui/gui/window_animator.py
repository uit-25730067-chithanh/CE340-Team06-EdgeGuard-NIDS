"""Window transition and blossom animation helper for EdgeGuard NIDS.

Provides smooth macOS-native expand/scale blossom zoom animations from tray icon.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from typing import Optional, Tuple
from PySide6.QtCore import QEasingCurve, QParallelAnimationGroup, QPropertyAnimation, QRect
from PySide6.QtGui import QCursor, QGuiApplication
from PySide6.QtWidgets import QWidget


def compute_popup_geometry(
    target_w: int = 340,
    target_h: int = 460,
    anchor_rect: Optional[QRect] = None,
    margin: int = 10,
) -> Tuple[QRect, int]:
    """Compute screen-clamped popup rect and aligned notch arrow x position."""
    screen = QGuiApplication.screenAt(QCursor.pos()) or QGuiApplication.primaryScreen()
    s_geo = screen.availableGeometry() if screen else QRect(0, 31, 3360, 1859)

    if anchor_rect and anchor_rect.isValid() and anchor_rect.height() > 0:
        anchor_x = anchor_rect.center().x()
        anchor_y = anchor_rect.bottom() + 4
    else:
        anchor_x = s_geo.right() - 160
        anchor_y = s_geo.top() + 4

    desired_x = int(anchor_x - target_w / 2)
    min_x = s_geo.left() + margin
    max_x = s_geo.right() - target_w - margin
    final_x = max(min_x, min(desired_x, max_x))

    final_y = int(anchor_y)
    if final_y + target_h > s_geo.bottom() - margin:
        final_y = max(s_geo.top() + margin, int(s_geo.bottom() - target_h - margin))

    # Calculate relative arrow_x pointing to tray icon and clamp inside corners
    rel_x = anchor_x - final_x
    arrow_x = max(24, min(int(rel_x), target_w - 24))

    return QRect(final_x, final_y, target_w, target_h), arrow_x


def run_blossom_show(
    window: QWidget,
    target_w: int = 340,
    target_h: int = 460,
    anchor_rect: Optional[QRect] = None,
) -> QParallelAnimationGroup:
    """Animate window blossoming radially outward from tray icon."""
    target_rect, arrow_x = compute_popup_geometry(target_w, target_h, anchor_rect)
    if hasattr(window, "arrow_x"):
        window.arrow_x = arrow_x
    window.setGeometry(target_rect)

    if hasattr(window, "_prepare_blossom_show"):
        window._prepare_blossom_show()

    window.setWindowOpacity(0.0)
    window.show()
    window.raise_()
    window.activateWindow()

    group = QParallelAnimationGroup(window)
    if hasattr(window, "blossom_scale"):
        anim_scale = QPropertyAnimation(window, b"blossom_scale")
        anim_scale.setDuration(190)
        anim_scale.setStartValue(0.2)
        anim_scale.setEndValue(1.0)
        anim_scale.setEasingCurve(QEasingCurve.OutCubic)
        group.addAnimation(anim_scale)
    else:
        anim_geo = QPropertyAnimation(window, b"geometry")
        anim_geo.setDuration(190)
        anim_geo.setStartValue(target_rect)
        anim_geo.setEndValue(target_rect)
        group.addAnimation(anim_geo)

    anim_op = QPropertyAnimation(window, b"windowOpacity")
    anim_op.setDuration(170)
    anim_op.setStartValue(0.0)
    anim_op.setEndValue(1.0)
    anim_op.setEasingCurve(QEasingCurve.OutQuad)
    group.addAnimation(anim_op)

    if hasattr(window, "_finish_blossom_show"):
        group.finished.connect(window._finish_blossom_show)

    group.start()
    return group


def run_blossom_hide(window: QWidget) -> QParallelAnimationGroup:
    """Smoothly collapse window back up into tray icon (exact reverse of blossom show)."""
    if hasattr(window, "_prepare_blossom_hide"):
        window._prepare_blossom_hide()

    group = QParallelAnimationGroup(window)
    if hasattr(window, "blossom_scale"):
        anim_scale = QPropertyAnimation(window, b"blossom_scale")
        anim_scale.setDuration(180)
        anim_scale.setStartValue(getattr(window, "blossom_scale", 1.0))
        anim_scale.setEndValue(0.1)
        anim_scale.setEasingCurve(QEasingCurve.InCubic)
        group.addAnimation(anim_scale)
    else:
        cur_geo = window.geometry()
        anim_geo = QPropertyAnimation(window, b"geometry")
        anim_geo.setDuration(180)
        anim_geo.setStartValue(cur_geo)
        anim_geo.setEndValue(cur_geo)
        group.addAnimation(anim_geo)

    anim_op = QPropertyAnimation(window, b"windowOpacity")
    anim_op.setDuration(180)
    anim_op.setStartValue(window.windowOpacity())
    anim_op.setEndValue(0.0)
    anim_op.setEasingCurve(QEasingCurve.InQuart)
    group.addAnimation(anim_op)

    def _on_hide_done() -> None:
        window.hide()
        window.setWindowOpacity(1.0)
        if hasattr(window, "_finish_blossom_hide"):
            window._finish_blossom_hide()

    group.finished.connect(_on_hide_done)
    group.start()
    return group
