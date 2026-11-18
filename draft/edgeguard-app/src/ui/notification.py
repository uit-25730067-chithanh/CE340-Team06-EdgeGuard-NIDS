"""EdgeGuard NIDS - Desktop Notification Dispatcher.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 06 (Desktop Tray UI Application & Pipeline Integration)
"""

import logging
import os
import platform
import subprocess
from .state import AlertEvent

logger = logging.getLogger("edgeguard.notification")


def dispatch_desktop_notification(event: AlertEvent) -> None:
    """Deliver native desktop notification safely without crashing in headless/CI."""
    try:
        sys_name = platform.system()
        msg = f"Quét cổng từ {event.src_ip} ({event.flow_count} luồng)"
        if sys_name == "Darwin":
            script = f'display notification "{msg}" with title "EdgeGuard NIDS" sound name "Ping"'
            subprocess.run(["osascript", "-e", script], capture_output=True, timeout=0.5)
        elif sys_name == "Linux" and os.environ.get("DISPLAY"):
            subprocess.run(["notify-send", "EdgeGuard NIDS", msg], capture_output=True, timeout=0.5)
        else:
            logger.debug("Desktop notification skipped: headless environment or unsupported platform %s", sys_name)
    except Exception as exc:
        logger.debug("Failed to dispatch desktop notification: %s", exc)
