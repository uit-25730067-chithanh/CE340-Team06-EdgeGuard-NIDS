# CE340 — Final Project Index

> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) — Khoa Kỹ thuật Máy tính, UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Sinh viên:** Đặng Chí Thanh (`25730067`)  
> **Trạng thái:** 🟡 Giai đoạn Khảo sát & Định hình Đề tài (Awaiting Topic Selection)  
> **Định hướng công nghệ:** On-Device Edge AI / Local-First Desktop App (macOS `.dmg` & Windows `.exe`) + Lượng tử hóa INT8 (ONNX Runtime / TFLite Runtime)  

---

## 📌 Khảo Sát Đề Tài & Ngân Hàng Ý Tưởng (Topic Scouting)

Hồ sơ nghiên cứu và phân tích 10 đề tài tiềm năng (được chọn lọc theo tiêu chí thực tế, 100% không dùng camera, không cảm biến ngoài, test 0 VNĐ tại bàn) hiện được lưu trữ an toàn tại:

* 📄 **Báo cáo chi tiết 10 đề tài:** [`tmp/01_danh_gia_va_de_xuat_de_tai_ce340.md`](./tmp/01_danh_gia_va_de_xuat_de_tai_ce340.md)
* 🗂️ **Nhật ký trao đổi nội bộ:** [`tmp/README.md`](./tmp/README.md)
* 💡 **Giao kèo & Nguyên tắc thiết kế:** [`BRAINSTORM.md`](./BRAINSTORM.md)

---

## 📂 Cấu Trúc Dự Án (Directory Layout)

```
ce340/assignments/final_exam/
├── docs/                          ← Đề bài môn học, mẫu thuyết minh đề tài, nhật ký tuần
│   ├── thuyet-minh-de-tai-template.md
│   └── nhat-ky-tien-do-tuan.md
├── plans/                         ← Kế hoạch thực hiện từng Sprint / Tuần
├── draft/                         ← Workspace mã nguồn phát triển (Mô hình & Desktop App)
├── submit/                        ← Đóng gói sản phẩm nghiệm thu cuối kỳ (Source, Installer, Video Demo)
├── scripts/                       ← Scripts đo đạc benchmark (FPS, Latency, Memory)
│   └── measure_latency.py
├── tmp/                           ← Thư mục lưu trữ tài liệu nháp & khảo sát ý tưởng
│   ├── 01_danh_gia_va_de_xuat_de_tai_ce340.md # Chi tiết 10 đề tài tiềm năng
│   └── README.md                  # Hướng dẫn đối soát tài liệu nháp
├── AGENTS.md                      ← Chỉ dẫn vận hành cho AI và thành viên dự án
├── BRAINSTORM.md                  ← Giao kèo đầu ra & tiêu chuẩn thiết kế
├── .gitignore                     ← Quy tắc bỏ qua tệp rác và thư mục tạm
└── README.md                      ← Cổng thông tin tổng quan dự án (File này)
```

---

## 🧭 Kế Hoạch Tiếp Theo

1. Đọc và thẩm định danh sách 10 đề tài tại [`tmp/01_danh_gia_va_de_xuat_de_tai_ce340.md`](./tmp/01_danh_gia_va_de_xuat_de_tai_ce340.md).
2. Chốt thành viên nhóm và lựa chọn 1 đề tài chính thức.
3. Hoàn thiện file thuyết minh đề tài sơ lược (khoảng 100 từ) nộp link Moodle Tuần 2 và bản thuyết minh chi tiết Tuần 3.
