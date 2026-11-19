"""Tactile Pill Switch Toggle Widget inspired by Cloudflare WARP macOS menu bar.

Provides large 110x56px pill switch with smooth sliding thumb and stateful color feedback.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from typing import Optional
from PySide6.QtCore import Property, QEasingCurve, QPointF, QPropertyAnimation, Qt, Signal
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import QWidget

from ..state import SecurityState


class TactilePillSwitch(QWidget):
    """Large 110x56 tactile pill toggle with state-responsive background."""

    toggled = Signal(bool)

    def __init__(self, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self.setFixedSize(110, 56)
        self.setCursor(Qt.PointingHandCursor)
        self._checked = True
        self._security_state = SecurityState.SECURE
        self._thumb_pos = 1.0
        self._anim: Optional[QPropertyAnimation] = None

    def get_thumb_pos(self) -> float:
        return self._thumb_pos

    def set_thumb_pos(self, pos: float) -> None:
        self._thumb_pos = pos
        self.update()

    thumb_pos = Property(float, get_thumb_pos, set_thumb_pos)

    def isChecked(self) -> bool:
        return self._checked

    def setChecked(self, checked: bool, animate: bool = True) -> None:
        if self._checked == checked and not animate:
            return
        self._checked = checked
        target = 1.0 if checked else 0.0
        if animate:
            self._anim = QPropertyAnimation(self, b"thumb_pos")
            self._anim.setDuration(180)
            self._anim.setEasingCurve(QEasingCurve.OutCubic)
            self._anim.setStartValue(self._thumb_pos)
            self._anim.setEndValue(target)
            self._anim.start()
        else:
            self.set_thumb_pos(target)

    def set_security_state(self, state: SecurityState) -> None:
        self._security_state = state
        self.update()

    def mouseReleaseEvent(self, event) -> None:
        if event.button() == Qt.LeftButton and self.rect().contains(event.pos()):
            self.setChecked(not self._checked)
            self.toggled.emit(self._checked)
        super().mouseReleaseEvent(event)

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing, True)

        # 1. Background Pill Track
        if not self._checked:
            bg_color = QColor("#64748B")
        elif self._security_state == SecurityState.ALERT:
            bg_color = QColor("#EF4444")
        elif self._security_state == SecurityState.MONITORING:
            bg_color = QColor("#F59E0B")
        else:
            bg_color = QColor("#10B981")

        painter.setPen(Qt.NoPen)
        painter.setBrush(bg_color)
        painter.drawRoundedRect(0, 0, self.width(), self.height(), 28, 28)

        # 2. Tactile Sliding Thumb (Diameter: 46px, margin: 5px)
        thumb_d, margin = 46.0, 5.0
        travel = self.width() - thumb_d - 2 * margin
        x = margin + self._thumb_pos * travel
        y = margin

        # Subtle depth drop shadow
        painter.setBrush(QColor(0, 0, 0, 35))
        painter.drawEllipse(QPointF(x + thumb_d / 2.0, y + thumb_d / 2.0 + 1.5), thumb_d / 2.0, thumb_d / 2.0)

        # Pure white circular knob
        painter.setBrush(QColor("#FFFFFF"))
        painter.drawEllipse(QPointF(x + thumb_d / 2.0, y + thumb_d / 2.0), thumb_d / 2.0, thumb_d / 2.0)
