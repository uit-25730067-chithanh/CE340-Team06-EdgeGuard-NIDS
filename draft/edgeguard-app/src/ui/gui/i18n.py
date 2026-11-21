"""Internationalization (i18n) Engine for EdgeGuard NIDS.

Provides localized UI strings for Vietnamese (vi) and English (en).
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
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
        "block_now": "Chặn IP Ngay", "blocked": "Đã Cô Lập IP (Chặn)", "blocking": "Đang Chặn...",
        "no_threat": "Không phát hiện nguy cơ xâm nhập.", "threat_detected": "Phát hiện quét cổng từ IP: {ip}",
        "forensics_tip": "Mở Nhật Ký Điều Tra (Forensics)", "settings_tip": "Cài Đặt Hệ Thống", "close_tip": "Đóng",
        "simulate_attack_tip": "Thử nghiệm phát hiện tấn công rà quét cổng (PortScan)",
        "pkts_per_sec": "gói/s", "flows_unit": "luồng",
        "uptime_prefix": "Thời gian bảo vệ: ", "uptime_paused": "Thời gian bảo vệ: Đã tạm dừng",
        "settings_title": "EdgeGuard NIDS - Cài Đặt Hệ Thống", "settings_header": "Cài Đặt Hệ Thống",
        "settings_sub": "Cấu hình giám sát biên & tự động hóa",
        "label_language": "Ngôn ngữ hiển thị (Language):",
        "label_interface": "Giao tiếp mạng giám sát:",
        "label_threshold": "Ngưỡng phát hiện quét cổng:",
        "thresh_standard": "Tiêu chuẩn (3 luồng / 3s)",
        "thresh_sensitive": "Nhạy cao (2 luồng / 3s)",
        "thresh_low": "Thấp (5 luồng / 5s)",
        "chk_auto_block": "Tự động kích hoạt tường lửa cô lập IP kẻ tấn công",
        "chk_desktop_notify": "Bật thông báo hệ điều hành khi có nguy cơ",
        "tab_general": "Cấu Hình", "tab_forensics": "Nhật Ký",
        "tab_about": "Nâng Cao", "tab_support": "Phản Hồi",
        "conn_info": "Thông tin kết nối", "your_device": "Thiết bị của bạn",
        "stat_group": "Thống kê hiệu năng", "stat_pkts": "Gói tin kiểm tra:",
        "stat_threats": "Tấn công đã chặn:", "stat_last_alert": "Cảnh báo gần nhất:",
        "stat_latency": "Độ trễ suy luận AI:", "stat_loss": "Tỷ lệ nhận diện đúng:",
        "split_tunnel_desc": "Loại trừ một dải địa chỉ IP khỏi sự giám sát của EdgeGuard. Hữu ích cho các máy chủ nội bộ tin cậy.",
        "btn_split_tunnel": "Split Tunnel",
        "feedback_banner": "Trung tâm hỗ trợ thường xuyên được cập nhật giải đáp. ",
        "visit_help_center": "Xem tài liệu",
        "launch_at_login": "Khởi động cùng hệ thống",
        "launch_at_login_desc": "Tự động bật EdgeGuard khi bạn đăng nhập vào Mac.",
        "notify_desc": "Tự động hiển thị cảnh báo khi phát hiện hành vi quét cổng.",
        "filter_placeholder": "Tìm kiếm theo IP, Cổng, Giao thức...", "filter_all": "Tất cả kết luận",
        "filter_threats": "Chỉ mối đe dọa (PortScan)", "filter_benign": "Chỉ luồng an toàn (Benign)",
        "btn_export_csv": "Xuất CSV", "btn_clear_logs": "Xóa Nhật Ký", "btn_popout": "Mở Rộng ↗",
        "card_engine": "Mạng & Động Cơ AI", "card_system": "Tùy Chọn Hệ Thống",
        "feedback_header": "Phản Hồi & Đóng Góp Ý Kiến",
        "feedback_desc": "Đóng góp ý kiến hoặc báo cáo sự cố để nâng cấp hệ thống EdgeGuard NIDS.",
        "feedback_email": "Địa chỉ email:", "feedback_email_ph": "nhap_email@uit.edu.vn",
        "feedback_subject": "Chủ đề:", "feedback_subject_ph": "Tóm tắt ngắn gọn vấn đề hoặc đề xuất",
        "feedback_body": "Mô tả chi tiết:", "feedback_body_ph": "Mô tả chi tiết sự cố hoặc gợi ý cải tiến...",
        "feedback_share_debug": "Chia sẻ thông tin chẩn đoán kỹ thuật",
        "feedback_view_logs": "Xem Nhật Ký", "feedback_submit": "Gửi Phản Hồi",
        "feedback_success_title": "Phản Hồi Đã Được Ghi Nhận",
        "feedback_success_msg": "Cảm ơn bạn! Thông tin đóng góp đã được tiếp nhận để nâng cấp EdgeGuard NIDS.",
        "btn_check_update": "Kiểm Tra Bản Cập Nhật", "update_title": "Kiểm Tra Cập Nhật",
        "update_msg": "EdgeGuard NIDS Desktop đang ở phiên bản mới nhất: v1.0.0.",
        "btn_save": "Lưu Cài Đặt", "btn_close": "Đóng", "btn_feedback": "Góp Ý && Báo Lỗi",
        "btn_repo": "Kho Mã Nguồn GitHub", "btn_docs": "Đặc Tả Kiến Trúc",
        "btn_license": "Giấy Phép MIT", "btn_quit": "Thoát Ứng Dụng EdgeGuard",
        "about_desc": "Hệ thống AI biên phát hiện xâm nhập mạng cục bộ tại card mạng (Wi-Fi Cafe Guard).",
        "about_course": "CE340 - Trí tuệ nhân tạo cho hệ thống nhúng (UIT)",
        "about_team": "Nhóm 06: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013) - GVHD: ThS. Phan Đình Duy",
        "about_specs": "Kiến trúc: 1D-CNN INT8 Quantized on ONNX Runtime CPU (<0.5ms SLA)",
        "about_version": "Bản phát hành: v1.0.0 (100% On-Device CPU INT8 ONNX)",
        "about_copyright": "Bản quyền © 2026 Nhóm 06 CE340 - UIT.",
    },
    "en": {
        "app_title": "EdgeGuard NIDS", "app_subtitle": "Public Wi-Fi Shield",
        "state_secure": "NETWORK SECURE", "tagline_secure": "Public Wi-Fi defense is active.",
        "state_monitoring": "MONITORING FLOWS", "tagline_monitoring": "Analyzing network flows and traffic...",
        "state_alert": "INTRUSION ALERT!", "tagline_alert": "PortScan reconnaissance detected!",
        "state_paused": "PROTECTION PAUSED", "tagline_paused": "Public Wi-Fi shield is temporarily paused.",
        "pause_guard": "Pause Protection", "resume_guard": "Resume Protection",
        "block_now": "Block IP Now", "blocked": "IP Isolated (Blocked)", "blocking": "Blocking...",
        "no_threat": "No intrusion threats detected.", "threat_detected": "PortScan detected from IP: {ip}",
        "forensics_tip": "Open Forensic Investigation Log", "settings_tip": "System Settings", "close_tip": "Close",
        "simulate_attack_tip": "Test simulated PortScan intrusion attack",
        "pkts_per_sec": "pkts/s", "flows_unit": "flows",
        "uptime_prefix": "Active protection: ", "uptime_paused": "Active protection: Paused",
        "settings_title": "EdgeGuard NIDS - System Settings", "settings_header": "System Settings",
        "settings_sub": "Edge monitoring & automation configuration",
        "label_language": "Interface Language:",
        "label_interface": "Monitored Network Adapter:",
        "label_threshold": "PortScan Detection Sensitivity:",
        "thresh_standard": "Standard (3 flows / 3s)",
        "thresh_sensitive": "High Sensitivity (2 flows / 3s)",
        "thresh_low": "Low (5 flows / 5s)",
        "chk_auto_block": "Auto-isolate attacker IP via system firewall",
        "chk_desktop_notify": "Display desktop notifications upon alerts",
        "tab_general": "General", "tab_forensics": "DNS Logs",
        "tab_about": "Advanced", "tab_support": "Feedback",
        "conn_info": "Connectivity information", "your_device": "Your device",
        "stat_group": "Statistics", "stat_pkts": "Data inspected:",
        "stat_threats": "Attacks mitigated:", "stat_last_alert": "Latest handshake:",
        "stat_latency": "Estimated latency:", "stat_loss": "Detection accuracy:",
        "split_tunnel_desc": "Exclude an IP address, or range of IP addresses from EdgeGuard NIDS inspection.",
        "btn_split_tunnel": "Split Tunnel",
        "feedback_banner": "Our Help Center is regularly updated with answers to common questions. ",
        "visit_help_center": "Visit Help Center",
        "launch_at_login": "Launch at login",
        "launch_at_login_desc": "Automatically start EdgeGuard when you login to your Mac.",
        "notify_desc": "Automatically display security alerts when threats are detected.",
        "filter_placeholder": "Search by IP, Port, Protocol...", "filter_all": "All Verdicts",
        "filter_threats": "Threats Only (PortScan)", "filter_benign": "Benign Only",
        "btn_export_csv": "Export CSV", "btn_clear_logs": "Clear Logs", "btn_popout": "Pop Out ↗",
        "card_engine": "Network & AI Engine", "card_system": "System Preferences",
        "feedback_header": "Feedback & Issue Reporting",
        "feedback_desc": "Report bugs or submit improvement ideas to elevate EdgeGuard NIDS.",
        "feedback_email": "Email address:", "feedback_email_ph": "your_email@uit.edu.vn",
        "feedback_subject": "Subject:", "feedback_subject_ph": "Briefly describe the issue or proposal",
        "feedback_body": "Description:", "feedback_body_ph": "Describe the issue or improvement in detail...",
        "feedback_share_debug": "Share technical diagnostic info",
        "feedback_view_logs": "View Logs", "feedback_submit": "Submit Feedback",
        "feedback_success_title": "Feedback Submitted",
        "feedback_success_msg": "Thank you! Your feedback has been recorded to improve EdgeGuard NIDS.",
        "btn_check_update": "Check for Updates", "update_title": "Check for Updates",
        "update_msg": "EdgeGuard NIDS Desktop is up-to-date: v1.0.0.",
        "btn_save": "Save Settings", "btn_close": "Close", "btn_feedback": "Send Feedback",
        "btn_repo": "Source Repository", "btn_docs": "Architecture Specs",
        "btn_license": "MIT License", "btn_quit": "Quit EdgeGuard",
        "about_desc": "On-device real-time network intrusion detection system (Wi-Fi Cafe Guard).",
        "about_course": "CE340 - AI for Embedded Systems (UIT)",
        "about_team": "Team 06: Dang Chi Thanh (25730067) & Bui Thi My Cam (25730013) - Advisor: Phan Dinh Duy, M.Sc.",
        "about_specs": "Architecture: 1D-CNN INT8 Quantized on ONNX Runtime CPU (<0.5ms SLA)",
        "about_version": "Release: v1.0.0 (100% On-Device CPU INT8 ONNX)",
        "about_copyright": "Copyright © 2026 Team 06 CE340 - UIT.",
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
