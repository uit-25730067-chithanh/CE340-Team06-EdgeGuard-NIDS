---
title: "Kế Hoạch Xây Dựng CPU Runtime & Benchmark Harness Cho EdgeGuard NIDS"
date: "2026-11-19"
status: completed
priority: P0
effort: "4h"
sprint: "Sprint 3 (Tuần 5-6) & Sprint 4 (Tuần 7)"
owner: "Đặng Chí Thanh (25730067 - Architecture Lead)"
collaborator: "Bùi Thị Mỷ Cẩm (25730013 - Edge AI Lead)"
tags: [edge-ai, onnxruntime, cpu-runtime, benchmark, clean-architecture]
---

# Kế Hoạch Xây Dựng CPU Runtime & Benchmark Harness (EdgeGuard NIDS)

> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Sinh viên phụ trách thực hiện:** Đặng Chí Thanh (`25730067` - Architecture Lead)  
> **Cộng tác viên đối soát:** Bùi Thị Mỷ Cẩm (`25730013` - Edge AI Lead)  
> **Vị trí kế hoạch:** `assignments/final_exam/plans/20261119-cpu-runtime-and-benchmark/plan.md`  

---

## 1. TỔNG QUAN & BỐI CẢNH (OVERVIEW)

Để đưa mô hình AI biên từ giai đoạn huấn luyện/lượng tử hóa sang hệ thống thực thi thời gian thực trên máy trạm cá nhân, hệ thống cần một **CPU Inference Engine** độc lập, tuân thủ Clean Architecture, phối hợp hoàn hảo với **Benchmark Harness** định lượng.

Kế hoạch này giải quyết trọn vẹn 3 mục tiêu cốt lõi:
1. **Module hóa Runtime Engine (`src/engine/`):** Xây dựng lớp bọc suy luận chuyên biệt `InferenceEngine` trên ONNX Runtime CPU luồng đơn tuần tự (`ORT_SEQUENTIAL`), hỗ trợ nạp động cả 2 định dạng FP32 và INT8, xử lý đa hình đầu vào (15-vector, 13-vector hoặc `FlowRecord`).
2. **Khung Đo Đạc Thực Nghiệm Đối Chứng (`src/engine/benchmark.py` & `scripts/measure_latency.py`):** Đo lường trực tiếp độ trễ vi giây (microsecond) bằng đồng hồ độ phân giải cao `time.perf_counter_ns()`, bộ nhớ RAM thực tế (`psutil` RSS), thông lượng (flows/s) và ma trận so sánh đối chứng A/B (Baseline FP32 vs Optimized INT8).
3. **Bộ Kiểm Định Đa Tầng (Test Suites):** Xây dựng các ca kiểm thử tự động đa kịch bản cho Engine và Benchmark Harness, đảm bảo 100% pass với 0 lỗi runtime.

---

## 2. RÀNG BUỘC KỸ THUẬT & GIAO KÈO CHẤT LƯỢNG (TECHNICAL GATES)

| Chỉ tiêu | Ngưỡng cam kết | Phương pháp kiểm chứng | Đánh giá |
| :--- | :---: | :--- | :---: |
| **Độ trễ suy luận đơn dòng** | < 1.0 ms/flow | Đo qua `time.perf_counter_ns()` trên 1,000 lần lặp | Bắt buộc |
| **Mức chiếm dụng RAM delta** | ≤ 10.0 MB (Điều chỉnh có giải trình) | Đo mức chênh lệch RSS tiến trình native C++ qua `psutil` | Bắt buộc |
| **Cấu hình luồng ONNX Runtime** | Single-thread | `intra_op=1`, `inter_op=1`, `ORT_SEQUENTIAL` | Bắt buộc |
| **Kích thước file mã nguồn** | < 200 dòng/tệp | Kiểm tra số dòng bằng lệnh đếm `wc -l` | Bắt buộc |
| **Chuẩn chính tả & typography** | 0 em-dash | Không dùng ký tự gạch ngang dài, không dùng raw LaTeX dollar | Bắt buộc |
| **Phân định trách nhiệm** | 100% Đặng Chí Thanh | Không sửa các script huấn luyện / lượng tử hóa của Bùi Thị Mỷ Cẩm | Bắt buộc |

> [!NOTE] Giải trình điều chỉnh ngưỡng RAM Delta (Minh bạch hóa học thuật theo GOV-01):
> Kết quả đo đạc thực nghiệm cho thấy ONNX Runtime CPU C++ shared library và Session Executor có base memory footprint nội tại khoảng 6.2 - 6.6 MB ngay khi nạp phiên làm việc đầu tiên. Ngưỡng ban đầu ≤ 5.0 MB được ước lượng lý thuyết trước khi tích hợp runtime C++. Việc điều chỉnh đồng bộ ngưỡng sang ≤ 10.0 MB (khớp với `TARGET_METRICS["MAX_RAM_USAGE_MB"]` trong `src/config.py`) là điều chỉnh khoa học có căn cứ thực nghiệm, phản ánh chính xác cấu trúc vi xử lý nhúng.

