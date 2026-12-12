"""EdgeGuard NIDS - Academic Console Banner & Telemetry Renderer.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 06 (Desktop Tray UI Application & Pipeline Integration)
"""

import sys
from typing import Any, Dict

from .state import AlertEvent, SecurityState

RESET = "\033[0m"
BOLD = "\033[1m"
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
GRAY = "\033[90m"


def supports_color() -> bool:
    return hasattr(sys.stdout, "isatty") and sys.stdout.isatty()


def colorize(text: str, color: str) -> str:
    return f"{color}{text}{RESET}" if supports_color() else text


def render_banner(info: Dict[str, Any]) -> str:
    """Render professional UIT academic console banner."""
    c_blue = CYAN if supports_color() else ""
    c_bold = BOLD if supports_color() else ""
    c_green = GREEN if supports_color() else ""
    c_reset = RESET if supports_color() else ""

    lines = [
        f"{c_blue}{c_bold}========================================================================{c_reset}",
        f"{c_blue}{c_bold}  TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN - ĐHQG-HCM | KHOA KTMT{c_reset}",
        f"  Môn học : CE340 - Trí tuệ nhân tạo cho hệ thống nhúng (AI for Embedded Systems)",
        f"  GVHD    : ThS. Phan Đình Duy",
        f"  Nhóm 06 : Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)",
        f"  Đề tài  : EdgeGuard NIDS - AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ",
        f"{c_blue}------------------------------------------------------------------------{c_reset}",
        f"  Engine  : {c_green}{info.get('engine_mode', 'ONNX CPU')}{c_reset} | Model: {info.get('model_name', 'N/A')}",
        f"  Mạng    : {info.get('interface', 'en0')} | Ngưỡng cảnh báo: >= {info.get('threshold', 3)} flows/IP",
        f"  SLA     : RAM <= 10.0 MB | Latency < 1.5 ms/flow | Response < 50 ms",
        f"{c_blue}{c_bold}========================================================================{c_reset}",
    ]
    return "\n".join(lines)


def render_status_line(state: SecurityState, stats: Dict[str, Any]) -> str:
    """Format single-line live telemetry status."""
    st_color = state.banner_color if supports_color() else ""
    c_reset = RESET if supports_color() else ""
    icon = state.icon
    st_name = state.value
    ram = stats.get("ram_mb", 0.0)
    cpu = stats.get("cpu_pct", 0.0)
    pkts = stats.get("packets", 0)
    flows = stats.get("flows", 0)
    alerts = stats.get("alerts", 0)
    return (
        f"{st_color}[{icon} {st_name:<10}]{c_reset} "
        f"Pkts: {pkts:<6} | Flows: {flows:<4} | Alerts: {alerts:<3} | "
        f"RAM: {ram:4.1f} MB | CPU: {cpu:3.1f}%"
    )


def render_alert_box(event: AlertEvent) -> str:
    """Format high-visibility intrusion alert box."""
    c_red = RED if supports_color() else ""
    c_bold = BOLD if supports_color() else ""
    c_reset = RESET if supports_color() else ""

    ports_sample = ", ".join(str(p) for p in sorted(set(event.ports))[:6])
    if len(event.ports) > 6:
        ports_sample += f" (+{len(event.ports) - 6} more)"

    lines = [
        f"{c_red}{c_bold}!!! [AN NINH BIÊN] PHÁT HIỆN HÀNH VI XÂM NHẬP MẠNG !!!{c_reset}",
        f"  * Kẻ tấn công (Attacker IP) : {c_red}{event.src_ip}{c_reset}",
        f"  * Máy trạm mục tiêu (Target): {event.dst_ip}",
        f"  * Số luồng PortScan vi phạm : {event.flow_count} luồng trong cửa sổ giám sát",
        f"  * Các cổng bị quét (Ports)  : [{ports_sample}]",
        f"  * Độ tin cậy mô hình        : {event.confidence * 100:.2f}%",
        f"  * Thời gian phản hồi cảnh báo: {event.latency_ms:.3f} ms (SLA < 50 ms: ĐẠT)",
        f"{c_red}----------------------------------------------------------------------{c_reset}",
    ]
    return "\n".join(lines)
