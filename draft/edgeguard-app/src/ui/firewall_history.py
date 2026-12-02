"""Firewall Block History & Device Resolution Helper for EdgeGuard NIDS.

Tracks blocked/unblocked attacker IPs, timestamps, reasons, and LAN device labels.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

import socket
import threading
import time
from typing import Any, Dict, List, Optional


def resolve_device_label(ip: str) -> str:
    """Resolve LAN hostname for an IP without blocking or spawning subprocesses."""
    clean_ip = ip.strip()
    old_timeout = socket.getdefaulttimeout()
    try:
        socket.setdefaulttimeout(0.4)
        host = socket.gethostbyaddr(clean_ip)[0]
        if host and host != clean_ip:
            return host
    except Exception:
        pass
    finally:
        socket.setdefaulttimeout(old_timeout)
    return "LAN Host"


class FirewallHistory:
    """Thread-safe history ledger for firewall block and unblock events."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._records: List[Dict[str, Any]] = []

    def record_block(self, ip: str, reason: str = "PortScan",
                     device: Optional[str] = None, mode: str = "live") -> Dict[str, Any]:
        """Record a new active block event for an IP address."""
        dev_label = device or resolve_device_label(ip)
        entry: Dict[str, Any] = {
            "ip": ip,
            "device": dev_label,
            "reason": reason,
            "blocked_at": time.time(),
            "unblocked_at": None,
            "status": "active",
            "mode": mode,
        }
        with self._lock:
            self._records.append(entry)
        return dict(entry)

    def record_unblock(self, ip: str) -> None:
        """Mark active block record(s) for an IP as unblocked."""
        now = time.time()
        with self._lock:
            for rec in reversed(self._records):
                if rec["ip"] == ip and rec["status"] == "active":
                    rec["status"] = "unblocked"
                    rec["unblocked_at"] = now

    def get_records(self) -> List[Dict[str, Any]]:
        """Return shallow copies of all block/unblock records, newest first."""
        with self._lock:
            return [dict(r) for r in reversed(self._records)]
