"""EdgeGuard NIDS - Test Suite for Packet Sniffer Ring Buffer.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Author: Đặng Chí Thanh (25730067) - Phase 05
"""

import threading
import pytest

from src.capture.sniffer import PacketBuffer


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
