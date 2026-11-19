"""Animated Radar Pulse Widget for EdgeGuard NIDS status display.

Draws pulsing concentric circles and radar sweep reflecting current security state.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from PySide6.QtCore import QPointF, QTimer
from PySide6.QtGui import QColor, QPainter, QRadialGradient
from PySide6.QtWidgets import QWidget

from ..state import SecurityState


class RadarWidget(QWidget):
    """Visual circular radar widget indicating edge security state."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedSize(140, 140)
        self.state = SecurityState.SECURE
        self.pulse_phase = 0.0

        self.timer = QTimer(self)
        self.timer.timeout.connect(self._advance_pulse)
        self.timer.start(50)  # ~20 FPS low overhead

    def _advance_pulse(self) -> None:
        """Advance animation pulse phase."""
        self.pulse_phase = (self.pulse_phase + 0.04) % 1.0
        self.update()

    def set_security_state(self, state: SecurityState) -> None:
        """Update active security state and trigger repaint."""
        self.state = state
        self.update()

    def paintEvent(self, event) -> None:  # noqa: N802
        """Render concentric radar ripples and center status beacon."""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing, True)

        w, h = self.width(), self.height()
        center = QPointF(w / 2.0, h / 2.0)
        max_r = min(w, h) / 2.0 - 10.0

        color_map = {
            SecurityState.SECURE: QColor("#10B981"),
            SecurityState.MONITORING: QColor("#F59E0B"),
            SecurityState.ALERT: QColor("#EF4444"),
        }
        base_color = color_map.get(self.state, QColor("#10B981"))

        # Outer ripple ring
        ripple_r = max_r * self.pulse_phase
        ripple_alpha = int(140 * (1.0 - self.pulse_phase))
        ripple_color = QColor(base_color)
        ripple_color.setAlpha(max(0, ripple_alpha))
        painter.setPen(ripple_color)
        painter.setBrush(QColor(0, 0, 0, 0))
        painter.drawEllipse(center, ripple_r, ripple_r)

        # Static outer boundary
        boundary_color = QColor(base_color)
        boundary_color.setAlpha(60)
        painter.setPen(boundary_color)
        painter.drawEllipse(center, max_r, max_r)

        # Glowing center gradient beacon
        grad = QRadialGradient(center, 32)
        center_color = QColor(base_color)
        center_color.setAlpha(220)
        fade_color = QColor(base_color)
        fade_color.setAlpha(30)
        grad.setColorAt(0.0, center_color)
        grad.setColorAt(1.0, fade_color)

        painter.setPen(QColor(0, 0, 0, 0))
        painter.setBrush(grad)
        painter.drawEllipse(center, 32, 32)
        painter.end()
