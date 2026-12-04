---
phase: "01"
title: "Khung Sườn Biểu Mẫu & Các Trang Bắt Buộc"
status: completed
effort: "1.5h"
owner: "Bùi Thị Mỷ Cẩm & Đặng Chí Thanh"
---

# Phase 01: Khung Sườn Biểu Mẫu & Các Trang Bắt Buộc

## 1. Mục Tiêu

Chuẩn hóa khung sườn cấu trúc dựa trên biểu mẫu chính thức của giảng viên (`docs/templates/5_mau_slide_bao_cao.pptx`), đảm bảo bộ slide có đầy đủ các màn hình nghi thức bắt buộc của một bài bảo vệ đồ án UIT trước khi đưa nội dung chuyên môn vào.

## 2. Kết Quả Kiểm Toán Biểu Mẫu Giảng Viên

Từ phân tích tệp `docs/templates/5_mau_slide_bao_cao.pptx`:
- **Kích thước khung hình:** `13.333 × 7.500 inches` (tỷ lệ chuẩn 16:9 widescreen).
- **Danh sách 14 Slide Layouts có sẵn:**
  - `Tiêu đề` (`[0]`), `1_Tiêu đề` (`[13]`)
  - `1_Mục lục` (`[5]`), `2_Mục lục` (`[1]`)
  - `Tiêu đề chương` (`[6]`), `3_Tiêu đề chương` (`[4]`)
  - `OBJECT` (`[2]`), `So sanh 1` (`[7]`), `So sanh 2` (`[8]`), `Noi dung 2` (`[9]`), `Hình ảnh` (`[10]`)
  - `Trang trong 1` (`[11]`), `Trang trong 2` (`[12]`), `BLANK` (`[3]`)
- **Footer mặc định của template:** Tên trường `Trường Đại học Công nghệ Thông tin, ĐHQG-HCM` + số trang tự động (`‹#›`).
- **Font mặc định của theme:** `Arial` (major và minor).

## 3. Thiết Kế Chi Tiết Các Màn Hình Khung Bắt Buộc

### 3.1. Slide 01 - Trang Chào Mừng & Bìa Đồ Án (Layout `Tiêu đề`)
- **Mục đích:** Màn hình chờ trước khi bắt đầu và chào mừng Hội đồng.
- **Thành phần bắt buộc:**
  - Header trường/khoa: Trường Đại học Công nghệ Thông tin, ĐHQG-HCM - Khoa Kỹ thuật Máy tính.
  - Tên học phần: `CE340.G12.LT.TTNT - Trí tuệ nhân tạo cho hệ thống nhúng`.
  - Tên đề tài nổi bật: **EdgeGuard NIDS: Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng**.
  - Thông tin GVHD: `ThS. Phan Đình Duy`.
  - Thông tin nhóm thực hiện: Nhóm 6 - Đặng Chí Thanh (`25730067`) & Bùi Thị Mỷ Cẩm (`25730013`), ngày báo cáo dự kiến `09/12/2026`.

### 3.2. Slide 02 - Giới Thiệu Thành Viên & Mục Lục (Layout `So sanh 1` hoặc `Trang trong 1`)
- **Mục đích:** Giới thiệu ngắn gọn hai thành viên cùng cơ cấu phối hợp 50%-50%, đồng thời định hướng lộ trình 5 phần trong 10 phút.
- **Cột trái - Thông tin nhóm & Luận điểm xuyên suốt:**
  - Thẻ thành viên 1: **Đặng Chí Thanh (`25730067`)** - Kiến trúc hệ thống, Bắt gói Scapy/Npcap-BPF, Desktop Tray UI & Video Demo (50%).
  - Thẻ thành viên 2: **Bùi Thị Mỷ Cẩm (`25730013`)** - Dữ liệu CIC-IDS2017, Mô hình 1D-CNN, Lượng tử hóa INT8, Benchmark & Năng lượng (50%).
  - Thông điệp cốt lõi: *"Laptop chính là thiết bị nhúng - chi phí phần cứng phát sinh 0 VNĐ."*
- **Cột phải - Mục lục 5 phần (kèm ngân sách thời gian):**
  1. Tổng quan đề tài & Ràng buộc nhúng (40s)
  2. Cơ sở lý thuyết & Định vị nghiên cứu (40s)
  3. Phân tích & Thiết kế hệ thống EdgeGuard (3p05s)
  4. Kết quả thực nghiệm & Video Demo (4p55s)
  5. Tổng kết, Tài liệu tham khảo & Hỏi đáp (1p10s)

