# Thư Mục Ảnh Chụp Kiểm Định EdgeGuard NIDS (`docs/screenshots/`)

Danh mục 15 ảnh chụp trực tiếp trên thiết bị thật (100% giao diện tiếng Anh) theo đúng kịch bản hoàn chỉnh từ khởi động, giám sát ba màu radar, cấu hình Preferences đến phát hiện quét `nmap`, giữ cảnh báo 30 giây, chặn tường lửa và gỡ chặn qua Wi-Fi:

## 1. Giao Diện Ba Trạng Thái Radar, Tạm Dừng & Cài Đặt Preferences (`01` - `07`)
- `01_popup_network_secure.png`: Popup trạng thái `NETWORK SECURE` (radar xanh lục, `64 pkts/s`, `120 flows`, `+58,4 MB ΔRAM`).
- `02_popup_monitoring_flows.png`: Popup trạng thái `MONITORING FLOWS` (radar vàng cam, `95 pkts/s`, `121 flows`, `+51,2 MB ΔRAM`).
- `03_popup_protection_paused.png`: Popup trạng thái tạm dừng bảo vệ `PROTECTION PAUSED` (radar xám, `0 pkts/s`, `120 flows`).
- `04_preferences_general.png`: Cửa sổ Preferences - thẻ `General` (`en0 · Wi-Fi (192.168.1.164)`, `Standard (3 flows / 3s)`, `English (en)`).
- `05_preferences_forensic_benign.png`: Thẻ `Forensic Logs` ở lưu lượng bình thường (`Total flows recorded: 40 | Displayed: 40`, `BENIGN 100.0%`).
- `06_preferences_feedback.png`: Thẻ `Feedback`.
- `07_preferences_advanced.png`: Thẻ `Advanced` (`Statistics`, `Split Tunnel`, `Test Probe`, `Test Attack`, `Quit EdgeGuard`).

## 2. Kịch Bản Tấn Công `nmap` Thật Qua Wi-Fi, Giữ Alert 30s, Chặn & Gỡ Chặn (`08` - `15`)
- `08_windows_nmap_filtered_terminal.png`: Terminal Windows 11 chạy `nmap -sT -Pn -p 22,80,443,8000-8020 192.168.1.164` (`12,75 s`, toàn bộ `24/24` cổng chuyển `filtered` khi bị tường lửa cô lập).
- `09_live_nmap_alert_block_button.png`: Popup bật cảnh báo `INTRUSION ALERT!` (radar đỏ) khi phát hiện `PortScan` từ IP `192.168.1.136` kèm nút `Block IP Now` (`19 pkts/s`, `15 flows`, `+37,5 MB ΔRAM`).
- `10_live_alert_hold_30s_secure.png`: Popup quay lại trạng thái `NETWORK SECURE` nhưng vẫn giữ thẻ cảnh báo đỏ `PortScan detected from IP: 192.168.1.136` + nút `Block IP Now` trong cửa sổ giữ 30 giây (`00:00:35`).
- `11_live_popup_ip_isolated_blocked.png`: Popup sau khi bấm chặn thành công (`PortScan detected from IP: 192.168.1.189` -> nút chuyển sang `IP Isolated (Blocked)`, `64 pkts/s`, `118 flows`, `+21,5 MB ΔRAM`).
- `12_live_blocked_ips_active.png`: Thẻ `Blocked IPs` ghi nhận IP `192.168.1.136` (`desktop-...`, `16:23:52 04/12/2026`) đang ở trạng thái `Blocked` (`Active blocks: 1 | Total history: 11`, `PortScan (3 ports)`) cùng nút `Unblock`.
- `13_live_blocked_ips_unblocked.png`: Thẻ `Blocked IPs` sau khi thao tác `Unblock` (`Active blocks: 0 | Total history: 9`, ghi nhận mốc `Unblocked (23:40:06)` và `Unblocked (00:28:30)` ngày `03/12/2026` cùng lịch sử `02/12/2026`).
- `14_live_forensic_all_with_portscan.png`: Thẻ `Forensic Logs` (`All Verdicts`, `Total flows recorded: 100`) hiển thị lưu lượng bình thường xen kẽ các luồng `PORTSCAN` từ `192.168.1.136 -> 192.168.1.164` (`70.5% - 81.0%`).
- `15_live_forensic_threats_only.png`: Thẻ `Forensic Logs` bật bộ lọc `Threats Only (PortScan)` (`Total flows recorded: 110 | Displayed: 41`), lọc riêng các luồng tấn công từ `192.168.1.136`.
