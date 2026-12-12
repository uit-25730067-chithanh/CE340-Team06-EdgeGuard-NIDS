"""
EdgeGuard NIDS - Thread-Safe Non-Blocking Packet Ring Buffer.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 05 (Packet Sniffer & Zero-Privilege Simulation)
"""

import queue
import threading
from typing import Any, Dict, Optional


class PacketBuffer:
    """Thread-safe non-blocking ring buffer wrapping queue.Queue with drop-oldest policy."""

    def __init__(self, maxsize: int = 1000) -> None:
        self.maxsize: int = maxsize
        self._queue: queue.Queue = queue.Queue(maxsize=maxsize)
        self._lock: threading.Lock = threading.Lock()
        self._dropped: int = 0
        self._total_pushed: int = 0

    def push(self, packet: Dict[str, Any]) -> bool:
        """Push packet dict into buffer; drops oldest packet if buffer is full."""
        with self._lock:
            self._total_pushed += 1
            if self._queue.full():
                try:
                    self._queue.get_nowait()
                    self._dropped += 1
                except queue.Empty:
                    pass
            self._queue.put_nowait(packet)
            return True

    def pop(self, block: bool = True, timeout: Optional[float] = None) -> Optional[Dict[str, Any]]:
        """Retrieve and remove a packet. Returns None on empty timeout."""
        try:
            return self._queue.get(block=block, timeout=timeout)
        except queue.Empty:
            return None

    def pop_nowait(self) -> Optional[Dict[str, Any]]:
        return self.pop(block=False)

    def size(self) -> int:
        return self._queue.qsize()

    def is_empty(self) -> bool:
        return self._queue.empty()

    def is_full(self) -> bool:
        return self._queue.full()

    def clear(self) -> None:
        with self._lock:
            while not self._queue.empty():
                try:
                    self._queue.get_nowait()
                except queue.Empty:
                    break

    @property
    def dropped_count(self) -> int:
        return self._dropped

    @property
    def total_pushed(self) -> int:
        return self._total_pushed

    def __len__(self) -> int:
        return self.size()
