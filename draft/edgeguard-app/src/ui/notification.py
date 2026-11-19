"""EdgeGuard NIDS - Desktop Notification Dispatcher.
CE340: Đặng Chí Thanh (25730067) - Phase 06
"""

import ipaddress
import logging
import os
import platform
import queue
import subprocess
import threading
import time
from .state import AlertEvent

logger = logging.getLogger("edgeguard.notification")

_notification_queue: queue.Queue = queue.Queue(maxsize=100)
_worker_started = False
_worker_lock = threading.Lock()
_last_dispatch_time = 0.0


def _sanitize_ip(ip_str: str) -> str:
    """Validate and sanitize IP address to prevent command/script injection."""
    try:
        return str(ipaddress.ip_address(ip_str.strip()))
    except (ValueError, AttributeError):
        return "0.0.0.0"


def _send_os_notification(event: AlertEvent) -> None:
    """Execute native OS notification command.

    Silenced by default to prevent OS desktop notification spam.
    Set EDGEGUARD_ENABLE_OS_NOTIFICATION=1 to enable real OS popups.
    """
    if os.environ.get("EDGEGUARD_ENABLE_OS_NOTIFICATION", "0") != "1":
        logger.debug("Desktop notification silenced by default.")
        return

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


def _notification_worker_loop() -> None:
    """Background daemon worker with pacing to avoid DoS while delivering all alerts."""
    global _last_dispatch_time
    while True:
        try:
            event = _notification_queue.get()
            now = time.time()
            elapsed = now - _last_dispatch_time
            if elapsed < 1.0:
                time.sleep(1.0 - elapsed)
            _send_os_notification(event)
            _last_dispatch_time = time.time()
            _notification_queue.task_done()
        except Exception:
            pass


def _ensure_worker_started() -> None:
    global _worker_started
    with _worker_lock:
        if not _worker_started:
            worker = threading.Thread(target=_notification_worker_loop, daemon=True)
            worker.start()
            _worker_started = True


def dispatch_desktop_notification(event: AlertEvent) -> None:
    """Queue desktop notification with rate-limiting and bounded buffer."""
    if os.environ.get("EDGEGUARD_ENABLE_OS_NOTIFICATION", "0") != "1":
        return
    _ensure_worker_started()
    try:
        _notification_queue.put_nowait(event)
    except queue.Full:
        try:
            _notification_queue.get_nowait()
            _notification_queue.task_done()
            _notification_queue.put_nowait(event)
        except Exception:
            pass
