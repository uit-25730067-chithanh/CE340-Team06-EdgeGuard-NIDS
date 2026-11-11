---
phase: "00"
title: "Scaffold Môi Trường, Công Cụ & Thiết Lập Kho Lưu Trữ Cơ Sở"
status: passed
priority: P0
effort: "3h"
sprint: "Sprint 1 (21/10/2026 - 28/10/2026 | Tuần 1)"
owner: "Đặng Chí Thanh & Bùi Thị Mỷ Cẩm"
dependencies: []
---

# Phase 00: Scaffold Môi Trường, Công Cụ & Thiết Lập Kho Lưu Trữ Cơ Sở

> **Thuộc kế hoạch tổng thể:** [plan.md](./plan.md)  
> **Phase tiếp theo:** [Phase 01: Khảo Sát & Phân Bố Nhãn Tập Dữ Liệu CIC-IDS2017](./phase-01-dataset-acquisition-and-profiling.md)  
> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Nhóm sinh viên thực hiện (50% - 50%):**  
> - Đặng Chí Thanh (`25730067`): Architecture & Packet Sniffing Lead  
> - Bùi Thị Mỷ Cẩm (`25730013`): Edge AI & Optimization Lead  

---

## 1. BẢNG PHÂN CÔNG THÀNH VIÊN (RESPONSIBILITY MATRIX)

| Thành viên | Vai trò | Trách nhiệm chính trong Phase 00 | Tỷ trọng đóng góp |
| :--- | :--- | :--- | :---: |
| **Đặng Chí Thanh** (`25730067`) | Architecture Lead | - Khởi tạo Git Submodule `assignments/final_exam` liên kết với remote UIT qua SSH host alias `Host github.com-uit`.<br>- Thiết lập cấu trúc phân tầng cách ly giữa tài liệu học vụ và sandbox phát triển `draft/edgeguard-app/`.<br>- Xây dựng công cụ kiểm định 7 tầng `verify_final.py` và script đóng gói `build_submit_package.py`.<br>- Cấu hình `.gitignore` chặn rò rỉ secret, trọng số nặng >50MB và file `.zip`. | 50% |
| **Bùi Thị Mỷ Cẩm** (`25730013`) | Edge AI Lead | - Khởi tạo môi trường ảo Python 3.10+, cấu hình các phụ thuộc cơ sở: `onnxruntime`, `numpy`, `scapy`, `psutil`, `pytest`.<br>- Thiết lập tệp cấu hình kiểm thử `pytest.ini` và proxy `requirements.txt` tại root.<br>- Soạn thảo giao kèo đầu ra đồ án tại `BRAINSTORM.md` và cẩm nang học thuật `AGENTS.md`.<br>- Đồng bộ 5 kỹ năng học thuật UIT (`academic-report`, `powerpoint-slides`, `data-preprocessing`, `dataset-crawler`, `project-audit`). | 50% |

---

## 2. BỐI CẢNH & MỤC TIÊU KỸ THUẬT (CONTEXT & OBJECTIVES)

### 2.1. Bối cảnh đồ án CE340
Đồ án **EdgeGuard NIDS** yêu cầu phát triển một hệ thống phát hiện xâm nhập mạng cục bộ vận hành hoàn toàn trên CPU của thiết bị biên (On-Device Edge AI) với triết lý **100% Zero-Cloud, Zero-Camera, Zero-Sensor**. Để đáp ứng độ tin cậy học thuật UIT và tránh xung đột mã nguồn, dự án đòi hỏi thiết lập hạ tầng tách bạch giữa:
1. **Tài liệu học thuật SSOT** (`docs/`): Chứa bản thuyết minh đề tài, kiến trúc hệ thống và nhật ký tiến độ.
2. **Kế hoạch triển khai Sprint** (`plans/`): Quản trị tiến độ module hóa qua 12 phase chi tiết.
3. **Không gian thực thi Sandbox** (`draft/edgeguard-app/`): Toàn bộ code phát triển, huấn luyện, nén mô hình và unit test.

