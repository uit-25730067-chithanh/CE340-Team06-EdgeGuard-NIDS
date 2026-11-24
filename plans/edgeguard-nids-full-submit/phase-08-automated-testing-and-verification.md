---
phase: "08"
title: "Kiểm Thử Tự Động (Pytest) & Bộ Kiểm Định 7 Tầng Repo"
status: in-progress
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
| **Đặng Chí Thanh** (`25730067`) | Architecture Lead | - Hiện thực và tối ưu hóa công cụ kiểm định tĩnh 7 tầng `verify_final.py`.<br>- Xây dựng thuật toán quét liên kết nội bộ Markdown (Markdown Relative Link Audit) để phát hiện và ngăn chặn triệt để liên kết gãy (Broken 404 Links).<br>- Tích hợp Layer 7 (Milestone SSOT & Physical Artifact Grounding Gate) chống khai báo ảo tiến độ.<br>- Giám sát tính toàn vẹn của thư mục `submit/`, tự động dọn sạch tệp `.zip` tạm thời sau mỗi lần chạy kiểm tra.<br>- Lập trình 127 unit tests cho phân hệ kiến trúc, bắt gói tin, khay hệ thống, khả năng chịu tải dồn dập, thông báo đa nền tảng và CLI đóng gói. | 50% |
| **Bùi Thị Mỷ Cẩm** (`25730013`) | Edge AI Lead | - Xây dựng bộ kiểm thử đơn vị tự động với `pytest` cho phân hệ AI cốt lõi (54 tests): Kiểm toán dữ liệu, cấu hình môi trường, feature ablation, trích xuất 15 đặc trưng & chuẩn hóa log1p, nạp mô hình FP32/INT8, kiểm thử suy luận ONNX CPU.<br>- Đảm bảo kiểm thử mô hình AI thực thi nhanh chóng, triệt tiêu 100% warnings và sẵn sàng tích hợp tập kiểm thử mở rộng 108k luồng CIC-IDS2017 (Phase 07). | 50% |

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

### A. Phân hệ Hạ tầng Kiểm định 7 Tầng & Architecture Test Suite (Đặng Chí Thanh - 50% - PR #33)
- [x] Cấu hình file `pytest.ini` định tuyến chính xác vào `draft/edgeguard-app/tests` và triệt tiêu 100% deprecation warnings.
- [x] Lập trình 127 unit tests chuyên trách kiến trúc, hệ thống, thông báo, đóng gói, bắt gói tin, khay hệ thống và khả năng chịu tải dồn dập (100% passed).
- [x] Hiện thực và tối ưu hóa bộ công cụ kiểm định tĩnh 7 tầng `verify_final.py` (Layer 1 - Layer 7: Cấu trúc, Tệp bắt buộc, Metadata nhóm, Relative Links, Pytest, Packaging ZIP, Milestone Grounding).
- [x] Xây dựng thuật toán quét liên kết tương đối Markdown (Markdown Relative Link Audit), loại bỏ triệt để 404 broken links.
- [x] Tích hợp Layer 7 đối soát trạng thái Gantt trong `README.md` với tiến độ SSOT `plan.md` và tệp vật lý trên đĩa.
- [x] Xây dựng các bộ kiểm thử độc lập: `test_notification.py` (8 tests) và `test_packaging_cli.py` (3 tests) kiểm toán an toàn đa nền tảng và tệp nhị phân trong `.gitignore`.
- [x] Chạy `verify_final.py` đạt 100% Passed ở toàn bộ 7 tầng kiểm định.

### B. Phân hệ Kiểm thử Mô hình AI & Tối ưu hóa Biên (Bùi Thị Mỷ Cẩm - 50% - Đang thực hiện 🟡)
- [x] Lập trình 54 unit tests kiểm toán dữ liệu, môi trường, đặc trưng, baseline 1D-CNN và lượng tử hóa INT8 (`test_dataset_integrity.py`, `test_environment.py`, `test_feature_ablation.py`, `test_feature_extraction.py`, `test_train_baseline.py`, `test_inference.py`, `test_quantization.py`, `test_quantization_pipeline.py`).
- [ ] Tích hợp kiểm thử đánh giá mở rộng trên toàn bộ 108,610 luồng CIC-IDS2017 và kiểm toán khoảng tin cậy Wilson 95% (đồng bộ nghiệm thu cùng Phase 07).
- [ ] Thẩm định và ký duyệt nghiệm thu chính thức toàn bộ test suite trước khi đóng Phase 08.

---

## 6. MA TRẬN TIÊU CHÍ NGHIỆM THU (ACCEPTANCE CRITERIA MATRIX)

| Tầng kiểm định | Nội dung kiểm tra | Tiêu chuẩn chấp thuận | Đánh giá |
| :--- | :--- | :---: | :---: |
| **Layer 1: Directory Structure** | 13 thư mục kiến trúc | 100% tồn tại | ✅ PASSED |
| **Layer 2: Required Files** | 45 tệp tài liệu, code, model, demo, benchmark | 100% tồn tại | ✅ PASSED |
| **Layer 3: Student IDs & Team** | MSSV 25730067, 25730013, GV Duy | Xuất hiện trên 6 tệp chính | ✅ PASSED |
| **Layer 4: Markdown Links** | Liên kết nội bộ tương đối | 0 broken link (404) | ✅ PASSED |
| **Layer 5: Test Suite (Pytest)** | Unit tests tự động | 181 passed, 1 skipped (0 warnings), exit code 0 | ✅ PASSED (Phân hệ Thanh & Cẩm) |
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

> 🟡 **TIẾN TRÌNH PHASE 08 (IN-PROGRESS):**
> 1. **Phân hệ Đặng Chí Thanh (50%):** Đã hoàn tất 100% hạ tầng kiểm định 7 tầng `verify_final.py`, 127 tests kiến trúc/hệ thống, triệt tiêu toàn bộ warnings, và kiểm thử độc lập cho thông báo đa nền tảng và CLI đóng gói.
> 2. **Phân hệ Bùi Thị Mỷ Cẩm (50%):** Đã hoàn thành 54 tests AI cốt lõi (100% pass, 0 warnings); tiếp tục hoàn thiện kiểm thử đánh giá mở rộng đồng bộ với Phase 07. Phase 08 sẽ được nghiệm thu đóng chính thức khi cả hai phân hệ hoàn tất.
