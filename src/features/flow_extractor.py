"""
EdgeGuard NIDS - 15-Dimensional Flow Feature Extractor & On-Device Log1p Scaler.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) - Phase 02
Phase: Phase 02 (Feature Engineering & On-Device Normalization)
"""

from collections import deque
import re
from typing import Deque, Dict, List, Optional, Tuple
import numpy as np

try:
    from src.config import EdgeGuardConfig, FEATURE_NAMES_15
    from src.features.flow_record import FlowKey, FlowRecord, NEGATIVE_FLOOR
except ImportError:
    try:
        from ..config import EdgeGuardConfig, FEATURE_NAMES_15
        from .flow_record import FlowKey, FlowRecord, NEGATIVE_FLOOR
    except ImportError:
        from config import EdgeGuardConfig, FEATURE_NAMES_15
        from flow_record import FlowKey, FlowRecord, NEGATIVE_FLOOR


_TCP_FLAG_NAMES = {"FIN", "SYN", "RST", "PSH", "ACK", "URG", "ECE", "CWR", "NS"}


def _has_str_flag(flags_str: str, short_chars: set, full_names: set) -> bool:
    """Match compact Scapy flag strings (e.g. 'FA') or full flag names (e.g. 'FIN', 'URG')."""
    for tok in re.split(r"[\s,|/+]+", flags_str.strip().upper()):
        if tok and ((tok in full_names) if tok in _TCP_FLAG_NAMES else bool(short_chars & set(tok))):
            return True
    return False


