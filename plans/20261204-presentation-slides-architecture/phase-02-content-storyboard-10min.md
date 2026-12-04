---
phase: "02"
title: "Kiến Trúc Nội Dung 10 Phút & Phân Rã Từng Màn Hình"
status: completed
effort: "2h"
owner: "Bùi Thị Mỷ Cẩm & Đặng Chí Thanh"
---

# Phase 02: Kiến Trúc Nội Dung 10 Phút & Phân Rã Từng Màn Hình

## 1. Nguyên Tắc Phân Bổ Thời Gian (Đúng 10 Phút = 600 Giây)

- **Tổng thời lượng trình bày:** `10:00` (600 giây): **Thanh `295s` + Cẩm `270s` + chung `35s`** (Slide 01 và Slide 15).
- **Layout nền:** Toàn bộ slide nội dung dùng nền `Trang trong 1` (`layout[11]`) nhưng thay đổi bố cục thẻ/bảng/ảnh đa dạng qua từng màn hình (không lặp kiểu bố cục ở 3 slide liên tiếp).
- **Số slide trình chiếu chính:** **15 slide** (Slide 01 -> Slide 15), tránh nhồi nhét 20-22 slide gây cháy giờ.
- **Quy tắc mật độ chữ (Telegraphic Style):** Tối đa 1 câu dẫn ngắn + 3-5 cụm từ khóa/bullet ngắn trên mỗi khung, ưu tiên biểu đồ và ảnh chụp thực nghiệm.
- **Vị trí Video Demo:** Đặt tại **Slide 12** (ngay sau phần Kết quả thực nghiệm, ngay trước Slide 13 Tổng kết -> Slide 14 Tham khảo -> Slide 15 Cảm ơn & Q&A).

## 2. Đặc Tả Chi Tiết Từng Màn Hình Nội Dung (Slides 03 - 12)

### Slide 03 - 1. Tổng Quan: Bài Toán Wi-Fi Công Cộng & Mục Tiêu Nhúng
- **Người nói & Thời lượng:** Thanh | `40s` (`0:50 - 1:30`).
- **Layout:** `So sanh 2` (2 cột có tiêu đề cột).
- **Thông điệp 10 giây:** Wi-Fi quán cà phê thiếu cách ly máy khách khiến `nmap` quét cổng âm thầm; các công cụ hiện tại không bảo vệ trực tiếp được trên laptop với ngân sách tài nguyên cực nhỏ.
- **Nội dung:**
  - *Cột trái (Vấn đề & Khoảng trống):* Quét cổng TCP (`-sS`, `-sT`) lộ SSH/RDP/dev ports; VPN/AdGuard/Firewall mặc định không phát hiện hành vi rà quét; Snort/Suricata quá nặng, Cloud AI lộ dữ liệu & tăng trễ.
  - *Cột phải (4 Mục tiêu ràng buộc chung sống):* Độ trễ `< 2,0 ms`; RAM lõi AI `≤ 10 MB`; CPU `< 1,5%`; Suy giảm độ chính xác INT8 `< 1%` (chạy hoàn toàn ngoại tuyến).

### Slide 04 - 2. Cơ Sở Lý Thuyết & Định Vị Nghiên Cứu
- **Người nói & Thời lượng:** Cẩm | `40s` (`1:30 - 2:10`).
- **Layout:** `Noi dung 2` (Cột trái lý thuyết cốt lõi, cột phải bảng định vị).
- **Thông điệp 10 giây:** Kết hợp luồng 2 chiều 5-tuple với mạng 1D-CNN lượng tử hóa INT8 trên ONNX Runtime đưa NIDS từ gateway xuống chính laptop nạn nhân.
- **Nội dung:**
  - *Trái:* Bắt tay TCP 3 bước & cờ `SYN/ACK/FIN/RST`; 1D-CNN trích đặc trưng cục bộ trên vector 13 chiều; Lượng tử hóa động INT8 (weights `fp32 -> int8`).
  - *Phải (Bảng định vị):* Qazi [3] (1D-CNN CIC-IDS2017, `98,96%`, không thiết bị biên); Im & Lee [4] (nRF52840 CAN bus, `20,44 KB` flash); Realguard [5] (Raspberry Pi gateway, `99,57%`); **EdgeGuard** (Laptop CPU không GPU, `7.868 B` trọng số, bảo vệ trực tiếp đầu cuối).

### Slide 05 - 3.1 Thiết Kế Kiến Trúc Tổng Thể 5 Tầng (Zero-Sensor)
- **Người nói & Thời lượng:** Thanh | `45s` (`2:10 - 2:55`).
- **Layout:** `Hình ảnh` (Trái: mô tả vòng lặp 5 tầng; Phải: sơ đồ kiến trúc lớn).
- **Thông điệp 10 giây:** Vòng lặp khép kín Cảm biến (Wi-Fi) -> Xử lý (1D-CNN INT8) -> Chấp hành (Tray + Firewall) hoàn toàn cục bộ.
- **Hình ảnh đính kèm:** `draft/edgeguard-app/reports/figures/report_architecture.png`.
- **Nội dung cột trái:** Tầng 1 Thu nhận (`Scapy`/`Npcap`/`BPF`); Tầng 2 Trích đặc trưng (`log1p`); Tầng 3 Suy luận (`ONNX INT8`); Tầng 4 Quyết định (`≥ 3` luồng trong `3s`); Tầng 5 Phản hồi (`PySide6 Tray` + chặn IP có whitelist gateway/DNS).

