---
phase: "07"
title: "Đo Đạc Thực Nghiệm Đối Chứng & Ma Trận Benchmark"
status: not-started
priority: P0
effort: "6h"
sprint: "Sprint 4 (03/12/2026 - 09/12/2026 | Tuần 7)"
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
| **Đặng Chí Thanh** (`25730067`) | Architecture Lead | - Hiện thực kịch bản đo đạc định lượng trong `scripts/measure_latency.py` sử dụng đồng hồ phân giải cao `time.perf_counter_ns()`.<br>- Tích hợp thư viện `psutil` đo đạc mức tiêu thụ bộ nhớ RAM thực (Resident Set Size - RSS) và tỷ lệ tải CPU chạy nền.<br>- Đo đạc các thông số phân vị độ trễ: Mean, Median, và P95 Latency qua 1,000 lần suy luận lặp. | 50% |
| **Bùi Thị Mỷ Cẩm** (`25730013`) | Edge AI Lead | - Tính toán thông lượng xử lý luồng mạng (Throughput / FPS) của cặp mô hình Baseline FP32 vs Optimized INT8.<br>- Đối soát bảng ma trận số liệu với các tiêu chí nghiệm thu của đề cương môn học CE340.<br>- Soạn thảo báo cáo khoa học thực nghiệm tại `draft/edgeguard-app/reports/empirical_benchmark_report.md`. | 50% |

---

## 2. BỐI CẢNH & MỤC TIÊU KỸ THUẬT (CONTEXT & OBJECTIVES)

### 2.1. Chính sách đo đạc thực nghiệm trung thực (Anti-"True === True")
Theo quy chế làm việc `work-rules.md` và tinh thần học thuật của ThS. Phan Đình Duy, mọi kết luận về việc "mô hình chạy nhanh hơn", "tiết kiệm bộ nhớ" hay "đạt chuẩn thời gian thực" đều bị coi là suy đoán vô căn cứ nếu không có bằng chứng số liệu đo đạc thực tế từ terminal.

### 2.2. Mục tiêu kỹ thuật
- Đo đạc chính xác 4 chỉ số cốt lõi:
  1. **Độ trễ suy luận (Mean Latency):** Phải đạt **< 2.0 ms** trên CPU (đáp ứng tốc độ gói tin).
  2. **Bộ nhớ RAM tiêu thụ (Resident RSS):** Phải đạt **≤ 10.0 MB** khi chạy thường trực.
  3. **Mức tải vi xử lý (CPU Utilization):** Phải đạt **< 1.5%** khi lắng nghe luồng nền.
  4. **Kích thước mô hình:** Giảm **≥ 3x** sau khi lượng tử hóa INT8.

---

### 2.3. Yêu cầu bổ sung từ rà soát pipeline (14/11/2026)

- **Tập kiểm thử mở rộng:** ngoài holdout 400 mẫu (khoảng tin cậy 95% của accuracy 98.50% là [96.77%, 99.31%]), đánh giá FP32 và INT8 trên toàn bộ luồng CIC chưa dùng (107,688 BENIGN, 922 PortScan), báo cáo recall, tỷ lệ báo nhầm và khoảng tin cậy.
- **Mốc so sánh đơn giản:** cây quyết định sâu 3 đạt 96.15% (CV 5 fold), một ngưỡng `fwd_pkt_len_mean ≤ 5.25` đạt 91.6%; báo cáo để chứng minh giá trị thật của 1D-CNN.
- **Kiểm thử ngoài miền:** dữ liệu CIC-IDS2017 là lab năm 2017; cần bắt lưu lượng thật qua chính `PacketSniffer` + `FlowExtractor`: 30 - 60 phút duyệt web bình thường (đo báo nhầm) và `nmap -sS`, `nmap -sT` từ máy ảo (đo recall).
- **Nếu kết quả ngoài miền kém:** huấn luyện bổ sung trên dữ liệu do `FlowExtractor` sinh ra, loại bỏ các lệch ngữ nghĩa còn lại của CICFlowMeter (cờ TCP, byte đệm Ethernet trong độ dài payload, cách cắt luồng).
- **Đo độ trễ FP32 và INT8 xen kẽ trong cùng một lần chạy** và báo cáo median/P95, vì số đo trên máy cá nhân dao động 0.015 - 0.039 ms giữa các lần.

---

## 3. CẤU TRÚC TỆP TRỌNG TÂM (CORE FILE STRUCTURE)

```text
ce340/assignments/final_exam/
├── scripts/
│   └── measure_latency.py              # Script đo đạc đối chứng 4 chỉ số
└── draft/edgeguard-app/
    ├── reports/
    │   └── empirical_benchmark_report.md # Báo cáo kết quả đo đạc chính thức
    └── notebooks/
        └── 05_latency_memory_benchmark.ipynb # Jupyter notebook vẽ đồ thị phân vị
```

---

## 4. CÁC BƯỚC TRIỂN KHAI & COMMAND LINE (IMPLEMENTATION STEPS)

### Bước 1: Thực Thi Script Đo Đạc Benchmark
```bash
python3 scripts/measure_latency.py
```

### Bước 2: Kiểm Tra Tương Thích & Tính Nhất Quán Giữa 2 Mô Hình
```bash
python3 -c "
import onnxruntime as ort, numpy as np
s_fp32 = ort.InferenceSession('draft/edgeguard-app/models/edgeguard_fp32.onnx')
s_int8 = ort.InferenceSession('draft/edgeguard-app/models/edgeguard_int8.onnx')
x = np.random.randn(100, 13).astype(np.float32)
p_fp32 = np.argmax(s_fp32.run(None, {s_fp32.get_inputs()[0].name: x})[0], axis=1)
p_int8 = np.argmax(s_int8.run(None, {s_int8.get_inputs()[0].name: x})[0], axis=1)
acc_agreement = np.mean(p_fp32 == p_int8) * 100
print(f'Prediction Agreement across 100 random samples: {acc_agreement:.1f}%')
assert acc_agreement >= 98.0, 'Agreement between models is below acceptable threshold!'
"
```

