"""Network Interface Detection and Dynamic Watcher Engine for EdgeGuard NIDS.

Discovers active physical interfaces (Wi-Fi, Ethernet) across macOS, Windows,
and Linux. Monitors carrier status and dispatches connection resilience events.
Course: CE340 - AI for Embedded Systems, UIT. Lead: Dang Chi Thanh (25730067).
"""

from dataclasses import dataclass
import platform, socket, subprocess, threading
from typing import Any, Callable, Dict, List, Optional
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
        conn = (" [Connected]" if lang == "en" else " [Đang kết nối]") if (self.is_default and self.ip) else ""
        ip_txt = f" ({self.ip})" if self.ip else (" (No IP)" if lang == "en" else " (Chưa có IP)")
        return f"{self.device} • {self.name}{ip_txt}{conn}"

    @property
    def display_name(self) -> str:
        try:
            from ..ui.gui.i18n import get_language
            return self.get_display_name(get_language())
        except Exception:
            return self.get_display_name("vi")


NetworkInterface = NetworkInterfaceInfo


def _get_macos_hardware_map() -> Dict[str, str]:
    """Map BSD device names to friendly names on macOS."""
    mapping: Dict[str, str] = {}
    if platform.system().lower() != "darwin": return mapping
    try:
        res = subprocess.run(["networksetup", "-listallhardwareports"], capture_output=True, text=True, check=False, timeout=2.0)
        port = None
        for line in res.stdout.splitlines():
            if line.startswith("Hardware Port:"): port = line.split(":", 1)[1].strip()
            elif line.startswith("Device:") and port:
                mapping[line.split(":", 1)[1].strip()] = port; port = None
    except Exception: pass
    return mapping


def detect_network_interfaces() -> List[NetworkInterfaceInfo]:
    """Scan and return active physical network interfaces and simulation option."""
    results: List[NetworkInterfaceInfo] = []
    mac_map = _get_macos_hardware_map()
    try: stats, addrs = psutil.net_if_stats(), psutil.net_if_addrs()
    except Exception: stats, addrs = {}, {}

    default_gw_iface = None
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            local_ip = s.getsockname()[0]
        for dev, addr_list in addrs.items():
            if any(a.family == socket.AF_INET and a.address == local_ip for a in addr_list):
                default_gw_iface = dev; break
    except Exception: pass

    for dev, addr_list in addrs.items():
        if dev.startswith(("lo", "gif", "stf", "anpi", "bridge", "awdl", "llw", "utun", "ap")): continue
        ipv4 = next((a.address for a in addr_list if a.family == socket.AF_INET and not a.address.startswith("127.")), "")
        is_up = stats[dev].isup if dev in stats else False
        is_def = (dev == default_gw_iface)
        if not ipv4 and not is_def: continue
        friendly = mac_map.get(dev, "Card Mạng" if not ipv4 else "Ethernet/Wi-Fi")
        results.append(NetworkInterfaceInfo(device=dev, name=friendly, ip=ipv4, is_up=is_up, is_default=is_def))

    results.sort(key=lambda x: (not x.is_default, not bool(x.ip), not x.is_up, x.device))
    results.append(NetworkInterfaceInfo(device="simulate", name="Simulation Mode", ip="", is_up=True, is_default=False))
    return results


class DynamicInterfaceWatcher:
    """Thread-safe watcher monitoring interface carrier status, IP, and default routes."""

    def __init__(self, watched_interface: Optional[str] = None, poll_interval: float = 2.0,
                 callback: Optional[Callable[[str, NetworkInterfaceInfo], None]] = None) -> None:
        self.watched_interface, self.poll_interval = watched_interface, poll_interval
        self._listeners: List[Callable[[str, NetworkInterfaceInfo], None]] = [callback] if callback else []
        self._lock, self._stop_event = threading.Lock(), threading.Event()
        self._thread: Optional[threading.Thread] = None
        self._last_state: Dict[str, NetworkInterfaceInfo] = {}

    def add_listener(self, cb: Callable[[str, NetworkInterfaceInfo], None]) -> None:
        with self._lock:
            if cb not in self._listeners: self._listeners.append(cb)

    def remove_listener(self, cb: Callable[[str, NetworkInterfaceInfo], None]) -> None:
        with self._lock:
            if cb in self._listeners: self._listeners.remove(cb)

    def set_watched_interface(self, iface: Optional[str]) -> None:
        with self._lock: self.watched_interface = iface

    def _notify(self, event: str, info: NetworkInterfaceInfo) -> None:
        with self._lock: callbacks = list(self._listeners)
        for cb in callbacks:
            try: cb(event, info)
            except Exception: pass

    def check_interfaces(self) -> List[NetworkInterfaceInfo]:
        """Poll network interfaces and dispatch carrier/IP transition events."""
        try: current_list = detect_network_interfaces()
        except Exception: return []
        current = {i.device: i for i in current_list if i.device != "simulate"}
        target = self.watched_interface

        if target:
            if target in current:
                curr, prev = current[target], self._last_state.get(target)
                if prev is not None:
                    if prev.is_up and not curr.is_up: self._notify("carrier_lost", curr)
                    elif not prev.is_up and curr.is_up: self._notify("carrier_restored", curr)
                    elif prev.ip != curr.ip: self._notify("ip_changed", curr)
                self._last_state[target] = curr
            elif target in self._last_state:
                prev = self._last_state[target]
                lost = NetworkInterfaceInfo(device=target, name=prev.name, ip="", is_up=False, is_default=False)
                self._last_state[target] = lost
                self._notify("carrier_lost", lost)
        else:
            for dev, curr in current.items():
                prev = self._last_state.get(dev)
                if prev is not None:
                    if prev.is_up and not curr.is_up: self._notify("carrier_lost", curr)
                    elif not prev.is_up and curr.is_up: self._notify("carrier_restored", curr)
                    elif prev.ip != curr.ip: self._notify("ip_changed", curr)
            self._last_state = current
        return current_list

    def _run_loop(self) -> None:
        while not self._stop_event.is_set():
            try: self.check_interfaces()
            except Exception: pass
            self._stop_event.wait(self.poll_interval)

    def start(self) -> None:
        if self._thread and self._thread.is_alive(): return
        self._stop_event.clear()
        self._thread = threading.Thread(target=self._run_loop, daemon=True, name="InterfaceWatcher")
        self._thread.start()

    def stop(self, timeout: float = 2.0) -> None:
        self._stop_event.set()
        if self._thread and self._thread.is_alive():
            self._thread.join(timeout=timeout)
            self._thread = None

    def __enter__(self) -> "DynamicInterfaceWatcher":
        self.start(); return self

    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
        self.stop()

    @property
    def is_running(self) -> bool:
        return bool(self._thread and self._thread.is_alive() and not self._stop_event.is_set())