### Slide 06 - 3.2 Thiết Kế Phần Cứng & Đường Đi Gói Tin
- **Người nói & Thời lượng:** Thanh | `45s` (`2:55 - 3:40`).
- **Layout:** `Hình ảnh` (Trên/Phải: sơ đồ đường đi gói tin; Trái/Dưới: bảng thông số 2 máy).
- **Thông điệp 10 giây:** Không tốn chi phí phần cứng rời; tận dụng card Wi-Fi và CPU đa nhân trên 2 kiến trúc x86_64 (Windows) và ARM64 (macOS).
- **Hình ảnh đính kèm:** `draft/edgeguard-app/reports/figures/report_hardware_path.png`.
- **Nội dung:** Bảng so sánh nhanh **Máy 1** (Lenovo 83LK, i5-12450HX, L1d 32-48 KB, RAM 15,7 GB, Wi-Fi 6 AX203, Win 11/Npcap) và **Máy 2** (MacBook Pro M1 Pro, ARM64, Wi-Fi `en0`, macOS/BPF). Lý do không gắn phần cứng rời ở quán cà phê.

### Slide 07 - 3.3 Pipeline Phần Mềm & Giải Pháp Chống Báo Nhầm
- **Người nói & Thời lượng:** Thanh | `45s` (`3:40 - 4:25`).
- **Layout:** `So sanh 1` (Trái: lưu đồ quyết định luồng; Phải: biểu đồ giảm báo nhầm).
- **Thông điệp 10 giây:** Chuyển thời điểm phân loại sang khi luồng kết thúc (FIN/RST/Timeout) và chỉ xét luồng khởi tạo từ ngoài giúp triệt tiêu 100% báo nhầm trình duyệt.
- **Hình ảnh đính kèm:** `draft/edgeguard-app/reports/figures/report_flow_decision.png` và `report_false_alerts.png`.
- **Nội dung:** Ring buffer `500` gói (bỏ gói cũ khi quá tải); Lỗi trước khi sửa (`60/70` lần báo nhầm do kết nối HTTPS mở sẵn); Sau khi sửa (`0/35` cấu hình bình thường báo nhầm, giữ nguyên tốc độ phát hiện `0,065 s`).

### Slide 08 - 3.4 Mô Hình 1D-CNN & Nghịch Lý Tối Ưu INT8
- **Người nói & Thời lượng:** Cẩm | `50s` (`4:25 - 5:15`).
- **Layout:** `Noi dung 2` (Trái: thông số kiến trúc & ablation; Phải: biểu đồ nén mô hình).
- **Thông điệp 10 giây:** Mô hình siêu gọn `7.602` tham số (`17,3k` MACs); INT8 nén trọng số `3,86×` (`7.868 B`, lọt L1 cache) nhưng chậm hơn FP32 `1,7-1,9×` do chi phí đồ thị lượng tử hóa động.
- **Hình ảnh đính kèm:** `draft/edgeguard-app/reports/figures/report_model_size.png` (kèm tag `phase02_ablation_f1.png` nếu cần hoặc số liệu `13/15` đặc trưng).
- **Nội dung:** Loại bỏ 2 cột đếm cờ SYN bị lệch nhãn (`13` đặc trưng đầu vào); So sánh `FP32` (`30,4 KB` trọng số / `31,66 KB` ONNX, `11` nút) vs `Dynamic INT8` (`7,87 KB` trọng số / `15,61 KB` ONNX, `33` nút thêm `DynamicQuantizeLinear`, `Cast`, `Mul`).

### Slide 09 - 4.1 Độ Chính Xác & Kiểm Định Tập Mở Rộng
- **Người nói & Thời lượng:** Cẩm | `40s` (`5:15 - 5:55`).
- **Layout:** `So sanh 1` (Trái: Confusion Matrix Holdout + bảng so sánh; Phải: Wilson 95% CI mở rộng).
- **Thông điệp 10 giây:** Đạt `98,50%` trên holdout (suy giảm INT8 chỉ `0,02%` F1) và báo nhầm ít hơn Cây quyết định `3,3×` trên `108.611` luồng mở rộng.
- **Hình ảnh đính kèm:** `draft/edgeguard-app/reports/figures/phase03_training_and_confusion.png` và `phase07_extended_accuracy_ci.png`.
- **Nội dung:** Bảng tóm tắt `FP32` vs `INT8` vs `Decision Tree (depth=3)` vs `Single-Feature`; giải thích F1 mở rộng `0,618` do mất cân bằng `117:1` -> cần gom cảnh báo theo IP (`≥ 3` luồng/`3s`).

