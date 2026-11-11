# EdgeGuard NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng

<p align="center">
  <img src="./docs/cover.png" alt="EdgeGuard NIDS Cover Banner" width="100%" style="border-radius: 8px;" />
</p>

<p align="center">
  <a href="https://www.uit.edu.vn/"><img src="https://img.shields.io/badge/UIT-CE340-blue.svg" alt="UIT CE340" /></a>
  <a href="https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS"><img src="https://img.shields.io/badge/GitHub-CE340--Team06--EdgeGuard--NIDS-181717.svg?logo=github" alt="GitHub Repo" /></a>
  <img src="https://img.shields.io/badge/Semester-HK5%20(2026--2027)-green.svg" alt="Semester" />
  <img src="https://img.shields.io/badge/Instructor-ThS.%20Phan%20%C4%90%C3%ACnh%20Duy-orange.svg" alt="Instructor" />
  <img src="https://img.shields.io/badge/Team-Thanh%20%26%20C%E1%BA%A9m-purple.svg" alt="Team" />
  <img src="https://img.shields.io/badge/Edge%20AI-ONNX%20INT8-success.svg" alt="Edge AI" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-lightgrey.svg" alt="License" /></a>
</p>

> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - Khoa Kỹ thuật Máy tính, UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Đề tài chính thức:** **EdgeGuard NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng (Wi-Fi Cafe Guard)**  
> **Sinh viên thực hiện:** Đặng Chí Thanh (`25730067`) & Bùi Thị Mỷ Cẩm (`25730013`) (Nhóm 6 - CE340.G12.LT.TTNT)  

---

## 👥 Bảng Phân Công Thành Viên Nhóm (Team Allocation - Nhóm 6)

| STT | Họ và Tên | MSSV | Email UIT | Vai trò chính trong dự án | Tỷ lệ đóng góp |
| :---: | :--- | :---: | :--- | :--- | :---: |
| 1 | **Đặng Chí Thanh** | `25730067` | `25730067@ms.uit.edu.vn` | **Architecture & Packet Sniffing Lead**: Thiết kế kiến trúc hệ thống, module bắt gói tin Scapy, ứng dụng Desktop khay hệ thống, tooling đo đạc & packaging | **50%** |
| 2 | **Bùi Thị Mỷ Cẩm** | `25730013` | `25730013@ms.uit.edu.vn` | **Edge AI & Optimization Lead**: Xử lý dữ liệu CIC-IDS2017, huấn luyện mô hình 1D-CNN, lượng tử hóa sau huấn luyện INT8, đánh giá suy giảm độ chính xác | **50%** |

---

## 🎯 Tổng Quan Dự Án & Tài Liệu Cốt Lõi (SSOT Documents)

Mọi đặc tả kỹ thuật, kế hoạch và giao kèo thiết kế được quản lý tập trung theo nguyên tắc Nguồn chân lý duy nhất (Single Source of Truth - "Point, do not paraphrase"):

