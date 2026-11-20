"""Tactile animated large toggle switch component for EdgeGuard NIDS.

Inspired by Cloudflare WARP macOS interface with smooth animated thumb transitions.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from PySide6.QtCore import Property, QEasingCurve, QPropertyAnimation, QRectF, QSize, Qt, Signal
from PySide6.QtGui import QColor, QPainter, QPainterPath
from PySide6.QtWidgets import QAbstractButton


class ToggleSwitch(QAbstractButton):
    """Large tactile macOS-style toggle switch."""

    toggled_state = Signal(bool)

    def __init__(self, parent=None, active_color: str = "#F38020", inactive_color: str = "#E5E7EB"):
        super().__init__(parent)
        self._active_color = QColor(active_color)
        self._inactive_color = QColor(inactive_color)
        self._thumb_color = QColor("#FFFFFF")
        self._thumb_pos = 1.0  # 0.0 (off) to 1.0 (on)

        self._anim = QPropertyAnimation(self, b"thumb_pos", self)
        self._anim.setDuration(180)
        self._anim.setEasingCurve(QEasingCurve.InOutQuad)

        self.setCheckable(True)
        self.setChecked(True)
        self.setCursor(Qt.PointingHandCursor)
        self.setFixedSize(96, 52)

    def get_thumb_pos(self) -> float:
        return self._thumb_pos

    def set_thumb_pos(self, pos: float) -> None:
        self._thumb_pos = pos
        self.update()

    thumb_pos = Property(float, get_thumb_pos, set_thumb_pos)

    def sizeHint(self) -> QSize:
        return QSize(96, 52)

    def setChecked(self, checked: bool) -> None:
        super().setChecked(checked)
        target = 1.0 if checked else 0.0
        anim = getattr(self, "_anim", None)
        if anim:
            if anim.state() == QPropertyAnimation.Running:
                anim.stop()
            anim.setStartValue(self._thumb_pos)
            anim.setEndValue(target)
            anim.start()
        else:
            self._thumb_pos = target

    def nextCheckState(self) -> None:
        new_state = not self.isChecked()
        self.setChecked(new_state)
        self.toggled_state.emit(new_state)

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing, True)

        w = float(self.width())
        h = float(self.height())
        radius = h / 2.0
        padding = 4.0
        thumb_diameter = h - (padding * 2.0)

        # Interpolate track background color
        r = int(self._inactive_color.red() + (self._active_color.red() - self._inactive_color.red()) * self._thumb_pos)
        g = int(self._inactive_color.green() + (self._active_color.green() - self._inactive_color.green()) * self._thumb_pos)
        b = int(self._inactive_color.blue() + (self._active_color.blue() - self._inactive_color.blue()) * self._thumb_pos)
        current_track_color = QColor(r, g, b)

        # Draw track pill
        track_rect = QRectF(0, 0, w, h)
        track_path = QPainterPath()
        track_path.addRoundedRect(track_rect, radius, radius)
        painter.fillPath(track_path, current_track_color)

        # Calculate thumb position
        travel_distance = w - thumb_diameter - (padding * 2.0)
        thumb_x = padding + (self._thumb_pos * travel_distance)
        thumb_rect = QRectF(thumb_x, padding, thumb_diameter, thumb_diameter)

        # Draw soft shadow under thumb
        shadow_rect = QRectF(thumb_x, padding + 1.5, thumb_diameter, thumb_diameter)
        shadow_path = QPainterPath()
        shadow_path.addEllipse(shadow_rect)
        painter.fillPath(shadow_path, QColor(0, 0, 0, 35))

        # Draw circular white thumb
        thumb_path = QPainterPath()
        thumb_path.addEllipse(thumb_rect)
        painter.fillPath(thumb_path, self._thumb_color)
