---
phase: "07"
title: "Đo Đạc Thực Nghiệm Đối Chứng & Ma Trận Benchmark"
status: completed
priority: P0
effort: "6h"
sprint: "Sprint 4 (02/12/2026 - 08/12/2026 | Tuần 7)"
owner: "Đặng Chí Thanh & Bùi Thị Mỷ Cẩm"
dependencies: ["06"]
---

# Phase 07: Đo Đạc Thực Nghiệm Đối Chứng & Ma Trận Benchmark

> **Thuộc kế hoạch tổng thể:** [plan.md](./plan.md)  
> **Phase trước:** [Phase 06: Xây Dựng Ứng Dụng Khay Hệ Thống (Desktop Tray Guard)](./phase-06-desktop-tray-ui-application.md)  
> **Phase tiếp theo:** [Phase 08: Kiểm Thử Tự Động & Bộ Kiểm Định 7 Tầng Repo](./phase-08-automated-testing-and-verification.md)  
> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Nhóm sinh viên thực hiện (50% - 50%):**  
> - Đặng Chí Thanh (`25730067`): Architecture & Packet Sniffing Lead  
> - Bùi Thị Mỷ Cẩm (`25730013`): Edge AI & Optimization Lead  

---

## 1. BẢNG PHÂN CÔNG THÀNH VIÊN (RESPONSIBILITY MATRIX)

| Thành viên | Vai trò | Trách nhiệm chính trong Phase 07 | Tỷ trọng đóng góp |
| :--- | :--- | :--- | :---: |
| **Đặng Chí Thanh** (`25730067`) | Architecture Lead | - Hiện thực kịch bản đo đạc định lượng trong `scripts/measure_latency.py` sử dụng đồng hồ phân giải cao `time.perf_counter_ns()`.<br>- Tích hợp thư viện `psutil` đo đạc mức tiêu thụ bộ nhớ RAM thực (Resident Set Size - RSS) và tỷ lệ tải CPU chạy nền.<br>- Đo đạc các thông số phân vị độ trễ: Mean, Median, P90, P95, và P99 Latency qua 1,000 lần suy luận xen kẽ (Interleaved A/B).<br>- Xây dựng phân hệ kiểm thử chịu tải dồn dập 5,000 - 10,000 pkts/s tại PR #30. | 50% |
| **Bùi Thị Mỷ Cẩm** (`25730013`) | Edge AI Lead | - Đánh giá mô hình trên tập mở rộng 108,611 luồng CIC kèm khoảng tin cậy 95% (Wilson CI).<br>- Đối sánh mốc chuẩn đơn giản: Cây quyết định sâu 3 (Decision Tree) vs 1D-CNN.<br>- Xây dựng Jupyter Notebook `draft/edgeguard-app/notebooks/05_latency_memory_benchmark.ipynb` xuất biểu đồ 300 DPI.<br>- Đồng tác giả soạn thảo & ký duyệt báo cáo thực nghiệm tại `draft/edgeguard-app/reports/empirical_benchmark_report.md`. | 50% |

---

## 2. BỐI CẢNH & MỤC TIÊU KỸ THUẬT (CONTEXT & OBJECTIVES)

### 2.1. Chính sách đo đạc thực nghiệm trung thực (Anti-"True === True")
Theo quy chế làm việc `work-rules.md` và tinh thần học thuật của ThS. Phan Đình Duy, mọi kết luận về việc "mô hình chạy nhanh hơn", "tiết kiệm bộ nhớ" hay "đạt chuẩn thời gian thực" đều bị coi là suy đoán vô căn cứ nếu không có bằng chứng số liệu đo đạc thực tế từ terminal.

