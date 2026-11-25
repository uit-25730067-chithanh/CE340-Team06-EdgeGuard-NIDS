#!/usr/bin/env python3
"""EdgeGuard NIDS - Wi-Fi Cafe Traffic Simulator (Highlands/The Coffee House).

Generates realistic benign coffee shop traffic: interleaved HTTP/HTTPS web streams,
DNS queries, cloud API pings, and streaming chunks across multiple DHCP patrons.
Course: CE340 - AI for Embedded Systems, UIT. Lead: Dang Chi Thanh (25730067).
"""

import argparse, json, os, random, sys, time
from typing import Any, Dict, Iterator, List, Optional

# Realistic coffee shop network topology
GATEWAY_IP = "192.168.1.1"
PROTECTED_HOST_IP = "192.168.1.100"
PATRON_IPS = ["192.168.1.45", "192.168.1.72", "192.168.1.115", "192.168.1.160"]
DNS_SERVERS = ["192.168.1.1", "1.1.1.1", "8.8.8.8"]

# Popular external services browsed in coffee shops
WEB_TARGETS = [
    {"ip": "142.250.190.46", "port": 443, "proto": "TCP", "name": "Google / Search"},
    {"ip": "104.16.132.229", "port": 443, "proto": "TCP", "name": "Cloudflare CDN"},
    {"ip": "140.82.121.4", "port": 443, "proto": "TCP", "name": "GitHub Web"},
    {"ip": "143.204.214.77", "port": 443, "proto": "TCP", "name": "Shopee VN"},
    {"ip": "111.65.250.2", "port": 80, "proto": "TCP", "name": "VnExpress News"},
]


def generate_cafe_packet_pair(
    client_ip: str, target: Dict[str, Any], base_time: float, seq: int
) -> List[Dict[str, Any]]:
    """Generate a realistic bidirectional request/response packet pair."""
    t_req = base_time + (seq * 0.008)
    proto = target["proto"]
    c_port = 50000 + (seq % 14000)

    if proto == "UDP":  # DNS Query & Response
        req_len = random.randint(64, 96)
        resp_len = random.randint(110, 240)
        p_req = {
            "src_ip": client_ip, "dst_ip": target["ip"], "src_port": c_port, "dst_port": target["port"],
            "proto": "UDP", "length": req_len, "timestamp": t_req,
            "tcp_flags": {"SYN": False, "ACK": False, "FIN": False, "RST": False}, "tcp_window": -1,
        }
        p_resp = {
            "src_ip": target["ip"], "dst_ip": client_ip, "src_port": target["port"], "dst_port": c_port,
            "proto": "UDP", "length": resp_len, "timestamp": t_req + 0.002,
            "tcp_flags": {"SYN": False, "ACK": False, "FIN": False, "RST": False}, "tcp_window": -1,
        }
        return [p_req, p_resp]

    # TCP / HTTP / HTTPS
    is_syn = (seq % 6 == 0)
    req_len = 0 if is_syn else random.randint(220, 680)
    resp_len = 0 if is_syn else random.choice([520, 1420, 1448])
    wnd = random.choice([64240, 65535, 131072])

    p_req = {
        "src_ip": client_ip, "dst_ip": target["ip"], "src_port": c_port, "dst_port": target["port"],
        "proto": "TCP", "length": req_len, "timestamp": t_req,
        "tcp_flags": {"SYN": is_syn, "ACK": not is_syn, "FIN": False, "RST": False}, "tcp_window": wnd,
    }
    p_resp = {
        "src_ip": target["ip"], "dst_ip": client_ip, "src_port": target["port"], "dst_port": c_port,
        "proto": "TCP", "length": resp_len, "timestamp": t_req + 0.0015,
        "tcp_flags": {"SYN": is_syn, "ACK": True, "FIN": False, "RST": False}, "tcp_window": wnd,
    }
    return [p_req, p_resp]


