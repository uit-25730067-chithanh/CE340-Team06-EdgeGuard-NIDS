# AGENTS.md — CE340 Final Project Context

> Agent context file. Cung cấp quy tắc và chỉ dẫn vận hành cho AI assistants làm việc với đồ án môn học CE340.

---

## 1. Project Identity

- **Course:** CE340 — Trí tuệ nhân tạo cho hệ thống nhúng (Embedded AI Systems), Khoa Kỹ thuật Máy tính, UIT ĐHQG-HCM
- **Instructor:** ThS. Phan Đình Duy
- **Assignment:** Final Project / Đồ án môn học (30% tổng kết quả học phần)
- **Author:** Đặng Chí Thanh (`25730067@ms.uit.edu.vn`)
- **Current Status:** 🟡 Scouting & Topic Evaluation Phase (Chưa chốt nhóm và đề tài chính thức)
- **Idea Bank & Documentation:** [`tmp/01_danh_gia_va_de_xuat_de_tai_ce340.md`](./tmp/01_danh_gia_va_de_xuat_de_tai_ce340.md)

---

## 2. Core CE340 Guidelines (ThS. Phan Đình Duy)

* **Bản chất Kỹ thuật Máy tính:** Không đơn thuần là huấn luyện mô hình sâu, mà là tối ưu hóa mô hình AI để thực thi trên môi trường bị giới hạn tài nguyên (Low-Power, Resource-Constrained Edge).
* **Tiêu chuẩn tối ưu hóa:** Bắt buộc áp dụng kỹ thuật nén mô hình: Lượng tử hóa sau huấn luyện (Post-Training Quantization INT8/FP16), Cắt tỉa (Pruning) hoặc Chắt lọc tri thức (Knowledge Distillation).
* **Kiểm chứng thực nghiệm (Empirical Verification):** Bắt buộc đo đạc và đối sánh 4 chỉ số qua benchmark script tự động ([scripts/measure_latency.py](./scripts/measure_latency.py)):
  1. Độ trễ suy luận (Inference Latency ms)
  2. Tốc độ khung hình (FPS)
  3. Mức tiêu thụ bộ nhớ RAM (MB)
  4. Độ suy giảm chính xác (Accuracy / mAP degradation %)
* **Quy chuẩn video demo 5 phút:** Video ghi lại màn hình chạy thực nghiệm thực tế, chia đôi màn hình đối chứng (Baseline FP32 vs Optimized INT8), có console log hiển thị latency/RAM.

---

## 3. Directory Layout

```
ce340/assignments/final_exam/
├── docs/                          ← Đề bài gốc, mẫu thuyết minh đề tài, nhật ký tuần
├── plans/                         ← Kế hoạch thực hiện từng Tuần / Sprint
├── draft/                         ← Workspace mã nguồn phát triển (Mô hình & Desktop App)
├── submit/                        ← Đóng gói sản phẩm nghiệm thu cuối kỳ (Source, Installer, Video Demo)
├── scripts/                       ← Scripts đo đạc benchmark (FPS, Latency, Memory)
├── tmp/                           ← Thư mục lưu trữ tài liệu nháp & khảo sát ý tưởng
│   ├── 01_danh_gia_va_de_xuat_de_tai_ce340.md # Báo cáo chi tiết 10 đề tài tiềm năng
│   └── README.md                  # Hướng dẫn đối soát tài liệu nháp
├── AGENTS.md                      ← Chỉ dẫn vận hành cho AI và thành viên dự án (File này)
├── BRAINSTORM.md                  ← Giao kèo đầu ra & tiêu chuẩn thiết kế
├── .gitignore                     ← Quy tắc bỏ qua tệp rác và thư mục tạm
└── README.md                      ← Cổng thông tin tổng quan dự án
```

---

## 4. Communication & Language Protocol

* **Thảo luận với người dùng:** Tiếng Việt (Vietnamese) súc tích, trực diện.
* **Mã nguồn & Tài liệu kỹ thuật:** Tiếng Anh cho code, commits, comments, biến, class; Tiếng Việt cho báo cáo học vụ nộp Thầy Duy.
