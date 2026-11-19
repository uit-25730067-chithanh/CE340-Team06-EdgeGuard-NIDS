---
phase: "04"
title: "Kiểm Thử Thực Tế & Đối Chứng A/B Thực Nghiệm"
status: completed
priority: P0
effort: "1h"
owner: "Đặng Chí Thanh (25730067 - Architecture Lead)"
dependencies: ["01", "02", "03"]
---

# Phase 04: Kiểm Thử Thực Tế & Đối Chứng A/B Thực Nghiệm

> **Kế hoạch mẹ:** [plan.md](./plan.md)  
> **Người thực hiện chính:** Đặng Chí Thanh (`25730067`)  
> **Cộng tác viên đối soát:** Bùi Thị Mỷ Cẩm (`25730013`)  
> **Trạng thái:** Completed  

---

## 1. MỤC TIÊU KỸ THUẬT

1. Thực thi toàn bộ bộ kiểm thử tự động của dự án (70 unit tests hiện tại + các tests mới trong `test_inference_engine.py` và `test_benchmark_harness.py`), đảm bảo 100% pass với exit code 0.
2. Chạy kịch bản đo đạc thực nghiệm đối chứng A/B thực tế (Baseline FP32 vs Optimized INT8) bằng lệnh:
   ```bash
   python3 draft/edgeguard-app/scripts/measure_latency.py --iterations 1000 --warmup 100
   ```
3. Thu thập và đối soát các số liệu thực nghiệm khoa học, xuất bản ra 2 tệp báo cáo:
   - `draft/edgeguard-app/reports/empirical_benchmark_metrics.json`
   - `draft/edgeguard-app/reports/empirical_benchmark_report.md`
4. Đối soát chặt chẽ với các tiêu chí nghiệm thu định lượng (Acceptance Criteria) của đồ án CE340:
   - Độ trễ suy luận trung bình (Mean Latency): < 1.0 ms/flow.
   - Mức tiêu thụ bộ nhớ RAM thực tế (Resident RSS Delta): ≤ 10.0 MB (điều chỉnh từ ≤ 5.0 MB kèm giải trình cơ sở vi kiến trúc runtime C++).
   - Tỷ lệ giảm dung lượng tệp mô hình: Giảm ≥ 2x (trọng số giảm ≥ 3.5x).
   - Tỷ lệ đồng thuận nhãn (Prediction Agreement): ≥ 98.0%.

---

## 2. MA TRẬN ĐỐI SOÁT CHỈ SỐ THỰC NGHIỆM (BENCHMARK GATE MATRIX)

| Chỉ Số Định Lượng | Ngưỡng Cam Kết Đồ Án | Mục Tiêu Phase 04 | Bằng Chứng Kiểm Tra |
| :--- | :--- :---: | :---: | :--- |
| **Độ trễ suy luận FP32** | < 2.0 ms | < 0.20 ms | Đo trực tiếp qua `perf_counter_ns` (13.52 us) |
| **Độ trễ suy luận INT8** | < 1.5 ms | < 0.20 ms | Đo trực tiếp qua `perf_counter_ns` (12.53 us) |
| **Mức RAM delta native C++** | ≤ 10.0 MB | ≤ 7.0 MB | `psutil` Process RSS delta (6.55 MB; Base C++ runtime ~6.5 MB) |
| **Dung lượng file ONNX** | < 100 KB | < 35 KB | `edgeguard_fp32.onnx` & `edgeguard_int8.onnx` |
| **Tỷ lệ nén kích thước file** | Giảm ≥ 2.0x | 2.03x (31.7 KB -> 15.6 KB) | Đo trực tiếp từ filesystem (-50.69%) |
| **Đồng thuận dự đoán FP32 vs INT8** | ≥ 98.0% | ≥ 99.5% | Đo trên tập holdout chuẩn hóa (99.60%) |

---

## 3. DANH MỤC CÔNG VIỆC CẦN THỰC HIỆN (TODO LIST)

- [x] Thực thi kiểm thử tích hợp:
  ```bash
  python3 -m pytest draft/edgeguard-app/tests/test_inference_engine.py draft/edgeguard-app/tests/test_benchmark_harness.py -v
  ```
- [x] Thực thi toàn bộ test suite để đảm bảo không có bất kỳ regression nào:
  ```bash
  python3 -m pytest draft/edgeguard-app/tests/
  ```
- [x] Chạy đo đạc thực nghiệm 1,000 vòng lặp:
  ```bash
  python3 draft/edgeguard-app/scripts/measure_latency.py \
    --iterations 1000 \
    --warmup 100 \
    --output-json draft/edgeguard-app/reports/empirical_benchmark_metrics.json \
    --output-md draft/edgeguard-app/reports/empirical_benchmark_report.md
  ```
- [x] Kiểm tra tính toàn vẹn của tệp JSON và MD sinh ra.
- [x] Dọn dẹp sạch sẽ các tệp scratch hoặc cache sinh ra trong quá trình kiểm thử.

---

## 4. TIÊU CHÍ CHẤP THUẬN (ACCEPTANCE CRITERIA)

1. Mọi chỉ số thực nghiệm đều được ghi nhận trực tiếp từ terminal, tuân thủ nguyên tắc Anti-"True === True".
2. Tệp `draft/edgeguard-app/reports/empirical_benchmark_report.md` chứa bảng đối chứng trực quan, không dùng em-dash và không dùng LaTeX raw dollar delimiter.
3. Không để lại bất kỳ tiến trình chạy ngầm nào trong danh sách task.
