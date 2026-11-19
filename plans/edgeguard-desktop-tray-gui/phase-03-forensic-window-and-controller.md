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

1. **Cửa Sổ Báo Cáo Điều Tra Mạng (`src/ui/gui/forensic_window.py`):**
   - Cửa sổ con dạng Dialog `720px x 480px` phục vụ quản trị viên an ninh và chuyên gia phân tích.
   - Bảng hiển thị `QTableView` hoặc `QTableWidget` với danh sách các luồng gói tin đã xử lý: Thời gian, IP Nguồn, Cổng Nguồn, IP Đích, Cổng Đích, Giao thức, Dự đoán AI (Benign/PortScan), Xác suất cảnh báo.
   - Chi tiết 15 đặc trưng luồng (15-D Flow Features) khi click chọn một dòng.
   - Thanh công cụ phía trên: Ô tìm kiếm/lọc nhanh theo IP, nút lọc trạng thái (All / Threats Only), và nút `Export CSV`.

2. **Cầu Nối Đa Luồng Bất Đồng Bộ (`src/ui/gui/app_controller.py`):**
   - Thiết kế lớp điều phối `AppController` kế thừa `QObject` sử dụng cơ chế Signal / Slot an toàn luồng (Thread-safe).
   - Tách biệt hoàn toàn luồng giao diện người dùng (Qt UI Thread) khỏi luồng thu thập gói tin (Sniffer Thread) và luồng suy luận ONNX (Inference Worker):
     + `packet_stats_updated = Signal(dict)`: Bắn dữ liệu telemetry định kỳ 500 ms lên UI.
     + `threat_detected = Signal(object)`: Bắn sự kiện cảnh báo khi có tấn công xâm nhập.
     + `firewall_action_triggered = Signal(str, bool)`: Phản hồi kết quả chặn tường lửa.
   - Đảm bảo khi CPU tăng tải đột biến, luồng GUI vẫn duy trì phản hồi mượt mà không bị treo giật.

3. **Cập Nhật Điểm Khởi Chạy Hệ Thống (`main.py`):**
   - Tích hợp cờ khởi chạy `--gui` (mặc định) và `--cli` (chế độ daemon không đồ họa).

---

## 2. Tiêu Chí Nghiệm Thu (Acceptance Criteria)

- [x] Cửa sổ Forensic Log hiển thị chính xác các luồng mạng và cho phép xuất file CSV ra đĩa.
- [x] Không xảy ra xung đột đa luồng hay vi phạm bộ nhớ khi sniffer nhận lượng gói tin dồn dập.
- [x] Lệnh `python3 main.py --cli --simulate` vẫn chạy tốt ở môi trường không có màn hình hiển thị.
