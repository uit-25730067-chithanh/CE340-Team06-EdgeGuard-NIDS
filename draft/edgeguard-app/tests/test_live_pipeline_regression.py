"""Regression test: wire-format packets -> PacketSniffer -> FlowExtractor -> FP32 ONNX model.

Guards against train/serve skew in packet length semantics. CIC-IDS2017 lengths are transport payload
bytes; feeding the IP total length instead made the model miss nmap -sS flows (P(PortScan) ~0.005).
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
"""

from pathlib import Path

import numpy as np
import pytest

pytest.importorskip("scapy")
ort = pytest.importorskip("onnxruntime")
from scapy.layers.inet import IP, TCP  # noqa: E402
from scapy.packet import Raw  # noqa: E402

from src.capture.sniffer import PacketSniffer  # noqa: E402
from src.config import FEATURE_NAMES_15, MODEL_FEATURE_INDICES  # noqa: E402
from src.features.flow_extractor import FlowExtractor  # noqa: E402

MODEL_PATH = Path(__file__).resolve().parents[1] / "models" / "edgeguard_fp32.onnx"
CLIENT, SERVER = ("10.0.0.2", 50000), ("10.0.0.9", 80)


def _pkt(direction: int, t: float, flags: str, window: int, payload: bytes = b"", mss: bool = False):
    (sip, sport), (dip, dport) = (CLIENT, SERVER) if direction == 0 else (SERVER, CLIENT)
    opts = [("MSS", 1460)] if mss else []
    built = IP(src=sip, dst=dip) / TCP(sport=sport, dport=dport, flags=flags, window=window, options=opts)
    if payload:
        built = built / Raw(payload)
    wire = IP(bytes(built))  # parsed like a captured packet (ip.len and dataofs come from the header)
    wire.time = t
    return wire


def _portscan_probability(packets) -> tuple:
    extractor, key = FlowExtractor(), None
    for p in packets:
        key = extractor.add_packet(PacketSniffer.extract_packet_dict(p))
    raw = extractor.extract_raw_features(key)
    x = FlowExtractor.normalize_vector(raw).astype(np.float32)[:, MODEL_FEATURE_INDICES]
    sess = ort.InferenceSession(str(MODEL_PATH), providers=["CPUExecutionProvider"])
    return float(sess.run(None, {"flow_features": x})[0][0, 1]), raw


def test_nmap_syn_scan_closed_port_is_detected():
    prob, raw = _portscan_probability([
        _pkt(0, 100.0, "S", 1024, mss=True),
        _pkt(1, 100.0003, "RA", 0),
    ])
    assert raw[0, FEATURE_NAMES_15.index("fwd_pkt_len_mean")] == 0.0  # payload, not IP length (44)
    assert prob > 0.5, f"nmap -sS closed port P(PortScan)={prob:.3f}"


def test_nmap_syn_scan_open_port_is_detected():
    prob, _ = _portscan_probability([
        _pkt(0, 100.0, "S", 1024, mss=True),
        _pkt(1, 100.0003, "SA", 64240, mss=True),
        _pkt(0, 100.0004, "R", 0),
    ])
    assert prob > 0.5, f"nmap -sS open port P(PortScan)={prob:.3f}"


def test_normal_https_flow_is_not_flagged():
    packets = [
        _pkt(0, 100.0, "S", 64240, mss=True),
        _pkt(1, 100.02, "SA", 65535, mss=True),
        _pkt(0, 100.021, "A", 502),
    ]
    for i in range(17):
        packets.append(_pkt(i % 2, 100.03 + i * 0.01, "PA", 502, payload=b"x" * (1448 if i % 2 else 548)))
    prob, _ = _portscan_probability(packets)
    assert prob < 0.5, f"normal HTTPS flow P(PortScan)={prob:.3f}"
