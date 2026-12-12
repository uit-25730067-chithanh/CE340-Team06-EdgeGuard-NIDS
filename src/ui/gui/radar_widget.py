"""Animated Radar Pulse Widget for EdgeGuard NIDS status display.

Draws pulsing concentric ripples and radar beacon reflecting security state
and dynamically adapts radiating wave frequency based on live network packet rate (PPS).
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

import math
from PySide6.QtCore import QPointF, QTimer
from PySide6.QtGui import QColor, QPainter, QPen, QRadialGradient
from PySide6.QtWidgets import QWidget

from ..state import SecurityState


class RadarWidget(QWidget):
    """Visual circular radar widget indicating edge security, protection status, and traffic throughput."""

    def __init__(self, parent=None, size: int = 130):
        super().__init__(parent)
        self.setFixedSize(size, size)
        self.state = SecurityState.SECURE
        self.is_active = True
        self.pulse_phase = 0.0
        self._target_step = 0.007
        self._current_step = 0.007
        self._pps = 0.0
        self._mb_s = 0.0

        self.timer = QTimer(self)
        self.timer.timeout.connect(self._advance_pulse)

    def showEvent(self, event) -> None:  # noqa: N802
        super().showEvent(event)
        timer = getattr(self, "timer", None)
        if self.is_active and timer and not timer.isActive():
            timer.start(40)

    def hideEvent(self, event) -> None:  # noqa: N802
        super().hideEvent(event)
        timer = getattr(self, "timer", None)
        if timer and timer.isActive():
            timer.stop()

    def set_traffic_rate(self, pps: float, mb_s: float = 0.0) -> None:
        """Dynamically adjust radiating pulse frequency based on network throughput (MB/s).
        
        Calm breathing baseline (< 1 MB/s): very slow expanding wave (~5.7s cycle).
        Scales gently from 1 MB/s to 10+ MB/s up to ~2.5s cycle without dizziness.
        """
        self._pps = max(0.0, float(pps))
        self._mb_s = max(0.0, float(mb_s)) if mb_s > 0.0 else (self._pps * 600.0) / 1048576.0
        if self._mb_s < 1.0:
            self._target_step = 0.007
        else:
            factor = min(1.0, math.log10(max(1.0, self._mb_s)) / 1.0)
            self._target_step = 0.007 + 0.009 * factor

    def _advance_pulse(self) -> None:
        """Advance animation pulse phase with calm exponential speed interpolation."""
        self._current_step = 0.92 * self._current_step + 0.08 * self._target_step
        self.pulse_phase = (self.pulse_phase + self._current_step) % 1.0
        self.update()

    def set_active(self, is_active: bool) -> None:
        """Toggle active radar wave pulse or static calm pause in Slate."""
        self.is_active = is_active
        if is_active:
            if not self.timer.isActive():
                self.timer.start(40)
        else:
            if self.timer.isActive():
                self.timer.stop()
        self.update()

    def set_security_state(self, state: SecurityState) -> None:
        """Update active security state and trigger repaint."""
        self.state = state
        self.update()

    def paintEvent(self, event) -> None:  # noqa: N802
        """Render radiating ripples and center status beacon."""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing, True)

        w, h = self.width(), self.height()
        center = QPointF(w / 2.0, h / 2.0)
        max_r = min(w, h) / 2.0 - 8.0

        if not self.is_active:
            base_color = QColor("#64748B")  # Slate gray for paused state
        else:
            color_map = {
                SecurityState.SECURE: QColor("#10B981"),      # Emerald Green (Đang bảo vệ)
                SecurityState.MONITORING: QColor("#F59E0B"),  # Amber Orange (Warning / Nghi vấn)
                SecurityState.ALERT: QColor("#EF4444"),       # Crimson Red (Cảnh báo xâm nhập)
            }
            base_color = color_map.get(self.state, QColor("#10B981"))

        # Radiating concentric ripples: 2 calm ripples with soft opacity
        painter.setBrush(QColor(0, 0, 0, 0))
        if self.is_active:
            for offset in (0.0, 0.5):
                phase = (self.pulse_phase + offset) % 1.0
                r = max_r * phase
                ripple_color = QColor(base_color)
                ripple_color.setAlpha(max(0, int(75 * (1.0 - phase))))
                pen = QPen(ripple_color, 1.5)
                painter.setPen(pen)
                painter.drawEllipse(center, r, r)
        else:
            static_color = QColor(base_color)
            static_color.setAlpha(40)
            painter.setPen(static_color)
            painter.drawEllipse(center, max_r * 0.55, max_r * 0.55)

        # Static outer boundary
        boundary = QColor(base_color)
        boundary.setAlpha(45 if self.is_active else 25)
        painter.setPen(boundary)
        painter.drawEllipse(center, max_r, max_r)

        # Glowing center gradient beacon
        grad = QRadialGradient(center, 26)
        center_col = QColor(base_color)
        center_col.setAlpha(190 if self.is_active else 100)
        fade_col = QColor(base_color)
        fade_col.setAlpha(20 if self.is_active else 10)
        grad.setColorAt(0.0, center_col)
        grad.setColorAt(1.0, fade_col)

        painter.setPen(QColor(0, 0, 0, 0))
        painter.setBrush(grad)
        painter.drawEllipse(center, 26, 26)

        # Center core dot
        painter.setBrush(base_color)
        painter.drawEllipse(center, 5, 5)
        painter.end()
