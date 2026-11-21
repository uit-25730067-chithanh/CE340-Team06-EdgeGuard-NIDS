---
phase: "03"
title: "Cửa Sổ Forensic Log & Bộ Điều Phối Đa Luồng"
status: completed
priority: P0
effort: "2h"
owner: "Subagent 3: System Architect & Integration Engineer"
dependencies: ["02"]
---

# Phase 03: Cửa Sổ Forensic Log & Bộ Điều Phối Đa Luồng

> **Kế hoạch chi tiết:** [plan.md](./plan.md)  
> **Kế hoạch tổng thể:** [Phase 06: Desktop Tray UI Application](../edgeguard-nids-full-submit/phase-06-desktop-tray-ui-application.md)  
> **Người phụ trách:** Subagent 3 (System Architect & Integration Engineer)  
> **Mục tiêu:** Xây dựng cửa sổ chuyên sâu Forensic Log Dialog và kiến trúc cầu nối bất đồng bộ (Qt Signals/Slots) giữa giao diện GUI và luồng trinh sát AI.

---

## 1. Nhiệm Vụ Chi Tiết

1. **Cửa Sổ Cài Đặt 4 Tab & Nhật Ký Mạng WARP (`src/ui/gui/settings_window.py`):**
   - Cửa sổ cài đặt chuyên sâu `480px x 420px` với kiến trúc 4 tab chuẩn mực WARP:
     + **Cài đặt chung (General):** Khởi động cùng hệ thống, cấu hình ngưỡng nhạy cảm an ninh (Tiêu chuẩn / Nhạy bén / Chặt chẽ), bật/tắt tự động chặn IP và thông báo hệ điều hành.
     + **Nhật ký DNS & Luồng mạng (DNS Logs):** Bảng hiển thị danh sách các luồng gói tin đã xử lý: Thời gian, IP Nguồn, Cổng Nguồn, IP Đích, Cổng Đích, Giao thức, Dự đoán AI (Benign/PortScan), Độ tin cậy. Dòng tấn công được đánh dấu đỏ trực quan, hỗ trợ lọc theo trạng thái và xuất CSV.
     + **Đóng góp ý kiến (Feedback):** Khảo sát trải nghiệm người dùng, báo cáo lỗi và gửi phản hồi kỹ thuật.
     + **Nâng cao (Advanced):** Nút chuyển đổi giao diện Dark/Light mode, cấu hình Split Tunnel loại trừ subnet, và nút bấm kích hoạt đợt rà quét thử nghiệm `⚡ Thử Tấn Công`.

2. **Cơ Chế Bắt Gói Không Đặc Quyền & Bơm Tấn Công On-Demand (`src/capture/sniffer.py`):**
   - Tự động bắt lỗi quyền BPF trên macOS khi chạy quyền người dùng thông thường (`Permission denied /dev/bpf*` sau 80ms) và chuyển sang chế độ mô phỏng nền liên tục (`_simulate_loop`, 0.2s/luồng) với lưu lượng duyệt web/DNS an toàn.
   - Bổ sung phương thức `inject_attack_burst(src_ip, ports)` cho phép bơm đợt gói tin rà quét TCP SYN tức thời phục vụ kiểm thử phòng thủ biên.

3. **Cầu Nối Đa Luồng Bất Đồng Bộ & Lưu Trữ Lịch Sử Luồng (`src/ui/gui/app_controller.py`):**
   - Thiết kế lớp điều phối `AppController` kế thừa `QObject` sử dụng cơ chế Signal / Slot an toàn luồng (Thread-safe).
   - Duy trì danh sách `flow_history` (tối đa 500 bản ghi), tự động nạp sẵn toàn bộ dữ liệu lịch sử vào bảng DNS Logs khi người dùng mở cửa sổ cài đặt.
   - Tách biệt hoàn toàn luồng giao diện người dùng (Qt UI Thread) khỏi luồng thu thập gói tin (Sniffer Thread) và luồng suy luận ONNX (Inference Worker):
     + `packet_stats_updated = Signal(dict)`: Bắn dữ liệu telemetry định kỳ 500 ms lên UI.
     + `threat_detected = Signal(object)`: Bắn sự kiện cảnh báo khi có tấn công xâm nhập.
     + `firewall_action_triggered = Signal(str, bool)`: Phản hồi kết quả chặn tường lửa.
   - Đảm bảo khi CPU tăng tải đột biến, luồng GUI vẫn duy trì phản hồi mượt mà không bị treo giật.

4. **Cập Nhật Điểm Khởi Chạy Hệ Thống (`main.py`):**
   - Tích hợp cờ khởi chạy `--gui` (mặc định) và `--cli` (chế độ daemon không đồ họa).

---

## 2. Tiêu Chí Nghiệm Thu (Acceptance Criteria)

- [x] Cửa sổ Cài đặt hiển thị đầy đủ 4 tab chuẩn WARP (General, DNS Logs, Feedback, Advanced), loại bỏ hoàn toàn khoảng trắng thừa.
- [x] Bảng DNS Logs tự động nạp dữ liệu từ `flow_history` khi mở cửa sổ và hiển thị chính xác các luồng mạng, cho phép xuất file CSV ra đĩa.
- [x] Scapy sniffer tự động phát hiện lỗi thiếu quyền BPF trên macOS và chuyển sang mô phỏng liên tục an toàn không gây sập ứng dụng.
- [x] Hàm `inject_attack_burst` kích hoạt thành công đợt rà quét SYN khi bấm nút `⚡ Thử Tấn Công`.
- [x] Không xảy ra xung đột đa luồng hay vi phạm bộ nhớ khi sniffer nhận lượng gói tin dồn dập.
- [x] Lệnh `python3 main.py --cli --simulate` vẫn chạy tốt ở môi trường không có màn hình hiển thị.
