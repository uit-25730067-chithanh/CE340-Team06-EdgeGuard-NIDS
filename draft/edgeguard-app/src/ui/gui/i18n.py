"""Internationalization (i18n) Engine for EdgeGuard NIDS.

Provides localized UI strings for Vietnamese (vi) and English (en).
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from typing import Any, Dict

DEFAULT_LANGUAGE = "vi"

TRANSLATIONS: Dict[str, Dict[str, str]] = {
    "vi": {
        "app_title": "EdgeGuard NIDS",
        "app_subtitle": "Lá Chắn Wi-Fi Công Cộng",
        "state_secure": "MẠNG AN TOÀN",
        "tagline_secure": "Lá chắn Wi-Fi công cộng đang hoạt động.",
        "state_monitoring": "ĐANG GIÁM SÁT LUỒNG",
        "tagline_monitoring": "Đang phân tích lưu lượng và rà quét...",
        "state_alert": "CẢNH BÁO XÂM NHẬP!",
        "tagline_alert": "Phát hiện hành vi quét cổng nguy hiểm!",
        "state_paused": "ĐÃ TẠM DỪNG BẢO VỆ",
        "tagline_paused": "Lá chắn Wi-Fi công cộng đã tạm dừng.",
        "pause_guard": "Tạm Dừng Bảo Vệ",
        "resume_guard": "Bật Bảo Vệ Ngay",
        "block_now": "Chặn IP Ngay",
        "blocked": "Đã Cô Lập IP (Chặn)",
        "blocking": "Đang Chặn...",
        "no_threat": "Không phát hiện nguy cơ xâm nhập.",
        "threat_detected": "Phát hiện quét cổng từ IP: {ip}",
        "forensics_tip": "Mở Nhật Ký Điều Tra (Forensics)",
        "settings_tip": "Cài Đặt Hệ Thống",
        "close_tip": "Đóng",
        "pkts_per_sec": "gói/s",
        "flows_unit": "luồng",
        "uptime_prefix": "Thời gian bảo vệ: ",
        "uptime_paused": "Thời gian bảo vệ: Đã tạm dừng",
        "settings_title": "EdgeGuard NIDS - Cài Đặt Hệ Thống",
        "settings_header": "Cài Đặt Hệ Thống",
        "settings_sub": "Cấu hình giám sát biên & tự động hóa",
        "label_language": "Ngôn ngữ hiển thị (Language):",
        "label_interface": "Giao tiếp mạng giám sát:",
        "label_threshold": "Ngưỡng phát hiện quét cổng:",
        "thresh_standard": "Tiêu chuẩn (3 luồng / 3s)",
        "thresh_sensitive": "Nhạy cao (2 luồng / 3s)",
        "thresh_low": "Thấp (5 luồng / 5s)",
        "chk_auto_block": "Tự động kích hoạt tường lửa cô lập IP kẻ tấn công",
        "chk_desktop_notify": "Bật thông báo hệ điều hành khi có nguy cơ",
        "tab_general": "Giám Sát",
        "tab_forensics": "Nhật Ký Luồng",
        "tab_about": "Thông Tin",
        "tab_support": "Hỗ Trợ",
        "filter_placeholder": "Lọc IP, Cổng, Giao thức...",
        "filter_all": "Tất cả kết luận",
        "filter_threats": "Chỉ mối đe dọa (PortScan)",
        "filter_benign": "Chỉ luồng an toàn (Benign)",
        "btn_export_csv": "Xuất CSV",
        "btn_clear_logs": "Xóa Nhật Ký",
        "btn_popout": "Mở Rộng ↗",
        "support_header": "Hỗ Trợ & Phản Hồi Cộng Đồng",
        "support_desc": "Báo cáo lỗi, đề xuất tính năng mới hoặc truy cập mã nguồn mở dự án.",
        "btn_check_update": "Kiểm Tra Bản Cập Nhật",
        "update_title": "Kiểm Tra Cập Nhật",
        "update_msg": "EdgeGuard NIDS Desktop đang ở phiên bản mới nhất: v1.0.0.",
        "btn_save": "Lưu Cài Đặt",
        "btn_close": "Đóng",
        "btn_feedback": "Góp Ý && Báo Lỗi",
        "btn_repo": "Kho Mã Nguồn",
        "btn_quit": "Thoát Ứng Dụng",
        "about_desc": "Hệ thống AI biên phát hiện xâm nhập mạng cục bộ tại card mạng.",
        "about_course": "CE340 - Trí tuệ nhân tạo cho hệ thống nhúng (UIT)",
        "about_team": "Nhóm 06: Đặng Chí Thanh & Bùi Thị Mỷ Cẩm (GVHD: ThS. Phan Đình Duy)",
        "about_version": "Bản phát hành: v1.0.0 (100% On-Device CPU INT8 ONNX)",
    },
    "en": {
        "app_title": "EdgeGuard NIDS",
        "app_subtitle": "Public Wi-Fi Shield",
        "state_secure": "NETWORK SECURE",
        "tagline_secure": "Public Wi-Fi defense is active.",
        "state_monitoring": "MONITORING FLOWS",
        "tagline_monitoring": "Analyzing network flows and traffic...",
        "state_alert": "INTRUSION ALERT!",
        "tagline_alert": "PortScan reconnaissance detected!",
        "state_paused": "PROTECTION PAUSED",
        "tagline_paused": "Public Wi-Fi shield is temporarily paused.",
        "pause_guard": "Pause Protection",
        "resume_guard": "Resume Protection",
        "block_now": "Block IP Now",
        "blocked": "IP Isolated (Blocked)",
        "blocking": "Blocking...",
        "no_threat": "No intrusion threats detected.",
        "threat_detected": "PortScan detected from IP: {ip}",
        "forensics_tip": "Open Forensic Investigation Log",
        "settings_tip": "System Settings",
        "close_tip": "Close",
        "pkts_per_sec": "pkts/s",
        "flows_unit": "flows",
        "uptime_prefix": "Active protection: ",
        "uptime_paused": "Active protection: Paused",
        "settings_title": "EdgeGuard NIDS - System Settings",
        "settings_header": "System Settings",
        "settings_sub": "Edge monitoring & automation configuration",
        "label_language": "Interface Language:",
        "label_interface": "Monitored Network Adapter:",
        "label_threshold": "PortScan Detection Sensitivity:",
        "thresh_standard": "Standard (3 flows / 3s)",
        "thresh_sensitive": "High Sensitivity (2 flows / 3s)",
        "thresh_low": "Low (5 flows / 5s)",
        "chk_auto_block": "Auto-isolate attacker IP via system firewall",
        "chk_desktop_notify": "Display desktop notifications upon alerts",
        "tab_general": "Monitoring",
        "tab_forensics": "Flow Logs",
        "tab_about": "About",
        "tab_support": "Support",
        "filter_placeholder": "Filter IP, Port, Protocol...",
        "filter_all": "All Verdicts",
        "filter_threats": "Threats Only (PortScan)",
        "filter_benign": "Benign Only",
        "btn_export_csv": "Export CSV",
        "btn_clear_logs": "Clear Logs",
        "btn_popout": "Pop Out ↗",
        "support_header": "Community Support & Feedback",
        "support_desc": "Report bugs, propose features, or view open-source project repository.",
        "btn_check_update": "Check for Updates",
        "update_title": "Check for Updates",
        "update_msg": "EdgeGuard NIDS Desktop is up-to-date: v1.0.0.",
        "btn_save": "Save Settings",
        "btn_close": "Close",
        "btn_feedback": "Send Feedback",
        "btn_repo": "Source Repository",
        "btn_quit": "Quit EdgeGuard",
        "about_desc": "On-device real-time network intrusion detection system.",
        "about_course": "CE340 - AI for Embedded Systems (UIT)",
        "about_team": "Team 06: Dang Chi Thanh & Bui Thi My Cam (Advisor: Phan Dinh Duy, M.Sc.)",
        "about_version": "Release: v1.0.0 (100% On-Device CPU INT8 ONNX)",
    }
}

_current_language = DEFAULT_LANGUAGE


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