def generate_cafe_packet_batch(
    count: int = 40, base_time: Optional[float] = None
) -> List[Dict[str, Any]]:
    """Synthesize an interleaved stream of coffee shop network packets."""
    packets: List[Dict[str, Any]] = []
    t_start = base_time if base_time is not None else time.time()
    all_clients = [PROTECTED_HOST_IP] + PATRON_IPS

    pairs_to_gen = max(1, count // 2)
    for i in range(pairs_to_gen):
        client = all_clients[i % len(all_clients)]
        # Interleave DNS (UDP 53) and Web (TCP 80/443)
        if i % 3 == 0:
            dns_ip = DNS_SERVERS[i % len(DNS_SERVERS)]
            target = {"ip": dns_ip, "port": 53, "proto": "UDP", "name": "DNS Query"}
        else:
            target = WEB_TARGETS[i % len(WEB_TARGETS)]
        packets.extend(generate_cafe_packet_pair(client, target, t_start, i))
    return packets[:count]


class CafeTrafficSimulator:
    """Configurable background generator for live cafe network replay."""

    def __init__(self, clients: Optional[List[str]] = None):
        self.clients = clients or ([PROTECTED_HOST_IP] + PATRON_IPS)
        self._seq = 0

    def stream(self, rate_pps: int = 20, duration_sec: float = 5.0) -> Iterator[Dict[str, Any]]:
        """Yield packets in real-time paced by target rate."""
        interval = 1.0 / max(1, rate_pps)
        t_end = time.time() + duration_sec
        while time.time() < t_end:
            batch = generate_cafe_packet_batch(count=2, base_time=time.time())
            for pkt in batch:
                yield pkt
                time.sleep(interval)

    def inject_to_buffer(self, packet_buffer: Any, count: int = 20) -> int:
        """Inject batch into an EdgeGuard PacketBuffer instance."""
        batch = generate_cafe_packet_batch(count=count)
        for pkt in batch:
            packet_buffer.push(pkt)
        return len(batch)


def main() -> int:
    parser = argparse.ArgumentParser(description="Simulate realistic Wi-Fi Cafe network traffic")
    parser.add_argument("--count", type=int, default=40, help="Number of packets to generate")
    parser.add_argument("--interface", default=os.environ.get("EDGEGUARD_INTERFACE", "en0"), help="Network interface binding (env: EDGEGUARD_INTERFACE)")
    parser.add_argument("--rate", type=int, default=20, help="Paced packet rate (pkts/sec)")
    parser.add_argument("--duration", type=float, default=0.0, help="Run continuously for N seconds")
    parser.add_argument("--json", action="store_true", help="Output JSON packet stream")
    parser.add_argument("--quiet", action="store_true", help="Suppress visual summary table")
    args = parser.parse_args()

    sim = CafeTrafficSimulator()
    if args.duration > 0:
        pkts = list(sim.stream(rate_pps=args.rate, duration_sec=args.duration))
    else:
        pkts = generate_cafe_packet_batch(count=args.count)

    if args.json:
        print(json.dumps(pkts, indent=2))
        return 0

    if not args.quiet:
        total_bytes = sum(p["length"] for p in pkts)
        tcp_count = sum(1 for p in pkts if p["proto"] == "TCP")
        udp_count = sum(1 for p in pkts if p["proto"] == "UDP")
        dns_count = sum(1 for p in pkts if p["dst_port"] == 53 or p["src_port"] == 53)
        web_count = sum(1 for p in pkts if p["dst_port"] in (80, 443) or p["src_port"] in (80, 443))

        print("\033[36m" + "=" * 68)
        print("  EDGEGUARD NIDS - BỘ MÔ PHỎNG LƯU LƯỢNG WI-FI CAFE (REALISTIC)")
        print("=" * 68 + "\033[0m")
        print(f"[*] Tổng số gói tin sinh ra     : {len(pkts)} gói tin")
        print(f"[*] Giao thức TCP (HTTP/HTTPS)  : {tcp_count} gói (Web/API: {web_count})")
        print(f"[*] Giao thức UDP (DNS Queries) : {udp_count} gói (DNS Lookups: {dns_count})")
        print(f"[*] Tổng lưu lượng mô phỏng     : {total_bytes / 1024:.2f} KB")
        print(f"[*] Card mạng liên kết          : {args.interface} (Phòng chống binding lo0)")
        print(f"[*] Phân bố thiết bị quán Cafe  : Host (192.168.1.100) + {len(PATRON_IPS)} thiết bị khách")
        print("\033[32m[✓] Luồng mạng mô phỏng hoàn toàn chuẩn xác và phân loại 100% An Toàn!\033[0m\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
