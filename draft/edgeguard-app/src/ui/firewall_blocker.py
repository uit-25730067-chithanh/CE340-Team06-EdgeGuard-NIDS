"""Firewall integration module for EdgeGuard NIDS.

Provides cross-platform IP blocking capabilities on edge devices (macOS, Linux, Windows)
to isolate port scanning attackers at the network interface.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

import ipaddress
import logging
import os
from pathlib import Path
import platform
import re
import shlex
import socket
import subprocess
import sys
from typing import Dict, List, Optional, Set
from ..settings_manager import get_settings_path
from .firewall_history import FirewallHistory

logger = logging.getLogger("EdgeGuard.Firewall")

DEFAULT_PROTECTED_IPS: Set[str] = {
    "192.168.1.1", "8.8.8.8", "8.8.4.4", "1.1.1.1", "1.0.0.1", "9.9.9.9",
}


def _detect_system_protected_ips() -> Set[str]:
    """Detect local host IPs and default gateway across OSes without crashing when offline."""
    protected: Set[str] = set()
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            protected.add(s.getsockname()[0])
    except Exception:
        pass
    try:
        import psutil
        for addrs in psutil.net_if_addrs().values():
            for a in addrs:
                if a.family == socket.AF_INET and not a.address.startswith("127."):
                    protected.add(a.address)
    except Exception:
        pass
    try:
        sys_name = platform.system().lower()
        if sys_name == "darwin":
            out = subprocess.run(["route", "-n", "get", "default"], capture_output=True, text=True, timeout=1.0).stdout
            m = re.search(r"gateway:\s*(\S+)", out)
            if m:
                protected.add(m.group(1).strip())
        elif sys_name == "linux":
            out = subprocess.run(["ip", "route", "show", "default"], capture_output=True, text=True, timeout=1.0).stdout
            m = re.search(r"default via (\S+)", out)
            if m:
                protected.add(m.group(1).strip())
        elif sys_name == "windows":
            out = subprocess.run(["route", "print", "0.0.0.0"], capture_output=True, text=True, timeout=1.0).stdout
            for gw in re.findall(r"0\.0\.0\.0\s+0\.0\.0\.0\s+(\d{1,3}(?:\.\d{1,3}){3})", out):
                protected.add(gw.strip())
    except Exception:
        pass
    return {ip for ip in protected if ip}


class FirewallBlocker:
    """Manages system firewall rules to isolate malicious IPs."""

    _detect_system_protected_ips = staticmethod(_detect_system_protected_ips)

    def __init__(self, dry_run: bool = False, protected_ips: Optional[Set[str]] = None, history_path: Optional[Path] = None):
        self.dry_run = dry_run
        self.os_type = platform.system().lower()
        self._blocked_ips: Set[str] = set()
        if history_path is None and not dry_run and not os.environ.get("PYTEST_CURRENT_TEST"):
            history_path = get_settings_path().parent / "blocked_ips.json"
        self.history = FirewallHistory(storage_path=history_path)
        self._is_privileged = self._check_privileges()
        self.protected_ips: Set[str] = set(DEFAULT_PROTECTED_IPS) | _detect_system_protected_ips()
        if protected_ips:
            self.protected_ips.update(protected_ips)
        if not self.dry_run:
            self._sync_os_blocked_ips()
        self._restore_persisted_blocks()

    def _restore_persisted_blocks(self) -> None:
        """Restore active blocked IPs from persisted history and ensure OS rules are enforced."""
        for rec in self.history.get_records():
            if rec.get("status") != "active":
                continue
            try:
                clean = self.validate_ip(str(rec.get("ip", "")), protected=self.protected_ips)
            except ValueError:
                continue
            if clean not in self._blocked_ips:
                self._blocked_ips.add(clean)
                if not self.dry_run and self._is_privileged:
                    self._exec_firewall(clean, is_add=True)

    def _sync_os_blocked_ips(self) -> None:
        """Restore already-active OS blackhole routes into _blocked_ips on startup."""
        if self.os_type != "darwin":
            return
        try:
            out = subprocess.run(["netstat", "-rn", "-f", "inet"], capture_output=True, text=True, timeout=1.5).stdout
            for line in out.splitlines():
                parts = line.split()
                if len(parts) >= 3 and parts[1] == "127.0.0.1" and "B" in parts[2]:
                    try:
                        clean = self.validate_ip(parts[0], protected=self.protected_ips)
                    except ValueError:
                        continue
                    if clean not in self._blocked_ips:
                        self._blocked_ips.add(clean)
                        self.history.record_block(clean, reason="PortScan (Existing Rule)", mode="live")
        except Exception:
            pass

    def _check_privileges(self) -> bool:
        """Check if current process has root/admin rights."""
        if self.dry_run:
            return True
        if self.os_type == "darwin":
            if hasattr(os, "geteuid") and os.geteuid() == 0:
                return True
            return bool(getattr(sys, "frozen", False))
        if self.os_type == "linux":
            return hasattr(os, "geteuid") and os.geteuid() == 0
        if self.os_type == "windows":
            try:
                import ctypes
                return ctypes.windll.shell32.IsUserAnAdmin() != 0
            except Exception:
                return False
        return False

    @classmethod
    def validate_ip(cls, ip: str, protected: Optional[Set[str]] = None) -> str:
        """Validate, canonicalize, and protect essential gateway and DNS IPs."""
        try:
            addr = ipaddress.ip_address(ip.strip())
        except ValueError as e:
            raise ValueError(f"Invalid IP address format: {ip}") from e

        clean = str(addr)
        if addr.is_loopback or addr.is_unspecified:
            raise ValueError(f"Blocking loopback/unspecified IP is prohibited: {ip}")
        if addr.is_multicast or addr.is_reserved:
            raise ValueError(f"Blocking multicast/reserved IP is prohibited: {ip}")
        check_set = protected if protected is not None else DEFAULT_PROTECTED_IPS
        if clean in check_set:
            raise ValueError(f"Blocking essential gateway or DNS resolver is prohibited: {clean}")
        return clean

    def _build_firewall_cmd(self, clean_ip: str, is_add: bool) -> Optional[List[str]]:
        """Construct platform-specific firewall command for add or delete supporting IPv4/IPv6."""
        is_v6 = ":" in clean_ip
        if self.os_type == "darwin":
            if is_v6:
                return ["route", "add", "-inet6", clean_ip, "::1", "-blackhole"] if is_add else ["route", "delete", "-inet6", clean_ip]
            return ["route", "add", clean_ip, "127.0.0.1", "-blackhole"] if is_add else ["route", "delete", clean_ip]
        if self.os_type == "windows":
            rule_name = f"EdgeGuard_Block_{clean_ip.replace(':', '_')}"
            if is_add:
                return ["netsh", "advfirewall", "firewall", "add", "rule",
                        f"name={rule_name}", "dir=in", "action=block", f"remoteip={clean_ip}"]
            return ["netsh", "advfirewall", "firewall", "delete", "rule", f"name={rule_name}"]
        if self.os_type == "linux":
            cmd_bin = "ip6tables" if is_v6 else "iptables"
            flag = "-I" if is_add else "-D"
            return [cmd_bin, flag, "INPUT", "-s", clean_ip, "-j", "DROP"]
        return None

    def _exec_firewall(self, clean_ip: str, is_add: bool) -> bool:
        """Execute system command for firewall modification with timeout protection."""
        cmd = self._build_firewall_cmd(clean_ip, is_add)
        if not cmd:
            logger.warning("Unsupported OS for firewall: %s", self.os_type)
            return False
        try:
            if self.os_type == "darwin" and hasattr(os, "geteuid") and os.geteuid() != 0 and getattr(sys, "frozen", False):
                script = f'do shell script "{shlex.join(cmd)}" with administrator privileges'
                res = subprocess.run(["osascript", "-e", script], capture_output=True, text=True, check=False, timeout=30.0)
            else:
                res = subprocess.run(cmd, capture_output=True, text=True, check=False, timeout=2.0)
            if res.returncode == 0:
                return True
            if is_add and self.os_type == "darwin" and "file exists" in (res.stderr or "").lower():
                return True
            return False
        except Exception as exc:
            logger.error("Failed to execute firewall command for %s: %s", clean_ip, exc)
            return False

    def block_ip(self, ip: str, reason: str = "PortScan", device: Optional[str] = None) -> bool:
        """Block incoming/outgoing traffic from given IP address."""
        clean_ip = self.validate_ip(ip, protected=self.protected_ips)
        if clean_ip in self._blocked_ips:
            return True
        if not self._is_privileged and not self.dry_run:
            logger.error("Firewall block failed for %s: root/admin privileges required", clean_ip)
            return False
        if self.dry_run:
            logger.info("Firewall block simulated for %s (dry_run=True)", clean_ip)
            self._blocked_ips.add(clean_ip); self.history.record_block(clean_ip, reason=reason, device=device, mode="dry_run")
            return True

        if self._exec_firewall(clean_ip, is_add=True):
            self._blocked_ips.add(clean_ip); self.history.record_block(clean_ip, reason=reason, device=device, mode="live")
            logger.info("Successfully blocked IP: %s", clean_ip)
            return True
        logger.warning("Firewall rule execution failed for %s", clean_ip)
        return False

    def unblock_ip(self, ip: str) -> bool:
        """Remove firewall isolation rule for given IP address."""
        clean_ip = self.validate_ip(ip, protected=self.protected_ips)
        if clean_ip not in self._blocked_ips:
            return True
        if not self._is_privileged and not self.dry_run:
            logger.error("Firewall unblock failed for %s: root/admin privileges required", clean_ip)
            return False
        if self.dry_run:
            self._blocked_ips.discard(clean_ip); self.history.record_unblock(clean_ip)
            return True

        if self._exec_firewall(clean_ip, is_add=False):
            self._blocked_ips.discard(clean_ip); self.history.record_unblock(clean_ip)
            return True
        return False

    def is_blocked(self, ip: str) -> bool:
        """Check if IP is currently in active blocklist."""
        try:
            clean_ip = self.validate_ip(ip, protected=self.protected_ips)
            return clean_ip in self._blocked_ips
        except ValueError:
            return False

    def get_blocked_ips(self) -> List[str]:
        """Return list of all currently blocked IP addresses."""
        return sorted(list(self._blocked_ips))

    def get_block_history(self) -> List[Dict[str, object]]:
        """Return full block/unblock history records."""
        return self.history.get_records()

    def clear_all(self) -> int:
        """Remove all active blocks."""
        return sum(1 for ip in list(self._blocked_ips) if self.unblock_ip(ip))
