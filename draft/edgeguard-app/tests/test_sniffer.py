"""
EdgeGuard NIDS - Test Suite for Packet Sniffer & Thread-Safe Ring Buffer.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 05 (Packet Sniffer & Zero-Privilege Simulation)
"""

import threading
import time
import numpy as np
import pytest

scapy = pytest.importorskip("scapy", reason="Scapy library required for packet sniffing tests")
from scapy.layers.inet import IP, TCP, UDP

from src.capture.sniffer import PacketBuffer, PacketSniffer
from src.features.flow_extractor import FlowExtractor


def test_packet_buffer_basic_push_pop():
    """Verify standard FIFO enqueue and dequeue operations on PacketBuffer."""
    buf = PacketBuffer(maxsize=10)
    assert buf.is_empty()
    assert not buf.is_full()
    assert buf.size() == 0

    pkt = {"src_ip": "10.0.0.1", "dst_ip": "10.0.0.2", "src_port": 80, "dst_port": 443}
    assert buf.push(pkt) is True
    assert buf.size() == 1
    assert len(buf) == 1

    popped = buf.pop(block=False)
    assert popped == pkt
    assert buf.is_empty()

    assert buf.pop(block=True, timeout=0.01) is None
    assert buf.pop_nowait() is None


def test_packet_buffer_overflow_drop_oldest():
    """Verify drop-oldest policy when buffer exceeds max capacity."""
    buf = PacketBuffer(maxsize=5)
    for i in range(8):
        buf.push({"id": i})

    assert buf.size() == 5
    assert buf.dropped_count == 3
    assert buf.total_pushed == 8

    # The oldest items (0, 1, 2) were dropped; remaining items are 3, 4, 5, 6, 7
    remaining = [buf.pop()["id"] for _ in range(5)]
    assert remaining == [3, 4, 5, 6, 7]

    # Verify standard 1000-packet buffer capacity
    big_buf = PacketBuffer(maxsize=1000)
    for i in range(1250):
        big_buf.push({"id": i})
    assert big_buf.size() == 1000
    assert big_buf.dropped_count == 250
    assert big_buf.total_pushed == 1250