### Slide 10 - 4.2 Hiệu Năng Thiết Bị Thật & Tiêu Thụ Năng Lượng
- **Người nói & Thời lượng:** Cẩm | `45s` (`5:55 - 6:40`).
- **Layout:** `Noi dung 2` (Trái: biểu đồ ngân sách nhúng & phân bố độ trễ; Phải: bảng số đo Máy 1, Máy 2 & Pin).
- **Thông điệp 10 giây:** Độ trễ chỉ `20-52 µs` (đạt 1-3% ngân sách `2 ms`), RAM lõi AI `5,6-6,5 MB`, tải pin chỉ tăng `+1,21%..+4,67%`; minh bạch phần RSS tiến trình Python `86,3 MB` và CPU 1 luồng `2,35%`.
- **Hình ảnh đính kèm:** `draft/edgeguard-app/reports/figures/report_embedded_budget.png` và `phase07_latency_distribution.png`.
- **Nội dung:** Số liệu đo trên Máy 2 (`20,37 µs`, `49.092` luồng/s), Máy 1 (`51,76 µs`), chịu tải `10.000 gói/s` không sập, đo xả pin 4 lượt 44 phút (`+94,2` đến `+387,6 mW` trên nền ~8 W).

### Slide 11 - 4.3 Kết Quả Triển Khai Thực Địa & Giới Hạn RTT
- **Người nói & Thời lượng:** Cẩm | `40s` (`6:40 - 7:20`).
- **Layout:** `So sanh 2` (Trái: ảnh chụp UI & chặn IP thật qua Wi-Fi; Phải: đồ thị giới hạn RTT).
- **Thông điệp 10 giây:** Giao diện Tray 3 trạng thái phát hiện và cô lập đủ 24/24 cổng `nmap` qua Wi-Fi thật; ghi nhận trung thực giới hạn bỏ sót dò cổng đóng khi `RTT ≥ 6 ms`.
- **Hình ảnh đính kèm:** `docs/screenshots/01_popup_network_secure.png`, `09_live_nmap_alert_block_button.png`, `12_live_blocked_ips_active.png` và `draft/edgeguard-app/reports/figures/report_rtt_sweep.png`.
- **Nội dung:** Thử nghiệm Win11 -> macOS `en0` (`137` luồng, `10` cảnh báo, `24/24` cổng `filtered`, RTT router `4,14 ms`); giải thích nguyên nhân RTT (trung vị tập train `0,69 ms`).

### Slide 12 - 4.4 Video Demo Thực Nghiệm (Kẹp Gần Cuối)
- **Người nói & Thời lượng:** Thanh | `90s` (`7:20 - 8:50`).
- **Layout:** `Hình ảnh` / `BLANK` tối ưu cho khung Video 16:9 lớn.
- **Thông điệp 10 giây:** Trực quan hóa toàn bộ chuỗi phát hiện thời gian thực và chặn IP qua Wi-Fi giữa Windows 11 và macOS (`--live-firewall`).
- **Cấu trúc màn hình Demo:**
  - **Khung chính (70% diện tích bên trái/trên):** Nhúng trực tiếp trích đoạn video demo `60-90s` (hoặc poster ảnh chụp đối chứng `08_windows_nmap_filtered_terminal.png` + `09_live_nmap_alert_block_button.png` + `15_live_forensic_threats_only.png` kèm nút Click/Link mở video `https://aceteam-uit.vercel.app/l/u4a0B4` từ `demo/Link_video_demo.txt`).
  - **Thanh tóm tắt kịch bản (30% bên phải/dưới):**
    1. Trạng thái nền `NETWORK SECURE` (lưu lượng web bình thường).
    2. Máy tấn công Win11 quét `nmap -sT` 24 cổng qua Wi-Fi.
    3. Khay macOS bật `INTRUSION ALERT!`, bấm `Block IP Now` -> Terminal Win11 chuyển 24/24 cổng sang `filtered`, kiểm chứng trên `Forensic Logs` & `Blocked IPs`.
  - **Phương án dự phòng:** Chạy `python main.py --cli --simulate --mode int8` trực tiếp nếu Hội đồng yêu cầu xem live CLI.

## 3. Checklist Hoàn Thành Phase 02

- [x] Tổng thời gian cộng dồn 15 slide khớp đúng `600 giây` (10 phút), chênh lệch phân vai Thanh/Cẩm không quá `±20s`.
- [x] Mỗi slide nội dung đều có ít nhất 1 yếu tố trực quan (biểu đồ, sơ đồ, bảng số liệu hoặc ảnh chụp thật).
- [x] Không có slide nào chỉ chứa chữ thuần túy vượt quá ngưỡng 20% tổng số slide.
- [x] Slide 12 (Video Demo) đứng ngay trước cụm Kết thúc (Slides 13-15) theo đúng yêu cầu.