* 📄 **Bản đề xuất đề tài:** [`docs/topic-proposal.md`](./docs/topic-proposal.md) - Thuyết minh chi tiết nộp Moodle Tuần 2-3 (ThS. Phan Đình Duy duyệt).
* 🏗️ **Kiến trúc hệ thống & Benchmark SSOT:** [`docs/edge-nids-architecture.md`](./docs/edge-nids-architecture.md) - Chi tiết kỹ thuật Scapy Sniffer, 15 đặc trưng mạng chuẩn hóa log1p, lượng tử hóa INT8 ONNX và [Ma trận đối chứng thực nghiệm (Empirical Benchmark Matrix)](./docs/edge-nids-architecture.md#3-tiêu-chuẩn-đối-chứng-thực-nghiệm).
* 🤝 **Giao kèo đầu ra & Ràng buộc thiết kế:** [`BRAINSTORM.md`](./BRAINSTORM.md) - Ràng buộc 100% On-Device CPU, Zero-Cloud, kịch bản thực nghiệm 0 VNĐ.
* 📅 **Nhật ký tiến độ nhóm:** [`docs/progress-log.md`](./docs/progress-log.md) - Biên bản họp hàng tuần và tiến trình thực thi 4 Sprint.

---

## 🗺️ Kế Hoạch & Tiến Độ 12 Phase (Plans & Progress)

Dự án được phân chia thành 12 phase nghiêm ngặt trải qua 4 Sprint:
* 📋 **Bản đồ lộ trình tổng thể:** [`plans/plan.md`](./plans/plan.md)
* 📝 **Kế hoạch chi tiết 12 phase:** [`plans/edgeguard-nids-full-submit/plan.md`](./plans/edgeguard-nids-full-submit/plan.md)
* 📅 **Tiến độ hiện tại:** Phase 00, 01, 02, 05 (`passed` ✅) | Phase 03 (`in-progress` 🟡) | Phase 04 (`ready` 🚀) | Phase 06-11 (`pending` 🔲)

```mermaid
gantt
    title LỘ TRÌNH 12 PHASE ĐỒ ÁN CE340 (EDGEGUARD NIDS)
    dateFormat  YYYY-MM-DD
    section Sprint 1: Setup & Data
    Phase 00 - Environment & Baseline Setup               :done, p0, 2026-10-21, 2026-10-28
    Phase 01 - Dataset Acquisition & Profiling            :done, p1, 2026-10-29, 2026-11-04
    section Sprint 2: Feature & Baseline Model
    Phase 02 - Feature Engineering & Pipeline             :done, p2, 2026-11-05, 2026-11-11
    Phase 03 - Baseline Model Training (FP32)             :active, p3, 2026-11-12, 2026-11-18
    section Sprint 3: INT8 & Live Capture
    Phase 04 - INT8 Quantization & ONNX Export            :p4, 2026-11-19, 2026-11-25
    Phase 05 - Scapy Sniffer & Engine (Hoàn thành sớm)    :done, p5, 2026-11-08, 2026-11-10
    Phase 06 - Desktop System Tray App                    :p6, 2026-11-26, 2026-12-02
    section Sprint 4: Verification & Report
    Phase 07 - Empirical Benchmarking & Ablation          :p7, 2026-12-03, 2026-12-06
    Phase 08 - Test Suite & 7-Layer Verification          :p8, 2026-12-07, 2026-12-09
    Phase 09 - Academic Report (Word UIT)                 :p9, 2026-12-03, 2026-12-09
    Phase 10 - Presentation Slides & Demo Video           :p10, 2026-12-10, 2026-12-14
    Phase 11 - Final Packaging & Submission Audit         :p11, 2026-12-14, 2026-12-16
```

---

## 📂 Cấu Trúc Dự Án (Repository Layout)

```
CE340-Team06-EdgeGuard-NIDS/
├── docs/                               # Tài liệu học vụ & kỹ thuật SSOT (Academic, Templates, Proposal, Arch, Log)
├── plans/                              # Kế hoạch triển khai 12 phase (plan.md & phase-00..11)
├── draft/                              # Không gian phát triển mã nguồn (Sandbox)
│   └── edgeguard-app/                  # [WORKFLOW CWD] Ứng dụng Desktop EdgeGuard NIDS
│       ├── src/                        # Capture (Scapy), Features (15 dims), Engine (ONNX), UI
│       ├── models/                     # Trọng số ONNX: edgeguard_fp32.onnx (35.66 KB, Phase 03) & INT8 (Phase 04)
│       ├── scripts/                    # Script huấn luyện 1D-CNN FP32 (train_baseline_fp32.py) & Ablation Study
│       ├── tests/                      # Automated test suite (pytest)
│       ├── main.py                     # Entry point khởi chạy ứng dụng
│       └── requirements.txt            # Thư viện phụ thuộc
├── scripts/                            # Scripts kiểm định và đo đạc thực nghiệm đối chứng
│   └── measure_latency.py              # Benchmark 4 chỉ số (FPS, Latency, RAM, CPU)
├── submit/                             # Gói nghiệm thu cuối kỳ (.zip) và hướng dẫn nộp
├── verify_final.py                     # Script kiểm định tự động 7 tầng của repo
├── build_submit_package.py             # Script đóng gói tự động chuẩn UIT
├── pytest.ini                          # Cấu hình test suite tự động
├── requirements.txt                    # Root dependencies manifest
├── AGENTS.md                           # Chỉ dẫn vận hành AI & quy tắc [WORKFLOW CWD]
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

### 4. Chạy Thử Ứng Dụng Desktop EdgeGuard (Chế Độ Mô Phỏng 0 VNĐ - Kế Hoạch Sprint 3)
```bash
# Lệnh chạy ứng dụng (sẽ sẵn sàng sau khi hoàn thiện Phase 06 trong Sprint 3)
cd draft/edgeguard-app
python3 main.py --mode int8 --simulate
```

### 5. Kiểm Định 7 Tầng Toàn Diện & Đóng Gói Nghiệm Thu
```bash
# Kiểm định toàn diện repo (7 tầng)
python3 verify_final.py

# Đóng gói file nộp bài chuẩn UIT
python3 build_submit_package.py
```

---

## 📦 Hướng Dẫn Nộp Bài (Submission Guidelines)

Gói nghiệm thu chính thức của nhóm được đóng gói tự động thành `submit/25730067_25730013.zip` tuân thủ cấu trúc 5 thành phần chuẩn đã duyệt:
* 📄 **`docs/`:** Biểu mẫu học vụ CITD (`CE340_De_cuong_chi_tiet.docx`, `CE340_Ke_hoach_thuc_hien.xlsx`, `CE340_Bao_cao_do_an.docx/.pdf`, `CE340_Slide_bao_cao.pptx/.pdf`) và tiến độ tuần trong `bao_cao_tuan/`.
* 💻 **`release/`:** Ứng dụng Desktop App GUI (`edgeguard-desktop-app.exe`) và hướng dẫn cài đặt (`Install_Guide.txt`).
* 🧠 **`code/`:** Mô hình AI tối ưu INT8 ONNX (`edgeguard_int8.onnx`), baseline FP32, mã nguồn thực thi `src/` và `requirements.txt`.
* 🎥 **`demo/`:** Liên kết video minh chứng thực nghiệm (`Link_video_demo.txt`).
* 📋 **`SUBMIT.md`:** Hồ sơ tổng quan nghiệm thu đề tài.

**Quy tắc Git Clean:** Thư mục `submit/` trên Git **CHỈ ĐƯỢC CHỨA DUY NHẤT** [`submit/README.md`](./submit/README.md). Tệp nén `.zip` được sinh on-demand qua `build_submit_package.py`, script chỉ copy tệp thật khi tồn tại, tuyệt đối không sinh file dummy/stub rác.

* 📋 **Quy cách nộp bài chi tiết:** [`submit/README.md`](./submit/README.md)
* 🚀 **Kế hoạch đóng gói chi tiết:** [Phase 11: Final Packaging & Submission Audit](./plans/edgeguard-nids-full-submit/phase-11-submit-packaging-and-audit.md)
* ⚡ **Lệnh thực thi đóng gói:** `python3 build_submit_package.py`

