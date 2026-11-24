"""EdgeGuard NIDS - High-Load Stress Profiling and Queue Stability Engine.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 07 (Stress Testing & Performance Profiling)
"""

import threading
import time
from typing import Any, Callable, Dict, Optional
import psutil

from src.capture.buffer import PacketBuffer
from .benchmark_memory import create_packet_pool, measure_rss_delta_mb, sample_cpu_normal
from .benchmark_types import StressTestMetrics


class StressProfiler:
    """Profiles system CPU load and RAM delta under high-load packet flooding (5,000 - 10,000 pkts/s)."""

    measure_rss_delta_mb = staticmethod(measure_rss_delta_mb)
    sample_cpu_normal = staticmethod(sample_cpu_normal)
    _create_packet_pool = staticmethod(create_packet_pool)

    @classmethod
    def run_stress_test(
        cls,
        target_rate: int = 10000,
        duration_sec: float = 1.5,
        buffer_capacity: int = 1000,
        packet_consumer: Optional[Callable[[Dict[str, Any]], None]] = None,
    ) -> StressTestMetrics:
        """Execute high-load burst stress test measuring queue stability, CPU % and RAM delta."""
        if target_rate <= 0:
            raise ValueError(f"target_rate must be positive, got {target_rate}")
        if duration_sec <= 0:
            raise ValueError(f"duration_sec must be positive, got {duration_sec}")
        if buffer_capacity <= 0:
            raise ValueError(f"buffer_capacity must be positive, got {buffer_capacity}")

        proc = psutil.Process()
        cpu_normal = cls.sample_cpu_normal(duration_sec=0.2)
        ram_start_mb = proc.memory_info().rss / (1024.0 * 1024.0)
        buffer = PacketBuffer(maxsize=buffer_capacity)
        total_target_pkts = int(target_rate * duration_sec)
        chunk_size = max(10, min(100, target_rate // 100))
        chunk_interval_ns = int((chunk_size / float(target_rate)) * 1_000_000_000)
        pkt_pool = cls._create_packet_pool(128)

        pushed, processed = 0, 0
        proc.cpu_percent(interval=None)
        cpu_samples = []
        t_start_ns = time.perf_counter_ns()
        next_chunk_ns = t_start_ns
        chunk_idx = 0

        while pushed < total_target_pkts:
            batch = min(chunk_size, total_target_pkts - pushed)
            for _ in range(batch):
                buffer.push(pkt_pool[pushed % 128])
                pushed += 1

            while True:
                item = buffer.pop_nowait()
                if item is None:
                    break
                processed += 1
                if packet_consumer:
                    packet_consumer(item)

            chunk_idx += 1
            if chunk_idx % 10 == 0:
                cpu_samples.append(float(proc.cpu_percent(interval=None)))

            next_chunk_ns += chunk_interval_ns
            now_ns = time.perf_counter_ns()
            if next_chunk_ns > now_ns:
                time.sleep((next_chunk_ns - now_ns) / 1_000_000_000.0)

        elapsed_sec = (time.perf_counter_ns() - t_start_ns) / 1_000_000_000.0
        final_sample = float(proc.cpu_percent(interval=None))
        cpu_stress = max(cpu_samples) if cpu_samples else final_sample
        ram_end_mb = proc.memory_info().rss / (1024.0 * 1024.0)

        return StressTestMetrics(
            packet_rate_target=target_rate,
            packet_rate_achieved=pushed / max(0.001, elapsed_sec),
            duration_sec=elapsed_sec,
            total_packets=pushed,
            processed_packets=processed,
            dropped_packets=buffer.dropped_count,
            drop_rate_pct=(float(buffer.dropped_count) / max(1, pushed)) * 100.0,
            cpu_percent_normal=cpu_normal,
            cpu_percent_stress=cpu_stress,
            ram_rss_start_mb=ram_start_mb,
            ram_rss_end_mb=ram_end_mb,
            ram_rss_delta_mb=max(0.0, ram_end_mb - ram_start_mb),
            queue_max_size=buffer_capacity,
            queue_overflow_count=buffer.dropped_count,
        )

    @classmethod
    def run_concurrent_stress_test(
        cls,
        target_rate: int = 10000,
        duration_sec: float = 1.0,
        buffer_capacity: int = 500,
        consumer_delay_sec: float = 0.0002,
        packet_consumer: Optional[Callable[[Dict[str, Any]], None]] = None,
    ) -> StressTestMetrics:
        """Asymmetric Producer-Consumer stress test validating thread safety and drop-oldest bounds."""
        if target_rate <= 0 or duration_sec <= 0 or buffer_capacity <= 0 or consumer_delay_sec < 0:
            raise ValueError("Invalid parameters for concurrent stress test")

        proc = psutil.Process()
        cpu_normal = cls.sample_cpu_normal(duration_sec=0.2)
        ram_start_mb = proc.memory_info().rss / (1024.0 * 1024.0)
        buffer = PacketBuffer(maxsize=buffer_capacity)
        total_target_pkts = int(target_rate * duration_sec)
        chunk_size = max(10, min(100, target_rate // 100))
        chunk_interval_ns = int((chunk_size / float(target_rate)) * 1_000_000_000)
        pkt_pool = cls._create_packet_pool(128)

        pushed, processed = 0, 0
        stop_event = threading.Event()

        def producer_worker():
            nonlocal pushed
            next_chunk_ns = time.perf_counter_ns()
            while pushed < total_target_pkts and not stop_event.is_set():
                batch = min(chunk_size, total_target_pkts - pushed)
                for _ in range(batch):
                    buffer.push(pkt_pool[pushed % 128])
                    pushed += 1
                next_chunk_ns += chunk_interval_ns
                now_ns = time.perf_counter_ns()
                if next_chunk_ns > now_ns:
                    time.sleep((next_chunk_ns - now_ns) / 1_000_000_000.0)

        def consumer_worker():
            nonlocal processed
            while not stop_event.is_set() or not buffer.is_empty():
                item = buffer.pop_nowait()
                if item is not None:
                    processed += 1
                    if packet_consumer:
                        packet_consumer(item)
                    if consumer_delay_sec > 0:
                        time.sleep(consumer_delay_sec)
                else:
                    time.sleep(0.001)

        proc.cpu_percent(interval=None)
        t_start_ns = time.perf_counter_ns()
        prod_th = threading.Thread(target=producer_worker, daemon=True)
        cons_th = threading.Thread(target=consumer_worker, daemon=True)
        prod_th.start()
        cons_th.start()

        prod_th.join(timeout=duration_sec * 2.0)
        time.sleep(0.05)
        stop_event.set()
        cons_th.join(timeout=1.0)
        elapsed_sec = (time.perf_counter_ns() - t_start_ns) / 1_000_000_000.0

        cpu_stress = float(proc.cpu_percent(interval=None))
        ram_end_mb = proc.memory_info().rss / (1024.0 * 1024.0)

        return StressTestMetrics(
            packet_rate_target=target_rate,
            packet_rate_achieved=pushed / max(0.001, elapsed_sec),
            duration_sec=elapsed_sec,
            total_packets=pushed,
            processed_packets=processed,
            dropped_packets=buffer.dropped_count,
            drop_rate_pct=(float(buffer.dropped_count) / max(1, pushed)) * 100.0,
            cpu_percent_normal=cpu_normal,
            cpu_percent_stress=cpu_stress,
            ram_rss_start_mb=ram_start_mb,
            ram_rss_end_mb=ram_end_mb,
            ram_rss_delta_mb=max(0.0, ram_end_mb - ram_start_mb),
            queue_max_size=buffer_capacity,
            queue_overflow_count=buffer.dropped_count,
        )
