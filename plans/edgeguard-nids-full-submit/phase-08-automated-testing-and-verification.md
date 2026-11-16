---
phase: "08"
title: "Kiểm Thử Tự Động (Pytest) & Bộ Kiểm Định 7 Tầng Repo"
status: not-started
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
| **Bùi Thị Mỷ Cẩm** (`25730013`) | Edge AI Lead | - Xây dựng bộ kiểm thử đơn vị tự động với `pytest` bao quát các ca kiểm thử cốt lõi (Kiểm toán dữ liệu, cấu hình môi trường, feature ablation, trích xuất 15 đặc trưng & chuẩn hóa log1p, nạp mô hình FP32/INT8, bộ đệm gói tin Scapy, vòng đời UI khay hệ thống).<br>- Đảm bảo toàn bộ test case thực thi nhanh chóng và đạt tỷ lệ vượt qua 100% (29/29 passed). | 50% |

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
- Tỷ lệ vượt qua của bộ test suite: **≥ 45 unit tests passed** (đã đạt 71/71 tính đến Phase 04 (INT8 dynamic) và bản sửa `normalize_vector`; một số lần chạy toàn suite còn `ConvergenceWarning` chập chờn từ `test_feature_ablation.py`, cần xử lý để đạt 0 warnings).

---

## 3. CẤU TRÚC TỆP TRỌNG TÂM (CORE FILE STRUCTURE)

```text
ce340/assignments/final_exam/
├── verify_final.py                     # Script kiểm định 7 tầng toàn diện
├── pytest.ini                          # Cấu hình testpaths trỏ vào tests
└── draft/edgeguard-app/
    └── tests/
        ├── __init__.py
        ├── test_feature_extraction.py  # Test trích xuất 15 đặc trưng & log1p
        ├── test_inference.py           # Test suy luận ONNX FP32 & INT8
        ├── test_quantization.py        # Test sai số lượng tử hóa
        ├── test_sniffer.py             # Test Ring Buffer & phát sinh mô phỏng
        └── test_tray_app.py            # Test máy trạng thái giao diện UI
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

- [ ] Cấu hình file `pytest.ini` định tuyến chính xác vào `draft/edgeguard-app/tests`.
- [ ] Lập trình unit tests kiểm tra toàn diện mọi module thành phần.
- [ ] Hoàn thiện kịch bản kiểm tra liên kết Markdown trong `verify_final.py`.
- [ ] Cấu hình bỏ qua thư mục rác `tmp/`, `.venv`, `.pytest_cache` khi quét link.
- [ ] Chạy `pytest` đạt toàn bộ ≥ 45 tests passed (0 warnings) trong thời gian < 15 giây.
- [ ] Chạy `verify_final.py` đạt 100% Passed ở toàn bộ 7 tầng kiểm định.

---

## 6. MA TRẬN TIÊU CHÍ NGHIỆM THU (ACCEPTANCE CRITERIA MATRIX)

| Tầng kiểm định | Nội dung kiểm tra | Tiêu chuẩn chấp thuận | Đánh giá |
| :--- | :--- | :---: | :---: |
| **Layer 1: Directory Structure** | 14 thư mục kiến trúc | 100% tồn tại | 🔲 PENDING |
| **Layer 2: Required Files** | 36 tệp tài liệu, code, model | 100% tồn tại | 🔲 PENDING |
| **Layer 3: Student IDs & Team** | MSSV 25730067, 25730013, GV Duy | Xuất hiện trên 6 tệp chính | 🔲 PENDING |
| **Layer 4: Markdown Links** | Liên kết nội bộ tương đối | 0 broken link (404) | 🔲 PENDING |
| **Layer 5: Test Suite (Pytest)** | Unit tests tự động | ≥ 45 passed (0 warnings), exit code 0 | 🔲 PENDING |
| **Layer 6: Package Integrity** | Đóng gói zip root `25730067_25730013/` | File sạch, dọn sau test | 🔲 PENDING |
| **Layer 7: Milestone SSOT** | Đối soát tiến độ và cú pháp Mermaid Gantt | Khớp 100% đĩa thực tế | 🔲 PENDING |

---

## 7. BẰNG CHỨNG THỰC NGHIỆM (EVIDENCE SECTION)

Kịch bản & Tiêu chuẩn kiểm chứng thực nghiệm khi kích hoạt Phase 08 qua lệnh `python3 verify_final.py`:
```text
TIÊU CHUẨN KIỂM ĐỊNH TOÀN DIỆN 7 TẦNG (VERIFY_FINAL.PY):
  Layer 1: Directory Structure Integrity      : Cấu trúc 14 thư mục hợp chuẩn UIT.
  Layer 2: Required Files Presence            : Đầy đủ tài liệu SSOT, source code, models.
  Layer 3: Student IDs & Team Metadata        : Nhất quán MSSV 25730067 & 25730013.
  Layer 4: Markdown Link Integrity Audit      : 100% relative links hợp lệ (zero 404).
  Layer 5: Test Suite Execution               : pytest đạt >= 45 tests passed (0 warnings).
  Layer 6: Package Integrity & Zip Clean-up   : Đóng gói giả định và dọn sạch sau test.
  Layer 7: Milestone SSOT & Artifact Grounding: Đối soát milestone hoàn tất và cú pháp Gantt.
```

---

## 8. TỔNG KẾT & GHI CHÚ CHUYỂN GIAO AGENT (PHASE SUMMARY & AGENT HANDOFF NOTES)

> 🔲 **KẾ HOẠCH BÀN GIAO (Sprint 3 - 26/11/2026 - 02/12/2026):**
> 1. **Mục tiêu phase:** Thiết lập bộ kiểm thử tự động pytest và bộ công cụ kiểm định 7 tầng `verify_final.py` đảm bảo không có broken link và mã nguồn chạy ổn định.
> 2. **Chỉ dẫn cho Agent tiếp theo:** Kích hoạt Phase 08 sau khi Phase 07 đo đạc benchmark hoàn tất; kiểm định 7 tầng đạt 100% trước khi chuyển giao sang Phase 09 (Báo cáo học thuật Word).
