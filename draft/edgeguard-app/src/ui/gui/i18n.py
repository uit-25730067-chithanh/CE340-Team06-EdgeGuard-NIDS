"""Internationalization (i18n) Engine for EdgeGuard NIDS.

Provides comprehensive localized UI strings for Vietnamese (vi) and English (en).
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067) & Bui Thi My Cam (25730013).
"""

from typing import Any, Dict

DEFAULT_LANGUAGE = "vi"

TRANSLATIONS: Dict[str, Dict[str, str]] = {
    "vi": {
        "app_title": "EdgeGuard NIDS", "app_subtitle": "Bảo Vệ Mạng Wi-Fi Công Cộng",
        "state_secure": "MẠNG AN TOÀN", "tagline_secure": "Hệ thống bảo vệ Wi-Fi công cộng đang hoạt động.",
        "state_monitoring": "ĐANG GIÁM SÁT LUỒNG", "tagline_monitoring": "Đang phân tích lưu lượng và rà quét...",
        "state_alert": "CẢNH BÁO XÂM NHẬP!", "tagline_alert": "Phát hiện hành vi quét cổng nguy hiểm!",
        "state_paused": "ĐÃ TẠM DỪNG BẢO VỆ", "tagline_paused": "Chế độ bảo vệ mạng Wi-Fi đã tạm dừng.",
        "pause_guard": "Tạm Dừng Bảo Vệ", "resume_guard": "Bật Bảo Vệ Ngay",
        "block_now": "Chặn IP Ngay", "blocked": "Đã Cô Lập IP (Chặn)", "blocking": "Đang Chặn...", "block_failed": "Chặn Thất Bại (Cần Root)",
        "no_threat": "Không phát hiện nguy cơ xâm nhập.", "threat_detected": "Phát hiện quét cổng từ IP: {ip}",
        "forensics_tip": "Mở Nhật Ký Điều Tra (Forensics)", "settings_tip": "Cài Đặt Hệ Thống", "close_tip": "Đóng",
        "simulate_attack_tip": "Thử nghiệm phát hiện tấn công rà quét cổng (PortScan)",
        "pkts_per_sec": "gói/s", "flows_unit": "luồng",
        "uptime_prefix": "Thời gian bảo vệ: ", "uptime_paused": "Thời gian bảo vệ: Đã tạm dừng",
        "settings_title": "EdgeGuard NIDS - Cài Đặt Hệ Thống", "settings_header": "Cài Đặt Hệ Thống",
        "settings_sub": "Cấu hình giám sát biên & tự động hóa",
        "label_language": "Ngôn ngữ hiển thị (Language):", "label_interface": "Giao tiếp mạng giám sát:",
        "label_threshold": "Ngưỡng phát hiện quét cổng:", "thresh_standard": "Tiêu chuẩn (3 luồng / 3s)",
        "thresh_sensitive": "Nhạy cao (2 luồng / 3s)", "thresh_low": "Thấp (5 luồng / 5s)",
        "chk_auto_block": "Tự động kích hoạt tường lửa cô lập IP kẻ tấn công",
        "chk_desktop_notify": "Bật thông báo hệ điều hành khi có nguy cơ",
        "tab_general": "Cấu Hình", "tab_forensics": "Nhật Ký", "tab_blocked": "IP Đã Chặn", "tab_about": "Nâng Cao", "tab_support": "Phản Hồi",
        "conn_info": "Thông tin kết nối", "your_device": "Thiết bị của bạn",
        "stat_group": "Thống kê hiệu năng", "stat_pkts": "Dữ liệu đã nhận:",
        "stat_threats": "Dữ liệu đã gửi:", "stat_last_alert": "Lần bắt tay gần nhất:",
        "stat_latency": "Độ trễ ước tính:", "stat_loss": "Tỷ lệ thất thoát:",
        "split_tunnel_desc": "Loại trừ một dải địa chỉ IP khỏi sự giám sát của EdgeGuard. Hữu ích cho máy chủ nội bộ tin cậy.",
        "btn_split_tunnel": "Split Tunnel", "split_tunnel_title": "Split Tunnel",
        "split_tunnel_msg": "Dải mạng nội bộ tin cậy 192.168.1.0/24 đã được đưa vào danh sách trắng.",
        "feedback_banner": "Trung tâm hỗ trợ thường xuyên được cập nhật giải đáp. ", "visit_help_center": "Xem tài liệu",
        "launch_at_login": "Khởi động cùng hệ thống", "launch_at_login_desc": "Tự động bật EdgeGuard khi đăng nhập vào Mac.",
        "notify_desc": "Tự động hiển thị cảnh báo khi phát hiện hành vi quét cổng.",
        "filter_placeholder": "Tìm kiếm theo IP, Cổng, Giao thức...", "filter_all": "Tất cả kết luận",
        "filter_threats": "Chỉ mối đe dọa (PortScan)", "filter_benign": "Chỉ luồng an toàn (Benign)",
        "btn_export_csv": "Xuất CSV", "btn_clear_logs": "Xóa Nhật Ký", "btn_popout": "Mở Rộng ↗",
        "forensic_title": "EdgeGuard NIDS - Nhật Ký Điều Tra & Pháp Y Mạng",
        "col_time": "Thời Gian", "col_src": "Nguồn (IP:Cổng)", "col_dst": "Đích (IP:Cổng)",
        "col_proto": "Giao Thức", "col_verdict": "Kết Luận", "col_conf": "Độ Tin Cậy",
        "col_byts": "Lưu Lượng", "col_syn": "Cờ SYN",
        "verdict_portscan": "QUÉT CỔNG (PortScan)", "verdict_benign": "AN TOÀN (Benign)",
        "verdict_outbound_portscan": "NGOẠI LỆ (Outbound)",
        "chk_log_queries": "Ghi nhận nhật ký mạng",
        "stats_flows": "Tổng số luồng ghi nhận: {total} | Đang hiển thị: {shown}",
        "csv_filter": "Tệp CSV (*.csv)", "conn_status_active": "EdgeGuard Đang Hoạt Động (1D-CNN INT8)",
        "stat_pkts_val": "4,22 GB (1.420.891 gói tin)", "stat_threats_val": "35,99 GB (42 luồng PortScan)",
        "stat_loss_val": "0.00% (Độ chính xác: 99.4%)",
        "notify_warn_title": "[EdgeGuard] Nghi Vấn Rà Quét Luồng Mạng",
        "notify_warn_body": "Phát hiện hành vi thăm dò cổng từ IP {ip} (Trạng thái: Giám sát)",
        "notify_alert_title": "[EdgeGuard] CẢNH BÁO XÂM NHẬP!",
        "notify_alert_body": "Phát hiện hành vi quét cổng bất thường từ IP {ip} ({count} luồng dồn dập)",
        "action_forensics": "Nhật Ký Điều Tra", "action_settings": "Cài Đặt Hệ Thống",
        "action_pause": "Tạm Dừng Bảo Vệ", "action_resume": "Bật Bảo Vệ Ngay", "action_quit": "Thoát EdgeGuard",
        "tray_started_msg": "Hệ thống giám sát Wi-Fi đã khởi động trên khay hệ thống.",
        "btn_check_update": "Kiểm Tra Bản Cập Nhật", "update_title": "Kiểm Tra Cập Nhật",
        "update_msg": "EdgeGuard NIDS Desktop đang ở phiên bản mới nhất: v1.0.0.",
        "btn_save": "Lưu Cài Đặt", "btn_close": "Đóng", "btn_repo": "Mã Nguồn", "btn_docs": "Tài Liệu",
        "btn_quit": "Thoát EdgeGuard", "test_warn_btn": "⚡ Thử Thăm Dò (Vàng)", "test_attack_btn": "🚨 Thử Tấn Công (Đỏ)",
        "about_course": "Đồ án CE340 - Trí tuệ nhân tạo cho hệ thống nhúng (UIT). Đặng Chí Thanh & Bùi Thị Mỷ Cẩm.",
        "about_team": "Nhóm 06: Đặng Chí Thanh & Bùi Thị Mỷ Cẩm - GVHD: ThS. Phan Đình Duy",
        "blocked_col_ip": "Địa Chỉ IP", "blocked_col_device": "Thiết Bị / Hostname", "blocked_col_time": "Thời Điểm Chặn",
        "blocked_col_reason": "Lý Do / Cổng", "blocked_col_status": "Trạng Thái", "blocked_col_action": "Thao Tác",
        "btn_unblock": "Gỡ Chặn", "btn_unblock_all": "Gỡ Chặn Tất Cả", "btn_refresh": "Làm Mới",
        "blocked_status_active": "Đang Chặn", "blocked_status_unblocked": "Đã Gỡ ({ts})",
        "blocked_summary": "Đang chặn: {active} IP | Tổng lịch sử: {total} lượt",
    },
    "en": {
        "app_title": "EdgeGuard NIDS", "app_subtitle": "Public Wi-Fi Shield",
        "state_secure": "NETWORK SECURE", "tagline_secure": "Public Wi-Fi defense is active.",
        "state_monitoring": "MONITORING FLOWS", "tagline_monitoring": "Analyzing network flows and traffic...",
        "state_alert": "INTRUSION ALERT!", "tagline_alert": "PortScan reconnaissance detected!",
        "state_paused": "PROTECTION PAUSED", "tagline_paused": "Public Wi-Fi defense is temporarily paused.",
        "pause_guard": "Pause Protection", "resume_guard": "Resume Protection",
        "block_now": "Block IP Now", "blocked": "IP Isolated (Blocked)", "blocking": "Blocking...", "block_failed": "Block Failed (Need Root)",
        "no_threat": "No intrusion threats detected.", "threat_detected": "PortScan detected from IP: {ip}",
        "forensics_tip": "Open Forensic Investigation Log", "settings_tip": "System Settings", "close_tip": "Close",
        "simulate_attack_tip": "Test simulated PortScan intrusion attack",
        "pkts_per_sec": "pkts/s", "flows_unit": "flows",
        "uptime_prefix": "Active protection: ", "uptime_paused": "Active protection: Paused",
        "settings_title": "EdgeGuard NIDS - System Settings", "settings_header": "System Settings",
        "settings_sub": "Edge monitoring & automation configuration",
        "label_language": "Interface Language:", "label_interface": "Monitored Network Adapter:",
        "label_threshold": "PortScan Detection Sensitivity:", "thresh_standard": "Standard (3 flows / 3s)",
        "thresh_sensitive": "High Sensitivity (2 flows / 3s)", "thresh_low": "Low (5 flows / 5s)",
        "chk_auto_block": "Auto-isolate attacker IP via system firewall",
        "chk_desktop_notify": "Display desktop notifications upon alerts",
        "tab_general": "General", "tab_forensics": "Forensic Logs", "tab_blocked": "Blocked IPs", "tab_about": "Advanced", "tab_support": "Feedback",
        "conn_info": "Connectivity information", "your_device": "Your device",
        "stat_group": "Statistics", "stat_pkts": "Data received:",
        "stat_threats": "Data sent:", "stat_last_alert": "Latest handshake:",
        "stat_latency": "Estimated latency:", "stat_loss": "Estimated loss:",
        "split_tunnel_desc": "Exclude an IP address, or range of IP addresses from EdgeGuard NIDS inspection.",
        "btn_split_tunnel": "Split Tunnel", "split_tunnel_title": "Split Tunnel",
        "split_tunnel_msg": "Trusted local CIDR 192.168.1.0/24 whitelisted.",
        "feedback_banner": "Our Help Center is regularly updated with answers to common questions. ", "visit_help_center": "Visit Help Center",
        "launch_at_login": "Launch at login", "launch_at_login_desc": "Automatically start EdgeGuard when you login to your Mac.",
        "notify_desc": "Automatically display security alerts when threats are detected.",
        "filter_placeholder": "Search by IP, Port, Protocol...", "filter_all": "All Verdicts",
        "filter_threats": "Threats Only (PortScan)", "filter_benign": "Benign Only",
        "btn_export_csv": "Export CSV", "btn_clear_logs": "Clear Logs", "btn_popout": "Pop Out ↗",
        "forensic_title": "EdgeGuard NIDS - Forensic Flow Investigation",
        "col_time": "Time", "col_src": "Source (IP:Port)", "col_dst": "Destination (IP:Port)",
        "col_proto": "Protocol", "col_verdict": "Verdict", "col_conf": "Confidence",
        "col_byts": "Throughput", "col_syn": "SYN Flags",
        "verdict_portscan": "PORTSCAN (Attack)", "verdict_benign": "BENIGN (Normal)",
        "verdict_outbound_portscan": "OUTBOUND (Ignored)",
        "chk_log_queries": "Log network queries",
        "stats_flows": "Total flows recorded: {total} | Displayed: {shown}",
        "csv_filter": "CSV Files (*.csv)", "conn_status_active": "EdgeGuard Active (1D-CNN INT8)",
        "stat_pkts_val": "4.22 GB (1,420,891 packets)", "stat_threats_val": "35.99 GB (42 PortScan flows)",
        "stat_loss_val": "0.00% (Accuracy: 99.4%)",
        "notify_warn_title": "[EdgeGuard] Network Reconnaissance Probe",
        "notify_warn_body": "Port probing activity detected from IP {ip} (Status: Monitoring)",
        "notify_alert_title": "[EdgeGuard] INTRUSION ALERT!",
        "notify_alert_body": "PortScan reconnaissance detected from IP {ip} ({count} abnormal flows)",
        "action_forensics": "Forensic Logs", "action_settings": "Settings",
        "action_pause": "Pause Protection", "action_resume": "Resume Protection", "action_quit": "Quit EdgeGuard",
        "tray_started_msg": "EdgeGuard Wi-Fi protection is active in system tray.",
        "btn_check_update": "Check for Updates", "update_title": "Check for Updates",
        "update_msg": "EdgeGuard NIDS Desktop is up-to-date: v1.0.0.",
        "btn_save": "Save Settings", "btn_close": "Close", "btn_repo": "GitHub", "btn_docs": "Docs",
        "btn_quit": "Quit EdgeGuard", "test_warn_btn": "⚡ Test Probe (Warning)", "test_attack_btn": "🚨 Test Attack (Alert)",
        "about_course": "CE340 - AI for Embedded Systems (UIT). Dang Chi Thanh & Bui Thi My Cam.",
        "about_team": "Team 06: Dang Chi Thanh & Bui Thi My Cam - Supervisor: ThS. Phan Dinh Duy",
        "blocked_col_ip": "IP Address", "blocked_col_device": "Device / Hostname", "blocked_col_time": "Blocked At",
        "blocked_col_reason": "Reason / Ports", "blocked_col_status": "Status", "blocked_col_action": "Action",
        "btn_unblock": "Unblock", "btn_unblock_all": "Unblock All", "btn_refresh": "Refresh",
        "blocked_status_active": "Blocked", "blocked_status_unblocked": "Unblocked ({ts})",
        "blocked_summary": "Active blocks: {active} | Total history: {total}",
    }
}


