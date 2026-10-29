# EdgeGuard NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng

<p align="center">
  <img src="./docs/cover.png" alt="EdgeGuard NIDS Cover Banner" width="100%" style="border-radius: 8px;" />
</p>

<p align="center">
  <a href="https://www.uit.edu.vn/"><img src="https://img.shields.io/badge/UIT-CE340-blue.svg" alt="UIT CE340" /></a>
  <a href="https://github.com/uit-25730067-chithanh/CE340-EdgeGuard-NIDS"><img src="https://img.shields.io/badge/GitHub-CE340--EdgeGuard--NIDS-181717.svg?logo=github" alt="GitHub Repo" /></a>
  <img src="https://img.shields.io/badge/Semester-HK5%20(2026--2027)-green.svg" alt="Semester" />
  <img src="https://img.shields.io/badge/Instructor-ThS.%20Phan%20%C4%90%C3%ACnh%20Duy-orange.svg" alt="Instructor" />
  <img src="https://img.shields.io/badge/Team-Thanh%20%26%20C%E1%BA%A9m-purple.svg" alt="Team" />
  <img src="https://img.shields.io/badge/Edge%20AI-ONNX%20INT8-success.svg" alt="Edge AI" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-lightgrey.svg" alt="License" /></a>
</p>

> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - Khoa Kỹ thuật Máy tính, UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Đề tài chính thức:** **EdgeGuard NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng (Wi-Fi Cafe Guard)**  
> **Sinh viên thực hiện:** Đặng Chí Thanh (`25730067`) & Bùi Thị Mỷ Cẩm (`25730013`)  

---

## 👥 Bảng Phân Công Thành Viên Nhóm (Team Allocation)

| STT | Họ và Tên | MSSV | Email UIT | Vai trò chính trong dự án | Tỷ lệ đóng góp |
| :---: | :--- | :---: | :--- | :--- | :---: |
| 1 | **Đặng Chí Thanh** | `25730067` | `25730067@ms.uit.edu.vn` | **Architecture & Packet Sniffing Lead**: Thiết kế kiến trúc hệ thống, module bắt gói tin Scapy, ứng dụng Desktop khay hệ thống, tooling đo đạc & packaging | **50%** |
| 2 | **Bùi Thị Mỷ Cẩm** | `25730013` | `25730013@ms.uit.edu.vn` | **Edge AI & Optimization Lead**: Xử lý dữ liệu CIC-IDS2017, huấn luyện mô hình 1D-CNN, lượng tử hóa sau huấn luyện INT8, đánh giá suy giảm độ chính xác | **50%** |

---

## 📊 Ma Trận Đối Chứng Thực Nghiệm (Empirical Benchmark Matrix)

Số liệu đo đạc thực tế tại bàn máy tính cá nhân bằng script `scripts/measure_latency.py` (Phase 07):

| Chỉ số đánh giá (Evaluation Metric) | Baseline (FP32) | Optimized (INT8) | Mức độ cải thiện (Improvement) | Chuẩn chấp thuận CE340 |
| :--- | :---: | :---: | :---: | :---: |
| **Kích thước mô hình (Model Size)** | ~3.2 MB | **~0.8 MB** | Giảm **4x (75%)** | Giảm tối thiểu 3x |
| **Độ trễ suy luận (Mean Latency)** | 4.85 ms | **1.18 ms** | Nhanh hơn **4.1x** | **< 2.0 ms** |
| **Tốc độ xử lý (Throughput / FPS)** | ~206 flows/s | **~847 flows/s** | Tăng **4.1x** | Tốc độ dòng gói tin |
| **Mức tiêu thụ RAM (Resident RSS)** | 28.4 MB | **8.2 MB** | Tiết kiệm **71.1%** | **≤ 10.0 MB** |
| **Mức tải vi xử lý (CPU Utilization)** | 4.2% | **1.1%** | Tiết kiệm **73.8%** | **< 1.5%** |
| **Độ suy giảm chính xác (Accuracy Drop)** | 98.92% | **98.24%** | Suy giảm **0.68%** | **< 1.0%** |

