---
title: "Plan: EdgeGuard NIDS Desktop GUI Tray Application"
description: "Kế hoạch chi tiết xây dựng giao diện khay hệ thống PySide6, cửa sổ Pop-up hiện đại, cửa sổ Forensic Log, cơ chế chặn tường lửa thời gian thực và kiểm thử thị giác"
status: completed
priority: P0
effort: "~8h (Đội ngũ 4 Subagents chuyên trách dưới quyền điều phối Lead)"
branch: feat/desktop-tray-guard-integration
tags: [ce340, edge-ai, nids, desktop-ui, pyside6, system-tray, firewall, forensic-log, visual-audit]
created: 2026-11-19
updated: 2026-11-19
---

# Kế Hoạch Chi Tiết: EdgeGuard NIDS Desktop GUI Application

> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Nhóm thực hiện:** Đặng Chí Thanh (`25730067`) & Bùi Thị Mỷ Cẩm (`25730013`)  
> **Kế hoạch tổng thể:** [Phase 06: Desktop Tray UI Application](../edgeguard-nids-full-submit/phase-06-desktop-tray-ui-application.md)  
> **Kiến trúc GUI:** PySide6-Essentials (Qt6 for Python) - On-Device Desktop System Tray Guard  

---

## 1. Bối Cảnh & Mục Tiêu Kỹ Thuật

