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

## 3. CE340 Engineering & Optimization Rules (Technical Guardrails)

1. **Hardware-Constrained Edge Computing:** Không huấn luyện mô hình cồng kềnh. Bắt buộc áp dụng Post-Training Quantization (INT8) và thực thi trên ONNX Runtime CPU.
2. **Strict Acceptance Criteria (Ma trận 4 chỉ số):**
   - Độ trễ suy luận trung bình (Mean Latency): **< 2.0 ms**
   - Mức tiêu thụ bộ nhớ RAM: **≤ 10.0 MB**
   - Mức tải CPU (CPU Utilization): **< 1.5%**
   - Suy giảm độ chính xác kiểm chứng: **< 1.0%**
3. **Anti-"True === True" Empirical Verification:** Không tuyên bố mô hình hoạt động dựa trên lý thuyết hay giả lập suông. Phải chạy đo đạc bằng script `scripts/measure_latency.py` (Phase 07) và cung cấp output CLI thực tế.
4. **Kịch bản thực nghiệm 0 VNĐ tại bàn:** Sử dụng luồng mô phỏng gói tin SYN hoặc quét `nmap -sS` từ máy ảo/máy nội bộ để kiểm chứng hành vi đổi màu khay hệ thống (🟢 SECURE -> 🔴 ALERT).
5. **Mandatory README Progress Sync Gate (Zero Doc-Drift):**
   - **Chống lệch pha tài liệu (Anti-Doc-Drift):** Nghiêm cấm tình trạng chỉ cập nhật các file kế hoạch nội bộ (`plans/plan.md`, `docs/progress-log.md`) mà bỏ quên việc cập nhật cổng thông tin `README.md`.
   - **Trách nhiệm đồng bộ bắt buộc:** Khi hoàn thành một phase, tăng số lượng test unit pass, hoặc merge các PR tính năng lớn:
     - Bắt buộc cập nhật ngay huy hiệu trạng thái phase (`passed`, `completed`, `in-progress`, `ready`).
     - Cập nhật chính xác số lượng test suite (`X/X unit tests pass`) và kết quả kiểm định 7 tầng `verify_final.py`.
     - Ghi nhận tóm tắt các mốc PR gần đây và căn chỉnh sơ đồ Mermaid Gantt tương ứng với mốc thời gian thực tế trên `README.md`.

---

## 4. Directory Layout

```
ce340/assignments/final_exam/
├── docs/                               # Tài liệu học vụ & kỹ thuật SSOT
│   ├── academic/                       # Cấu trúc phẳng tài liệu học thuật (README.md SSOT)
│   ├── templates/                      # 5 biểu mẫu Office gốc của ThS. Phan Đình Duy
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
├── submit/                             # Thư mục nộp bài (chỉ chứa duy nhất submit/README.md)
│   └── README.md                       # Hướng dẫn nộp bài Moodle & cấu trúc 5 thành phần
├── verify_final.py                     # Script kiểm định tự động 7 tầng của repo
├── build_submit_package.py             # Script đóng gói tự động chuẩn UIT (docs, release, code, demo, SUBMIT.md)
├── pytest.ini                          # Cấu hình testsuite tự động
├── README.md                           # Cổng thông tin tổng quan đồ án
├── BRAINSTORM.md                       # Giao kèo đầu ra & tiêu chuẩn thiết kế
└── LICENSE                             # Giấy phép MIT
```

---

## 5. Git & Contribution Protocols

- **Pull Request Mandatory:** Mọi đóng góp code/docs tại repository này bắt buộc thực hiện trên nhánh tính năng và mở PR chuẩn `uu:git-split-push` có review chéo giữa 2 thành viên (@uit-25730067-chithanh và @25730013).
- **PR Title & Language:** Viết bằng Tiếng Anh (English), dạng Title Case, Imperative Verb. Không dùng tiền tố `feat:`, `fix:`, `docs:`, v.v.
- **PR Body & Comments:** Viết bằng Tiếng Việt dạng nested bullets.
- **Tự động gắn Metadata (GitHub Projects):**
  - `--assignee "@me"` (hoặc người phụ trách).
  - `--label` vai trò (`role:tech` / `role:product`) và loại việc (`type:infra`, `type:feature`, `type:docs`, v.v.).
  - `--milestone "Sprint X..."` bám sát tiến độ Sprint hiện tại.
  - Development Linking: Bắt buộc có `Closes #<issue_number>` trong PR body để khi merge, GitHub tự đóng Issue và chuyển card sang `✅ Done`.
  - Vệ sinh Board: KHÔNG thêm PR trực tiếp vào GitHub Project board để tránh trùng lặp thẻ trên bảng.
- **Git Host Alias:** Luôn sử dụng alias SSH `Host github.com-uit` và tài khoản sinh viên `uit-25730067-chithanh`.
- **No Heavy Binaries:** Tuyệt đối không commit file `.zip` nén hay checkpoint trọng số >50MB vào Git.
- **Strict Submit Cleanliness & No Dummy Files:** Thư mục `submit/` trên Git CHỈ ĐƯỢC CHỨA DUY NHẤT `submit/README.md`. Script `build_submit_package.py` copy file thật khi tồn tại, ghi log bỏ qua nếu chưa hoàn tất; TUYỆT ĐỐI KHÔNG sinh file dummy/stub (.zip, .pdf, .exe giả).
- **Human-Only Merge Gate:** Agent tuyệt đối không tự ý merge PR. Quyền merge thuộc về thành viên nhóm.
