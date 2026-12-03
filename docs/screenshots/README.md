# Thư Mục Ảnh Chụp Kiểm Định EdgeGuard NIDS (`docs/screenshots/`)

Danh mục 13 ảnh chụp kiểm định giao diện và thử nghiệm thực địa qua Wi-Fi:

## 1. Ảnh Chụp Kiểm Định Giao Diện Khay Hệ Thống (`01` - `09`)
- `01_tray_popup_secure.png`: Cửa sổ Popup ở trạng thái `NETWORK SECURE`.
- `02_tray_popup_monitoring.png`: Cửa sổ Popup ở trạng thái `MONITORING`.
- `03_tray_popup_alert.png`: Cửa sổ Popup ở trạng thái `INTRUSION ALERT!` (kịch bản mô phỏng ban đầu).
- `04_tray_popup_paused.png`: Cửa sổ Popup ở trạng thái tạm dừng bảo vệ (`PAUSED`).
- `05_tray_popup_dark_mode.png`: Giao diện Dark Mode của cửa sổ Popup.
- `06_forensic_window_flows.png`: Cửa sổ tra cứu luồng Forensic Logs (15 đặc trưng và nhãn).
- `07_settings_general_vi.png`: Thẻ Cài đặt chung (tiếng Việt).
- `08_settings_about_tests_vi.png`: Thẻ Nâng cao / Giới thiệu (tiếng Việt).
- `09_settings_general_en.png`: Thẻ Cài đặt chung (tiếng Anh).

## 2. Ảnh Chụp Thực Địa Quét `nmap` Thật Qua Wi-Fi (`10` - `13`, Giao Diện Tiếng Anh)
- `10_windows_nmap_filtered_terminal.png`: Terminal Windows 11 chạy `nmap -sT -Pn -p 22,80,443,8000-8020 192.168.1.164` (`12,75 s`, `24/24` cổng chuyển `filtered` khi bị tường lửa cô lập).
- `11_live_nmap_alert_block_button.png`: Đợt kiểm thử ngày 03/12/2026 (`192.168.1.136`, sau PR #44), Popup hiển thị đầy đủ IP và nút `Block IP Now` (`81 pkts/s`, `19 flows`, `+4,7 MB ΔRAM`).
- `12_blocked_ips_tab_macos.png`: Thẻ `Blocked IPs` trong Preferences hiển thị IP `192.168.1.136` đang `Blocked` (`PortScan (3 ports)` lúc `23:39:35 03/12/2026`) cùng nút `Unblock` và lịch sử `192.168.1.132`.
- `13_live_network_secure_macos.png`: Popup trở lại trạng thái `NETWORK SECURE` (`12 pkts/s`, `12 flows`, `+0,0 MB ΔRAM`) sau khi cô lập IP.