### 2.2. Mục tiêu kỹ thuật
- Đo đạc chính xác 4 chỉ số cốt lõi:
  1. **Độ trễ suy luận (Mean Latency):** Phải đạt **< 2.0 ms** trên CPU (đáp ứng tốc độ gói tin).
  2. **Bộ nhớ RAM tiêu thụ (Resident RSS):** Phải đạt **≤ 10.0 MB** khi chạy thường trực.
  3. **Mức tải vi xử lý (CPU Utilization):** Phải đạt **< 1.5%** khi lắng nghe luồng nền và **<= 25.0%** khi chịu tải nặng.
  4. **Kích thước mô hình:** Giảm **≥ 3x** trọng số sau khi lượng tử hóa INT8.

### 2.3. Yêu cầu học thuật bổ sung (Phân hệ Edge AI của Cẩm)
- **Tập kiểm thử mở rộng:** Đánh giá FP32 và INT8 trên toàn bộ 108,611 luồng CIC chưa dùng, tính khoảng tin cậy Wilson 95%.
- **Mốc so sánh đơn giản:** Cây quyết định sâu 3 và ngưỡng `fwd_pkt_len_mean ≤ 5.25` chứng minh giá trị của 1D-CNN.
- **Jupyter Notebook thực nghiệm:** Xuất bản `05_latency_memory_benchmark.ipynb` chứa biểu đồ phân vị độ trễ.

---

## 3. CẤU TRÚC TỆP TRỌNG TÂM (CORE FILE STRUCTURE)

```text
ce340/assignments/final_exam/
├── scripts/
│   └── measure_latency.py                # Script điều phối đo đạc đối chứng 4 chỉ số
└── draft/edgeguard-app/
    ├── scripts/
    │   └── measure_latency.py            # CLI benchmark, phân vị độ trễ & stress test
    ├── src/
    │   └── engine/
    │       ├── benchmark.py              # Động cơ đo độ trễ xen kẽ (Interleaved A/B)
    │       ├── benchmark_stress.py       # Động cơ bơm tải dồn dập (5k - 10k pkts/s)
    │       ├── benchmark_memory.py       # Đo RAM RSS trong subprocess cô lập
    │       ├── benchmark_types.py        # Kiểu dữ liệu RFC 8259
    │       └── benchmark_reporter.py     # Xuất báo cáo Markdown và JSON
    ├── notebooks/
    │   └── 05_latency_memory_benchmark.ipynb # Jupyter notebook vẽ đồ thị phân vị
    ├── tests/
    │   └── test_benchmark_stress.py      # Test suite kiểm thử chịu tải và phân vị
    └── reports/
        ├── empirical_benchmark_metrics.json # Ma trận số liệu RFC 8259
        └── empirical_benchmark_report.md    # Báo cáo thực nghiệm đối chứng chính thức
```

---

## 4. DANH MỤC KIỂM TRA (CHECKLIST)

### A. Phân hệ Hạ tầng Đo đạc & Chịu tải (Đặng Chí Thanh - PR #30, Merged)
- [x] Tái cấu trúc `scripts/measure_latency.py`, hỗ trợ đo đạc độc lập FP32, INT8 và xen kẽ (Interleaved A/B).
- [x] Chạy tối thiểu 1,000 vòng lặp đo đạc xen kẽ loại trừ biến thiên nhiệt độ CPU (Warm-up 100 + Measurement 1,000).
- [x] Đo đạc các thông số phân vị thời gian nanosecond: Mean, Median (P50), P90, P95, và P99 Latency.
- [x] Đo đạc dung lượng bộ nhớ thực Resident RSS bằng module `psutil`, phân tách Static Interpreter RSS và Dynamic RAM Delta.
- [x] Xây dựng chế độ kiểm thử dồn dập (`--stress-test`) 5,000 - 10,000 pkts/s, kiểm chứng hàng đợi `PacketBuffer` drop-oldest.
- [x] Ghi nhận số liệu thực nghiệm sơ bộ vào `empirical_benchmark_metrics.json` chuẩn RFC 8259.
- [x] Kiểm thử tự động chuyên sâu qua test suite `test_benchmark_stress.py` (9/9 tests passed).

