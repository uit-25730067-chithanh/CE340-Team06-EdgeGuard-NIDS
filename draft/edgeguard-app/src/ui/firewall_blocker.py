"""Firewall integration module for EdgeGuard NIDS.

Provides cross-platform IP blocking capabilities on edge devices (macOS, Linux, Windows)
to isolate port scanning attackers at the network interface.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

import ipaddress
import logging
import os
import platform
import subprocess
from typing import List, Set

logger = logging.getLogger("EdgeGuard.Firewall")

DEFAULT_PROTECTED_IPS: Set[str] = {
    "192.168.1.1",
    "8.8.8.8", "8.8.4.4", "1.1.1.1", "1.0.0.1", "9.9.9.9",
}


class FirewallBlocker:
    """Manages system firewall rules to isolate malicious IPs."""

    def __init__(self, dry_run: bool = False):
        self.dry_run = dry_run
        self.os_type = platform.system().lower()
        self._blocked_ips: Set[str] = set()
        self._is_privileged = self._check_privileges()

    def _check_privileges(self) -> bool:
        """Check if current process has root/admin rights."""
        if self.dry_run:
            return True
        if self.os_type in ("darwin", "linux"):
            return hasattr(os, "geteuid") and os.geteuid() == 0
        if self.os_type == "windows":
            try:
                import ctypes
                return ctypes.windll.shell32.IsUserAnAdmin() != 0
            except Exception:
                return False
        return False

    @staticmethod
    def validate_ip(ip: str) -> str:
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
        if clean in DEFAULT_PROTECTED_IPS:
            raise ValueError(f"Blocking essential gateway or DNS resolver is prohibited: {clean}")
        return clean

    def block_ip(self, ip: str) -> bool:
        """Block incoming/outgoing traffic from given IP address."""
        clean_ip = self.validate_ip(ip)
        if clean_ip in self._blocked_ips:
            return True

        if not self._is_privileged and not self.dry_run:
            logger.error("Firewall block failed for %s: root/admin privileges required", clean_ip)
            return False

        if self.dry_run:
            logger.info("Firewall block simulated for %s (dry_run=True)", clean_ip)
            self._blocked_ips.add(clean_ip)
            return True

        success = False
        try:
            if self.os_type == "darwin":
                cmd = ["route", "add", clean_ip, "127.0.0.1", "-blackhole"]
                res = subprocess.run(cmd, capture_output=True, text=True, check=False)
                success = (res.returncode == 0)
            elif self.os_type == "windows":
                rule_name = f"EdgeGuard_Block_{clean_ip}"
                cmd = ["netsh", "advfirewall", "firewall", "add", "rule",
                       f"name={rule_name}", "dir=in", "action=block", f"remoteip={clean_ip}"]
                res = subprocess.run(cmd, capture_output=True, text=True, check=False)
                success = (res.returncode == 0)
            elif self.os_type == "linux":
                cmd = ["iptables", "-I", "INPUT", "-s", clean_ip, "-j", "DROP"]
                res = subprocess.run(cmd, capture_output=True, text=True, check=False)
                success = (res.returncode == 0)
            else:
                logger.warning("Unsupported OS for firewall: %s", self.os_type)
        except Exception as exc:
            logger.error("Failed to execute firewall block command for %s: %s", clean_ip, exc)
            return False

        if success:
            self._blocked_ips.add(clean_ip)
            logger.info("Successfully blocked IP: %s", clean_ip)
        else:
            logger.warning("Firewall rule execution failed for %s", clean_ip)
        return success

    def unblock_ip(self, ip: str) -> bool:
        """Remove firewall isolation rule for given IP address."""
        clean_ip = self.validate_ip(ip)
        if clean_ip not in self._blocked_ips:
            return True

        if not self._is_privileged and not self.dry_run:
            logger.error("Firewall unblock failed for %s: root/admin privileges required", clean_ip)
            return False

        if self.dry_run:
            self._blocked_ips.discard(clean_ip)
            return True

        success = False
        try:
            if self.os_type == "darwin":
                cmd = ["route", "delete", clean_ip]
                res = subprocess.run(cmd, capture_output=True, text=True, check=False)
                success = (res.returncode == 0)
            elif self.os_type == "windows":
                rule_name = f"EdgeGuard_Block_{clean_ip}"
                cmd = ["netsh", "advfirewall", "firewall", "delete", "rule", f"name={rule_name}"]
                res = subprocess.run(cmd, capture_output=True, text=True, check=False)
                success = (res.returncode == 0)
            elif self.os_type == "linux":
                cmd = ["iptables", "-D", "INPUT", "-s", clean_ip, "-j", "DROP"]
                res = subprocess.run(cmd, capture_output=True, text=True, check=False)
                success = (res.returncode == 0)
        except Exception as exc:
            logger.error("Failed to execute unblock command for %s: %s", clean_ip, exc)
            return False

        if success:
            self._blocked_ips.discard(clean_ip)
        return success

    def is_blocked(self, ip: str) -> bool:
        """Check if IP is currently in active blocklist."""
        try:
            clean_ip = self.validate_ip(ip)
            return clean_ip in self._blocked_ips
        except ValueError:
            return False

    def get_blocked_ips(self) -> List[str]:
        """Return list of all currently blocked IP addresses."""
        return sorted(list(self._blocked_ips))

    def clear_all(self) -> int:
        """Remove all active blocks."""
        count = 0
        for ip in list(self._blocked_ips):
            if self.unblock_ip(ip):
                count += 1
        return count
