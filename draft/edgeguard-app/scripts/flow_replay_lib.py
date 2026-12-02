"""
Kiểm thử luồng phân loại từ đầu đến cuối: sinh gói tin dạng wire (scapy) cho phiên TCP bình thường và các kiểu quét
cổng của nmap, rồi phát lại qua `TrayApp` thật theo đúng nhịp xử lý 50 ms của `TrayApp._run_loop`.

Mỗi gói đi qua đường thật: bytes IP -> `PacketSniffer.extract_packet_dict` -> bộ đệm -> `FlowExtractor` -> mô hình ONNX
-> `ThreatTracker` -> trạng thái và cảnh báo. Chỉ thay luồng bắt gói và đồng hồ bằng mốc thời gian có kiểm soát để
kết quả lặp lại được. Dùng bởi `scripts/evaluate_flow_classification.py` và `tests/test_flow_classification_e2e.py`.
"""

from typing import Dict, List, Tuple

from scapy.layers.inet import IP, TCP, UDP
from scapy.packet import Raw

from src.capture.sniffer import PacketSniffer
from src.ui.tray_app import TrayApp

TICK_SEC = 0.05  # TrayApp._run_loop: self._stop_event.wait(0.05)
Endpoint = Tuple[str, int]


def wire(src: Endpoint, dst: Endpoint, t: float, flags: str = "", win: int = 0, payload: int = 0,
         mss: bool = False, udp: bool = False) -> Dict:
    """Dựng gói, chuyển qua bytes như gói bắt được, rồi trích dict bằng chính hàm của sniffer."""
    l4 = UDP(sport=src[1], dport=dst[1]) if udp else TCP(
        sport=src[1], dport=dst[1], flags=flags, window=win, options=[("MSS", 1460)] if mss else [])
    built = IP(src=src[0], dst=dst[0]) / l4
    if payload:
        built = built / Raw(b"x" * payload)
    pkt = IP(bytes(built))
    pkt.time = t
    return PacketSniffer.extract_packet_dict(pkt)


def https_session(client: Endpoint, server: Endpoint, t0: float, rtt: float, exchanges: int = 10,
                  server_delay: float = 0.0, idle: float = 0.0) -> List[Dict]:
    """Phiên HTTPS bình thường: bắt tay 3 bước, TLS (ClientHello, chứng chỉ), trao đổi dữ liệu, đóng bằng FIN.
    `server_delay`: thời gian server xử lý trước mỗi lần trả lời. `idle`: kết nối mở sẵn rồi chờ (preconnect của
    trình duyệt) trước khi gửi ClientHello."""
    c, s, d = client, server, server_delay
    p = [wire(c, s, t0, "S", 64240, mss=True), wire(s, c, t0 + rtt, "SA", 65535, mss=True),
         wire(c, s, t0 + rtt + 2e-4, "A", 502), wire(c, s, t0 + rtt + 1e-3 + idle, "PA", 502, 517)]
    t = t0 + 2 * rtt + 1e-3 + idle + d
    p += [wire(s, c, t + i * 3e-4, "A" if i < 3 else "PA", 501, 1400) for i in range(4)]
    p += [wire(c, s, t + 2e-3, "PA", 502, 126), wire(s, c, t + rtt + 2e-3 + d, "PA", 501, 300)]
    t += rtt + 0.01 + d
    for i in range(exchanges):
        p += [wire(c, s, t, "PA", 502, 420), wire(s, c, t + rtt + d, "PA", 501, 1400)]
        t += rtt + d + 0.02
    p += [wire(c, s, t, "FA", 502), wire(s, c, t + rtt, "FA", 501), wire(c, s, t + rtt + 2e-4, "A", 502)]
    return p


def dns_query(client: Endpoint, server: Endpoint, t0: float, rtt: float) -> List[Dict]:
    return [wire(client, server, t0, payload=40, udp=True), wire(server, client, t0 + rtt, payload=120, udp=True)]


def nmap_probe(kind: str, attacker: Endpoint, target: Endpoint, t0: float, rtt: float, open_port: bool) -> List[Dict]:
    """Một lần dò cổng: `syn` (nmap -sS) hoặc `connect` (nmap -sT), tới cổng đóng hoặc mở."""
    a, v = attacker, target
    syn = wire(a, v, t0, "S", 1024 if kind == "syn" else 64240, mss=True)
    if not open_port:
        return [syn, wire(v, a, t0 + rtt, "RA", 0)]
    sa = wire(v, a, t0 + rtt, "SA", 65535, mss=True)
    if kind == "syn":
        return [syn, sa, wire(a, v, t0 + rtt + 1e-4, "R", 0)]
    return [syn, sa, wire(a, v, t0 + rtt + 1e-4, "A", 502), wire(a, v, t0 + rtt + 2e-4, "RA", 502)]


PROTECTED_HOST = "192.168.1.100"  # máy được bảo vệ trong mọi kịch bản


def replay(packets: List[Dict], phase: float = 0.0, mode: str = "int8", tail_sec: float = 4.0) -> Dict:
    """Phát lại qua TrayApp theo nhịp 50 ms; trả về cảnh báo, trạng thái đã qua và vết đánh giá từng luồng.
    `protected_ips` cố định để kết quả không phụ thuộc IP thật của máy chạy kiểm thử."""
    packets = sorted(packets, key=lambda d: d["timestamp"])
    app = TrayApp(interface="replay", mode=mode, simulate=False, protected_ips={PROTECTED_HOST})
    trace: List[Dict] = []
    predict = app.engine.predict_flow

    def traced(raw_vec):
        label, prob, ms = predict(raw_vec)
        trace.append({"pkts": int(raw_vec[0, 1] + raw_vec[0, 2]), "prob": prob, "label": label})
        return label, prob, ms

    app.engine.predict_flow = traced
    states, alerts, i = [app.state], [], 0
    t = packets[0]["timestamp"] - TICK_SEC + phase
    end = packets[-1]["timestamp"] + tail_sec
    while t <= end:
        while i < len(packets) and packets[i]["timestamp"] <= t:
            app.sniffer.buffer.push(packets[i])
            i += 1
        app.process_pending_packets()
        alerts += app.evaluate_flows(current_time=t)
        if app.state != states[-1]:
            states.append(app.state)
        t += TICK_SEC
    return {"alerts": alerts, "states": [str(s) for s in states], "trace": trace,
            "t_first": packets[0]["timestamp"]}
