"""EdgeGuard NIDS - Desktop Notification Dispatcher.
CE340: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013) - Phase 06
"""

import ipaddress
import logging
import os
import platform
import subprocess
import threading
from .state import AlertEvent

logger = logging.getLogger("edgeguard.notification")


def _sanitize_ip(ip_str: str) -> str:
    """Validate and sanitize IP address to prevent command/script injection."""
    try:
        return str(ipaddress.ip_address(ip_str.strip()))
    except (ValueError, AttributeError):
        return "0.0.0.0"


def _dispatch_worker(event: AlertEvent) -> None:
    """Worker executing native OS notification in background thread."""
    try:
        sys_name = platform.system()
        safe_ip = _sanitize_ip(event.src_ip)
        msg = f"Quét cổng từ {safe_ip} ({int(event.flow_count)} luồng)"
        title = "EdgeGuard NIDS"

        if sys_name == "Darwin":
            script = (
                "on run argv\n"
                "    display notification (item 1 of argv) with title (item 2 of argv) sound name \"Ping\"\n"
                "end run"
            )
            subprocess.run(["osascript", "-e", script, "--", msg, title], capture_output=True, timeout=1.0)
        elif sys_name == "Linux" and os.environ.get("DISPLAY"):
            subprocess.run(["notify-send", title, msg], capture_output=True, timeout=1.0)
        else:
            logger.debug("Desktop notification skipped on %s", sys_name)
    except Exception as exc:
        logger.debug("Failed to dispatch desktop notification: %s", exc)


def dispatch_desktop_notification(event: AlertEvent) -> None:
    """Deliver native desktop notification asynchronously without blocking packet pipeline."""
    threading.Thread(target=_dispatch_worker, args=(event,), daemon=True).start()
