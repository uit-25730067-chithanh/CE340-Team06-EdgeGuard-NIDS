"""EdgeGuard NIDS - Desktop Notification Dispatcher.
CE340: Đặng Chí Thanh (25730067) - Phase 06
"""

import atexit
import ipaddress
import logging
import os
import platform
import queue
import subprocess
import threading
import time
from typing import List
from .state import AlertEvent

logger = logging.getLogger("edgeguard.notification")

_notification_queue: queue.Queue = queue.Queue(maxsize=100)
_worker_started = False
_worker_lock = threading.Lock()
_last_dispatch_time = 0.0
_ip_last_notified: dict = {}
_active_sound_procs: List[subprocess.Popen] = []


def _reap_sound_procs(wait_all: bool = False) -> None:
    """Reap finished audio subprocesses to prevent zombie handles or ResourceWarnings."""
    remaining: List[subprocess.Popen] = []
    for proc in _active_sound_procs:
        if wait_all:
            try:
                proc.wait(timeout=2.0)
            except Exception:
                try:
                    proc.kill()
                    proc.wait(timeout=1.0)
                except Exception:
                    pass
        elif proc.poll() is None:
            remaining.append(proc)
    _active_sound_procs[:] = remaining


atexit.register(_reap_sound_procs, wait_all=True)


def _is_os_notification_enabled() -> bool:
    """Check if desktop OS popups should be dispatched based strictly on runtime env."""
    val = os.environ.get("EDGEGUARD_ENABLE_OS_NOTIFICATION", "").strip().lower()
    if val in ("0", "false", "no", "off"):
        return False
    if val in ("1", "true", "yes", "on"):
        return True
    return os.environ.get("CI") != "true"


def _sanitize_ip(ip_str: str) -> str:
    """Validate and sanitize IP address to prevent command/script injection."""
    try:
        return str(ipaddress.ip_address(ip_str.strip()))
    except (ValueError, AttributeError):
        return "0.0.0.0"


def _play_platform_alert(title: str, message: str, sound: str = "Ping") -> None:
    """Play OS-native alert sound or popup cleanly without blocking the UI thread."""
    _reap_sound_procs(wait_all=False)
    sys_name = platform.system()
    if sys_name == "Darwin":
        if not sound:
            return
        sound_file = f"/System/Library/Sounds/{sound}.aiff"
        if os.path.exists(sound_file):
            _active_sound_procs.append(subprocess.Popen(["/usr/bin/afplay", sound_file]))
    elif sys_name == "Windows":
        try:
            import winsound
            winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)
        except Exception as exc:
            logger.debug("Windows alert beep skipped: %s", exc)
    elif sys_name == "Linux" and os.environ.get("DISPLAY"):
        subprocess.run(["notify-send", title, message], capture_output=True, timeout=1.0)
    else:
        logger.debug("Desktop notification skipped on %s", sys_name)


def _send_os_notification(event: AlertEvent) -> None:
    """Execute native OS notification command for an intrusion event."""
    if not _is_os_notification_enabled():
        return
    try:
        safe_ip = _sanitize_ip(event.src_ip)
        msg = f"Phát hiện hành vi quét cổng từ IP {safe_ip} ({int(event.flow_count)} luồng bất thường)"
        _play_platform_alert("[EdgeGuard] Phát hiện quét cổng", msg, sound="Ping")
    except Exception as exc:
        logger.debug("Failed to dispatch desktop notification: %s", exc)


def _notification_worker_loop() -> None:
    """Background daemon worker with pacing and bounded staleness to prevent HoL starvation."""
    global _last_dispatch_time
    while True:
        try:
            event = _notification_queue.get()
            now = time.time()
            if now - event.timestamp > 15.0:
                _notification_queue.task_done()
                continue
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
    """Queue desktop notification with 3.0s per-IP debounce to prevent alert starvation."""
    if not _is_os_notification_enabled():
        return
    now = time.time()
    safe_ip = _sanitize_ip(event.src_ip)
    with _worker_lock:
        last_t = _ip_last_notified.get(safe_ip, 0.0)
        if now - last_t < 3.0:
            return
        _ip_last_notified[safe_ip] = now
        if len(_ip_last_notified) > 200:
            for k in list(_ip_last_notified.keys())[:50]:
                _ip_last_notified.pop(k, None)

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


def send_direct_notification(title: str, message: str, sound: str = "Ping") -> None:
    """Send immediate alert sound and native notification on macOS/Linux/Windows."""
    if not _is_os_notification_enabled():
        return
    try:
        _play_platform_alert(title, message, sound=sound)
    except Exception as exc:
        logger.debug("Failed to send direct notification: %s", exc)
