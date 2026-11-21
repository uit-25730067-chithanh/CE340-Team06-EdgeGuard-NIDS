"""EdgeGuard NIDS - Scapy Packet Sniffer & Capture Engine.
CE340: Đặng Chí Thanh (25730067) - Phase 05
"""

import threading, time
from typing import Any, Dict, List, Optional

try:
    from scapy.layers.inet import IP, TCP, UDP
    from scapy.layers.inet6 import IPv6
    from scapy.sendrecv import AsyncSniffer
except ImportError:
    IP = TCP = UDP = IPv6 = AsyncSniffer = None  # type: ignore

try:
    from src.capture.buffer import PacketBuffer
except ImportError:
    from .buffer import PacketBuffer


class PacketSniffer:
    """On-device asynchronous packet sniffer with zero-privilege simulation mode."""

    def __init__(
        self, interface: str = "en0", bpf_filter: str = "tcp or udp",
        simulate: bool = False, buffer_size: int = 1000,
    ) -> None:
        self.interface, self.bpf_filter, self.simulate = interface, bpf_filter, simulate
        self.buffer = PacketBuffer(maxsize=buffer_size)
        self._running: bool = False
        self._packets_captured: int = 0
        self._stop_event = threading.Event()
        self._sim_thread: Optional[threading.Thread] = None
        self._sniffer: Optional[Any] = None

    @staticmethod
    def l4_payload_len(ip: Any, l4: Any, l4_header_len: Optional[int] = None) -> int:
        """Return L4 payload bytes excluding IP/TCP/UDP headers and padding (CIC-IDS2017)."""
        if l4_header_len is None:
            dataofs = getattr(l4, "dataofs", None)
            l4_header_len = int(dataofs) * 4 if dataofs else len(bytes(l4)) - len(bytes(l4.payload))
        ip_len = getattr(ip, "len", None)  # IPv4 wire length
        if ip_len is not None:
            return max(0, int(ip_len) - int(getattr(ip, "ihl", 5) or 5) * 4 - l4_header_len)
        plen = getattr(ip, "plen", None)  # IPv6 payload length
        if plen is not None:
            return max(0, int(plen) - l4_header_len)
        return max(0, len(bytes(l4)) - l4_header_len)

    @staticmethod
    def extract_packet_dict(pkt: Any) -> Optional[Dict[str, Any]]:
        """Extract normalized network header dictionary from Scapy or raw packet."""
        if pkt is None:
            return None
        ip = pkt.getlayer(IP) if hasattr(pkt, "getlayer") and IP else None
        if ip is None and hasattr(pkt, "getlayer") and IPv6:
            ip = pkt.getlayer(IPv6)
        src_ip = str(getattr(ip, "src", "")) if ip else ""
        dst_ip = str(getattr(ip, "dst", "")) if ip else ""
        ts = float(getattr(pkt, "time", time.time()))

        tcp = pkt.getlayer(TCP) if hasattr(pkt, "getlayer") and TCP else None
        if tcp is not None:
            fl = int(getattr(tcp, "flags", 0))
            return {
                "src_ip": src_ip, "dst_ip": dst_ip,
                "src_port": int(getattr(tcp, "sport", 0)), "dst_port": int(getattr(tcp, "dport", 0)),
                "proto": "TCP", "length": PacketSniffer.l4_payload_len(ip, tcp), "timestamp": ts,
                "tcp_flags": {"SYN": bool(fl & 0x02), "ACK": bool(fl & 0x10), "FIN": bool(fl & 0x01), "RST": bool(fl & 0x04)},
                "tcp_window": int(getattr(tcp, "window", -1)),
            }
        udp = pkt.getlayer(UDP) if hasattr(pkt, "getlayer") and UDP else None
        if udp is not None:
            return {
                "src_ip": src_ip, "dst_ip": dst_ip,
                "src_port": int(getattr(udp, "sport", 0)), "dst_port": int(getattr(udp, "dport", 0)),
                "proto": "UDP", "length": PacketSniffer.l4_payload_len(ip, udp, l4_header_len=8), "timestamp": ts,
                "tcp_flags": {"SYN": False, "ACK": False, "FIN": False, "RST": False}, "tcp_window": -1,
            }
        return None

    def generate_simulated_packets(self, count: int = 20, attack_ratio: float = 0.3) -> List[Dict[str, Any]]:
        """Generate synthetic packet stream: Benign flows interleaved with PortScan SYN bursts."""
        packets: List[Dict[str, Any]] = []
        base_time = time.time()
        scan_ports = [21, 22, 23, 25, 53, 80, 110, 139, 443, 445, 1433, 3306, 3389, 8080, 8443]
        for i in range(count):
            t = base_time + (i * 0.005)
            step = int(1.0 / max(0.01, attack_ratio)) if attack_ratio > 0 else 0
            if step > 0 and i % step == 0:
                sp, dp = 40000 + (i % 1000), scan_ports[i % len(scan_ports)]
                packets.append({"src_ip": "10.0.0.99", "dst_ip": "192.168.1.100", "src_port": sp, "dst_port": dp,
                                "proto": "TCP", "length": 0, "timestamp": t,
                                "tcp_flags": {"SYN": True, "ACK": False, "FIN": False, "RST": False}, "tcp_window": 1024})
                packets.append({"src_ip": "192.168.1.100", "dst_ip": "10.0.0.99", "src_port": dp, "dst_port": sp,
                                "proto": "TCP", "length": 0, "timestamp": t + 0.0003,
                                "tcp_flags": {"SYN": False, "ACK": True, "FIN": False, "RST": True}, "tcp_window": 0})
            else:
                sp, dp = 50000 + (i % 100), 443 if (i % 2 == 0) else 53
                proto = "TCP" if (i % 2 == 0) else "UDP"
                packets.append({"src_ip": "192.168.1.100", "dst_ip": "192.168.1.1", "src_port": sp, "dst_port": dp,
                                "proto": proto, "length": 1448 if (i % 2 == 0) else 100, "timestamp": t,
                                "tcp_flags": {"SYN": (i % 4 == 0), "ACK": True, "FIN": False, "RST": False}, "tcp_window": 64240})
                packets.append({"src_ip": "192.168.1.1", "dst_ip": "192.168.1.100", "src_port": dp, "dst_port": sp,
                                "proto": proto, "length": 500 if (i % 2 == 0) else 80, "timestamp": t + 0.001,
                                "tcp_flags": {"SYN": False, "ACK": True, "FIN": False, "RST": False}, "tcp_window": 64240})
        return packets

    def simulate_traffic_stream(self, count: int = 20) -> List[Dict[str, Any]]:
        return self.generate_simulated_packets(count=count)

    def simulate_attack_stream(self, count: int = 20) -> List[Dict[str, Any]]:
        return self.generate_simulated_packets(count=count, attack_ratio=0.8)

    def _simulate_loop(self) -> None:
        while not self._stop_event.is_set():
            for pkt in self.generate_simulated_packets(count=8, attack_ratio=0.0):
                if self._stop_event.is_set(): break
                self.buffer.push(pkt); self._packets_captured += 1
            self._stop_event.wait(0.2)

    def inject_attack_burst(self, src_ip: str = "192.168.1.189", ports: Optional[List[int]] = None) -> None:
        """Inject synthetic PortScan attack burst to verify detection and alerts."""
        target_ports = ports or [22, 80, 443, 8080, 3389]
        now = time.time()
        for idx, dp in enumerate(target_ports):
            t, sp = now + (idx * 0.005), 52000 + idx
            self.buffer.push({"src_ip": src_ip, "dst_ip": "192.168.1.100", "src_port": sp, "dst_port": dp,
                              "proto": "TCP", "length": 0, "timestamp": t,
                              "tcp_flags": {"SYN": True, "ACK": False, "FIN": False, "RST": False}, "tcp_window": 1024})
            self.buffer.push({"src_ip": "192.168.1.100", "dst_ip": src_ip, "src_port": dp, "dst_port": sp,
                              "proto": "TCP", "length": 0, "timestamp": t + 0.0005,
                              "tcp_flags": {"SYN": False, "ACK": True, "FIN": False, "RST": True}, "tcp_window": 0})
            self._packets_captured += 2

    def _on_packet(self, pkt: Any) -> None:
        self._packets_captured += 1
        p = self.extract_packet_dict(pkt)
        if p is not None: self.buffer.push(p)

    def start(self) -> None:
        """Start packet collection in live interface mode or simulation mode."""
        if self._running: return
        self._running = True; self._stop_event.clear()
        if self.simulate:
            self._sim_thread = threading.Thread(target=self._simulate_loop, daemon=True)
            self._sim_thread.start()
        else:
            if AsyncSniffer is None: raise RuntimeError("Scapy is not available for live packet sniffing.")
            try:
                self._sniffer = AsyncSniffer(iface=self.interface, filter=self.bpf_filter, prn=self._on_packet, store=False)
                self._sniffer.start()
                time.sleep(0.08)
                if not getattr(self._sniffer, "thread", None) or not self._sniffer.thread.is_alive():
                    raise PermissionError("BPF device requires root privileges on macOS.")
            except (PermissionError, OSError, RuntimeError):
                self.simulate = True; self._sniffer = None
                self._sim_thread = threading.Thread(target=self._simulate_loop, daemon=True)
                self._sim_thread.start()

    def stop(self) -> None:
        """Stop packet collection and safely terminate background threads."""
        self._running = False
        self._stop_event.set()
        if self._sim_thread and self._sim_thread.is_alive():
            self._sim_thread.join(timeout=2.0)
            self._sim_thread = None
        if self._sniffer is not None and getattr(self._sniffer, "running", False):
            try:
                self._sniffer.stop()
            except Exception:
                pass
            self._sniffer.join(timeout=1.0)
            self._sniffer = None

    def get_stats(self) -> Dict[str, Any]:
        """Return runtime statistics for sniffer and ring buffer."""
        return {
            "packets_captured": self._packets_captured,
            "buffer_size": self.buffer.size(),
            "buffer_dropped": self.buffer.dropped_count,
            "buffer_total_pushed": self.buffer.total_pushed,
            "is_running": self.is_running,
            "interface": self.interface,
            "simulate": self.simulate,
        }

    @property
    def is_running(self) -> bool:
        return self._running
