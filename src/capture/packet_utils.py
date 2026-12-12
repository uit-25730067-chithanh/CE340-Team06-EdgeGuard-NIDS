"""EdgeGuard NIDS - Packet Extraction and Simulation Utilities.

Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067) - Phase 05.
"""

import itertools
import time
from typing import Any, Dict, List, Optional, Set

try:
    from scapy.layers.inet import IP, TCP, UDP
    from scapy.layers.inet6 import IPv6
except ImportError:
    IP = TCP = UDP = IPv6 = None  # type: ignore

SIMULATED_HOST_IP = "192.168.1.100"  # máy được bảo vệ trong lưu lượng mô phỏng
_benign_port_seq = itertools.count()  # mỗi luồng mô phỏng bình thường một cổng nguồn mới, không dùng lại 5-tuple


def local_ip_addresses() -> Set[str]:
    """Mọi địa chỉ IP của máy này (mọi card mạng), để TrayApp nhận ra luồng do chính máy khởi tạo."""
    ips = {"127.0.0.1", "::1"}
    try:
        import psutil
        for addrs in psutil.net_if_addrs().values():
            ips.update(a.address.split("%")[0] for a in addrs if getattr(a.family, "name", "") in ("AF_INET", "AF_INET6"))
    except Exception:
        pass
    return ips


def l4_payload_len(ip: Any, l4: Any, l4_header_len: Optional[int] = None) -> int:
    """Return L4 payload bytes excluding IP/TCP/UDP headers and padding (CIC-IDS2017)."""
    if l4_header_len is None:
        dataofs = getattr(l4, "dataofs", None)
        l4_header_len = int(dataofs) * 4 if dataofs else len(bytes(l4)) - len(bytes(l4.payload))
    ip_len = getattr(ip, "len", None)
    if ip_len is not None:
        return max(0, int(ip_len) - int(getattr(ip, "ihl", 5) or 5) * 4 - l4_header_len)
    plen = getattr(ip, "plen", None)
    if plen is not None:
        return max(0, int(plen) - l4_header_len)
    return max(0, len(bytes(l4)) - l4_header_len)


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
            "proto": "TCP", "length": l4_payload_len(ip, tcp), "timestamp": ts,
            "tcp_flags": {"SYN": bool(fl & 0x02), "ACK": bool(fl & 0x10), "FIN": bool(fl & 0x01), "RST": bool(fl & 0x04)},
            "tcp_window": int(getattr(tcp, "window", -1)),
        }
    udp = pkt.getlayer(UDP) if hasattr(pkt, "getlayer") and UDP else None
    if udp is not None:
        return {
            "src_ip": src_ip, "dst_ip": dst_ip,
            "src_port": int(getattr(udp, "sport", 0)), "dst_port": int(getattr(udp, "dport", 0)),
            "proto": "UDP", "length": l4_payload_len(ip, udp, l4_header_len=8), "timestamp": ts,
            "tcp_flags": {"SYN": False, "ACK": False, "FIN": False, "RST": False}, "tcp_window": -1,
        }
    return None


def generate_simulated_packets(count: int = 20, attack_ratio: float = 0.3) -> List[Dict[str, Any]]:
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
            # TCP đóng bằng FIN ở gói trả lời, UDP hết hạn khi rảnh: luồng kết thúc như mạng thật để TrayApp phân loại
            sp, dp = 50000 + next(_benign_port_seq) % 14000, 443 if (i % 2 == 0) else 53
            proto = "TCP" if (i % 2 == 0) else "UDP"
            packets.append({"src_ip": "192.168.1.100", "dst_ip": "192.168.1.1", "src_port": sp, "dst_port": dp,
                            "proto": proto, "length": 1448 if (i % 2 == 0) else 100, "timestamp": t,
                            "tcp_flags": {"SYN": (i % 4 == 0), "ACK": True, "FIN": False, "RST": False}, "tcp_window": 64240})
            packets.append({"src_ip": "192.168.1.1", "dst_ip": "192.168.1.100", "src_port": dp, "dst_port": sp,
                            "proto": proto, "length": 500 if (i % 2 == 0) else 80, "timestamp": t + 0.001,
                            "tcp_flags": {"SYN": False, "ACK": True, "FIN": proto == "TCP", "RST": False}, "tcp_window": 64240})
    return packets