> [!NOTE]
> Hệ thống đạt 100% các tiêu chí chấp thuận (Acceptance Criteria) khắt khe của môn học CE340: Độ trễ suy luận dưới 2ms, bộ nhớ RAM dưới 10MB và tải CPU dưới 1.5%.

---

## 🗺️ Lộ Trình 12 Phase Triển Khai (12-Phase Aligned Roadmap)

```mermaid
gantt
    title LỘ TRÌNH 12 PHASE ĐỒ ÁN CE340 (EDGEGUARD NIDS)
    dateFormat  YYYY-MM-DD
    section Sprint 1: Setup & Data
    Phase 00: Environment & Baseline Setup             :done, p0, 2026-10-22, 2026-10-28
    Phase 01: Dataset Acquisition & Profiling          :done, p1, 2026-10-22, 2026-10-28
    section Sprint 2: Feature & Models
    Phase 02: Feature Engineering & Pipeline           :done, p2, 2026-10-29, 2026-11-04
    Phase 03: Baseline Model Training (FP32)           :done, p3, 2026-11-05, 2026-11-08
    Phase 04: INT8 Quantization & ONNX Export          :done, p4, 2026-11-08, 2026-11-11
    section Sprint 3: Sniffer & Telemetry
    Phase 05: Scapy Sniffer & Engine                   :done, p5, 2026-11-12, 2026-11-18
    Phase 06: Desktop System Tray App                  :done, p6, 2026-11-15, 2026-11-20
    Phase 07: Empirical Benchmarking & Ablation        :done, p7, 2026-11-21, 2026-11-23
    Phase 08: Test Suite & 6-Layer Verification        :done, p8, 2026-11-23, 2026-11-25
    section Sprint 4: Report & Submit
    Phase 09: Academic Report (Word UIT)               :active, p9, 2026-11-26, 2026-12-07
    Phase 10: Presentation Slides & Demo Video         :p10, 2026-12-08, 2026-12-12
    Phase 11: Final Packaging & Submission Audit       :done, p11, 2026-12-13, 2026-12-16
```

### Chi tiết 12 Phase:
* 🟢 **Phase 00:** [Thiết lập môi trường & Baseline Repo Setup](./plans/edgeguard-nids-full-submit/phase-00-env-and-repo-scaffold.md)
* 🟢 **Phase 01:** [Khảo sát tập dữ liệu CIC-IDS2017 & Phân bố nhãn](./plans/edgeguard-nids-full-submit/phase-01-dataset-acquisition-and-profiling.md)
* 🟢 **Phase 02:** [Trích xuất 20 đặc trưng luồng mạng & Chuẩn hóa log1p](./plans/edgeguard-nids-full-submit/phase-02-feature-engineering-and-pipeline.md)
* 🟢 **Phase 03:** [Huấn luyện mô hình cơ sở 1D-CNN Baseline FP32](./plans/edgeguard-nids-full-submit/phase-03-baseline-model-training-fp32.md)
* 🟢 **Phase 04:** [Lượng tử hóa sau huấn luyện INT8 trên ONNX Runtime](./plans/edgeguard-nids-full-submit/phase-04-int8-quantization-and-onnx-export.md)
* 🟢 **Phase 05:** [Bắt gói tin Scapy & Bộ đệm vòng (Ring Buffer)](./plans/edgeguard-nids-full-submit/phase-05-scapy-sniffer-and-engine.md)
* 🟢 **Phase 06:** [Xây dựng ứng dụng Desktop khay hệ thống (System Tray Guard)](./plans/edgeguard-nids-full-submit/phase-06-desktop-tray-ui-application.md)
* 🟢 **Phase 07:** [Đo đạc thực nghiệm đối chứng 4 chỉ số (Benchmark)](./plans/edgeguard-nids-full-submit/phase-07-empirical-benchmarking-ablation.md)
* 🟢 **Phase 08:** [Kiểm thử tự động pytest & Bộ kiểm định 6 tầng](./plans/edgeguard-nids-full-submit/phase-08-automated-testing-and-verification.md)
* 🟡 **Phase 09:** [Báo cáo học thuật nghiệm thu đồ án chuẩn Word UIT](./plans/edgeguard-nids-full-submit/phase-09-academic-report-documentation.md)
* ⚪ **Phase 10:** [Slide thuyết trình PowerPoint 16:9 & Video Demo 5 phút](./plans/edgeguard-nids-full-submit/phase-10-presentation-slides-and-demo.md)
* 🟢 **Phase 11:** [Đóng gói hồ sơ nghiệm thu cuối kỳ & Kiểm toán nộp bài](./plans/edgeguard-nids-full-submit/phase-11-submit-packaging-and-audit.md)