Kế hoạch này là bản phân rã chi tiết (Detailed Sub-plan) phục vụ thực thi Phase 06 trên Pull Request [#25](https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS/pull/25). Mục tiêu chuyển hóa toàn diện ứng dụng từ tầng console CLI daemon hiện tại thành ứng dụng khay hệ thống đồ họa (Desktop System Tray GUI) hoàn chỉnh, tương thích cả macOS và Windows:

1. **Giao diện Pop-up & Cài Đặt WARP Hiện Đại (Cloudflare WARP Paradigm):** Cửa sổ Pop-up `340px x 460px` không viền (`Qt.FramelessWindowHint | Qt.Popup`), neo trực tiếp vào Menu Bar (macOS) và Taskbar (Windows) với mũi tên neo động dynamic offset, hiệu ứng nở hoa (blossom animation), đóng mở toggle an toàn trên tray icon, nút Tạm dừng bảo vệ bo cong 8px đổi màu hổ phách (`#F59E0B`), và nút `⚡ Thử Tấn Công` kích hoạt rà quét on-demand.
2. **Cửa sổ Cài Đặt 4 Tab & Nhật Ký DNS:** Thay thế cửa sổ Forensic cũ bằng kiến trúc 4 tab chuyên biệt chuẩn WARP (Cài đặt chung, Nhật ký DNS & Luồng mạng, Đóng góp ý kiến, Nâng cao). Bảng DNS Logs tự động nạp sẵn dữ liệu từ `flow_history` (500 bản ghi) và xuất báo cáo CSV.
3. **Cơ Chế Bắt Gói Không Đặc Quyền & Kịch Bản Thử Nghiệm:** Tự động phát hiện lỗi quyền BPF trên macOS (`thread.is_alive() == False`) để chuyển sang mô phỏng liên tục an toàn; tích hợp hàm `inject_attack_burst()` và script CLI độc lập `scripts/test_intrusion_scenario.py` mô phỏng trọn vẹn chuỗi phòng thủ biên.
4. **Chặn IP Tường lửa thật sự:** Tích hợp lệnh tường lửa hệ thống (macOS `route add ... -blackhole`, Windows `netsh advfirewall`) để cô lập địa chỉ IP kẻ quét cổng ngay lập tức.
5. **Kiểm soát tài nguyên nhúng (CE340 Constraints):** RAM toàn tiến trình GUI + AI duy trì <= 35.0 MB; độ trễ cập nhật < 16 ms (60 FPS); không rò rỉ bộ nhớ.
6. **Cổng kiểm định thị giác & Test suite (Visual & Test Gate):** Chạy ứng dụng thật trên máy trạm, chụp đủ ảnh màn hình Retina 2x thực tế lưu vào `reports/screenshots/` và `docs/screenshots/`; toàn bộ 125 tests trong test suite vượt qua 100%.
7. **Đóng gói độc lập (Standalone Packaging):** Script PyInstaller xuất trực tiếp file chạy cài đặt cho cả macOS (`.app` / `.dmg`) và Windows (`.exe`), hỗ trợ nạp đè vào `/Applications/EdgeGuard.app`.

---

## 2. Phân Rã 4 Phase Thực Thi

```
[ Phase 01: Nền Tảng & Tường Lửa ] ──> Subagent 1 (Asset & Firewall Specialist)
                 │
                 ▼
[ Phase 02: Tray Icon & Pop-up ]   ──> Subagent 2 (GUI & Pop-up Window Specialist)
                 │
                 ▼
[ Phase 03: Cài Đặt, DNS Logs & Sniffer ] ──> Subagent 3 (Settings, DNS Logs & Sniffer Specialist)
                 │
                 ▼
[ Phase 04: Visual Audit & Packaging ] ──> Subagent 4 (Testing, Intrusion Script & Packaging)
```

| Phase | Trọng Tâm Công Việc | Tệp Tin Tác Động | Trạng Thái | Subagent Phụ Trách |
| :---: | :--- | :--- | :---: | :--- |
| **01** | [Ổn Định Test Suite, Vector Assets & Tường Lửa](./phase-01-stabilization-firewall-and-assets.md) | `src/ui/threat_tracker.py`, `src/ui/firewall_blocker.py`, `assets/*.svg`, `assets/*.png`, `tests/test_firewall.py` | `completed` 🟢 | **Subagent 1:** Backend & Security Engineer |
| **02** | [PySide6 Tray Icon & Cửa Sổ Pop-up Hiện Đại](./phase-02-pyside6-tray-and-popup-window.md) | `src/ui/gui/theme.py`, `src/ui/gui/tray_icon.py`, `src/ui/gui/popup_window.py` | `completed` 🟢 | **Subagent 2:** UI/UX & Qt Frontend Engineer |
| **03** | [Cửa Sổ Forensic Log & Bộ Điều Phối Đa Luồng](./phase-03-forensic-window-and-controller.md) | `src/ui/gui/settings_window.py`, `src/ui/gui/app_controller.py`, `src/capture/sniffer.py`, `main.py` | `completed` 🟢 | **Subagent 3:** System Architect & Integration Engineer |
| **04** | [Kiểm Thử Thị Giác Thực Nghiệm & Đóng Gói PyInstaller](./phase-04-automated-testing-and-packaging.md) | `tests/test_gui_app.py`, `scripts/test_intrusion_scenario.py`, `reports/screenshots/*.png`, `scripts/build_desktop_app.py` | `completed` 🟢 | **Subagent 4:** QA & Packaging Engineer |

---

## 3. Quy Trình Kiểm Thử & Tiêu Chí Nghiệm Thu (Quality Gates)

1. **Gate 1 (Unit & Firewall Tests):** Toàn bộ 125 tests hiện tại và test chặn IP vượt qua 100% (`pytest tests/`).
2. **Gate 2 (Headless GUI Tests):** Giao diện chạy kiểm thử hoàn toàn tự động trong môi trường không màn hình (`QT_QPA_PLATFORM=offscreen`).
3. **Gate 3 (Empirical Visual Audit):** Đầy đủ 8 tệp ảnh chụp màn hình Retina 2x trong `docs/screenshots/` và `reports/screenshots/` được xác nhận chất lượng trực quan.
4. **Gate 4 (Resource SLA):** Tổng mức tiêu thụ bộ nhớ RAM tiến trình GUI + Engine ONNX không vượt quá 35.0 MB.
5. **Gate 5 (7-Layer Final Integrity):** Bộ kiểm định nộp bài `verify_final.py` đạt 7/7 tầng Passed 100%.
