---
phase: "04"
title: "Kiểm Thử Thị Giác Thực Nghiệm & Đóng Gói PyInstaller"
status: completed
priority: P0
effort: "2h"
owner: "Subagent 4: QA & Packaging Engineer"
dependencies: ["03"]
---

# Phase 04: Kiểm Thử Thị Giác Thực Nghiệm & Đóng Gói PyInstaller

> **Kế hoạch chi tiết:** [plan.md](./plan.md)  
> **Kế hoạch tổng thể:** [Phase 06: Desktop Tray UI Application](../edgeguard-nids-full-submit/phase-06-desktop-tray-ui-application.md)  
> **Người phụ trách:** Subagent 4 (QA & Packaging Engineer)  
> **Mục tiêu:** Thực hiện kiểm định thị giác thực tế bằng mắt thần (eyes_analyze) qua ảnh chụp màn hình, bộ test tự động headless và đóng gói ứng dụng độc lập (.app / .exe).

---

## 1. Nhiệm Vụ Chi Tiết

1. **Kiểm Định Thị Giác Thực Nghiệm Bắt Buộc (Visual Audit Gate):**
   - Khởi chạy ứng dụng trực tiếp trên máy trạm thực tế (macOS).
   - Tự động chụp 8 ảnh màn hình Retina 2x thực tế lưu vào `draft/edgeguard-app/reports/screenshots/` và `docs/screenshots/`:
     + `00_tray_popup_paused.png`: Trạng thái Chưa bật / Tạm dừng bảo vệ (Paused).
     + `01_tray_context_menu.png`: Menu ngữ cảnh chuột phải native khay hệ thống.
     + `02_tray_popup_secure.png`: Cửa sổ pop-up trạng thái SECURE (An Toàn).
     + `03_tray_popup_monitoring.png`: Cửa sổ pop-up trạng thái MONITORING (Đang Giám Sát).
     + `04_tray_popup_alert.png`: Cửa sổ pop-up trạng thái ALERT (Cảnh Báo Tấn Công).
     + `05_forensic_window_flows.png`: Cửa sổ Forensic Log với danh sách 15 đặc trưng luồng mạng.
     + `06_settings_window.png`: Cửa sổ cấu hình Cài Đặt Hệ Thống.
     + `07_tray_popup_dark_mode.png`: Cửa sổ pop-up ở chế độ Dark Mode.
   - Thẩm định ảnh bằng mắt thần `eyes_analyze`: Kiểm tra font chữ, độ tương phản màu sắc, căn lề và tính thẩm mỹ giao diện.

2. **Bộ Kiểm Thử Tự Động Giao Diện Headless (`tests/test_gui_app.py`):**
   - Sử dụng `pytest-qt` hoặc fixture `QApplication` chế độ `QT_QPA_PLATFORM=offscreen`.
   - Kiểm thử toàn diện: Khởi tạo Pop-up, click đổi theme, chuyển đổi trạng thái radar, và mở cửa sổ Forensic Log / SettingsWindow.

3. **Kịch Bản Kiểm Thử Xâm Nhập Biên Độc Lập (`scripts/test_intrusion_scenario.py`):**
   - Script Python CLI chạy kiểm thử trực tiếp chuỗi phản ứng an ninh biên end-to-end:
     + Bơm 12 luồng Benign an toàn -> kiểm chứng tỷ lệ phân loại 100% An Toàn.
     + Kích hoạt tấn công SYN Scan 5 cổng từ IP `192.168.1.189`.
     + Đo đạc độ trễ suy luận AI 1D-CNN INT8 (< 0.5 ms SLA).
     + Kiểm tra debounce ThreatTracker kích hoạt chuông Ping và Desktop Notification macOS.
     + Kiểm tra tường lửa cô lập địa chỉ IP kẻ tấn công.

4. **Kịch Bản Đóng Gói Ứng Dụng Độc Lập (`scripts/build_desktop_app.py`):**
   - Sử dụng `pyinstaller` cấu hình build one-folder / one-file độc lập:
     + macOS: Xuất bundle `EdgeGuard.app` (cấu hình `LSUIElement=True` để ẩn icon ở Dock, chỉ hiện ở Menu Bar), tạo file `.dmg` và hỗ trợ cài đè trực tiếp vào `/Applications/EdgeGuard.app`.
     + Windows: Xuất file thực thi `EdgeGuard.exe` nhúng sẵn icon và không hiện cửa sổ dòng lệnh đen (`--noconsole`).
   - Đảm bảo file phân phối tự mang theo mô hình ONNX INT8 và bộ assets không bị thất lạc đường dẫn.

5. **Kiểm Định Khép Lại Toàn Diện:**
   - Chạy `python3 verify_final.py` kiểm định 7 tầng đạt 100% Passed.

---

## 2. Tiêu Chí Nghiệm Thu (Acceptance Criteria)

- [x] 5 ảnh chụp màn hình thực tế đầy đủ trong `reports/screenshots/` và được thẩm định đạt chuẩn UX.
- [x] Bộ kiểm thử `tests/test_gui_app.py` chạy mượt mà trong môi trường headless (`QT_QPA_PLATFORM=offscreen`).
- [x] Kịch bản kiểm thử độc lập `scripts/test_intrusion_scenario.py` chạy thành công với mã thoát 0.
- [x] Script đóng gói `scripts/build_desktop_app.py` xuất file `.dmg` và bundle `.app` thành công.
- [x] Bộ kiểm tra `verify_final.py` đạt 7/7 tầng PASSED 100%.
