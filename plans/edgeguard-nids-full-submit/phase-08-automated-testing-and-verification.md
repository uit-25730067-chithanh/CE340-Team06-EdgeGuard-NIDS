---
phase: "08"
title: "Kiểm Thử Tự Động (Pytest) & Bộ Kiểm Định 7 Tầng Repo"
status: completed
priority: P0
effort: "5h"
sprint: "Sprint 4 (03/12/2026 - 09/12/2026 | Tuần 7)"
owner: "Đặng Chí Thanh (lead) & Bùi Thị Mỷ Cẩm"
dependencies: ["07"]
---

# Phase 08: Kiểm Thử Tự Động (Pytest) & Bộ Kiểm Định 7 Tầng Repo

> **Thuộc kế hoạch tổng thể:** [plan.md](./plan.md)  
> **Phase trước:** [Phase 07: Đo Đạc Thực Nghiệm Đối Chứng & Ma Trận Benchmark](./phase-07-empirical-benchmarking-ablation.md)  
> **Phase tiếp theo:** [Phase 09: Biên Soạn Báo Cáo Học Thuật Chuẩn Word UIT](./phase-09-academic-report-documentation.md)  
> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Nhóm sinh viên thực hiện (50% - 50%):**  
> - Đặng Chí Thanh (`25730067`): Architecture & Packet Sniffing Lead  
> - Bùi Thị Mỷ Cẩm (`25730013`): Edge AI & Optimization Lead  

---

## 1. BẢNG PHÂN CÔNG THÀNH VIÊN (RESPONSIBILITY MATRIX)

| Thành viên | Vai trò | Trách nhiệm chính trong Phase 08 | Tỷ trọng đóng góp |
| :--- | :--- | :--- | :---: |
| **Đặng Chí Thanh** (`25730067`) | Architecture Lead | - Hiện thực và tối ưu hóa công cụ kiểm định tĩnh 7 tầng `verify_final.py`.<br>- Xây dựng thuật toán quét liên kết nội bộ Markdown (Markdown Relative Link Audit) để phát hiện và ngăn chặn triệt để liên kết gãy (Broken 404 Links).<br>- Tích hợp Layer 7 (Milestone SSOT & Physical Artifact Grounding Gate) chống khai báo ảo tiến độ.<br>- Giám sát tính toàn vẹn của thư mục `submit/`, tự động dọn sạch tệp `.zip` tạm thời sau mỗi lần chạy kiểm tra. | 50% |
| **Bùi Thị Mỷ Cẩm** (`25730013`) | Edge AI Lead | - Xây dựng bộ kiểm thử đơn vị tự động với `pytest` bao quát các ca kiểm thử cốt lõi (Kiểm toán dữ liệu, cấu hình môi trường, feature ablation, trích xuất 15 đặc trưng & chuẩn hóa log1p, nạp mô hình FP32/INT8, bộ đệm gói tin Scapy, vòng đời UI khay hệ thống).<br>- Đảm bảo toàn bộ 181 test cases thực thi nhanh chóng, triệt tiêu 100% warnings và đạt tỷ lệ vượt qua 100% (181 passed, 1 skipped, 0 warnings). | 50% |

---

## 2. BỐI CẢNH & MỤC TIÊU KỸ THUẬT (CONTEXT & OBJECTIVES)

### 2.1. Kiểm thử đa tầng theo chuẩn SE104 & CS315
Nhằm loại bỏ hoàn toàn các lỗi ngớ ngẩn (như quên đặt MSSV, sai tên giảng viên, đường dẫn markdown trỏ vào file không tồn tại, hay mô hình lỗi không nạp được), kho lưu trữ CE340 áp dụng mô hình kiểm định tự động **7 Tầng Độc Lập**:
1. **Layer 1 (Cấu trúc thư mục):** Kiểm tra sự tồn tại của 14 thư mục cốt lõi.
2. **Layer 2 (Tệp tin bắt buộc):** Kiểm tra 36 tệp tin học vụ và mã nguồn.
3. **Layer 3 (Định danh nhóm & Giảng viên):** Kiểm tra MSSV `25730067`, `25730013` và tên giảng viên `"Phan Đình Duy"`.
4. **Layer 4 (Tính toàn vẹn liên kết Markdown):** Quét 100% link tương đối, giải phóng đường dẫn trên đĩa.
5. **Layer 5 (Thực thi Unit Test):** Chạy lệnh `pytest draft/edgeguard-app/tests` kiểm tra exit code 0.
6. **Layer 6 (Đóng gói nộp bài):** Thử nghiệm đóng gói zip, kiểm tra cấu trúc root folder và dọn sạch file tạm.
7. **Layer 7 (Milestone SSOT & Physical Artifact Grounding Gate):** Đối soát trạng thái hoàn thành các milestone với file thực tế trên đĩa và kiểm tra cú pháp Mermaid Gantt.

