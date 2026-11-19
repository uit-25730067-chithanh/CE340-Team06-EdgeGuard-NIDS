---
phase: "03"
title: "Xây Dựng Bộ Test Suite Đa Kịch Bản (Inference Engine & Benchmark)"
status: completed
priority: P0
effort: "1h"
owner: "Đặng Chí Thanh (25730067 - Architecture Lead)"
dependencies: ["01", "02"]
---

# Phase 03: Xây Dựng Bộ Test Suite Đa Kịch Bản (Inference Engine & Benchmark)

> **Kế hoạch mẹ:** [plan.md](./plan.md)  
> **Người thực hiện chính:** Đặng Chí Thanh (`25730067`)  
> **Trạng thái:** Completed  

---

## 1. MỤC TIÊU KỸ THUẬT

1. Xây dựng test suite toàn diện cho module suy luận tại `draft/edgeguard-app/tests/test_inference_engine.py`:
   - Kiểm tra khởi tạo ở cả 2 chế độ `int8` và `fp32`.
   - Kiểm tra ném ngoại lệ đúng khi thiếu tệp mô hình (`FileNotFoundError`).
   - Kiểm tra suy luận đơn luồng đa hình: 15-vector thô, 13-vector đã chuẩn hóa, và đối tượng `FlowRecord`.
   - Kiểm tra suy luận theo lô (Batch Inference) và kiểm tra tính đơn vị của phân bố xác suất Softmax.
   - Kiểm tra khả năng xử lý an toàn dữ liệu biên (Edge cases): Mảng rỗng, giá trị NaN, giá trị vô cực (+Inf / -Inf).
   - Kiểm tra ngưỡng độ trễ đơn luồng thực nghiệm: Đảm bảo độ trễ trung bình < 1.0 ms/flow trên CPU.
2. Xây dựng test suite cho Benchmark Harness tại `draft/edgeguard-app/tests/test_benchmark_harness.py`:
   - Kiểm tra hàm đo đạc độ trễ và phân vị `measure_latency()` cho kết quả hợp lệ (`mean_us > 0`, `throughput_fps > 0`).
   - Kiểm tra hàm đo bộ nhớ RAM native RSS `measure_rss_delta_mb()` không vượt quá ngưỡng cam kết (≤ 10.0 MB delta, khớp với cấu hình `src/config.py`).
   - Kiểm tra hàm so sánh đối chứng A/B `compare_ab()` tính toán chính xác tỷ lệ đồng thuận (Agreement Rate ≥ 98.0%) và hệ số nén kích thước.
   - Kiểm tra chạy thực tế CLI script `scripts/measure_latency.py` qua tiến trình con, đảm bảo exit code = 0 và xuất bản tệp JSON, MD thành công.
3. Đảm bảo toàn bộ các tệp test dưới 200 dòng mã (`< 200` lines).

---

## 2. MA TRẬN KỊCH BẢN KIỂM THỬ (TEST SCENARIO MATRIX)

| Tệp Test | Hàm Kiểm Thử | Trọng Tâm Xác Minh |
| :--- | :--- | :--- |
| `test_inference_engine.py` | `test_engine_initialization_int8_and_fp32` | Khởi tạo 2 mode, kiểm tra session luồng đơn |
| `test_inference_engine.py` | `test_engine_missing_model_raises_filenotfound` | Bắt lỗi `FileNotFoundError` khi sai path |
| `test_inference_engine.py` | `test_engine_predict_15_vector` | Tự động log1p và chọn 13 features |
| `test_inference_engine.py` | `test_engine_predict_13_vector` | Nhận trực tiếp 13 features đã tiền xử lý |
| `test_inference_engine.py` | `test_engine_predict_flow_record` | Xử lý đa hình đối tượng `FlowRecord` |
| `test_inference_engine.py` | `test_engine_predict_batch_probabilities` | Kiểm tra Softmax sum = 1.0 trên batch |
| `test_inference_engine.py` | `test_engine_handles_nan_and_inf` | Lọc sạch nhiễu NaN/Inf không gây sập |
| `test_inference_engine.py` | `test_engine_latency_under_budget` | Độ trễ bình quân < 1.0 ms/flow |
| `test_benchmark_harness.py` | `test_benchmark_latency_measurement` | Đo đạc đầy đủ mean, median, p95, p99 |
| `test_benchmark_harness.py` | `test_benchmark_rss_delta_measurement` | Bộ nhớ RAM delta native C++ ≤ 10.0 MB |
| `test_benchmark_harness.py` | `test_benchmark_compare_ab` | Tỷ lệ đồng thuận FP32 vs INT8 ≥ 98.0% |
| `test_benchmark_harness.py` | `test_cli_measure_latency_execution` | CLI script chạy exit code 0, sinh JSON & MD |

---

## 3. DANH MỤC CÔNG VIỆC CẦN THỰC HIỆN (TODO LIST)

- [x] Soạn thảo `draft/edgeguard-app/tests/test_inference_engine.py`:
  - [x] Viết các fixture nạp `InferenceEngine` với cả 2 mô hình FP32 và INT8.
  - [x] Viết các test case kiểm tra đa hình đầu vào (15-D, 13-D, `FlowRecord`).
  - [x] Viết test case kiểm tra độ trễ dưới ngân sách 1.0 ms.
  - [x] Kiểm tra số dòng file < 200 dòng.
- [x] Soạn thảo `draft/edgeguard-app/tests/test_benchmark_harness.py`:
  - [x] Viết test case kiểm thử `measure_latency` và tính toán phân vị.
  - [x] Viết test case đo lường RAM delta native C++ ≤ 10.0 MB.
  - [x] Viết test case so sánh đối chứng A/B.
  - [x] Viết test case tích hợp gọi CLI script `scripts/measure_latency.py`.
  - [x] Kiểm tra số dòng file < 200 dòng.
- [x] Chạy kiểm thử xác minh:
  ```bash
  python3 -m pytest draft/edgeguard-app/tests/test_inference_engine.py draft/edgeguard-app/tests/test_benchmark_harness.py -v
  ```

---

## 4. TIÊU CHÍ CHẤP THUẬN (ACCEPTANCE CRITERIA)

1. 100% các ca kiểm thử trong 2 tệp test mới chạy pass hoàn toàn (`passed`).
2. Không gây ảnh hưởng hay xung đột với 70 unit tests hiện có trong dự án.
3. Không vi phạm quy tắc số dòng: Mỗi tệp test nghiêm ngặt < 200 dòng.