class FlowExtractor:
    """On-Device 15-D Bidirectional Network Flow Feature Extractor."""

    def __init__(self, timeout_sec: Optional[float] = None):
        self.timeout_sec = timeout_sec if timeout_sec is not None else EdgeGuardConfig.window_timeout_sec
        self.flows: Dict[FlowKey, FlowRecord] = {}
        self._latest_time: float = 0.0

    def _resolve_flow(self, src_ip: str, src_port: int, dst_ip: str, dst_port: int, proto: str) -> Tuple[FlowRecord, bool]:
        fwd_key: FlowKey = (src_ip, src_port, dst_ip, dst_port, proto)
        if fwd_key in self.flows:
            return self.flows[fwd_key], True
        bwd_key: FlowKey = (dst_ip, dst_port, src_ip, src_port, proto)
        if bwd_key in self.flows:
            return self.flows[bwd_key], False
        rec = FlowRecord(src_ip, src_port, dst_ip, dst_port, proto, 0.0)
        self.flows[fwd_key] = rec
        return rec, True

    def add_packet(self, pkt: dict) -> FlowKey:
        """Ingest a network packet dictionary and update bidirectional statistics.

        `length` must be the transport-layer payload size (CIC-IDS2017 semantics, see
        PacketSniffer.l4_payload_len). The first key that is present wins, so a valid 0 is kept.
        """
        src_ip = str(pkt.get("src_ip") or pkt.get("src") or "")
        dst_ip = str(pkt.get("dst_ip") or pkt.get("dst") or "")
        src_port = int(pkt.get("src_port") or pkt.get("sport") or 0)
        dst_port = int(pkt.get("dst_port") or pkt.get("dport") or 0)
        proto = str(pkt.get("proto") or pkt.get("protocol") or "TCP").upper()
        length = int(next((pkt[k] for k in ("length", "len", "size", "payload_len") if pkt.get(k) is not None), 0))
        ts = float(pkt.get("timestamp") or 0.0)

        flow, is_fwd = self._resolve_flow(src_ip, src_port, dst_ip, dst_port, proto)
        if not flow.packet_times:
            flow.start_time = ts
        flow.last_time = ts
        flow.packet_times.append(ts)
        if ts > self._latest_time:
            self._latest_time = ts

        if is_fwd:
            flow.tot_fwd_pkts += 1
            flow.totlen_fwd_pkts += length
        else:
            flow.tot_bwd_pkts += 1
            flow.totlen_bwd_pkts += length
            win = pkt.get("tcp_window") if pkt.get("tcp_window") is not None else pkt.get("window")
            if win is not None and flow.init_bwd_win_byts == -1:
                flow.init_bwd_win_byts = int(win)

        flags = pkt.get("tcp_flags") or {}
        if isinstance(flags, dict):
            syn, ack = bool(flags.get("SYN")), bool(flags.get("ACK"))
            fin_rst = bool(flags.get("FIN") or flags.get("RST"))
        elif isinstance(flags, int):
            syn, ack, fin_rst = bool(flags & 0x02), bool(flags & 0x10), bool(flags & 0x05)
        else:
            fstr = str(flags)
            syn = _has_str_flag(fstr, {"S"}, {"SYN"})
            ack = _has_str_flag(fstr, {"A"}, {"ACK"})
            fin_rst = _has_str_flag(fstr, {"F", "R"}, {"FIN", "RST"})
        if syn:
            flow.syn_flag_cnt += 1
        if ack:
            flow.ack_flag_cnt += 1
        if fin_rst:
            flow.closed = True
        return (flow.src_ip, flow.src_port, flow.dst_ip, flow.dst_port, flow.proto)

    @staticmethod
    def raw_features_from_record(flow: Optional[FlowRecord]) -> np.ndarray:
        """Extract raw 15-D feature vector directly from a FlowRecord instance with zero division guard."""
        if flow is None or not flow.packet_times:
            return np.array([0.0] * 14 + [-1.0], dtype=np.float32).reshape(1, 15)

        duration_sec = max(0.0, flow.last_time - flow.start_time)
        duration_us = duration_sec * 1e6
        fwd_pkts, bwd_pkts = float(flow.tot_fwd_pkts), float(flow.tot_bwd_pkts)
        fwd_len, bwd_len = float(flow.totlen_fwd_pkts), float(flow.totlen_bwd_pkts)

        fwd_mean = (fwd_len / fwd_pkts) if fwd_pkts > 0 else 0.0
        bwd_mean = (bwd_len / bwd_pkts) if bwd_pkts > 0 else 0.0
        byts_s = (fwd_len + bwd_len) / duration_sec if duration_sec > 1e-7 else 0.0
        pkts_s = (fwd_pkts + bwd_pkts) / duration_sec if duration_sec > 1e-7 else 0.0

        times = list(flow.packet_times)
        if len(times) > 1:
            iats = [(times[i] - times[i - 1]) * 1e6 for i in range(1, len(times))]
            iat_mean = sum(iats) / len(iats)
            iat_std = (sum((x - iat_mean) ** 2 for x in iats) / (len(iats) - 1)) ** 0.5 if len(iats) > 1 else 0.0
        else:
            iat_mean, iat_std = 0.0, 0.0

        down_up = float(int(bwd_pkts) // int(fwd_pkts)) if fwd_pkts > 0 else 0.0

        raw = [
            duration_us, fwd_pkts, bwd_pkts, fwd_len, bwd_len,
            fwd_mean, bwd_mean, byts_s, pkts_s, iat_mean, iat_std,
            float(flow.syn_flag_cnt), float(flow.ack_flag_cnt), down_up, float(flow.init_bwd_win_byts)
        ]
        return np.array(raw, dtype=np.float32).reshape(1, 15)

    def extract_raw_features(self, *args, **kwargs) -> np.ndarray:
        """Extract raw 15-D feature vector matching FEATURE_NAMES_15 order."""
        if args and isinstance(args[0], FlowRecord):
            return self.raw_features_from_record(args[0])
        flow = self._lookup_flow(*args, **kwargs)
        return self.raw_features_from_record(flow)

    def extract_feature_vector(self, *args, normalize: bool = True, **kwargs) -> np.ndarray:
        """Extract 15-D feature vector (1, 15) with on-device log1p scaling by default."""
        raw = self.extract_raw_features(*args, **kwargs)
        return self.normalize_vector(raw) if normalize else raw

    @staticmethod
    def normalize_vector(features: np.ndarray) -> np.ndarray:
        """On-device log1p transform (ln(1 + x)) for x >= 0; negatives are floored at NEGATIVE_FLOOR (-1)."""
        arr = np.nan_to_num(np.array(features, dtype=np.float32, copy=True), nan=0.0, posinf=0.0, neginf=NEGATIVE_FLOOR)
        mask = arr >= 0.0
        arr[mask] = np.log1p(arr[mask])
        np.maximum(arr, NEGATIVE_FLOOR, out=arr)
        return arr

    def _lookup_flow(self, *args, **kwargs) -> Optional[FlowRecord]:
        if args and isinstance(args[0], tuple) and len(args[0]) == 5:
            key = args[0]
        elif len(args) == 5:
            key = (str(args[0]), int(args[1]), str(args[2]), int(args[3]), str(args[4]).upper())
        elif "flow_key" in kwargs:
            key = kwargs["flow_key"]
        elif "src_ip" in kwargs:
            key = (str(kwargs["src_ip"]), int(kwargs.get("src_port", 0)), str(kwargs.get("dst_ip", "")),
                   int(kwargs.get("dst_port", 0)), str(kwargs.get("proto", "TCP")).upper())
        else:
            return None
        if key in self.flows:
            return self.flows[key]
        rev_key = (key[2], key[3], key[0], key[1], key[4])
        return self.flows.get(rev_key)

    def cleanup_expired_flows(self, current_time: Optional[float] = None) -> int:
        """Evict flows that exceeded the sliding window timeout threshold."""
        now = current_time if current_time is not None else (self._latest_time or 0.0)
        cutoff = now - self.timeout_sec
        expired = [k for k, flow in self.flows.items() if flow.last_time < cutoff]
        for k in expired:
            del self.flows[k]
        return len(expired)

    def get_all_active_flow_features(self, normalize: bool = True) -> Dict[FlowKey, np.ndarray]:
        """Return dictionary of feature vectors for all currently tracked flows."""
        return {k: self.extract_feature_vector(k, normalize=normalize) for k in list(self.flows.keys())}

    def reset(self) -> None:
        self.flows.clear()
        self._latest_time = 0.0

    @property
    def active_flow_count(self) -> int:
        return len(self.flows)