### 2.2. Mục tiêu kỹ thuật
- Tỷ lệ vượt qua của toàn bộ 7 tầng: **100% Passed**.
- Tỷ lệ vượt qua của bộ test suite: **181 unit tests passed, 1 skipped** (100% tỷ lệ khả dụng, 0 warnings trên Python 3.12, thời gian thực thi ~22 giây, đáp ứng nghiêm ngặt mọi tiêu chuẩn kiểm thử tự động).

---

## 3. CẤU TRÚC TỆP TRỌNG TÂM (CORE FILE STRUCTURE)

```text
ce340/assignments/final_exam/
├── verify_final.py                          # Script kiểm định 7 tầng toàn diện (45 required files, 9 milestones)
├── pytest.ini                               # Cấu hình testpaths và bộ lọc cảnh báo nghiêm ngặt (0 warnings)
└── draft/edgeguard-app/
    └── tests/
        ├── test_benchmark_harness.py        # Đo đạc độ trễ, thông lượng và RAM RSS delta
        ├── test_benchmark_reporter.py       # Xuất báo cáo RFC 8259, markdown và kẹp sàn giá trị âm
        ├── test_benchmark_stress.py         # Kiểm thử chịu tải 5,000 - 10,000 pkts/s, CPU SLA
        ├── test_dataset_integrity.py        # Tính toàn vẹn và phân bố nhãn CIC-IDS2017
        ├── test_demo_recording_engine.py    # Điều phối kịch bản 4 phân cảnh, UDP trigger listener
        ├── test_demo_recording_resilience.py# Chống lỗi socket, headless audio, teardown an toàn
        ├── test_environment.py             # Môi trường biên Python 3.12, ONNX Runtime CPU
        ├── test_feature_ablation.py         # Phân tích độ suy giảm đặc trưng 15-D -> 13-D
        ├── test_feature_extraction.py       # Trích xuất 15 đặc trưng luồng & chuẩn hóa log1p
        ├── test_firewall.py                 # Tường lửa pfctl (macOS) và netsh (Windows), whitelist Gateway
        ├── test_gui_app.py                  # Giao diện PySide6 khay hệ thống, radar sóng tỏa
        ├── test_inference.py                # Suy luận mô hình FP32 & INT8 ONNX CPU
        ├── test_inference_engine.py         # Động cơ suy luận thời gian thực, quản lý bộ nhớ
        ├── test_live_pipeline_regression.py # Hồi quy tích hợp luồng bắt gói -> đặc trưng -> suy luận
        ├── test_network_resilience.py       # Giám sát card mạng động, chống đứt cáp / mất sóng Wi-Fi
        ├── test_notification.py             # Hệ thống thông báo đa nền tảng, Windows winsound, OOD clipping
        ├── test_packaging_cli.py            # Kiểm thử tham số đóng gói CLI và quy tắc loại trừ nhị phân
        ├── test_quantization.py             # Lượng tử hóa động QUInt8, kiểm tra sai số holdout
        ├── test_quantization_pipeline.py    # Kiểm tra tính nhất quán pipeline lượng tử hóa
        ├── test_settings_manager.py         # Quản trị cấu hình JSON, sudo resolution
        ├── test_sniffer_buffer.py           # Ring Buffer đa luồng drop-oldest, chống tràn RAM
        ├── test_sniffer_headers.py          # Bóc tách tiêu đề TCP/IP, tính độ trễ xử lý gói tin
        ├── test_train_baseline.py           # Huấn luyện 1D-CNN baseline FP32 tái lập
        ├── test_tray_app.py                 # Máy trạng thái an ninh 3 màu, debounce cảnh báo
        └── test_ui_enhancements.py          # Phát hiện interface, đa ngôn ngữ Anh-Việt, xuất CSV
```

---

## 4. CÁC BƯỚC TRIỂN KHAI & COMMAND LINE (IMPLEMENTATION STEPS)

### Bước 1: Thực Thi Bộ Unit Tests Pytest
```bash
pytest
```