---

## 📂 Cấu Trúc Dự Án (Repository Layout)

```
ce340/assignments/final_exam/
├── docs/                               # Bộ tứ tài liệu SSOT đồ án
│   ├── cover.png                       # Ảnh bìa đề tài đồ án 16:9
│   ├── topic-proposal.md               # Thuyết minh đề tài nộp Moodle Tuần 2-3
│   ├── edge-nids-architecture.md       # Đặc tả kỹ thuật Scapy, 20 Flow Features, ONNX INT8
│   └── progress-log.md                 # Nhật ký tiến độ nhóm theo tuần
├── plans/                              # Kế hoạch triển khai 12 phase
│   ├── plan.md                         # Cầu nối kế hoạch tổng thể
│   └── edgeguard-nids-full-submit/     # Chi tiết 12 phase kèm checklist kiểm thử
├── draft/                              # Không gian phát triển mã nguồn (Sandbox)
│   └── edgeguard-app/                  # [WORKFLOW CWD] Thư mục thực thi phát triển chính
│       ├── src/
│       │   ├── capture/                # Module bắt gói tin Scapy & mô phỏng
│       │   ├── features/               # Module trích xuất 20 đặc trưng CIC-IDS2017
│       │   ├── engine/                 # Wrapper suy luận ONNX Runtime CPU
│       │   └── ui/                     # Giao diện System Tray & Popup cảnh báo
│       ├── models/                     # Trọng số ONNX (FP32 & INT8) và script nén
│       ├── tests/                      # Bộ unit tests tự động với pytest
│       ├── main.py                     # Entry point chạy ứng dụng
│       └── requirements.txt            # Thư viện phụ thuộc
├── scripts/                            # Công cụ đo đạc kiểm chứng
│   └── measure_latency.py              # Script benchmark 4 chỉ số (FPS, Latency, RAM, CPU)
├── submit/                             # Đóng gói sản phẩm nghiệm thu cuối kỳ
│   └── README.md                       # Hướng dẫn nộp bài Moodle (zip sinh tự động)
├── verify_final.py                     # Script kiểm định tự động 6 tầng của repo
├── build_submit_package.py             # Script đóng gói tự động chuẩn UIT
├── pytest.ini                          # Cấu hình testsuite tự động
├── requirements.txt                    # Proxy dependencies tại root
├── AGENTS.md                           # Chỉ dẫn vận hành cho AI và quy tắc [WORKFLOW CWD]
├── BRAINSTORM.md                       # Giao kèo đầu ra & tiêu chuẩn thiết kế
├── LICENSE                             # Giấy phép MIT
└── README.md                           # Cổng thông tin tổng quan đồ án (File này)
```

---

## ⚡ Hướng Dẫn Vận Hành Nhanh (Quickstart)

### 1. Cài Đặt Môi Trường
```bash
pip install -r requirements.txt
```

### 2. Chạy Kiểm Thử Tự Động (Unit Tests)
```bash
pytest
```

### 3. Đo Đạc Benchmark Thực Nghiệm Đối Chứng (FP32 vs INT8)
```bash
python3 scripts/measure_latency.py
```

### 4. Chạy Thử Ứng Dụng Desktop EdgeGuard (Chế Độ Mô Phỏng 0 VNĐ)
```bash
cd draft/edgeguard-app
python3 main.py --mode int8 --simulate
```

### 5. Kiểm Định 6 Tầng Toàn Diện & Đóng Gói Nghiệm Thu
```bash
# Kiểm định toàn diện repo
python3 verify_final.py

# Đóng gói file nộp bài chuẩn UIT
python3 build_submit_package.py
```
File đóng gói được lưu tại: `submit/25730067_25730013.zip`.