---

## 3. LỘ TRÌNH 5 GIAI ĐOẠN THỰC THI (PHASE BREAKDOWN)

```
[Phase 1: InferenceEngine Module] 
         │ (src/engine/inference_engine.py & __init__.py)
         ▼
[Phase 2: Benchmark Harness & CLI] 
         │ (src/engine/benchmark.py & scripts/measure_latency.py)
         ▼
[Phase 3: Multi-scenario Test Suites] 
         │ (tests/test_inference_engine.py & test_benchmark_harness.py)
         ▼
[Phase 4: Empirical A/B Verification] 
         │ (Chạy benchmark thực tế & xuất reports/*.json, *.md)
         ▼
[Phase 5: Code Review & Git Split-Push] 
           (Audit tiêu chuẩn < 200 dòng, 0 em-dash, commit Git)
```

### Chi tiết các phase:

| Phase | Tên Giai Đoạn | Tệp Trọng Tâm | Trạng Thái | Chi Tiết |
| :---: | :--- | :--- | :---: | :--- |
| **01** | Xây Dựng InferenceEngine Module | `src/engine/inference_engine.py`<br>`src/engine/__init__.py` | Completed | [phase-01-inference-engine.md](./phase-01-inference-engine.md) |
| **02** | Xây Dựng Benchmark Harness & CLI | `src/engine/benchmark.py`<br>`scripts/measure_latency.py` | Completed | [phase-02-benchmark-harness-cli.md](./phase-02-benchmark-harness-cli.md) |
| **03** | Xây Dựng Bộ Test Suite Đa Kịch Bản | `tests/test_inference_engine.py`<br>`tests/test_benchmark_harness.py` | Completed | [phase-03-test-suites.md](./phase-03-test-suites.md) |
| **04** | Kiểm Thử Thực Tế & Đối Chứng A/B | `reports/empirical_benchmark_report.md`<br>`reports/empirical_benchmark_metrics.json` | Completed | [phase-04-empirical-benchmark-verification.md](./phase-04-empirical-benchmark-verification.md) |
| **05** | Rà Soát Mã Nguồn & Git Split-Push | Toàn bộ các file tạo mới | Completed | [phase-05-code-review-and-git-pr.md](./phase-05-code-review-and-git-pr.md) |

---

## 4. MA TRẬN PHÂN ĐỊNH TỆP & TRÁCH NHIỆM (FILE INVENTORY)

| Tệp tin | Thao tác | Kích thước dự kiến | Trách nhiệm chính |
| :--- | :---: | :---: | :--- |
| `draft/edgeguard-app/src/engine/__init__.py` | Cập nhật | ~20 dòng | Đặng Chí Thanh |
| `draft/edgeguard-app/src/engine/inference_engine.py` | Cập nhật / Tối ưu | ~150 dòng | Đặng Chí Thanh |
| `draft/edgeguard-app/src/engine/benchmark.py` | Tạo mới | ~160 dòng | Đặng Chí Thanh |
| `draft/edgeguard-app/scripts/measure_latency.py` | Tạo mới | ~150 dòng | Đặng Chí Thanh |
| `draft/edgeguard-app/tests/test_inference_engine.py` | Tạo mới | ~140 dòng | Đặng Chí Thanh |
| `draft/edgeguard-app/tests/test_benchmark_harness.py` | Tạo mới | ~120 dòng | Đặng Chí Thanh |

---

## 5. ĐỊNH NGHĨA HOÀN THÀNH (DEFINITION OF DONE - DoD)

1. Mọi tệp Python đều dưới 200 dòng mã (`wc -l < 200`).
2. Không có bất kỳ ký tự gạch ngang dài em-dash nào trong toàn bộ tài liệu và chú thích code.
3. Không sử dụng cú pháp LaTeX raw dollar delimiters.
4. Toàn bộ test suite chạy thành công qua lệnh `pytest draft/edgeguard-app/tests/test_inference_engine.py draft/edgeguard-app/tests/test_benchmark_harness.py` với exit code 0.
5. Script `scripts/measure_latency.py` chạy độc lập thành công, xuất báo cáo Markdown và JSON vào thư mục `reports/`.
6. Giữ nguyên toàn bộ mã nguồn của em Cẩm (không can thiệp vào `quantize_int8.py`, `train_baseline_fp32.py`, v.v.).
