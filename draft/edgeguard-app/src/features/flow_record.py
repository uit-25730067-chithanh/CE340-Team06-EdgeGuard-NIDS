"""EdgeGuard NIDS - Lightweight Bidirectional Flow Record.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 02 (Feature Engineering & Clean Architecture Extraction)
"""

from collections import deque
from typing import Deque, Tuple

FlowKey = Tuple[str, int, str, int, str]

# Giá trị âm hợp lệ duy nhất là -1 (init_bwd_win_byts chưa thấy cửa sổ TCP chiều về).
# Giá trị < -1 là lỗi đo (CIC-IDS2017 có duration/bytes/s âm) bị cắt về -1.
NEGATIVE_FLOOR: float = -1.0


class FlowRecord:
    """Lightweight bidirectional flow record with __slots__ for edge CPU performance."""

    __slots__ = (
        "src_ip", "src_port", "dst_ip", "dst_port", "proto",
        "start_time", "last_time", "tot_fwd_pkts", "tot_bwd_pkts",
        "totlen_fwd_pkts", "totlen_bwd_pkts", "packet_times",
        "syn_flag_cnt", "ack_flag_cnt", "init_bwd_win_byts", "closed",
    )

    def __init__(
        self,
        src_ip: str,
        src_port: int,
        dst_ip: str,
        dst_port: int,
        proto: str,
        start_time: float,
    ) -> None:
        self.src_ip = src_ip
        self.src_port = src_port
        self.dst_ip = dst_ip
        self.dst_port = dst_port
        self.proto = proto
        self.start_time = start_time
        self.last_time = start_time
        self.tot_fwd_pkts = 0
        self.tot_bwd_pkts = 0
        self.totlen_fwd_pkts = 0
        self.totlen_bwd_pkts = 0
        self.packet_times: Deque[float] = deque(maxlen=64)
        self.syn_flag_cnt = 0
        self.ack_flag_cnt = 0
        self.init_bwd_win_byts = -1
        self.closed = False  # đã thấy FIN hoặc RST: luồng kết thúc, TrayApp phân loại ngay (không phải đặc trưng mô hình)
