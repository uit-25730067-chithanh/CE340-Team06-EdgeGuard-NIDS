"""Window transition and blossom animation helper for EdgeGuard NIDS.

Provides smooth macOS-native expand/scale blossom zoom animations from tray icon.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from typing import Optional
from PySide6.QtCore import QEasingCurve, QParallelAnimationGroup, QPropertyAnimation, QRect
from PySide6.QtGui import QCursor
from PySide6.QtWidgets import QWidget


def run_blossom_show(
    window: QWidget,
    target_w: int = 340,
    target_h: int = 460,
    anchor_rect: Optional[QRect] = None,
) -> QParallelAnimationGroup:
    """Animate window blossoming radially outward from tray icon."""
    if anchor_rect and anchor_rect.isValid():
        x = int(anchor_rect.center().x() - target_w / 2)
        y = int(anchor_rect.bottom() + 4)
    else:
        c = QCursor.pos()
        x, y = int(c.x() - target_w / 2), int(c.y() + 8)

    target_rect = QRect(x, y, target_w, target_h)
    window.setGeometry(target_rect)

    if hasattr(window, "_prepare_blossom_show"):
        window._prepare_blossom_show()

    window.setWindowOpacity(0.05)
    window.show()
    window.raise_()
    window.activateWindow()

    group = QParallelAnimationGroup(window)
    if hasattr(window, "blossom_scale"):
        anim_scale = QPropertyAnimation(window, b"blossom_scale")
        anim_scale.setDuration(190)
        anim_scale.setStartValue(0.05)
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
    anim_op.setStartValue(0.05)
    anim_op.setEndValue(1.0)
    anim_op.setEasingCurve(QEasingCurve.OutQuad)
    group.addAnimation(anim_op)

    if hasattr(window, "_finish_blossom_show"):
        group.finished.connect(window._finish_blossom_show)

    group.start()
    return group


def run_blossom_hide(window: QWidget) -> QParallelAnimationGroup:
    """Smoothly shrink and fade out window back toward tray icon."""
    if hasattr(window, "_prepare_blossom_hide"):
        window._prepare_blossom_hide()

    group = QParallelAnimationGroup(window)
    if hasattr(window, "blossom_scale"):
        anim_scale = QPropertyAnimation(window, b"blossom_scale")
        anim_scale.setDuration(130)
        anim_scale.setStartValue(getattr(window, "blossom_scale", 1.0))
        anim_scale.setEndValue(0.05)
        anim_scale.setEasingCurve(QEasingCurve.InQuad)
        group.addAnimation(anim_scale)
    else:
        cur_geo = window.geometry()
        anim_geo = QPropertyAnimation(window, b"geometry")
        anim_geo.setDuration(130)
        anim_geo.setStartValue(cur_geo)
        anim_geo.setEndValue(cur_geo)
        group.addAnimation(anim_geo)

    anim_op = QPropertyAnimation(window, b"windowOpacity")
    anim_op.setDuration(130)
    anim_op.setStartValue(window.windowOpacity())
    anim_op.setEndValue(0.0)
    group.addAnimation(anim_op)

    def _on_hide_done() -> None:
        window.hide()
        window.setWindowOpacity(1.0)
        if hasattr(window, "_finish_blossom_hide"):
            window._finish_blossom_hide()

    group.finished.connect(_on_hide_done)
    group.start()
    return group
