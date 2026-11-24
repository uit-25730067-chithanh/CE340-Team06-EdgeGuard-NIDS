"""EdgeGuard NIDS - High-Load Stress Profiling and Queue Stability Engine.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 07 (Stress Testing & Performance Profiling)
"""

from pathlib import Path
import subprocess
import sys
import time
from typing import Any, Callable, Dict, List, Optional, Union
import psutil

from src.capture.buffer import PacketBuffer
from .benchmark_types import StressTestMetrics


class StressProfiler:
    """Profiles system CPU load and RAM delta under high-load packet flooding (5,000 - 10,000 pkts/s)."""

    @staticmethod
    def measure_rss_delta_mb(model_path: Union[str, Path], input_dim: int = 13) -> float:
        """Measure clean on-device RAM RSS delta in an isolated sub-process with single-thread options."""
        p = Path(model_path)
        if not p.is_file():
            raise FileNotFoundError(f"Target model file not found: {p}")
        code = (
            "import psutil, sys, numpy as np, onnxruntime as ort\n"
            "p = psutil.Process(); m0 = p.memory_info().rss\n"
            "opts = ort.SessionOptions()\n"
            "opts.intra_op_num_threads = 1; opts.inter_op_num_threads = 1\n"
            "opts.execution_mode = ort.ExecutionMode.ORT_SEQUENTIAL\n"
            "s = ort.InferenceSession(sys.argv[1], sess_options=opts, providers=['CPUExecutionProvider'])\n"
            "s.run(None, {s.get_inputs()[0].name: np.zeros((1, int(sys.argv[2])), dtype=np.float32)})\n"
            "print((psutil.Process().memory_info().rss - m0) / (1024.0 * 1024.0))\n"
        )
        try:
            res = subprocess.run(
                [sys.executable, "-c", code, str(p), str(input_dim)],
                capture_output=True, text=True, check=True, timeout=30.0,
            )
            return max(0.0, round(float(res.stdout.strip()), 2))
        except Exception as e:
            raise RuntimeError(f"Subprocess memory profiling failed: {e}") from e

    @staticmethod
    def sample_cpu_normal(duration_sec: float = 0.2) -> float:
        """Sample idle/background CPU utilization rate (%) across interval."""
        proc = psutil.Process()
        proc.cpu_percent(interval=None)
        time.sleep(duration_sec)
        return float(proc.cpu_percent(interval=None))

    @staticmethod
    def _create_packet_pool(pool_size: int = 128) -> List[Dict[str, Any]]:
        """Pre-allocate reusable packet pool to eliminate GC allocation churn on embedded CPUs."""
        now = time.time()
        return [
            {
                "src_ip": f"192.168.1.{10 + (i % 240)}",
                "dst_ip": "10.0.0.1",
                "src_port": 40000 + (i % 20000),
                "dst_port": 80 if i % 2 == 0 else 443,
                "proto": "TCP",
                "length": 64,
                "timestamp": now,
                "tcp_flags": {"SYN": 1, "ACK": 0},
            }
            for i in range(pool_size)
        ]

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

        # Pre-allocate packet pool to eliminate GC jitter during high-load flood
        pool_size = 128
        pkt_pool = cls._create_packet_pool(pool_size)

        pushed, processed = 0, 0
        proc.cpu_percent(interval=None)
        cpu_samples: List[float] = []
        t_start_ns = time.perf_counter_ns()
        next_chunk_ns = t_start_ns
        chunk_idx = 0

        while pushed < total_target_pkts:
            batch_count = min(chunk_size, total_target_pkts - pushed)
            for _ in range(batch_count):
                buffer.push(pkt_pool[pushed % pool_size])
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

        t_end_ns = time.perf_counter_ns()
        elapsed_sec = (t_end_ns - t_start_ns) / 1_000_000_000.0
        final_sample = float(proc.cpu_percent(interval=None))
        cpu_samples.append(final_sample)
        cpu_stress = max(cpu_samples) if cpu_samples else final_sample

        ram_end_mb = proc.memory_info().rss / (1024.0 * 1024.0)
        ram_delta_mb = max(0.0, ram_end_mb - ram_start_mb)
        dropped = buffer.dropped_count

        return StressTestMetrics(
            packet_rate_target=target_rate,
            packet_rate_achieved=pushed / max(0.001, elapsed_sec),
            duration_sec=elapsed_sec,
            total_packets=pushed,
            processed_packets=processed,
            dropped_packets=dropped,
            drop_rate_pct=(float(dropped) / max(1, pushed)) * 100.0,
            cpu_percent_normal=cpu_normal,
            cpu_percent_stress=cpu_stress,
            ram_rss_start_mb=ram_start_mb,
            ram_rss_end_mb=ram_end_mb,
            ram_rss_delta_mb=ram_delta_mb,
            queue_max_size=buffer_capacity,
            queue_overflow_count=dropped,
        )
