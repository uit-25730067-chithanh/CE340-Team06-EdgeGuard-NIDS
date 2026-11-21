"""Network Interface Detection Engine for EdgeGuard NIDS.

Discovers active physical interfaces (Wi-Fi, Ethernet) with IPv4 addresses
and hardware port mapping across macOS, Windows, and Linux.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from dataclasses import dataclass
import platform
import socket
import subprocess
from typing import Dict, List, Optional
import psutil


@dataclass
class NetworkInterfaceInfo:
    """Detailed profile of a network adapter."""
    device: str
    name: str
    ip: str
    is_up: bool
    is_default: bool = False

    @property
    def id(self) -> str:
        return self.device

    def get_display_name(self, lang: str = "vi") -> str:
        """User-friendly label for combo box selection in specified language."""
        if self.device == "simulate":
            return "Simulation Mode (Demo traffic)" if lang == "en" else "Mô phỏng (Simulation Mode - 0 VND)"
        if lang == "en":
            status = " [Connected]" if self.is_default and self.ip else ""
            ip_part = f" ({self.ip})" if self.ip else " (No IP)"
        else:
            status = " [Đang kết nối]" if self.is_default and self.ip else ""
            ip_part = f" ({self.ip})" if self.ip else " (Chưa có IP)"
        return f"{self.device} • {self.name}{ip_part}{status}"

    @property
    def display_name(self) -> str:
        """User-friendly label for combo box selection."""
        try:
            from ..ui.gui.i18n import get_language
            return self.get_display_name(get_language())
        except Exception:
            return self.get_display_name("vi")


NetworkInterface = NetworkInterfaceInfo


def _get_macos_hardware_map() -> Dict[str, str]:
    """Map BSD device names to friendly names on macOS."""
    mapping: Dict[str, str] = {}
    if platform.system().lower() != "darwin":
        return mapping
    try:
        res = subprocess.run(
            ["networksetup", "-listallhardwareports"],
            capture_output=True, text=True, check=False, timeout=2.0
        )
        current_port = None
        for line in res.stdout.splitlines():
            if line.startswith("Hardware Port:"):
                current_port = line.split(":", 1)[1].strip()
            elif line.startswith("Device:") and current_port:
                dev = line.split(":", 1)[1].strip()
                mapping[dev] = current_port
                current_port = None
    except Exception:
        pass
    return mapping


def detect_network_interfaces() -> List[NetworkInterfaceInfo]:
    """Scan and return active physical network interfaces and simulation option."""
    results: List[NetworkInterfaceInfo] = []
    mac_map = _get_macos_hardware_map()

    try:
        stats = psutil.net_if_stats()
        addrs = psutil.net_if_addrs()
    except Exception:
        stats, addrs = {}, {}

    default_gw_iface = None
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
        for dev, addr_list in addrs.items():
            if any(a.family == socket.AF_INET and a.address == local_ip for a in addr_list):
                default_gw_iface = dev
                break
    except Exception:
        pass

    for dev, addr_list in addrs.items():
        if dev.startswith(("lo", "gif", "stf", "anpi", "bridge", "awdl", "llw", "utun", "ap")):
            continue
        ipv4 = ""
        for a in addr_list:
            if a.family == socket.AF_INET and not a.address.startswith("127."):
                ipv4 = a.address
                break
        is_up = stats[dev].isup if dev in stats else False
        if not ipv4 and not is_def:
            continue
        friendly_name = mac_map.get(dev, "Card Mạng" if not ipv4 else "Ethernet/Wi-Fi")
        is_def = (dev == default_gw_iface)
        results.append(NetworkInterfaceInfo(
            device=dev, name=friendly_name, ip=ipv4, is_up=is_up, is_default=is_def
        ))

    results.sort(key=lambda x: (not x.is_default, not bool(x.ip), not x.is_up, x.device))

    # Always provide Simulation Mode as a reliable option
    results.append(NetworkInterfaceInfo(
        device="simulate", name="Simulation Mode", ip="", is_up=True, is_default=False
    ))
    return results
