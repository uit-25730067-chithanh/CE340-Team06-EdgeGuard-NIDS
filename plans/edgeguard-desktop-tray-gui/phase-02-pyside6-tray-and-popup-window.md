---
phase: "02"
title: "PySide6 Tray Icon & Cửa Sổ Pop-up Hiện Đại"
status: completed
priority: P0
effort: "2.5h"
owner: "Subagent 2: UI/UX & Qt Frontend Engineer"
dependencies: ["01"]
---

# Phase 02: PySide6 Tray Icon & Cửa Sổ Pop-up Hiện Đại

> **Kế hoạch chi tiết:** [plan.md](./plan.md)  
> **Kế hoạch tổng thể:** [Phase 06: Desktop Tray UI Application](../edgeguard-nids-full-submit/phase-06-desktop-tray-ui-application.md)  
> **Người phụ trách:** Subagent 2 (UI/UX & Qt Frontend Engineer)  
> **Mục tiêu:** Xây dựng biểu tượng khay hệ thống PySide6 (QSystemTrayIcon) và cửa sổ Pop-up 340x460px không viền hiện đại, hỗ trợ Light/Dark mode.

---

## 1. Nhiệm Vụ Chi Tiết

1. **Hệ Thống Theme Token Đa Nền Tảng (`src/ui/gui/theme.py`):**
   - Định nghĩa bảng màu semantic cho Light Theme (nền trắng `#FFFFFF`, card `#F8FAFC`, viền `#E2E8F0`, chữ `#0F172A`) và Dark Theme (nền `#0F172A`, card `#1E293B`, viền `#334155`, chữ `#F8FAFC`).
   - Tự động phát hiện cài đặt hệ điều hành (macOS Dark Mode / Windows App Theme) hoặc cho phép chuyển đổi thủ công.

2. **Quản Trị Khay Hệ Thống (`src/ui/gui/tray_icon.py`):**
   - Sử dụng `QSystemTrayIcon` với menu chuột phải tối giản (Open Guard, Pause Monitoring, Forensic Logs, Quit).
   - Click chuột trái vào icon khay sẽ bật/tắt (toggle) Cửa sổ Pop-up neo chuẩn tọa độ tại Menu Bar / Taskbar.

3. **Cửa Sổ Pop-up Không Viền (`src/ui/gui/popup_window.py`):**
   - Kích thước chuẩn: `340px x 460px`, `Qt.FramelessWindowHint | Qt.Popup`, bo góc mềm 12px, bóng đổ drop-shadow nhẹ nhàng.
   - **Header Bar:** Logo EdgeGuard NIDS, nút chuyển theme (Light/Dark toggle), nút mở cửa sổ Forensic Log, nút đóng.
   - **Radar Pulse Status Hero:** Biểu đồ sóng radar quét nhịp xung vòng tròn thể hiện trực quan trạng thái 🟢 SECURE / 🟡 MONITORING / 🔴 ALERT.
   - **Telemetry Mini-bar:** Hiển thị 3 chỉ số nhúng thời gian thực: Packets/s, Flows Active, và RAM Delta (MB).
   - **Live Threat Activity Card:** Hiển thị cảnh báo xâm nhập gần nhất (IP nguồn, loại tấn công PortScan/Sweep, thời điểm), kèm nút bấm đỏ: `Block IP Now`.
   - **Footer Action:** Nút gạt kích hoạt bảo vệ (Active Guard Toggle) và thời gian uptime hệ thống.

---

## 2. Tiêu Chí Nghiệm Thu (Acceptance Criteria)

- [x] Cửa sổ Pop-up hiển thị đúng kích thước `340px x 460px`, không bị vỡ layout ở cả Light Mode lẫn Dark Mode.
- [x] Icon khay hệ thống hiển thị đúng màu theo trạng thái (Xanh / Vàng / Đỏ).
- [x] Nút bấm `Block IP Now` gọi trực tiếp `FirewallBlocker.block_ip()` và cập nhật giao diện sang trạng thái đã chặn.
