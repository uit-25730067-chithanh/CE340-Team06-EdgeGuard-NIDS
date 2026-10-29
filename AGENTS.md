# AGENTS.md - CE340 Final Project Context & AI Rules

> Master guidance for AI coding assistants working in the **CE340 Final Exam Repository**.  
> Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - Khoa Kỹ thuật Máy tính, UIT ĐHQG-HCM  
> Instructor: ThS. Phan Đình Duy  

---

## 1. Project Identity & Scope

- **Official Topic:** EdgeGuard NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng (Wi-Fi Cafe Guard).
- **Team Members (2 Students - 50% / 50% Flexible Pairing):**
  - **Đặng Chí Thanh (MSSV: `25730067`)** - Architecture & Packet Sniffing Lead (`25730067@ms.uit.edu.vn`)
  - **Bùi Thị Mỷ Cẩm (MSSV: `25730013`)** - Edge AI & Optimization Lead (`25730013@ms.uit.edu.vn`)
- **Core Technology:** On-Device 1D-CNN INT8 Quantized on **ONNX Runtime CPU**.
- **Edge Philosophy:** **100% Zero-Cloud, Zero-Camera, Zero-Sensor**. Exploits local Network Interface Card (NIC) telemetry and host CPU.

---

## 2. Mandatory Directive: `[WORKFLOW CWD]`

> [!IMPORTANT]
> **MANDATORY WORKSPACE CONTEXT:** Mọi lệnh thực thi phát triển mã nguồn, huấn luyện mô hình, lượng tử hóa và chạy ứng dụng Desktop **BẮT BUỘC** phải lấy thư mục làm việc tại:
> ```bash
> cd draft/edgeguard-app/
> ```
> Không tạo code mới trực tiếp tại thư mục gốc repository để đảm bảo cách ly sạch sẽ giữa tài liệu học vụ (`docs/`, `plans/`) và mã nguồn thực thi (`draft/edgeguard-app/`).

---

## 3. CE340 Engineering & Optimization Rules (ThS. Phan Đình Duy)

1. **Hardware-Constrained Edge Computing:** Không huấn luyện mô hình cồng kềnh. Bắt buộc áp dụng Post-Training Quantization (INT8) và thực thi trên ONNX Runtime CPU.
2. **Strict Acceptance Criteria (Ma trận 4 chỉ số):**
   - Độ trễ suy luận trung bình (Mean Latency): **< 2.0 ms**
   - Mức tiêu thụ bộ nhớ RAM: **≤ 10.0 MB**
   - Mức tải CPU (CPU Utilization): **< 1.5%**
   - Suy giảm độ chính xác kiểm chứng: **< 1.0%**
3. **Anti-"True === True" Empirical Verification:** Không tuyên bố mô hình hoạt động dựa trên lý thuyết hay giả lập suông. Phải chạy đo đạc bằng script `scripts/measure_latency.py` (Phase 07) và cung cấp output CLI thực tế.
4. **Kịch bản thực nghiệm 0 VNĐ tại bàn:** Sử dụng luồng mô phỏng gói tin SYN hoặc quét `nmap -sS` từ máy ảo/máy nội bộ để kiểm chứng hành vi đổi màu khay hệ thống (🟢 SECURE -> 🔴 ALERT).

---

## 4. Directory Layout

```
ce340/assignments/final_exam/
├── docs/                               # Bộ tứ tài liệu SSOT đồ án
│   ├── cover.png                       # Ảnh bìa đề tài đồ án 16:9
│   ├── topic-proposal.md               # Thuyết minh đề tài nộp Moodle Tuần 2-3
│   ├── edge-nids-architecture.md       # Đặc tả kỹ thuật kiến trúc hệ thống
│   └── progress-log.md                 # Nhật ký tiến độ nhóm theo tuần
├── plans/                              # Kế hoạch triển khai theo Phase
│   ├── plan.md                         # Cầu nối kế hoạch tổng thể
│   └── edgeguard-nids-full-submit/     # 12 Phase chi tiết kèm checklist
├── draft/edgeguard-app/                # [WORKFLOW CWD] Mã nguồn ứng dụng Desktop
│   ├── src/                            # Modules: capture, features, engine, ui
│   ├── models/                         # Trọng số ONNX (FP32 & INT8)
│   ├── tests/                          # Bộ unit tests tự động với pytest
│   ├── main.py                         # Điểm khởi chạy ứng dụng
│   └── requirements.txt
├── scripts/                            # Scripts kiểm định và đo đạc
│   └── measure_latency.py              # Script đo đạc đối chứng FP32 vs INT8
├── submit/                             # Thư mục nộp bài nghiệm thu
│   └── README.md                       # Hướng dẫn nộp bài Moodle
├── verify_final.py                     # Script kiểm định tự động 6 tầng của repo
├── build_submit_package.py             # Script đóng gói tự động chuẩn UIT
├── pytest.ini                          # Cấu hình testsuite tự động
├── README.md                           # Cổng thông tin tổng quan đồ án
├── BRAINSTORM.md                       # Giao kèo đầu ra & tiêu chuẩn thiết kế
└── LICENSE                             # Giấy phép MIT
```

---

## 5. Git & Contribution Protocols

- **Pull Request Mandatory:** Mọi đóng góp code/docs tại repository này bắt buộc thực hiện trên nhánh tính năng và mở PR chuẩn `uu:git-split-push` có review và `--assignee "@me"`.
- **Git Host Alias:** Luôn sử dụng alias SSH `Host github.com-uit` và tài khoản sinh viên `uit-25730067-chithanh`.
- **No Heavy Binaries:** Tuyệt đối không commit file `.zip` nén hay checkpoint trọng số >50MB vào Git.