### 2.2. Mục tiêu kỹ thuật
- Chuẩn hóa môi trường Python và xác minh khả năng thực thi của **ONNX Runtime CPU**.
- Thiết lập hệ thống kiểm định tự động 7 tầng (`verify_final.py`) giám sát cấu trúc, file bắt buộc, định danh nhóm, liên kết Markdown, pytest, gói nộp bài và milestone SSOT.
- Đảm bảo 100% tuân thủ quy chế Git: không commit file nhị phân nặng, không rò rỉ credential cá nhân.

---

## 3. CẤU TRÚC TỆP TRỌNG TÂM (CORE FILE STRUCTURE)

```text
ce340/assignments/final_exam/
├── .gitignore                          # Chặn .agents, .agentkit, .venv, *.zip, models >50MB
├── AGENTS.md                           # Chỉ dẫn quy ước [WORKFLOW CWD] và luật vận hành
├── BRAINSTORM.md                       # Giao kèo đầu ra & tiêu chuẩn thiết kế CE340
├── README.md                           # Cổng thông tin tổng quan đồ án
├── LICENSE                             # Giấy phép phần mềm mã nguồn mở MIT
├── pytest.ini                          # Cấu hình testsuite tự động trỏ vào draft/edgeguard-app/tests
├── requirements.txt                    # Proxy dependencies tại root
├── build_submit_package.py             # Script đóng gói tự động chuẩn UIT
├── verify_final.py                     # Script kiểm định tự động 7 tầng của repo
├── docs/                               # Bộ tứ tài liệu SSOT đồ án
│   ├── cover.png                       # Ảnh bìa đồ án 16:9
│   ├── topic-proposal.md               # Thuyết minh đề tài nộp Moodle Tuần 2-3
│   ├── edge-nids-architecture.md       # Đặc tả kỹ thuật kiến trúc hệ thống
│   └── progress-log.md                 # Nhật ký tiến độ nhóm theo tuần
├── plans/                              # Kế hoạch triển khai theo Phase
│   ├── plan.md                         # Cầu nối kế hoạch tổng thể
│   └── edgeguard-nids-full-submit/     # 12 Phase chi tiết kèm checklist
└── draft/edgeguard-app/                # [WORKFLOW CWD] Sandbox mã nguồn chính
    ├── requirements.txt                # Dependencies chi tiết
    └── README.md                       # Tài liệu hướng dẫn sử dụng app
```

---

## 4. CÁC BƯỚC TRIỂN KHAI & COMMAND LINE (IMPLEMENTATION STEPS)

### Bước 1: Khởi tạo Môi Trường Ảo & Cài Đặt Dependencies
```bash
cd draft/edgeguard-app
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Bước 2: Thiết Lập Cấu Hình Pytest & Proxy Requirements
```bash
# Tại thư mục gốc của submodule (assignments/final_exam):
cat << 'EOF' > pytest.ini
[pytest]
testpaths = draft/edgeguard-app/tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
EOF
```

### Bước 3: Thực Thi Kiểm Định Hạ Tầng Toàn Diện
```bash
python3 verify_final.py
```

---

## 5. DANH MỤC KIỂM TRA (CHECKLIST)

- [x] Tạo thành công môi trường ảo Python 3.10+ nạp đầy đủ `onnxruntime`, `scapy`, `numpy`, `pytest`.
- [x] Thiết lập Git Submodule `assignments/final_exam` liên kết đúng SSH host alias `Host github.com-uit`.
- [x] Cấu hình file `.gitignore` loại trừ triệt để `.agents/`, `.agentkit/`, `*.zip`, `.venv`, `__pycache__`.
- [x] Soạn thảo bộ tứ tài liệu SSOT tại `docs/` (`cover.png`, `topic-proposal.md`, `edge-nids-architecture.md`, `progress-log.md`).
- [x] Tạo file proxy dependencies `requirements.txt` và `pytest.ini` tại thư mục gốc của submodule.
- [x] Chạy script kiểm định `verify_final.py` đạt 100% Passed ở cả Layer 1 và Layer 2.

---

## 6. MA TRẬN TIÊU CHÍ NGHIỆM THU (ACCEPTANCE CRITERIA MATRIX)

| Tiêu chí kỹ thuật | Điều kiện nghiệm thu | Kết quả thực tế | Đánh giá |
| :--- | :--- | :--- | :---: |
| **Môi trường ONNX Runtime** | Nạp được runtime CPU không phát sinh lỗi DLL/DYLD | ONNX Runtime v1.19+ nạp ổn định | [x] PASSED |
| **Cấu trúc thư mục** | Đầy đủ `docs/`, `plans/`, `draft/edgeguard-app/`, `scripts/`, `submit/` | Cấu trúc khớp 100% với kiến trúc chuẩn | [x] PASSED |
| **Kiểm tra định danh** | Có đầy đủ MSSV 25730067, 25730013 và tên GV ThS. Phan Đình Duy | Xác nhận định danh trên 6 tệp trọng tâm | [x] PASSED |
| **Quy chuẩn Git** | Zero untracked zip files, zero private tokens in commit history | `.gitignore` bảo vệ toàn diện | [x] PASSED |

---

## 7. BẰNG CHỨNG THỰC NGHIỆM (EVIDENCE SECTION)

Output thực tế khi chạy lệnh kiểm định hạ tầng:
```text
=================================================================
  CE340 FINAL PROJECT REPOSITORY VERIFIER (7 LAYERS)
