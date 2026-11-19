---
phase: "02"
title: "Xây Dựng Benchmark Harness & CLI measure_latency.py"
status: completed
priority: P0
effort: "1h"
owner: "Đặng Chí Thanh (25730067 - Architecture Lead)"
dependencies: ["01"]
---

# Phase 02: Xây Dựng Benchmark Harness & CLI measure_latency.py

> **Kế hoạch mẹ:** [plan.md](./plan.md)  
> **Người thực hiện chính:** Đặng Chí Thanh (`25730067`)  
> **Trạng thái:** Completed  

---

## 1. MỤC TIÊU KỸ THUẬT

1. Xây dựng module `draft/edgeguard-app/src/engine/benchmark.py` phục vụ đo đạc hiệu năng định lượng vi xử lý:
   - Đo lường độ trễ suy luận microsecond bằng `time.perf_counter_ns()`.
   - Tính toán đầy đủ các chỉ số thống kê phân vị: Mean, Median, P90, P95, P99, Min, Max, Độ lệch chuẩn (Std), và Thông lượng xử lý (Throughput flows/second).
   - Đo lường mức tiêu thụ bộ nhớ RAM thực tế (Resident Set Size - RSS Delta) bằng thư viện `psutil` qua tiến trình độc lập.
   - Hiện thực phương thức so sánh đối chứng A/B giữa 2 phiên bản mô hình (Baseline FP32 vs Optimized INT8).
2. Xây dựng script dòng lệnh CLI `draft/edgeguard-app/scripts/measure_latency.py`:
   - Giao diện dòng lệnh chuẩn `argparse` với các tham số: `--iterations`, `--warmup`, `--mode`, `--output-json`, `--output-md`.
   - Hiển thị bảng kết quả ASCII trực quan trên terminal.
   - Xuất dữ liệu định dạng JSON (`empirical_benchmark_metrics.json`) và báo cáo học thuật Markdown (`empirical_benchmark_report.md`).
3. Đảm bảo mọi tệp mã nguồn nghiêm ngặt dưới 200 dòng mã (`< 200` lines).

---

## 2. THIẾT KẾ MODULE & GIAO DIỆN BENCHMARK

### 2.1. Cấu trúc dữ liệu trong `src/engine/benchmark.py`

```python
@dataclass
class LatencyStats:
    mean_us: float
    median_us: float
    p90_us: float
    p95_us: float
    p99_us: float
    throughput_fps: float

@dataclass
class ModelBenchmarkResult:
    model_name: str
    mode: str
    file_size_kb: float
    latency: LatencyStats
    rss_delta_mb: float

class BenchmarkHarness:
    """Core benchmark harness for on-device CPU inference measurement."""

    @staticmethod
    def measure_latency(engine: InferenceEngine, test_vectors: np.ndarray, iterations: int = 1000, warmup: int = 100) -> LatencyStats: ...

    @staticmethod
    def measure_rss_delta_mb(model_path: Path, input_dim: int = 13) -> float: ...

    @classmethod
    def compare_ab(cls, engine_fp32: InferenceEngine, engine_int8: InferenceEngine, test_vectors: np.ndarray, iterations: int = 1000, warmup: int = 100) -> Dict[str, Any]: ...
```

### 2.2. Giao diện CLI trong `scripts/measure_latency.py`

```bash
# Chạy benchmark đối chứng mặc định 1,000 vòng lặp
python3 scripts/measure_latency.py

# Tùy biến số vòng lặp và đường dẫn báo cáo xuất bản
python3 scripts/measure_latency.py --iterations 2000 --warmup 200 --output-json reports/benchmark.json --output-md reports/benchmark.md
```

---

## 3. DANH MỤC CÔNG VIỆC CẦN THỰC HIỆN (TODO LIST)

- [x] Hiện thực `draft/edgeguard-app/src/engine/benchmark.py`:
  - [x] Khởi tạo các dataclass `LatencyStats` và `ModelBenchmarkResult`.
  - [x] Hiện thực hàm đo độ trễ lặp với `time.perf_counter_ns()` loại bỏ nhiễu bằng warm-up.
  - [x] Hiện thực hàm đo bộ nhớ RAM native C++ RSS qua `psutil` chạy tiến trình con để tránh rò rỉ trạng thái.
  - [x] Hiện thực hàm đối soát A/B tính tốc độ tăng tốc (Speedup Factor), mức giảm kích thước (Size Reduction) và tỷ lệ đồng thuận nhãn (Agreement Rate).
  - [x] Giữ file < 200 dòng.
- [x] Hiện thực `draft/edgeguard-app/scripts/measure_latency.py`:
  - [x] Cấu hình parser `argparse`.
  - [x] Tải mẫu kiểm thử chuẩn từ `features_15_dim.csv` hoặc tập mẫu dự phòng.
  - [x] Định dạng bảng kết quả ASCII in ra màn hình console.
  - [x] Xuất tệp JSON và Markdown báo cáo.
  - [x] Giữ file < 200 dòng.
- [x] Cập nhật `draft/edgeguard-app/src/engine/__init__.py` để expose `BenchmarkHarness`.

---

## 4. TIÊU CHÍ CHẤP THUẬN (ACCEPTANCE CRITERIA)

1. `BenchmarkHarness.measure_latency()` cho kết quả Mean Latency < 1.0 ms/flow.
2. `BenchmarkHarness.measure_rss_delta_mb()` đo lường chính xác mức RAM delta ≤ 10.0 MB (khớp với cấu hình `src/config.py` và giải trình footprint C++ shared library ~6.5 MB).
3. Script `scripts/measure_latency.py` thực thi thành công từ terminal, tạo ra file JSON và MD hợp lệ.
4. Tỷ lệ đồng thuận dự đoán giữa FP32 và INT8 trên tập kiểm thử đạt ≥ 98.0%.
5. Cả 2 tệp Python đều < 200 dòng mã.
