"""EdgeGuard NIDS - Desktop System Tray Guard Main Entry Point.

Supports both modern Qt Desktop Tray GUI (--gui) and headless CLI daemon (--cli).
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 06 (Desktop Tray UI Application & Pipeline Integration)
"""

import argparse
import os
import signal
import sys
import threading
import time
from typing import Optional

from src.ui.banner import CYAN, colorize, render_alert_box, render_banner, render_status_line
from src.ui.state import AlertEvent, SecurityState
from src.ui.tray_app import TrayApp


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for EdgeGuard NIDS application."""
    parser = argparse.ArgumentParser(
        description="EdgeGuard NIDS - Desktop System Tray Guard & Local AI Intrusion Detection"
    )
    parser.add_argument("--gui", action="store_true", default=False, help="Chạy ở chế độ giao diện đồ họa Desktop Tray GUI")
    parser.add_argument("--cli", action="store_true", default=False, help="Chạy ở chế độ console daemon không đồ họa")
    parser.add_argument("--mode", choices=["int8", "fp32"], default="int8", help="Chế độ mô hình ONNX suy luận")
    parser.add_argument("--simulate", action="store_true", help="Chế độ mô phỏng luồng gói tin phát lại (không cần root)")
    parser.add_argument("--interface", default=None, help="Card mạng lắng nghe gói tin thực tế")
    parser.add_argument("--duration", type=float, default=None, help="Thời gian chạy trước khi tự động dừng an toàn (giây)")
    parser.add_argument("--threshold", type=int, default=3, help="Ngưỡng luồng PortScan để kích hoạt ALERT")
    parser.add_argument("--window", type=float, default=3.0, help="Cửa sổ thời gian gom và đánh giá luồng (giây)")
    parser.add_argument("--live-firewall", action="store_true", default=False, help="Kích hoạt tường lửa thực thi thật (cần root)")
    parser.add_argument("--quiet", action="store_true", help="Tắt hiển thị telemetry trực tiếp")
    return parser.parse_args()


def run_gui_app(args: argparse.Namespace) -> int:
    """Launch PySide6 desktop system tray GUI application."""
    from PySide6.QtCore import QTimer
    from PySide6.QtGui import QFont
    from PySide6.QtWidgets import QApplication
    from src.settings_manager import load_user_settings
    from src.ui.gui.app_controller import AppController
    import platform

    app = QApplication.instance() or QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    app.setFont(QFont(".AppleSystemUIFont" if platform.system() == "Darwin" else "Segoe UI", 13))

    settings = load_user_settings()
    iface = args.interface if args.interface is not None else settings.get("interface", "en0")

    is_frozen = getattr(sys, "frozen", False)
    dry_run = not (getattr(args, "live_firewall", False) or (is_frozen and not args.simulate))
    controller = AppController(
        mode=args.mode, simulate=args.simulate, interface=iface,
        dry_run=dry_run
    )
    stop_requested = False

    def _on_gui_signal(_sig, _frame) -> None:
        nonlocal stop_requested
        stop_requested = True

    signal.signal(signal.SIGINT, _on_gui_signal)
    signal.signal(signal.SIGTERM, _on_gui_signal)
    sig_timer = QTimer()
    sig_timer.timeout.connect(lambda: (sig_timer.stop(), controller.stop()) if stop_requested else None)
    sig_timer.start(200)
    controller.start()

    if args.duration:
        timer = QTimer()
        timer.setSingleShot(True)
        timer.timeout.connect(controller.stop)
        timer.start(int(args.duration * 1000))

    return app.exec()


def run_cli_app(args: argparse.Namespace) -> int:
    """Run lightweight terminal console daemon."""
    from src.settings_manager import load_user_settings
    stop_requested = False

    def handle_signal(sig, frame):
        nonlocal stop_requested
        stop_requested = True

    signal.signal(signal.SIGINT, handle_signal)
    signal.signal(signal.SIGTERM, handle_signal)
    io_lock = threading.Lock()

    def on_alert_handler(event: AlertEvent) -> None:
        with io_lock:
            sys.stdout.write("\r\033[K")
            sys.stdout.write(render_alert_box(event) + "\n")
            sys.stdout.flush()

    settings = load_user_settings()
    iface = args.interface if args.interface is not None else settings.get("interface", "en0")
    thresh = args.threshold if args.threshold != 3 else int(settings.get("threshold", 3))

    app = TrayApp(
        interface=iface, mode=args.mode, simulate=args.simulate,
        threshold=thresh, window_sec=args.window, on_alert=on_alert_handler,
    )

    model_info = app.engine.get_model_info()
    engine_desc = f"ONNX Runtime CPU {args.mode.upper()} ({model_info['size_kb']} KB)"
    banner_info = {
        "engine_mode": engine_desc, "model_name": model_info["model_name"],
        "interface": f"{iface} [Simulation]" if args.simulate else iface,
        "threshold": thresh,
    }

    if not args.quiet:
        print(render_banner(banner_info))
        print(colorize("\n[HỆ THỐNG] Đang khởi động tiến trình giám sát khay hệ thống...", CYAN))

    app.start()
    start_time = time.time()
    try:
        while not stop_requested:
            if args.duration is not None and (time.time() - start_time >= args.duration):
                break
            time.sleep(0.1)
            if not args.quiet:
                with io_lock:
                    telem = app.get_telemetry()
                    status_str = render_status_line(telem["state"], telem)
                    sys.stdout.write(f"\r\033[K  {status_str}")
                    sys.stdout.flush()
    finally:
        if not args.quiet:
            sys.stdout.write("\n")
        app.stop()

    summary = app.get_telemetry()
    elapsed = max(0.001, time.time() - start_time)
    if not args.quiet:
        print(colorize("\n========================================================================", CYAN))
        print(colorize("  TỔNG KẾT PHIÊN GIÁM SÁT AN NINH BIÊN (EDGEGUARD NIDS SUMMARY)", CYAN))
        print(f"  * Thời gian hoạt động   : {elapsed:.2f} s")
        print(f"  * Gói tin đã bắt       : {summary['packets']}")
        print(f"  * Số luồng đã phân loại : {summary['inferences']}")
        print(f"  * Số cảnh báo phát ra   : {summary['alerts']}")
        print(f"  * Bộ nhớ RAM thường trực: {summary['ram_mb']} MB (Delta: {summary.get('ram_delta_mb', 0.0)} MB | SLA <= 10.0 MB)")
        print(f"  * Độ trễ suy luận đỉnh : {summary['max_latency_ms']} ms")
        print(colorize("========================================================================\n", CYAN))
    return 0


def main() -> int:
    args = parse_args()
    if args.gui or (getattr(sys, "frozen", False) and not args.cli):
        return run_gui_app(args)
    return run_cli_app(args)


if __name__ == "__main__":
    sys.exit(main())