=================================================================
=================================================================
  LAYER 1: Directory Structure Integrity
=================================================================
  [PASSED] Directory exists: docs
  [PASSED] Directory exists: plans
  [PASSED] Directory exists: plans/edgeguard-nids-full-submit
  [PASSED] Directory exists: draft
  [PASSED] Directory exists: draft/edgeguard-app
  [PASSED] Directory exists: draft/edgeguard-app/src
  [PASSED] Directory exists: draft/edgeguard-app/models
  [PASSED] Directory exists: draft/edgeguard-app/tests
  [PASSED] Directory exists: scripts
  [PASSED] Directory exists: submit
=================================================================
  LAYER 2: Required Files Presence
=================================================================
  [PASSED] File exists: README.md
  [PASSED] File exists: AGENTS.md
  [PASSED] File exists: BRAINSTORM.md
  [PASSED] File exists: LICENSE
  [PASSED] File exists: pytest.ini
  [PASSED] File exists: requirements.txt
  [PASSED] File exists: build_submit_package.py
  [PASSED] File exists: scripts/measure_latency.py
  [PASSED] File exists: docs/topic-proposal.md
  [PASSED] File exists: docs/edge-nids-architecture.md
  [PASSED] File exists: docs/progress-log.md
  [PASSED] File exists: docs/cover.png
  [PASSED] File exists: submit/README.md
=================================================================
  STATUS: LAYER 1 & LAYER 2 PASSED 100%
=================================================================
```

---

## 8. TỔNG KẾT & GHI CHÚ CHUYỂN GIAO AGENT (PHASE SUMMARY & AGENT HANDOFF NOTES)

> ✅ **NGHIỆM THU HOÀN THÀNH (28/10/2026):**
> 1. **Kết quả đạt được:** Hoàn tất toàn bộ việc khởi tạo hạ tầng kỹ thuật, liên kết Git Submodule học thuật, cách ly mã nguồn sandbox tại `draft/edgeguard-app/`, cấu hình bộ kiểm thử tự động `pytest.ini` và script kiểm định `verify_final.py` (đã nâng cấp lên 7 tầng kiểm định).
> 2. **Trạng thái bàn giao trên đĩa:** Toàn bộ khung dự án và các tệp cấu hình cốt lõi đã sẵn sàng. Không có file zip dư thừa trong kho lưu trữ.
> 3. **Chỉ dẫn cho Agent tiếp theo:** Bước sang **Phase 01: Khảo Sát & Phân Bố Nhãn Tập Dữ Liệu CIC-IDS2017**, tập trung vào phân tích phân bố nhãn `PortScan` và `Benign` từ tập dữ liệu quốc tế để thiết lập baseline dữ liệu sạch.