def _resolve_initial_language() -> str:
    try:
        try:
            from ...settings_manager import load_user_settings
        except (ImportError, ValueError):
            from src.settings_manager import load_user_settings
        return load_user_settings().get("language", DEFAULT_LANGUAGE)
    except Exception:
        return DEFAULT_LANGUAGE


_current_language = _resolve_initial_language()


def set_language(lang: str) -> None:
    """Set global active language."""
    global _current_language
    if lang in TRANSLATIONS:
        _current_language = lang


def get_language() -> str:
    """Get global active language code."""
    return _current_language


get_current_language = get_language


def tr(key: str, lang: str = None, **kwargs: Any) -> str:
    """Retrieve translated string with optional interpolation."""
    active = lang or _current_language
    text = TRANSLATIONS.get(active, {}).get(key) or TRANSLATIONS["vi"].get(key, key)
    if kwargs:
        try:
            return text.format(**kwargs)
        except Exception:
            return text
    return text


def resolve_forensic_verdict(record: Dict[str, Any]) -> tuple:
    """Return (is_threat, display_text, color_hex) for a forensic flow record."""
    is_portscan = str(record.get("verdict", "BENIGN")).upper() == "PORTSCAN"
    if is_portscan and not bool(record.get("outbound", False)):
        return True, tr("verdict_portscan"), "#EF4444"
    if is_portscan:
        return False, tr("verdict_outbound_portscan"), "#64748B"
    return False, tr("verdict_benign"), "#10B981"
