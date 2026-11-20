"""Window transition and blossom animation helper for EdgeGuard NIDS.

Provides smooth macOS-native expand/scale blossom zoom animations.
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
    """Animate window blossoming from tray icon anchor point."""
    if anchor_rect and anchor_rect.isValid():
        x = int(anchor_rect.center().x() - target_w / 2)
        y = int(anchor_rect.bottom() + 4)
    else:
        c = QCursor.pos()
        x, y = int(c.x() - target_w / 2), int(c.y() + 8)

    target_rect = QRect(x, y, target_w, target_h)
    start_rect = QRect(int(x + target_w / 2 - 20), y, 40, 40)

    window.setGeometry(start_rect)
    window.setWindowOpacity(0.1)
    window.show()
    window.raise_()
    window.activateWindow()

    group = QParallelAnimationGroup(window)
    anim_geo = QPropertyAnimation(window, b"geometry")
    anim_geo.setDuration(220)
    anim_geo.setStartValue(start_rect)
    anim_geo.setEndValue(target_rect)
    anim_geo.setEasingCurve(QEasingCurve.OutBack)

    anim_op = QPropertyAnimation(window, b"windowOpacity")
    anim_op.setDuration(180)
    anim_op.setStartValue(0.1)
    anim_op.setEndValue(1.0)
    anim_op.setEasingCurve(QEasingCurve.OutQuad)

    group.addAnimation(anim_geo)
    group.addAnimation(anim_op)
    group.start()
    return group


def run_blossom_hide(window: QWidget) -> QParallelAnimationGroup:
    """Smoothly shrink and fade out window back toward origin."""
    group = QParallelAnimationGroup(window)
    cur_geo = window.geometry()
    shrink_rect = QRect(int(cur_geo.x() + cur_geo.width() / 2 - 20), cur_geo.y(), 40, 40)

    anim_geo = QPropertyAnimation(window, b"geometry")
    anim_geo.setDuration(140)
    anim_geo.setStartValue(cur_geo)
    anim_geo.setEndValue(shrink_rect)
    anim_geo.setEasingCurve(QEasingCurve.InQuad)

    anim_op = QPropertyAnimation(window, b"windowOpacity")
    anim_op.setDuration(140)
    anim_op.setStartValue(window.windowOpacity())
    anim_op.setEndValue(0.0)
    anim_op.finished.connect(window.hide)

    group.addAnimation(anim_geo)
    group.addAnimation(anim_op)
    group.start()
    return group