def test_packet_buffer_multithreaded_safety():
    """Verify thread-safe concurrent push and pop without race conditions."""
    buf = PacketBuffer(maxsize=300)
    num_producers = 4
    items_per_producer = 150
    consumed = []
    consume_lock = threading.Lock()
    producers_done = threading.Event()

    def producer(pid: int):
        for i in range(items_per_producer):
            buf.push({"producer": pid, "seq": i})

    def consumer():
        while not producers_done.is_set() or not buf.is_empty():
            item = buf.pop(block=True, timeout=0.01)
            if item is not None:
                with consume_lock:
                    consumed.append(item)

    c_thread = threading.Thread(target=consumer)
    c_thread.start()

    threads = [threading.Thread(target=producer, args=(p,)) for p in range(num_producers)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    producers_done.set()
    c_thread.join(timeout=2.0)

    total_handled = len(consumed) + buf.dropped_count + buf.size()
    assert total_handled == num_producers * items_per_producer


def test_header_extraction_tcp_syn_ack():
    """Verify accurate extraction of IP, ports, SYN/ACK flags, and TCP window."""
    syn_pkt = IP(src="192.168.1.5", dst="192.168.1.1") / TCP(sport=54321, dport=80, flags="S", window=64240)
    d = PacketSniffer.extract_packet_dict(syn_pkt)
    assert d is not None
    assert d["src_ip"] == "192.168.1.5"
    assert d["dst_ip"] == "192.168.1.1"
    assert d["src_port"] == 54321
    assert d["dst_port"] == 80
    assert d["proto"] == "TCP"
    assert d["tcp_flags"]["SYN"] is True
    assert d["tcp_flags"]["ACK"] is False
    assert d["tcp_window"] == 64240
    assert d["length"] == 0  # bare SYN carries no transport payload (CIC-IDS2017 semantics)

    ack_pkt = IP(src="192.168.1.1", dst="192.168.1.5") / TCP(sport=80, dport=54321, flags="SA", window=29200)
    d_ack = PacketSniffer.extract_packet_dict(ack_pkt)
    assert d_ack is not None
    assert d_ack["tcp_flags"]["SYN"] is True
    assert d_ack["tcp_flags"]["ACK"] is True
    assert d_ack["tcp_window"] == 29200


def test_length_is_transport_payload_like_cicflowmeter():
    """`length` excludes IP/TCP/UDP headers and Ethernet padding, for IPv4, IPv6, wire-parsed and in-memory packets."""
    from scapy.layers.inet6 import IPv6
    from scapy.layers.l2 import Ether
    from scapy.packet import Raw

    syn_opts = IP(src="10.0.0.2", dst="10.0.0.9") / TCP(flags="S", options=[("MSS", 1460)])
    wire = IP(bytes(syn_opts))  # parsed like a captured packet: ip.len = 44, dataofs = 6
    assert wire.len == 44 and PacketSniffer.extract_packet_dict(wire)["length"] == 0

    rst = bytes(Ether() / IP(src="10.0.0.9", dst="10.0.0.2") / TCP(flags="RA"))
    padded = Ether(rst + b"\x00" * (60 - len(rst)))  # 54-byte frame padded to the 60-byte Ethernet minimum
    assert PacketSniffer.extract_packet_dict(padded)["length"] == 0

    data = IP(bytes(IP(src="10.0.0.9", dst="10.0.0.2") / TCP(flags="PA") / Raw(b"x" * 100)))
    assert PacketSniffer.extract_packet_dict(data)["length"] == 100
    udp = IP(bytes(IP(src="10.0.0.2", dst="8.8.8.8") / UDP(sport=5353, dport=53) / Raw(b"q" * 20)))
    assert PacketSniffer.extract_packet_dict(udp)["length"] == 20
    v6 = IPv6(bytes(IPv6(src="fe80::1", dst="fe80::2") / TCP(flags="PA") / Raw(b"y" * 50)))
    assert PacketSniffer.extract_packet_dict(v6)["length"] == 50
    in_memory = IP(src="10.0.0.9", dst="10.0.0.2") / TCP(flags="PA") / Raw(b"z" * 30)  # ip.len not built yet
    assert PacketSniffer.extract_packet_dict(in_memory)["length"] == 30


def test_header_extraction_udp_and_edge_cases():
    """Verify extraction of UDP packets and graceful handling of invalid objects."""
    udp_pkt = IP(src="10.0.0.2", dst="8.8.8.8") / UDP(sport=5353, dport=53)
    d = PacketSniffer.extract_packet_dict(udp_pkt)
    assert d is not None
    assert d["proto"] == "UDP"
    assert d["src_port"] == 5353
    assert d["dst_port"] == 53
    assert d["tcp_flags"]["SYN"] is False
    assert d["tcp_flags"]["ACK"] is False
    assert d["tcp_window"] == -1

    assert PacketSniffer.extract_packet_dict(None) is None
    assert PacketSniffer.extract_packet_dict("not_a_packet") is None


def test_sniffer_simulation_mode_lifecycle():
    """Verify zero-privilege simulation mode startup, packet generation, and clean shutdown."""
    sniffer = PacketSniffer(interface="lo0", simulate=True, buffer_size=500)
    assert not sniffer.is_running
    sniffer.start()
    assert sniffer.is_running

    time.sleep(0.15)
    stats = sniffer.get_stats()
    assert stats["packets_captured"] > 0
    assert stats["buffer_size"] > 0
    assert stats["simulate"] is True

    sniffer.stop()
    assert not sniffer.is_running
    assert sniffer._sim_thread is None


def test_sniffer_flow_extractor_pipeline():
    """Verify seamless ingestion from PacketSniffer into FlowExtractor for 15-D features."""
    sniffer = PacketSniffer(interface="lo0", simulate=True)
    extractor = FlowExtractor()

    packets = sniffer.generate_simulated_packets(count=30, attack_ratio=0.5)
    for p in packets:
        extractor.add_packet(p)

    assert extractor.active_flow_count > 0
    all_features = extractor.get_all_active_flow_features(normalize=True)
    for flow_key, feat_vec in all_features.items():
        assert feat_vec.shape == (1, 15)
        assert not np.isnan(feat_vec).any()
        assert np.isfinite(feat_vec).all()


def test_packet_extraction_latency_benchmark():
    """Assert average packet header parsing latency is strictly below 0.10 ms/packet."""
    raw = bytes(IP(src="192.168.1.10", dst="192.168.1.1") / TCP(sport=54321, dport=443, flags="SA", window=29200))
    pkt = IP(raw)

    iterations = 2000
    start = time.perf_counter()
    for _ in range(iterations):
        res = PacketSniffer.extract_packet_dict(pkt)
        assert res is not None
    avg_latency_s = (time.perf_counter() - start) / iterations
    avg_latency_ms = avg_latency_s * 1000.0

    print(f"\n[LATENCY BENCHMARK] Header extraction: {avg_latency_ms:.4f} ms/packet ({avg_latency_s * 1e6:.1f} us)")
    assert avg_latency_ms < 0.10, f"Extraction latency {avg_latency_ms:.4f} ms exceeded threshold 0.10 ms"