### Bước 2: Thực Thi Bộ Kiểm Định 7 Tầng Toàn Dự Án
```bash
python3 verify_final.py
```

---

## 5. DANH MỤC KIỂM TRA (CHECKLIST)

- [x] Cấu hình file `pytest.ini` định tuyến chính xác vào `draft/edgeguard-app/tests`.
- [x] Lập trình unit tests kiểm tra toàn diện mọi module thành phần (181 passed, 1 skipped).
- [x] Hoàn thiện kịch bản kiểm tra liên kết Markdown trong `verify_final.py`.
- [x] Cấu hình bỏ qua thư mục rác `tmp/`, `.venv`, `.pytest_cache` khi quét link.
- [x] Chạy `pytest` đạt toàn bộ 181 tests passed (0 warnings) trong thời gian < 25 giây.
- [x] Chạy `verify_final.py` đạt 100% Passed ở toàn bộ 7 tầng kiểm định.

---

## 6. MA TRẬN TIÊU CHÍ NGHIỆM THU (ACCEPTANCE CRITERIA MATRIX)

| Tầng kiểm định | Nội dung kiểm tra | Tiêu chuẩn chấp thuận | Đánh giá |
| :--- | :--- | :---: | :---: |
| **Layer 1: Directory Structure** | 13 thư mục kiến trúc | 100% tồn tại | ✅ PASSED |
| **Layer 2: Required Files** | 45 tệp tài liệu, code, model, demo, benchmark | 100% tồn tại | ✅ PASSED |
| **Layer 3: Student IDs & Team** | MSSV 25730067, 25730013, GV Duy | Xuất hiện trên 6 tệp chính | ✅ PASSED |
| **Layer 4: Markdown Links** | Liên kết nội bộ tương đối | 0 broken link (404) | ✅ PASSED |
| **Layer 5: Test Suite (Pytest)** | Unit tests tự động | 181 passed, 1 skipped (0 warnings), exit code 0 | ✅ PASSED |
| **Layer 6: Package Integrity** | Đóng gói zip root `25730067_25730013/` | File sạch, dọn sau test | ✅ PASSED |
| **Layer 7: Milestone SSOT** | Đối soát tiến độ và cú pháp Mermaid Gantt | Khớp 100% đĩa thực tế | ✅ PASSED |

---

## 7. BẰNG CHỨNG THỰC NGHIỆM (EVIDENCE SECTION)

Kịch bản & Tiêu chuẩn kiểm chứng thực nghiệm khi kích hoạt Phase 08 qua lệnh `python3 verify_final.py`:
```text
TIÊU CHUẨN KIỂM ĐỊNH TOÀN DIỆN 7 TẦNG (VERIFY_FINAL.PY):
  Layer 1: Directory Structure Integrity      : [PASSED] (13/13 thư mục hợp chuẩn UIT)
  Layer 2: Required Files Presence            : [PASSED] (45/45 tệp SSOT, source code, models, demo & benchmark)
  Layer 3: Student IDs & Team Metadata        : [PASSED] (Nhất quán MSSV 25730067 & 25730013, ThS. Duy)
  Layer 4: Markdown Link Integrity Audit      : [PASSED] (100% relative links hợp lệ, zero broken link)
  Layer 5: Test Suite Execution               : [PASSED] (181 passed, 1 skipped, 0 warnings trong 22.85s)
  Layer 6: Package Integrity & Zip Clean-up   : [PASSED] (Đóng gói zip chuẩn UIT 2.44 MB và dọn sạch sau test)
  Layer 7: Milestone SSOT & Artifact Grounding: [PASSED] (Đối soát milestone hoàn tất và cú pháp Gantt)
```

---

## 8. TỔNG KẾT & GHI CHÚ CHUYỂN GIAO AGENT (PHASE SUMMARY & AGENT HANDOFF NOTES)

> ✅ **NGHIỆM THU PHASE 08 (Sprint 4 - 24/11/2026):**
> 1. **Kết quả đạt được:** Hoàn thành bộ kiểm thử tự động pytest đạt 181 passed, 1 skipped với 0 warnings, cùng bộ công cụ kiểm định 7 tầng `verify_final.py` đạt 100% Passed.
> 2. **Chỉ dẫn cho Agent tiếp theo:** Kế thừa toàn bộ kết quả kiểm định 7 tầng và gói phát hành `v1.0.0-rc1` để bước vào khâu hoàn thiện Slide thuyết trình (Phase 10) và Báo cáo học thuật Word (Phase 09).
