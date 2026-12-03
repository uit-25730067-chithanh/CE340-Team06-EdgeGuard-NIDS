"""Firewall Block History & Device Resolution Helper for EdgeGuard NIDS.

Tracks blocked/unblocked attacker IPs, timestamps, reasons, and LAN device labels.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

import json
from pathlib import Path
import socket
import threading
import time
from typing import Any, Dict, List, Optional


def resolve_device_label(ip: str, timeout_sec: float = 0.4) -> str:
    """Resolve LAN hostname for an IP with a bounded wait and without mutating global socket state."""
    clean_ip = ip.strip()
    result: List[str] = []

    def _lookup() -> None:
        try:
            host = socket.gethostbyaddr(clean_ip)[0]
            if host and host != clean_ip:
                result.append(host)
        except Exception:
            pass

    worker = threading.Thread(target=_lookup, daemon=True)
    worker.start()
    worker.join(timeout=timeout_sec)
    return result[0] if result else "LAN Host"


class FirewallHistory:
    """Thread-safe history ledger for firewall block and unblock events."""

    def __init__(self, storage_path: Optional[Path] = None) -> None:
        self._lock = threading.Lock()
        self._storage_path = Path(storage_path) if storage_path else None
        self._records: List[Dict[str, Any]] = []
        self._load()

    def _load(self) -> None:
        if not self._storage_path or not self._storage_path.is_file():
            return
        try:
            data = json.loads(self._storage_path.read_text(encoding="utf-8"))
            if isinstance(data, list):
                self._records = [r for r in data if isinstance(r, dict) and r.get("ip")]
        except Exception:
            self._records = []

    def _save_locked(self) -> None:
        if not self._storage_path:
            return
        try:
            self._storage_path.parent.mkdir(parents=True, exist_ok=True)
            tmp = self._storage_path.with_suffix(".tmp")
            tmp.write_text(json.dumps(self._records, indent=2), encoding="utf-8")
            tmp.replace(self._storage_path)
        except Exception:
            pass

    def record_block(self, ip: str, reason: str = "PortScan",
                     device: Optional[str] = None, mode: str = "live") -> Dict[str, Any]:
        """Record a new active block event for an IP address."""
        with self._lock:
            for rec in self._records:
                if rec.get("ip") == ip and rec.get("status") == "active":
                    return dict(rec)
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
            for rec in self._records:
                if rec.get("ip") == ip and rec.get("status") == "active":
                    return dict(rec)
            self._records.append(entry)
            self._save_locked()
        return dict(entry)

    def record_unblock(self, ip: str) -> None:
        """Mark active block record(s) for an IP as unblocked."""
        now = time.time()
        with self._lock:
            changed = False
            for rec in reversed(self._records):
                if rec["ip"] == ip and rec["status"] == "active":
                    rec["status"] = "unblocked"
                    rec["unblocked_at"] = now
                    changed = True
            if changed:
                self._save_locked()

    def get_records(self) -> List[Dict[str, Any]]:
        """Return shallow copies of all block/unblock records, newest first."""
        with self._lock:
            return [dict(r) for r in reversed(self._records)]