### B. Phân hệ Nghiên cứu Thực nghiệm Mở rộng & Báo cáo (Bùi Thị Mỷ Cẩm)
- [x] Đánh giá FP32 và INT8 trên tập kiểm thử mở rộng (107,689 BENIGN, 922 PortScan = 108,611 luồng), kèm khoảng tin cậy 95% (Wilson CI): `scripts/evaluate_extended.py` -> `reports/phase07_extended_evaluation.json`.
- [x] Báo cáo mốc so sánh đơn giản trên cùng holdout và tập mở rộng, hai mốc chỉ học trên 1,600 mẫu train: cây quyết định sâu 3 (holdout 97.75%, mở rộng 96.56%, báo nhầm 3.45%) và ngưỡng `fwd_pkt_len_mean ≤ 5.25` (holdout 91.00%, mở rộng 89.99%, báo nhầm 10.05%). Hai số 96.15% và 91.6% trước đây tính trên toàn bộ 2,000 mẫu (kiểm định chéo 5 fold và accuracy toàn tập), không cùng tập với 98.50% của 1D-CNN.
- [x] Xây dựng Jupyter Notebook `draft/edgeguard-app/notebooks/05_latency_memory_benchmark.ipynb` kèm biểu đồ 300 DPI (`reports/figures/phase07_latency_distribution.png`, `phase07_extended_accuracy_ci.png`), đã thực thi có output.
- [x] Rà soát và ký duyệt báo cáo `draft/edgeguard-app/reports/empirical_benchmark_report.md` (01/12/2026). Đối chiếu từng số của mục 1 đến 6 với ba file JSON, sửa các điểm sau trong `benchmark_reporter.py`:
  - bỏ dòng "Host Python Static RSS ~95 - 105 MB" viết cứng, không phải số đo (RSS đo được của tiến trình benchmark là 166.28 MB, của ứng dụng là 86.66 MB);
  - tiêu chí độ trễ ghi đúng < 2.0 ms theo đề (trước ghi < 1.5 ms); ô chênh lệch RAM ghi +0.38 MB (INT8 tốn thêm, trước ghi -0.38 MB); ghi rõ 50.69% là mức giảm của tệp ONNX (trọng số giảm 3.86x, Phase 04);
  - mẫu CPU "nền" 0.00% chỉ đo tiến trình benchmark đang ngủ 0.2 s nên đổi nhãn; tiêu chí CPU được đo trên chính ứng dụng bằng `scripts/measure_live_cpu.py` (`reports/phase07_live_cpu.json`); sau bản sửa thời điểm phân loại luồng (Phase 06) đo lại được 2.35% một lõi, không đạt < 1.5% theo một lõi;
  - báo cáo dựng lại được nguyên văn từ JSON, khóa bằng `tests/test_phase07_live_cpu.py` (5 tests).
- [x] Thí nghiệm bổ sung đánh đổi tăng cường RTT (`scripts/rtt_augmentation_experiment.py` -> `reports/rtt_augmentation_experiment.json`, không thay đổi mô hình đang triển khai): 3 cấu hình (gốc; nhẹ: 1 bản sao tới 15 ms; mạnh: 3 bản sao tới 40 ms) x 5 seed huấn luyện FP32 trong bộ nhớ. Tăng cường nhẹ đạt báo nhầm TB 1.24% (gốc 1.11%), 4/5 seed phát hiện dò cổng đóng tới 30 ms; tăng cường mạnh đẩy báo nhầm lên 1.77%. Giới hạn RTT của mô hình triển khai không đổi (`xfail` trong `test_flow_classification_e2e.py`).
- [x] Đo mức xả pin (năng lượng) trên máy 1, thay đại lượng thay thế là thời gian CPU: `scripts/measure_battery_drain.py` -> `reports/phase07_battery_drain.json`, đọc `root/wmi:BatteryStatus` (mWh, mW) mỗi 10 s, 4 lượt 44 phút xen kẽ không chạy và có chạy `main.py --cli --simulate --mode int8` (78 gói/s), rút sạc, máy rảnh. EdgeGuard tốn thêm 94 mW (1.2%, trung vị), 207 mW (2.4%, theo dung lượng pin tụt) hoặc 388 mW (4.7%, trung bình công suất xả, bị kéo bởi các đỉnh do tác vụ nền) trên nền khoảng 8.3 W; lượt có EdgeGuard xả nhiều hơn ở 2/2 cặp lượt theo cả 3 cách. `tests/test_battery_drain.py` (6 tests).

