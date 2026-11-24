"""EdgeGuard NIDS - Scapy Packet Sniffer & Resilient Capture Engine.

Handles live packet capture, carrier loss detection, socket cleanup,
deadlock-free auto-reconnection, and zero-privilege simulation mode.
Course: CE340 - AI for Embedded Systems, UIT. Lead: Dang Chi Thanh (25730067).
"""

import threading, time
from typing import Any, Dict, List, Optional

try:
    from scapy.sendrecv import AsyncSniffer
except ImportError:
    AsyncSniffer = None  # type: ignore

try:
    from src.capture.buffer import PacketBuffer
    from src.capture.packet_utils import extract_packet_dict, generate_simulated_packets, l4_payload_len
except ImportError:
    from .buffer import PacketBuffer
    from .packet_utils import extract_packet_dict, generate_simulated_packets, l4_payload_len


class PacketSniffer:
    """Asynchronous packet sniffer with socket hardening and carrier resilience."""

    l4_payload_len = staticmethod(l4_payload_len)
    extract_packet_dict = staticmethod(extract_packet_dict)

    def __init__(
        self, interface: str = "en0", bpf_filter: str = "tcp or udp",
        simulate: bool = False, buffer_size: int = 1000, auto_reconnect: bool = True,
    ) -> None:
        self.interface, self.bpf_filter, self.simulate = interface, bpf_filter, simulate
        self.auto_reconnect = auto_reconnect
        self.buffer = PacketBuffer(maxsize=buffer_size)
        self._running, self._carrier_lost, self._packets_captured = False, False, 0
        self._lock, self._stop_event = threading.RLock(), threading.Event()
        self._sim_thread: Optional[threading.Thread] = None
        self._sniffer: Optional[Any] = None

    def generate_simulated_packets(self, count: int = 20, attack_ratio: float = 0.3) -> List[Dict[str, Any]]:
        return generate_simulated_packets(count=count, attack_ratio=attack_ratio)

    def simulate_traffic_stream(self, count: int = 20) -> List[Dict[str, Any]]:
        return self.generate_simulated_packets(count=count, attack_ratio=0.0)

    def simulate_attack_stream(self, count: int = 20) -> List[Dict[str, Any]]:
        return self.generate_simulated_packets(count=count, attack_ratio=0.8)

    def inject_attack_burst(self, src_ip: str = "192.168.1.189", ports: Optional[List[int]] = None) -> None:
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
        p = extract_packet_dict(pkt)
        if p is not None: self.buffer.push(p)

    def _simulate_loop(self) -> None:
        while not self._stop_event.is_set():
            for pkt in self.generate_simulated_packets(count=8, attack_ratio=0.0):
                if self._stop_event.is_set(): break
                self.buffer.push(pkt); self._packets_captured += 1
            self._stop_event.wait(0.2)

    def _teardown_sniffer_socket(self, sniffer: Any) -> None:
        """Safely close and release underlying capture sockets and file descriptors."""
        if sniffer is None: return
        try:
            if getattr(sniffer, "running", False): sniffer.stop()
        except Exception: pass
        try:
            if hasattr(sniffer, "join"): sniffer.join(timeout=0.5)
        except Exception: pass
        for attr in ("s", "_socket", "ins", "outs"):
            sock = getattr(sniffer, attr, None)
            if sock is not None and hasattr(sock, "close"):
                try: sock.close()
                except Exception: pass

    def handle_carrier_loss(self) -> None:
        """Invoked when carrier loss or interface down is detected."""
        with self._lock:
            if not self._running or self._carrier_lost: return
            self._carrier_lost = True
            sniffer, self._sniffer = self._sniffer, None
        if sniffer is not None: self._teardown_sniffer_socket(sniffer)

    def handle_carrier_restored(self) -> None:
        """Invoked when carrier is restored to resume capture."""
        with self._lock:
            if not self._running or not self._carrier_lost: return
            self._carrier_lost = False
        self.reconnect()

    def reconnect(self) -> bool:
        """Resiliently reconnect capture socket without deadlocks."""
        with self._lock:
            if not self._running: return False
            sniffer, self._sniffer = self._sniffer, None
        if sniffer is not None: self._teardown_sniffer_socket(sniffer)

        if self.simulate or AsyncSniffer is None:
            with self._lock:
                if self._sim_thread is None or not self._sim_thread.is_alive():
                    self._sim_thread = threading.Thread(target=self._simulate_loop, daemon=True)
                    self._sim_thread.start()
                self._carrier_lost = False
            return True

        try:
            new_sniffer = AsyncSniffer(iface=self.interface, filter=self.bpf_filter, prn=self._on_packet, store=False)
            new_sniffer.start()
            time.sleep(0.05)
            if not getattr(new_sniffer, "thread", None) or not new_sniffer.thread.is_alive():
                raise PermissionError("BPF device unavailable.")
            with self._lock: self._sniffer, self._carrier_lost = new_sniffer, False
            return True
        except Exception:
            with self._lock:
                self.simulate, self._sniffer = True, None
                self._sim_thread = threading.Thread(target=self._simulate_loop, daemon=True)
                self._sim_thread.start()
                self._carrier_lost = False
            return True

    def start(self) -> None:
        """Start packet collection in live interface mode or simulation mode."""
        with self._lock:
            if self._running: return
            self._running, self._carrier_lost = True, False
            self._stop_event.clear()
            if self.simulate or AsyncSniffer is None:
                self._sim_thread = threading.Thread(target=self._simulate_loop, daemon=True)
                self._sim_thread.start()
                return

        try:
            sniffer = AsyncSniffer(iface=self.interface, filter=self.bpf_filter, prn=self._on_packet, store=False)
            sniffer.start()
            time.sleep(0.08)
            if not getattr(sniffer, "thread", None) or not sniffer.thread.is_alive():
                raise PermissionError("BPF device requires root privileges on macOS.")
            with self._lock: self._sniffer = sniffer
        except (PermissionError, OSError, RuntimeError):
            with self._lock:
                self.simulate, self._sniffer = True, None
                self._sim_thread = threading.Thread(target=self._simulate_loop, daemon=True)
                self._sim_thread.start()

    def stop(self) -> None:
        """Stop packet collection and safely terminate background threads."""
        with self._lock:
            self._running, self._carrier_lost = False, False
            self._stop_event.set()
            sim_thread, sniffer = self._sim_thread, self._sniffer
            self._sim_thread, self._sniffer = None, None
        if sim_thread and sim_thread.is_alive(): sim_thread.join(timeout=1.5)
        if sniffer is not None: self._teardown_sniffer_socket(sniffer)

    def get_stats(self) -> Dict[str, Any]:
        """Return runtime statistics for sniffer and ring buffer."""
        with self._lock:
            return {
                "packets_captured": self._packets_captured,
                "buffer_size": self.buffer.size(),
                "buffer_dropped": self.buffer.dropped_count,
                "buffer_total_pushed": self.buffer.total_pushed,
                "is_running": self.is_running,
                "carrier_lost": self._carrier_lost,
                "interface": self.interface,
                "simulate": self.simulate,
            }

    @property
    def is_running(self) -> bool:
        with self._lock: return self._running

    @property
    def carrier_lost(self) -> bool:
        with self._lock: return self._carrier_lost