### 3.3. Slide 13 - Tổng Kết & Hướng Phát Triển (Layout `So sanh 2`)
- **Mục đích:** Chốt lại giá trị học thuật sau khi xem Demo; đối chiếu trung thực mục tiêu Đạt / Chưa đạt.
- **Cột trái - Bảng đối chiếu mục tiêu (rút gọn từ Bảng 5.1):**
  - Đạt: 15 đặc trưng `log1p`; FP32 Acc `98,50%`; Trọng số INT8 nén `3,86×` (`7.868 B`, suy giảm `0,02%`); Độ trễ `20-52 µs`; RAM lõi AI `5,6-6,5 MB`; Tray alert `0,065 s`; Chặn thật 24/24 cổng qua Wi-Fi; Đo pin `+1,21%..+4,67%`.
  - Chưa đạt / Giới hạn: CPU `2,35%` theo 1 luồng (`0,20%` toàn máy); RSS cả tiến trình Python `86,3 MB`; Tệp ONNX INT8 chạy chậm hơn FP32 `1,7-1,9×`; Bỏ sót dò cổng đóng ở `RTT ≥ 6 ms`.
- **Cột phải - 3 Bài học nhúng & 4 Hướng phát triển:**
  - Bài học: Lượng tử hóa động không tự làm nhanh hơn với mô hình nhỏ; Phải kiểm thử cả chuỗi xử lý thay vì chỉ mô hình; Dữ liệu huấn luyện phải khớp miền Wi-Fi thật.
  - Hướng phát triển: Viết lại vòng xử lý bằng C++/Rust; Lượng tử hóa tĩnh / NPU; Thu thập dữ liệu Wi-Fi RTT thật; Mở rộng quét Null/FIN/UDP & thử nghiệm trên MCU.

### 3.4. Slide 14 - Tài Liệu Tham Khảo (Layout `OBJECT`)
- **Mục đích:** Tuân thủ `uit:powerpoint-slides` Rule 6 & Rule 22 (trình bày 1 cột duy nhất, phân bổ đều theo chiều dọc, chuẩn IEEE).
- **Nội dung:** 8 tài liệu khớp 100% mục Tài liệu tham khảo của `docs/academic/4-bao-cao-do-an.md` ([1] CIC-IDS2017, [2] Roopak, [3] Qazi, [4] Im & Lee, [5] Nguyen Realguard, [6] Nguyen Feature Selection, [7] ONNX Runtime, [8] Nmap).

### 3.5. Slide 15 - Cảm Ơn Thầy Cô & Các Bạn - Hỏi Đáp (Q&A) (Layout `BLANK` / `1_Tiêu đề`)
- **Mục đích:** Kết thúc trang trọng buổi thuyết trình, cảm ơn GVHD ThS. Phan Đình Duy và các bạn cùng lớp, mở phiên hỏi đáp 5 - 10 phút.
- **Nội dung:**
  - Tiêu đề lớn: **XIN CẢM ƠN THẦY VÀ CÁC BẠN ĐÃ LẮNG NGHE!**
  - Phụ đề: *Mời Thầy và các bạn đặt câu hỏi thảo luận (Q&A).*
  - Footer thông tin liên kết: Repository GitHub Nhóm 6 (`CE340-Team06-EdgeGuard-NIDS`) & Liên kết Video Demo (`demo/Link_video_demo.txt`).

### 3.6. Slides 16-18 - Phụ Lục Dự Phòng Q&A (Sau Slide Cảm Ơn)
- **Slide 16 (Phụ lục A):** Bảng 15 đặc trưng luồng & kết quả Feature Ablation (`80-D` vs `15-D` vs `13-D`, `feature_importance_top15.png`).
- **Slide 17 (Phụ lục B):** Thí nghiệm bổ sung tăng cường RTT (`3 cấu hình × 5 seed`, dao động seed 0,81% - 1,68%) & kiểm định McNemar.
- **Slide 18 (Phụ lục C):** Chi tiết đo xả pin 4 lượt 44 phút trên Máy 1 (`phase07_battery_drain.json`) & bộ kiểm định tự động 7 tầng (`270` tests).

## 4. Checklist Hoàn Thành Phase 01

- [x] Kiểm tra đầy đủ 14 layout trong `docs/templates/5_mau_slide_bao_cao.pptx` và xác định chỉ số placeholder (`idx`) chính xác cho từng layout được dùng.
- [x] Khóa danh sách 6 màn hình khung (Slides 01, 02, 13, 14, 15, và cụm Phụ lục 16-18).
- [x] Xác nhận thông tin cá nhân, MSSV, tên đề tài và lời cảm ơn không sai chính tả, không dùng dấu em dash (`U+2014`).