---

## 5. MA TRẬN TIÊU CHÍ NGHIỆM THU (ACCEPTANCE CRITERIA MATRIX)

| Chỉ số đánh giá | Baseline (FP32) | Optimized (INT8) | Ngưỡng cam kết CE340 | Đánh giá |
| :--- | :---: | :---: | :---: | :---: |
| **Kích thước trọng số** | **30,408 B** (7,602 tham số) | **7,868 B** | Giảm ≥ 3.0x | ✅ 3.86x (Phase 04) |
| **Kích thước file ONNX** | **31.66 KB** | **15.61 KB** | Không dùng làm tiêu chí nén | ✅ 2.03x (Phase 04) |
| **Recall / báo nhầm, tập CIC mở rộng (argmax)** | 0.9870 [0.977, 0.993] / 1.03% [0.97, 1.10] | 0.9870 [0.977, 0.993] / 1.03% [0.98, 1.10] | Báo cáo kèm Wilson CI 95% | ✅ Đã đo (Cẩm) |
| **Recall / báo nhầm, tập CIC mở rộng (ngưỡng triển khai 0.70)** | 0.9859 [0.976, 0.992] / 0.85% [0.79, 0.90] | 0.9783 [0.967, 0.986] / 0.85% [0.79, 0.90] | Đối chiếu FP32 và INT8 ở ngưỡng ứng dụng dùng | ✅ Đã đo (Cẩm); INT8 bỏ sót 20 so với 13 luồng, McNemar p = 0.27 |
| **Mốc đối sánh Decision Tree vs 1D-CNN (báo nhầm, tập mở rộng)** | Depth-3: 3.45% [3.34, 3.56] | 1D-CNN FP32: 1.03% [0.97, 1.10] | Minh chứng tính cần thiết | ✅ Đã đo (Cẩm); holdout 97.75% vs 98.50% chồng lấn CI |
| **Độ trễ suy luận trung bình (1,000 runs)** | **10.96 us** | **20.37 us** | **< 2,000 us (2.0 ms)** | ✅ PASSED (PR #30 + #33 rerun) |
| **Độ trễ phân vị P95 (1,000 runs)** | **14.09 us** | **25.71 us** | **< 3,000 us (3.0 ms)** | ✅ PASSED |
| **Độ trễ phân vị P99 (1,000 runs)** | **15.17 us** | **29.42 us** | Giới hạn đuôi trễ | ✅ PASSED |
| **Thông lượng thô (FPS)** | **91,240.9 fps** | **49,091.8 fps** | **> 1,000 fps** | ✅ PASSED |
| **Thông lượng Pipeline (FPS)** | **42,123.0 fps** | **36,390.1 fps** | **> 1,000 fps** | ✅ PASSED |
| **Dynamic RAM RSS Delta** | **6.12 MB** | **6.50 MB** | **< 10.0 MB** | ✅ PASSED (macOS, Windows); trên Linux CI test `test_int8_native_rss_delta_under_budget` vượt ngưỡng 5 lần từ 24/11 tới 11/12/2026 (10.68 MB các run `45354629867`, `45380334172`, `45943564450`; 10.55 MB run `46699091342`; 10.54 MB run `48720860208`), sát ngưỡng |
| **Tải CPU khi ứng dụng chạy (INT8, mô phỏng 78.1 gói/s, khoảng 38 luồng/s, 60 s, Windows 11)** | - | **TB 2.35%** một lõi (trung vị 1.60%, P95 5.22%, max 9.40%); toàn máy 0.20% | **< 1.5%** | ❌ FAILED (< 1.5% single-core SLA; đạt theo toàn máy, `phase07_live_cpu.json`); số 1.25% trước bản sửa phân loại luồng đo khi phần lớn luồng mô phỏng không được phân loại |
| **Tải CPU Chịu Tải (Stress 10k pkts/s)** | **-** | **5.80%** | **<= 25.0%** | ✅ PASSED |
| **Mức xả pin (năng lượng trên máy 1, 4 lượt x 44 phút)** | **-** | Tăng **+94.2 đến +387.6 mW** (**+1.21% đến +4.67%**) trên nền ~8.3 W | Đo thực nghiệm trực tiếp | ✅ Đã đo (`phase07_battery_drain.json`, cao hơn ở 2/2 cặp lượt) |
| **Độ ổn định Hàng đợi Stress** | **-** | **Drop 62.54% (an toàn)** | Không tràn RAM, không crash | ✅ PASSED |
| **Độ tương đồng phán đoán** | **-** | **99.60%** | **>= 98.0%** | ✅ PASSED |
| **Jupyter Notebook 05 trực quan** | - | Đồ thị phân vị 300 DPI | Đã chạy có outputs | ✅ Đã thực thi (Cẩm) |

---

## 6. TỔNG KẾT & GHI CHÚ CHUYỂN GIAO (PHASE SPECIFICATION & HANDOFF NOTES)

> ✅ **TRẠNG THÁI PHASE 07 (COMPLETED - ĐÃ CHỐT SỐ LIỆU THỰC NGHIỆM NỘP BÁO CÁO, 12/12/2026):**
> 1. **Phân hệ Đặng Chí Thanh (50%):** Hoàn tất hạ tầng đo đạc xen kẽ 1,000 runs, phân vị nanosecond, stress profiling dồn dập 10,000 pkts/s, OOD Section 5 trong `BenchmarkReporter`, test suite `test_benchmark_stress.py` (9/9 passed); bổ sung đo Live CPU & Energy Impact trên Máy 2 macOS (`FP32 0.97%` vs `INT8 1.56%`, `Energy Impact 10.06` vs `11.24`, RTT Wi-Fi `median 5.00 ms` trong PR #53).
> 2. **Phân hệ Bùi Thị Mỷ Cẩm (50%):** Triển khai đánh giá trên tập 108,611 luồng mở rộng (Wilson CI 95%), đối sánh mô hình đơn giản Decision Tree, hoàn thiện Jupyter Notebook `05_latency_memory_benchmark.ipynb`, đo mức xả pin 4x44 phút, bổ sung đo Live CPU FP32 Máy 1 (`2.348%`, PR #53) và đồng ký duyệt báo cáo thực nghiệm.
> 3. **Kết luận chốt SLA CPU khi đóng môn học:** CPU tỷ lệ với số luồng được phân loại mỗi giây (khoảng 0.6 ms mỗi luồng gồm trích đặc trưng, chuẩn hóa và suy luận). Trên Máy 1 Windows (`~78.1` gói/s, `~38` luồng/s), mức dùng CPU đạt `2.35%` một lõi (chưa đạt ngưỡng `< 1.5%` một lõi) và `0.20%` toàn máy; trên Máy 2 macOS đạt `0.97%` (FP32) / `1.56%` (INT8) một lõi. Nhóm giữ nguyên kết quả đo trung thực này trong Mục `4.3.2` và `5.1` của Báo cáo đồ án cuối kỳ đã nộp, đồng thời ghi nhận phương án chuyển runtime sang C++/Rust và lượng tử hóa tĩnh sang hướng phát triển Mục `5.2`.
> 4. **Ghi chú đo lường:** mỗi mẫu `psutil` trên Windows chỉ nhận bội số 1.5625% (đồng hồ 15.625 ms trên cửa sổ 1 s), nên trung vị 1.60% là một nấc đo; trung bình trên 54 mẫu là ước lượng dùng để so ngưỡng. Lưu lượng là mô phỏng, chưa đo khi bắt gói thật qua Npcap.