---

## 5. DANH MỤC KIỂM TRA (CHECKLIST)

- [ ] Viết lại script `scripts/measure_latency.py` (bản khung cũ đã bị xóa ở commit `9592154`), đo đạc độc lập cho cả FP32 và INT8.
- [ ] Chạy tối thiểu 1,000 vòng lặp đo đạc để loại bỏ biến thiên của hệ điều hành (Warm-up + Measurement).
- [ ] Đo đạc các thông số phân vị thời gian: Mean, Median, và P95 Latency.
- [ ] Đo đạc dung lượng bộ nhớ thực Resident RSS bằng module `psutil`.
- [ ] Xác minh 100% các tiêu chí đạt ngưỡng khắt khe của môn học CE340.
- [ ] Ghi nhận số liệu thực nghiệm vào báo cáo `empirical_benchmark_report.md`.
- [ ] Đánh giá FP32 và INT8 trên tập kiểm thử mở rộng (107,688 BENIGN, 922 PortScan), kèm khoảng tin cậy 95%.
- [ ] Báo cáo mốc so sánh đơn giản: cây quyết định sâu 3 (96.15%) và ngưỡng `fwd_pkt_len_mean ≤ 5.25` (91.6%).
- [ ] Kiểm thử ngoài miền bằng lưu lượng tự bắt qua `PacketSniffer` + `FlowExtractor`: duyệt web 30 - 60 phút và `nmap -sS`, `nmap -sT` từ máy ảo.
- [ ] Nếu kết quả ngoài miền kém: huấn luyện bổ sung trên dữ liệu do `FlowExtractor` sinh ra.

---

## 6. MA TRẬN TIÊU CHÍ NGHIỆM THU (ACCEPTANCE CRITERIA MATRIX)

| Chỉ số đánh giá | Baseline (FP32) | Optimized (INT8) | Ngưỡng cam kết CE340 | Đánh giá |
| :--- | :---: | :---: | :---: | :---: |
| **Kích thước trọng số** | **30,408 B** (7.602 tham số) | **7,868 B** | Giảm ≥ 3.0x | ✅ 3.86x (Phase 04) |
| **Kích thước file ONNX** | **31.66 KB** | **15.61 KB** | Không dùng làm tiêu chí nén | ✅ 2.03x (Phase 04) |
| **Recall / báo nhầm, tập CIC mở rộng** | **0.9870 / 1.03%** | **0.9870 / 1.03%** (Phase 04, dynamic, batch 1) | Báo cáo kèm khoảng tin cậy | 🔲 PENDING (còn khoảng tin cậy) |
| **Recall / báo nhầm, lưu lượng tự bắt** | Chưa đo | Đo lại | `nmap` được phát hiện, ≤ 1 cảnh báo nhầm/giờ | 🔲 PENDING |
| **Độ trễ suy luận trung bình** | < 2.0 ms | **< 2.0 ms** | **< 2.0 ms** | 🔲 PENDING |
| **Độ trễ phân vị P95** | < 3.0 ms | **< 3.0 ms** | **< 3.0 ms** | 🔲 PENDING |
| **Thông lượng xử lý (FPS)** | > 1,000 fps | **> 1,000 fps** | > 1,000 fps | 🔲 PENDING |
| **Mức tiêu thụ RAM RSS** | < 10.0 MB | **< 10.0 MB** | Tiêu thụ gọn nhẹ | 🔲 PENDING |
| **Suy giảm độ chính xác** | ≥ 98.0% | **≥ 97.5%** | **< 1.0%** | 🔲 PENDING |

---

## 7. BẰNG CHỨNG THỰC NGHIỆM (EVIDENCE SECTION)

Kịch bản & Tiêu chuẩn kiểm chứng thực nghiệm khi kích hoạt Phase 07 qua script `scripts/measure_latency.py`:
```text
TIÊU CHUẨN KIỂM ĐỊNH BENCHMARK THỰC NGHIỆM:
  1. Tự động khởi động đo đạc cả 2 chế độ: FP32 Baseline và INT8 Quantized.
  2. Thực hiện tối thiểu 100 vòng warm-up và 1,000 vòng đo lặp lại.
  3. Đo lường chính xác các mốc thời gian: Mean, Median, P95 Latency (đạt < 2.0 ms).
  4. Thu thập mức tiêu thụ bộ nhớ RAM thực tế qua psutil.Process().memory_info().rss.
  5. Xuất báo cáo đối chứng toàn diện ra empirical_benchmark_report.md.
```

---

## 8. TỔNG KẾT & GHI CHÚ CHUYỂN GIAO AGENT (PHASE SUMMARY & AGENT HANDOFF NOTES)

> 🔲 **KẾ HOẠCH BÀN GIAO (Sprint 3 - 26/11/2026 - 02/12/2026):**
> 1. **Mục tiêu phase:** Đo đạc thực nghiệm đối chứng toàn diện qua script `scripts/measure_latency.py`, lập bảng so sánh định lượng 4 chỉ số (Latency, RAM, CPU, Throughput) giữa Baseline FP32 và Optimized INT8.
> 2. **Chỉ dẫn cho Agent tiếp theo:** Kích hoạt Phase 07 sau khi hoàn thành Phase 06; hoàn tất benchmark thực nghiệm trước khi chuyển giao sang Phase 08 (Kiểm thử tự động).
